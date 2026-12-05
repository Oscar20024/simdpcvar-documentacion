# Base de datos: Supabase PostgreSQL (detalle completo)

Estado al **04/12/2026**. Fuente de verdad: los modelos y las migraciones de Django del repositorio de la web (rama `prueba2`, commit `630e4c5`, v1.6.2). El diccionario de datos de la sección 12 se generó leyendo esos modelos con Django, así que coincide con lo que `migrate` crea. Complementa a [`05-repositorios-de-codigo/plataforma-web/docs/ARQUITECTURA_DATOS.md`](../05-repositorios-de-codigo/plataforma-web/docs/ARQUITECTURA_DATOS.md) (diseño y motivos, 05/10/2026) y al [capítulo X del informe](../01-documentacion-principal/capitulo-10-base-de-datos.md) (modelo conceptual).

> **Antes de tocar la base, lee la sección 9 («Qué no hacer»).** La base del piloto tiene evidencia real de campo y decisiones del especialista que no se pueden recrear.

## 1. Resumen en 10 líneas

- Motor: **PostgreSQL gestionado por Supabase**. Solo se usa la base de datos: Supabase Auth, Storage, Realtime, Data API (PostgREST/GraphQL) y Queues **no se usan**.
- **Solo Django** se conecta (la web, la API `/api/v1` y el worker de IA). La app móvil y el navegador nunca ven la base ni sus credenciales.
- Todas las tablas las crea **`python manage.py migrate`** al arrancar el contenedor `web`. Nada se crea ni se edita a mano en el panel.
- **41 tablas** en el esquema `public`: 29 del sistema y 12 técnicas de Django (sección 5).
- **57 restricciones CHECK** (estados y rangos), varias UNIQUE (algunas parciales) y un **trigger** que hace `audit_events` de solo inserción.
- Después de cada `migrate`, `auditoria/seguridad_bd.py` activa **RLS sin políticas** en todas las tablas y quita permisos a `anon` y `authenticated`. Los avisos del Security Advisor «RLS enabled, no policy» son **intencionales**.
- Las **fotos no están en la base**: van a Cloudinary; la base guarda `cloudinary_public_id`, versión, bytes, formato, ancho y alto, nunca una URL.
- Conexión por el **Session pooler** (puerto 5432, IPv4, TLS `require`). El Transaction pooler (6543) **no** sirve: no admite sentencias preparadas.
- Proyecto del piloto: **`riachuelo-piloto`**, región **São Paulo (sa-east-1)**, plan **Free** (500 MB; se pausa si pasa una semana sin actividad).
- Respaldos: **respaldo semanal automático desde el VPS instalado el 05/12/2026** (domingo 03:30 Lima) y restauración probada (CP-W68: 41/41 tablas). Falta una copia fuera del VPS. Ver sección 8.

## 2. Proyectos de Supabase

| Proyecto | Uso | Región | Plan | Datos | Quién lo usa |
|---|---|---|---|---|---|
| `riachuelo-piloto` | **Producción del piloto** | sa-east-1 (São Paulo) | Free | Reales del fundo, sin datos de demostración (salvo las cuentas de prueba de los manuales, ver doc 02) | El VPS (`DATABASE_URL` en `/srv/riachuelo/deploy/.env.piloto`) |
| Proyecto de desarrollo | Pruebas desde la PC con PostgreSQL real | us-west-2 | Free | De demostración (`sembrar_demo`) | La PC, opcional. En local lo normal es SQLite (`iniciar.bat`) |

**Cuidado con otros proyectos.** La cuenta de Supabase del propietario tiene además proyectos **ajenos a este sistema** (por ejemplo `BDapuestas`, también en us-west-2, y el de una memoria personal). Si una IA tiene un conector de Supabase y solo ve esos proyectos, **no está viendo la base de Riachuelo**: no debe ejecutar SQL ni migraciones en ellos pensando que son del piloto. El proyecto `riachuelo-piloto` está en otra cuenta/organización y su referencia (`ref`) no se publica aquí.

## 3. Conexión y variables

| Variable (en `.env.piloto` del VPS o `.env` de la PC) | Valor / formato | Notas |
|---|---|---|
| `DATABASE_URL` | `postgresql://postgres.<ref>:<contraseña>@aws-0-sa-east-1.pooler.supabase.com:5432/postgres` | Se copia de Supabase → **Connect → Direct → Session pooler**. Contraseña **solo letras y números** (≥ 24): un símbolo rompe la URL. Vacía en desarrollo = SQLite |
| `DB_SSLMODE` | `require` | TLS obligatorio |
| `DB_CONN_MAX_AGE` | 60 (por defecto) | Conexiones persistentes de Django, en segundos |
| `DB_LIMITE_MB` | 500 (Free) · 8192 (Pro) | El `diagnostico` avisa al pasar el 80 % |
| `APP_ENV` | `piloto` | En piloto Django **se niega a arrancar** sin `DATABASE_URL` (no cae a SQLite) |

Django se conecta como **dueño de las tablas** (usuario `postgres` del pooler). RLS no lo restringe porque no se usa `FORCE ROW LEVEL SECURITY`.

La **app móvil** tiene su propia base **SQLite** en cada celular (migraciones 001–005, tablas `monitoring_*`, `captures`, `sync_queue`, `cat_*`…). No se conecta a Supabase: sincroniza por `/api/v1`. Detalle en [`05-repositorios-de-codigo/app-movil/ESTRUCTURA.md`](../05-repositorios-de-codigo/app-movil/ESTRUCTURA.md).

## 4. Configuración manual del panel de Supabase (una vez por proyecto)

| # | Dónde | Qué debe estar | Estado en el piloto |
|---|---|---|---|
| 1 | Project Settings → **Data API** | Desactivado, o `public` fuera de *Exposed schemas* | Hecho según la guía (verificar en el panel) |
| 2 | Database → Settings → **SSL Configuration** | *Enforce SSL on incoming connections* activado | Verificar |
| 3 | Database → Settings → **Network Restrictions** | Solo la IP del VPS | **Pendiente** (08, pendiente 8) |
| 4 | Authentication → Sign In / Providers | *Allow new users to sign up* desactivado (Supabase Auth no se usa) | Verificar |
| 5 | Storage y Realtime | Sin buckets ni publicaciones | — |
| 6 | Table Editor / SQL Editor | **No crear ni editar tablas** | — |
| 7 | API Keys | Las claves *anon/publishable* y *service_role/secret* **no se usan en ningún lado** | — |
| 8 | Plan | Free hoy. La guía recomienda **Pro** para el piloto (backups diarios y sin pausa, Q-19) | Pendiente de decisión |

Después de cambiar algo del panel: `docker compose exec web python manage.py diagnostico --red` en el VPS.

## 5. Las 41 tablas

| App Django | Tablas | Para qué |
|---|---|---|
| `cuentas` (6) | `users`, `user_roles`, `devices`, `password_reset_requests`, `users_groups`, `users_user_permissions` | Cuentas (UUID), roles fijos (ADMINISTRADOR, ESPECIALISTA_FITOSANITARIO, SUPERVISOR, OPERADOR_CAMPO; una cuenta puede tener varios), celulares revocables, pedidos de contraseña. Las dos últimas son puentes de permisos de Django (sin uso funcional) |
| `campo` (6) | `field_lots`, `field_rows`, `field_segments`, `markers`, `points_of_interest`, `quality_profiles` | Catálogos: lote → hilera → 10 segmentos → marcadores; puntos del fundo del mapa; perfil de calidad de foto. Se **desactivan**, nunca se borran |
| `monitoreo` (6) | `monitoring_sessions`, `session_devices`, `monitoring_passes`, `marker_changes`, `capture_sequences`, `incidents` | Lo que sincroniza el controlador. PK UUID generadas **en el celular**: el reenvío es idempotente |
| `evidencias` (4) | `captures`, `quality_results`, `deleted_captures`, `deleted_sessions` | Metadatos de cada foto y su calidad; registro de fotos/sesiones eliminadas por el administrador (la app los usa para borrar sus copias, ADR 0010) |
| `ia` (3) | `model_configs`, `ai_tasks`, `detections` | Configuración del modelo (uno activo), cola de análisis (una tarea por foto y modelo), cajas detectadas |
| `revision` (2) | `review_cases`, `human_reviews` | Caso por foto; decisiones con historial (una vigente por caso) |
| `notificaciones` (3) | `notification_recipients`, `notification_recipient_lots`, `notifications` | Destinatarios de Telegram (chat, lotes, consentimiento) y avisos por decisión |
| `auditoria` (1) | `audit_events` | Solo inserción, con `trace_id` |
| Técnicas (12) | `django_migrations`, `django_content_type`, `django_admin_log`, `django_session`, `auth_permission`, `auth_group`, `auth_group_permissions`, `token_blacklist_outstandingtoken`, `token_blacklist_blacklistedtoken`, `web_cache`, más `users_groups` y `users_user_permissions` (contadas arriba) | Migraciones, sesión de la web, panel `/gestion/`, tokens de la app revocados, caché en base de datos (`web_cache`, la crea la migración `auditoria/0003`) |

> `ARQUITECTURA_DATOS.md` (05/10) habla de «38 tablas: 26 del dominio»: es anterior a `points_of_interest` (v1.3), `deleted_captures` y `deleted_sessions` (ambas v1.3.1). El número actual es el de esta tabla.

Relaciones principales: `users` 1–N `user_roles`/`devices`; `field_lots` 1–N `field_rows` 1–N `field_segments` y `markers`; `monitoring_sessions` 1–N `session_devices`, `monitoring_passes`, `incidents`; `monitoring_passes` 1–N `capture_sequences` y `marker_changes`; `capture_sequences` 1–N `captures` (una por cámara); `captures` 1–1 `quality_results`, 1–N `ai_tasks`, 1–0..1 `review_cases`; `ai_tasks` 1–N `detections`; `review_cases` 1–N `human_reviews` 1–N `notifications` N–1 `notification_recipients`; `users` 1–N `audit_events`.

## 6. Cómo se crea y cambia el esquema

- **Migraciones** (todas en el repo de la web, se aplican solas al arrancar `web`):
  `cuentas` 0001–0002 · `campo` 0001–0005 · `monitoreo` 0001–0002 · `evidencias` 0001–0004 · `ia` 0001–0006 · `revision` 0001–0003 · `notificaciones` 0001–0005 · `auditoria` 0001–0004.
- Migraciones con código propio: `auditoria/0003` crea `web_cache`; `auditoria/0004` instala la función `riachuelo_auditoria_inmutable()` y el trigger `audit_events_solo_insercion` (solo en PostgreSQL); `notificaciones/0005` pasó los avisos pendientes de WhatsApp a Telegram o los anuló.
- **Después de cada `migrate`** (señal `post_migrate`, `auditoria/seguridad_bd.py`): `ENABLE ROW LEVEL SECURITY` en toda tabla de `public` que no lo tenga, `REVOKE ALL` sobre tablas, secuencias y funciones a `anon` y `authenticated`, `REVOKE USAGE ON SCHEMA public` y quita los privilegios por defecto para objetos futuros.
- Para cambiar una tabla: editar `models.py` → `python manage.py makemigrations` → probar → subir **también el archivo de migración** → desplegar (sección 7 de [`12-vps-y-despliegue.md`](12-vps-y-despliegue.md)). La comprobación `python manage.py makemigrations --check --dry-run` debe salir limpia antes de subir.
- **Los valores por defecto los pone Django, no la base.** Los UUID (`uuid4()`), las fechas `now()` y los estados iniciales no son `DEFAULT` de PostgreSQL. Un `INSERT` hecho a mano por SQL tendría que darlos todos (otra razón para no escribir por SQL).
- Las FK de Django crean un índice por cada columna `_id`; no se listan en el diccionario.

## 7. Integridad y seguridad que garantiza la base

| Mecanismo | Ejemplos |
|---|---|
| CHECK de estados (en todas las columnas con estados) | `users.status`, `ai_tasks.status`, `review_cases.status`, `notifications.status`… (lista completa en la sección 12; la genera `config/restricciones.py`) |
| CHECK de rangos | `lat` −90..90, `lon` −180..180, `gps_accuracy_m` ≥ 0, confianzas 0..1, cajas con `x_min < x_max` y `y_min < y_max` |
| UNIQUE | `captures.cloudinary_public_id`, una tarea por (foto, modelo), un aviso por (decisión, destinatario), un caso por foto, `(pass, sequence_number)` |
| UNIQUE parciales | Un solo `model_configs` activo; una sola `human_reviews` vigente por caso |
| FK `PROTECT` | No se puede borrar una foto con caso, ni un usuario con decisiones; casi todo lo de campo y evidencia está protegido |
| Trigger de solo inserción | `audit_events` rechaza `UPDATE` y `DELETE` (excepto poner `user_id` en NULL si se elimina una cuenta). `TRUNCATE` no se bloquea |
| Transacciones | Foto + tarea de IA juntas; decisión + avisos juntos; la cola usa `SELECT … FOR UPDATE SKIP LOCKED` |
| RLS sin políticas + REVOKE | `anon` y `authenticated` no ven ninguna fila aunque la Data API estuviera activa |

## 8. Capacidad, respaldo y mantenimiento

| Tema | Detalle |
|---|---|
| Tamaño | ≈ 1 KB por foto con su análisis; 100 000 fotos ≈ 103 MB (medido con `docs/perf/datos_sinteticos.sql`). El Free (500 MB) alcanza para ≈ 300 000 fotos: el límite real es Cloudinary (25 créditos/mes) |
| Pausa del plan Free | Supabase pausa un proyecto Free tras una semana sin actividad. Con el VPS y UptimeRobot consultando `/api/v1/health` cada 5 min no debería pasar; si pasa, la web responde 503 y hay que **reanudarlo en el panel** |
| Respaldos del plan Free | El plan Free no incluye los respaldos diarios descargables (Pro sí); el panel confirma «Last backup: No backups» (05/12/2026) |
| **Respaldo semanal desde el VPS (nuevo, 05/12/2026)** | `deploy/respaldo/` del repo web (rama `prueba2`, subido en `59094b9` el 05/12; **instalado en el VPS el 05/12 04:38**): timer de systemd `riachuelo-respaldo` el **domingo 03:30 (Lima)** ejecuta `respaldar.sh` → `pg_dump -Fc --schema=public --no-owner --no-privileges` con un contenedor efímero `postgres:17-alpine` (0,5 CPU, 512 MB) por el Session pooler; valida con `pg_restore --list` (41 tablas); guarda `/srv/riachuelo/respaldos/AAAA/riachuelo_AAAA-MM-DD_HHMM.dump` (600) con `.sha256`; retención por semana ISO (8 semanas + 3 meses, nada de menos de 8 días se borra); avisa por Telegram y por webhook de Jira (INC P2 si falla). `probar_restauracion.sh` restaura en un PostgreSQL **aislado** y deja la evidencia de **CP-W68**. Primer respaldo real: 399 KB, 41 tablas, servidor PostgreSQL 17.11, 8 s; restauración aislada 41/41 tablas, 0 errores, 22 s (CP-W68). Primera copia fuera del VPS el 05/12 (PC del propietario, sha256 verificado; `12-…` §12). **Falta:** automatizarla (`RESPALDO_RCLONE_DESTINO`) |
| `python manage.py respaldo` | Hace `pg_dump --format=custom --no-owner --no-privileges --schema=public` a `respaldos/`. **Limitaciones conocidas:** necesita `pg_dump` de la **misma versión mayor** que el servidor, y la imagen Docker (`python:3.12-slim`) **no lo trae**; además el contenedor tiene el sistema de archivos de **solo lectura**, así que no puede escribir `respaldos/`. Por eso el comando del manual técnico (`docker compose exec web python manage.py respaldo`) **fallará en el VPS**; **en su lugar se usa `deploy/respaldo/respaldar.sh`** (fila anterior). Opciones: ejecutarlo desde la PC con las *Command Line Tools* de PostgreSQL y el `DATABASE_URL` del piloto, o en el VPS con un contenedor temporal de la imagen oficial `postgres:<versión del servidor>` ejecutando `pg_dump` con salida a una carpeta del host. Nunca dejar el `.dump` dentro de un repositorio |
| Restaurar | En una base **vacía**: `pg_restore --no-owner --no-privileges -d "<DATABASE_URL>" archivo.dump` y luego `migrate` (vuelve a aplicar RLS y REVOKE). Nunca sobre la base del piloto en uso. Prueba de restauración: `bash deploy/respaldo/probar_restauracion.sh` (aislada, no toca Supabase); restauración real de emergencia: `deploy/respaldo/restaurar_en_produccion.md` (proyecto nuevo de Supabase, ≤ 4 h). Falta ejecutarla en el VPS (CP-W68, SLA-09) |
| `python manage.py mantenimiento` | Borra sesiones y tokens vencidos y caché vieja; informa el tamaño. Semanal |
| `python manage.py diagnostico [--red]` | Revisa entorno, librerías, conexión, integridad en PostgreSQL (RLS, permisos, TLS, trigger, CHECK, espacio), catálogos, Cloudinary, Telegram, IA y estáticos |
| `python manage.py comprobar_bd` | Prueba solo la conexión y explica el error en lenguaje claro |
| Retención | Nada borra evidencia automáticamente, salvo: la **papelera** (fotos quitadas a mano) se vacía a los `PAPELERA_DIAS` = 30 días, y la **limpieza de fotos** que el administrador ejecuta a mano. Política definitiva: pregunta abierta Q-05 |

## 9. Qué no hacer (errores que cuestan datos)

1. **No crear, editar ni borrar tablas o columnas desde el panel** (Table Editor / SQL Editor). Solo migraciones de Django. Un cambio a mano rompe el próximo `migrate` o deja la base distinta del código.
2. **No crear políticas RLS** para «arreglar» los avisos del Security Advisor: abrirían la base a la Data API.
3. **No activar la Data API ni usar las claves `anon`/`service_role`** en la app, en el navegador ni en scripts.
4. **No borrar filas de evidencia por SQL** (`captures`, `review_cases`, `human_reviews`, `audit_events`…): hay FK `PROTECT`, trigger y la app depende de `deleted_captures`/`deleted_sessions` para borrar sus copias. Para quitar una foto o sesión se usan las pantallas «Eliminar esta foto», «Eliminar sesión», «Papelera» y «Limpieza de fotos» de la web, que dejan auditoría.
5. **No usar la «Limpieza de fotos» antes de tener un modelo entrenado**: el 20/10/2026 se borraron 246 fotos de campo así. Para silenciar a la IA se desactiva el modelo.
6. **No ejecutar `sembrar_demo` en el piloto** (ni con `--solo-catalogos`): el código lo prohíbe con `APP_ENV=piloto` (W-22). Tampoco `flush` ni `TRUNCATE`.
7. **No usar `SET LOCAL riachuelo.auditoria_mantenimiento = 'on'`** fuera de desarrollo: es la llave del trigger de auditoría.
8. **No usar el Transaction pooler (6543)** ni una contraseña con símbolos en `DATABASE_URL`.
9. **No cambiar estados por SQL** (por ejemplo poner un caso en `CONFIRMADO_POR_ESPECIALISTA`): se saltaría la decisión, el aviso de Telegram y la auditoría. Las decisiones se toman en la web.
10. **No conectar el VPS a la base de desarrollo ni la PC a la del piloto para pruebas**: nunca mezclar datos de prueba con evidencia del piloto.
11. **No pegar `DATABASE_URL`, contraseñas ni la `ref` del proyecto en chats, issues o este repositorio** (es público).

## 10. Consultas de solo lectura útiles (para soporte)

Solo con acceso de lectura y sin modificar nada:

```sql
-- Tamaño de la base y de las tablas más grandes
SELECT pg_size_pretty(pg_database_size(current_database()));
SELECT relname, pg_size_pretty(pg_total_relation_size(oid)) FROM pg_class
 WHERE relnamespace = 'public'::regnamespace AND relkind = 'r' ORDER BY pg_total_relation_size(oid) DESC LIMIT 10;

-- Cola de IA por estado y tareas atascadas
SELECT status, count(*) FROM ai_tasks GROUP BY status;
SELECT task_id, attempts, locked_until, error_message FROM ai_tasks WHERE status = 'ERROR_DE_ANALISIS' ORDER BY finished_at DESC LIMIT 20;

-- Casos por estado y avisos con error
SELECT status, count(*) FROM review_cases GROUP BY status;
SELECT status, count(*) FROM notifications GROUP BY status;

-- Modelo activo
SELECT id, name, version, active FROM model_configs WHERE active;

-- Comprobar que RLS sigue activo en todas las tablas (debe devolver 0 filas)
SELECT relname FROM pg_class WHERE relnamespace = 'public'::regnamespace AND relkind = 'r' AND NOT relrowsecurity;
```

(Los nombres de columnas exactos están en la sección 12. Las mismas cifras se ven en la web: Panel, Estado de la IA y Avisos.)

## 11. Pendientes y cosas por verificar

- Restringir la red de Supabase a la IP del VPS; confirmar SSL obligatorio y Data API desactivada en el panel.
- ~~Rutina de respaldo semanal fuera del contenedor y prueba de restauración (CP-W68)~~ hecho el 05/12. Falta: copia fuera del VPS y decidir plan Pro.
- Confirmar la versión de PostgreSQL del proyecto del piloto (para elegir el `pg_dump` correcto).
- Política de retención (Q-05).
- Este diccionario se generó del código; si alguien con acceso al panel del piloto puede, conviene comparar con `\d+` o con el listado de tablas del panel y anotar cualquier diferencia aquí.

## 12. Diccionario de datos (generado de los modelos de Django)

Convenciones: «Nulo = no» es `NOT NULL`. Las columnas de texto «no nulas» admiten cadena vacía (Django guarda `''`). `FK → tabla (ACCIÓN)` indica la acción al borrar el padre. Los «valores» de una columna son exactamente los permitidos por su CHECK. Los nombres de las restricciones y de los índices son los reales; dentro de ellas aparecen los nombres de campo de Django (si es una FK, la columna es el campo + `_id`; por ejemplo `case` → `case_id`).

### `cuentas` — Cuentas y celulares

#### `devices`

Instalación de la app móvil (deviceId generado en el celular, RF-11 del maestro móvil).

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `device_id` **PK** | uuid | no |  |
| `user_id` | uuid | sí | FK → `users` (SET_NULL); Último usuario que inició sesión |
| `platform` | varchar(10) | no | valores: android, ios |
| `model` | varchar(80) | no |  |
| `os_version` | varchar(40) | no |  |
| `app_version` | varchar(40) | no |  |
| `first_seen_at` | timestamp with time zone | no | por defecto now() |
| `last_seen_at` | timestamp with time zone | no | por defecto now() |
| `revoked_at` | timestamp with time zone | sí |  |
| `revoked_by_id` | uuid | sí | FK → `users` (SET_NULL) |

- CHECK `devices_platform_valido`: `platform IN ('android', 'ios')`

#### `password_reset_requests`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `email` | varchar(254) | no |  |
| `user_id` | uuid | sí | FK → `users` (SET_NULL) |
| `requested_at` | timestamp with time zone | no | por defecto now() |
| `status` | varchar(12) | no | valores: PENDIENTE, ATENDIDA, DESCARTADA; por defecto 'PENDIENTE' |
| `handled_by_id` | uuid | sí | FK → `users` (SET_NULL) |
| `handled_at` | timestamp with time zone | sí |  |

- CHECK `password_reset_requests_status_valido`: `status IN ('PENDIENTE', 'ATENDIDA', 'DESCARTADA')`

#### `user_roles`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `user_id` | uuid | no | FK → `users` (CASCADE) |
| `role` | varchar(32) | no | valores: ADMINISTRADOR, OPERADOR_CAMPO, ESPECIALISTA_FITOSANITARIO, SUPERVISOR |
| `assigned_at` | timestamp with time zone | no | por defecto now() |

- UNIQUE `user_roles_unico`: `(user, role)`
- CHECK `user_roles_role_valido`: `role IN ('ADMINISTRADOR', 'OPERADOR_CAMPO', 'ESPECIALISTA_FITOSANITARIO', 'SUPERVISOR')`

#### `users`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `password` | varchar(128) | no |  |
| `last_login` | timestamp with time zone | sí |  |
| `is_superuser` | boolean | no | por defecto False; Indica que este usuario tiene todos los permisos sin asignárselos explícitamente. |
| `id` **PK** | uuid | no | por defecto uuid4() |
| `full_name` | varchar(150) | no |  |
| `email` **UNIQUE** | varchar(254) | no |  |
| `phone` | varchar(20) | no |  |
| `employee_code` | varchar(30) | no |  |
| `status` | varchar(24) | no | valores: PENDIENTE_APROBACION, ACTIVO, RECHAZADO, BLOQUEADO; por defecto 'PENDIENTE_APROBACION' |
| `must_change_password` | boolean | no | por defecto False |
| `is_staff` | boolean | no | por defecto False |
| `accepted_privacy_notice_at` | timestamp with time zone | sí |  |
| `created_at` | timestamp with time zone | no | por defecto now() |
| `approved_by_id` | uuid | sí | FK → `users` (SET_NULL) |
| `approved_at` | timestamp with time zone | sí |  |

- CHECK `users_status_valido`: `status IN ('PENDIENTE_APROBACION', 'ACTIVO', 'RECHAZADO', 'BLOQUEADO')`

#### `users_groups`

Tabla puente (muchos a muchos) creada por Django.

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `user_id` | uuid | no | FK → `users` (CASCADE) |
| `group_id` | integer | no | FK → `auth_group` (CASCADE) |

- UNIQUE `(unique_together)`: `(user, group)`

#### `users_user_permissions`

Tabla puente (muchos a muchos) creada por Django.

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `user_id` | uuid | no | FK → `users` (CASCADE) |
| `permission_id` | integer | no | FK → `auth_permission` (CASCADE) |

- UNIQUE `(unique_together)`: `(user, permission)`

### `campo` — Catálogos del fundo

#### `field_lots`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | varchar(20) | no |  |
| `code` **UNIQUE** | varchar(20) | no |  |
| `name` | varchar(80) | no |  |
| `active` | boolean | no | por defecto True |
| `geometry` | jsonb | sí |  |

#### `field_rows`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | varchar(30) | no |  |
| `lot_id` | varchar(20) | no | FK → `field_lots` (PROTECT) |
| `number` | integer | no |  |
| `plant_count` | integer | no |  |
| `length_m` | integer | sí |  |
| `active` | boolean | no | por defecto True |

- UNIQUE `field_rows_lote_numero`: `(lot, number)`

#### `field_segments`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | varchar(40) | no |  |
| `row_id` | varchar(30) | no | FK → `field_rows` (PROTECT) |
| `code` | varchar(40) | no |  |
| `start_plant` | integer | no |  |
| `end_plant` | integer | no |  |
| `is_pilot` | boolean | no | por defecto False |
| `active` | boolean | no | por defecto True |

- CHECK `segmento_rango`: `start_plant <= end_plant`

#### `markers`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | varchar(40) | no |  |
| `row_id` | varchar(30) | no | FK → `field_rows` (PROTECT) |
| `segment_id` | varchar(40) | sí | FK → `field_segments` (SET_NULL) |
| `code` | varchar(40) | no |  |
| `description` | varchar(200) | no |  |
| `position` | varchar(12) | no | valores: INICIO, FIN, INTERMEDIO |
| `lat` | double precision | sí |  |
| `lon` | double precision | sí |  |
| `active` | boolean | no | por defecto True |

- CHECK `markers_position_valido`: `position IN ('INICIO', 'FIN', 'INTERMEDIO')`
- CHECK `markers_lat_valido`: `((lat >= -90 AND lat <= 90) OR lat IS NULL)`
- CHECK `markers_lon_valido`: `((lon >= -180 AND lon <= 180) OR lon IS NULL)`

#### `points_of_interest`

v1.3 (ADR-W-007): punto con nombre del fundo (entrada, almacén, pozo…) puesto en el mapa satelital por el administrador o el supervisor. Se ve en la web y en «Ubicar plaga» de la app. «Eliminar» = desactivar.

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `name` | varchar(80) | no |  |
| `kind` | varchar(10) | no | valores: ENTRADA, ALMACEN, POZO, REUNION, OFICINA, OTRO; por defecto 'OTRO' |
| `description` | varchar(200) | no |  |
| `lat` | double precision | no |  |
| `lon` | double precision | no |  |
| `active` | boolean | no | por defecto True |
| `created_by_id` | uuid | sí | FK → `users` (SET_NULL) |
| `created_at` | timestamp with time zone | no | se llena al crear |

- CHECK `points_of_interest_kind_valido`: `kind IN ('ENTRADA', 'ALMACEN', 'POZO', 'REUNION', 'OFICINA', 'OTRO')`
- CHECK `points_of_interest_lat_valido`: `(lat >= -90 AND lat <= 90)`
- CHECK `points_of_interest_lon_valido`: `(lon >= -180 AND lon <= 180)`

#### `quality_profiles`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `version` **UNIQUE** | varchar(20) | no |  |
| `params` | jsonb | no |  |
| `published_at` | timestamp with time zone | sí |  |

### `monitoreo` — Datos de campo (vienen de la app)

#### `capture_sequences`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `sequence_id` **PK** | uuid | no |  |
| `pass_id` | uuid | no | FK → `monitoring_passes` (CASCADE) |
| `session_id` | uuid | no | FK → `monitoring_sessions` (CASCADE) |
| `sequence_number` | integer | no |  |
| `mode` | varchar(12) | no | valores: MANUAL, AUTOMATICO, MIXTO |
| `status` | varchar(14) | no | valores: CREATED, COMMAND_SENT, PARTIAL, COMPLETE, INCOMPLETE, CANCELLED |
| `segment_id` | varchar(40) | sí | FK → `field_segments` (SET_NULL) |
| `marker_id` | varchar(40) | sí | FK → `markers` (SET_NULL) |
| `lat` | double precision | sí |  |
| `lon` | double precision | sí |  |
| `gps_accuracy_m` | double precision | sí |  |
| `gps_timestamp` | timestamp with time zone | sí |  |
| `issued_at` | timestamp with time zone | no |  |
| `completed_at` | timestamp with time zone | sí |  |
| `expected_capture_ids` | jsonb | no | por defecto dict() |
| `slot_outcomes` | jsonb | no | por defecto dict() |
| `received_at` | timestamp with time zone | no | se llena al crear |
| `updated_at` | timestamp with time zone | no | se actualiza en cada guardado |

- UNIQUE `secuencia_numero_unico`: `(monitoring_pass, sequence_number)`
- CHECK `capture_sequences_mode_valido`: `mode IN ('MANUAL', 'AUTOMATICO', 'MIXTO')`
- CHECK `capture_sequences_status_valido`: `status IN ('CREATED', 'COMMAND_SENT', 'PARTIAL', 'COMPLETE', 'INCOMPLETE', 'CANCELLED')`
- CHECK `capture_sequences_lat_valido`: `((lat >= -90 AND lat <= 90) OR lat IS NULL)`
- CHECK `capture_sequences_lon_valido`: `((lon >= -180 AND lon <= 180) OR lon IS NULL)`
- CHECK `capture_sequences_gps_accuracy_m_valido`: `(gps_accuracy_m >= 0 OR gps_accuracy_m IS NULL)`

#### `incidents`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `incident_id` **PK** | uuid | no |  |
| `session_id` | uuid | no | FK → `monitoring_sessions` (CASCADE) |
| `pass_id` | uuid | sí | FK → `monitoring_passes` (SET_NULL) |
| `sequence_id` | uuid | sí | FK → `capture_sequences` (SET_NULL) |
| `capture_id` | uuid | sí |  |
| `device_id` | uuid | sí |  |
| `type` | varchar(16) | no | valores: CALIDAD, DESCONEXION, BATERIA, TEMPERATURA, ESPACIO, GPS, TRANSFERENCIA, SINCRONIZACION, SOPORTE, OPERADOR, OTRO |
| `severity` | varchar(6) | no | valores: INFO, AVISO, ERROR |
| `detail` | text | no |  |
| `occurred_at` | timestamp with time zone | no |  |
| `created_by` | varchar(10) | no | valores: SISTEMA, OPERADOR |
| `received_at` | timestamp with time zone | no | se llena al crear |

- CHECK `incidents_type_valido`: `type IN ('CALIDAD', 'DESCONEXION', 'BATERIA', 'TEMPERATURA', 'ESPACIO', 'GPS', 'TRANSFERENCIA', 'SINCRONIZACION', 'SOPORTE', 'OPERADOR', 'OTRO')`
- CHECK `incidents_severity_valido`: `severity IN ('INFO', 'AVISO', 'ERROR')`
- CHECK `incidents_created_by_valido`: `created_by IN ('SISTEMA', 'OPERADOR')`

#### `marker_changes`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `marker_change_id` **PK** | uuid | no |  |
| `pass_id` | uuid | no | FK → `monitoring_passes` (CASCADE) |
| `marker_id` | varchar(40) | sí | FK → `markers` (SET_NULL) |
| `segment_id` | varchar(40) | sí | FK → `field_segments` (SET_NULL) |
| `changed_at` | timestamp with time zone | no |  |
| `lat` | double precision | sí |  |
| `lon` | double precision | sí |  |
| `gps_accuracy_m` | double precision | sí |  |
| `gps_timestamp` | timestamp with time zone | sí |  |

- CHECK `marker_changes_lat_valido`: `((lat >= -90 AND lat <= 90) OR lat IS NULL)`
- CHECK `marker_changes_lon_valido`: `((lon >= -180 AND lon <= 180) OR lon IS NULL)`
- CHECK `marker_changes_gps_accuracy_m_valido`: `(gps_accuracy_m >= 0 OR gps_accuracy_m IS NULL)`

#### `monitoring_passes`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `pass_id` **PK** | uuid | no |  |
| `session_id` | uuid | no | FK → `monitoring_sessions` (CASCADE) |
| `lot_id` | varchar(20) | no | FK → `field_lots` (PROTECT) |
| `row_id` | varchar(30) | no | FK → `field_rows` (PROTECT) |
| `lateral_code` | varchar(10) | no | valores: LATERAL_A, LATERAL_B |
| `pass_order` | integer | no |  |
| `direction` | varchar(12) | no | valores: ASCENDENTE, DESCENDENTE |
| `start_marker_id` | varchar(40) | sí | FK → `markers` (SET_NULL) |
| `end_marker_id` | varchar(40) | sí | FK → `markers` (SET_NULL) |
| `status` | varchar(12) | no | valores: READY, ACTIVE, PAUSED, COMPLETED, INCOMPLETE |
| `started_at` | timestamp with time zone | sí |  |
| `ended_at` | timestamp with time zone | sí |  |
| `sequences_total` | integer | no | por defecto 0 |
| `sequences_complete` | integer | no | por defecto 0 |
| `sequences_incomplete` | integer | no | por defecto 0 |
| `received_at` | timestamp with time zone | no | se llena al crear |
| `updated_at` | timestamp with time zone | no | se actualiza en cada guardado |

- CHECK `monitoring_passes_lateral_code_valido`: `lateral_code IN ('LATERAL_A', 'LATERAL_B')`
- CHECK `monitoring_passes_direction_valido`: `direction IN ('ASCENDENTE', 'DESCENDENTE')`
- CHECK `monitoring_passes_status_valido`: `status IN ('READY', 'ACTIVE', 'PAUSED', 'COMPLETED', 'INCOMPLETE')`
- Índice `pasada_cobertura_idx`: `(row, lateral_code, status)`

#### `monitoring_sessions`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `session_id` **PK** | uuid | no |  |
| `operator_user_id` | uuid | no | FK → `users` (PROTECT) |
| `controller_device_id` | uuid | no | FK → `devices` (PROTECT) |
| `status` | varchar(12) | no | valores: DRAFT, PREPARING, READY, ACTIVE, PAUSED, CLOSING, CLOSED |
| `mode` | varchar(12) | no | valores: MANUAL, AUTOMATICO, MIXTO |
| `interval_ms` | integer | no | por defecto 0 |
| `started_at` | timestamp with time zone | sí |  |
| `ended_at` | timestamp with time zone | sí |  |
| `app_version` | varchar(40) | no |  |
| `config_version` | varchar(40) | no |  |
| `quality_profile_version` | varchar(20) | no |  |
| `short_test_passed_at` | timestamp with time zone | sí |  |
| `received_at` | timestamp with time zone | no | se llena al crear |
| `updated_at` | timestamp with time zone | no | se actualiza en cada guardado |

- CHECK `monitoring_sessions_status_valido`: `status IN ('DRAFT', 'PREPARING', 'READY', 'ACTIVE', 'PAUSED', 'CLOSING', 'CLOSED')`
- CHECK `monitoring_sessions_mode_valido`: `mode IN ('MANUAL', 'AUTOMATICO', 'MIXTO')`
- Índice `sesion_inicio_idx`: `(started_at)`

#### `session_devices`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `session_id` | uuid | no | FK → `monitoring_sessions` (CASCADE) |
| `role` | varchar(10) | no | valores: CAMERA_1, CAMERA_2 |
| `device_id` | uuid | no | FK → `devices` (PROTECT) |
| `user_id` | uuid | no | FK → `users` (PROTECT) |
| `platform` | varchar(10) | no | valores: android, ios |
| `model` | varchar(80) | no |  |
| `os_version` | varchar(40) | no |  |
| `app_version` | varchar(40) | no |  |
| `paired_at` | timestamp with time zone | no |  |
| `released` | boolean | no | por defecto False |

- UNIQUE `session_devices_unico`: `(session, role, device)`
- CHECK `session_devices_role_valido`: `role IN ('CAMERA_1', 'CAMERA_2')`
- CHECK `session_devices_platform_valido`: `platform IN ('android', 'ios')`

### `evidencias` — Fotos y calidad

#### `captures`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `capture_id` **PK** | uuid | no |  |
| `sequence_id` | uuid | no | FK → `capture_sequences` (PROTECT) |
| `session_id` | uuid | no | FK → `monitoring_sessions` (PROTECT) |
| `pass_id` | uuid | no | FK → `monitoring_passes` (PROTECT) |
| `lateral_code` | varchar(10) | no | valores: LATERAL_A, LATERAL_B |
| `device_id` | uuid | no | FK → `devices` (PROTECT) |
| `camera_role` | varchar(10) | no | valores: CAMERA_1, CAMERA_2 |
| `camera_user_id` | uuid | no | FK → `users` (PROTECT) |
| `operator_user_id` | uuid | no | FK → `users` (PROTECT) |
| `captured_at` | timestamp with time zone | no |  |
| `width` | integer | no |  |
| `height` | integer | no |  |
| `size_bytes` | bigint | no |  |
| `md5` | varchar(32) | no |  |
| `quality_status` | varchar(28) | no | valores: UTILIZABLE, REPETIR_NITIDEZ, REPETIR_EXPOSICION, ERROR_CAMARA, PENDIENTE_REVISION_TECNICA |
| `replaces_capture_id` | uuid | sí | FK → `captures` (DO_NOTHING) |
| `retake_context` | jsonb | sí |  |
| `app_version` | varchar(40) | no |  |
| `cloudinary_public_id` **UNIQUE** | varchar(255) | no |  |
| `cloudinary_version` | bigint | no |  |
| `cloudinary_bytes` | bigint | no |  |
| `cloudinary_format` | varchar(10) | no |  |
| `cloudinary_width` | integer | sí |  |
| `cloudinary_height` | integer | sí |  |
| `confirmed_at` | timestamp with time zone | no | por defecto now() |
| `trashed_at` | timestamp with time zone | sí |  |
| `trashed_by_id` | uuid | sí | FK → `users` (SET_NULL) |
| `trash_reason` | varchar(200) | no |  |

- CHECK `captures_lateral_code_valido`: `lateral_code IN ('LATERAL_A', 'LATERAL_B')`
- CHECK `captures_camera_role_valido`: `camera_role IN ('CAMERA_1', 'CAMERA_2')`
- CHECK `captures_quality_status_valido`: `quality_status IN ('UTILIZABLE', 'REPETIR_NITIDEZ', 'REPETIR_EXPOSICION', 'ERROR_CAMARA', 'PENDIENTE_REVISION_TECNICA')`
- Índice `captura_fecha_idx`: `(captured_at)`

#### `deleted_captures`

v1.3.1 (ADR-W-008): registro de cada foto borrada para siempre. Sirve para tres cosas: borrarla en Cloudinary (con reintentos si la nube falla), avisar a los celulares que borren su copia local (GET /mobile/deleted-captures) y dejar constancia. No guarda la foto ni su ubicación: solo IDs.

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `capture_id` **PK** | uuid | no |  |
| `session_id` | uuid | no |  |
| `cloudinary_public_id` | varchar(255) | no |  |
| `reason` | varchar(12) | no | valores: SESION, DESCARTADAS, PAPELERA |
| `deleted_at` | timestamp with time zone | no | por defecto now() |
| `deleted_by_id` | uuid | sí | FK → `users` (SET_NULL) |
| `cloud_deleted_at` | timestamp with time zone | sí |  |
| `cloud_error` | varchar(300) | no |  |

- CHECK `deleted_captures_reason_valido`: `reason IN ('SESION', 'DESCARTADAS', 'PAPELERA')`
- Índice `borradas_nube_idx`: `(cloud_deleted_at)`

#### `deleted_sessions`

v1.3.1 (ADR-W-008): sesiones borradas por el ADMINISTRADOR. Si un celular intenta volver a sincronizarlas, la API responde 410 SESSION_DELETED y la app borra su copia local (no se recrean).

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `session_id` **PK** | uuid | no |  |
| `deleted_at` | timestamp with time zone | no | por defecto now() |
| `deleted_by_id` | uuid | sí | FK → `users` (SET_NULL) |

#### `quality_results`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `capture_id` **PK** | uuid | no | FK → `captures` (CASCADE) |
| `status` | varchar(28) | no | valores: UTILIZABLE, REPETIR_NITIDEZ, REPETIR_EXPOSICION, ERROR_CAMARA, PENDIENTE_REVISION_TECNICA |
| `reasons` | jsonb | no | por defecto list() |
| `metrics` | jsonb | sí |  |
| `profile_version` | varchar(20) | no |  |
| `duration_ms` | integer | sí |  |

- CHECK `quality_results_status_valido`: `status IN ('UTILIZABLE', 'REPETIR_NITIDEZ', 'REPETIR_EXPOSICION', 'ERROR_CAMARA', 'PENDIENTE_REVISION_TECNICA')`

### `ia` — Inteligencia artificial

#### `ai_tasks`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `task_id` **PK** | uuid | no | por defecto uuid4() |
| `capture_id` | uuid | no | FK → `captures` (PROTECT) |
| `model_config_id` | bigint | no | FK → `model_configs` (PROTECT) |
| `status` | varchar(24) | no | valores: PENDIENTE_DE_ANALISIS, EN_ANALISIS, INDICIO_SUGERIDO_POR_IA, SIN_INDICIOS_IA, DESCARTADO_POR_IA, ERROR_DE_ANALISIS; por defecto 'PENDIENTE_DE_ANALISIS' |
| `requested_at` | timestamp with time zone | no | por defecto now() |
| `available_at` | timestamp with time zone | no | por defecto now() |
| `locked_until` | timestamp with time zone | sí |  |
| `locked_by` | varchar(80) | no |  |
| `attempts` | smallint | no | por defecto 0 |
| `started_at` | timestamp with time zone | sí |  |
| `finished_at` | timestamp with time zone | sí |  |
| `processing_ms` | integer | sí |  |
| `model_version` | varchar(40) | no |  |
| `image_width` | integer | sí |  |
| `image_height` | integer | sí |  |
| `error_message` | text | no |  |
| `raw_output` | jsonb | sí |  |

- UNIQUE `ai_task_por_modelo`: `(capture, model_config)`
- CHECK `ai_tasks_status_valido`: `status IN ('PENDIENTE_DE_ANALISIS', 'EN_ANALISIS', 'INDICIO_SUGERIDO_POR_IA', 'SIN_INDICIOS_IA', 'DESCARTADO_POR_IA', 'ERROR_DE_ANALISIS')`
- Índice `ai_cola_idx`: `(status, available_at)`

#### `detections`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `task_id` | uuid | no | FK → `ai_tasks` (CASCADE) |
| `class_name` | varchar(60) | no |  |
| `confidence` | double precision | no |  |
| `x_min` | double precision | no |  |
| `y_min` | double precision | no |  |
| `x_max` | double precision | no |  |
| `y_max` | double precision | no |  |
| `review_status` | varchar(28) | no | valores: PENDIENTE_REVISION, CONFIRMADO_POR_ESPECIALISTA, DESCARTADO, EVIDENCIA_INSUFICIENTE, CONFIRMADO_POR_IA, POSIBLE_PLAGA; por defecto 'PENDIENTE_REVISION' |

- CHECK `det_confianza`: `(confidence >= 0 AND confidence <= 1)`
- CHECK `det_caja`: `(x_min < x_max AND y_min < y_max)`
- CHECK `detections_review_status_valido`: `review_status IN ('PENDIENTE_REVISION', 'CONFIRMADO_POR_ESPECIALISTA', 'DESCARTADO', 'EVIDENCIA_INSUFICIENTE', 'CONFIRMADO_POR_IA', 'POSIBLE_PLAGA')`

#### `model_configs`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `name` | varchar(60) | no |  |
| `version` **UNIQUE** | varchar(40) | no |  |
| `weights_uri` | varchar(255) | no |  |
| `weights_sha256` | varchar(64) | no |  |
| `classes` | jsonb | no | por defecto list() |
| `conf_threshold` | double precision | no | por defecto 0.25 |
| `iou_threshold` | double precision | no | por defecto 0.45 |
| `imgsz` | integer | no | por defecto 640 |
| `tiling` | jsonb | no | por defecto dict() |
| `auto_confirm_threshold` | double precision | sí | Ej.: 0.70. Vacío = apagado. Solo con un modelo validado con fotos del fundo. |
| `review_threshold` | double precision | sí | Ej.: 0.50. Por debajo, la IA descarta la foto sola (no abre caso). Vacío = apagado. |
| `review_min_boxes` | smallint | no | por defecto 2; Con menos cajas (≥ umbral de revisión) la IA descarta la foto. 1 = una sola caja abre caso. |
| `auto_confirm_min_boxes` | smallint | no | por defecto 2; Cajas que deben alcanzar el umbral de confirmación automática (2 = al menos dos indicios). |
| `auto_confirm_many_boxes` | smallint | sí | por defecto 3; Ej.: 3. Con esta cantidad de cajas ≥ «umbral de cajas medianas» la IA confirma. Vacío = apagada. |
| `auto_confirm_many_threshold` | double precision | sí | por defecto 0.5; Ej.: 0.50. Confianza mínima de cada caja para la regla de varias cajas. |
| `active` | boolean | no | por defecto False |
| `created_at` | timestamp with time zone | no | por defecto now() |

- UNIQUE `un_solo_modelo_activo`: `(active) WHERE active = True`
- CHECK `model_configs_umbral_auto_valido`: `(auto_confirm_threshold IS NULL OR (auto_confirm_threshold > 0 AND auto_confirm_threshold <= 1))`
- CHECK `model_configs_umbral_revision_valido`: `(review_threshold IS NULL OR (review_threshold > 0 AND review_threshold <= 1))`
- CHECK `model_configs_min_cajas_valido`: `auto_confirm_min_boxes >= 1`
- CHECK `model_configs_min_cajas_caso_valido`: `review_min_boxes >= 1`
- CHECK `model_configs_cajas_medianas_valido`: `(auto_confirm_many_boxes IS NULL OR auto_confirm_many_boxes >= 1)`
- CHECK `model_configs_umbral_medianas_valido`: `(auto_confirm_many_threshold IS NULL OR (auto_confirm_many_threshold > 0 AND auto_confirm_many_threshold <= 1))`

### `revision` — Revisión del especialista

#### `human_reviews`

Decisión del especialista. Nunca se edita ni se borra: una corrección crea otra fila (supersedes).

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | uuid | no | por defecto uuid4() |
| `case_id` | uuid | no | FK → `review_cases` (PROTECT) |
| `ai_task_id` | uuid | sí | FK → `ai_tasks` (PROTECT) |
| `decision` | varchar(28) | no | valores: CONFIRMADO_POR_ESPECIALISTA, POSIBLE_PLAGA, DESCARTADO, EVIDENCIA_INSUFICIENTE |
| `observation` | text | no |  |
| `confirmed_class` | varchar(60) | no |  |
| `rejected_detection_ids` | jsonb | no | por defecto list() |
| `reviewer_id` | uuid | no | FK → `users` (PROTECT) |
| `reviewed_at` | timestamp with time zone | no | por defecto now() |
| `supersedes_id` **UNIQUE** | uuid | sí | FK → `human_reviews` (PROTECT) |
| `correction_reason` | text | no |  |
| `is_current` | boolean | no | por defecto True |

- UNIQUE `una_decision_vigente_por_caso`: `(case) WHERE is_current = True`
- CHECK `human_reviews_decision_valido`: `decision IN ('CONFIRMADO_POR_ESPECIALISTA', 'POSIBLE_PLAGA', 'DESCARTADO', 'EVIDENCIA_INSUFICIENTE')`

#### `review_cases`

(web v1.0) Unidad de revisión: una foto (captura) con su análisis. Se abre cuando la IA sugiere un indicio (origen IA) o cuando el especialista revisa una foto sin indicios o con error de análisis (origen MANUAL).

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | uuid | no | por defecto uuid4() |
| `capture_id` **UNIQUE** | uuid | no | FK → `captures` (PROTECT) |
| `ai_task_id` | uuid | sí | FK → `ai_tasks` (PROTECT) |
| `origin` | varchar(8) | no | valores: IA, MANUAL |
| `status` | varchar(28) | no | valores: PENDIENTE_REVISION, CONFIRMADO_POR_ESPECIALISTA, DESCARTADO, EVIDENCIA_INSUFICIENTE, CONFIRMADO_POR_IA, POSIBLE_PLAGA; por defecto 'PENDIENTE_REVISION' |
| `notification_status` | varchar(16) | no | valores: NO_APLICA, PENDIENTE_ENVIO, ENVIADO, ERROR_ENVIO; por defecto 'NO_APLICA' |
| `detections_count` | integer | no | por defecto 0 |
| `max_confidence` | double precision | sí |  |
| `session_id` | uuid | no | FK → `monitoring_sessions` (PROTECT) |
| `pass_id` | uuid | no | FK → `monitoring_passes` (PROTECT) |
| `sequence_id` | uuid | no | FK → `capture_sequences` (PROTECT) |
| `lot_id` | varchar(20) | no | FK → `field_lots` (PROTECT) |
| `row_id` | varchar(30) | no | FK → `field_rows` (PROTECT) |
| `lateral_code` | varchar(10) | no | valores: LATERAL_A, LATERAL_B |
| `segment_id` | varchar(40) | sí | FK → `field_segments` (PROTECT) |
| `marker_id` | varchar(40) | sí | FK → `markers` (PROTECT) |
| `lat` | double precision | sí |  |
| `lon` | double precision | sí |  |
| `gps_accuracy_m` | double precision | sí |  |
| `location_source` | varchar(10) | no | valores: GPS, MARCADOR, NINGUNA |
| `captured_at` | timestamp with time zone | no |  |
| `opened_at` | timestamp with time zone | no | por defecto now() |
| `decided_at` | timestamp with time zone | sí |  |
| `decided_by_id` | uuid | sí | FK → `users` (PROTECT) |

- CHECK `review_cases_origin_valido`: `origin IN ('IA', 'MANUAL')`
- CHECK `review_cases_status_valido`: `status IN ('PENDIENTE_REVISION', 'CONFIRMADO_POR_ESPECIALISTA', 'DESCARTADO', 'EVIDENCIA_INSUFICIENTE', 'CONFIRMADO_POR_IA', 'POSIBLE_PLAGA')`
- CHECK `review_cases_notification_status_valido`: `notification_status IN ('NO_APLICA', 'PENDIENTE_ENVIO', 'ENVIADO', 'ERROR_ENVIO')`
- CHECK `review_cases_max_confidence_valido`: `((max_confidence >= 0 AND max_confidence <= 1) OR max_confidence IS NULL)`
- CHECK `review_cases_lateral_code_valido`: `lateral_code IN ('LATERAL_A', 'LATERAL_B')`
- CHECK `review_cases_lat_valido`: `((lat >= -90 AND lat <= 90) OR lat IS NULL)`
- CHECK `review_cases_lon_valido`: `((lon >= -180 AND lon <= 180) OR lon IS NULL)`
- CHECK `review_cases_gps_accuracy_m_valido`: `(gps_accuracy_m >= 0 OR gps_accuracy_m IS NULL)`
- CHECK `review_cases_location_source_valido`: `location_source IN ('GPS', 'MARCADOR', 'NINGUNA')`
- Índice `caso_bandeja_idx`: `(status, opened_at)`
- Índice `caso_plano_idx`: `(lot, row, status)`
- Índice `caso_fecha_idx`: `(captured_at)`

### `notificaciones` — Avisos por Telegram

#### `notification_recipient_lots`

Tabla puente (muchos a muchos) creada por Django.

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `notificationrecipient_id` | bigint | no | FK → `notification_recipients` (CASCADE) |
| `fieldlot_id` | varchar(20) | no | FK → `field_lots` (CASCADE) |

- UNIQUE `(unique_together)`: `(notificationrecipient, fieldlot)`

#### `notification_recipients`

(web v1.0) Persona que recibe el aviso de un caso confirmado (CU8: jefe de fundo y supervisor de zona).

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `full_name` | varchar(150) | no |  |
| `phone_e164` | varchar(16) | no | Opcional, solo como dato de contacto. |
| `telegram_chat_id` | varchar(24) | no | Aquí llegan los avisos (foto, texto y enlace). |
| `role_label` | varchar(16) | no | valores: JEFE_FUNDO, SUPERVISOR_ZONA, OTRO |
| `user_id` | uuid | sí | FK → `users` (SET_NULL); Cuenta de la web con la que abre el enlace del caso |
| `opt_in_at` | timestamp with time zone | sí | Fecha en que aceptó recibir avisos |
| `active` | boolean | no | por defecto True |
| `created_at` | timestamp with time zone | no | por defecto now() |

- CHECK `notification_recipients_role_label_valido`: `role_label IN ('JEFE_FUNDO', 'SUPERVISOR_ZONA', 'OTRO')`

#### `notifications`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | uuid | no | por defecto uuid4() |
| `case_id` | uuid | no | FK → `review_cases` (PROTECT) |
| `review_id` | uuid | sí | FK → `human_reviews` (PROTECT) |
| `recipient_id` | bigint | no | FK → `notification_recipients` (PROTECT) |
| `channel` | varchar(10) | no | por defecto 'TELEGRAM' |
| `kind` | varchar(20) | no | valores: CASO_CONFIRMADO, CASO_CONFIRMADO_IA; por defecto 'CASO_CONFIRMADO' |
| `recipient_name` | varchar(150) | no |  |
| `recipient_phone` | varchar(16) | no |  |
| `recipient_chat` | varchar(24) | no |  |
| `status` | varchar(16) | no | valores: NO_APLICA, PENDIENTE_ENVIO, ENVIADO, ERROR_ENVIO; por defecto 'PENDIENTE_ENVIO' |
| `attempts` | smallint | no | por defecto 0 |
| `available_at` | timestamp with time zone | no | por defecto now() |
| `locked_until` | timestamp with time zone | sí |  |
| `locked_by` | varchar(80) | no |  |
| `provider_message_id` | varchar(120) | no |  |
| `sent_at` | timestamp with time zone | sí |  |
| `error` | text | no |  |
| `created_at` | timestamp with time zone | no | por defecto now() |

- UNIQUE `aviso_unico_por_decision`: `(review, recipient)`
- UNIQUE `aviso_ia_unico_por_caso`: `(case, recipient) WHERE review IS NULL`
- CHECK `notifications_kind_valido`: `kind IN ('CASO_CONFIRMADO', 'CASO_CONFIRMADO_IA')`
- CHECK `notifications_status_valido`: `status IN ('NO_APLICA', 'PENDIENTE_ENVIO', 'ENVIADO', 'ERROR_ENVIO')`
- Índice `aviso_cola_idx`: `(status, available_at)`

### `auditoria` — Auditoría

#### `audit_events`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `entity_type` | varchar(40) | no |  |
| `entity_id` | varchar(64) | no |  |
| `action` | varchar(40) | no |  |
| `user_id` | uuid | sí | FK → `users` (SET_NULL) |
| `timestamp` | timestamp with time zone | no | por defecto now() |
| `before` | jsonb | sí |  |
| `after` | jsonb | sí |  |
| `trace_id` | varchar(40) | no |  |

- Índice `auditoria_entidad_idx`: `(entity_type, entity_id)`
- Índice `auditoria_fecha_idx`: `(timestamp)`

### `auth` — Técnicas de Django: permisos

#### `auth_group`

Groups are a generic way of categorizing users to apply permissions, or some other label, to those users. A user can belong to any number of groups. A user in a group automatically has all the permissions granted to that group. For example, if the group 'Site editors' has the permission can_edit_home_page, any user in that group will have that permission. Beyond permissions, groups are a convenient way to categorize users to apply some label, or extended functionality, to them. For example, you could create a group 'Special users', and you could write code that would do special things to those users -- such as giving them access to a members-only portion of your site, or sending them members-only email messages.

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | integer | no |  |
| `name` **UNIQUE** | varchar(150) | no |  |

#### `auth_group_permissions`

Tabla puente (muchos a muchos) creada por Django.

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | integer | no |  |
| `group_id` | integer | no | FK → `auth_group` (CASCADE) |
| `permission_id` | integer | no | FK → `auth_permission` (CASCADE) |

- UNIQUE `(unique_together)`: `(group, permission)`

#### `auth_permission`

The permissions system provides a way to assign permissions to specific users and groups of users. The permission system is used by the Django admin site, but may also be useful in your own code. The Django admin site uses permissions as follows: - The "add" permission limits the user's ability to view the "add" form and add an object. - The "change" permission limits a user's ability to view the change list, view the "change" form and change an object. - The "delete" permission limits the ability to delete an object. - The "view" permission limits the ability to view an object. Permissions are set globally per type of object, not per specific object instance. It is possible to say "Mary may change news stories," but it's not currently possible to say "Mary may change news stories, but only the ones she created herself" or "Mary may only change news stories that have a certain status or publication date." The permissions listed above are automatically created for each model.

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | integer | no |  |
| `name` | varchar(255) | no |  |
| `content_type_id` | integer | no | FK → `django_content_type` (CASCADE) |
| `codename` | varchar(100) | no |  |

- UNIQUE `(unique_together)`: `(content_type, codename)`

### `admin` — Técnicas de Django: panel /gestion/

#### `django_admin_log`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | integer | no |  |
| `action_time` | timestamp with time zone | no | por defecto now() |
| `user_id` | uuid | no | FK → `users` (CASCADE) |
| `content_type_id` | integer | sí | FK → `django_content_type` (SET_NULL) |
| `object_id` | text | sí |  |
| `object_repr` | varchar(200) | no |  |
| `action_flag` | smallint | no | valores: 1, 2, 3 |
| `change_message` | text | no |  |

### `contenttypes` — Técnicas de Django

#### `django_content_type`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | integer | no |  |
| `app_label` | varchar(100) | no |  |
| `model` | varchar(100) | no |  |

- UNIQUE `(unique_together)`: `(app_label, model)`

### `sessions` — Técnicas de Django: sesión web

#### `django_session`

Django provides full support for anonymous sessions. The session framework lets you store and retrieve arbitrary data on a per-site-visitor basis. It stores data on the server side and abstracts the sending and receiving of cookies. Cookies contain a session ID -- not the data itself. The Django sessions framework is entirely cookie-based. It does not fall back to putting session IDs in URLs. This is an intentional design decision. Not only does that behavior make URLs ugly, it makes your site vulnerable to session-ID theft via the "Referer" header. For complete documentation on using Sessions in your code, consult the sessions documentation that is shipped with Django (also available on the Django web site).

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `session_key` **PK** | varchar(40) | no |  |
| `session_data` | text | no |  |
| `expire_date` | timestamp with time zone | no |  |

### `token_blacklist` — Técnicas de Django: tokens de la app

#### `token_blacklist_blacklistedtoken`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `token_id` **UNIQUE** | bigint | no | FK → `token_blacklist_outstandingtoken` (CASCADE) |
| `blacklisted_at` | timestamp with time zone | no | se llena al crear |

#### `token_blacklist_outstandingtoken`

| Columna | Tipo PostgreSQL | Nulo | Notas |
|---|---|---|---|
| `id` **PK** | bigint | no |  |
| `user_id` | uuid | sí | FK → `users` (SET_NULL) |
| `jti` **UNIQUE** | varchar(255) | no |  |
| `token` | text | no |  |
| `created_at` | timestamp with time zone | sí |  |
| `expires_at` | timestamp with time zone | no |  |

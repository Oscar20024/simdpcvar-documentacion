# Evidencias para la presentación final (lo que se resolvió el 05/12)

Estado al **05/12/2026, 23:30 Lima**. Resuelve los pendientes «Hoy» de [`15-presentacion-final-pedidos-del-docente.md`](15-presentacion-final-pedidos-del-docente.md): **PF-02** (versión 1 vs actual), **PF-03** (herramientas de software), **control de cambios SC → commit**, **controles de seguridad**, **resumen del despliegue** y **PF-06** (riesgos reales de desarrollo y despliegue). El **PF-01** (historial de la API) quedó en el manual de Jira (paso 17.7). Cada tabla dice de dónde sale el dato, para poder mostrarlo si el docente lo pide.

---

## A. Versión 1 frente a la versión actual (PF-02) — puntos 1 y 7 del docente

**Cómo explicarlo:** «La primera versión (Deployment V1) usaba una arquitectura más pesada que no cabía en el presupuesto ni en el tiempo del piloto. Con la SC-01 la simplificamos y desde ahí cada cambio quedó registrado en una versión, con su decisión de diseño (ADR) y su solicitud de cambio.»

| Aspecto | Deployment V1 (cap. 13.5, antes del 22/09/2026) | Versión actual (web v1.6.3 · app 0.6.2) | Justificación |
|---|---|---|---|
| Backend | Spring Boot (API REST) | Django 5.2 + Django REST Framework (`/api/v1`, JWT) | SC-01 |
| Web | Angular (pruebas locales) | Django Templates + HTMX + Leaflet (sin frameworks de JavaScript) | SC-01 |
| Base de datos | PostgreSQL tradicional | Supabase PostgreSQL 17.11 (41 tablas, RLS y REVOKE; solo Django se conecta) | SC-01, SC-07 |
| Fotos | Amazon S3 | Cloudinary (subida directa desde el celular con ticket firmado; fotos privadas; miniaturas) | SC-01 |
| Cola e IA | RabbitMQ + microservicio Python | Worker Django con cola en la tabla `ai_tasks` (`FOR UPDATE SKIP LOCKED`) y YOLO26n en ONNX | SC-01, SC-07 |
| Avisos | WhatsApp Cloud API (diseño) | Telegram Bot API con foto, lugar y «Cómo llegar» | SC-02 |
| App | Compilación de desarrollo de Expo | APK de Expo EAS 0.6.2 (offline con SQLite, 3 celulares: controlador y 2 cámaras; pantalla Soporte) | SC-04, SC-05 |
| Despliegue | Docker en un VPS de prueba | VPS Hostinger con Docker Compose + Traefik (HTTPS Let's Encrypt), `git pull` + `actualizar.sh` | SC-07 |
| Seguridad | JWT básico | Bloqueo de ingreso, sesiones de 8 h, JWT de 15 min con rotación, roles, celulares revocables, cabeceras de seguridad, auditoría de solo inserción (sección D) | v1.0–v1.6 |
| Soporte | — | Jira Service Management: portal, INC y SOL, SLA, 8 reglas, monitor externo (UptimeRobot) | 14.7.10 |
| Respaldo y logs | — | Respaldo semanal con prueba de restauración (CP-W68) y logs de 12 semanas | 05/12/2026 |

**Línea de versiones de la plataforma web** (fuente: `docs/REPORTE_AVANCE.md` del repo web):

| Versión | Fecha | Qué agregó | Decisión |
|---|---|---|---|
| v1.0 | 05/10/2026 | Base completa: datos, API de la app, web de revisión, worker de IA, diagnóstico | MAESTRO_WEB |
| v1.1–v1.2 | 05–07/10 | Seguridad de la base, alta de cuentas, catálogos | ADR-W-004/005/006 |
| v1.3 | 08/10 | Alertas automáticas de la IA, mapa satelital, «Ubicar plaga» | ADR-W-007 |
| v1.3.1–v1.3.3 | 09/10 | Triage de la IA, miniaturas, «Descartadas por la IA», decisión con dos cámaras | ADR-W-008/009 |
| v1.4 / v1.4.1 | 20–30/10 | Segmentos fijos por hilera; pulido de interfaz | ADR-W-010 |
| v1.5 / v1.5.1 | 05/11 | Telegram, papelera de fotos, rediseño | ADR-W-011/012 |
| v1.6 | 14/11 | Ayuda y manuales, auditoría con contexto, cabeceras de seguridad | ADR-W-013 |
| v1.6.1 | 14/11 | Aprobar cuentas de la app sin rol | ADR-W-014 |
| v1.6.2 | 19/11 | «Reportar un problema» → portal de Jira | — |
| v1.6.3 | 07/12 | `/soporte/` para la app y «Código de soporte» en errores y Auditoría | SC-11 |
| Operación | 05/12 | Respaldo semanal y exportación de logs | `deploy/respaldo/` |

**App móvil** (fuente: `docs/CAMBIOS.md` del repo de la app): 0.2.0 → 0.4.0 (03–06/10, sincronización con Django y Cloudinary) → 0.4.1–0.4.6 (06–07/10, correcciones de campo: QR, cámara, 12 MP) → 0.5.0 (08/10, «Ubicar plaga») → 0.5.1 (09/10) → 0.6.0 (20/10, segmentos fijos) → **0.6.1** (29/10, límite de repeticiones).

---

## B. Gestión de herramientas de software (PF-03) — punto 2 del docente

| Herramienta | Para qué | Dónde / versión | Responsable | Evidencia |
|---|---|---|---|---|
| GitHub · repo web | Código de la plataforma (Django) | `agricola-riachuelo-platform`, rama de trabajo `prueba2`; último commit `9d59621` | Project Manager | Historial de commits; `REPORTE_AVANCE.md` |
| GitHub · repo app | Código de la app (Expo/React Native) | `agricola-riachuelo-mobile`, rama `fase4-sincronizacion`; último commit `7a95da6` | Equipo de desarrollo | Commits; `docs/CAMBIOS.md` |
| GitHub · documentación | Contexto, informe, manuales y bitácora | `simdpcvar-documentacion`, rama `main` (público, sin secretos) | Project Manager | `BITACORA.md` |
| Jira Software | Gestión ágil (Scrum: backlog, sprints) | Sitio del equipo, tablero SCRUM «Equipo1» | Scrum Master / PM | Sprints S1–S4 (anexos 55–60) |
| Jira Service Management | Mesa de servicio: INC, SOL, SLA | Sitio de soporte, espacio SOP | Project Manager | Manual de Jira (secciones 1–14) |
| Docker + Docker Compose | Empaquetar y ejecutar web y worker | `deploy/docker-compose.yml`; imagen `riachuelo-plataforma` | Responsable del VPS | `docker compose ps` |
| Traefik | HTTPS y enrutamiento del dominio | Compartido en el VPS | Responsable del VPS | Certificado Let's Encrypt válido |
| Supabase | Base de datos PostgreSQL 17.11 | Proyecto `riachuelo-piloto` (sa-east-1, plan Free) | Responsable de BD | 41 tablas; respaldo del 05/12 |
| Cloudinary | Almacenamiento de fotos | Plan Free, fotos privadas | Responsable de BD | Ticket firmado de subida |
| Expo EAS | Compilar el APK | Perfil `piloto` | Equipo de la app | Enlace de descarga (manual, p. 3) |
| Google Colab + Roboflow | Entrenar el modelo YOLO | Modelo 2026.10-v2 | Equipo de IA | `tools/ia/` del repo web |
| UptimeRobot | Monitoreo externo cada 5 min | `/api/v1/health` | Equipo | Correo DOWN/UP → INC en Jira |
| Telegram Bot API | Avisos al jefe de fundo y supervisor | Bot del sistema | Administrador | Pantalla «Avisos» |

**Cómo se controlan las versiones:** la versión va en el mensaje de cada commit (por ejemplo, «v1.6: …») y en `REPORTE_AVANCE.md` y `CAMBIOS.md`. Mejora recomendada para mostrar «versiones» en GitHub: crear etiquetas (lo hace el PM desde la PC):

```powershell
cd C:\Users\lenovo\Videos\agricola-riachuelo-platform
git tag -a v1.6.2 630e4c5 -m "v1.6.2: Reportar un problema"
git tag -a v1.6.2-op1 9d59621 -m "Respaldo semanal y logs (operación 05/12)"
git tag -a v1.6.3 e71122e -m "v1.6.3: /soporte/ y código de soporte (SC-11)"
git push origin --tags
cd C:\Users\lenovo\Documents\riachuelo-mobile
git tag -a app-0.6.1 7a95da6 -m "App 0.6.1: límite de repeticiones"
git tag -a app-0.6.2 c50f4af -m "App 0.6.2: pantalla Soporte (SC-11)"
git push origin --tags
```

> Antes de etiquetar la app, confirmar el commit de 0.6.1 con `git log --oneline -5` (ver la nota de la sección C).

---

## C. Control de cambios: RFC (SC) → decisión → versión → commit — punto 9 del docente

**Cómo explicarlo:** «Cada cambio importante nace como una solicitud de cambio (RFC) en formato FGPR-410-06 (anexo 37), se registra (anexo 42), se decide en un ADR, se implementa en una versión y queda en un commit de GitHub. Así se puede seguir cualquier cambio desde el pedido hasta el código.»

| RFC | Cambio | Decisión de diseño | Versión | Commit (fecha) | Pruebas | Estado de la RFC |
|---|---|---|---|---|---|---|
| SC-01 | Arquitectura Django + Supabase + Cloudinary (en vez de Spring Boot, Angular, RabbitMQ y S3) | ADR-W-001, ADR-W-003; app ADR 0001 | Web v1.0 · app 0.2.0 | Primer commit de la app `22f7b48` (02/10) | 309 web · 164 app | **Aprobada** (25/09) |
| SC-02 | Avisos por Telegram en vez de WhatsApp | ADR-W-011 | v1.5 · v1.5.1 | `9ef42e5` · `994de52` (05/11) | CP-W12, W21, W25, W26 | Pendiente de revisión |
| SC-03 | Confirmación automática por la IA y «Posible plaga» | ADR-W-007/008/009 | v1.3 · v1.3.1 · umbral 2/3 cajas | `a94b73c` (09/10) · `7590182`/`e38e53d` (21/10) | — | Pendiente de revisión |
| SC-04 | Laterales A y B (cobertura bilateral) | app ADR 0004, 0011 | app 0.4.x–0.6.1 | `037b946` (07/10) y siguientes | CP-A09, A16, W18 | Pendiente de revisión |
| SC-05 | Límite de repeticiones por calidad de imagen | app ADR 0012 | app 0.6.1 (29/10) | `7a95da6` (30/10)* | CP-A10, A11 | Pendiente de revisión |
| SC-06 | Aclaración de RF06, RNF03 y RNF07 | — (solo documento) | — | — | — | Pendiente de revisión |
| SC-07 | Ajustes de la Tabla 30 (sin Supabase Auth, PostGIS, FastAPI, P2P ni iPhone) | — | Octubre | — | — | Pendiente de revisión |
| SC-08 | Aprobar cuentas de la app sin elegir rol | ADR-W-014 | v1.6.1 | `630e4c5` (19/11) | CP-W35, W36, A21 | Pendiente de revisión |
| SC-09 | Funciones agregadas en el piloto (Ubicar plaga, segmentos, papelera, ayuda) | ADR-W-007/010/012/013 | v1.3–v1.6 | `9ef42e5` · `97575dc` (14/11) | — | Pendiente de revisión |
| SC-10 | Operación del servicio: soporte en Jira, respaldo semanal, logs, enlace «Reportar un problema» | — | v1.6.2 · operación 05/12 | `630e4c5` · `59094b9` · `9d59621` | CP-W68, CP-J01/J03/J05 | Registrada 07/12 · pendiente de revisión |
| SC-11 | Soporte desde la app (pantalla «Soporte», correo al portal) y «Código de soporte» en la web | ADR-W-015 · app ADR 0013 | v1.6.3 · app 0.6.2 | `8ae7a7a` · `e71122e` (web) · `c50f4af` (app) | CP-A (por definir) | Registrada 07/12 · pendiente de revisión |

\* Commit asignado por fecha y descripción; confirmar con `git log --oneline` en la PC. Lo mismo para las versiones cuyo commit no figura en el historial reciente (v1.3, v1.4): `git log --oneline --grep "v1.3"`.

**Lo que falta (y cómo decirlo con transparencia):** SC-02 a SC-11 están implementadas pero **pendientes de aprobación formal** por el Comité de Control de Cambios. SC-10 y SC-11 quedaron registradas el 07/12 en el Anexo 37 y en el Anexo 42. Acción: llevar SC-02…SC-11 al comité con un acta.

---

## D. Controles de seguridad — punto 6 del docente (incluye «límite del tiempo»)

**Cómo explicarlo:** «Cada operación pasa por al menos un control. Los organizamos según los controles del Anexo A de la ISO/IEC 27001:2022 y los requisitos de OWASP ASVS.» Datos verificados en el código (`config/settings.py`, `api/authentication.py`, `api/permissions.py`, `cuentas/`).

| Control | Cómo está implementado en SIMDPCVAR | Amenaza que mitiga | Referencia | Cómo demostrarlo |
|---|---|---|---|---|
| Política de contraseñas | Mínimo 8 caracteres, letras y números, no comunes, no parecidas al usuario; misma política en la app | Contraseñas débiles | ISO 27001 A.5.17 · ASVS V2 | Intentar crear una contraseña débil |
| Almacenamiento seguro | Hash PBKDF2 (Django); nunca se guarda en texto plano | Robo de la base | A.8.24 · ASVS V2.4 | Tabla `users`: solo el hash |
| Primer ingreso | Cambio de contraseña obligatorio (`must_change_password`) | Contraseña entregada por otra persona | A.5.17 | Cuenta nueva → pide cambio |
| Bloqueo por intentos | Web: 5 intentos fallidos → 15 min bloqueada. API: login 10/min, registro 20/h, renovación 60/min | Fuerza bruta | A.8.5 · ASVS V2.2 | 5 intentos fallidos en vivo |
| **Límite de tiempo de sesión** | Web: **8 h** (una jornada) y se cierra al cerrar el navegador. App: token de acceso de **15 min** y de renovación de 14 días, que rota y se anula al usarse | Sesiones robadas u olvidadas abiertas | A.8.5 · ASVS V3 | Explicar la configuración; la app renueva sola |
| Cookies seguras | `HttpOnly`, `Secure`, `SameSite=Lax`; CSRF en todos los formularios | Robo de sesión, XSS, CSRF | ASVS V3.4 | Herramientas del navegador → Cookies |
| Roles y permisos | 4 roles; cada vista web exige un permiso; la API valida el rol (403 `ROLE_NOT_ALLOWED`) | Acceso indebido | A.5.15 · A.8.2 · ASVS V4 | Supervisor sin botón «Decidir» (manual web, captura 10) |
| Endpoints protegidos | Toda la API exige JWT + identificador del celular; celular revocado → 403 `DEVICE_REVOKED` | Uso de la API por terceros o con un celular robado | A.8.3 · ASVS V4 | `curl -i https://monitoreo.agricolariachuelo.org/api/v1/auth/me` sin token → 401 |
| Transporte cifrado | HTTPS obligatorio, HSTS de 1 año, redirección a HTTPS | Espionaje en la red | A.8.24 · ASVS V9 | Candado del navegador |
| Cabeceras de seguridad | CSP, `X-Frame-Options: DENY`, `nosniff`, `Referrer-Policy` (v1.6) | Clickjacking, inyección | A.8.9 · ASVS V14 | `curl -I https://monitoreo.agricolariachuelo.org` |
| Base de datos cerrada | Solo Django se conecta; RLS y REVOKE bloquean la API pública de Supabase | Acceso directo a los datos | A.8.3 | `11-base-de-datos-supabase.md` (seguridad) |
| **Historial de credenciales y acciones** | `audit_events` (solo inserción, protegido por trigger): altas, cambios de rol, bloqueos y decisiones; `password_reset_requests`: quién pidió cambiar su contraseña y quién lo atendió; `devices`: última actividad de cada celular | Repudio, cambios no autorizados | A.8.15 · ASVS V7 | Pantalla «Auditoría» de la web |
| Respaldo | Semanal con prueba de restauración (41/41 tablas) | Pérdida de datos | A.8.13 | Manual, sección 18 |
| Registro y monitoreo | Logs con código de soporte (12 semanas); monitor externo cada 5 min | Fallas sin detectar | A.8.15 · A.8.16 | Manual, sección 17 |
| Gestión de incidentes | Jira: INC con prioridad por impacto × urgencia y SLA | Respuesta lenta | A.5.24–A.5.26 | Manual de Jira |
| Gestión de cambios | RFC (SC) → ADR → versión → commit | Cambios sin control | A.8.32 | Sección C |

**Brechas conocidas (decirlas antes de que las pregunten):**
1. No hay **historial de contraseñas** que impida reutilizar las anteriores (PF-09). Si el docente lo pide: guardar los hashes de las últimas 5 y validar al cambiar (v1.6.3, unas 2–3 h con pruebas).
2. No hay cierre por **inactividad** (la sesión web dura 8 h aunque no se use): se puede activar con `SESSION_SAVE_EVERY_REQUEST` y una duración menor (por ejemplo, 30 min de inactividad).
3. Cortafuegos del VPS (UFW) apagado y red de Supabase abierta a cualquier IP (P-20).

---

## E. Despliegue: resumen para la presentación — punto 7 del docente

**Cómo explicarlo:** «El servidor central corre en un VPS en la nube, en contenedores Docker. Desplegar una versión nueva es repetible: se sube el código a GitHub, en el VPS se hace `git pull` y se ejecuta un script que guarda los logs, reconstruye, aplica las migraciones, espera a que la web esté sana y ejecuta el diagnóstico.»

| Tema | Detalle | Fuente |
|---|---|---|
| Nube | VPS Hostinger KVM 1 (1 vCPU, 3,8 GB, Ubuntu 24.04), compartido; Supabase PostgreSQL 17.11 (sa-east-1); Cloudinary; Telegram; dominio `monitoreo.agricolariachuelo.org` | `12-…` §1–§5 |
| Componentes | `riachuelo-web-1` (gunicorn: 2 procesos × 4 hilos, tope 0,8 CPU / 700 MB) y `riachuelo-worker-1` (IA, tope 0,7 CPU / 1,2 GB) detrás de Traefik | `deploy/docker-compose.yml` |
| Versión en producción | Web v1.6.3 (VPS en `e71122e`, 07/12), app 0.6.2 (en instalación), modelo de IA 2026.10-v2 | `08-…` |
| Variables de entorno | `APP_ENV`, `DJANGO_SECRET_KEY`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `PUBLIC_BASE_URL`, `SOPORTE_URL`, `DATABASE_URL`, `DB_SSLMODE`, `CLOUDINARY_URL`, `IA_DETECTOR`, `MODEL_PATH`, `TELEGRAM_BOT_TOKEN`, `PAPELERA_DIAS`, `LOG_LEVEL`, `LOG_SLOW_MS`, `RESPALDO_*` (solo nombres; los valores viven en `.env.piloto` del VPS, fuera de git) | `deploy/env.piloto.plantilla` |
| Proceso | PC: 3 validaciones de Django + commit + push → VPS: `git pull && bash deploy/actualizar.sh` (exporta logs, construye, migra, espera *healthy*, ejecuta `diagnostico`) | `12-…` §6 |
| Validaciones | `manage.py check`, `makemigrations --check`, `manage.py test` (309 pruebas) antes de subir; *healthcheck* cada 30 s; `/api/v1/health`; UptimeRobot | W-24, manual §16 |
| Bitácora | `BITACORA.md` (operación), `REPORTE_AVANCE.md` (versiones), historial de GitHub | — |

**Errores que aparecieron al desplegar y cómo se resolvieron:**

| Error | Causa | Solución |
|---|---|---|
| `collectstatic` fallaba al construir | `leaflet.js` apuntaba a un mapa de fuente inexistente | Se quitó la referencia |
| No se encontraba la red de Traefik | Traefik corre en modo host | `instalar.sh` crea la red `riachuelo-proxy` |
| Error de Cloudinary al arrancar | Se pegó el texto de ejemplo en `CLOUDINARY_URL` | Valor real `cloudinary://…` |
| Certificado HTTPS sin emitir (05/10, 26 min) | El DNS aún no apuntaba al VPS | Recrear la web cuando el registro A estuvo activo |
| La web no pasaba a *healthy* | `DATABASE_URL` mal formada (puerto 6543, comillas) o Supabase pausado | Pooler de sesión (5432); reanudar Supabase |
| `manage.py respaldo` no funcionaba | La imagen no trae `pg_dump` y su disco es de solo lectura | Respaldo en contenedor efímero `postgres:17-alpine` (05/12) |
| Logs no se exportaban (05/12) | `--since 7d` no es válido en Docker | `--since 168h` (`9d59621`) |

---

## F. Riesgos reales de desarrollo y despliegue (PF-06) — punto 3 del docente

Complementa el registro de riesgos del plan (anexos 29–30: R-01 conectividad, R-02 resistencia al cambio, R-03 precisión de la IA, R-04 soporte físico…). Estos son los riesgos que **sí ocurrieron o se detectaron** durante el desarrollo y el despliegue, con la respuesta aplicada.

| Código | Riesgo | ¿Ocurrió? | Impacto | Respuesta aplicada | Estado |
|---|---|---|---|---|---|
| RD-01 | Borrar evidencia con la limpieza automática sin un modelo de IA entrenado | Sí (20/10): **246 fotos de campo perdidas** | Alto | Papelera de fotos con días de gracia (v1.5, ADR-W-012); limpieza solo con modelo activo | Mitigado |
| RD-02 | Afectar a otros sistemas del VPS compartido | Sí (01/11): un `pkill` por usuario detuvo otros contenedores | Alto | Regla: solo `/srv/riachuelo` y `riachuelo-*`; nunca `pkill -u` ni `prune -a` (`12-…` §4) | Mitigado |
| RD-03 | Falla del certificado HTTPS al publicar | Sí (05/10, 26 min) | Medio | Verificar DNS antes; monitor externo | Cerrado |
| RD-04 | Pérdida de la base (Supabase Free sin respaldos y con pausa) | Detectado (04/12) | Muy alto | Respaldo semanal con prueba de restauración y copia fuera del VPS (05/12) | Mitigado; falta automatizar la copia externa |
| RD-05 | Perder los logs al actualizar (Docker los borra al recrear) | Sí (05/12, por el error `--since 7d`) | Medio | Exportación antes de cada actualización, corregida en `9d59621` | Mitigado |
| RD-06 | Cámaras desconectadas si el controlador pasa a segundo plano | Sí (pruebas de campo, octubre) | Medio | Mantener la app del controlador en pantalla; aviso en el manual | Aceptado (pendiente técnico) |
| RD-07 | Precisión baja del modelo de IA (recall ≈ 11 % por caja) | Sí | Alto | La IA solo **sugiere**; el especialista decide; modelo v3 con 150–200 fotos propias | Abierto |
| RD-08 | Celulares con versiones distintas de la app | Riesgo | Medio | La vinculación exige la misma versión; APK único por enlace | Mitigado |
| RD-09 | Romper la app al cambiar la API | Riesgo | Alto | No se quitan ni renombran campos de `/api/v1`; campos nuevos opcionales | Mitigado |
| RD-10 | Saturar la única vCPU (otro sistema pesado los lunes 07:00) | Riesgo | Medio | Topes de CPU y RAM por contenedor; no desplegar los lunes 07:00–08:00 | Mitigado |
| RD-11 | Ingreso sin internet lento en celulares de gama baja (≈ 9,7 s en Galaxy A03) | Sí | Bajo | Calibrar el costo del hash local | Abierto |
| RD-12 | Exponer secretos en el repositorio público | Riesgo | Muy alto | `.env` fuera de git; la documentación oculta IP, correos y claves | Mitigado |

**Cómo explicarlo:** «Los riesgos del plan se cumplieron en parte, sobre todo la conectividad y la precisión de la IA, y aparecieron otros propios del desarrollo y del despliegue. Cada uno dejó una respuesta concreta en el sistema o en el procedimiento, y una lección aprendida.»

---

## G. Historial y catálogo de la API (PF-01) — puntos 1 y 8 del docente

Cada llamada a estos servicios queda en el log del servidor (método, ruta, resultado, milisegundos, usuario o celular y código de soporte) durante 12 semanas; los comandos para consultarlo están en el manual de Jira, paso **17.7**. La descripción técnica completa (OpenAPI) se obtiene en `https://monitoreo.agricolariachuelo.org/api/v1/schema`.

| Servicio (`/api/v1/…`) | Para qué | Quién lo usa |
|---|---|---|
| `health` | Saber si el sistema está en línea | Docker, UptimeRobot |
| `auth/register` · `auth/login` · `auth/refresh` · `auth/logout` | Pedir cuenta, ingresar, renovar el token, salir | App |
| `auth/me` · `auth/change-password` · `auth/password-reset-requests` | Perfil, cambio de contraseña, pedido de cambio | App |
| `mobile/bootstrap` | Descargar catálogos (lotes, hileras, segmentos, configuración) | App (controlador) |
| `mobile/pest-reports` | Alertas para «Ubicar plaga» | App (operador y especialista) |
| `mobile/deleted-captures` | Saber qué fotos borró el administrador | App |
| `sessions` · `sessions/{id}/passes` · `…/sequences/batch` · `…/incidents/batch` | Sincronizar sesiones, pasadas, secuencias de fotos e incidencias | App (controlador) |
| `captures/{id}/upload-ticket` · `captures/upload` · `captures/{id}` | Permiso firmado para subir la foto a Cloudinary y confirmar la subida | App |
| `schema` | Documentación OpenAPI | Equipo |

**Cómo explicarlo:** «La API tiene 19 servicios versionados (`/api/v1`). La salud, la documentación y los servicios de acceso a la cuenta (registro, ingreso, renovación y pedido de cambio de contraseña) funcionan sin sesión iniciada; todos los demás exigen token y un celular autorizado. Cada llamada queda registrada con un código de soporte que también guarda el celular, así que un error de sincronización se puede seguir de punta a punta.»

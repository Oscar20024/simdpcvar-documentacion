# Presentación final: qué pide el docente y cómo lo cubre SIMDPCVAR

Estado al **05/12/2026, 23:00 Lima**. Origen: la lista que el docente dictó para la presentación final (captura del chat del equipo, 05/12, 19:26–20:00). Este archivo traduce cada punto a **qué quiere ver el docente**, **qué ya tenemos** (con la fuente), **qué falta** y **cuánto demora**. Los pendientes nuevos se numeran **PF-01…PF-11** y se agregan a la lista única de `13-como-continuar-el-trabajo.md` §3.

> **Idea central del docente.** No pide funciones nuevas: pide **demostrar con evidencia que el sistema se gestiona como un servicio de TI real**: que está planificado (PMBOK), que sus riesgos se conocen, que cumple niveles de servicio medibles, que los datos son íntegros, que es seguro, que se despliega de forma controlada, que las solicitudes se atienden con trazabilidad, que los cambios se controlan y que se conoce su capacidad. En cada punto espera **ver algo en vivo o un documento con datos**, no solo la explicación. La mejor estrategia: para cada punto, **una diapositiva + una evidencia** (pantalla, comando, tabla o documento).

Leyenda de esfuerzo: **Hoy** = solo reunir evidencia que ya existe (≤ 1 h) · **Corto** = 2–4 h de trabajo nuevo · **Largo** = más de un día o requiere prueba en campo.

---

## Resumen

| # | Punto del docente | Cobertura actual | Esfuerzo | Prioridad hoy |
|---|---|---|---|---|
| 1 | Versión 1 vs actual · solicitud de servicio · historial de APIs | Alta | Hoy | ✔ |
| 2 | Planificación PMBOK: herramientas (GitHub y versiones), roles, arquitectura, infraestructura | Alta (falta 1 tabla y 1 diagrama actualizado) | Hoy + Corto | ✔ |
| 3 | Gestión de riesgos: prototipo vs sistema (navegación, formularios, componentes) y riesgos de desarrollo y despliegue | Media | Corto | Parcial |
| 4 | SLA: optimización de imagen, velocidad de página, KPI, página responsiva | Media (falta medir) | Corto | Parcial |
| 5 | Integración con la base de datos: esquema físico, relaciones, restricciones, API, front, persistencia | Alta | Hoy + Corto (diagrama real) | ✔ |
| 6 | Gestión de seguridad (+ «límite del tiempo») | Alta (falta historial de contraseñas) | Hoy (evidencia) / Corto (mejora) | ✔ |
| 7 | Servicio de despliegue: bitácora, diagrama back/front, rendimiento, nube, variables, errores, pruebas, v1 vs nueva | Alta | Hoy | ✔ |
| 8 | Gestión de solicitudes de servicio: mecanismo, registros, tipo de acceso, estados, logs | Alta (falta demostrar una SOL completa) | Hoy + Corto | ✔ |
| 9 | Control de cambios: commits y RFC | Alta | Hoy | ✔ |
| 10 | Rendimiento: usuarios simultáneos, CPU/RAM, falla de un celular al tomar foto o del controlador | Media (falta prueba de carga) | Corto / Largo | Parcial |

> **Actualización 05/12, 23:45:** lo marcado «Hoy» ya está hecho en [`16-evidencias-presentacion-final.md`](16-evidencias-presentacion-final.md) (PF-01 a PF-03, PF-06, control de cambios, controles de seguridad y despliegue) y en el manual de Jira (pasos 17.7 y 17.8).

**Para hoy (mitad del trabajo):** puntos 1, 7, 9, 5, 6, 2 y 8 se arman con evidencia que ya existe. **Siguientes días:** 3 (prototipo vs sistema), 4 (mediciones de velocidad e imágenes), 10 (prueba de carga) y las mejoras de seguridad.

---

## 1. «1 versión – tener solicitud servicio – historial de APIs»

**Qué quiere ver.** Que el sistema evolucionó de una primera versión a la actual de forma controlada; que existe un canal formal para pedir servicios; y que las llamadas a la API quedan registradas.

**Ya tenemos.**
- Versión 1 vs actual: `docs/REPORTE_AVANCE.md` del repo web (v1.0 → v1.6.2, con fecha y ADR de cada versión), `docs/CAMBIOS.md` de la app (0.2.0 → 0.6.1), anexos **AT-14 «Deployment v1»** (anexo 75) y **AT-15 «Deployment final»** (anexo 76); historia breve en `08-…` «Historia breve».
- Solicitud de servicio: portal de Jira con **SOL-01…SOL-08** (14.2 del informe; `06-…`).
- Historial de APIs: cada llamada `/api/v1/…` queda en el log del servidor (método, ruta, resultado, ms, usuario o celular, código de soporte), guardado 12 semanas; el celular guarda el mismo código de soporte (30 días). Comandos en el manual de Jira, sección 17, y en la respuesta del 05/12 19:20 (ver PF-01).

**Falta.**
- **PF-01 (Hoy):** agregar al manual el paso 17.7 «Historial de llamadas a la API» (comandos `grep "/api/v1/"`, por celular y con error) y la lista de endpoints (`/api/v1/schema` de drf-spectacular → captura de la documentación OpenAPI).
- **PF-02 (Hoy):** una tabla «v1.0 vs v1.6.2» de una página (funciones, arquitectura, despliegue, seguridad) a partir de `REPORTE_AVANCE.md` y los anexos 75–76.

## 2. Planificación del proyecto (PMBOK): herramientas, roles, arquitectura e infraestructura

**Qué quiere ver.** Que la planificación no es solo un documento: que las **herramientas de software** se gestionaron (repositorios, ramas, versiones), que cada **rol** sabe qué le toca, y que la **arquitectura e infraestructura** planificadas coinciden con lo que corre.

**Ya tenemos.**
- PMBOK completo en anexos AP-01…AP-46 (acta, alcance, EDT, cronograma, costos, calidad, organigrama AP-24, matriz RAM AP-25, roles AP-26, comunicaciones, riesgos, cambios).
- Herramientas: 3 repositorios en GitHub (web `prueba2`, app `fase4-sincronizacion`, documentación `main`), Jira Software (SCRUM) para el desarrollo y Jira Service Management (SOP) para el soporte, Expo EAS para el APK, Docker, Supabase, Cloudinary, UptimeRobot (`13-…` §1).
- Arquitectura: capítulo 8 (capas, componentes, despliegue) y `03-arquitectura-y-tecnologias.md`; infraestructura: `12-vps-y-despliegue.md`.

**Falta.**
- **PF-03 (Hoy):** tabla «Gestión de herramientas de software»: herramienta, para qué, quién la administra, versión, dónde está la evidencia (commits, tags, releases).
- **PF-04 (Corto):** diagrama de arquitectura e infraestructura **actualizado al sistema real** (Telegram en vez de WhatsApp, sin PostGIS ni FastAPI, VPS con Traefik, Supabase, Cloudinary, UptimeRobot, Jira). Varios diagramas del capítulo 8 quedaron desactualizados (`06-figuras/` sección «Vigencia»).
- Recomendación: crear **etiquetas de versión** (git tag `v1.6.2`, `app-0.6.1`) para mostrar «versiones» en GitHub; hoy las versiones están en los mensajes de commit.

## 3. Gestión de riesgos: prototipo y riesgos de desarrollo y despliegue

**Qué quiere ver.** Dos cosas: (a) que se **validó el prototipo contra el sistema construido** (mapa de navegación, formularios, diseño coherente, componentes) para reducir el riesgo de construir algo distinto a lo acordado; (b) que se conocen los **riesgos reales** que aparecieron al desarrollar y desplegar, y cómo se respondió.

**Ya tenemos.**
- Prototipo: wireframes y mockups del capítulo 9 (`06-figuras/informe-principal/img22…img40`) y el proyecto de Figma Make «Phytosanitary Vineyard Monitoring System».
- Sistema real: manuales v1.6.2 con capturas de cada pantalla (web 32, app 35).
- Riesgos: anexos AP-29…AP-31 y AP-42 (informe de monitoreo de riesgos).
- Riesgos que ya ocurrieron (lecciones): 246 fotos perdidas con la limpieza sin modelo entrenado (20/10); caída de otros contenedores por un `pkill` (01/11); falla del certificado HTTPS (05/10, 26 min); exportación de logs con `--since 7d` (05/12); Supabase Free sin respaldos y con pausa; cámaras que se desconectan si el controlador pasa a segundo plano; VPS compartido con 1 vCPU.

**Falta.**
- **PF-05 (Corto):** mapa de navegación de la web y de la app (árbol de pantallas) y tabla **«Prototipo vs implementado»**: pantalla del prototipo → pantalla real → coincide / cambió (motivo y SC que lo justifica).
- **PF-06 (Hoy/Corto):** registro de riesgos de **desarrollo y despliegue** actualizado con los riesgos reales de arriba: probabilidad, impacto, respuesta aplicada y estado.
- Acceso a Figma: el conector funciona con la cuenta del PM, pero el archivo de Make necesita permiso de edición (o exportar el código o capturas).

## 4. SLA: optimización de imagen, velocidad de página, KPI y página responsiva

**Qué quiere ver.** Que los niveles de servicio se **miden con números**, también desde el punto de vista del usuario: cuánto tarda una página, cuánto pesan las imágenes y si la web funciona en el celular.

**Ya tenemos.**
- SLA y KPI definidos: 14.7 (SLA-01…SLA-09) y 14.8 (KPI-01…KPI-18) del informe; metas por prioridad configuradas en Jira.
- Velocidad: RNF-W01 «toda pantalla < 1,5 s»; el log marca **LENTA** toda petición que pase de 1,5 s (`LOG_SLOW_MS = 1500`). Ejemplo del 05/12: página de inicio en 462 ms.
- Imágenes: la app toma la foto en 12 MP a JPEG 85 y la sube directo a Cloudinary; la web usa **miniaturas** (ADR-W-008) en lugar de la foto completa.
- Responsiva: la web funciona en el celular (capturas 31 y 32 del manual web: bandeja y revisión de un caso en celular).

**Falta.**
- **PF-07 (Corto):** medición con **Lighthouse / PageSpeed Insights** (móvil y escritorio) de las pantallas principales (ingreso, panel, bandeja, caso), con puntaje de rendimiento, LCP y peso de la página; y una tabla «peso de la foto original vs miniatura». Con eso se calcula el KPI de velocidad.
- Resumir en una tabla «SLA / KPI → meta → valor medido → fuente».

## 5. Integración con la base de datos

**Qué quiere ver.** El **esquema físico real** (tablas, relaciones, restricciones), cómo llegan los datos de la API y del front a la base, y **pruebas de que los datos persisten** correctamente.

**Ya tenemos.**
- `11-base-de-datos-supabase.md`: 41 tablas con diccionario completo generado de los modelos, restricciones (CHECK, UNIQUE, claves foráneas), trigger de auditoría de solo inserción, seguridad (RLS sin políticas y REVOKE a `anon`/`authenticated`). Diseño: capítulo 10 y ADR-W-004 (integridad en la base).
- Flujo: app → API `/api/v1` (Django) → PostgreSQL; la web usa el ORM de Django; nadie más se conecta.
- Persistencia: 309 pruebas de la web y 164 de la app; **prueba de restauración del 05/12**: 41/41 tablas, filas clave y trigger presentes (CP-W68).

**Falta.**
- **PF-08 (Corto):** diagrama entidad-relación **generado del esquema real** (no el del informe, que tiene diferencias) y una demostración de persistencia: crear un registro desde la web o la app y verlo en la base o en la Auditoría.

## 6. Gestión de seguridad (+ «límite del tiempo»)

**Qué quiere ver.** Que **toda operación está protegida**, con mecanismos concretos: contraseñas, roles, endpoints protegidos, sesiones con tiempo límite e historial; y que los procedimientos se adecuan a controles (por ejemplo ISO 27001 o las buenas prácticas de OWASP).

**Ya tenemos** (verificado en el código, `config/settings.py`, `api/`, `cuentas/`).

| Control | Cómo está implementado |
|---|---|
| Contraseñas | Mínimo 8 caracteres, letras y números, no comunes, no parecidas al usuario; guardadas con hash PBKDF2 (Django); cambio obligatorio en el primer ingreso (`must_change_password`) |
| Bloqueo por intentos | Web: 5 intentos fallidos → bloqueo de 15 minutos. API: login 10/min, registro 20/h, renovación 60/min |
| **Límite de tiempo (sesiones)** | Web: la sesión dura **8 horas** (una jornada) y se cierra al cerrar el navegador. App: token de acceso de **15 minutos** y de renovación de 14 días, que rota y se invalida al usarse |
| Roles | Administrador, Especialista, Supervisor (web) y Operador (app); cada vista web exige un permiso (`@web_view`) y la API valida el rol (403 `ROLE_NOT_ALLOWED`) |
| Endpoints protegidos | Toda la API exige token JWT + identificador del celular; un celular revocado recibe 403 `DEVICE_REVOKED` |
| Cookies y cabeceras | Cookies `HttpOnly`, `Secure` y `SameSite`; HTTPS obligatorio, HSTS de 1 año, CSP, `X-Frame-Options: DENY`, `nosniff` (v1.6) |
| Base de datos | Solo Django se conecta; RLS y REVOKE bloquean la API pública de Supabase |
| Historial | `audit_events` (solo inserción, protegido por trigger) registra quién hizo qué; `password_reset_requests` registra los pedidos de cambio de contraseña y quién los atendió; `devices` guarda la última actividad de cada celular |

**Falta.**
- **PF-09:** «historial de credenciales». **Hoy:** mostrar `password_reset_requests` y la Auditoría (cambios de contraseña, altas, bloqueos). **Corto (código, v1.6.3):** si el docente se refiere a **no reutilizar contraseñas anteriores**, agregar un historial de contraseñas (hashes de las últimas N) con su validador, y un aviso de cierre por inactividad. Confirmar con el docente cuál de las dos espera.
- Tabla de **controles** (control → amenaza → evidencia → norma de referencia, por ejemplo ISO 27001 A.8 / OWASP ASVS) para «adecuar procedimientos por controles».
- Pendiente de infraestructura: encender el cortafuegos (UFW) y limitar la red de Supabase a la IP del VPS (P-20).

## 7. Servicio de despliegue

**Qué quiere ver.** Que el despliegue es un **proceso documentado y repetible**: dónde corre (nube y versión), cómo se configura (variables de entorno), qué errores aparecieron y cómo se resolvieron, cómo se valida (pruebas y rendimiento) y qué cambió entre la primera versión y la nueva.

**Ya tenemos.**
- Bitácora: `BITACORA.md` (desde el 04/12) + `REPORTE_AVANCE.md` (cada versión) + historial de git.
- Nube: VPS Hostinger KVM 1 (1 vCPU, 3,8 GB, Ubuntu 24.04) con Docker y Traefik (HTTPS Let's Encrypt); Supabase PostgreSQL **17.11** (sa-east-1); Cloudinary; Telegram (`12-…`).
- Variables de entorno: `deploy/env.piloto.plantilla` (solo nombres; los valores viven en `.env.piloto` del VPS).
- Errores al desplegar y su solución: `12-…` §9 (certificado, `pkill`, `manage.py respaldo` sin `pg_dump`, `--since 7d`, despliegue en `.tar.gz` → git).
- Validación: `actualizar.sh` espera a que la web esté *healthy* y ejecuta `manage.py diagnostico`; 3 validaciones de Django (W-24) antes de subir; health `/api/v1/health`.
- v1 vs nueva: anexos 75 y 76.
- Respaldo y logs: instalados y probados el 05/12.

**Falta.**
- El diagrama back/front actualizado (PF-04) y la medición de rendimiento (PF-07 / PF-10). Lo demás se arma hoy.

## 8. Gestión de solicitudes de servicio

**Qué quiere ver.** El **mecanismo** para pedir y atender servicios (no solo incidentes): cómo se registra una solicitud, qué tipo de acceso tiene cada quien, qué datos se piden, en qué **estado** está y dónde quedan los **registros y logs**.

**Ya tenemos.**
- Portal de Jira con INC (incidentes) y **SOL-01…SOL-08** (solicitudes: alta de cuenta, cambio de rol, catálogos, etc.), estados con nombres claros para el usuario, colas, SLA y reglas (manual de Jira, secciones 1–12).
- Acceso por rol: el usuario solo ve sus solicitudes en el portal; los agentes, todas.
- En el sistema: las cuentas de la app se **solicitan desde la app** y el administrador las aprueba (SC-08); los pedidos de cambio de contraseña quedan en `password_reset_requests`.
- Registros: Jira (historial y SLA de cada ticket), Auditoría de la web y logs del VPS.

**Falta.**
- **PF-11 (Corto):** demostrar **una SOL de punta a punta** (por ejemplo, SOL «alta de cuenta»): crear desde el portal → atender → aprobar la cuenta en la web → la Auditoría lo registra → cerrar con resolución. Hoy el flujo SOL no tiene la configuración completa del diseño (D-02, D-05): revisar que se pueda cerrar con resolución y que tenga primera respuesta.
- Pendientes de Jira que suman aquí: responder SOP-8 (P-11) y verificar R-05 (P-14).

## 9. Control de cambios (commits y RFC)

**Qué quiere ver.** Que **ningún cambio entra sin control**: cada cambio tiene una solicitud (RFC), se evalúa, se aprueba y queda trazado hasta el commit que lo implementa.

**Ya tenemos.**
- RFC: **SC-01…SC-09** en formato FGPR-410-06 (anexo 37) y su registro (anexo 42); ADR de arquitectura (web ADR-W-001…014, app 0001…0012).
- Commits: historial de GitHub con mensajes por versión (por ejemplo `9d59621`, `59094b9`, `630e4c5`).

**Falta.**
- **Hoy:** tabla de trazabilidad **SC → ADR → versión → commit** (una página). Ejemplo: SC-02 (Telegram) → ADR-W-011 → v1.5/v1.5.1 → `9ef42e5`/`994de52`.
- Aprobación de SC-02…SC-09 por el Comité de Control de Cambios (pendiente desde noviembre). Al menos dejar el acta con la decisión.

## 10. Rendimiento y capacidad

**Qué quiere ver.** Que el equipo **conoce los límites** del sistema: cuántos usuarios soporta a la vez, cuánta CPU y RAM tiene, y qué pasa si falla un componente en el campo.

**Ya tenemos.**
- Capacidad configurada: VPS de 1 vCPU y 3,8 GB compartido; la web tiene tope de 0,8 CPU y 700 MB, con **gunicorn de 2 procesos × 4 hilos (8 peticiones a la vez)**; el worker de IA, 0,7 CPU y 1,2 GB. Usuarios reales del piloto: 10–20 operadores y 3 roles web.
- Falla de un celular (diseño offline, ADR 0002, 0003, 0008, 0011, 0012):
  - todo se guarda primero en el celular (SQLite) y se sincroniza después; si falla la red no se pierde nada;
  - si una **cámara** falla al tomar la foto, el controlador permite repetir con límite (ADR 0012) o seguir con la otra cámara (las dos miran el mismo lateral: doble evidencia);
  - si falla el **controlador**, la sesión queda guardada en su base local hasta sincronizar; riesgo conocido: si la app del controlador pasa a segundo plano, las cámaras se desconectan (pendiente 10 de `08-…`);
  - el cierre de sesión con monitoreo abierto está controlado (ADR 0008).

**Falta.**
- **PF-10 (Corto):** **prueba de carga** (Locust o k6) contra el piloto en un horario sin uso: 10, 25 y 50 usuarios simultáneos, con tiempo de respuesta, errores y CPU/RAM (`docker stats`) → «el sistema soporta N usuarios con respuesta < 1,5 s».
- **(Largo):** prueba de falla en campo: apagar una cámara o el controlador a mitad de una pasada y mostrar que los datos se recuperan.

---

## Plan sugerido

**Hoy (23:00 →):** PF-02, PF-03, tabla SC → commit (punto 9), tabla de controles de seguridad (punto 6), resumen de despliegue (punto 7), PF-01 y PF-06. Todo con evidencia que ya existe.

**Próximos días:** PF-07 (Lighthouse e imágenes) → PF-10 (prueba de carga) → PF-05 (prototipo vs sistema y mapa de navegación) → PF-04 y PF-08 (diagramas reales) → PF-11 (SOL de punta a punta) → PF-09 (historial de contraseñas, si aplica).

**Dudas para el docente:** qué entiende por «historial de credenciales» (registro de cambios o no reutilizar contraseñas) y por «límite del tiempo» (expiración de sesión o duración de la exposición).

# Estado actual, versiones y pendientes

Corte de este repositorio: **08/12/2026, 22:05 Lima** (08/12: repo web en `406883d` con el manual de la app actualizado, documentación subida hasta `91b8139`, presentación y guion de la exposición listos en Claude. 07/12: web **v1.6.3** desplegada y app **0.6.2** en GitHub, SC-11; Jira: `support@` → INC, regla R-10 y SOL de punta a punta SOP-10; diagramas y mediciones para la presentación en `07-respuesta-docente-semana-17/`; pasos del propietario en [`17-pasos-pendientes-del-propietario.md`](17-pasos-pendientes-del-propietario.md)). Corte anterior: **05/12/2026, 04:45 Lima** (a las 04:38 se **instaló el respaldo semanal en el VPS** y se aprobó CP-W68; el VPS quedó en `9d59621`. Antes, el 05/12 se aplicó y probó el núcleo mínimo del soporte en Jira, se subió el respaldo automático al repo web (`59094b9`) y se hizo el manual PDF de Jira. **La lista única de pendientes vigentes está en [`13-como-continuar-el-trabajo.md`](13-como-continuar-el-trabajo.md) §3**; bitácora en [`../BITACORA.md`](../BITACORA.md). Estado del sistema al 19/11/2026; el 27/11 se actualizó el informe a la versión de 353 págs. y se transcribieron todas las figuras; el 27–28/11 se prepararon los manuales v1.6.2 y el entregable de auditoría; el 04/12 se agregaron la base de datos, el VPS y la guía de traspaso).

## Qué está ejecutándose ahora

| Pieza | Dónde | Versión / estado |
|---|---|---|
| Web + API `/api/v1` | VPS Hostinger (Docker: contenedores `web` y `worker`, Traefik con HTTPS) en <https://monitoreo.agricolariachuelo.org> | En marcha (`/api/v1/health` → UP). **v1.6.3** desplegada el 07/12 (VPS en `e71122e`; antes **v1.6.2** en `9d59621` (05/12 04:40: `git pull` + `actualizar.sh`, llegan los manuales v1.6.2). Respaldo semanal **instalado** (timer `riachuelo-respaldo`, domingo 03:30 Lima) |
| Worker de IA | Mismo VPS, contenedor `worker` | Modelo **2026.10-v2** (provisional) con triage 2 cajas ≥ 0,70 o 3 ≥ 0,50 |
| Base de datos | Supabase PostgreSQL (proyecto del piloto, plan Free) | En uso; solo Django se conecta |
| Fotos | Cloudinary (plan Free, fotos privadas) | En uso |
| Avisos | Telegram Bot API | En uso (WhatsApp retirado) |
| App móvil | APK en los 3 celulares Android del piloto | **0.6.1** instalada; **0.6.2** compilándose el 07/12 (instalar en los 3, RN-17) |
| Monitoreo externo | UptimeRobot, cada 5 min a `/api/v1/health` | Activo; alertas por correo |
| Mesa de servicio | Jira Service Management Free, espacio SOP, portal «Soporte SIMDPCVAR · Agrícola Riachuelo» | Activo: 3 SLA con calendario «Horario piloto Riachuelo», INC y SOL-01…08, 6 resoluciones, formulario INC con impacto y urgencia, estado «Esperando por el cliente», **8 reglas** (R-01 ×4, R-04, R-05 y 2 del monitor), 5 colas en español, 3 agentes. Detalle: `14-…` «Estado de implementación» y `03-manuales/manual-configuracion-jira-soporte.pdf` |
| Gestión ágil | Jira Software, tablero SCRUM | Activo; algunas historias desactualizadas (WhatsApp) |
| Repositorio de contexto | GitHub `Oscar20024/simdpcvar-documentacion` (público) | Este repositorio |

## Versiones

| Componente | Versión | Notas |
|---|---|---|
| Plataforma web + API | **v1.6.3** en código y desplegada (07/12/2026, `8ae7a7a` · `e71122e`; pruebas portables a Windows `8e7e69a`): `/soporte/` para la app y «Código de soporte» en errores y Auditoría (SC-11, ADR-W-015). Antes: **v1.6.2** (19/11/2026) | v1.6.1 (14/11): aprobar cuentas de la app sin rol (SC-08), manuales con cuentas de prueba. v1.6.2 (19/11): botón «Reportar un problema» al portal de Jira en Ayuda y pie de página (`SOPORTE_URL`). 309 pruebas OK. Subida a GitHub (`630e4c5`) y **desplegada** (verificado el 05/12). El 05/12 se subieron `59094b9` (respaldo semanal, logs y manuales v1.6.2) y `9d59621` (corrección `--since 168h` en la exportación de logs); sin cambios de Python. **Ambos en el VPS** desde el 05/12 04:42 |
| App móvil | **0.6.2** en GitHub (`c50f4af`, 07/12/2026): pantalla Soporte (SC-11, ADR 0013); `npm run validate` 19 grupos / 168 pruebas OK. **0.6.1** (`7a95da6`, 30/10/2026) sigue en los celulares hasta instalar el APK. | CFG-11; SQLite con migraciones 001–005. Sin cambios por v1.6.2 |
| Modelo IA | **2026.10-v2** (provisional) | Activo desde el 21/10/2026 |
| Informe principal | Noviembre 2026 | 353 págs. (PDF); incluye 14.7.10 (Jira) y SC-02 a SC-09, Esri + OpenStreetMap, «soporte» en vez de «prototipo vestible», cámaras A/B y Telegram en RF10. Aún no menciona UptimeRobot ni las reglas automáticas |
| Doc. del sistema | v1.6.1 | Con cuentas de prueba |
| Manuales de usuario | **v1.6.2** (28/11/2026); el 08/12 el manual de la app agrega el recuadro «Pedir soporte desde la app (0.6.2)» en la pág. 35 (repo web, falta desplegar) | Página 3 nueva con enlace de ingreso, cuentas y descarga del APK (Expo) con QR; web 44 págs. y app 36 págs. Ver `10-entregable-de-auditoria-y-manuales-v1-6-2.md` |
| Entregable integrador (auditoría) | 28/11/2026 | Excel del curso con 116 casos de prueba (112 aprobados, 4 pendientes: CP-W68, CP-A12, CP-H01, CP-IA01), RF/RNF/HU/RN, control de cambios y trazabilidad. Texto en `02-…/entregable-integrador-casos-de-prueba.md` |

## Cambios del 05/12/2026, 04:34–04:45 (respaldo instalado en el VPS, CP-W68 aprobado)

- En el VPS (propietario, como root): `git pull` → `59094b9`, `docker pull postgres:17-alpine`, `instalar_respaldo.sh` (timer activo; próximo domingo 06/12 08:30 UTC), primer respaldo manual **OK** (`riachuelo_2026-12-05_0438.dump`, 399 KB, 41 tablas, PostgreSQL 17.11, 8 s) y `probar_restauracion.sh` **OK** (41/41 tablas, filas clave, trigger de auditoría, 0 errores, 22 s): **CP-W68 aprobado**. Después `actualizar.sh` (web healthy, manuales v1.6.2 publicados).
- **Falla encontrada y corregida:** la exportación de logs usaba `--since 7d`, que Docker no acepta; corregido a `--since 168h` en `9d59621` (repo web) y comprobado en el VPS (`2026-12-05_0442_manual.log.gz`). Los logs de web y worker anteriores al despliegue de las 04:40 no se guardaron (la exportación falló antes de recrear los contenedores).
- Revisado: `datasets/` en `/srv/riachuelo` (16 KB, sin seguimiento de git) y el timer `m2099-mantenimiento` de otro sistema del VPS (primer domingo del mes, 08:30 UTC, misma hora que el respaldo): solo borra sus propias imágenes, imágenes colgantes y caché de build; no afecta al respaldo, se mantiene el horario.

## Cambios del 05/12/2026, 04:20–04:30 (manual de Jira y revisión del traspaso)

- Nuevo `03-manuales/manual-configuracion-jira-soporte.pdf` (25 págs.): mapa de zonas de Jira, 22 capturas con marcos rojos y, por cada parte, dónde (enlace), cómo y por qué.
- Revisión completa de la carpeta para el traspaso a una cuenta nueva de IA: lista única de pendientes en `13-…` §3, herramientas y técnicas en `13-…` §7, mensaje de arranque en `13-…` §8; copias de la documentación del repo web actualizadas a `59094b9` en `05-repositorios-de-codigo/plataforma-web/`.

## Cambios del 05/12/2026, desde las 03:40 (Jira: núcleo mínimo aplicado y probado)

- Formulario INC con Componente, Impacto, Urgencia, Fecha y hora y Código de soporte (opcionales, con ayuda) y nombres de estado para el cliente en español.
- Flujo de incidentes con **Esperando por el cliente** (transiciones 131 y 141); SLA de restablecimiento con pausa en Esperando por el cliente y Pending.
- Reglas nuevas: R-01 (4 reglas de prioridad por matriz), R-04 (respuesta del usuario), R-05 (cierre automático diario). Total: 8 reglas activas.
- 5 colas en español. Prueba completa con SOP-9 (cancelado). SOP-8 asignado (falta responder).
- Detalle: `14-…` «Estado de implementación».

## Cambios del 05/12/2026, 00:00–03:40 (Jira aplicado en parte, respaldos y logs listos; lo marcado «aún no» quedó hecho en la entrada de arriba)

- **Jira SOP (aplicado en vivo):** 6 resoluciones (Resuelto = 10000 · Cancelado por el usuario = 10001 · Resuelto con solución temporal · Duplicado · Reclasificado · Sin respuesta del usuario); campos Impacto y Urgencia traducidos y campos nuevos Componente afectado, Fecha y hora en que ocurrió y Código de soporte (traceId) (aún **no** están en el formulario); tipo oculto **INC-MON Alerta por correo** (id 43, aún sin asignar al correo); colas «Todos los abiertos», «Asignados a mí» y «P1 y P2 sin resolver» con `statusCategory` (ya no muestran cancelados). Detalle e ID: `14-…` «Estado de implementación».
- **Diseño de Jira revisado** por un agente revisor independiente (79/100, aprobado con correcciones; hallazgo bloqueante: los campos obligatorios en INC romperían el canal de correo del monitor → tipo INC-MON). Correcciones aplicadas en `14-…` y nueva sección «0. Núcleo mínimo viable».
- **Respaldo semanal automático** (`deploy/respaldo/` del repo web, sin commit): revisado (88/100, sin bloqueantes), corregido y probado en seco con PostgreSQL real. Ver `12-…` §12 y `11-…` §8.
- **Logs:** exportación comprimida semanal y antes de cada `actualizar.sh` (`actualizar.sh` modificado: si la exportación falla, sigue). Explicación de las tres capas en `14-…` §7.
- **Bitácora nueva** en la raíz: [`BITACORA.md`](../BITACORA.md). Toda sesión de trabajo agrega allí su entrada.

## Cambios del 04/12/2026 (solo documentación)

- Nuevos [`11-base-de-datos-supabase.md`](11-base-de-datos-supabase.md) (41 tablas con diccionario completo generado de los modelos, restricciones, seguridad, respaldo y qué no hacer), [`12-vps-y-despliegue.md`](12-vps-y-despliegue.md) (máquina, acceso, Traefik, sistemas vecinos que no se tocan, despliegue, operación, problemas conocidos) y [`13-como-continuar-el-trabajo.md`](13-como-continuar-el-trabajo.md) (dónde está cada cosa, en qué punto quedó y qué hacer primero).
- Nuevo [`14-soporte-jira-incidentes-sla-y-logs.md`](14-soporte-jira-incidentes-sla-y-logs.md): análisis de brechas del Jira real (auditoría del 04/12), ciclo de vida del incidente y de las SOL, 11 resoluciones, formulario INC con matriz impacto × urgencia, 12 automatizaciones dentro del cupo Free (por pasos desde el 03/12/2026), colas y SLA corregidos, integración de respaldos con Jira, las tres capas de logs y el plan de prueba CP-J01–CP-J15. (El 05/12 se aplicó una parte: ver arriba.)
- Revisión completa del repositorio: corregidos el número de tablas (41, no 38), la lista de la API (`/mobile/deleted-captures`, `/schema`), las pruebas (309), la estructura del repo web (ADR-W-014 y generadores de documentación) y los datos viejos del Jira.
- Hallazgos nuevos: `manage.py respaldo` no funciona dentro del contenedor (sin `pg_dump` y con disco de solo lectura); el repo web tiene cambios sin commit (manuales v1.6.2 y sus scripts) que deben subirse **antes** de desplegar.

## Cambios del 27–28/11/2026 (manuales y entregable de auditoría)

- **Manuales v1.6.2:** revisados contra el código (coinciden); página 3 nueva en cada manual con el enlace de ingreso a la web, las cuentas de prueba y el enlace + QR para descargar el APK; observación obligatoria (cap. 6), «Reportar un problema» y descarga de la app (cap. 18), tres problemas frecuentes nuevos (cap. 19); app cap. 3 apunta al enlace. Índices y pies renumerados.
- **Entregable integrador (Excel del curso):** hojas LEEME, Hoja2 (116 casos), Hoja3 (RF, RNF, HU, RN, control de cambios y recomendaciones del auditor) y Trazabilidad.
- **Pruebas ejecutadas el 27/11:** web 309 (304 correctas, 5 solo PostgreSQL o `select_for_update`), app 164 correctas; comprobaciones en vivo (health UP, cabeceras de seguridad, compilación de Expo «Succeeded»).
- Detalle completo: [`10-entregable-de-auditoria-y-manuales-v1-6-2.md`](10-entregable-de-auditoria-y-manuales-v1-6-2.md).

## Cambios del 27/11/2026 (solo documentación)

- **Informe principal** actualizado a la versión de 353 págs.: Leaflet sobre teselas Esri y OpenStreetMap (glosario, cap. 6, 7, 8, 11, 14 y SC del anexo 37); acta y presupuesto con «soporte» en lugar de «prototipo vestible»/«mochila»; RF10 por Telegram; RF11 con cámara A y B; SC-04 reformulada; canales de soporte por Telegram (cap. 14, anexos 79 y 81); instrumentos y resultados con «alerta por Telegram» (anexos 45 y 50); matriz de trazabilidad (anexo 11).
- **Nueva carpeta `06-figuras/`:** 51 figuras del informe y 67 capturas de los manuales transcritas a texto, enlazadas debajo de cada imagen.
- **Manuales:** se quitaron 112 imágenes vacías que dejó la conversión del PDF (sombras de marco, bandas de cabecera, fondo de portada).
- **Filtro de Gmail** de UptimeRobot ya reenvía «Monitor is DOWN» y «Monitor is UP» a Jira (verificado).

## Cambios del 19/11/2026

- **Jira:** corregida la parada de los 3 SLA (no se detenían por falta de resoluciones; ahora paran en Completado, Resuelta, Cerrada y Cancelado). Nueva regla «Cerrar el incidente cuando el monitor vuelve (SLA-01)». Portal renombrado y en español, sin los 5 grupos de ejemplo de TI. Organización «Agrícola Riachuelo S.A.C.».
- **Web v1.6.2:** botón «Reportar un problema» (Ayuda y pie de página) que abre el portal de Jira; variable `SOPORTE_URL` en `.env.example` y `deploy/env.piloto.plantilla`; 2 pruebas nuevas; reporte en `REPORTE_AVANCE.md`.
- **Este repositorio:** creado con toda la documentación en Markdown.

## Historia breve

**Web:** v1.0 (base según MAESTRO_WEB) → 05/10 arquitectura de datos y seguridad de la base; alta de cuentas desde la web (ADR-W-005) → 07/10 gestión de catálogos (ADR-W-006, v1.2) → 08/10 herramientas YOLO; **v1.3** alertas automáticas de la IA, mapa satelital y «Ubicar plaga» (ADR-W-007) → v1.3.1 triage en tres franjas, limpieza y miniaturas (ADR-W-008) → v1.3.2 «Descartadas por la IA» → v1.3.3 decisión por lugar con dos cámaras (ADR-W-009) → 21/10 triage 2 altas / 3 medianas → **v1.4** segmentos fijos por hilera (ADR-W-010) → v1.4.1 pulido de interfaz → **v1.5** avisos por Telegram, papelera y rediseño (ADR-W-011, ADR-W-012) → v1.5.1 solo Telegram → **v1.6** ayuda y manuales, destinatarios guiados, auditoría con contexto, cabeceras de seguridad (ADR-W-013) → **v1.6.1** aprobar cuentas de la app sin rol (ADR-W-014) → **v1.6.2** enlace «Reportar un problema» al portal de Jira.

**App:** 0.2.0 → Fase 4 0.4.0 (sincronización y subida directa a Cloudinary) → 0.4.1–0.4.6 correcciones de campo (07/10: QR, prueba corta, 12 MP, JPEG 85, cierre de sesión con monitoreo abierto, batería) → **0.5.0** «Ubicar plaga» (ADR 0009) → 0.5.1 borrar en el celular lo que el administrador eliminó (ADR 0010) → **0.6.0** segmentos fijos por hilera (ADR 0011) → **0.6.1** límite de repeticiones (ADR 0012).

Bitácoras completas: `05-repositorios-de-codigo/plataforma-web/docs/REPORTE_AVANCE.md` y `05-repositorios-de-codigo/app-movil/docs/CAMBIOS.md`.

## Qué quedó desactualizado (cuidado al leer)

| Fuente | Dice | Hoy es |
|---|---|---|
| Informe RF10, Tabla 30, `MAESTRO_WEB` y partes de `CONTEXTO_WEB.md` | Avisos por **WhatsApp** Cloud API | **Telegram** (SC-02, web v1.5.1 eliminó WhatsApp) |
| Tabla 30 y algunos diagramas | Supabase Auth, PostGIS, microservicio FastAPI, «React Native P2P», iPhone | No se implementaron (SC-07) |
| Maestro de la app y docs de octubre | El especialista no entra a la app; la API no devuelve resultados de IA (§28.10) | El especialista entra solo para «Ubicar plaga»; existe `GET /mobile/pest-reports` (ADR-W-007 / ADR 0009) |
| Docs de octubre | Segmento «hilera completa» (`-S1`, `-INI`, `-FIN`) | **10 segmentos fijos** de ≈20 m por hilera (ADR-W-010 / ADR 0011) |
| `CONTEXTO_WEB.md` (08/10) | «No hay modelo en producción» | Modelo 2026.10-v2 activo |
| Algunas secciones del informe | Las cámaras miran lados opuestos | Las dos cámaras miran el **mismo** lateral; laterales A y B en dos pasadas (SC-04) |
| `AGENTS.md` de la app | CFG-4 / CFG-9; migraciones 001–004 | CFG-11; migraciones 001–005 |
| `MAESTRO_APP_MOVIL.md` en `04-maestros/` | Encabezado de la v2.0 | El repo de la app guarda la v1.0 en PDF como histórico; la v2.0 es la vigente |
| `CONTEXTO_WEB.md` (08/10) | Fundo en «Chincha»; carpeta de la PC `C:\Users\oscos\…`; sin modelo; WhatsApp | El fundo está en La Tinguiña (Ica); la carpeta es `C:\Users\lenovo\Videos\agricola-riachuelo-platform`; modelo 2026.10-v2; Telegram |
| `deploy/LEEME.md` del repo web | Se instala y actualiza subiendo un `.tar.gz` | `/srv/riachuelo` es un clon de git (`prueba2`): `git pull && bash deploy/actualizar.sh` |
| `ARQUITECTURA_DATOS.md` (05/10) | 38 tablas (26 del dominio); `sembrar_demo --solo-catalogos` permitido en piloto; respaldo con `manage.py respaldo` | 41 tablas (29 del sistema); el código prohíbe `sembrar_demo` entero en piloto; el respaldo no funciona dentro del contenedor (`11-…` §8) |

## Pendientes conocidos

> Lista larga con contexto. **El orden de trabajo y el estado al día están en [`13-…`](13-como-continuar-el-trabajo.md) §3** (P-xx). Los puntos 1 y 11 se actualizaron el 05/12.

1. ~~Subir los cambios locales del repo web e instalar el respaldo en el VPS~~ **Hecho el 05/12** (`59094b9` y `9d59621` en `prueba2` y en el VPS; respaldo instalado, CP-W68 aprobado).
2. **Corregir el Word del informe:** el reemplazo de «WhatsApp» por «Telegram» también cambió textos históricos que deben conservar «WhatsApp» (en SC-02: «vía Telgram», «Telegram Bot API requiere una cuenta de empresa en Meta», «Se retira el cliente de Telegram»; en 14.7.5: «reemplazó a Telegram Bot API»; en la retrospectiva: «Telegram Cloud API, luego reemplazado por Telegram»). En este repo se dejaron con «WhatsApp».
3. **Aprobación de SC-02 a SC-09** por el Comité de Control de Cambios.
4. **Modelo IA v3** con 150–200 fotos propias (100+ con chanchito, incluir sanas); medir falsas alarmas.
5. **Marcadores reales con coordenadas** y contornos de lotes, para que «Ubicar plaga» y el mapa sean exactos.
6. Prueba de campo completa: jornada larga, cierre, sincronización con el piloto y decisión de casos reales.
7. **iPhone** (Fase 5) sin validar.
8. Seguridad del VPS y de la base: restringir la red de Supabase a la IP del VPS, firewall (UFW está apagado), respaldos periódicos (**instalado en el VPS el 05/12** y restauración probada, CP-W68) y una copia fuera del VPS (**primera copia a la PC el 05/12**, sha256 verificado; falta automatizarla) (rclone o descarga con `scp`); evaluar plan Pro de Supabase (el Free se pausa y no tiene respaldos). Detalle: `11-…` §8 y `12-…` §10.
9. Login sin internet lento en celulares de gama baja (PBKDF2 ≈ 9,7 s en Galaxy A03): calibrar.
10. Si el controlador pasa a segundo plano, las cámaras se desconectan: mantener la app del controlador en pantalla.
11. **Jira — núcleo mínimo aplicado y probado el 05/12** (`14-…` «Estado de implementación»; manual `03-manuales/manual-configuracion-jira-soporte.pdf`). Falta: verificar R-05 (P-14), responder SOP-8 (P-11), regla R-10 de respaldos con el VPS (P-12), prueba CP-J04 del monitor (P-13), actualizar 14.7.10 del informe (P-15), exportar reglas y confirmar pago por uso desactivado (P-08). Opcional del diseño: flujo SOL (D-02), acuse SOL (D-05), cancelar por silencio (D-06), ventana de confirmación, cierre del portal (D-08). Mejoras de gestión: que la plataforma reporte sus propias fallas (health con estado del worker, SC-10), tablero SCRUM desactualizado (WhatsApp), avisos antes de vencer un SLA, reporte mensual de SLA, GitHub for Jira. Detalle en `06-gestion-del-servicio-sla-kpi-jira.md`.
12. Anexos técnicos AT-01 a AT-17 solo remiten a los capítulos donde está el contenido; AT-18 a AT-20 (monitoreo, incidentes, continuidad) están completos.
13. **Entregable de auditoría:** cerrar los pendientes del Excel (~~CP-W68 restaurar respaldo~~ aprobado el 05/12, CP-A12 medir el tiempo de calidad, CP-H01 inspección del soporte, CP-IA01 desempeño de la IA), confirmar que las cuentas de prueba siguen activas y sin contraseña temporal, y cambiar en la pantalla de ingreso «mochila de captura» por «soporte» (`web/templates/web/login.html`).

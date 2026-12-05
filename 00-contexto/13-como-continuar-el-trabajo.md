# Cómo continuar el trabajo (traspaso)

Estado al **04/12/2026**. Este archivo es para la persona o la IA que retoma el proyecto sin haber participado: dónde está cada cosa, en qué punto quedó, qué hacer primero y qué errores evitar. Lo demás está enlazado.

## 1. Dónde vive cada pieza

| Pieza | Repositorio / servicio | Rama o ubicación | Copia de trabajo en la PC del propietario |
|---|---|---|---|
| Plataforma web + API + worker | GitHub `OskitarBB/agricola-riachuelo-platform` | **`prueba2`** (la de trabajo; `main` está atrasada y no se usa) | `C:\Users\lenovo\Videos\agricola-riachuelo-platform` |
| App móvil | GitHub `OskitarBB/agricola-riachuelo-mobile` | **`fase4-sincronizacion`** (la de trabajo; `main` está atrasada) | `C:\Users\lenovo\Documents\riachuelo-mobile` |
| Este repositorio de contexto | GitHub `Oscar20024/simdpcvar-documentacion` (**público**) | `main` | `C:\Users\lenovo\Videos\simdpcvar-documentacion` |
| Producción | VPS Hostinger, `/srv/riachuelo` (clon de `prueba2`) | — | — (ver [`12-vps-y-despliegue.md`](12-vps-y-despliegue.md)) |
| Base de datos | Supabase, proyecto `riachuelo-piloto` (sa-east-1, Free) | — | — (ver [`11-base-de-datos-supabase.md`](11-base-de-datos-supabase.md)) |
| Fotos | Cloudinary (Free), fotos `authenticated` con prefijo `riachuelo/piloto/` | — | — |
| Avisos | Bot de Telegram (token solo en el `.env.piloto`) | — | — |
| APK | Expo EAS (`npm run build:apk:piloto`, perfil `piloto`) | — | Enlace de descarga en la página 3 de los manuales v1.6.2 |
| Mesa de servicio y SLA | Jira Service Management Free, espacio **SOP**; portal <https://oscoscantonio.atlassian.net/servicedesk/customer/portal/1> | — | — (ver [`06-gestion-del-servicio-sla-kpi-jira.md`](06-gestion-del-servicio-sla-kpi-jira.md)) |
| Gestión ágil | Jira Software, tablero **SCRUM** | — | — |
| Monitoreo externo | UptimeRobot (cada 5 min a `/api/v1/health`) → Gmail del equipo → correo del portal de Jira | — | — |
| Dominio y DNS | Hostinger (`agricolariachuelo.org`, registro A `monitoreo`) | — | — |
| IA (entrenamiento) | Google Colab + Drive + Roboflow (proyecto privado «riachuelo-chanchito») | — | Notebook en `tools/ia/` del repo web |

## 2. En qué punto quedó (04/12/2026)

| Tema | Estado |
|---|---|
| Web | **v1.6.2** en GitHub (`630e4c5`). **No está confirmado que el VPS la tenga** (puede seguir en v1.6) |
| Repo web en la PC | **Cambios sin commit:** manuales v1.6.2 en PDF (`web/manuales/*.pdf`), `docs/fuente_documentacion/LEEME.md` y 5 scripts nuevos que generan los manuales v1.6.2 y el Excel de auditoría. El Excel está en `Claude outputs/` (no va a git) |
| App | **0.6.1** en GitHub (`7a95da6`, 30/10/2026); copia local limpia. Es la versión instalada en los 3 celulares |
| Modelo IA | **2026.10-v2** provisional, activo desde el 21/10/2026; recall bajo (≈ 11 % por caja). El v3 espera 150–200 fotos propias |
| Jira | Configurado y probado el 19/11: 3 SLA con calendario, INC + SOL-01…08, regla P1 y regla de cierre automático, filtro de Gmail con DOWN y UP |
| Entregable de auditoría entre grupos | Excel con 116 casos (112 aprobados, 4 pendientes). Ver [`10-entregable-de-auditoria-y-manuales-v1-6-2.md`](10-entregable-de-auditoria-y-manuales-v1-6-2.md) |
| Informe | Versión de 353 págs. (noviembre). El Word tiene errores del reemplazo WhatsApp→Telegram (08, pendiente 2) |
| Solicitudes de cambio | SC-01 aceptada; SC-02 a SC-09 pendientes del comité |

## 3. Qué hacer primero (en orden)

1. **Subir los cambios del repo web:** en `C:\Users\lenovo\Videos\agricola-riachuelo-platform` revisar `git status`, ejecutar las 3 validaciones (`check`, `makemigrations --check --dry-run`, `test`) y hacer commit + push a `prueba2` de los manuales v1.6.2 y los scripts. Si no se suben, el VPS seguirá sirviendo los manuales v1.6.1 aunque se despliegue.
2. **Desplegar en el VPS** y comprobar la versión (procedimiento en `12-vps-y-despliegue.md` §6). Sin esto fallan CP-W35, CP-W36 y CP-W49 del entregable.
3. Cerrar o declarar los 4 casos pendientes del Excel (CP-W68 restauración, CP-A12 tiempo de calidad, CP-H01 soporte, CP-IA01 desempeño IA) y confirmar que las cuentas de prueba siguen activas.
4. Cambiar «mochila de captura» por «soporte» en `web/templates/web/login.html` (línea 14).
5. Seguridad y continuidad: restringir la red de Supabase a la IP del VPS; definir un respaldo real fuera del contenedor y probar la restauración (`11-…` §8).
6. Lista completa y priorizada de pendientes: [`08-estado-versiones-y-pendientes.md`](08-estado-versiones-y-pendientes.md).

## 4. Cómo verificar el estado real antes de cambiar algo

| Pregunta | Cómo comprobarlo |
|---|---|
| ¿La web está arriba? | `https://monitoreo.agricolariachuelo.org/api/v1/health` → `{"status":"UP"}` |
| ¿Qué versión corre en el VPS? | En el VPS: `cd /srv/riachuelo && git log -1 --oneline` (debe decir `630e4c5` o posterior); en la web, el pie con «Reportar un problema» = v1.6.2 |
| ¿Contenedores sanos? | `cd /srv/riachuelo/deploy && docker compose ps` y `docker compose exec web python manage.py diagnostico` |
| ¿Qué hay sin subir en la PC? | `git status -sb` en cada carpeta de la sección 1 |
| ¿La IA analiza? | Pantalla «Estado de la IA» de la web, o `docker compose logs --tail 50 worker` |
| ¿Llegan los avisos? | Pantalla «Avisos» de la web (columna Error) |
| ¿Algún incidente abierto? | Portal / cola del espacio SOP en Jira |

## 5. Cómo se trabaja con el propietario

- Todo en **español** y con lenguaje claro.
- **El propietario ejecuta** los comandos en el VPS, en GitHub (push) y en los paneles (Supabase, Cloudinary, Hostinger, Jira, UptimeRobot). Una IA prepara los comandos exactos y explica qué hacen; no pide contraseñas, llaves ni tokens, y no los escribe en el chat.
- Desde la nube, una IA **no puede hacer push** a estos repositorios: deja el commit hecho en la carpeta local (o entrega los comandos) y el propietario sube.
- Antes de algo **irreversible** (borrar datos, fotos, sesiones, cuentas, revocar celulares, enviar un aviso real, borrar grupos o reglas en Jira), se pregunta primero.
- Cada cambio al código de la web termina con las 3 validaciones y una entrada en `docs/REPORTE_AVANCE.md` (W-24); en la app, `npm run validate` y una entrada en `docs/CAMBIOS.md`.
- Este repositorio es **público**: nada de IP, contraseñas, teléfonos, correos personales, códigos de estudiante, `ref` de Supabase ni secretos. Si actualizas el repositorio, mantén `README.md`, `AGENTS.md` y `08-…` al día.

## 6. Los errores más caros (resumen)

| No hagas | Por qué | Detalle |
|---|---|---|
| Tocar contenedores, Traefik o carpetas que no sean de Riachuelo en el VPS | El VPS es compartido; se caen otros sistemas | `12-…` §4 y §11 |
| `docker system prune -a`, `volume prune`, `pkill -u` | Borra certificados o mata procesos de otros sistemas (mismo UID 10001) | `12-…` §4 |
| Editar tablas en el panel de Supabase o crear políticas RLS | Rompe `migrate` o abre la base a la Data API | `11-…` §9 |
| Borrar evidencia por SQL o cambiar estados por SQL | Se pierden decisiones, avisos y auditoría | `11-…` §9 |
| Usar «Limpieza de fotos» sin un modelo entrenado | Ya se perdieron 246 fotos de campo (20/10) | `07-…` |
| Ejecutar `sembrar_demo`, `flush` o `desinstalar.sh` en el piloto | Mezcla o borra datos reales | `11-…` §9, `12-…` §11 |
| Confiar en `manage.py respaldo` dentro del contenedor | No tiene `pg_dump` y el disco es de solo lectura | `11-…` §8 |
| Usar un conector de Supabase que solo muestra otros proyectos | Esos proyectos no son Riachuelo | `11-…` §2 |
| Cambiar o quitar campos de `/api/v1` | Hay celulares con versiones anteriores en campo | `05-…` |
| Instalar versiones distintas de la app en los 3 celulares | La vinculación exige la misma versión | `05-…` |
| Escribir «la IA diagnosticó» o usar colores para gravedad | Contradice RN-06, W-11 y W-12 | `05-…` |
| Reescribir los requerimientos del informe | Las diferencias se justifican con una SC | `AGENTS.md` §2 |
| Trabajar en `main` de los repos de código | Las ramas de trabajo son `prueba2` y `fase4-sincronizacion` | Sección 1 |
| Desplegar o reanalizar en masa los lunes 07:00–08:00 (Lima) | CPU compartida con otra tarea pesada | `12-…` §4 |

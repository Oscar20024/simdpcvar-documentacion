# Cómo continuar el trabajo (traspaso)

Estado al **05/12/2026, 04:45 Lima**. Este archivo es para la persona o la IA que retoma el proyecto sin haber participado: dónde está cada cosa, en qué punto quedó, qué hacer primero y qué errores evitar. Lo demás está enlazado.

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
| Mesa de servicio y SLA | Jira Service Management Free, sitio `oscoscantonio.atlassian.net`, espacio **SOP**; portal <https://oscoscantonio.atlassian.net/servicedesk/customer/portal/1> | — | — (ver [`06-…`](06-gestion-del-servicio-sla-kpi-jira.md), [`14-…`](14-soporte-jira-incidentes-sla-y-logs.md) y el manual [`../03-manuales/manual-configuracion-jira-soporte.pdf`](../03-manuales/manual-configuracion-jira-soporte.pdf)) |
| Gestión ágil | Jira Software, sitio `agricolariachuelo.atlassian.net` (distinto al de soporte), tablero **SCRUM** «Equipo1» | — | — |
| Monitoreo externo | UptimeRobot (cada 5 min a `/api/v1/health`) → Gmail del equipo → correo del portal de Jira | — | — |
| Dominio y DNS | Hostinger (`agricolariachuelo.org`, registro A `monitoreo`) | — | — |
| Presentación y guion | Claude (artefactos privados del propietario): diapositivas «Monitoreo y detección de plagas en vid · Agrícola Riachuelo» <https://claude.ai/artifact/9TL6q7zn7NtW3Usv9FBy1R> y documento «Guion de la exposición» <https://claude.ai/artifact/9mCF94rPrArU2RNfMitKkm> | — | Copias exportadas en `08-entregables-finales/presentacion/` (se reemplazan en cada cambio) |
| IA (entrenamiento) | Google Colab + Drive + Roboflow (proyecto privado «riachuelo-chanchito») | — | Notebook en `tools/ia/` del repo web |

## 2. En qué punto quedó (08/12/2026, 22:05 Lima)

La historia detallada de cada sesión está en [`../BITACORA.md`](../BITACORA.md) (la entrada más nueva arriba). **La lista única de pendientes vigentes es la sección 3 de este archivo**; las tablas P-01…P-15 de las entradas viejas de la bitácora son historia (su estado actual está aquí).

| Tema | Estado |
|---|---|
| Web en producción | **v1.6.3** (07/12, VPS en `e71122e`): `/soporte/` → 302 al portal (GET y HEAD), «Código de soporte» en errores. Health: `/api/v1/health` → UP. El manual de la app con «Pedir soporte» (08/12) se publica con el próximo `git pull` + `actualizar.sh` |
| Repo web (GitHub, `prueba2`) | **Al día y subido:** `406883d` (08/12, manual de la app con «Pedir soporte desde la app») sobre `8e7e69a`, `e71122e` y `8ae7a7a` (v1.6.3). El manual nuevo llega al VPS con el próximo `git pull` + `actualizar.sh` |
| App | **0.6.2** en GitHub (`c50f4af`, 07/12); el APK se está compilando. Los 3 celulares siguen en **0.6.1** hasta instalarlo (ver `17-…` §2) |
| Modelo IA | **2026.10-v2** provisional, activo desde el 21/10/2026; recall bajo (≈ 11 % por caja). El v3 espera 150–200 fotos propias |
| Respaldo semanal y logs | **Instalado en el VPS el 05/12 04:38** (timer `riachuelo-respaldo`, domingo 03:30 Lima; primer respaldo 399 KB, 41 tablas). **CP-W68 aprobado** (restauración aislada 41/41 tablas, 0 errores, 22 s). Logs exportados en `/srv/riachuelo/logs/` (corrección `--since 168h`). Primera copia fuera del VPS en la PC (05/12, P-09). Faltan: aviso por Telegram (P-21) y aviso a Jira (P-12) |
| Jira (mesa de servicio, espacio SOP) | **Núcleo mínimo aplicado y probado el 05/12**: 6 resoluciones; formulario INC con Componente, Impacto, Urgencia, Fecha y hora y Código de soporte (opcionales); nombres de estado para el cliente; flujo con «Esperando por el cliente» (131/141); SLA de restablecimiento con pausas; reglas R-01 (×4), R-04, R-05 + 2 del monitor = 8 activas; 5 colas en español. Evidencia: SOP-9. Detalle e ID: `14-…` «Estado de implementación». **Manual con capturas:** [`../03-manuales/manual-configuracion-jira-soporte.pdf`](../03-manuales/manual-configuracion-jira-soporte.pdf) (dónde, cómo y por qué) |
| Tickets abiertos | SOP-4 y SOP-8 cerrados por R-05 (05/12 y 07/12). SOP-10 (prueba SOL del 07/12) resuelta: verificar su cierre automático (PF-11) |
| Repo de documentación (esta carpeta) | `main` subido hasta `91b8139` (08/12 21:59, traspaso del propietario). Lo agregado después (esta revisión del contexto) queda sin commit |
| Entregable de auditoría entre grupos | Excel con 116 casos (112 aprobados, 4 pendientes). Ver [`10-entregable-de-auditoria-y-manuales-v1-6-2.md`](10-entregable-de-auditoria-y-manuales-v1-6-2.md) |
| Informe | Versión de 353 págs. (noviembre). Falta: 14.7.10 con lo de Jira del 05/12 y errores del reemplazo WhatsApp→Telegram en el Word |
| Presentación final | Diapositivas (38) y guion de la exposición en Claude; criterios obligatorios en [`19-…`](19-criterios-de-las-diapositivas.md). Falta completar los datos del pretest/postest (P-26) y los códigos de los integrantes (P-27) |
| Solicitudes de cambio | SC-01 aceptada; SC-02 a SC-11 implementadas, pendientes del acta del comité (SC-06 y SC-07 sin código) |

## 3. Pendientes vigentes (lista única, en orden)

**Quién:** «Propietario» = Oscar (Project Manager), que tiene las cuentas. Una IA prepara, revisa y documenta; no hace push, no entra al VPS, no escribe contraseñas y no envía mensajes a usuarios sin permiso expreso.

### 3.1 Inmediatos (hoy y esta semana)

**Paso a paso del propietario, en orden y con comandos:** [`17-pasos-pendientes-del-propietario.md`](17-pasos-pendientes-del-propietario.md) (R-10 en §3).

| # | Pendiente | Quién | Cómo / dónde | Cierra |
|---|---|---|---|---|
| — | **Subir esta carpeta** (commit + push de la documentación) | Propietario | `git add -A && git commit -m "…" && git push` en `C:\Users\lenovo\Videos\simdpcvar-documentacion` | — |
| ~~P-22~~ | **Hecho (07/12):** web v1.6.3 desplegada (`8ae7a7a`, `e71122e`); `/soporte/` responde 302 a GET y HEAD; 404 con código de soporte; pruebas portables a Windows (`8e7e69a`) | — | — | — |
| P-23 | **App 0.6.2** (SC-11): pantalla Soporte | Propietario | **Después de P-22.** En `riachuelo-mobile`: `npm run validate` → commit y push → `npm run build:apk:piloto` → instalar en los **tres** celulares → probar desde el ingreso y desde Ajustes; «Reportar por correo» debe crear un ticket en SOP → capturas (pantalla, correo redactado, ticket) | — |
| ~~P-24~~ | **Hecho (07/12, con permiso del propietario):** `support@` crea tickets **INC**; regla **R-10** creada y habilitada (webhook entrante → condición `respaldo_fallido`/`restauracion_fallida` → INC con Impacto Medio + Urgencia Media, componente «Respaldo de la base de datos», y rama que pone prioridad **High** y etiqueta `respaldo`); **SOP-10** SOL-07 «[PRUEBA]» creada en el portal, atendida, respondida y resuelta («Resuelto») → R-05 debe cerrarla a las 09:00 cuando cumpla 2 días (verificar el 10/12) | — | Capturas `07-…/capturas/jira_*` | ~~PF-11~~ | **Hecho (07/12):** SOP-10 de punta a punta (portal → En curso con respuesta al cliente → Resuelta). Falta solo ver el cierre automático de R-05 (10/12) | — |
| P-25 | **Conectar el VPS con R-10** | Propietario | Jira → Automatización → R-10 → Webhook entrante → regenerar el **secreto** (solo se ve una vez) → copiar URL y secreto a `RESPALDO_JIRA_WEBHOOK_URL` y `RESPALDO_JIRA_WEBHOOK_TOKEN` en `/srv/riachuelo/deploy/.env.piloto` → Guardar la regla → probar en el VPS con `avisar_jira respaldo_ok` (ver bitácora 07/12 21:00) y revisar el registro de auditoría de R-10 | CP-J (R-10) |
| P-26 | **Datos del pretest y postest en la presentación** | Propietario | Pasar los valores medidos en los 12 segmentos (tiempo por segmento, % de registros bien documentados, tiempo para volver a ubicar un hallazgo) y si cada hipótesis se cumple; se completan los corchetes de la diapositiva «Resultados por hipótesis» y del guion. No se inventan cifras | Antes de exponer |
| P-27 | **Códigos de estudiante** de los cuatro integrantes en la portada (hoy «[ ]», por pedido del propietario) | Propietario | Están en el informe principal (anexo de interesados, correo UTP de cada integrante); escribirlos en la diapositiva o pedir que se coloquen. No se copian a este repositorio público | Antes de exponer |
| ~~P-14~~ | ~~Verificar R-05~~ **Hecho:** R-05 cerró SOP-4 el 05/12 a las 09:00:19 y SOP-8 el 07/12 a las 09:00 | — | — | CP-J08 |
| ~~P-11~~ | ~~Responder a SOP-8~~ **Obsoleto:** SOP-8 se respondió y R-05 lo cerró el 07/12 | — | — | — |
| ~~P-02~~ | ~~**Instalar el respaldo en el VPS**~~ **Hecho el 05/12 04:38** (ver §3.4); queda esta fila como referencia de los comandos | Propietario | En el VPS, como root: `cd /srv/riachuelo && git pull` (trae `59094b9`) → `docker pull postgres:17-alpine` → `bash deploy/respaldo/instalar_respaldo.sh` → `systemctl start riachuelo-respaldo.service` → `journalctl -u riachuelo-respaldo -n 50 --no-pager` (debe terminar en «Listo») → `bash deploy/respaldo/probar_restauracion.sh`; después `bash deploy/actualizar.sh` (llegan los manuales v1.6.2). Bloque completo y variables: `12-…` §12 y `deploy/respaldo/LEEME.md`. No desplegar los lunes 07:00–08:00 | CP-W68, SLA-09 |
| ~~P-12~~ | ~~Regla R-10~~ **Hecho en Jira (07/12, P-24)**; falta conectar el VPS (P-25) | — | — | — |
| P-13 | **Prueba CP-J04 del monitor** | Propietario | Con la cola «P1 y P2 sin resolver» vacía, enviar desde la cuenta del monitor un correo «[PRUEBA] Monitor is DOWN…» y luego «…UP». Debe crear un INC con P1 y cerrarlo | CP-J04 |
| P-15 | **Actualizar 14.7.10 del informe** (Word) | Propietario | Con la tabla «Estado de implementación» de `14-…` y la sección 8 del manual PDF | — |
| P-08 | Exportar el JSON de las reglas y confirmar que el **pago por uso** de automatización está desactivado (D-14) | Propietario | Administración de Atlassian → facturación; Automatización → «···» → Exportar | — |

### 3.1b Presentación final: pedidos del docente (05/12)

Detalle de cada punto, evidencia y esfuerzo en [`15-presentacion-final-pedidos-del-docente.md`](15-presentacion-final-pedidos-del-docente.md).

| # | Pendiente | Esfuerzo |
|---|---|---|
| ~~PF-01~~ | **Hecho (05/12):** pasos 17.7 y 17.8 del manual de Jira; catálogo de 19 servicios en `16-…` §G | — |
| ~~PF-02~~ | **Hecho (05/12):** `16-…` §A | — |
| PF-03 | **Tabla hecha (05/12, `16-…` §B).** Falta que el PM cree las etiquetas de versión en git (comandos en §B) | Hoy (PM) |
| ~~PF-04~~ | **Hecho (07/12):** diagramas «Arquitectura de la solución» e «Infraestructura de operación» del sistema real (`07-…/diagramas/pf04_*.png`, fuentes `.dot`) | — |
| ~~PF-05~~ | **Hecho (07/12):** mapas de navegación web v1.6.3 y app 0.6.2 (`07-…/diagramas/pf05_*.png`) y tabla prototipo vs implementado (documento semana 17, punto 3.1). Opcional: capturas de Figma Make | — |
| ~~PF-06~~ | **Hecho (05/12):** RD-01…RD-12 en `16-…` §F | — |
| ~~PF-07~~ | **Hecho (07/12):** PageSpeed del ingreso (celular 100/100/100/91; computadora 100/100/96/90) + páginas con sesión 160–424 ms (mediana de 5) + foto original 1.899 KB vs visor 539 KB (−72 %) vs miniatura 32 KB (−98 %) (`07-…/diagramas/pf07_imagenes_y_tiempos.png`) | — |
| ~~PF-08~~ | **Hecho (07/12):** diagrama entidad-relación de las 28 tablas del dominio generado desde los modelos (`07-…/diagramas/pf08_entidad_relacion.png`, `fuentes/generar_er.py`) + persistencia (Auditoría y prueba de restauración CP-W68) | — |
| PF-09 | «Historial de credenciales»: evidencia hoy (Auditoría, `password_reset_requests`); si se pide no reutilizar contraseñas, código v1.6.3 | Hoy / Corto |
| PF-10 | Prueba de carga: **script listo (07/12)** en `07-…/prueba-de-carga/k6_carga.js` (hasta 20 usuarios, 3 min, solo páginas públicas). Falta correrla fuera del horario de campo y capturar el resumen y `docker stats` | Hoy (PM) |
| ~~PF-11~~ | **Hecho (07/12):** SOP-10 de punta a punta (portal → En curso con respuesta al cliente → Resuelta), capturas `07-…/capturas/jira_sol_*`. Falta solo ver el cierre automático de R-05 (10/12) | — |
| PF-12 | Integrar en el informe principal (documento final) el contenido de `07-respuesta-docente-semana-17/` y de `16-…`: caps. 6, 9, 10, 12, 13 y 14 | Largo |
| — | **Hecho (05/12 y 07/12):** trazabilidad SC → commit (`16-…` §C) y controles de seguridad (`16-…` §D). **SC-10 y SC-11 registradas el 07/12** en los anexos 37 y 42. Falta: llevar SC-02…SC-11 al comité | — |

### 3.2 Corto plazo (antes de la presentación final)

| # | Pendiente | Cómo / dónde |
|---|---|---|
| ~~P-09~~ | Copia del respaldo **fuera del VPS**: **primera copia hecha el 05/12 04:55** en la PC del propietario (`%USERPROFILE%\Respaldos-Riachuelo`, sha256 verificado; procedimiento en `12-…` §12). Repetirla cada semana a mano o automatizarla | Decidir destino (Google Drive con rclone cifrado o `scp` a la PC); variable `RESPALDO_RCLONE_DESTINO` ya prevista |
| P-17 | Entregable de auditoría: cerrar ~~CP-W68~~ (aprobado el 05/12; pasarlo al Excel), CP-A12 (medir tiempo de calidad), CP-H01 (inspección del soporte), CP-IA01 (desempeño IA); confirmar cuentas de prueba activas | `10-…`, `02-…/entregable-integrador-casos-de-prueba.md` |
| ~~P-18~~ | ~~Pantalla de ingreso: «mochila» → «soporte»~~ **Hecho en código (07/12, v1.6.3)**; se cierra con P-22 | — |
| P-19 | Corregir el Word del informe (reemplazo WhatsApp→Telegram en textos históricos) | `08-…` pendiente 2 |
| P-20 | Seguridad: restringir la red de Supabase a la IP del VPS, encender UFW con cuidado (VPS compartido), evaluar Supabase Pro | `11-…` §8, `12-…` §10 |
| P-21 | **Aviso del respaldo por Telegram** (dejado en pendiente por el propietario el 05/12) | `docker compose exec web python manage.py telegram` para ver el chat y `RESPALDO_TELEGRAM_CHAT_ID=<chat>` en `deploy/.env.piloto` (sin `actualizar.sh`). Mientras tanto, revisar `tail -n 3 /srv/riachuelo/respaldos/respaldo.log` cada lunes |
| P-16 | (Opcional) Agregar al manual PDF de Jira la captura de la web «Ayuda → Reportar un problema» (requiere iniciar sesión) | Sección 12 del manual; fuente en la bitácora del 05/12 04:20 |

### 3.3 Opcionales o del plan a largo plazo

- Jira, resto del diseño `14-…`: flujo SOL con resoluciones (D-02), «Acuse SOL» (D-05), cancelar por silencio R-06 (D-06), ventana de confirmación como SLA interno, colas adicionales, feriados del calendario (D-13), cerrar el portal después del piloto (D-08), demostración completa CP-J07/J10 (`14-…` §10).
- Código: C-01, C-02, C-05 y C-06 **hechos en v1.6.3 (07/12)**; quedan C-03, C-04 (necesita SC-10 aprobada) y C-07 (`14-…` §8).
- Aprobación de SC-02 a SC-11 por el comité; modelo IA v3; marcadores reales con coordenadas; prueba de campo completa; iPhone (Fase 5); login sin internet lento (PBKDF2); el controlador no debe pasar a segundo plano.
- Lista larga con contexto: [`08-estado-versiones-y-pendientes.md`](08-estado-versiones-y-pendientes.md) «Pendientes conocidos».

### 3.4 Ya cerrados (no repetir)

P-01 commit y push del repo web (`59094b9`) · **P-02 respaldo instalado en el VPS y CP-W68 aprobado (05/12 04:38; corrección de logs `9d59621`)** · subir la carpeta de documentación hasta `611587e` · P-03 campos en el formulario INC y nombres para el cliente · P-04 decidido: el monitor sigue en INC (INC-MON id 43 no se usa) · P-05 flujo, SLA, R-01/R-04/R-05 (versión simplificada) · P-06 colas «Esperando al usuario» (34) y «SLA por vencer» (35) · P-07 SOP-8 asignado (falta solo la respuesta, P-11) · confirmar el despliegue de v1.6.2 · manual PDF de la configuración de Jira.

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
- **Cada sesión registra su avance en [`../BITACORA.md`](../BITACORA.md)** (entrada nueva arriba) y actualiza `08-…`, este archivo y el `00-contexto/` que corresponda. Así la carpeta sigue siendo la carpeta maestra.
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

## 7. Herramientas, accesos y técnicas para una sesión nueva de IA

Lo que necesita una cuenta nueva de Claude (u otra IA) para continuar, y lo que ya se aprendió usándolas:

| Necesidad | Cómo se consigue | Lo aprendido |
|---|---|---|
| Leer y editar estas carpetas | En la app de escritorio de Claude: «Add folder» con las 3 carpetas de la sección 1 | Dentro de las carpetas **no se puede borrar** sin permiso: `git commit` deja archivos `.lock`. Por eso el **propietario** hace commit y push (la IA le da los comandos) |
| Jira (configurar o revisar) | El propietario inicia sesión en `oscoscantonio.atlassian.net` (administrador del sitio) en Chrome o en el navegador integrado de la app; la IA usa **Claude en Chrome** o el **navegador integrado**. Nunca se pide ni se escribe la contraseña | Las consultas y cambios se hicieron con la **API REST de Jira desde una pestaña con sesión iniciada** (`fetch` desde la consola, misma sesión): `/rest/api/3/…` (resoluciones, campos, pantallas, flujos con `workflows/update` + `update/validation`), `/rest/servicedeskapi/…` y la API de automatización `/gateway/api/automation/public/jira/{cloudId}/rest/v1/rule` (el `cloudId` sale de `/_edge/tenant_info`). Antes de escribir: leer, guardar la definición anterior en la bitácora y pedir permiso si es grande |
| Editores visuales de Jira (formulario, arrastrar y soltar) | Claude en Chrome (ventana amplia) | En el panel angosto del navegador integrado el arrastre falla. Las capturas en Chrome se cuelgan si la ventana está minimizada: para capturas usar el navegador integrado con la ventana emulada en 1100×690 (y volver a «desktop» al terminar) |
| Responder a un usuario en Jira (comentario público) | Solo con el **permiso expreso del propietario en el chat** para ese mensaje | Un comentario público hecho por la IA sin esa confirmación fue bloqueado (SOP-8) |
| Dos sitios de Atlassian | — | **Soporte:** `oscoscantonio.atlassian.net` (espacio SOP). **Equipo / Scrum:** `agricolariachuelo.atlassian.net` (espacio SCRUM «Equipo1»). No confundirlos |
| VPS | La IA **no tiene acceso**: prepara los comandos y el propietario los ejecuta | VPS compartido: solo `/srv/riachuelo` y `riachuelo-*` (`12-…` §4) |
| Supabase | Panel con la cuenta del propietario; el conector de Supabase de Claude puede mostrar **otros proyectos** que no son Riachuelo | Nunca editar tablas en el panel (`11-…` §9) |
| Varios agentes (analista, desarrollador, revisor, verificador) | Herramienta de subagentes de la sesión | En la cuenta anterior un subagente falló por facturación (403 `oauth_org_not_allowed`); si pasa, la sesión principal hace el trabajo y lo anota |
| Generar PDF con capturas anotadas | Python con Pillow (marcos, números, flechas) y ReportLab | Ver la entrada de la bitácora del 05/12 04:20; ocultar correos y datos personales (repositorio **público**) |

## 8. Mensaje sugerido para empezar en una cuenta nueva

Copiar y pegar en el primer mensaje (con las carpetas ya agregadas):

> Soy Oscar, Project Manager del proyecto SIMDPCVAR (Curso Integrador II). Te conecté tres carpetas: `simdpcvar-documentacion` (carpeta maestra de contexto), `agricola-riachuelo-platform` (web Django, rama `prueba2`) y `riachuelo-mobile` (app Expo, rama `fase4-sincronizacion`). Antes de hacer nada lee, en este orden: `simdpcvar-documentacion/AGENTS.md`, la última entrada de `BITACORA.md` y `00-contexto/13-como-continuar-el-trabajo.md` (sección 3 = pendientes vigentes). Respeta las reglas de `AGENTS.md` y de la sección 5 de `13-…`: todo en español y claro, pregúntame antes de cualquier cambio grande o irreversible y recomiéndame sí o no, yo ejecuto el VPS y los push, no me pidas contraseñas, y registra cada avance en `BITACORA.md`. Luego dime en qué punto estamos y qué propones hacer primero.

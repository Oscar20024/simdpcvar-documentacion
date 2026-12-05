# Soporte en Jira: ciclo de vida de incidentes, SLA, respaldos y logs (diseño)

Diseño del **04/12/2026**, revisado el 05/12 (revisor independiente: 79/100, «aprobado con correcciones», ya aplicadas). Lo que ya está aplicado en Jira y en el repo de la web está en la tabla «Estado de implementación» de abajo; el resto sigue siendo diseño. Une la auditoría real del espacio **SOP** hecha hoy, lo que dice el capítulo 14 del informe (14.2, 14.7.2–14.7.10, 14.8), los anexos 79–81 (AT-18 Monitoreo, AT-19 Incidentes, AT-20 Continuidad), `06-gestion-del-servicio-sla-kpi-jira.md`, `11-base-de-datos-supabase.md` §8, `12-vps-y-despliegue.md` y el código de la web (rama `prueba2`, commit `630e4c5`, v1.6.2) y de la app (rama `fase4-sincronizacion`).

Responde a lo que pidió el profesor: soporte por Jira bien implementado y desplegado, SLA bien desarrollados, respaldos integrados al proceso, **dónde van los logs**, y una lógica de estados del incidente pensada para todos los casos.

> Repositorio público: aquí no van secretos, correos personales, IP ni el contenido de `.env.piloto`. Las cuentas de agente se nombran por **rol** (los nombres están en 14.7.9).

## Estado de implementación (05/12/2026, madrugada) — núcleo mínimo aplicado y probado

Aplicado en vivo en el espacio **SOP** con el permiso del propietario (sesiones de la madrugada del 05/12). Cada fila se verificó por la API de Jira.

| # | Paso | Estado | Detalle verificable |
|---|---|---|---|
| 1 | Copia de la configuración | **Hecho** | Definición anterior del flujo de incidentes (estados 1, 10005, 10006, 10000, 10003, 6; transiciones 1, 31, 51, 91, 101, 111, 121) registrada en §0 y en `BITACORA.md`. Las reglas del monitor no se modificaron |
| 2 | Resoluciones | **Hecho** | Resuelto 10000 · Cancelado por el usuario 10001 · Resuelto con solución temporal 10002 · Duplicado 10003 · Reclasificado 10004 · Sin respuesta del usuario 10005. Probado: cancelar SOP-9 dejó «Cancelado por el usuario» |
| 3 | Formulario INC | **Hecho** | Orden: Resumen*, Componente afectado (`customfield_10096`), Impacto (`customfield_10004`), Urgencia (`customfield_10046`), Fecha y hora en que ocurrió (`customfield_10097`), Código de soporte (traceId) (`customfield_10098`), Descripción; cada uno con texto de ayuda. Los 5 nuevos son **opcionales** (si fueran obligatorios, los correos del monitor dejarían de crear tickets). Se agregaron a las pantallas 10001 y 10002 de incidentes |
| 3b | Tipo INC-MON / canal de correo | **Decisión: no se usa** | El tipo oculto «INC-MON Alerta por correo» (id 43) existe, pero Jira no lo ofrece en el selector del canal de correo. Como los campos nuevos son opcionales, el correo del monitor **sigue en INC** y funciona igual; los tickets sin impacto ni urgencia los clasifica el agente en el triage. Si algún día se vuelven obligatorios, hay que resolver antes el canal de correo |
| 3c | Nombres de estado para el cliente (INC) | **Hecho** | Abierta → «Recibido» · Work in progress → «En atención» · Pending → «En espera de un proveedor externo» · Esperando por el cliente → «Esperando tu respuesta» · Completado → «Resuelto: avísanos si sigue fallando» · Cerrada → «Cerrado» · Cancelado → «Cancelado» |
| 4 | R-01 prioridad por matriz | **Hecho y probado** | Implementada como **4 reglas** (P1, P2, P3, P4), cada una con condición JQL por ID de opción y acción «editar prioridad» (mismo formato que la regla del monitor; las ejecuciones sin acción no consumen cupo). P1: `cf[10004] in (10000, 10001)` → Highest · P2: `cf[10004] = 10002 AND cf[10046] in (10020, 10021)` → High · P3: `(cf[10004] = 10002 AND cf[10046] = 10022) OR (cf[10004] = 10003 AND cf[10046] in (10020, 10021))` → Medium · P4: `cf[10004] = 10003 AND cf[10046] = 10022` → Low. Prueba SOP-9 (Medio + Alta) → **High**, metas 1 h / 8 h |
| 5 | Flujo de incidentes | **Hecho y probado** | Por la API de flujos (validada antes de publicar, 0 errores): estado **Esperando por el cliente (10004)** agregado; transiciones nuevas **131 «Pedir información»** (Abierta, Work in progress → 10004) y **141 «Respuesta del usuario»** (10004 → Work in progress); **Resolve 111** ahora también desde 10004 y 10006; **Cancel 101** también desde 10004. No se borró ni renombró ningún estado |
| 6 | SLA | **Hecho (versión simplificada)** | «Tiempo de restablecimiento»: pausa en **Esperando por el cliente y Pending**; se detiene como antes en Completado, Resuelta, Cancelado, Cerrada o con resolución. **Simplificación respecto del diseño §6.3:** no se pausa en Completado; si el usuario reabre (transición 121), Jira abre un **ciclo nuevo** (comportamiento estándar). Así las métricas no dependen de la regla de cierre. Prueba SOP-9: primera respuesta **cumplida** al pedir información; restablecimiento **en pausa** y luego **corre** al responder |
| 6b | R-04 respuesta del usuario | **Hecho y probado** | Disparador «comentario principal»; condiciones: `issuetype = 10003 AND status = 10004` y autor del comentario = informador; acción: pasar a Work in progress. Prueba SOP-9: volvió a «En atención» en < 12 s |
| 6c | R-05 cierre automático | **Hecho** | Programada **todos los días 09:00 (Lima)**: `project = SOP AND status in (10000, 5) AND NOT status changed after -2d` → Cerrada (sin «solo cambiadas desde la última ejecución»). Primera ejecución el 05/12 (cerrará SOP-4, prueba del 19/11) |
| 7 | Colas | **Hecho (5)** | Todos los abiertos (8) · Asignados a mí (9) · P1 y P2 sin resolver (10) · Esperando al usuario (34) · SLA por vencer (menos de 1 h) (35, usa `"Time to first response"`, `"Time to resolution"` y `"Plazo de atención de solicitudes"` con `remaining("1h")`; incluye los vencidos) |
| 8 | Respaldo ↔ Jira (R-10) | **Pendiente (ya se puede)** | Respaldo instalado en el VPS el 05/12 (CP-W68 aprobado). Falta crear la regla «Webhook entrante» y poner `RESPALDO_JIRA_WEBHOOK_URL`/`_TOKEN` en `.env.piloto` |
| 9 | Logs | Hecho en código | §7 y `deploy/respaldo/exportar_logs.sh` |
| 10 | Demostración | **Parcial** | CP-J01 (matriz), CP-J03 (primera respuesta), CP-J05 (pausa y reanudación), cancelación con resolución: **probados** con SOP-9 (etiqueta `prueba`, cancelado). Faltan CP-J04 (monitor, con correo de prueba) y CP-J08 (cierre automático, se verá el 05/12 09:00 con SOP-4) |
| 11 | Manual con capturas | **Hecho** | `03-manuales/manual-configuracion-jira-soporte.pdf` (05/12): dónde está cada configuración (enlaces directos), cómo se llega y por qué se hizo así |

**No cambiado a propósito:** las 2 reglas del monitor (P1 y cierre por «UP»), el flujo de solicitudes SOL, los nombres globales de estados, el acceso al portal (sigue abierto).

**SOP-8** («Error al iniciar sesion»): asignado al Project Manager y con componente «Inicio de sesión, cuentas o permisos». **Falta responder al usuario** (el sistema de la IA bloquea enviar mensajes a clientes sin confirmación expresa); texto sugerido en `BITACORA.md`. Después de responder: transición «Pedir información».

**Índice**

0. [Núcleo mínimo viable (lo que se implementa ahora)](#0-núcleo-mínimo-viable-lo-que-se-implementa-ahora)
1. [Análisis de brechas](#1-análisis-de-brechas)
2. [Ciclo de vida del incidente y de la solicitud](#2-ciclo-de-vida-del-incidente-itil-4)
3. [Resoluciones](#3-resoluciones-a-crear)
4. [Formulario INC y matriz de prioridad](#4-formulario-inc-rediseñado-y-matriz-de-prioridad)
5. [Automatizaciones](#5-automatizaciones-plan-free)
6. [Colas, SLA corregidos y primera respuesta de las SOL](#6-colas-sla-corregidos-y-primera-respuesta-de-las-sol)
7. [Logs: dónde va cada cosa](#7-logs-dónde-va-cada-cosa)
8. [Cambios de código opcionales en la web](#8-cambios-de-código-opcionales-solo-propuestos)
9. [Runbook de implementación en Jira](#9-runbook-de-implementación-en-jira)
10. [Plan de prueba CP-J01…](#10-plan-de-prueba-para-el-profesor)
11. [Decisiones que requieren aprobación del propietario](#11-decisiones-que-requieren-aprobación-del-propietario)

---

## 0. Núcleo mínimo viable (lo que se implementa ahora)

El documento completo describe el diseño ideal. Para la entrega se implementa **solo este núcleo**, en este orden; todo lo demás queda marcado como **Opcional**. Después de **cada** paso que toque flujos, formularios, SLA o reglas: exportar R-02/R-03 (JSON) y repetir **CP-J04** (solo si la cola de P1 está vacía, ver §10).

| # | Qué | Detalle | Sección |
|---|---|---|---|
| 1 | **Fase 0: copia de la configuración** | Exportar las 2 reglas, capturas de flujos, SLA, colas y formularios; anotar el uso de automatización y **desactivar el pago por uso** (viene activado) | §9 fase 0 |
| 2 | **6 resoluciones** | Resuelto · Resuelto con solución temporal · Duplicado · Cancelado por el usuario · Reclasificado · Sin respuesta del usuario. Campo Resolución en las pantallas de Resolver (111) y Cancelar (101) (pantalla 10011); fijarla en las acciones de transición de R-03. Ver qué ID reciben y corregir `servicedesk.customer.transition.resolution` de los flujos de solicitudes (hoy apunta a 10000 y 10001, que no existen) | §3 |
| 3 | **Tipo oculto INC-MON para el correo**, y **después** el formulario INC | Crear «INC-MON Alerta por correo» (tipo Incident, solo Resumen y Descripción, sin grupo del portal), asignarlo al canal de correo y repetir CP-J04. Recién entonces agregar a INC: Componente afectado, Impacto, Urgencia, Fecha y hora, Código de soporte; y los nombres de estado para el cliente | §4.1, §4.3 |
| 4 | **R-01 corregida** | Volver a cargar datos → Crear variable `clave` → Editar prioridad con `{{matriz.get(clave)}}` | §5.2 |
| 5 | **Flujo de incidentes** | Agregar Esperando por el cliente (10004), T2 y T3, y Resolver/Cancelar desde 10004. Sin renombrar estados | §2.2, §9 paso 3.1 |
| 6 | **SLA de restablecimiento + ventana** | RE: pausa en 10004, 10006 y 10000; parada en 6 y 10003; quitar «Resolución: configurada». SLA «Interno – Ventana de confirmación», R-05 y R-04 corregida | §6.3, §5.2 |
| 7 | **5 colas en español** | Mis tickets abiertos · P1 y P2 sin resolver · Incidentes por clasificar · Esperando al usuario · SLA por vencer | §6.1 (colas 1, 2, 3, 5, 8) |
| 8 | **Respaldo** | R-10 (falla → INC P2) por webhook entrante + acta de restauración (CP-W68) | §5.3 |
| 9 | **Logs** | Procedimiento §7.5 dentro del runbook de atención y C-07 (exportar antes de cada despliegue) | §7.5, §8 |
| 10 | **Demostración** | CP-J01, CP-J04, CP-J05, CP-J07, CP-J08, CP-J10 | §10 |

**Opcional** (no entra ahora): las otras 5 resoluciones, campos solo para agentes, R-06, R-07, R-08, R-09, R-11, R-11b, R-12, SLA «Espera de proveedor» y «Acuse SOL», colas 4, 6, 7, 9 y 10, cambios C-01…C-06, cierre del portal (D-08, después del piloto), feriados y edición del flujo de solicitudes más allá de la resolución.

Transiciones reales del flujo de incidentes (auditoría del 04/12): Create **1** · Investigate **31** · Pending **51** · Close **91** · Cancel **101** (desde 1, 10005, 10006; pantalla 10011) · Resolve **111** (desde 1, 10005; pantalla 10011) · Back to work in progress **121** (10000 → 10005; pantalla 10015; ya borra la resolución con `sd.resolution.clear`). En los flujos de solicitudes: Cancel request **901/921**, Resolve **761**.

---

## 1. Análisis de brechas

Prioridad: **Alta** = el profesor lo verá fallar o rompe una medición del SLA; **Media** = el proceso funciona pero incompleto; **Baja** = orden o documentación.

| # | Hallazgo (Jira real o plataforma, 04/12/2026) | Qué dice el informe | Impacto | Corrección (sección) | Prioridad |
|---|---|---|---|---|---|
| B-01 | **Resuelto el 05/12:** el VPS ya corre la v1.6.2 (la Ayuda y el pie muestran «Reportar un problema» → `…/servicedesk/customer/portal/1`, verificado en producción). Texto original: no estaba confirmado que el VPS corriera la v1.6.2: sin ella no aparece «Reportar un problema» en la web. **Ojo:** el texto «mochila de captura» del login **no prueba** que falte el despliegue, porque la v1.6.2 de `prueba2` todavía lo tiene (`web/templates/web/login.html`, pendiente 13 del `08-…`). La prueba correcta es el enlace del pie de página | 14.7.2 (canales), 06 pendiente 1 | Los usuarios no llegan al portal desde la web; CP-W35/36/49 fallan | Desplegar (propietario): `cd /srv/riachuelo && git pull && bash deploy/actualizar.sh`; verificar el pie | **Alta** |
| B-02 | Los 11 formularios solo piden Resumen y Descripción. Ejemplo real: **SOP-8** «Error al iniciar sesion», descripción «error», prioridad Medium por defecto, sin asignar | AT-19 tabla AT19-04 pide tipo, componente, impacto, prioridad, fecha y hora; 14.7.7 pide «celular, sesión y hora» | No se puede clasificar ni priorizar; todo cae en P3 con 4 h de respuesta aunque sea una caída | Formulario INC nuevo (§4) | **Alta** |
| B-03 | La prioridad no se calcula: todo entra en Medium salvo lo que trae el monitor | 14.7.5 define P1–P4 por impacto | Un P1 reportado por el portal tiene meta de 4 h en vez de 30 min | Matriz impacto × urgencia + regla R-01 (§4, §5) | **Alta** |
| B-04 | **No hay ninguna resolución** en el sitio | 14.7.10 usa «resolverse» como fin | Las 3 colas (`resolution = Unresolved`) muestran tickets Completados y Cancelados; no se puede marcar «Duplicado»; los informes «creados vs. resueltos» y KPI-14/15 no son confiables | Crear 11 resoluciones y fijarlas en las transiciones (§3); colas por `statusCategory` (§6) | **Alta** |
| B-05 | Colas en inglés («All open», «Assigned to me», «Open tasks») y con JQL que depende de la resolución | — | Los agentes ven tickets cerrados mezclados con los abiertos | 10 colas en español (§6.1) | **Alta** |
| B-06 | El flujo de incidentes **no tiene** «Esperando por el cliente»; el SLA de restablecimiento se pausa en un estado al que un incidente nunca llega | 14.7.10: «Se pausa en Esperando por el cliente» | El informe describe una pausa que en Jira no existe; los agentes usan «Pending», que no pausa nada | Agregar el estado al flujo (§2.2) | **Alta** |
| B-07 | «Pending» sin criterio de uso ni efecto en el SLA | 14.7.8 excluye la indisponibilidad de terceros (Supabase, Cloudinary, Telegram, Hostinger, mapas) | El tiempo de un proveedor caído cuenta como incumplimiento del equipo; o al revés, se usa para «esconder» tickets | Usar Pending como «En espera de tercero» (nombre para el cliente, sin renombrar el estado global), con campo obligatorio y pausa controlada (§2.3) | Media |
| B-08 | Los incidentes quedan en «Completado» para siempre: no hay cierre automático ni ventana para que el usuario diga «sigue fallando» | 14.2 «Confirmación y cierre: el solicitante confirma» | Nadie confirma; no hay reapertura medible | Ventana de 2 días de servicio + cierre automático R-05 (§2, §5) | Media |
| B-09 | «Back to work in progress» reabre, pero el SLA de restablecimiento ya se detuvo en Completado: la reapertura no suma tiempo | 14.7.5: el restablecimiento termina cuando el servicio vuelve a operar | Una «falsa resolución» queda como cumplida | El SLA se **pausa** en Resuelto y se detiene en Cerrado/Cancelado (§2.4, §6.3) | Media |
| B-10 | Las SOL no tienen meta de primera respuesta (el SLA 1 solo filtra Incidents) | 14.7.6 da plazos de atención; 14.7.2 «soporte en jornada inmediato» para SOL-07 | Un pedido urgente (bloqueo de cuenta) no recibe acuse | SLA interno «Acuse SOL» (§6.4) | Media |
| B-11 | Regla 2 (monitor UP) no cierra caídas en «Pending» y no fija resolución | 06 «No cierra caídas en Pending» | Caídas que quedan abiertas con el SLA corriendo | Ajustar R-03 (§5) | Media |
| B-12 | No hay aviso antes de que venza un SLA ni escalamiento al nivel 3 | 14.7.9: si se excede el restablecimiento interviene el nivel 3 | Los incumplimientos se descubren en el informe quincenal | R-07 y R-08 (§5) | Media |
| B-13 | Nadie queda asignado al crear (SOP-8) | 14.7.9 niveles 1–3 por componente | Los tickets esperan a que alguien los vea | Asignación por componente dentro de R-01 + cola «Sin asignar» | Media |
| B-14 | **No hay respaldos:** Supabase Free dice «Last backup: No backups»; `manage.py respaldo` falla dentro del contenedor; si un respaldo falla nadie abre incidente; la prueba de restauración (CP-W68) está pendiente | SLA-09: semanal, RPO 7 días, RTO ≤ 4 h; AT-20 §5 | SLA-09 no se puede demostrar | Integrar el script del VPS (`deploy/respaldo/`, lo diseña otro agente) con R-10/R-11/R-12 (§5.3) | **Alta** |
| B-15 | **Logs:** Docker guarda 10 MB × 3 por contenedor y **los borra cada vez que `actualizar.sh` recrea los contenedores**; no hay exportación; nadie sabe si los logs están en la web, en el VPS o en Jira | AT-18: «Logs de Django con traceId» | Un incidente de hace una semana puede no tener ningún log | §7 (tres capas, exportación semanal y antes de cada despliegue) | **Alta** |
| B-16 | El `traceId` existe (cabecera `X-Trace-Id`, cuerpo de error de la API, `audit_events.trace_id`) pero **ninguna pantalla de la web lo muestra** (500, 404, 403, aviso de HTMX) | SLA-02, AT-18 | El usuario no puede dar el dato que une su reporte con el log | C-01, C-02 (§8) | Media |
| B-17 | El monitor solo consulta `/api/v1/health` (prueba la base de datos). No detecta worker de IA detenido ni avisos de Telegram que no salen. **Y no se puede «arreglar» haciendo fallar `/health`:** la app lo usa para decidir si sincroniza (ver C-04) | SLA-06, SLA-07 son P2 en 14.7.5 | Fallas P2 que nadie detecta hasta que el especialista lo nota | Endpoint nuevo + monitor de palabra clave (C-04, SC-10) | Media |
| B-18 | Portal con acceso **abierto**: cualquiera puede registrarse y crear tickets; la organización «Agrícola Riachuelo S.A.C.» no tiene miembros | 14.2 «Validación: se verifica que el rol del solicitante tenga permiso» | Spam; reportes por organización vacíos | Restringir a clientes agregados (decisión del propietario, §9 paso 3.4) | Media |
| B-19 | El canal principal de 14.7.2 es el grupo de Telegram del piloto: lo que se reporta allí no llega a Jira | 14.7.10: Jira es la fuente de KPI-14 y KPI-15 | KPI-14/15 subestimados | Regla de trabajo N1: todo reporte por Telegram se registra en Jira en ≤ 30 min con «Crear solicitud en nombre de» | Media |
| B-20 | Cambió la facturación de Automation el **03/12/2026**: ahora se cuentan **pasos**, no ejecuciones | — | Si se agota el cupo, las reglas (incluido el monitor) se detienen hasta el mes siguiente | Presupuesto de pasos (§5.1); revisar el uso cada semana | Media |
| B-21 | Prioridades en inglés (Highest…Lowest) | 14.7.10: P1=Highest, P2=High, P3=Medium, P4=Low | Confusión menor | **No renombrar** (rompe el JQL guardado de SLA y reglas); escribir P1–P4 en la descripción de cada prioridad | Baja |
| B-22 | Calendario sin feriados | 14.7.2: «salvo feriados sin jornada de campo» | Los plazos corren en feriados sin jornada | Cargar los feriados que confirme la jefatura de fundo | Baja |
| B-23 | 9 tipos de solicitud de la plantilla en inglés, ocultos | — | Ninguno (no se ven en el portal) | Dejarlos ocultos; borrarlos solo si `project = SOP AND "Request Type" = …` no devuelve tickets | Baja |
| B-24 | 14.7.10 y `06-…` dicen que la pausa en «Esperando por el cliente» aplica a incidentes y que «todo está activo» | — | El informe no coincide con Jira | Actualizar 14.7.10 y `06-…` cuando se aplique este diseño (§9 fase 4) | Baja |
| B-25 | La ficha AT19-04 del Anexo 80 tiene todo «Pendiente» y su clasificación INC-01…INC-10 no existe en Jira | AT-19 §2 y §6 | No hay evidencia del procedimiento | El campo «Componente afectado» se mapea a INC-01…10 (§4.1) | Baja |
| B-26 | El canal de correo (por donde entran UptimeRobot y los reenvíos) crea tickets con el tipo **INC**. Si INC recibe campos obligatorios además de Resumen y Descripción, **los correos dejan de crear tickets** (KB de Atlassian *requests not created due to too many required fields*) y se rompen R-02/R-03 | 14.7.10 (monitoreo SLA-01) | El monitor deja de abrir P1 sin que nadie lo note | Tipo oculto **INC-MON** para el correo **antes** de tocar el formulario INC (§4.3) | **Alta** |
| B-27 | Los flujos de solicitudes tienen la propiedad `servicedesk.customer.transition.resolution` apuntando a las resoluciones 10000 y 10001, que **no existen** (Cancel request 901/921, Resolve 761) | — | Al crear resoluciones, las transiciones del cliente pueden fijar una resolución inesperada o ninguna | Verificar qué ID reciben las resoluciones nuevas y ajustar la propiedad (§3) | Media |

---

## 2. Ciclo de vida del incidente (ITIL 4)

### 2.1 Principios de diseño

- **Pocos estados, cada uno con un significado distinto para el SLA.** «Reabierto» y «Duplicado» **no son estados**: «Reabierto» es una transición más una etiqueta (`reabierto`) y «Duplicado» es una **resolución**. Así se cubren todos los casos sin multiplicar estados ni colas, como recomienda ITIL 4 (el estado dice *quién tiene la pelota*; la resolución dice *cómo terminó*).
- **Escalar tampoco es un estado:** escalar a nivel 2 o 3 (14.7.9) es cambiar el responsable y dejar un comentario interno. El estado «Escalated» no se usa en incidentes.
- **Se reutilizan los estados que ya existen** (mismos ID): no hay que migrar tickets y el JQL por ID sigue funcionando.
- **Nombres:** el agente ve el nombre del estado; el cliente ve el «nombre mostrado a los clientes» que se configura por tipo de solicitud en el portal. **Los estados globales no se renombran** (un cambio de nombre afecta a todo el sitio): en Jira siguen llamándose «Work in progress» y «Pending». En este documento «En atención» y «En espera de tercero» son su **significado** y el nombre que ve el cliente.

| Estado (ID) | Nombre para el agente (sin cambios) | Nombre en el portal (cliente) | Categoría | Significado |
|---|---|---|---|---|
| Abierta (1) | Abierta | **Recibido** | Por hacer | Pendiente de que un agente lo tome (= «pendiente») |
| Work in progress (10005) | Work in progress (= **En atención**) | **En atención** | En curso | Un agente asignado diagnostica o corrige |
| Esperando por el cliente (10004) | Esperando por el cliente | **Esperando tu respuesta** | En curso | Falta un dato del usuario (estado nuevo en este flujo) |
| Pending (10006) | Pending (= **En espera de tercero**) | **En espera de un proveedor externo** | En curso | La causa es una caída confirmada de Supabase, Cloudinary, Hostinger, Telegram o del proveedor de mapas |
| Completado (10000) | Completado (= **Resuelto**) | **Resuelto: avísanos si sigue fallando** | Hecho | Servicio restablecido; corre la ventana de confirmación |
| Cerrada (6) | Cerrada | **Cerrado** | Hecho | Final. No se reabre |
| Cancelado (10003) | Cancelado | **Cancelado** | Hecho | Final: duplicado, cancelado por el usuario, reclasificado o sin respuesta |

### 2.2 Diagrama de estados (incidentes)

```mermaid
stateDiagram-v2
    direction LR
    state "Abierta (Recibido)" as AB
    state "En atención" as EA
    state "Esperando por el cliente (Esperando tu respuesta)" as EC
    state "En espera de tercero (Proveedor externo)" as ET
    state "Completado = Resuelto" as RS
    state "Cerrada" as CE
    state "Cancelado" as CA

    [*] --> AB: T0 Crear
    AB --> EA: T1 Atender
    AB --> EC: T2 Pedir información
    EA --> EC: T2 Pedir información
    EC --> EA: T3 Respuesta del usuario (R-04)
    EA --> ET: T4 Esperar a proveedor
    ET --> EA: T5 Reanudar
    AB --> RS: T6 Resolver
    EA --> RS: T6 Resolver
    EC --> RS: T6 Resolver
    ET --> RS: T6 Resolver (R-03 o agente)
    RS --> EA: T7 Reabrir (cliente comenta, R-04)
    RS --> CE: T8 Cerrar (R-05 al vencer la ventana)
    AB --> CA: T9 Cancelar
    EA --> CA: T9 Cancelar
    EC --> CA: T9 Cancelar (R-06 sin respuesta)
    ET --> CA: T9 Cancelar
    CE --> [*]
    CA --> [*]
```

### 2.3 Transiciones, responsables y efecto en cada SLA

Siglas de los SLA (detalle en §6.3): **PR** = Tiempo de primera respuesta · **RE** = Tiempo de restablecimiento de incidentes · **VC** = Interno – Ventana de confirmación (16 h de servicio = 2 días) · **EP** = Interno – Espera de proveedor (4 h de servicio, AT-20).

| Transición (nombre en Jira) | Desde → hacia | Quién la ejecuta | Condición / validador | PR | RE | Internos |
|---|---|---|---|---|---|---|
| **T0 Crear** | — → Abierta | Usuario (portal o correo); N1 «en nombre de» un usuario que reportó por Telegram; UptimeRobot (correo); R-10 (respaldo fallido) | Formulario INC (§4) | **Inicia** | **Inicia** | — |
| **T1 Atender** (hoy «Investigate», 31) | Abierta → En atención | Agente N1 o N2 | El agente se asigna el ticket y revisa la prioridad calculada. *Opcional:* regla que asigne a quien ejecuta la transición si está vacío (no hay post-función nativa para eso) | **Para** (cumplido si a tiempo) | Sigue | — |
| **T2 Pedir información** (nueva) | Abierta, En atención → Esperando por el cliente | Agente | Pantalla con **comentario público obligatorio** (qué dato falta) | Para (si seguía) | **Pausa** | — |
| **T3 Respuesta del usuario** (nueva) | Esperando por el cliente → En atención | Automatización R-04 cuando el cliente comenta; o el agente | — | — | **Reanuda** | — |
| **T4 Esperar a proveedor** (hoy «Pending», solo desde En atención) | En atención → En espera de tercero | Agente N2 | Campo **«Proveedor externo» obligatorio** + comentario interno con la evidencia (página de estado del proveedor o número de su ticket) | — (ya paró) | **Pausa** | EP **inicia** |
| **T5 Reanudar** (hoy «Investigate» desde Pending) | En espera de tercero → En atención | Agente | — | — | **Reanuda** | EP para |
| **T6 Resolver** (hoy «Resolve») | Abierta, En atención, Esperando por el cliente, En espera de tercero → Completado | Agente; R-03 cuando UptimeRobot avisa «UP» | Pantalla con **Resolución obligatoria** (Resuelto / Resuelto con solución temporal / No reproducible / Funciona según lo diseñado) y **comentario público** con la solución | Para (si seguía) | **Pausa** (el reloj queda detenido a la hora real del restablecimiento) | VC **inicia**; EP para |
| **T7 Reabrir** (hoy «Back to work in progress», 121) | Completado → En atención | El **cliente** al comentar mientras está Resuelto (R-04 ejecuta la transición) o el agente | Solo mientras esté en Completado (la ventana). La transición 121 **ya borra la resolución** (`sd.resolution.clear`). R-04 agrega la etiqueta `reabierto` | — | **Reanuda el mismo ciclo** (el tiempo anterior cuenta) | VC para |
| **T8 Cerrar** (hoy «Close») | Completado → Cerrada | R-05 al vencer VC; el agente si el usuario confirma antes | — | — | **Para** (veredicto final: cumplido o incumplido) | VC para |
| **T9 Cancelar** (hoy «Cancel», más desde Esperando) | Abierta, En atención, Esperando por el cliente, En espera de tercero → Cancelado | Agente; R-06 (sin respuesta); R-03 (ticket «Monitor is UP») | **Resolución obligatoria** (Duplicado / Cancelado por el usuario / Reclasificado / Sin respuesta del usuario). Duplicado: enlazar «duplica a SOP-x». Reclasificado: crear antes la SOL o la historia del backlog y enlazarla | Para | **Para** | Todos paran |

La transición existente «Close» desde Cancelado → Cerrada se puede dejar (no hace daño), pero no se usa: Cancelado ya es final.

**Casos especiales**

| Caso | Cómo se trata |
|---|---|
| El usuario escribe en un ticket **Cerrado** | No se reabre (en ITIL 4, Cerrado es final). El agente crea un INC nuevo, lo enlaza con «se relaciona con SOP-x» y agrega la etiqueta `recurrente`. Dos `recurrente` del mismo componente en un mes ⇒ candidato a **problema**: historia de causa raíz en el Product Backlog (14.7.9) |
| Llega por **Telegram o teléfono** | N1 lo registra en ≤ 30 min con «Crear solicitud en nombre de» el usuario; la hora real va en «Fecha y hora en que ocurrió» |
| Es en realidad un **pedido** (alta de cuenta, olvido de contraseña, capacitación) | T9 con resolución **Reclasificado**, después de crear la SOL correspondiente en nombre del usuario y enlazarla. SOP-8 probablemente es esto o un INC-07: hay que preguntar (T2) |
| Lo reporta otra persona y ya existe | T9 con **Duplicado** + enlace; agregar al segundo usuario como participante del ticket original |
| **Incidente mayor** (P1) | R-01/R-02 lo marcan Highest; el agente avisa además en el grupo de Telegram del piloto (14.7.2) y, si supera 4 h, evalúa AT-20 |
| **P1 fuera de horario o en feriado** | 14.7.2: fuera del horario «solo se atienden incidentes de prioridad crítica, **sin plazo comprometido**». Los SLA no corren fuera del calendario: PR y RE empiezan a contar el **siguiente día de servicio a las 06:00**. Si R-02 abre un Highest fuera de horario, la regla envía **correo a los 3 agentes** y quien lo vea avisa en el **grupo de Telegram** del piloto; se atiende con el mejor esfuerzo. Toda caída fuera de horario se registra en el informe quincenal (aunque no cuente para SLA-01, que se mide en el horario de servicio) |
| Se resolvió con **solución temporal** | Resolución «Resuelto con solución temporal» + historia de causa raíz en el backlog. El SLA RE se cumple (14.7.5: «aunque sea con una solución temporal») |

### 2.4 Decisiones de diseño justificadas

**¿Por qué RE se pausa en Resuelto en vez de detenerse?** Con una pausa, el reloj se congela a la hora exacta en que el servicio volvió (lo que pide 14.7.5) y, si el usuario reabre, sigue contando **en el mismo ciclo**: una solución que no funcionó no regala otras 4 h. El veredicto final (cumplido o incumplido, fuente de KPI-14) queda fijo al cerrar o cancelar. Consecuencia visible: durante los 2 días de la ventana el SLA aparece «en pausa» en vez de «cumplido». Es lo esperado.

**¿Por qué una ventana de 2 días de servicio (16 h) para reabrir?** Es el plazo más largo de las SOL (14.7.6) y cubre una jornada completa más la siguiente: el operador o el especialista vuelven a usar la función al día siguiente y pueden comprobarla. Más larga deja tickets sin cerrar; más corta no da tiempo a probar en campo.

**¿«En espera de tercero» pausa RE? Sí, con controles.** Motivos: (a) 14.7.8 dice que la indisponibilidad de Supabase, Cloudinary, Telegram Bot API, Hostinger o los proveedores de mapas **no es incumplimiento del SLA**; (b) ITIL 4 recomienda medir lo que el proveedor controla. Controles para que no se use para esconder tickets:

1. Solo se entra desde «En atención» (la primera respuesta ya ocurrió) y con el campo «Proveedor externo» y evidencia.
2. **No vale** si la causa es nuestra: proyecto de Supabase pausado por inactividad o sin respaldo (plan Free), cuota de Cloudinary agotada, token de Telegram vencido, VPS sin memoria o disco. Eso es responsabilidad del equipo y RE sigue corriendo (se queda en «En atención»).
3. A las 4 h de servicio en espera, R-09 avisa: se evalúa activar AT-20 y se informa a la jefatura de fundo (14.7.8, AT-20 §6).
4. SLA-01 (disponibilidad medida por UptimeRobot) **no se pausa**: esos minutos se reportan en el informe quincenal y se excluyen allí con su justificación.

**¿«Esperando por el cliente» pausa RE? Sí** (ya estaba en 14.7.10): el retraso es del cliente (14.7.8, «retrasos imputables al cliente»). Si no responde en 3 días de servicio (≈ 4 días naturales), R-06 cancela con «Sin respuesta del usuario» tras un recordatorio.

### 2.5 Ciclo de vida de las solicitudes (SOL-01 a SOL-08)

Flujo existente «Service Request Fulfilment», sin estados nuevos; solo resoluciones, nombres para el cliente y ventana de cierre.

```mermaid
stateDiagram-v2
    direction LR
    state "Esperando por ayuda (Recibida)" as EAY
    state "En curso (En atención)" as ENC
    state "Esperando por el cliente (Esperando tu respuesta)" as ECL
    state "En espera de tercero (En espera de aprobación)" as PEN
    state "Escalado" as ESC
    state "Resuelta (Atendida)" as RES
    state "Cerrada" as CER
    state "Cancelado" as CAN
    [*] --> EAY
    EAY --> ENC
    ENC --> ECL
    ECL --> ENC: comentario del cliente (R-04)
    ENC --> PEN: falta aprobación del jefe de fundo (14.3)
    PEN --> ENC
    ENC --> ESC
    ESC --> ENC
    ENC --> RES
    RES --> ENC: reabrir (R-04)
    RES --> CER: R-05 al vencer la ventana
    EAY --> CAN
    ENC --> CAN
    ECL --> CAN: R-06 sin respuesta
    PEN --> CAN
    CER --> [*]
    CAN --> [*]
```

| Estado | Efecto en «Plazo de atención de solicitudes» | Efecto en «Interno – Acuse SOL» (opcional, §6.4) |
|---|---|---|
| Esperando por ayuda (10002) | Corre | Corre |
| En curso (3) / Escalado (10008) | Corre | Para al entrar |
| Esperando por el cliente (10004) | Pausa | Para al entrar |
| En espera de tercero (10006): **aprobación del jefe de fundo** (SOL-01, 14.3) o proveedor | Pausa (retraso imputable al cliente o a un tercero) | Para al entrar |
| Resuelta (5) | **Para** (el pedido quedó atendido; una reapertura no reinicia el plazo, se registra con la etiqueta `reabierto`) | — |
| Cancelado / Cerrada | Para | Para |

Diferencia deliberada con los incidentes: el plazo de una solicitud mide **cumplir el pedido** (14.7.6), y eso ocurre una sola vez; en un incidente lo que importa es el tiempo total hasta que el servicio realmente vuelve.

Validación de 14.2 («se verifica que el rol del solicitante tenga permiso»): si quien pide no está autorizado, T9 con resolución **Rechazada (sin autorización)**. SOL-08 se atiende creando la historia en el tablero SCRUM y resolviendo con **Enviada al Product Backlog**.

---

## 3. Resoluciones a crear

Hoy no existe ninguna. Se crean en *Configuración (⚙) → Elementos de trabajo → Resoluciones* (o con `POST /rest/api/3/resolution`). Son **globales** del sitio.

| # | Resolución (nombre exacto) | Descripción | Se fija en |
|---|---|---|---|
| 1 | Resuelto | El servicio volvió a funcionar con una solución definitiva | INC: T6 Resolver · R-03 (caída cerrada por el monitor) |
| 2 | Resuelto con solución temporal | Restablecido con un rodeo; la causa raíz queda en el backlog | INC: T6 |
| 3 | No reproducible | No se pudo reproducir con los datos dados; se explicó al usuario | INC: T6 |
| 4 | Funciona según lo diseñado | No era una falla: así funciona el sistema (por ejemplo, la IA solo sugiere) | INC: T6 |
| 5 | Atendida | La solicitud se cumplió | SOL: Resolve |
| 6 | Enviada al Product Backlog | SOL-08 o mejora convertida en historia de usuario | SOL: Resolve |
| 7 | Rechazada (sin autorización) | El rol del solicitante no puede pedirlo (14.2) | SOL: Cancel |
| 8 | Duplicado | Ya existía otro ticket (enlazar «duplica a») | INC y SOL: Cancel · R-03 (ticket «Monitor is UP») |
| 9 | Cancelado por el usuario | El usuario retiró el pedido o el problema desapareció antes de atenderlo | INC y SOL: Cancel |
| 10 | Reclasificado | Era una solicitud y no un incidente, o al revés; se creó el ticket correcto | INC y SOL: Cancel |
| 11 | Sin respuesta del usuario | Se pidió información y no hubo respuesta en 3 días de servicio | INC y SOL: Cancel · R-06 |

**Núcleo (§0):** solo las 6 primeras necesarias para incidentes: 1, 2, 8, 9, 10 y 11. Las demás (3, 4, 5, 6, 7) son **opcionales**.

**Lo mínimo que basta:** el campo **Resolución** en la pantalla de Resolver (111) y Cancelar (101), ambas pantalla 10011, y la resolución fijada dentro de las acciones de transición de las reglas (R-03, R-05, R-06). Resolución por defecto del sitio: «Resuelto».

*Opcional:* limitar qué resoluciones ofrece cada transición con la propiedad `jira.field.resolution.include` (ID separados por comas; se ven en `GET /rest/api/3/resolution`). Sin ella el agente ve las 11 y elige la que corresponde según la tabla.

**Flujos de solicitudes:** sus transiciones del cliente (Cancel request 901/921, Resolve 761) tienen la propiedad `servicedesk.customer.transition.resolution` apuntando a las resoluciones **10000 y 10001, que hoy no existen**. Al crear las resoluciones, ver qué ID obtienen (`GET /rest/api/3/resolution`) y ajustar esa propiedad para que apunte a «Resuelto»/«Atendida» y «Cancelado por el usuario».

**Reabrir:** en incidentes, la transición 121 ya borra la resolución (`sd.resolution.clear`). En SOL, «Back to in progress» necesita lo mismo (comprobarlo; si no la borra, *opcional*: post-función *Actualizar campo → Resolución → Ninguna*). **Cerrar** conserva la resolución que ya tenía.

Las automatizaciones no muestran pantallas: R-03, R-05 y R-06 deben **fijar la resolución dentro de la acción de transición** (campo «Resolución» en «Más opciones»).

Los tickets ya terminados (SOP-1…7) seguirán sin resolución; no importa porque las colas nuevas usan `statusCategory` (§6.1).

---

## 4. Formulario INC rediseñado y matriz de prioridad

### 4.1 Campos del formulario «INC - Reportar un incidente del sistema» (tipo de solicitud 10)

> **Antes de tocar este formulario: crear INC-MON (§4.3).** INC es hoy el tipo del **canal de correo**. Un correo solo trae asunto y cuerpo: si INC tiene más campos obligatorios, Jira **no crea el ticket** y UptimeRobot, R-02 y R-03 dejan de funcionar sin aviso.

Texto de la introducción del formulario: *«Usa este formulario cuando algo que antes funcionaba falla. Para pedir una cuenta, un desbloqueo, un celular nuevo o una capacitación, elige la solicitud SOL que corresponde. Atención: lunes a sábado de 06:00 a 14:00 (hora de Lima).»*

| # | Etiqueta en el portal | Campo Jira | Tipo | Opciones exactas | Oblig. | Ayuda para el usuario |
|---|---|---|---|---|---|---|
| 1 | ¿Qué falló? | Resumen (sistema) | Texto de una línea | — | Sí | «Una línea: qué intentabas hacer y qué pasó. Ej.: *No puedo confirmar el caso: sale “Error del servidor”*.» |
| 2 | Componente afectado | **Componente afectado** (personalizado, nuevo) | Lista de selección única | `Plataforma web (casos, panel, reportes)` · `App móvil (captura, cámaras, vinculación)` · `Sincronización (subida de fotos y datos)` · `Análisis de IA` · `Avisos por Telegram` · `Mapa` · `Inicio de sesión, cuentas o permisos` · `Otro / no sé` | Sí | «Elige dónde viste el problema. Si no estás seguro, elige *Otro / no sé*.» |
| 3 | ¿A quiénes afecta? | **Impacto** (reutilizar el campo *Impact* de la plantilla ITSM si existe, traduciendo sus opciones; si no, crear uno) | Lista de selección única | `Crítico: se perdieron fotos o datos, o salió un aviso de un caso no confirmado` · `Alto: nadie puede usar la web, o la app no captura en ningún juego de celulares` · `Medio: falla una función importante, pero se puede seguir trabajando` · `Bajo: falla algo menor (mapa, miniaturas, reporte, textos o aspecto)` | Sí | «Piensa en cuánta gente y cuánto trabajo se detiene, no en lo molesto que es.» |
| 4 | ¿Qué tan urgente es? | **Urgencia** (*Urgency* de la plantilla o nuevo) | Lista de selección única | `Alta: impide la jornada de hoy y no hay forma de seguir` · `Media: hay una forma de seguir, pero debe quedar listo antes de la próxima jornada` · `Baja: puede esperar unos días` | Sí | «Si hay una forma de seguir trabajando (por ejemplo, la app guarda las fotos sin internet), la urgencia es Media.» |
| 5 | ¿Cuándo pasó? | **Fecha y hora en que ocurrió** (nuevo) | Selector de fecha y hora | — | Sí | «Aproximada está bien. Hora de Lima.» Es lo que permite buscar el log aunque no haya código de soporte |
| 6 | Código de soporte | **Código de soporte (traceId)** (nuevo) | Texto de una línea | — | No | «Si la pantalla de error muestra un *Código de soporte* (16 letras y números, por ejemplo `3f9a1c0b7d2e4a11`), cópialo aquí. En la app: usa *Exportar diagnóstico* y adjunta el archivo.» |
| 7 | Pasos y detalle | Descripción (sistema) | Párrafo | Texto inicial: «1. Qué estabas haciendo: … 2. Qué esperabas: … 3. Qué pasó (mensaje exacto): … 4. Celular o juego / navegador: … 5. Lote e hilera, si aplica: …» | Sí | «Copia el mensaje tal como salió. No escribas contraseñas.» |
| 8 | Adjuntos | Adjunto (sistema) | Archivo | — | No (recomendado) | «Captura de pantalla, foto del mensaje o el archivo de diagnóstico de la app.» |

Campos **solo para agentes** (no van en el portal; en la vista del ticket):

| Campo | Tipo | Opciones | Uso |
|---|---|---|---|
| Código AT-19 | Lista | INC-01 … INC-10 (Anexo 80, tabla AT19-01) | Informe de incidentes por tipo (AT19-06) |
| Proveedor externo | Lista | Supabase · Cloudinary · Hostinger (VPS) · Telegram Bot API · Proveedor de mapas · UptimeRobot · Otro | Obligatorio en T4 |
| Causa raíz | Párrafo | — | Se llena al resolver; alimenta el backlog |

Correspondencia sugerida Componente → Código AT-19 (el agente la confirma): Plataforma web → INC-08 · App móvil → INC-01 · Sincronización → INC-02 (o INC-05 si es Cloudinary) · Análisis de IA → INC-06 · Avisos por Telegram → INC-09 · Mapa → INC-08 · Inicio de sesión → INC-07 · Otro → INC-03, INC-04 o INC-10 según el diagnóstico.

Nombres de estado para el cliente: los de la tabla §2.1 (*Configuración del espacio → Tipos de solicitud → INC → Estados del flujo de trabajo → Nombre mostrado a los clientes*).

### 4.2 Matriz impacto × urgencia → prioridad

| Impacto \ Urgencia | **Alta** | **Media** | **Baja** |
|---|---|---|---|
| **Crítico** (pérdida de evidencias o aviso indebido) | P1 · Highest | P1 · Highest | P1 · Highest |
| **Alto** (servicio inutilizable para todos) | P1 · Highest | P1 · Highest | P1 · Highest |
| **Medio** (función crítica falla, el trabajo sigue) | P2 · High | P2 · High | P3 · Medium |
| **Bajo** (falla parcial o cosmética) | P3 · Medium | P3 · Medium | P4 · Low |

Coherencia con 14.7.5:

- **P1** = «el servicio no puede usarse y no hay alternativa» (web o API caídas para todos, la app no captura en ningún juego), «pérdida o corrupción de evidencias» y «aviso sobre un caso no confirmado»: por eso *Crítico* y *Alto* son P1 con **cualquier** urgencia. Si ocurre fuera de horario, ver «P1 fuera de horario» en §2.3.
- **P2** = «worker detenido, un controlador no sincroniza, avisos no salen, falla la vinculación en un juego»: *Medio* con urgencia Alta o Media.
- **P3** = «capas del mapa, miniaturas, CSV, catálogo mal cargado»: *Bajo* con urgencia Alta o Media, o *Medio* que puede esperar.
- **P4** = «consultas, ajustes visuales o de textos»: *Bajo* × *Baja*.
- La prioridad la **propone** la regla R-01 y la **confirma el agente** en T1 (ITIL 4: el usuario declara impacto y urgencia; el proveedor fija la prioridad). Cambiar la prioridad recalcula las metas de PR y RE.
- Los correos entran como **INC-MON** (§4.3), sin impacto ni urgencia: R-01 no los toca. Las alertas de UptimeRobot salen en Highest o High por R-02; los demás correos quedan con la prioridad por defecto (Medium) y aparecen en la cola «Por clasificar», donde N1 completa los campos y confirma la prioridad.
- *Lowest* no se usa; si aparece, cuenta como P4.

### 4.3 Tipo oculto «INC-MON Alerta por correo» (canal de correo)

| Paso | Qué | Comprobación |
|---|---|---|
| 1 | Crear el tipo de solicitud **«INC-MON Alerta por correo»** con tipo de trabajo **Incident**, solo **Resumen** y **Descripción**, **sin grupo del portal** (oculto) | Su categoría de ticket debe ser **Incidents** (igual que INC), para que los SLA PR y RE, las colas (`issuetype = 10003`) y los informes lo traten como incidente. Si en *Tipos de solicitud* aparece en «Incidentes», está bien |
| 2 | *Configuración del espacio → Canales → Correo*: cambiar el tipo de solicitud del canal de **INC** a **INC-MON** | La dirección del portal no cambia; el filtro de Gmail sigue igual |
| 3 | Repetir **CP-J04** inmediatamente (solo si la cola de P1 está vacía) | DOWN → INC-MON Highest; UP → DOWN en Completado y UP cancelado como Duplicado |
| 4 | Recién ahora cambiar el formulario INC (§4.1) | Repetir CP-J04 y CP-J01 |

Ajustes que trae INC-MON:

- **R-01** sigue filtrando «Tipo de solicitud = INC» (no toca INC-MON).
- **R-02** se dispara con «Tipo de solicitud = INC-MON» **y** «Resumen contiene Monitor is DOWN».
- **R-03** busca con `issuetype = 10003` y el resumen; no depende del tipo de solicitud. El ticket «UP» también es INC-MON.
- **SLA:** los objetivos que filtran por `"Ticket category" = Incidents` cubren INC-MON sin cambios; si alguno filtra por tipo de solicitud, agregar INC-MON.
- Un correo que no es del monitor (por ejemplo, un usuario que escribe al soporte) también entra como INC-MON; N1 lo clasifica en la cola «Por clasificar» o lo reclasifica como SOL.

---

## 5. Automatizaciones (plan Free)

### 5.1 Presupuesto de uso

Desde el **03/12/2026** Atlassian cobra la automatización por **pasos**: cada disparador, condición, acción, rama o vuelta de bucle que se ejecuta cuenta 1 paso. El plan Free incluye **1 250 pasos al mes para Jira Service Management** y 150 para Jira, en una bolsa de la organización que se renueva en la **fecha de facturación** de cada mes (no el día 1). Las **2 reglas que ya existen también consumen** de esa bolsa. El **pago por uso viene activado por defecto** (0,50 USD por cada 1 000 pasos extra): hay que **desactivarlo** en la fase 0. **No se cobran** las ejecuciones que terminan sin hacer nada (`NO_ACTIONS_PERFORMED`, desde el 05/11/2026) ni pasos de sistema como «Crear tabla de búsqueda» o «Registrar acción». Si «pago por uso» está desactivado, al llegar al 100 % las reglas **se detienen** hasta el mes siguiente (incluidas las del monitor). Fuentes: *How is my usage calculated?* (support.atlassian.com) y el anuncio *Automation steps start billing on 3 December* (community.atlassian.com).

Supuestos del piloto por mes: 20 INC del portal, 15 SOL, 4 caídas del monitor (4 DOWN + 4 UP), 40 comentarios de clientes (12 provocan una acción), 35 tickets resueltos, 4 respaldos semanales.

| Regla | Pasos por ejecución | Ejecuciones con acción / mes | Pasos / mes |
|---|---|---|---|
| R-01 Prioridad y asignación | 5 | 20 | 100 |
| R-02 P1 por monitor (existente, ajustada) | 3 | 4 | 12 |
| R-03 Cierre por monitor UP (existente, ajustada) | 8 | 4 | 32 |
| R-04 Comentario del cliente (respuesta o reapertura) | 5 | 12 | 60 |
| R-05 Cierre automático | 4 | 35 | 140 |
| R-06 Recordatorio y cancelación por silencio | 4 | 6 | 24 |
| R-07 Aviso antes de vencer (3 reglas) | 3 | 15 | 45 |
| R-08 SLA incumplido → nivel 3 | 4 | 5 | 20 |
| R-09 Proveedor > 4 h → AT-20 | 3 | 1 | 3 |
| R-10/R-11 Respaldos (webhook) | 3 | 5 | 15 |
| R-11b Control semanal del respaldo | 3 | 0–1 | 3 |
| R-12 Prueba de restauración mensual | 2 | 1 | 2 |
| **Total estimado** | | | **≈ 460 (37 % del cupo)** |

Las pruebas del §10 consumen ≈ 60 pasos más. Acciones: revisar cada lunes *Administración → Automatización → Uso*; **desactivar** el pago por uso (viene activado) para no generar cargos; si se pasa del 70 %, desactivar primero R-07 y R-06 (las de comodidad) y nunca R-02/R-03.

Configurar antes la **zona horaria por defecto del sitio = America/Lima** (las reglas programadas usan esa hora).

### 5.2 Reglas de soporte

Condición común para «el que comenta es el cliente»: `{{initiator.accountType}}` es igual a `customer`.

**R-01 «Prioridad por impacto y urgencia y asignación (INC)»** — nueva
- Disparador: *Elemento de trabajo creado*.
- Primera acción: **Volver a cargar datos del elemento** (*Re-fetch work item data*, no cuesta). Los campos que llena el portal pueden no estar disponibles en el instante del disparador; sin esto la regla lee Impacto y Urgencia vacíos.
- Condiciones: Tipo de solicitud = INC; Impacto **no está vacío**; Urgencia **no está vacío** (así no toca los tickets INC-MON del monitor ni los de correo).
- Acciones (los valores inteligentes **no se anidan**: `{{matriz.get({{…}})}}` no funciona; por eso se arma antes una variable):
  1. *Crear tabla de búsqueda* `matriz` (no cuesta): claves `Crítico|Alta`, `Crítico|Media`, `Crítico|Baja` → `Highest`; `Alto|Alta`, `Alto|Media` → `Highest`; `Alto|Baja`, `Medio|Alta`, `Medio|Media` → `High`; `Medio|Baja`, `Bajo|Alta`, `Bajo|Media` → `Medium`; `Bajo|Baja` → `Low`. La clave es la primera palabra de cada opción.
  2. *Crear variable* `clave` (no cuesta) = `{{issue.customfield_IMP.value.split(":").first}}|{{issue.customfield_URG.value.split(":").first}}`. En los valores inteligentes se usa el **ID** del campo, no su nombre (se ve en *Campos personalizados*; `IMP`, `URG` y `COMP` son marcadores).
  3. *Opcional:* *Crear tabla de búsqueda* `responsable`: Componente → accountId del agente (N2 de web e IA para Plataforma web, Análisis de IA, Avisos y Mapa; N2 de app, base e infraestructura para App móvil y Sincronización; N1 para Inicio de sesión y Otro).
  4. *Editar elemento de trabajo* con JSON avanzado: `{"fields":{"priority":{"name":"{{matriz.get(clave)}}"}}}`; con el paso 3, agregar `"assignee":{"id":"{{responsable.get(issue.customfield_COMP.value)}}"}`. Probar con el registro de auditoría de la regla (CP-J01/CP-J02).
  5. *Comentario interno*: «Prioridad propuesta: Impacto {{…}} × Urgencia {{…}} = {{…}}. El agente la confirma al atender.»

**R-02 «P1 para caídas detectadas por el monitor (SLA-01)»** — existente, ajuste menor
- Disparador: *Elemento creado*. Condiciones: Tipo de solicitud = **INC-MON** (§4.3) y Resumen contiene «Monitor is DOWN».
- Acciones: si el resumen contiene «API health» → prioridad Highest (como hoy); si contiene «Servicio» (monitor nuevo de C-04, opcional) → High. Componente afectado = «Plataforma web» (o «Análisis de IA» para el monitor de servicio). **No** agregar comentarios públicos: detendrían la PR sin que nadie haya respondido.
- Si se crea fuera del horario de servicio (`{{now.convertToTimeZone("America/Lima").hour}}` < 6 o ≥ 14, o domingo): *Enviar correo* a los 3 agentes «P1 fuera de horario: avisar en el grupo de Telegram» (ver §2.3, «P1 fuera de horario»).

**R-03 «Cerrar el incidente cuando el monitor vuelve (SLA-01)»** — existente, ajustada
- Disparador: *Elemento creado*. Condición: Resumen contiene «Monitor is UP».
- Rama *Para JQL*: `project = SOP AND summary ~ "\"Monitor is DOWN\"" AND status in (1, 10005, 10004, 10006)` (se agregan 10004 y 10006).
  - Comentario interno «Restablecido según UptimeRobot a las {{now}}»; transición **Resolver** (111) con Resolución = **Resuelto** (desde 10004 y 10006 solo después de agregar esas transiciones en el paso 5 del núcleo; mientras tanto, las caídas en Pending se resuelven a mano).
- En el ticket que disparó: enlace «duplica a» el DOWN; transición **Cancelar** con Resolución = **Duplicado**.

**R-04 «Comentario del cliente: respuesta o reapertura»** — nueva (sustituye la regla estándar «transición al comentar»)
- Disparador: *Elemento comentado* (solo comentarios públicos).
- Condición: el que comenta es el cliente.
- Si/si no:
  - Estado = Esperando por el cliente (10004): transición T3 (INC → En atención) o «Respond to support» (SOL); quitar la etiqueta `recordado` si la tiene.
  - Estado en (Completado 10000, Resuelta 5) **y** el comentario coincide con `(?i)gracias|solucionado|ya funciona|^ok` (condición *Comparación avanzada*: `{{comment.body}}` coincide con la expresión): el usuario está confirmando → transición **Cerrar** (T8, 91) y comentario interno «Cerrado por confirmación del usuario».
  - Estado en (Completado 10000, Resuelta 5) y **no** coincide: transición **Reabrir** (121, ya borra la resolución), etiqueta `reabierto`, comentario interno «Reabierto por el usuario dentro de la ventana de confirmación».
  - Estado en (Cerrada 6, Cancelado 10003): comentario **público** «Este reporte ya está cerrado. Si el problema continúa, crea un nuevo reporte e indica {{issue.key}}.» y comentario interno «El usuario escribió en un ticket cerrado» (no se reabre).
  - Otro estado: nada (no cuesta).

**R-05 «Cierre automático al vencer la ventana de confirmación»** — nueva
- Disparador: *Umbral de SLA* → SLA «Interno – Ventana de confirmación» → **incumplido**.
- Condición: Estado en (10000, 5).
- Acciones: comentario público «Damos por solucionado tu reporte. Si el problema vuelve, crea uno nuevo y menciona {{issue.key}}.»; transición **Cerrar**.

**R-06 «Recordatorio y cancelación por falta de respuesta»** — nueva
- Disparador: *Programado*, lunes a sábado a las 13:00 (hora de Lima), sin JQL en el disparador.
- Rama 1 *Para JQL*: `project = SOP AND status = 10004 AND NOT status CHANGED AFTER -3d AND (labels is EMPTY OR labels != recordado)` → comentario público «Te recordamos que esperamos tu respuesta para seguir con {{issue.key}}» y etiqueta `recordado` (así no se repite cada día, sin depender de un límite inferior que se salta los domingos).
- Rama 2 *Para JQL*: `project = SOP AND status = 10004 AND labels = recordado AND NOT status CHANGED AFTER -4d` → comentario público + transición **Cancelar** con Resolución = **Sin respuesta del usuario**.
- La etiqueta `recordado` se quita cuando el usuario responde (R-04, rama de 10004).
- 4 días naturales ≈ 3 días de servicio. Los días sin resultados no cuestan.

**R-07 «Aviso antes de vencer el SLA»** — nueva (3 reglas, una por SLA)
- Disparadores: *Umbral de SLA* «Tiempo de primera respuesta» → **vencerá en 15 min**; «Tiempo de restablecimiento de incidentes» → **vencerá en 1 h**; «Plazo de atención de solicitudes» → **vencerá en 1 h**.
- Acciones: *Enviar correo* al responsable (si no hay, a los 3 agentes) con clave, resumen, prioridad y enlace; comentario interno «SLA por vencer».

**R-08 «SLA incumplido → nivel 3 (14.7.9)»** — nueva
- Disparador: *Umbral de SLA* «Tiempo de restablecimiento de incidentes» o «Plazo de atención de solicitudes» → **incumplido**.
- Acciones: etiqueta `sla-incumplido`; comentario interno «Escalar a nivel 3 (14.7.9): Project Manager, jefe de fundo y Product Owner»; correo al Project Manager.

**R-09 «Proveedor externo más de 4 h → evaluar AT-20»** — nueva
- Disparador: *Umbral de SLA* «Interno – Espera de proveedor» → **incumplido**.
- Acciones: comentario interno «Más de 4 h de servicio por un tercero: evaluar activar AT-20 e informar a la jefatura de fundo (14.7.8)»; correo al Project Manager.

### 5.3 Reglas de respaldo (SLA-09)

El script de respaldo del VPS (`deploy/respaldo/respaldar.sh`, en diseño por otro agente) ya escribe `respaldos/respaldo.log`, `respaldos/ultimo_estado.json` y avisa por Telegram. Falta que una falla **abra un incidente** y que la ausencia de respaldo se detecte. Mecanismo elegido: el disparador **«Webhook entrante»** de Jira Automation. El VPS solo puede *disparar esa regla* (no recibe una clave de Jira con permisos de usuario, por eso no exige SC-10). La llamada es un `POST` con la cabecera `X-Automation-Webhook-Token` (secreto copiado del disparador). **Ojo:** el webhook entrante responde **200 aunque el token sea incorrecto** (problema conocido de Atlassian, AUTO-1720): un 200 no prueba que la regla corrió. La verificación es el **registro de auditoría de la regla** y el ticket creado.

**R-10/R-11 «Respaldo: resultado desde el VPS»** — nueva, una sola regla
- Disparador: *Webhook entrante* (sin elementos de trabajo).
- Si `{{webhookData.evento}}` es `respaldo_fallido` o `restauracion_fallida`:
  - *Crear elemento* en SOP, tipo de solicitud INC, prioridad **High (P2)**, Componente «Otro / no sé», Código AT-19 INC-04, etiqueta `respaldo`, resumen «Respaldo semanal falló (SLA-09): {{webhookData.paso}}», descripción con `{{webhookData.mensaje}}`, `{{webhookData.ultimo_bueno}}` y la hora. P2 porque no detiene el servicio pero deja crecer la pérdida máxima (RPO) por encima de 7 días: debe quedar corregido antes de la siguiente jornada.
- Si es `respaldo_ok`: rama *Para JQL* `key = SOP-<control>` → comentario interno «Respaldo OK: {{webhookData.archivo}}, {{webhookData.tamano}}, {{webhookData.tablas}} tablas».
  - `SOP-<control>` es un ticket fijo «Bitácora de respaldos (SLA-09)», tipo *Tarea* si existe en el espacio (no tiene SLA), con la etiqueta `control`, excluido de las colas.

**R-11b «Control semanal: ¿llegó el respaldo?»** — nueva, opcional (vigilante de «hombre muerto»)
- Disparador: *Programado*, lunes a las 10:00 (después del respaldo del domingo y fuera de la franja pesada de 07:00–08:00 del VPS).
- Rama *Para JQL*: `key = SOP-<control> AND updated <= -8d` → crear INC High «No llegó el resultado del respaldo semanal (SLA-09)». Detecta lo que Telegram no puede: que el timer no corrió o que el VPS estaba apagado.

**R-12 «Prueba de restauración mensual (CP-W68)»** — nueva, opcional
- Disparador: *Programado*, primer martes de cada mes a las 15:00 (fuera de jornada).
- Acción: crear una *Tarea* «Prueba de restauración mensual (SLA-09, CP-W68)» asignada al responsable de base de datos e infraestructura, con la lista: restaurar el último `.dump` en una base **vacía** y aislada (nunca en la del piloto, `11-…` §8), contar las 41 tablas, anotar el tiempo (RTO ≤ 4 h) y adjuntar el acta. Si falla, el script de prueba llama al webhook con `restauracion_fallida`.

**Lo que el script del VPS debe agregar (coordinar con el agente de respaldos):**

1. Dos variables en `deploy/.env.piloto` (secretas, nunca en git): `RESPALDO_JIRA_WEBHOOK_URL` y `RESPALDO_JIRA_WEBHOOK_TOKEN`. Vacías = no se llama (como `RESPALDO_TELEGRAM_CHAT_ID`).
2. En el camino de falla y en el de éxito, una función `avisar_jira EVENTO` análoga a `avisar_telegram`: `curl -sS -m 20 -X POST -H "Content-Type: application/json" -H "X-Automation-Webhook-Token: …" --data @archivo_temporal "$URL"` con JSON **saneado** (`sanear`): `evento`, `paso`, `mensaje` (≤ 300 caracteres), `ultimo_bueno`, `archivo`, `tamano`, `tablas`. Sin URL de base, sin correos, sin IP. El token se pasa desde un archivo temporal 600 o una variable, nunca en la línea de comandos visible en `ps`.
3. Si la llamada a Jira falla, no cuenta como falla del respaldo (igual que Telegram); se anota `jira=falla` en `respaldo.log`.

---

## 6. Colas, SLA corregidos y primera respuesta de las SOL

En JQL los estados van por **ID** (los nombres en español no funcionan, `06-…`) y los tipos por ID: Incident = **10003**, Service request = **10001**. Para «abierto» se usa `statusCategory != Done` (funciona aunque falte la resolución y en cualquier idioma). Los nombres de los SLA en el JQL deben coincidir exactamente con los de Jira; comprobar cada cola con la vista previa.

### 6.1 Colas (reemplazan a «All open», «Assigned to me» y «Open tasks»)

Núcleo (§0): colas 1, 2, 3, 5 y 8. Las demás son opcionales.

| # | Cola | JQL |
|---|---|---|
| 1 | Mis tickets abiertos | `project = SOP AND assignee = currentUser() AND statusCategory != Done ORDER BY priority DESC, created ASC` |
| 2 | P1 y P2 sin resolver | `project = SOP AND issuetype = 10003 AND status in (1, 10005, 10004, 10006) AND priority in (Highest, High) ORDER BY "Tiempo de restablecimiento de incidentes" ASC` |
| 3 | Incidentes por clasificar (sin asignar o sin impacto) | `project = SOP AND issuetype = 10003 AND status = 1 AND (assignee is EMPTY OR cf[IMP] is EMPTY) ORDER BY priority DESC, created ASC` (`IMP` = número del campo Impacto, p. ej. `cf[10050]`; incluye los INC-MON) |
| 4 | Incidentes en atención | `project = SOP AND issuetype = 10003 AND status = 10005 ORDER BY priority DESC, "Tiempo de restablecimiento de incidentes" ASC` |
| 5 | Esperando al usuario | `project = SOP AND status = 10004 ORDER BY updated ASC` |
| 6 | En espera de tercero | `project = SOP AND status = 10006 ORDER BY updated ASC` |
| 7 | Solicitudes abiertas | `project = SOP AND issuetype = 10001 AND statusCategory != Done ORDER BY "Plazo de atención de solicitudes" ASC` |
| 8 | SLA por vencer (< 1 h) | `project = SOP AND statusCategory != Done AND ("Tiempo de primera respuesta" < remaining("1h") OR "Tiempo de restablecimiento de incidentes" < remaining("1h") OR "Plazo de atención de solicitudes" < remaining("1h")) ORDER BY priority DESC` |
| 9 | Resueltos en ventana de confirmación | `project = SOP AND status in (10000, 5) ORDER BY updated DESC` |
| 10 | Terminados (30 días) | `project = SOP AND statusCategory = Done AND statusCategoryChangedDate >= -30d AND (labels is EMPTY OR labels != control) ORDER BY statusCategoryChangedDate DESC` (con `labels not in (control)` Jira deja fuera los tickets **sin** etiquetas) |

Filtro guardado para el informe quincenal (no cola): `project = SOP AND ("Tiempo de primera respuesta" = breached() OR "Tiempo de restablecimiento de incidentes" = breached() OR "Plazo de atención de solicitudes" = breached()) AND created >= -15d`.

Las colas viejas se ocultan primero y se borran cuando las nuevas estén probadas.

### 6.2 Correspondencia de prioridades

P1 = Highest · P2 = High · P3 = Medium · P4 = Low (y Lowest). No renombrar las prioridades: el JQL guardado de los SLA y de las reglas usa estos nombres.

### 6.3 SLA corregidos (tabla final)

Calendario de todos: «Horario piloto Riachuelo» (America/Lima, lunes a sábado 06:00–14:00, más los feriados que confirme la jefatura).

| SLA | Tipo | Inicia | Se pausa mientras | Se detiene al | Metas |
|---|---|---|---|---|---|
| **Tiempo de primera respuesta** | Contractual (14.7.5), solo incidentes (INC e INC-MON) | Crear el elemento | — | Comentario para el cliente; entrar a Work in progress (10005), Esperando por el cliente (10004), Pending (10006), En curso (3), Escalated (10008), Completado (10000), Resuelta (5), Cancelado (10003) o Cerrada (6) | Incidentes: Highest 30 min · High 1 h · Medium 4 h · Low/Lowest 8 h. Las SOL **no** se agregan aquí (ver §6.4) |
| **Tiempo de restablecimiento de incidentes** | Contractual (14.7.5) | Crear el elemento | Esperando por el cliente (10004), **En espera de tercero (10006)**, **Completado (10000)** | Entrar a **Cerrada (6)** o **Cancelado (10003)**. **Quitar** «Resolución: configurada» y «entra a Completado/Resuelta» como condiciones de parada | Highest 4 h · High 8 h · Medium 24 h · Low/Lowest 96 h (sin cambio) |
| **Plazo de atención de solicitudes** | Contractual (14.7.6) | Crear el elemento | Esperando por el cliente (10004), **En espera de tercero (10006)** | Entrar a Resuelta (5), Cancelado o Cerrada; o Resolución: configurada | Sin cambio: 2 h SOL-01 Bloqueo y SOL-02 Revocación · 8 h SOL-01 Alta, SOL-02 Registro, SOL-04, SOL-06 · 16 h SOL-03, SOL-05, SOL-07 · SOL-08 sin meta |
| **Interno – Ventana de confirmación** (nuevo) | Interno (no se reporta) | Entrar a Completado (10000) o Resuelta (5) | — | Entrar a En atención (10005), En curso (3), Cerrada (6) o Cancelado (10003) | Todos: 16 h (2 días de servicio). Prueba: `labels = prueba-ventana` → 5 min (quitar después) |
| **Interno – Espera de proveedor (AT-20)** (nuevo, opcional) | Interno | Entrar a En espera de tercero (10006) | — | Entrar a 10005, 3, 10004, 10002, 10008, 10000, 5, 10003 o 6 | `issuetype = 10003` → 4 h; resto sin meta. Prueba: `labels = prueba-proveedor` → 5 min |
| **Interno – Acuse SOL** (nuevo, opcional) | Interno (meta del equipo, §6.4) | Crear el elemento | — | Comentario para el cliente; entrar a En curso (3), Esperando por el cliente (10004), Pending (10006), Escalated (10008), Resuelta (5), Cancelado o Cerrada | Solo solicitudes: 30 min / 4 h / 8 h según §6.4 |

**Reglas para que los SLA funcionen bien:**

- **(a) Ningún objetivo de SLA debe filtrar por `status` en su JQL.** Si un objetivo depende del estado, al cambiar de estado el ticket «cambia de objetivo» y Jira **reinicia** el reloj en vez de pausarlo. Los objetivos se eligen solo por prioridad, tipo de solicitud, categoría o etiqueta; las pausas se hacen con las condiciones de pausa.
- **(b) Durante la ventana de confirmación el ticket no cuenta** como cumplido ni incumplido en RE (el ciclo sigue abierto, en pausa). Antes de cortar el informe quincenal (14.7.9), **cerrar los tickets resueltos** cuyo usuario ya confirmó, o anotar aparte los que siguen en ventana.
- **(c) KPI-14 y KPI-15 excluyen** los tickets con resolución **Duplicado** y **Reclasificado** (no son incidentes ni solicitudes distintos). Filtro del informe: `… AND (resolution is EMPTY OR resolution not in (Duplicado, Reclasificado))`.

Al cambiar las condiciones de un SLA, Jira vuelve a calcularlo en los tickets que se actualizan; los ya cerrados conservan su cálculo. Comprobarlo con un ticket de prueba (CP-J05) antes de dar por buena la configuración. Después de aplicar, actualizar 14.7.10 del informe con esta tabla.

### 6.4 Meta de primera respuesta para las SOL (la que falta)

14.7.6 solo fija **plazos de atención**; la primera respuesta (acuse y validación del permiso, 14.2) no tiene meta. Propuesta (meta interna, aprobación del propietario):

| Solicitud | Plazo de atención (14.7.6) | Primera respuesta propuesta | Por qué |
|---|---|---|---|
| SOL-01 Bloqueo de cuenta · SOL-02 Revocación de celular perdido | 2 h | **30 min** | Seguridad: igual que un P1 |
| SOL-07 Capacitación o soporte de uso | 16 h | **30 min** | 14.7.6: «soporte en jornada: inmediato» |
| SOL-01 Alta/baja · SOL-02 Registro · SOL-03 · SOL-04 · SOL-05 · SOL-06 | 8 h o 16 h | **4 h** | Media jornada: permite validar el permiso y pedir datos el mismo día |
| SOL-08 Ajuste menor | Sin plazo (Sprint Planning) | **8 h** (1 día de servicio) | Acuse de recibo y aviso de que entra al backlog |

Estas metas **no** se agregan al SLA contractual «Tiempo de primera respuesta» (eso cambiaría un compromiso del informe sin trámite). Dos caminos:

1. **Interno (recomendado ahora, opcional):** un SLA aparte «Interno – Acuse SOL» (§6.3) con estas metas, copiando el JQL de tipo de solicitud que ya usa cada meta del SLA «Plazo de atención de solicitudes». Sirve para el equipo y no se reporta al cliente.
2. **Contractual:** declararlas en 14.7.6 del informe (gestión de cambios, 14.4) y recién entonces moverlas a un SLA reportado.

---

## 7. Logs: dónde va cada cosa

### 7.1 La respuesta corta

**Los logs técnicos están en el VPS. La página web tiene una bitácora funcional (quién hizo qué), que no es un log técnico. Jira no guarda logs: guarda incidentes que apuntan al log con el código de soporte (`traceId`), la fecha y hora, y un extracto.**

```text
 Celular (app)            VPS (técnico)                     Base de datos (funcional)        Jira (gestión)
 ───────────────          ─────────────────────────         ─────────────────────────        ─────────────────────
 event_log 30 días   ┐    Docker json-file web/worker       audit_events (solo inserción)    INC / SOL con:
 «Exportar           ├──► 10 MB × 3 por contenedor   ◄──┐   notifications (pantalla Avisos)   · Código de soporte
  diagnóstico» .json ┘    exportación semanal .log.gz    │   ai_tasks («Estado de la IA»)       (traceId)
                          journald (timer de respaldo)   │   human_reviews                    · Fecha y hora
                          respaldos/respaldo.log         │   + comando «diagnostico»          · extracto ≤ 20 líneas
                                                         └── mismo traceId en cada capa ──────┘  (comentario interno)
```

### 7.2 Las tres capas (más el celular)

| Capa | Qué guarda | Dónde | Quién la ve | Cuánto dura | Cómo se consulta |
|---|---|---|---|---|---|
| **0. Celular** | Eventos de la app (sincronización, calidad, errores con `traceId` del servidor) | SQLite de la app, `event_log` | Operador, soporte | 30 días (`logging.eventLogMaxDays`) | «Exportar diagnóstico» → `diagnostico_<celular>_<fecha>.json`; se **adjunta** al INC |
| **1. VPS – técnico** | Una línea por petición (método, ruta, estado, ms, usuario, `traceId`; «LENTA» si pasa de 1,5 s), errores con traza, errores del navegador (`/diagnostico/error-cliente/`), análisis de IA y envíos de Telegram del worker | Salida de los contenedores `riachuelo-web-1` y `riachuelo-worker-1` → controlador Docker `json-file` (`docker-compose.yml`: `max-size 10m`, `max-file 3`) | Solo el equipo (root o el usuario de auditoría `claude-audit`, que tiene `docker logs`) | Ver §7.3: **días o semanas, y se pierden al recrear el contenedor** | `cd /srv/riachuelo/deploy && docker compose logs --no-color --timestamps --since 24h web worker \| grep <traceId>` |
| 1b. VPS – sistema | Ejecuciones del timer de respaldo (`riachuelo-respaldo`) | journald | Root | Según la configuración global de journald (no se cambia: VPS compartido) | `journalctl -u riachuelo-respaldo -n 50` |
| 1c. VPS – respaldos | Una línea por respaldo (OK/FALLA, archivo, tamaño, tablas, sha256) y el último estado | `/srv/riachuelo/respaldos/respaldo.log`, `ultimo_estado.json` | Root | Mientras exista la carpeta | `tail /srv/riachuelo/respaldos/respaldo.log` |
| **2. Web – bitácora funcional** | Quién hizo qué y cuándo: decisiones, cuentas, catálogos, borrados (con `trace_id`); avisos con su estado y error; tareas de IA con su error | Base de datos del piloto (Supabase): `audit_events` (protegida por trigger: **solo inserción**), `notifications`, `ai_tasks`, `human_reviews` | Roles web según permiso: **Auditoría**, **Avisos**, **Estado de la IA** | Permanente durante el piloto; entra en el `pg_dump` semanal | Pantallas de la web; `manage.py diagnostico` revisa entorno, base, Cloudinary, Telegram, IA y estáticos **en el momento** (no guarda historial; `actualizar.sh` lo ejecuta al final de cada despliegue) |
| **3. Jira – gestión** | El incidente o la solicitud: quién reportó, prioridad, estados, tiempos de SLA, comentarios, resolución | Espacio SOP | Agentes (todo); cliente (lo público) | Permanente | Colas §6.1; `GET /rest/servicedeskapi/request/SOP-n/sla` para evidencia |
| Externo | Caídas y recuperaciones del monitor | UptimeRobot | Titular de la cuenta | Según el plan gratis de UptimeRobot | Panel de UptimeRobot; los correos DOWN/UP quedan como tickets |

Qué buscar en cada capa:

| Pregunta | Dónde se responde |
|---|---|
| ¿La web estuvo caída y cuánto? | UptimeRobot + INC del monitor (SLA-01) |
| ¿Por qué falló esta acción de este usuario? | Código de soporte → log del VPS (capa 1) |
| ¿Quién confirmó o descartó este caso? | Auditoría (capa 2) |
| ¿Salió el aviso de Telegram? | Pantalla Avisos (columna Error) y log del worker |
| ¿Se analizaron las fotos? | Estado de la IA (reencolar desde allí) y log del worker |
| ¿Se hizo el respaldo de esta semana? | `respaldo.log`, aviso de Telegram, ticket de control en Jira (R-11) |
| ¿Cuánto tardamos en atender la falla? | Jira (SLA PR y RE) |

### 7.3 Cuánto duran hoy los logs de Docker

No se pudo medir en el VPS desde aquí (no hay acceso); esta es una **estimación con el código**, que el propietario debe confirmar con los comandos de abajo.

- Cada consulta a `/api/v1/health` se escribe en el log de la web como INFO (el middleware solo omite `/static/`, `/favicon.ico` y los sondeos de la bandeja y la actividad). El healthcheck de Docker la llama **cada 30 s** (2 880 veces al día) y UptimeRobot **cada 5 min** (288). Con ≈ 140 bytes por línea en el formato JSON de Docker son **≈ 0,45 MB al día solo de salud**.
- El tráfico real (páginas, API de la app, errores) agrega ≈ 0,2–0,5 MB por día de jornada.
- Con 30 MB por contenedor, el log de la **web cubre ≈ 30–50 días** y el del worker, más. **Pero** `actualizar.sh` reconstruye la imagen y ejecuta `docker compose up -d`, que **recrea** los contenedores: el log del contenedor anterior **se borra**. En la práctica los logs cubren solo **desde el último despliegue**.
- Las horas: las líneas de Django llevan solo `HH:MM:SS` en **hora de Lima** (Django fija `TIME_ZONE = America/Lima` en el proceso); `--timestamps` de Docker agrega la fecha y hora en **UTC** (Lima = UTC − 5). Usar siempre `--timestamps`.

Comandos para confirmarlo (como root, en `/srv/riachuelo/deploy`; solo lectura):

```bash
docker inspect -f '{{.Created}}' riachuelo-web-1 riachuelo-worker-1          # desde cuándo existe cada contenedor
docker compose logs --no-color --timestamps web 2>&1 | head -n 1              # primera línea disponible
docker compose logs --no-color web 2>&1 | grep -c "/api/v1/health"            # cuántas líneas son de salud
ls -la "$(dirname "$(docker inspect -f '{{.LogPath}}' riachuelo-web-1)")"     # tamaño real de los archivos
```

### 7.4 Retención propuesta y exportación

| Qué | Retención propuesta | Cómo |
|---|---|---|
| Docker json-file | Mantener 10 MB × 3 (suficiente si se aplica C-06) | Sin cambios en `docker-compose.yml` |
| Exportación comprimida | **12 semanas** (cubre 6 informes quincenales y el cierre del piloto); ≈ 0,5–1 MB por semana comprimido | `deploy/respaldo/exportar_logs.sh` (ya existe en el diseño de respaldos) escribe `/srv/riachuelo/logs/*.log.gz` (600, carpeta 700) con `docker compose logs --since 7d --timestamps web worker` |
| Cuándo exportar | **(a)** al final del respaldo semanal del domingo (ya previsto) y **(b) antes de cada `actualizar.sh`** (nuevo, C-07), porque el despliegue borra los logs | C-07 |
| Bitácora funcional | Todo el piloto (no se borra; `audit_events` es solo inserción) | Va en el `pg_dump` semanal |
| journald | No se toca (configuración global del VPS compartido) | — |
| Jira | Permanente | — |

**Dos ajustes para el agente de respaldos:**

1. **Nombre del archivo:** hoy es `AAAA-MM-DD.log.gz`. Si el mismo día hay despliegue y respaldo, la segunda exportación **sobrescribe** a la primera, y la primera es la única que tenía los logs del contenedor anterior. Proponer `AAAA-MM-DD_HHMM_<motivo>.log.gz` (motivo = `semanal` o `despliegue`) y ajustar el patrón de la retención para que reconozca el nombre nuevo.
2. Los logs tienen correos de usuarios: se quedan en el VPS, nunca en git ni en comentarios públicos de Jira (ya lo dice el script).

### 7.5 Cómo se enlaza un incidente de Jira con un log

1. El usuario copia el **Código de soporte** que muestra la pantalla de error (C-01/C-02) o, en la app, adjunta el diagnóstico exportado (trae el `traceId` de cada error de sincronización). Si no hay código, da la **fecha y hora**.
2. El agente N2 busca en el VPS:
   - reciente: `docker compose logs --no-color --timestamps web worker | grep <traceId>`
   - antiguo: `zgrep <traceId> /srv/riachuelo/logs/*.log.gz`
   - sin código: `docker compose logs --no-color --timestamps --since <hora UTC> --until <hora UTC> web` alrededor de la hora reportada (sumar 5 h a la hora de Lima).
   - si la acción cambió datos: buscar el mismo código en **Auditoría** (con C-05).
3. Pega en el INC un **comentario interno** con ≤ 20 líneas del log, quitando correos, IP y tokens, más la línea «Log: VPS, contenedor web, <fecha UTC>, traceId <código>». Nunca en un comentario público ni como adjunto del log completo.
4. Si el log ya se perdió (contenedor recreado y sin exportación), se anota «sin log disponible» y la causa raíz se busca en las capas 0 y 2.

---

## 8. Cambios de código opcionales (solo propuestos)

Ninguno está implementado. Si se hacen, van como **v1.6.3** en la rama `prueba2` con las validaciones de siempre (`check`, `makemigrations --check --dry-run`, `test`) y su entrada en `docs/REPORTE_AVANCE.md` (W-24). Ninguno toca la base de datos ni la app.

| # | Cambio | Archivos | Riesgo | ¿SC-10? | ¿Rompe algo? |
|---|---|---|---|---|---|
| **C-01** | Mostrar **«Código de soporte: xxxx»** en las páginas de error. 404 y 403 ya se renderizan con `request`: agregar `{{ request.trace_id }}`. Para 500 hace falta un `handler500` propio (`web.errors.server_error`) que renderice `500.html` **sin** procesadores de contexto (para no consultar la base si está caída) y le pase `request.trace_id` (el middleware lo deja en la petición y en el `contextvar` antes de que Django arme la respuesta 500). Agregar «Repórtalo con este código en *Reportar un problema*» | `web/errors.py`, `config/urls.py` (`handler500`), `web/templates/500.html`, `404.html`, `web/403.html`, prueba nueva en `web/tests/` | Bajo | No (mejora de usabilidad; no cambia RF/RNF) | No. `500.html` sigue sin JavaScript (W-17). Cuidar que el `handler500` nunca lance otra excepción |
| **C-02** | En el aviso (toast) de error 5xx de HTMX, agregar el código: `"Código de soporte: " + xhr.getResponseHeader("X-Trace-Id")` | `web/static/web/app.js` (línea ≈ 318) | Muy bajo | No | No |
| **C-03** | Enlace **directo al formulario INC**: nueva variable `SOPORTE_INC_URL` (por defecto `…/servicedesk/customer/portal/1/create/10`) usada en las páginas de error y en Ayuda, junto al botón actual. Jira no permite prellenar campos por URL: el usuario pega el código | `config/settings.py`, `web/context_processors.py` (sin consultas: la bandeja sigue en 6), plantillas, `deploy/env.piloto.plantilla` | Bajo | No | No |
| **C-04** | **Salud ampliada sin tocar `/api/v1/health`.** La app usa `GET /health` antes de cada ronda de sincronización (`src/sync/syncService.ts`, `backendStatus`) y en cada cambio de red (`authService.checkBackend`): **cualquier respuesta que no sea 2xx se trata como «backend no disponible» y la ronda no se intenta**. Además el healthcheck de Docker y `actualizar.sh` dependen de que responda 200. Si `/health` fallara cuando el worker de IA está detenido, **la app dejaría de sincronizar fotos** y el despliegue fallaría, aunque Django y la base funcionen. Propuesta: endpoint nuevo `GET /diagnostico/estado/` (público, sin datos sensibles, caché de 60 s) que **siempre responde 200** con `ESTADO=OK` o `ESTADO=DEGRADADO` y una lista corta (`ia_atrasada`, `avisos_con_error`). Reglas: IA atrasada = hay un modelo activo y tareas `PENDIENTE_DE_ANALISIS` con `requested_at` de hace más de 10 min (SLA-06); avisos con error = `notifications` en `ERROR_ENVIO` o en `PENDIENTE_ENVIO` de hace más de 5 min (SLA-07). En UptimeRobot, un monitor **de palabra clave** «SIMDPCVAR - Servicio IA y avisos (SLA-06/07)» que alerta si no aparece `ESTADO=OK`; R-02 lo abre como P2 | `diagnostico/views.py`, `diagnostico/urls.py`, pruebas; configuración de UptimeRobot | Medio (consulta nueva en cada sondeo: 2 consultas indexadas cada 5 min) | **Sí**: cambia el diseño de monitoreo de AT-18 y la fuente de SLA-06/07 | No, si **no** se toca `/api/v1/health`. Fuera de jornada sin modelo activo no debe marcar DEGRADADO (por diseño las fotos esperan al modelo) |
| **C-05** | Buscar en **Auditoría** también por `trace_id` (agregar `Q(trace_id=q)` al filtro) y mostrarlo en el detalle del evento | `web/views.py` (`auditoria`), `web/templates/web/auditoria.html` | Muy bajo | No | No (una condición más en la misma consulta) |
| **C-06** | Escribir `GET /api/v1/health` con estado 200 en nivel DEBUG (como los sondeos), y en WARNING/ERROR si falla o es lenta. Reduce el log de la web a la mitad o menos y alarga la retención | `diagnostico/middleware.py` | Muy bajo | No | No. La evidencia de disponibilidad está en UptimeRobot, no en el log |
| **C-07** | En `deploy/actualizar.sh`, antes de `docker compose up -d`, exportar los logs: `bash "$(dirname "$0")/respaldo/exportar_logs.sh" despliegue \|\| true` (con el ajuste de nombre de §7.4) | `deploy/actualizar.sh` | Bajo (si falla, no detiene el despliegue) | No | No. Coordinar con el agente de respaldos |
| C-08 | *No recomendado ahora:* que Django cree tickets en Jira con la API | — | Alto: guarda en el servidor una clave de Jira con permisos de usuario | Sí | — Los webhooks de §5.3 y el monitor de C-04 cubren lo mismo sin clave |
| C-09 | *No recomendado en el piloto:* mostrar el `traceId` en las pantallas de la app | App | Medio: obliga a publicar una versión nueva en los tres celulares de cada juego | No | — «Exportar diagnóstico» ya lo entrega |

---

## 9. Runbook de implementación en Jira

Ordenado de **menor a mayor riesgo**. ⚠ = **cambio grande que requiere aprobación del propietario**. Hacerlo de lunes a sábado **después de las 14:00** o el domingo (14.7.2), con un agente administrador del sitio. Las llamadas REST se hacen desde la PC con un token de API personal del administrador (nunca en el VPS ni en el repositorio). Los menús de Jira Cloud en español cambian de nombre a menudo: entre paréntesis va el nombre en inglés.

### Fase 0 — Preparación (sin riesgo)

1. **Respaldo de la configuración:** *Automatización → Exportar reglas* (JSON de las 2 reglas actuales) y capturas de: flujos «SOP: Incident Management workflow» y «Service Request Fulfilment», los 3 SLA y las 3 colas. Guardar fuera del repositorio público.
2. **Uso de automatización:** *admin.atlassian.com → Facturación / Automatización (Automation usage)*: anotar el uso del mes y la fecha de renovación (la de facturación) y **desactivar el pago por uso, que viene activado por defecto**.
2b. **Después de cada fase** (y de cada paso del núcleo §0 que toque flujos, formularios, SLA o reglas): exportar de nuevo R-02 y R-03 en JSON y repetir **CP-J04** (solo con la cola de P1 vacía).
3. **Zona horaria por defecto** del sitio = America/Lima (*Configuración → Sistema → Configuración general*).
4. Confirmar con el propietario que el VPS corre la v1.6.2 (pie de página con «Reportar un problema»). Si no: `cd /srv/riachuelo && git pull && bash deploy/actualizar.sh` (lo ejecuta el propietario; antes, subir los cambios locales del repo web, pendiente 1 del `08-…`).
5. Triage de **SOP-8** con el procedimiento actual: asignar, comentar al usuario pidiendo pantalla, hora y si es web o app; después de la fase 3, clasificarlo con los campos nuevos.

### Fase 1 — Cambios aditivos (riesgo bajo)

| Paso | Qué | Dónde (UI) / REST | Aprobación |
|---|---|---|---|
| 1.1 | Crear las 11 resoluciones (§3) | *Configuración → Elementos de trabajo → Resoluciones* · `POST /rest/api/3/resolution` `{"name":"Resuelto","description":"…"}` | Recomendada (son globales del sitio) |
| 1.2 | Crear campos: Componente afectado, Impacto, Urgencia (o reutilizar *Impact/Urgency*), Fecha y hora en que ocurrió, Código de soporte (traceId), Código AT-19, Proveedor externo, Causa raíz; asociarlos a las pantallas del espacio SOP | *Configuración → Elementos de trabajo → Campos personalizados* · `POST /rest/api/3/field` y opciones con `POST /rest/api/3/field/{id}/context/{contextId}/option` | No |
| 1.3 | Descripción de cada prioridad: «P1 Crítica», «P2 Alta», «P3 Media», «P4 Baja» (sin cambiar el nombre) | *Configuración → Elementos de trabajo → Prioridades* | No |
| 1.4 | Crear las 10 colas nuevas (§6.1); ocultar las 3 viejas | *Espacio SOP → Colas → Crear cola* (no hay API para crearlas) | No |
| 1.4b | **Antes del 1.5:** crear el tipo oculto **INC-MON**, pasarle el canal de correo y repetir CP-J04 (§4.3). **Bloqueante**: si se salta, el monitor deja de crear tickets | *Configuración del espacio → Tipos de solicitud* y *→ Canales → Correo* | Recomendada |
| 1.5 | Formulario INC (§4.1): campos, textos de ayuda, introducción y **nombres de estado para el cliente** | *Configuración del espacio → Tipos de solicitud → INC → Formulario / Flujo de trabajo* · verificar con `GET /rest/servicedeskapi/servicedesk/{id}/requesttype/10/field` | No (se ve en el portal: avisar al grupo del piloto) |
| 1.6 | *Opcional:* SLA aparte «Interno – Acuse SOL» con las metas de §6.4 (no tocar el SLA contractual) | *Configuración del espacio → SLA → Crear* | Sí (o declararlas en 14.7.6) |
| 1.7 | Feriados en el calendario | *SLA → Calendarios* | Sí (los confirma la jefatura) |

### Fase 2 — Cambios de comportamiento (riesgo medio)

| Paso | Qué | Dónde | Aprobación |
|---|---|---|---|
| 2.1 | **No renombrar estados globales** (afectaría a todo el sitio). Solo poner los **nombres para el cliente** por tipo de solicitud: Work in progress → «En atención», Pending → «En espera de un proveedor externo» (INC) o «En espera de aprobación» (SOL) | *Configuración del espacio → Tipos de solicitud → … → Estados del flujo de trabajo* | No |
| 2.2 | Crear los SLA internos «Interno – Ventana de confirmación» y «Interno – Espera de proveedor (AT-20)» (§6.3) | *Configuración del espacio → SLA → Crear* | No (no se reportan al cliente) |
| 2.3 | Crear R-01, R-04, R-06, R-07, R-08, R-09 **desactivadas**; activarlas una por una con su prueba del §10 | *Configuración del espacio → Automatización* | No |
| 2.4 | Ajustar R-02 y R-03 (§5.2) | Ídem | Recomendada (son las del monitor) |

### Fase 3 — Cambios grandes

| Paso | Qué | Detalle | Aprobación |
|---|---|---|---|
| 3.1 | ⚠ **Flujo de incidentes** | Editar «SOP: Incident Management workflow»: agregar el estado Esperando por el cliente (10004); transiciones T2 y T3; Resolver (111) también desde 10004 y 10006; Cancel (101) ya sale de 1, 10005 y 10006: agregar 10004. Campo Resolución en la pantalla 10011 (la usan Resolve y Cancel). Back to work in progress (121) ya borra la resolución. *Opcionales:* quitar Abierta → Pending (51), `jira.field.resolution.include`, validador «Proveedor externo» en T4 y regla de autoasignación en T1. No se borra ningún estado ⇒ no hay migración de tickets. Publicar en domingo y repetir CP-J04 | **Sí** |
| 3.2 | ⚠ **Flujo de solicitudes** | En «Service Request Fulfilment»: corregir `servicedesk.customer.transition.resolution` de Cancel request (901/921) y Resolve (761) con los ID reales de las resoluciones nuevas; pantallas con Resolución en Resolve y Cancel; comprobar que Back to in progress borra la resolución. *Opcional:* `jira.field.resolution.include` | **Sí** |
| 3.3 | Crear R-05 (cierre automático) | Activarla **después** de 3.1 y 2.2 | No |
| 3.4 | ⚠ **SLA de restablecimiento** | Pausa en 10004, 10006 y 10000; parada solo en 6 y 10003; quitar «Resolución: configurada». Cambia cómo se calcula KPI-14 | **Sí** (y actualizar 14.7.10) |
| 3.5 | ⚠ **Acceso al portal** (*opcional*, **después del piloto**) | *Configuración del espacio → Acceso de clientes*: de abierto a «solo los clientes que agreguen los agentes». **Antes** agregar como clientes a los usuarios del piloto, a la cuenta de Gmail que reenvía los correos de UptimeRobot (si no, **se rompe el monitor**) y a la organización «Agrícola Riachuelo S.A.C.» | **Sí** |
| 3.6 | ⚠ **Respaldos ↔ Jira** | Crear R-10/R-11 (webhook) y el ticket de control; el propietario copia la URL y el secreto a `deploy/.env.piloto` en el VPS (nunca al chat ni a git); el agente de respaldos agrega `avisar_jira`; luego R-11b y R-12 | **Sí** (secreto nuevo en el VPS) |
| 3.7 | ⚠ **Código v1.6.3** (C-01…C-07) y monitor de UptimeRobot de C-04 | Ver §8. C-04 con SC-10 | **Sí** |

### Fase 4 — Documentación

1. Actualizar 14.7.10 del informe (Word) y `06-gestion-del-servicio-sla-kpi-jira.md` con lo aplicado (estados, resoluciones, 5 SLA, reglas, colas).
2. Llenar la ficha AT19-04 (Anexo 80) con un incidente real o de prueba y la tabla AT19-06 con los CP-J del §10.
3. Registrar SC-10 (C-04) en el Anexo 37 y el registro del Anexo 42.

**Vuelta atrás:** las reglas se desactivan con un clic (o se reimportan desde el JSON de la fase 0); el canal de correo vuelve a INC si INC-MON falla; el flujo editado se puede volver a publicar desde el borrador anterior o reconstruir con las capturas de la fase 0; los SLA se editan otra vez (Jira recalcula). Las resoluciones creadas no hace falta quitarlas.

---

## 10. Plan de prueba (para el profesor)

Reglas: hacerlo **dentro del horario de servicio** (lunes a sábado 06:00–14:00, si no los SLA no corren); cada ticket de prueba lleva la etiqueta `prueba` y empieza con «[PRUEBA]»; al final se cancelan con «Cancelado por el usuario». Evidencia: captura de pantalla + respuesta de `GET /rest/servicedeskapi/request/SOP-n/sla` (muestra ciclos, pausas y cumplimiento). Cuenta de cliente de prueba distinta de las de los agentes.

| CP | Qué demuestra | Pasos | Resultado esperado |
|---|---|---|---|
| **CP-J01** | Incidente desde la web | 1) Entrar a la web en producción. 2) Pie de página o Ayuda → «Reportar un problema». 3) Elegir INC. 4) Componente «Plataforma web», Impacto «Medio», Urgencia «Alta», hora, código de soporte (con C-01: el de una página 404 forzada; sin C-01: la cabecera `X-Trace-Id` en las herramientas del navegador, pestaña Red), pasos y una captura | Ticket SOP-n en **Abierta**, portal «Recibido»; R-01 pone **High (P2)**, asigna al N2 de web y deja el comentario interno con la matriz; PR corre con meta 1 h y RE con 8 h; el cliente recibe el correo de confirmación |
| **CP-J02** | Matriz completa | Crear 3 INC: Crítico×Baja, Medio×Baja, Bajo×Baja | Highest, Medium y Low respectivamente; metas de PR 30 min / 4 h / 8 h |
| **CP-J03** | Primera respuesta y triage | En CP-J01, el agente ejecuta **Atender** | PR **se detiene** cumplida; RE sigue; queda asignado |
| **CP-J04** | P1 por el monitor y cierre automático por «UP». **Solo si la cola «P1 y P2 sin resolver» no tiene ninguna caída real abierta:** el «UP» de prueba cerraría una caída verdadera. Se repite después de cada fase | 1) Desde la cuenta de Gmail del monitor enviar al correo del portal un mensaje con asunto «[PRUEBA] Monitor is DOWN: SIMDPCVAR - API health (SLA-01)». 2) Esperar el ticket. 3) Enviar otro con «[PRUEBA] Monitor is UP: SIMDPCVAR - API health (SLA-01)» | 1) Ticket **INC-MON** (no INC) en **Highest** (R-02), PR 30 min y RE 4 h corriendo. 2) Al llegar el UP: el DOWN pasa a **Completado** con resolución **Resuelto** y nota interna (R-03); el UP queda **Cancelado** como **Duplicado** y enlazado; RE **en pausa** a la hora del UP; empieza la ventana de confirmación |
| **CP-J05** | Pausa por espera del cliente | 1) INC en En atención → **Pedir información** con comentario público. 2) Esperar 10 min. 3) El cliente responde desde el portal | 1) Estado Esperando por el cliente, portal «Esperando tu respuesta», RE **pausado** (`paused: true`). 3) R-04 lo pasa a **En atención**; RE se reanuda; el tiempo transcurrido **no incluye** los 10 min |
| **CP-J06** | Espera de un tercero | 1) Intentar **Esperar a proveedor** sin llenar «Proveedor externo». 2) Repetir con «Supabase» y la etiqueta `prueba-proveedor` | 1) Jira lo impide. 2) Estado En espera de tercero; RE en pausa; a los 5 min R-09 deja el comentario «evaluar AT-20» y envía el correo |
| **CP-J07** | Resolución y **reapertura** | 1) **Resolver** con «Resuelto» y comentario público. 2) El cliente comenta «sigue fallando» desde el portal | 1) Completado, portal «Resuelto: avísanos…», RE en pausa, ventana corriendo. 2) R-04 lo pasa a **En atención**, borra la resolución, agrega `reabierto`; RE se reanuda **en el mismo ciclo** (no reinicia en cero) |
| **CP-J08** | **Cierre automático** | Resolver un INC con la etiqueta `prueba-ventana` (ventana de 5 min) y esperar; luego el cliente comenta en el ticket cerrado | A los 5 min de servicio R-05 comenta y lo pasa a **Cerrada**; RE se detiene con su veredicto final; el comentario posterior **no** lo reabre |
| **CP-J09** | Duplicado y cancelación | Crear dos INC iguales; cancelar el segundo con **Duplicado** y el enlace | Segundo en Cancelado; todos sus SLA detenidos; no aparece en las colas abiertas; sí en «Terminados (30 días)» |
| **CP-J10** | **Falla de respaldo** → incidente | 1) Desde la PC: `curl -X POST -H "Content-Type: application/json" -H "X-Automation-Webhook-Token: <secreto>" -d '{"evento":"respaldo_fallido","paso":"prueba CP-J10","mensaje":"PRUEBA","ultimo_bueno":"—"}' <URL del webhook>`. 2) (Con el script listo) el propietario ejecuta en el VPS el modo de prueba del script de respaldo que provoque una falla controlada | 1) INC **High (P2)** con etiqueta `respaldo` y el paso en el resumen. **El 200 del `curl` no basta** (el webhook responde 200 aunque el token esté mal, AUTO-1720): revisar el **registro de auditoría de la regla** (debe decir «Correcto» con 1 elemento creado) y repetir con un token falso para comprobar que **no** crea ticket. 2) Además llega el aviso de Telegram y `respaldo.log` tiene una línea FALLA con `jira=enviado` |
| **CP-J11** | Respaldo correcto y vigilante semanal | 1) Enviar `{"evento":"respaldo_ok",…}` al webhook. 2) Ejecutar R-11b a mano («Ejecutar regla») con el ticket de control sin actualizar más de 8 días (o cambiar a `-0d` solo para la prueba) | 1) Comentario interno en el ticket de control. 2) INC «No llegó el resultado del respaldo semanal» |
| **CP-J12** | Aviso antes de vencer | INC Highest de prueba sin atender | A los 15 min (quedan 15 de 30) R-07 envía el correo y deja el comentario interno; a los 30 min la cola «SLA por vencer» lo mostró y la PR figura incumplida |
| **CP-J13** | Del incidente al log (`traceId`) | Con C-01: forzar un 404, copiar el código, crear el INC; el agente N2 ejecuta `docker compose logs --no-color --timestamps web \| grep <código>` en el VPS | Aparece la línea `GET … → 404 · … ms` con ese código; el agente la pega como **comentario interno** sin datos personales |
| **CP-J14** | Colas | Revisar las 10 colas con los tickets de prueba | Ningún ticket Completado/Cancelado/Cerrado en las colas abiertas; cada ticket en la cola que le toca |
| **CP-J15** | Sin respuesta del usuario | Copia de R-06 con disparador manual y JQL `status = 10004 AND labels = prueba` | Recordatorio público y luego Cancelado con «Sin respuesta del usuario» |

Para la demostración en vivo bastan CP-J01, CP-J04, CP-J05, CP-J07, CP-J08 y CP-J10 (≈ 40 min).

---

## 11. Decisiones que requieren aprobación del propietario

> **Estado al 05/12/2026:** aplicadas D-01 (flujo de incidentes), D-03 (versión simplificada: pausa en Esperando por el cliente y Pending; Completado sigue deteniendo el SLA), D-04 (solo R-05: cierre a los 2 días; sin SLA de ventana), D-07 (6 resoluciones) y D-10 (en código). D-15 resuelta de otra forma: INC-MON no se usa porque los campos son opcionales. Pendientes: D-09 (con P-02/P-12), D-14 (confirmar, P-08), D-02, D-05, D-06, D-08, D-11, D-12, D-13. Pendientes vigentes en `13-como-continuar-el-trabajo.md` §3.

| # | Decisión | Recomendación |
|---|---|---|
| D-01 | Editar el flujo de incidentes (agregar Esperando por el cliente, transiciones nuevas, quitar Abierta → Pending) | Aprobar |
| D-02 | Editar el flujo de solicitudes (resoluciones y borrado al reabrir) | Aprobar |
| D-03 | SLA de restablecimiento: pausar en Resuelto y en «En espera de tercero», detener solo en Cerrado/Cancelado | Aprobar (cambia el cálculo de KPI-14; actualizar 14.7.10) |
| D-04 | Ventana de reapertura de **2 días de servicio** y cierre automático | Aprobar |
| D-05 | Metas de primera respuesta para SOL (30 min / 4 h / 8 h): SLA interno «Acuse SOL» o declararlas en 14.7.6 | Opcional: empezar como SLA interno |
| D-06 | Cancelar por silencio a los 3 días de servicio | Aprobar |
| D-07 | Crear resoluciones globales (6 del núcleo; 5 opcionales). **No** renombrar estados globales: solo nombres para el cliente | Aprobar |
| D-08 | Cerrar el portal a «solo clientes agregados» (con la cuenta del monitor como cliente) | **Después del piloto** |
| D-15 | Tipo oculto INC-MON para el canal de correo (antes de cambiar el formulario INC) | Aprobar (bloqueante) |
| D-09 | Webhook de Jira para respaldos con secreto en `.env.piloto` | Aprobar |
| D-10 | Retención de logs exportados: 12 semanas; exportar antes de cada despliegue | Aprobar |
| D-11 | Código v1.6.3 (C-01, C-02, C-03, C-05, C-06, C-07) | Aprobar (bajo riesgo) |
| D-12 | C-04 (salud ampliada + monitor de palabra clave) con **SC-10** | Aprobar como SC-10 |
| D-13 | Feriados del calendario | Los define la jefatura de fundo |
| D-14 | Pago por uso de automatización desactivado | Mantener desactivado |

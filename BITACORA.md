# Bitácora del proyecto SIMDPCVAR

Registro cronológico de **todo avance** desde el 04/12/2026: qué se hizo, dónde quedó, quién lo ejecutó y qué falta. La entrada más reciente va arriba. Regla del propietario: cada sesión de trabajo (humana o con IA) agrega aquí su entrada y actualiza los archivos de `00-contexto/` que correspondan, para que esta carpeta sea siempre la **carpeta maestra** del proyecto.

Formato de cada entrada: fecha y hora de Lima · tema · qué se hizo · archivos tocados (repo y ruta) · estado (hecho / pendiente de aprobar / pendiente de ejecutar por el propietario) · siguiente paso. Sin secretos, IP, correos personales ni `ref` de Supabase (repositorio público).

---

## 05/12/2026 (madrugada, 00:00–03:40 Lima) — Jira aplicado en parte, respaldos y logs listos

**Quién:** propietario + Claude (sesión con agentes: analista, desarrollador, 2 revisores, verificador).

### Hecho en Jira SOP (en vivo, verificado por la API)
| Qué | Detalle |
|---|---|
| 6 resoluciones | Resuelto **10000** · Cancelado por el usuario **10001** · Resuelto con solución temporal 10002 · Duplicado 10003 · Reclasificado 10004 · Sin respuesta del usuario 10005. Los ID 10000/10001 coinciden con los que ya esperaban las transiciones del portal |
| Campos | Impacto `customfield_10004` y Urgencia `customfield_10046` (eran de la plantilla, sin uso; traducidos a la matriz de 14.7.5). Nuevos: Componente afectado `customfield_10096`, Fecha y hora en que ocurrió `customfield_10097`, Código de soporte (traceId) `customfield_10098` |
| Tipo oculto INC-MON | «INC-MON Alerta por correo», id **43** (Incident, sin grupo del portal). Aún **no** asignado al canal de correo |
| Colas | 8 → «Todos los abiertos» (`statusCategory != Done`: pasó de 8 a 2 tickets) · 9 → «Asignados a mí» · 10 → «P1 y P2 sin resolver» |
| No se tocó | Flujos, SLA, reglas de automatización, portal, formularios (verificado: INC sigue con Resumen y Descripción) |

### Hecho en el repo web (sin commit; la IA no puede hacer push)
- `deploy/respaldo/` corregido tras la revisión (88/100): retención por semana ISO, `avisar_jira` (webhook entrante), nombres de logs con hora y motivo, `--init`, timeouts, saneado de `db.<ref>`, rechazo de la conexión directa, `curl` opcional.
- `deploy/actualizar.sh`: exporta los logs antes de recrear los contenedores (si falla, sigue). `deploy/desinstalar.sh`: quita el timer y advierte que borra respaldos. `.dockerignore`: `deploy/respaldo/`. `env.piloto.plantilla`: variables del webhook de Jira (comentadas). `docs/REPORTE_AVANCE.md`: segunda iteración.
- **Pruebas propias** (en la VM de la PC, con PostgreSQL 16 real detrás de un `docker` falso): respaldo de 41 tablas; falla de `pg_dump` → aviso Telegram y Jira; retención con 19 archivos (15 conservados, 4 borrados; enlace simbólico y archivo ajeno intactos); restauración 41/41 tablas, filas y trigger; sha256 alterado → FALLA + aviso a Jira; logs con motivo y retención; sin fugas de contraseña ni token. `bash -n` y `shellcheck` sin advertencias nuevas.

### Documentación actualizada (esta carpeta)
`00-contexto/14-…` (núcleo mínimo §0, correcciones del revisor, **Estado de implementación**), `06-…` (cambios del 05/12), `08-…` (cambios y pendientes), `11-…` §8, `12-…` §10 y §12 nuevo (respaldo), `13-…` (punto actual y qué hacer primero), `README.md`, `AGENTS.md` (leer y escribir esta bitácora).

### Pendiente y por qué (para quien continúe)
| # | Pendiente | Por qué no se hizo | Quién / cómo |
|---|---|---|---|
| P-01 | Commit + push del repo web (`prueba2`) | La IA no puede hacer push y `git commit` deja `.lock` sin permiso de borrado | Propietario: validaciones + commit + push (`13-…` §3) |
| P-02 | Instalar el respaldo en el VPS y correr la prueba de restauración (CP-W68) | La IA no tiene acceso al VPS | Propietario: comandos en `12-…` §12 |
| P-03 | Colocar los 5 campos en el formulario INC (opcionales por ahora) y los nombres de estado para el cliente | El editor es de **arrastrar y soltar** y no respondió desde el panel del navegador de la IA | A mano en un navegador normal (~5 min) o con Claude en Chrome; `14-…` §4.1 |
| P-04 | Asignar INC-MON al canal de correo y repetir CP-J04 | Toca el monitor en producción; la prueba exige enviar un correo desde la cuenta del monitor | Propietario (o IA con permiso explícito para enviar el correo de prueba) |
| P-05 | Flujo de incidentes, SLA de restablecimiento, ventana de confirmación, reglas R-01/R-04/R-05/R-10 | **Requieren aprobación del propietario** (D-01, D-03, D-04, D-09); además el constructor de reglas es visual | Tras aprobar: `14-…` §9, fases 2–3 |
| P-06 | Colas «Esperando al usuario» y «SLA por vencer» | Hay que crearlas desde el botón «+» (no hay API) | `14-…` §6.1, colas 5 y 8 |
| P-07 | Responder y asignar **SOP-8** | Responder a un cliente es enviar un mensaje en nombre del equipo: requiere permiso | Agente de Jira: asignar, comentar pidiendo pantalla, hora y web/app |
| P-08 | Exportar el JSON de las 2 reglas actuales y desactivar el **pago por uso** de automatización | Panel de administración de Atlassian (facturación) | Propietario |
| P-09 | Copia del respaldo fuera del VPS | Falta elegir destino (Google Drive con rclone cifrado, o `scp` a la PC) | Propietario decide |
| P-10 | Cambios de código opcionales C-01…C-07 (código de soporte en pantallas de error, etc.) | Opcionales; C-04 necesita SC-10 | `14-…` §8 |

**Incidencias de la sesión:** la PC se desconectó dos veces (el trabajo se recuperó); un agente (verificador) se detuvo por un error de facturación de la cuenta al usar subagentes (403 `oauth_org_not_allowed`): la verificación la terminó la sesión principal. Hay dos sitios de Jira (SOP y SCRUM): no confundirlos.

**Siguiente paso recomendado:** P-01 → P-02 → P-03 → P-04 → aprobar P-05 → demostración CP-J01/J04/J05/J07/J08/J10 (`14-…` §10).

---

## 04/12/2026 (noche) — Soporte en Jira, SLA, respaldos y logs (pedido del docente)

**Pedido del docente:** soporte por Jira implementado y desplegado, SLA bien desarrollados, respaldos automáticos semanales desde el VPS, logs, e incidentes reportados desde la web con una lógica de estados correcta.

**Trabajo con varios agentes de IA:** analista (diseño ITIL/Jira y logs), desarrollador (respaldos), revisor (califica), verificador (prueba de forma independiente).

### Comprobado en vivo
| Qué | Resultado |
|---|---|
| Web en producción | **v1.6.2 desplegada**: Ayuda y pie muestran «Reportar un problema» → portal de Jira (`/servicedesk/customer/portal/1`). Pendiente anterior «confirmar despliegue» queda **cerrado** |
| Pantalla de ingreso | Aún dice «mochila de captura» (pendiente: «soporte») |
| Supabase `riachuelo-piloto` | Sano; el panel indica **«Last backup: No backups»** (plan Free) |
| Jira | Hay **dos sitios**: el de la mesa de servicio (espacio **SOP**, JSM Free) y el del equipo (espacio **SCRUM** «Equipo1», Jira Software, 151 actividades) |
| Repo web en la PC | Siguen sin commit los manuales v1.6.2 y sus 5 scripts (del 27–28/11) |

### Auditoría de Jira SOP (hallazgos)
1. **No hay resoluciones configuradas** → las colas con `resolution = Unresolved` muestran también tickets cancelados/completados.
2. El flujo de **incidentes no tiene «Esperando por el cliente»**, pero el SLA de restablecimiento solo se pausa en ese estado → en incidentes nunca pausa.
3. Formulario **INC** solo con Resumen y Descripción: sin impacto, urgencia, componente, hora, código de error → todo entra como Medium (ejemplo: SOP-8 «Error al iniciar sesion», 04/12, sin asignar).
4. Solicitudes **SOL sin meta de primera respuesta**.
5. Estados, prioridades y colas mezclan español e inglés (Work in progress, Pending, All open).
6. Sin reapertura desde Cerrada ni cierre automático de lo resuelto.
7. Automatizaciones activas: solo las 2 del monitor (P1 por DOWN, cierre por UP).

### Respaldos (repo web, `deploy/respaldo/`, sin commit)
Scripts nuevos: `respaldar.sh`, `comun.sh`, `probar_restauracion.sh`, `exportar_logs.sh`, `instalar_respaldo.sh`, `riachuelo-respaldo.service/.timer`, `LEEME.md`, `restaurar_en_produccion.md`; líneas nuevas en `deploy/env.piloto.plantilla`, `.gitignore`, `.dockerignore`, `deploy/LEEME.md`, `docs/REPORTE_AVANCE.md`. Domingo 03:30 (Lima) con un contenedor efímero `postgres:17-alpine`; retención 8 semanales + mensuales; prueba de restauración aislada para CP-W68. Estado: revisado, corregido y probado el 05/12 (ver entrada de arriba).

### Estado
- Pendiente de aprobación del propietario: cambios en el flujo de Jira, timer en el VPS, copia fuera del VPS.
- Siguiente paso: cerrar revisión/verificación, aplicar en Jira lo aprobado, probar con tickets CP-J y documentar.

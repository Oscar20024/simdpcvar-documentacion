# 18 · Guion de demostración en vivo (presentación final)

Actualizado: 08/12/2026. **El guion completo de la exposición** (las 38 diapositivas, qué señalar y qué decir en cada una, en tono descriptivo) está en Claude: «Guion de la exposición» <https://claude.ai/artifact/9mCF94rPrArU2RNfMitKkm>. Este archivo queda como apoyo para la parte en vivo. Recorrido de **15 a 20 minutos** que muestra la construcción y la configuración, en el orden
de los 10 puntos del docente. Cada paso dice **qué abrir**, **qué mostrar** y **qué decir**. El respaldo por escrito
(con capturas) es `07-respuesta-docente-semana-17/respuesta-docente-semana-17.pdf`; los diagramas están en
`07-respuesta-docente-semana-17/diagramas/`.

**Antes de empezar (10 min antes):** sesión iniciada en la web como administrador · Jira abierto en el espacio SOP ·
una terminal con el VPS conectado · GitHub abierto en los dos repositorios · un celular con la
app 0.6.2 · el PDF y los diagramas a mano por si falla internet. **No** correr `actualizar.sh` ni pruebas de carga en
vivo.

| # | Punto | Abrir | Mostrar | Qué decir (en una frase) |
|---|---|---|---|---|
| 1 | Versiones, solicitud, historial de API | GitHub → commits; `https://monitoreo.agricolariachuelo.org/api/v1/schema` (esquema OpenAPI) o el PDF §1 | Commit `8ae7a7a` (v1.6.3) y la tabla v1 vs actual | «Cada versión está en un commit con su descripción; la API tiene 19 servicios documentados y cada llamada queda en el log con su código.» |
| 2 | Planificación PMBOK, arquitectura e infraestructura | `diagramas/pf04_arquitectura_solucion.png` y `pf04_infraestructura_operacion.png` | Campo → VPS → nube; despliegue, respaldo, monitor y Jira | «Esto es lo que corre hoy, no lo planificado: un backend Django, IA en segundo plano y la capa de operación completa.» |
| 3 | Riesgos y prototipo | `diagramas/pf05_navegacion_web.png` y `pf05_navegacion_app.png`; PDF tabla «prototipo vs implementado» | Pantallas del prototipo junto a las reales | «Validamos el flujo con el prototipo; lo que cambió tiene su solicitud de cambio.» |
| 4 | SLA: imagen, velocidad, KPI, responsivo | `diagramas/pf07_imagenes_y_tiempos.png`; web en el celular (bandeja) | PageSpeed 100; 160–424 ms; foto 1.899 KB → miniatura 32 KB | «Nunca mostramos el original: la miniatura pesa 98 % menos; todas las páginas responden en menos de medio segundo.» |
| 5 | Base de datos | `diagramas/pf08_entidad_relacion.png`; web → Auditoría | 28 tablas con relaciones; un registro de hoy en Auditoría | «Solo Django toca la base; RLS bloquea el acceso directo y la auditoría no se puede borrar.» |
| 6 | Seguridad y límite de tiempo | Web → cerrar sesión e intentar 1 vez mal la contraseña; PDF tabla de controles | Sesión de 8 h, bloqueo tras 5 intentos, roles, HSTS/CSP | «La sesión de la web dura una jornada; en la app el token dura 15 minutos y se renueva.» |
| 7 | Despliegue | Terminal del VPS: `cd /srv/riachuelo && git log -1 --oneline` y `cd deploy && docker compose ps` | Commit desplegado y contenedores sanos | «Desplegar es `git pull` + `actualizar.sh`, que revisa, construye, migra y diagnostica.» |
| 8 | Solicitudes de servicio | Jira → SOP-10 (vista agente y portal); app → Ajustes → Soporte | Ciclo de la SOL; correo redactado desde la app; regla R-10 | «Todo entra por un solo portal con SLA; desde la app se reporta incluso sin señal.» |
| 9 | Control de cambios | Anexo 37 (SC-11) y GitHub | RFC → ADR → versión → commit | «Ningún cambio entra sin su solicitud: SC-11 terminó en los commits de la v1.6.3 y la app 0.6.2.» |
| 10 | Rendimiento y capacidad | Captura de k6 y `docker stats` (si ya se corrió); PDF tabla de capacidad y de fallas | Usuarios a la vez, CPU/RAM; qué pasa si falla un celular | «Con 1 vCPU atendemos 8 peticiones a la vez; en campo nada depende de internet.» |

**Si algo falla en vivo:** decir qué se ve, mostrar el «Código de soporte» de la página de error y buscarlo en
Auditoría o en el log (`cd /srv/riachuelo/deploy && docker compose logs web | grep <código>`): es justamente la demostración del soporte.

**Preguntas probables y respuesta corta**

- *¿Por qué Jira y no un sistema propio?* Gratis hasta 3 agentes, SLA y portal listos; programar uno propio era otro
  módulo que mantener.
- *¿Qué pasa si se cae la base?* Respaldo semanal probado con restauración (CP-W68) y copia fuera del servidor; si el
  respaldo falla, R-10 abre un incidente P2.
- *¿Cómo saben que la IA no se equivoca?* No decide: sugiere; el especialista confirma o descarta cada caso.
- *¿Por qué no se ve el original de la foto?* Por velocidad: se abre solo a pedido desde el detalle.

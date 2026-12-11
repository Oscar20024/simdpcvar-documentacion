# Bitácora del proyecto SIMDPCVAR

Registro cronológico de **todo avance** desde el 04/12/2026: qué se hizo, dónde quedó, quién lo ejecutó y qué falta. La entrada más reciente va arriba. Regla del propietario: cada sesión de trabajo (humana o con IA) agrega aquí su entrada y actualiza los archivos de `00-contexto/` que correspondan, para que esta carpeta sea siempre la **carpeta maestra** del proyecto.

Formato de cada entrada: fecha y hora de Lima · tema · qué se hizo · archivos tocados (repo y ruta) · estado (hecho / pendiente de aprobar / pendiente de ejecutar por el propietario) · siguiente paso. Sin secretos, IP, correos personales ni `ref` de Supabase (repositorio público).

---

## 11/12/2026 (15:50 Lima) — Revisión completa de las 3 carpetas y documento maestro

**Quién:** Claude, a pedido del propietario (para poder llevar todo a otra cuenta de Claude con el contexto completo).

**Qué se revisó y resultado:**

- **Documentación (`main`, 8bf3ece):** al día con GitHub; `git fsck` sin errores; los 9 PDF, 2 DOCX y el PPTX abren bien; 741 enlaces internos revisados: solo fallan 10 imágenes `img/web/*.png` citadas en `04-maestros/MAESTRO_WEB.md` (venían del PDF original y nunca estuvieron en la carpeta; no afectan nada). La presentación (31 diapositivas), su PDF y el guion coinciden byte a byte con la última versión entregada.
- **Web (`prueba2`, 406883d):** al día con GitHub y sin cambios locales; `check` sin errores (solo el aviso esperado de clave temporal en la copia de prueba), sin migraciones pendientes y **319 pruebas OK** (13 omitidas).
- **App (`fase4-sincronizacion`, c50f4af):** al día con GitHub y sin cambios locales; `tsc` y `eslint` sin errores y **168 pruebas OK** (19 grupos).
- **Producción:** `/api/v1/health` responde `UP` (11/12, 15:42 Lima).

**Archivos tocados (repo de documentación):** `08-entregables-finales/documento-maestro/Documento maestro - Monitoreo de plagas en vid.pdf` (nuevo, 63 págs.), `08-entregables-finales/README.md` (31 diapositivas, comandos del VPS y documento maestro), `AGENTS.md` (índice), `README.md` (árbol), esta bitácora.

**Estado:** hecho. **Pendiente del propietario:** commit y push de la carpeta de documentación (presentación y guion recortados del 10/12, documento maestro y estos índices). Al pasar a otra cuenta: el informe Word y los 3 manuales PDF **no están en GitHub** (datos personales y cuentas de prueba): copiar la carpeta local completa, no solo clonar el repositorio.

---

## 10/12/2026 (23:35 Lima) — Exposición final: 31 diapositivas, sin apoyo después de «Gracias»

**Quién:** Claude, a pedido del propietario. Corrige la entrada de las 23:45 (que dejaba 13 diapositivas de apoyo).

- Después de «Gracias» no queda ninguna diapositiva. Se borraron el separador «Diapositivas de apoyo» y 7 diapositivas: antes 9 (Gantt y RACI), 12 (cuatro preguntas), 14 (navegación), 17 (peso de la bandeja), 23 (permisos por rol en pantalla), 26 (errores al desplegar) y 31 (commit de la SC-11). Siguen en el historial de git.
- Volvieron a su lugar, con un «Decir» de una o dos frases: 5 (versiones web y app), 8 (roles), 25 (tres pasos a producción), 28 (solicitud real SOP-10), 29 (soporte desde la app) y 33 (fallas en campo).
- Orden (números de la versión de 38): 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 13, 15, 16, 18, 19, 20, 21, 22, 24, 25, 27, 28, 29, 30, 32, 33, 34, 35, 36, 37 y 38.
- Unas 1.100 palabras para decir: unos 14,6 minutos a ritmo lento (100 palabras/min) y 12 a ritmo normal, con pausas y demostración. Reemplazados el PPTX, su PDF y el guion (`.md`, `.docx` y `.pdf`, 32 páginas).

---

## 10/12/2026 (23:45 Lima) — Exposición recortada a 15 minutos (25 diapositivas + 13 de apoyo)

**Quién:** Claude, a pedido del propietario. Con el guion completo, la exposición duraba unos 50 minutos a ritmo lento (4.030 palabras).

- **Se exponen 25 diapositivas**, en este orden (números de la versión anterior): 1, 2, 3, 4, 6, 7, 10, 11, 13, 15, 16, 18, 19, 20, 21, 22, 24, 27, 30, 32, 34, 35, 36, 37 y 38. Se mantiene la portada de cada uno de los 10 puntos.
- **13 diapositivas pasan a apoyo**, detrás de una diapositiva nueva «Diapositivas de apoyo» que va después de «Gracias»: antes 5, 8, 9, 12, 14, 17, 23, 25, 26, 28, 29, 31 y 33 (ahora A1–A13). Solo se muestran si el profesor pregunta.
- **Demostración** (diapositivas 21 y 22): en las imágenes quedan 3 pasos en la web (bandeja, caso, auditoría) y 3 en la app (función, pasada, soporte), más una línea «Si sobra tiempo».
- **Guion corto:** unas 1.060 palabras para decir. Son unos 14 minutos a ritmo lento (100 palabras/min), 12 a ritmo normal y 15,4 muy lento, con pausas y demostración. Cada diapositiva conserva su recuadro «Para entender». Las de apoyo traen el texto anterior como «Si preguntan». Las notas del orador del PPTX llevan el texto corto.
- Reemplazados el PPTX, su PDF y el guion (`.md`, `.docx` y `.pdf`) en `08-entregables-finales/presentacion/`. La versión larga del guion queda en el historial de git.

---

## 10/12/2026 (23:15 Lima) — Hoja de comandos del VPS para la exposición

**Quién:** Claude, a pedido del propietario.

- Nuevo `08-entregables-finales/presentacion/Comandos del VPS para la exposicion.md`, copia del documento en Claude «Comandos del VPS para la exposición». Son bloques listos para copiar como root, con «Vas a ver» y «Qué decir»: entrar al VPS, salud del sistema y diagnóstico, logs (en vivo, por hora, errores, código de soporte, exportados), respaldo del domingo, respaldo en vivo, prueba de restauración, carpetas de `/srv/riachuelo` y actualización desde GitHub (remoto, rama, llave con `ssh -T git@github.com`, `git fetch`; `actualizar.sh` solo explicado, no en vivo). Incluye «Si algo sale mal» y «No ejecutar». Sin IP ni secretos.
- Confirmado con los scripts: cada respaldo pesa unos 400 KB, el disco es de 48 GB al 50 %, se guardan como máximo 11 respaldos, no respalda si quedan menos de 500 MB y el bloqueo impide un respaldo y una restauración a la vez.

---

## 10/12/2026 (22:45 Lima) — Guion con recuadro «Para entender» en cada diapositiva

**Quién:** Claude, a pedido del propietario.

- Debajo de cada una de las 38 diapositivas del guion hay un recuadro **«Para entender · diapositiva N»** con la idea en una frase, resaltada y en letra más grande, y las **palabras que vas a decir** explicadas en lenguaje simple (por ejemplo worker, YOLO, SLA, RACI, token o 1:n). Así quien expone entiende antes de leer el «Decir».
- La miniatura de cada diapositiva es ahora casi el doble de grande, y cada diapositiva ocupa su propia página (39 páginas).
- Reemplazados `Guion de la exposicion.md`, `.docx` y `.pdf` en `08-entregables-finales/presentacion/`. En el `.md` y el `.docx` el recuadro aparece como cita.
- **Siguiente paso (propietario):** revisar y subir (commit + push).

---

## 10/12/2026 (22:30 Lima) — Diapositivas corregidas por pedido del equipo: tablas de hipótesis y diagramas

**Quién:** Claude, a pedido del propietario (comentarios de los compañeros sobre la presentación).

- **Diapositiva 3** («Cuatro objetivos y cuatro hipótesis»): reescrita con frases completas (objetivo e hipótesis en cada fila) y los indicadores con los que realmente se midió (los de los anexos 48 y 50). Antes la frase se partía entre el encabezado y la celda y no se entendía.
- **Diapositiva 36** («Resultados por hipótesis»): sin corchetes. Pretest → postest tomados de los anexos 48 (AI-06) y 50 (AI-08): plantas por operador al día 339 → 841; horas hasta la confirmación 51,1 → 1,2; fotos que no sirven 41,3 % → 0 %; registros con error de ubicación 66,7 % → 0 %; horas hasta la alerta 31,2 h → 8,5 s. Las cuatro hipótesis: «Sí». Fuente citada en la diapositiva. Cierra P-26 con los datos del informe.
- **Diagramas redibujados** (antes eran diagramas técnicos con letra muy pequeña): 10 (arquitectura como el camino de una foto en 5 pasos: hilera → sincronización → IA → especialista → Telegram, y la nube), 11 (operación en 4 columnas: actualizar, respaldar, vigilar, atender), 14 (navegación web por grupos con letras de rol y app por función) y 20 (entidad-relación en 4 franjas con las 17 tablas principales y las 11 de apoyo).
- Notas del orador de esas 6 diapositivas y el guion (`.md`, `.docx` y `.pdf`) actualizados. Reemplazados en `08-entregables-finales/presentacion/` (PPTX, PDF y guion).
- **Observación (pendiente del equipo):** el informe no es coherente consigo mismo. El capítulo 3 y la diapositiva 2 hablan de 12 segmentos de 25 plantas, pero los anexos 47–50 registran 15 jornadas. Además, el anexo 50 dice mAP@0,5 = 88,75 %, mientras que `00-contexto/07-…` registra mAP50 de 0,126 y 0,065. Conviene alinearlos antes de exponer.
- **22:35:** diapositiva 16 (velocidad) con más texto de apoyo: «Cómo leer las capturas» en el panel verde y tres notas bajo las capturas (PageSpeed, tiempo con sesión 160–424 ms, pesos de la foto 1.899 / 539 / 32 KB); notas del orador y guion ampliados.
- **Siguiente paso (propietario):** revisar las 7 diapositivas, decidir sobre la observación y subir la carpeta (commit + push).

---

## 08/12/2026 (22:05 Lima) — Presentación final terminada, guion aparte y contexto al día

**Quién:** Claude, a pedido del propietario. Antes, a las 21:59, el propietario subió `91b8139` («Traspaso completo…») con todo lo pendiente de esta carpeta.

- **Diapositivas (38)** en Claude: «Monitoreo y detección de plagas en vid · Agrícola Riachuelo». Cambios de la tarde (13:40–14:35):
  - Detalles agrícolas discretos: ramita de vid con uvas en el borde inferior izquierdo, hoja en los paneles oscuros, barra lateral dorado→verde.
  - Ramas mostradas como **RiachueloWeb** y **RiachueloApp**; sin «Ciclo IX»; se eliminó la diapositiva de resumen de los 10 puntos.
  - Punto 1: una sola tabla con las 9 versiones de la web y los 18 commits de la app (6 en `main`, 12 en la rama de la app).
  - Punto 2: arquitectura con tarjetas explicativas; infraestructura en dos diapositivas (diagrama en alta resolución con las ramas renombradas + «Cuatro preguntas que responde la operación»).
  - Revisión de redundancia con un agente revisor: cada dato queda en su diapositiva y las demás remiten («punto 5», «punto 8»).
  - Estructura de informe: «El problema que planteamos al inicio», «Cuatro objetivos y cuatro hipótesis» (general + eficiencia, efectividad, trazabilidad), «Resultados por hipótesis» (pretest → postest **en corchetes**: no hay datos medidos en la documentación), «Conclusiones» (una por objetivo) y «Gracias».
- **Guion de la exposición** (documento aparte en Claude): las 38 diapositivas con «Señalar» y «Decir» en tono descriptivo («En este apartado se puede ver…»), pasos de la demostración y preguntas probables.
- **Contexto actualizado:** `13-…` §1 (dónde están la presentación y el guion), §2 (estado al 08/12 22:05: repo web `406883d` subido, docs `91b8139`, tickets y SC al día) y §3 (nuevos **P-26** datos del pretest/postest y **P-27** códigos de estudiante); `08-…` (corte); `18-…` (enlace al guion); `19-…` (criterios corregidos: planteamiento antes del punto 1, «Conclusiones» y «Gracias» permitidas, regla de no redundancia, nombres de rama solo de presentación); `README.md` (árbol con `19-…`).
- **Entregables en la carpeta (22:10):** nueva `08-entregables-finales/` con el informe principal (`Documentacion_Actual_19-11-26_revisada.docx`, copiado del repo web), la presentación (`Presentacion final - Monitoreo de plagas en vid.pptx` y `.pdf`, 38 diapositivas con notas) y el guion (`.docx`, `.pdf`, `.md`); manuales PDF de la web copiados a `03-manuales/`. El informe y los manuales quedan **solo locales** (`.gitignore`): traen correos personales, teléfonos y las cuentas de prueba, y el repositorio es público. Regla: cada cambio a las diapositivas o al guion reemplaza estos archivos (README de `08-…` y `19-…`).
- **22:15:** códigos de estudiante colocados en la portada (P-27 hecho); se reemplazaron el PPTX y el PDF de `08-entregables-finales/presentacion/`.
- **Observación:** la carpeta `Claude outputs/` (3 PNG duplicados de `07-…/diagramas/`) quedó dentro del commit `91b8139`; se puede borrar o ignorar.
- **Siguiente paso (propietario):** P-26 y P-27 antes de exponer; subir esta carpeta; P-23 (APK 0.6.2), P-25 (R-10 en el VPS), PF-10 (prueba de carga) y etiquetas (PF-03).

---

## 08/12/2026 (13:35 Lima) — Diapositivas de la exposición: correcciones del propietario

- Diapositivas en Claude (artefacto «Monitoreo y detección de plagas en vid · Agrícola Riachuelo», 34 diapositivas).
- Se quitaron: línea SIMDPCVAR con versiones, «semana 17/18», «exposición final», «Ica, diciembre de 2026» y las
  etiquetas de versión en rótulos; los códigos de los integrantes quedan en blanco entre corchetes.
- Se agregó texto de apoyo en las diapositivas que solo tenían imagen (organigrama y cronograma se dividieron en dos).
- Diseño con animaciones de entrada, números que cuentan, barra lateral dorada y transiciones entre puntos.
- Los criterios quedaron guardados en `00-contexto/19-criterios-de-las-diapositivas.md` (índice en `AGENTS.md`).

## 08/12/2026 (12:55 Lima) — Documento final para el docente (semana 17)

**Quién:** Claude, a pedido del propietario («formato simple, sin colores, detallado, no tan técnico, conciso»).

- **Nuevo** `07-respuesta-docente-semana-17/respuesta-docente-semana-17.pdf` (40 págs.): portada, índice, introducción con resumen de resultados por punto, los 10 puntos con «Lo solicitado», «Resultado» y evidencias, y «Estado de cierre» (4 acciones en curso: APK 0.6.2 en los celulares, R-10 en el VPS, prueba de carga y etiquetas/acta). Sin guion de exposición, comandos ni avisos internos. Generador: `generar_resultados_semana_17.py`.
- La versión anterior (con «qué decir» y pendientes) queda como `guia-de-exposicion-semana-17.pdf` (62 págs.).
- Gráfico `pf07_imagenes_y_tiempos.png` con la meta oficial de velocidad (1,5 s, RNF-W01) en vez de 0,8 s (la de la prueba de carga).
- Revisión de estado: web `406883d` (manual de la app subido); sin etiquetas; sin tickets nuevos en Jira (R-10 y app 0.6.2 aún sin probar); la sesión de la web del navegador de Claude venció (no se verificó la lista de celulares).

---

## 08/12/2026 (00:50 Lima) — Pulido final: manual de la app, versiones al día y guion de la demostración

**Quién:** Claude, a pedido del propietario («continúa con lo pendiente y pule lo que falta»).

- **Revisión de estado:** docs subidas hasta `01bd90c`; web `8e7e69a`; app `c50f4af`; sin etiquetas en git todavía; en la web los celulares siguen en 0.6.1 (APK 0.6.2 aún no instalado); Jira sin tickets nuevos (R-10 aún sin conectar al VPS).
- **Manual de la app (repo web):** `web/manuales/Manual_de_usuario_App_Movil.pdf` con el recuadro «Pedir soporte desde la app · nuevo · versión 0.6.2» en la pág. 35 (cap. 19); script `docs/fuente_documentacion/manual_app_062.py` + `caja_soporte_062.html`; entrada en `REPORTE_AVANCE.md`. **Falta subir y desplegar** (`17-…` paso 1b).
- **Versiones al día** en `README.md`, `08-…`, `13-…` §2 y `16-…` (web v1.6.3 desplegada, app 0.6.2 en GitHub, celulares en 0.6.1 hasta instalar; comandos de etiquetas con v1.6.3 y app-0.6.2; SC-11 con sus commits).
- **Documento semana 17 (62 págs.):** versiones actualizadas (v1.6.3 · 0.6.2) en las tablas, nueva sección 7.1 «Despliegue más reciente: v1.6.3» con las capturas del VPS y del commit de la app, SC-11 con commits.
- **Nuevo** `00-contexto/18-guion-de-demostracion.md`: recorrido en vivo de 15–20 min por los 10 puntos (qué abrir, qué mostrar, qué decir) y preguntas probables.
- **Observación:** la lista de Celulares de la web acumula instalaciones antiguas habilitadas (cada reinstalación crea un equipo nuevo). Revocar es irreversible: decidir después del piloto, no antes de la presentación.

---

## 07/12/2026 (21:40 Lima) — Diagramas, mediciones y pasos pendientes del propietario

**Quién:** Claude, a pedido del propietario («avanza todo lo que puedas sin mí»).

- **Pasos pendientes del propietario** guardados en orden y con comandos: [`00-contexto/17-pasos-pendientes-del-propietario.md`](00-contexto/17-pasos-pendientes-del-propietario.md) (docs, APK, **R-10 en §3**, etiquetas, k6, monitor, falla en campo, SOP-10). Enlazado desde `13-…`, `README.md` y `AGENTS.md`.
- **PF-04:** `07-…/diagramas/pf04_arquitectura_solucion.png` y `pf04_infraestructura_operacion.png` (Graphviz, fuentes en `diagramas/fuentes/`).
- **PF-05:** `pf05_navegacion_web.png` (desde `web/urls.py` y `web/permissions.py`) y `pf05_navegacion_app.png` (rutas de `app/`), más tabla «prototipo vs implementado».
- **PF-07:** medido en producción con sesión de administrador: panel 192 ms, bandeja 327 ms, caso 424 ms, mapa 160 ms, sesiones 269 ms, reportes 160 ms (mediana de 5). Foto: original 2448×3264 = 1.899 KB; visor 1600 px = 539 KB; miniatura 400 px = 32 KB. Gráfico `pf07_imagenes_y_tiempos.png`.
- **PF-08:** `pf08_entidad_relacion.png`, 28 tablas del dominio leídas de los `models.py` (las otras 13 de las 41 son internas de Django). El conector de Supabase de esta sesión no tiene el proyecto del piloto, por eso se generó desde el código desplegado.
- **Documento semana 17 regenerado: 61 páginas**; los diagramas anchos van en páginas horizontales. Nuevas secciones 2.1, 3.1, 4.2 y 5.1; tabla de estado de los 10 puntos actualizada.
- **Siguiente:** propietario → `17-…` en orden. Claude → integrar las capturas que lleguen (APK, R-10, k6).

---

## 07/12/2026 (21:15 Lima) — Pruebas de la web en Windows corregidas y subidas

- `python manage.py test` en la PC: primero 319 pruebas con 1 falla y 1 error, ninguno de v1.6.3 (dos pruebas antiguas no portables a Windows: `/dev/null` y `catalogVersion` en el mismo milisegundo). Corregidas solo las pruebas; el propietario confirmó que pasaron y subió el commit `8e7e69a` a `prueba2` (ya en GitHub). Sin despliegue: el código del VPS no cambia.
- Estado: web v1.6.3 desplegada y validada (P-22 hecho); app 0.6.2 en GitHub (`c50f4af`), falta el APK (P-23).

---

## 07/12/2026 (21:10 Lima) — Web v1.6.3 desplegada y app 0.6.2 validada

**Quién:** el propietario ejecutó; Claude revisó las capturas.

- **Web v1.6.3** en el VPS (commit `8ae7a7a`): diagnóstico 26 correctos · 1 aviso (13 lotes sin contorno GeoJSON) · 0 errores. La 404 de producción muestra «Código de soporte: 0077807dda2d43a6» → C-01 verificado.
- `curl -sI …/soporte/` dio **405** porque `-I` envía HEAD y la vista solo aceptaba GET (no afecta a la app, que usa GET). Corregido (`require_safe`, prueba `test_solo_get_y_head`) y **desplegado a las 20:55**: GET y HEAD responden `302 → …/servicedesk/customer/portal/1` (captura `vps_v163_soporte_302.png`, nombre del servidor tapado).
- **App 0.6.2 subida a GitHub:** commit `c50f4af` en `fase4-sincronizacion` (14 archivos, +415/−7) (captura `pc_app_062_commit_push.png`). Siguiente: `npm run build:apk:piloto`.
- **App 0.6.2:** `npm run validate` en la PC → tsc y lint sin errores, **Jest 19 suites / 168 pruebas OK**. Siguiente: commit, push y `npm run build:apk:piloto`.

---

## 07/12/2026 (21:00 Lima) — Jira: support@ → INC, regla R-10 y SOL de punta a punta (SOP-10)

**Quién:** Claude, con autorización expresa del propietario en el chat («Sí te autorizo»).

- **Correo `support@`** (Configuración del espacio → Canales → Correo electrónico): tipo de solicitud cambiado de «Emailed request» a **«INC - Reportar un incidente del sistema»**. Los correos de la app 0.6.2 entran como incidentes.
- **Regla R-10 «Respaldo: resultado desde el VPS (falla → INC P2, SLA-09)»**, habilitada: disparador *Webhook entrante* (sin actividades) → condición `{{webhookData.evento}}` coincide con `respaldo_fallido|restauracion_fallida` → *Crear actividad con tipo de solicitud* INC (resumen «Respaldo semanal falló (SLA-09): {{webhookData.paso}}», descripción con evento, paso, mensaje, último respaldo bueno y fecha; Impacto Medio, Urgencia Media, Componente «Respaldo de la base de datos») → rama *Última actividad creada* → prioridad **High** y etiqueta `respaldo`. `respaldo_ok` no crea nada (queda en el registro de auditoría). El secreto **no se guardó en ningún archivo**: el propietario lo regenera al configurar el VPS (P-25).
- **SOP-10** (SOL-07, «[PRUEBA] SOL de punta a punta…», PF-11): creada en el portal 20:48 → asignada → «En curso» con respuesta pública al cliente → «Resuelta» con resolución «Resuelto» y comentario interno. SLA «Plazo de atención de solicitudes» 16 h, en pausa fuera del horario. R-05 la cerrará cuando cumpla 2 días.
- **Capturas** en `07-respuesta-docente-semana-17/capturas/jira_*` (correo del propietario tapado).
- **Para probar R-10 desde el VPS** (después de P-25), como root:
  `cd /srv/riachuelo && bash -c 'source deploy/respaldo/comun.sh; avisar_jira respaldo_ok prueba "[PRUEBA] conexion VPS-Jira"; echo "Jira: $JIRA_ESTADO"'` → debe decir `Jira: enviado`; en Jira, R-10 → Registro de auditoría → una ejecución «Sin acciones» (la condición no se cumple con `respaldo_ok`), lo que prueba que la URL y el secreto son correctos.

---

## 07/12/2026 (20:40 Lima) — Soporte en la app (SC-11), web v1.6.3, Lighthouse y evidencias

**Quién:** Claude, a pedido del propietario («opción C y todo lo que puedas»; «empieza con lo que estaba pendiente»). Nada subido a GitHub ni desplegado: lo hace el propietario.

- **Web v1.6.3** (repo `agricola-riachuelo-platform`, sin commit): ruta pública `/soporte/` → `SOPORTE_URL` (ADR-W-015); «Código de soporte» en las páginas 500/404/403 y en el aviso de error de HTMX (C-01, C-02); Auditoría busca por código (C-05); `/api/v1/health` correcto pasa a DEBUG (C-06); ingreso «mochila» → «soporte» (P-18). 10 pruebas nuevas en `web/tests/test_ayuda.py`; entrada en `docs/REPORTE_AVANCE.md`. **Falta:** `check`, `makemigrations --check --dry-run`, `test` en la PC (P-22).
- **App 0.6.2** (repo `riachuelo-mobile`, sin commit): pantalla **Soporte** (`app/support.tsx`) desde el ingreso y Ajustes, sin internet: horario, datos del celular, último código de soporte, «Reportar por correo» (correo redactado al canal de correo del portal), «Abrir portal» (`<servidor>/soporte/`), «Exportar diagnóstico». ADR 0013, `docs/CAMBIOS.md`, versionCode 14. `tsc` y `eslint` sin errores; Jest `support` + `config` 15/15 en la VM. **Falta:** `npm run validate`, APK e instalación en los 3 celulares (P-23).
- **SC-10 y SC-11 registradas** en el anexo 37 (formato completo) y el anexo 42 (v1.1 del registro); `16-…` §C actualizado.
- **Manual de la app** (`03-manuales/manual-de-usuario-app-movil.md`): sección «Pedir soporte desde la app (versión 0.6.2)». El PDF del manual se regenera aparte.
- **Evidencias nuevas** en `07-respuesta-docente-semana-17/capturas/`: PageSpeed del ingreso (celular 100/100/100/91; computadora 100/100/96/90; FCP 1,0 s y LCP 1,3 s en 4G lenta), Auditoría con filtros, Estado de la IA, Celulares (app 0.6.1 antes de actualizar) y commits de GitHub.
- **Prueba de carga** lista: `07-…/prueba-de-carga/k6_carga.js` + `README.md` (PF-10).
- **`respuesta-docente-semana-17.pdf` regenerado** (46 págs.): 4.1 Lighthouse con tabla y figuras, 8.1 soporte desde la app, commits de GitHub en el punto 9, 10.1 prueba de carga y resumen de pendientes al día.
- `13-…` §3: P-14 hecho, P-11 obsoleto, P-18 hecho en código, nuevos P-22 (desplegar web), P-23 (APK) y P-24 (cambios de Jira por aprobar).
- **Siguiente paso:** P-22 → P-23 → capturas de la pantalla Soporte y del ticket creado por correo; correr k6 fuera del horario de campo.

---

## 06/12/2026 (00:25 Lima) — Documento renombrado: «Respuesta al docente – Semana 17»

**Quién:** Claude, a pedido del propietario: el documento final es el **informe principal**; este documento es la respuesta a lo que pidió el docente en la semana 17 y se integrará al informe más adelante.

- **Hecho:** carpeta nueva `07-respuesta-docente-semana-17/` con `respuesta-docente-semana-17.pdf` (42 págs.; portada «Respuesta al docente – Semana 17» y nota de que complementa al informe principal), su generador, `capturas/` y `README.md`. Índices (`README.md`, `AGENTS.md`) actualizados. Nuevo pendiente **PF-12**: integrar este contenido al informe principal.
- **Pendiente del propietario:** borrar la carpeta anterior `07-presentacion-final/` (la IA no puede borrar en esta sesión): `git rm -r 07-presentacion-final`.

---

## 06/12/2026 (00:15 Lima) — Documento con capturas para la presentación final

**Quién:** Claude, a pedido del propietario («un documento nuevo solo con lo que pidió el profesor, desarrollado y con capturas»).

- **Hecho:** nueva carpeta `07-presentacion-final/` (renombrada después a `07-respuesta-docente-semana-17/`, ver la entrada de arriba) con `presentacion-final-respuesta-al-docente.pdf` (41 págs., formato tradicional): introducción y tabla de estado; los 10 puntos con «qué pide el docente», explicación, evidencias y «qué decir»; figuras del prototipo (wireframes y mockups del cap. 9) y de la primera versión desplegada (13.7) frente a la app y la web actuales; Gantt, organigrama, RAM, arquitectura, burndown, matriz de riesgos, modelos de datos y diagrama de despliegue; capturas de Jira (portal, colas, formulario, estados, SLA, SOP-9); pantallas de seguridad (ingreso, contraseñas, roles, celulares, auditoría); app ante fallas (repetir cámara, pausa, sesión sin sincronizar, prueba corta); y **capturas reales del servidor del 05/12** (revisión, respaldo y restauración, despliegue, logs en vivo, copia con sha256) con el nombre del servidor y los correos tapados. Cierra con la tabla de evidencias que faltan.
- `capturas/` (las del servidor, ya tapadas) y `generar_presentacion_final.py` para regenerarlo.
- **Evidencias que faltan** (sin acceso desde aquí): Lighthouse, prueba de carga, SOL de punta a punta, GitHub con etiquetas, diagramas E-R y de arquitectura reales, mapa de navegación, capturas de Figma Make.

---

## 05/12/2026 (23:45 Lima) — Evidencias «Hoy» de la presentación final

**Quién:** Claude, a pedido del propietario. Solo documentación (con datos verificados en el código y en los documentos del proyecto).

- **Hecho:** nuevo `00-contexto/16-evidencias-presentacion-final.md`: (A) versión 1 vs actual y línea de versiones de la web y la app; (B) gestión de herramientas de software y comandos para etiquetar versiones en git; (C) trazabilidad RFC → ADR → versión → commit de SC-01…SC-09 y **SC-10 propuesta** (soporte, respaldo y logs, sin RFC todavía); (D) 16 controles de seguridad con referencia a ISO/IEC 27001:2022 Anexo A y OWASP ASVS, incluido el límite de tiempo de sesión, y las brechas (historial de contraseñas, cierre por inactividad, UFW); (E) resumen del despliegue con variables de entorno y errores resueltos; (F) riesgos reales RD-01…RD-12; (G) catálogo de los 19 servicios de `/api/v1`.
- **Manual de Jira:** pasos **17.7** (historial de llamadas a la API) y **17.8** (documentación OpenAPI) agregados; 46 páginas.
- **Cerrados:** PF-01, PF-02, PF-06 y la tabla de control de cambios y de seguridad. **PF-03** con la tabla hecha; falta que el PM cree las etiquetas de git.
- **Commits de la app asignados por fecha** (0.5.0 `1ac1859`, 0.6.1 `7a95da6`): confirmar con `git log` antes de etiquetar.
- **Siguiente paso:** PM: subir esta carpeta y crear las etiquetas. Luego PF-07 (Lighthouse), PF-10 (prueba de carga), PF-05 (prototipo vs sistema), PF-04/PF-08 (diagramas), PF-11 (SOL completa), y registrar la SC-10.

---

## 05/12/2026 (23:00 Lima) — Pedidos del docente para la presentación final (análisis y plan)

**Quién:** Claude, a pedido del propietario (captura de la lista que dictó el docente, 05/12 19:26–20:00).

- **Hecho:** nuevo `00-contexto/15-presentacion-final-pedidos-del-docente.md`: los 10 puntos del docente (versión 1 vs actual y solicitudes/historial de API; PMBOK con herramientas, roles, arquitectura e infraestructura; riesgos con prototipo vs sistema; SLA con imagen, velocidad, KPI y responsividad; integración con la base; seguridad y límite de tiempo; despliegue; solicitudes de servicio; control de cambios; rendimiento) con qué quiere ver, qué ya hay (con fuente), qué falta y esfuerzo. Pendientes nuevos **PF-01…PF-11** agregados a `13-…` §3.
- **Verificado en el código** (para el punto 6 y el 10): sesión web de 8 h que se cierra al cerrar el navegador; bloqueo de 5 intentos → 15 min; API con límites (login 10/min); JWT de 15 min y renovación de 14 días con rotación; contraseñas de 8+ con letras y números; cookies seguras, HSTS, CSP; gunicorn 2 procesos × 4 hilos, web 0,8 CPU / 700 MB y worker 0,7 CPU / 1,2 GB. No existe historial de contraseñas (no reutilizar las anteriores): PF-09.
- **Pendiente del 05/12 que sigue:** P-14 (R-05/SOP-4) y P-11 (SOP-8) sin verificar ni responder (sin navegador disponible); P-12 (R-10).
- **Siguiente paso (hoy):** PF-02, PF-03, tabla SC → commit, tabla de controles de seguridad, resumen de despliegue, PF-01 y PF-06.

---

## 05/12/2026 (18:40 Lima) — Manual de Jira rehecho en formato tradicional

**Quién:** Claude, a pedido del propietario («sin diseño, más tradicional, pero con las capturas y señalizaciones»).

- **Hecho:** `03-manuales/manual-configuracion-jira-soporte.pdf` rehecho completo (45 páginas): portada, índice con enlaces, presentación, Parte 1 (secciones 1–14), Parte 2 (15–19: demostración de logs y respaldos, pendientes y mejoras futuras) y anexo de enlaces. Letra Liberation Serif 12 pt en negro, interlineado 1,5, márgenes de 2,5 cm, títulos numerados sin color, tablas de líneas simples, figuras y tablas numeradas con título (estilo APA), número de página al pie y marcadores del PDF. Se conservan las **22 capturas con sus marcos y globos rojos** (extraídas del PDF anterior). Cada sección: Ubicación, procedimiento numerado y Justificación; cada paso de la Parte 2: Comando, Resultado esperado y Explicación para la presentación.
- **Generador:** `03-manuales/fuentes/generar_manual_jira_tradicional.py` (necesita las capturas en `img/f-000.jpg…f-021.jpg`, que se sacan con `pdfimages -j` de cualquier versión anterior del PDF). El generador anterior (`generar_parte2_manual_jira.py`) queda solo como historia.
- **Sin verificar todavía:** R-05/SOP-4 (no hubo navegador a las 09:10) y SOP-8 sin responder; el PDF los muestra como pendientes.

---

## 05/12/2026 (05:00–05:10 Lima) — Manual de Jira: Parte 2 «Demostración de logs y respaldos»

**Quién:** Claude, a pedido del propietario (demostración ante el profesor).

- **Hecho:** `03-manuales/manual-configuracion-jira-soporte.pdf` pasa de 25 a **39 páginas**. Páginas 1, 3–23 y 25 sin cambios. **Índice (p. 2)** rehecho con enlaces a cada sección. **Secciones 13 y 14 (p. 24)** actualizadas: respaldo instalado y probado, CP-W68, copia en la PC y pendientes nuevos (Telegram, Google Drive cifrado, R-10). **Parte 2 (pp. 26–39)**, letra grande, con color y sin cabeceras ni adornos: guion de 10 minutos; 15 Antes de empezar (VPS, contenedor, log y respaldo explicados en simple; entrar al VPS); 16 El sistema funciona (`/api/v1/health`, `docker compose ps`, `manage.py diagnostico`); 17 Los logs (dónde se ve cada cosa, en vivo, por horas, errores, código de soporte, `.log.gz`, exportar ahora, hora UTC/Lima); 18 El respaldo (timer, `respaldo.log`, archivos, respaldo en vivo, prueba de restauración con la salida real, copia en la PC, resultados del 05/12, qué hacer si algo falla); 19 Pendientes y mejoras futuras, explicados para el profesor (Telegram del respaldo, **Google Drive cifrado con rclone como mejora futura**, R-10, SOP-8, R-05, CP-J04, visor web de logs, 14.7.10).
- Cada paso tiene «Escribe», «Vas a ver» y «Qué decir». Comandos revisados contra el código (`diagnostico/middleware.py`, `manage.py diagnostico --sin-color`, scripts de `deploy/respaldo/`). Sin IP, nombre del servidor, correos ni secretos.
- **Generador:** `03-manuales/fuentes/generar_parte2_manual_jira.py` (ReportLab + pypdf; toma el PDF de 25 páginas como `orig.pdf`).
- **Cuando cambie algo** (por ejemplo, después de verificar R-05 o de crear R-10): actualizar la sección 14 y la 19 y volver a generar.

---

## 05/12/2026 (04:46–04:56 Lima) — Copia del respaldo fuera del VPS (P-09), pendientes y SOP-8 en espera

**Quién:** propietario + Claude.

- **P-09 hecho (primera copia):** `riachuelo_2026-12-05_0438.dump` y su `.sha256` copiados a la PC del propietario (`%USERPROFILE%\Respaldos-Riachuelo`, fuera de repos y de OneDrive); sha256 verificado (`8f8cbd9f…7b29cfb`, igual al del VPS). La llave `vps_root` tiene frase de acceso, así que se usó el usuario de solo lectura (`mivps`) con una copia temporal en su carpeta, que se borra después. Procedimiento en `00-contexto/12-…` §12. Automatizarla (rclone cifrado) queda como mejora.
- **P-21 nuevo (pendiente por decisión del propietario):** aviso del respaldo por Telegram (`RESPALDO_TELEGRAM_CHAT_ID`).
- **P-14:** se programó un recordatorio en la conversación para las 09:10 Lima (verificar que R-05 cerró SOP-4).
- **P-11 (SOP-8):** el propietario dio permiso expreso para que la IA responda. **No se pudo todavía:** el navegador integrado tiene sesión con una cuenta sin acceso al sitio de soporte (pantalla «solicitar acceso») y Claude en Chrome no estaba conectado. Se responde cuando haya acceso.
- **P-12 (R-10):** explicado al propietario qué falta: ticket de control, regla con «Webhook entrante», URL y secreto en `.env.piloto` (los copia el propietario) y prueba con `systemctl start riachuelo-respaldo.service`. Requiere acceso a Jira.
- **Pendiente:** el propietario enviará un PDF para agregarle los comandos de consulta de logs del VPS.

**Siguiente paso:** acceso a Jira → SOP-8 y R-10 → 09:10 verificar R-05 → PDF de logs → subir esta carpeta.

---

## 05/12/2026 (04:34–04:45 Lima) — Respaldo semanal instalado en el VPS y CP-W68 aprobado (P-02 cerrado)

**Quién:** propietario (como root en el VPS y push desde la PC) + Claude (preparó y revisó cada paso, corrigió el script y actualizó esta carpeta). Se tuvo en cuenta la documentación consolidada del VPS del propietario (otros sistemas, timers y RAM); esa documentación es privada y no se copió aquí.

**Hecho en el VPS (verificado con la salida de cada comando):**
| Paso | Resultado |
|---|---|
| Revisión previa (solo lectura) | `prueba2` en `630e4c5`; `DATABASE_URL` por el pooler en el puerto **5432**; docker, python3, flock y curl presentes; disco 58 %; RAM disponible 2,2 GB; web healthy |
| `git pull` + `docker pull postgres:17-alpine` + `instalar_respaldo.sh` | Timer `riachuelo-respaldo` activo; próximo: domingo 06/12 08:30 UTC (03:30 Lima) |
| Primer respaldo manual | **OK**: `2026/riachuelo_2026-12-05_0438.dump`, 399 KB, 41 tablas, servidor PostgreSQL 17.11, 8 s. `copia_externa=omitida`, `aviso=omitido`, `jira=omitido` (esperado) y **`logs=falla`** |
| `probar_restauracion.sh` | **OK, evidencia CP-W68**: 41/41 tablas; users 12, field_lots 13, monitoring_sessions 10, captures 255, review_cases 59, human_reviews 6, notifications 20, audit_events 1148; trigger de auditoría presente; 0 errores; restauración 4 s, prueba 22 s (meta SLA-09 ≤ 4 h) |
| `actualizar.sh` | Web y worker recreados (healthy); manuales v1.6.2 publicados; health UP |
| Corrección de logs | `exportar_logs.sh manual` falló con `invalid value for "since" … "7d"` (Docker solo acepta h, m y s; la prueba en seco usaba un `docker` falso). Corregido a `--since 168h` en el repo web (`9d59621`: script, `deploy/respaldo/LEEME.md` y `docs/REPORTE_AVANCE.md`), subido por el propietario y traído al VPS; `2026-12-05_0442_manual.log.gz` guardado |

**Revisado y sin cambios:**
- `/srv/riachuelo/datasets/` (sin seguimiento de git, 16 KB: exportación del 21/10 para la IA). Entra en el contexto de build (`.dockerignore` no lo excluye); hoy no pesa. Si se exportan fotos grandes allí, agregar `datasets/` a `.dockerignore` antes de un `actualizar.sh`.
- El timer `m2099-mantenimiento` de otro sistema del VPS corre el primer domingo de cada mes a las 08:30 UTC, igual que el respaldo. Su script solo borra sus propias imágenes, imágenes colgantes y caché de build de más de 7 días; no toca `postgres:17-alpine`. Se mantiene el horario.

**Perdido:** los logs de web y worker anteriores al despliegue de las 04:40 (la exportación de `actualizar.sh` falló por el mismo error antes de recrear los contenedores). Sin impacto en datos.

**Archivos de esta carpeta:** `00-contexto/08-…`, `10-…`, `11-…`, `12-…` §10 y §12, `13-…` §2 y §3, `14-…` (fila 8), `README.md`, `05-repositorios-de-codigo/plataforma-web/` (`REPORTE_AVANCE.md`, `deploy/respaldo/LEEME.md`, `historial_git_reciente.txt`, `ESTRUCTURA.md`).

**Estado:** P-02 **hecho**; CP-W68 **aprobado** (falta pasarlo al Excel del entregable, P-17). Esta carpeta queda **sin commit** (la sube el propietario).

**Siguiente paso:** subir esta carpeta → (opcional) `RESPALDO_TELEGRAM_CHAT_ID` en `.env.piloto` → P-14 verificar R-05 después de las 09:00 → P-11 responder SOP-8 → P-12 regla R-10 → P-09 copia fuera del VPS.

---

## 05/12/2026 (04:30 Lima) — Revisión del traspaso: carpeta lista para una cuenta nueva de IA

**Quién:** Claude, a pedido del propietario («dejar todo completo para que otra cuenta de Claude continúe sin contexto»). Solo documentación; no se tocó Jira, el VPS ni el código.

**Comprobado en vivo (git en la PC):**
| Repositorio | Estado |
|---|---|
| Web `agricola-riachuelo-platform` | `prueba2` = `origin/prueba2` = **`59094b9`** (respaldo semanal, logs y manuales v1.6.2), copia limpia. **P-01 cerrado** |
| App `riachuelo-mobile` | `fase4-sincronizacion` = `7a95da6`, copia limpia |
| Esta carpeta | `main` subido hasta `b95cb89`; los cambios del manual PDF y de esta revisión quedan **sin commit** (los sube el propietario) |

**Corregido para que nada se contradiga:**
- `00-contexto/13-como-continuar-el-trabajo.md`: §2 «En qué punto quedó» al 05/12 04:30; **§3 = lista única de pendientes vigentes** (P-xx con quién, cómo y qué caso de prueba cierra; incluye los ya cerrados para no repetirlos); **§7 herramientas, accesos y técnicas** (Jira por API desde una pestaña con sesión, dos sitios de Atlassian, límites de la IA, capturas); **§8 mensaje para empezar** en una cuenta nueva.
- `08-…`: Jira y versión web al día, pendientes 1 y 11 reescritos, apunta a `13-…` §3. `12-…` §12 y `11-…` §8: el respaldo ya está en GitHub (`59094b9`), falta instalarlo. `14-…`: fila 11 (manual), estado de las decisiones D-01…D-15. `06-…`: tickets SOP-8 y SOP-9. `AGENTS.md` y `README.md`: índice y orden de lectura con la lista de pendientes y el manual.
- Horas imposibles de las entradas anteriores («03:40–05:00») cambiadas a «desde las 03:40»: la sesión terminó antes de las 04:20.
- `05-repositorios-de-codigo/plataforma-web/`: `docs/REPORTE_AVANCE.md`, `historial_git_reciente.txt` y guías nuevas de `deploy/` copiadas de `59094b9`; `ESTRUCTURA.md` con la carpeta `deploy/respaldo/`.

**Pendientes vigentes:** ver `00-contexto/13-como-continuar-el-trabajo.md` §3. Lo inmediato: subir esta carpeta → verificar R-05 después de las 09:00 (P-14) → responder SOP-8 (P-11) → instalar el respaldo en el VPS (P-02) → R-10 (P-12) → CP-J04 (P-13) → 14.7.10 del informe (P-15).

**Las tablas «Pendiente y por qué» de las entradas de abajo son historia:** su estado actual está en `13-…` §3 (§3.4 lista los cerrados).

---

## 05/12/2026 (04:20 Lima) — Manual PDF de la configuración de Jira (con capturas anotadas)

**Quién:** Claude (con el navegador integrado; solo lectura en Jira, no se cambió nada) a pedido del propietario.

- **Hecho:** `03-manuales/manual-configuracion-jira-soporte.pdf` (25 págs., A4). Contiene un mapa de las 5 zonas de Jira (espacio Soporte, Configuración del espacio, ⚙ configuración global, portal, Aplicaciones) con las trampas («Formularios» ≠ formulario INC, «Aplicaciones» ≠ soporte, dos sitios de Atlassian), y una sección por cada parte configurada (colas, formulario INC, nombres para el cliente, flujo, resoluciones, SLA, automatización, correo del monitor, ticket SOP-9, portal, logs y respaldos, pendientes). Cada sección tiene **Dónde** (ruta + enlace directo), **Cómo** (pasos numerados que coinciden con los marcos rojos de 22 capturas anotadas) y **Por qué** (justificación: ITIL 4, informe 14.7.x, pruebas CP-J01/J03/J05). Anexo con todos los enlaces.
- **Datos ocultos:** los correos de las capturas se taparon (repositorio público). No hay IP, claves ni `ref` de Supabase (revisado con `pdftotext`).
- **Pendiente (propietario):** la captura de la web (Ayuda → «Reportar un problema») no se incluyó porque pide iniciar sesión y la IA no escribe contraseñas. Si se agrega, va en la sección 12 del manual.
- **Para regenerarlo:** las capturas se tomaron a 1100×690 en el navegador integrado; se anotaron con PIL (marcos, número, globo y flecha) y el PDF se armó con ReportLab. Si cambia la configuración, actualizar la captura y la sección correspondiente.
- **Siguiente paso:** el propietario hace commit y push de la carpeta (incluye el PDF nuevo).

---

## 05/12/2026 (desde las 03:40 Lima) — Jira: núcleo mínimo aplicado y probado (con Claude en Chrome)

**Quién:** propietario (dio permiso para terminar Jira desde Chrome) + Claude. El propietario hizo commit y push de la documentación (`bed7706`); el repo web lo sube él.

### Hecho en Jira SOP (verificado por la API)
| Qué | Detalle |
|---|---|
| Formulario INC | Componente afectado, Impacto, Urgencia, Fecha y hora en que ocurrió, Código de soporte (traceId): opcionales y con texto de ayuda. Agregados a las pantallas 10001/10002 (los creados por API no aparecían en el editor hasta estar en una pantalla) |
| Nombres para el cliente (INC) | Recibido · En atención · En espera de un proveedor externo · Esperando tu respuesta · Resuelto: avísanos si sigue fallando · Cerrado · Cancelado |
| Flujo de incidentes | Estado Esperando por el cliente (10004); transiciones nuevas 131 «Pedir información» (1, 10005 → 10004) y 141 «Respuesta del usuario» (10004 → 10005); Resolve 111 también desde 10004 y 10006; Cancel 101 también desde 10004. Hecho con la API `workflows/update`, validada antes (0 errores) |
| SLA restablecimiento | Pausa en Esperando por el cliente **y Pending**. Se mantiene la parada en Completado (simplificación: una reapertura abre ciclo nuevo) |
| Reglas | R-01 P1/P2/P3/P4 (prioridad por matriz), R-04 (respuesta del usuario → En atención), R-05 (cierre diario 09:00 de lo resuelto hace 2 días). 8 reglas activas con las 2 del monitor |
| Colas | Todos los abiertos · Asignados a mí · P1 y P2 sin resolver · Esperando al usuario · SLA por vencer (menos de 1 h) |
| Prueba | SOP-9 «[PRUEBA] CP-J01…»: prioridad High por matriz; Pedir información → primera respuesta cumplida y restablecimiento en pausa; comentario del informador → R-04 lo devolvió a En atención; cancelado con «Cancelado por el usuario»; ambos SLA cumplidos. Etiqueta `prueba` |
| SOP-8 | Asignado al Project Manager; componente «Inicio de sesión, cuentas o permisos» |

### Decisiones tomadas en la sesión
- **El monitor sigue en INC**: el tipo INC-MON (id 43) no aparece en el selector del canal de correo; como los campos son opcionales, no hace falta.
- **SLA simplificado**: no se pausa en Completado (el diseño original exigía una regla de cierre para no dejar relojes en pausa).
- **R-01 como 4 reglas** con formato conocido, en lugar de una con tabla de búsqueda.
- **R-04** compara autor del comentario con el informador (sirve también cuando reporta un integrante del equipo).
- **No se tocó** R-02/R-03 (monitor), el flujo SOL ni el acceso al portal.

### Pendiente y por qué
| # | Pendiente | Motivo | Cómo |
|---|---|---|---|
| P-11 | Responder a SOP-8 | El sistema de la IA bloqueó el comentario público (mensaje a un cliente sin confirmación expresa) | Propietario o agente, desde SOP-8 → «Responder al cliente» con el texto de abajo, y luego transición «Pedir información» |
| P-12 | R-10 respaldos ↔ Jira | Se hará con la instalación en el VPS | `14-…` §5.3: regla con disparador «Webhook entrante»; URL y secreto a `.env.piloto` |
| P-13 | CP-J04 (monitor) con correo de prueba | Requiere enviar un correo desde la cuenta del monitor | Solo con la cola de P1 vacía; asunto «[PRUEBA] Monitor is DOWN…» y luego «…UP» |
| P-14 | Verificar R-05 | Su primera ejecución es el 05/12 09:00 | Revisar que SOP-4 quedó «Cerrada» y el registro de auditoría de la regla |
| P-15 | Actualizar 14.7.10 del informe (Word) | Documento del propietario | Con la tabla «Estado de implementación» de `14-…` |

Texto sugerido para SOP-8: «Hola, gracias por reportarlo. Para revisar el error al iniciar sesión necesitamos: 1) ¿fue en la plataforma web o en la app móvil (y en qué celular)? 2) la hora aproximada; 3) el mensaje exacto o una captura; 4) el correo de la cuenta con la que intentaste entrar (no escribas la contraseña). Si la pantalla muestra un código de soporte, inclúyelo.»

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

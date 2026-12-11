# 08 · Entregables finales

Copia de los entregables finales del proyecto, para tenerlos en un solo lugar. Actualizado: 11/12/2026 (15:50 Lima).

| Carpeta | Archivo | Qué es | Fuente original |
|---|---|---|---|
| `informe-principal/` | `Documentacion_Actual_19-11-26_revisada.docx` | Informe principal completo (Word, versión revisada del 19/11/2026). Su transcripción por capítulos está en `01-documentacion-principal/` | `agricola-riachuelo-platform/Claude outputs/` (carpeta excluida de git en el repo web) |
| `presentacion/` | `Presentacion final - Monitoreo de plagas en vid.pptx` y `.pdf` | Diapositivas de la exposición final (31, terminan en «Gracias»; unos 15 min hablando lento), con notas del orador en el PPTX | Artefacto de diapositivas en Claude: <https://claude.ai/artifact/9TL6q7zn7NtW3Usv9FBy1R> |
| `presentacion/` | `Guion de la exposicion.docx`, `.pdf` y `.md` | Guion corto: qué decir en cada diapositiva, con recuadros «Para entender» en el PDF | Documento en Claude: <https://claude.ai/artifact/9mCF94rPrArU2RNfMitKkm> |
| `presentacion/` | `Comandos del VPS para la exposicion.md` y `.pdf` | Órdenes listas para copiar el día de la exposición: estado, logs, respaldo listo, respaldo en vivo, carpetas y actualización desde GitHub | Documento en Claude: <https://claude.ai/artifact/RLRBxDnQvKLCaiSf85pd7C> |
| `documento-maestro/` | `Documento maestro - Monitoreo de plagas en vid.pdf` | **Todo el proyecto en un solo PDF (63 págs.)**, en lenguaje simple: Parte 1 (idea, propósito y resultados en 1,5 págs.) y Parte 2 con 24 capítulos (negocio, investigación, requisitos, app, web, IA, servidor, servicios, datos, operación, Jira, seguridad, pruebas, gestión, línea de tiempo, pendientes, preguntas probables, glosario). Es el mejor punto de partida para alguien nuevo | Generado por Claude el 11/12/2026 a partir de esta carpeta |

Otros documentos generados que ya viven en su carpeta (no se duplican aquí):

- `07-respuesta-docente-semana-17/respuesta-docente-semana-17.pdf` (resultados de los 10 puntos, formato simple) y `guia-de-exposicion-semana-17.pdf`.
- `03-manuales/manual-configuracion-jira-soporte.pdf`, `Manual_de_usuario_Plataforma_Web.pdf`, `Manual_de_usuario_App_Movil.pdf` y `Documentacion_del_sistema_y_guia_de_pruebas.pdf` (copias locales de `web/manuales/` del repo web; no se suben, ver abajo).

## Qué NO se sube a GitHub

Este repositorio es **público**. El informe principal (`.docx`) trae correos personales y teléfonos del equipo, y los manuales PDF traen las cuentas de prueba con su contraseña. Por eso quedan **solo en la copia local** de la carpeta: están en `.gitignore` y no se suben. La presentación y el guion sí se suben.

## Regla de actualización (pedido del propietario)

**Cada vez que cambien las diapositivas o el guion, se vuelven a exportar y se reemplazan aquí los archivos con el mismo nombre** (PPTX, PDF del PPTX, DOCX, PDF y MD del guion), y se anota en `BITACORA.md`. No se guardan versiones viejas con otro nombre: el historial queda en git.

Nota sobre el PPTX: lo genera Claude a partir de las diapositivas, cada una como imagen a pantalla completa con sus notas del orador (no es editable texto por texto y no lleva animaciones). Para una versión editable con animaciones, exportar desde el artefacto: Compartir › Exportar › PowerPoint, y reemplazar el archivo de esta carpeta con el mismo nombre.

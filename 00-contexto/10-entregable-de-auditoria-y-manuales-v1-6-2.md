# Entregable de auditoría y manuales v1.6.2 (27–28/11/2026)

Registro de lo que se hizo para la **auditoría entre grupos** del curso: revisión de los dos manuales de usuario contra el sistema real, enlaces de acceso para los evaluadores (web y descarga del APK) y llenado del formato **ENTREGABLE INTEGRADOR** (Excel) que recibirá el grupo auditor. Este repositorio es público: contraseñas e identificadores de Expo aparecen como `[omitido]`.

## 1. Pedido

1. Revisar que los manuales de la plataforma web y de la app móvil estén completos y correctos frente al sistema.
2. Agregar a los manuales el enlace de ingreso a la web (<https://monitoreo.agricolariachuelo.org/ingresar/?next=/>), la cuenta de prueba y el enlace de descarga de la app (compilación de Expo **[omitido]**), para que los auditores puedan descargarla y probar.
3. Llenar el Excel del curso (casos de prueba, RF, RNF, HU, reglas de negocio, control de cambios) para que otro grupo lo audite y deje recomendaciones.
4. Registrar todos los cambios en un MD de esta carpeta.

## 2. Revisión de los manuales

**Versión recibida.** Los PDF enviados para revisar eran la **v1.6** (43 y 35 págs.): sin cuentas de prueba y, en el capítulo 13 de la web, con el paso viejo «elige el rol y pulsa Aprobar» (corregido por la SC-08). En `agricola-riachuelo-platform/web/manuales/` ya estaba la **v1.6.1** (con cuentas de prueba y el paso corregido); se partió de esa.

**Contraste con el código** (web `630e4c5`, app `7a95da6`). Todo lo que afirman los manuales coincide con el sistema:

| Afirmación del manual | Dónde se comprobó |
|---|---|
| Matriz de roles de la web (quién ve y hace qué) | `web/permissions.py` (`PERMISOS`) |
| 5 intentos fallidos → 15 min de bloqueo; sesión de 8 h o al cerrar el navegador; contraseña de 8+ con letras y números | `config/settings.py` (`WEB`, `SESSION_*`), `cuentas/validators.py` |
| Panel cada 60 s; bandeja cada 15 s y 25 por página; observación hasta 2000 caracteres | `config/settings.py` (`WEB`) |
| Atajos C, P, D, I, Ctrl+Enter, B, + − 0, F y ? | `web/static/web/caso.js`, `app.js` |
| Triage 2 cajas ≥ 0,70 o 3 ≥ 0,50; corrección anula avisos pendientes; un caso por lugar | `revision/services.py` |
| Papelera 30 días; limpieza solo de fotos sin caso y con la palabra ELIMINAR; «Buscar chats» de las últimas 24 h | `PAPELERA_DIAS`, `evidencias/limpieza.py`, `notificaciones/telegram.py` |
| App: ingreso sin internet 7 días y 5 fallos → 15 min; batería 15 %; espacio 3/2/1 GB; GPS 15 m; intervalos 1, 2, 3 y 5 s; prueba corta 20 s; 2 repeticiones; «Ubicar plaga» 30 días y cada 2 min | `src/config/defaults.ts` (CFG-11) |
| Textos de los botones de la app («INICIAR PASADA», «CAMBIAR MARCADOR», «Crear LATERAL B», «Regenerar QR», «IP manual», «Esperar» / «Cerrar igual», «Exportar diagnóstico»…) | `src/ui/strings.ts` |

**Vacíos encontrados y corregidos:** faltaban los enlaces de acceso y de descarga del APK; el manual de la app decía que el APK lo «entrega el responsable técnico» sin enlace; no se decía que la observación es **obligatoria** en «Confirmado por especialista» y «Evidencia insuficiente»; no aparecía el botón «Reportar un problema» (web v1.6.2); la portada decía «Web v1.6».

## 3. Cambios en los manuales PDF (v1.6.2)

Se generan con `docs/fuente_documentacion/manuales_v162.py` (repo de la web) a partir de los PDF v1.6.1: inserta una página nueva, renumera pies e índice (el texto viejo se elimina, no solo se tapa) y estampa recuadros en espacios libres. Las páginas nuevas usan los estilos de la documentación del sistema; los enlaces son clicables y cada uno trae su código QR.

| Manual | Página | Cambio |
|---|---|---|
| Web (44 págs.) | Portada | «Web v1.6.2 · App 0.6.1» |
| Web | 2 · Contenido | Números de página +1 y recuadro «Antes del capítulo 1 · página 3» |
| Web | **3 (nueva)** · Acceso para evaluadores | Tarjetas «Plataforma web» (enlace de ingreso, QR, testeador@gmail.com / [omitido], 3 roles) y «App móvil · Android (APK)» (enlace de Expo, QR, testeador2@gmail.com / [omitido]); instalar la app en Android en 5 pasos; acciones con efectos reales; cuentas compartidas; cómo reportar un hallazgo |
| Web | 15 · Revisar y decidir un caso | Recuadro: observación obligatoria en Confirmado y Evidencia insuficiente (hasta 2000 caracteres) |
| Web | 43 · Ayuda y uso en el celular | Sección «Descargar la app móvil y reportar un problema» (tarjeta del APK, botón «Reportar un problema», manuales protegidos) |
| Web | 44 · Problemas frecuentes | 3 filas: no puedo instalar la app, el PDF pide ingresar, el problema sigue |
| App (36 págs.) | Portada, 2 | Versión, índice +1 y recuadro «Antes del capítulo 1 · página 3» |
| App | **3 (nueva)** · Descargar la app y cuentas de prueba | Enlace y QR del APK, cuenta de la app y de la web, instalación en 6 pasos, qué se puede probar con 1, 2 o 3 celulares |
| App | 7 · Instalar e ingresar | «En pocas palabras» y paso 1 apuntan al enlace de la página 3 |

Las versiones Markdown de `03-manuales/` se actualizaron igual (marcadores de página +1, índice, página 3 nueva y recuadros).

## 4. Excel «ENTREGABLE INTEGRADOR»

Archivo: `ENTREGABLE_INTEGRADOR_SIMDPCVAR.xlsx` (en `agricola-riachuelo-platform/Claude outputs/` y entregado al equipo). Versión de texto: [`../02-documentacion-del-sistema-y-pruebas/entregable-integrador-casos-de-prueba.md`](../02-documentacion-del-sistema-y-pruebas/entregable-integrador-casos-de-prueba.md). Se respetó el formato del curso (fuente Aptos Narrow, bordes finos, encabezados en negrita, mismas columnas y bloques) y se agregaron columnas y hojas sin quitar nada:

| Hoja | Contenido |
|---|---|
| **LEEME** (nueva, primera) | Versión evaluada, enlaces clicables de la web y del APK, cuentas, cómo usar el archivo, leyenda de estados, acciones con efectos reales y un resumen que se calcula solo (fórmulas `COUNTIF`) |
| **Hoja2** | 116 casos de prueba: 68 web (CP-W01…CP-W68), 45 app (CP-A01…CP-A45), 1 del prototipo físico (CP-H01), 1 del desempeño de la IA (CP-IA01) y 1 de integración (CP-I01). Columnas del curso A–G (ID, MODULO, ESCENARIO, ENTRADA, ESPERADO, OBTENIDO, ESTADO) + H trazabilidad, I evidencia de la verificación del equipo, J–K (amarillo) para el auditor. Listas desplegables en ESTADO y en la verificación del auditor; filtros; colores por estado |
| **Hoja3** | RF01–RF11, RNF01–RNF07 y HU01–HU17 con «Estado (¿culminado?)»; RN-01–RN-06 con «¿Cumple o no cumple?», casos que lo verifican y cómo se cumple; control de cambios SC-01–SC-09 (qué se cambió, requisito, por qué, ¿aceptado?, por quién y fecha); bloque **RECOMENDACIONES** en amarillo para el auditor |
| **Trazabilidad** (nueva) | Cada RF y RNF → cómo se cumple hoy → dónde verlo → casos de prueba → SC → estado |

Estados de la verificación interna: **112 aprobados** y **4 pendientes**: CP-A12 (medir el tiempo de la validación de calidad en cada celular), CP-W68 (prueba de restauración del respaldo; **aprobado el 05/12/2026** en el VPS: 41/41 tablas, 0 errores, 22 s; falta pasarlo al Excel), CP-H01 (inspección del soporte tipo T) y CP-IA01 (precisión y falsas alarmas del modelo). Los IDs CP-W01…CP-W36 y CP-A01…CP-A21 son los de la «Documentación del sistema y guía de pruebas» (se agregó CP-W08, que faltaba); del CP-W37 y CP-A22 en adelante son nuevos.

**Ampliación del 28/11/2026 (de 88 a 116 casos).** Se midió la cobertura: cada RF, RNF, regla, historia y SC tiene al menos un caso (antes HU01, HU02, HU08, SC-01 y SC-07 no tenían). Se agregaron: decisiones que no avisan (Posible plaga, Evidencia insuficiente, Descartado sobre un Confirmado por IA), cajas incorrectas, alcance de los avisos por lote, grupo de Telegram, botones del aviso, herramientas de medir del mapa, actividad en vivo, editar cuentas, hileras fuera del estándar y reactivar, texto con código en la observación, API sin token (verificado en vivo: 401), arquitectura SC-01/SC-07, respaldo y restauración (web); pasada incompleta con motivo, repetir lateral, cámara que no se vincula o pierde la conexión, «Ubicar plaga» sin internet y filtros, cambiar contraseña, cerrar sesión con monitoreo abierto, datos móviles, fotos guardadas, avisos de catálogos y RNF03 en 2 toques (app); el soporte tipo T y el desempeño del modelo.

Control de cambios según el Anexo 42: **SC-01 aceptada** (25/09/2026, por unanimidad: PM, asesor académico y jefe de fundo); **SC-02 a SC-09 pendientes de revisión** del Comité de Control de Cambios (registradas el 14/11/2026). Si el comité ya las aprobó, actualizar Hoja3 (columnas E y F) y `datos_entregable.py`.

## 5. Verificaciones del 27/11/2026

- **Pruebas automáticas de la web** (copia limpia del repo, SQLite, con `onnxruntime`): `manage.py check` sin problemas, `makemigrations --check` sin cambios, **309 pruebas: 304 correctas y 5 omitidas** (4 solo corren sobre PostgreSQL/Supabase: RLS, roles de la Data API y trigger de auditoría; 1 necesita `select_for_update`).
- **Pruebas de la app** (Jest): **18 grupos, 164 pruebas correctas**.
- **En vivo:** `/api/v1/health` → `{"status":"UP"}`; cabeceras CSP, HSTS de un año, `X-Frame-Options: DENY`, Referrer-Policy, Permissions-Policy y nosniff presentes; la página de ingreso carga; `/ayuda/` sin sesión redirige al ingreso; la página de la compilación de Expo muestra «Build artifact · APK · Android internal distribution build», botón «Install» y estado «Succeeded».
- No se ingresó con la cuenta de prueba durante la revisión (no se recorrieron las pantallas autenticadas en vivo).

## 6. Pendientes antes de entregar al grupo auditor

1. **Casos pendientes del Excel:** ejecutar CP-W68 (restaurar un respaldo), CP-A12 (medir el tiempo de calidad), CP-H01 (inspección del soporte) y CP-IA01 (comparar la IA con el especialista) o dejarlos declarados como pendientes.
2. **Desplegar la web v1.6.2 en el VPS** (`git pull && bash deploy/actualizar.sh`). Sin ese despliegue el servidor sigue en v1.6: fallarían CP-W35, CP-W36 (aprobar cuentas de la app sin rol, SC-08) y CP-W49 («Reportar un problema»), y la portada de los manuales diría una versión que no corre.
3. **Medir CP-A12** (tiempo de la validación de calidad, RNF02 ≤ 2 s) con el «Modo prueba» en los celulares del piloto y pasar el caso a Aprobado con el valor medido.
4. Confirmar que **testeador@gmail.com** y **testeador2@gmail.com** están activas y sin contraseña temporal.
5. Actualizar el estado de **SC-02 a SC-09** si el comité ya decidió.
6. Repetir en campo CP-A11 (límite de repeticiones con el lente tapado) y una jornada completa (CP-I01).
7. Observación menor: la pantalla de ingreso de la web todavía dice «las fotos que toma la **mochila** de captura» (`web/templates/web/login.html`, línea 14), mientras el informe y los manuales dicen **soporte**.
8. Si se genera un APK nuevo, cambiar el enlace en `paginas_acceso.py` (`APK_URL`) y `datos_entregable.py`, y volver a generar manuales y Excel.

## 7. Dónde quedó cada archivo

| Repositorio | Archivo | Qué es |
|---|---|---|
| `agricola-riachuelo-platform` | `web/manuales/Manual_de_usuario_Plataforma_Web.pdf`, `Manual_de_usuario_App_Movil.pdf` | Manuales v1.6.2 (los sirve «Ayuda y manuales» después del despliegue) |
| `agricola-riachuelo-platform` | `docs/fuente_documentacion/manuales_v162.py`, `paginas_acceso.py` | Generador de los manuales v1.6.2 (entrada: los PDF v1.6.1 de `630e4c5`) |
| `agricola-riachuelo-platform` | `docs/fuente_documentacion/entregable_integrador.py`, `datos_entregable.py`, `entregable_a_md.py` | Generador del Excel y de su versión Markdown |
| `agricola-riachuelo-platform` | `Claude outputs/ENTREGABLE_INTEGRADOR_SIMDPCVAR.xlsx` | El Excel para el grupo auditor |
| `simdpcvar-documentacion` | este archivo, `02-…/entregable-integrador-casos-de-prueba.md`, `03-manuales/*.md`, `README.md`, `AGENTS.md`, `00-contexto/08-…` | Contexto actualizado (sin contraseñas) |

Nada de esto se confirmó en Git: los cambios quedan en las carpetas de trabajo para revisarlos y hacer commit.

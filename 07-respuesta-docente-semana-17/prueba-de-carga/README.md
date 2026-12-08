# Prueba de carga ligera (PF-10)

`k6_carga.js` simula hasta **20 usuarios a la vez** durante 3 minutos contra páginas públicas del piloto (ingreso y
`/api/v1/health`). No inicia sesión ni crea datos.

1. Hacerla **después de las 14:00 o en domingo** (fuera del horario de campo).
2. En la PC con Docker Desktop abierto, abrir **PowerShell** en esta carpeta y correr:
   `docker run --rm -v "${PWD}:/scripts" grafana/k6 run --summary-export=/scripts/resumen_k6.json /scripts/k6_carga.js`
   (En PowerShell no funciona `< archivo`; por eso el script se monta como carpeta.)
3. Mientras corre, en el VPS: `docker stats --no-stream` (uso de CPU y memoria de los contenedores) y tomar captura.
4. Tomar captura del resumen final de k6 (líneas `http_req_duration`, `http_req_failed` y los umbrales ✓/✗).

**Cómo leerla:** `p(95)` = el 95 % de las respuestas tardó menos que ese valor. Los umbrales son: menos de 1 % de
errores y p(95) < 0,8 s (salud < 0,3 s). Si alguno sale ✗, anotarlo como hallazgo con su causa (el VPS tiene 1 vCPU).

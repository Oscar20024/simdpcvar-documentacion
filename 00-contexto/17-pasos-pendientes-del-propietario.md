# 17 · Pasos pendientes del propietario (cierre antes de la presentación)

Actualizado: 07/12/2026, 21:20 (Lima). Lista **en orden**, con dónde entrar, qué tener listo y qué comando ejecutar.
Cada paso termina en una captura (📸) para el documento de la semana 17 y las diapositivas. Lo que ya está hecho
está en la bitácora; este archivo es solo lo que falta y que **solo el propietario puede hacer** (cuentas, VPS,
celulares). Resumen de estado en [`13-como-continuar-el-trabajo.md`](13-como-continuar-el-trabajo.md) §3.

| # | Paso | Cuándo | Tiempo |
|---|---|---|---|
| 1 | Subir la documentación a GitHub | Hoy | 1 min |
| 1b | Subir el repo web (manual de la app con «Pedir soporte») y desplegar | Hoy | 5 min |
| 2 | APK 0.6.2: instalar en los 3 celulares y capturas | Hoy / mañana | 30 min |
| 3 | **Regla R-10: conectar el VPS con Jira (P-25)** | Hoy | 10 min |
| 4 | Etiquetas de versión en GitHub (PF-03) | Hoy | 2 min |
| 5 | Prueba de carga k6 + `docker stats` (PF-10) | Después de las 14:00 o domingo | 10 min |
| 6 | Prueba del monitor CP-J04 (P-13) | Fuera de horario | 10 min |
| 7 | Prueba de falla en campo | Con los celulares | 15 min |
| 8 | Revisar que R-05 cerró SOP-10 | 10/12 después de las 09:00 | 1 min |

---

## 1. Subir la documentación (PowerShell en la PC)

```powershell
cd C:\Users\lenovo\Videos\simdpcvar-documentacion
git status
git add -A
git commit -m "Cierre: diagramas, mediciones, pendientes del propietario y respuesta semana 17"
git push
```

📸 El final del `git push`.

## 1b. Repo web: manual de la app con «Pedir soporte» (08/12)

Solo cambia el PDF del manual de la app (página 35) y su script; el código no cambia.

```powershell
cd C:\Users\lenovo\Videos\agricola-riachuelo-platform
git add -A
git commit -m "Manual de la app: recuadro Pedir soporte desde la app (0.6.2)"
git push
```

En el VPS: `cd /srv/riachuelo && git pull && bash deploy/actualizar.sh`. Comprobar en la web: Ayuda → Manual de
usuario · App móvil → página 35 con el recuadro «Pedir soporte desde la app» 📸.

## 2. APK 0.6.2 (SC-11)

**Tener listo:** los 3 celulares cargados, con internet, y el controlador **sincronizado** (Ajustes: sin datos pendientes).

1. Cuando termine `npm run build:apk:piloto`, copiar el enlace o el QR que da Expo. 📸
2. En cada celular: abrir el enlace o el QR → descargar → Instalar → **Actualizar** (si pide, permitir «instalar apps
   desconocidas» al navegador). Los tres deben quedar en **0.6.2** (RN-17: misma versión para emparejarse).
3. Capturas desde un celular:
   - Pantalla de ingreso → **«¿Problemas? Soporte»** 📸
   - Iniciar sesión → Ajustes → **Soporte** 📸
   - **Reportar por correo** → Gmail → correo ya redactado 📸 → escribir «[PRUEBA] reporte desde la app» y enviar
     (crea un INC en Jira: avisar a Claude para cerrarlo)
   - **Abrir portal de soporte** → abre el portal de Jira 📸
   - Web → Administración → Celulares → los 3 con app **0.6.2** 📸

## 3. Regla R-10: conectar el VPS con Jira (P-25)

**Qué ya está:** la regla R-10 está creada y **habilitada** en Jira (07/12) y el script de respaldo del VPS ya sabe
llamarla (`avisar_jira` en `deploy/respaldo/comun.sh`). **Qué falta:** solo que el VPS conozca la URL y el secreto
de la regla (2 líneas en `.env.piloto`). No hay que cambiar código ni desplegar: el script lee el archivo cada vez.

### 3.1 En Jira (navegador)

1. Soporte → **Configuración del espacio → Automatización** → abrir **«R-10 Respaldo: resultado desde el VPS…»**.
2. Clic en el bloque **«Webhook entrante»** (el primero).
3. **URL de webhook:** botón de copiar → pegar en un Bloc de notas.
4. **Secreto:** botón **↻** (regenerar) → copiar → pegar en el mismo Bloc de notas. *Solo se ve esta vez.*
5. **Save** (arriba a la derecha).
6. No guardar ese Bloc de notas en ninguna carpeta del proyecto ni subirlo a git.

### 3.2 En el VPS (como root)

```bash
nano /srv/riachuelo/deploy/.env.piloto
```

Al final del archivo, pegar (sin comillas ni espacios):

```
RESPALDO_JIRA_WEBHOOK_URL=https://api-private.atlassian.com/automation/webhooks/...
RESPALDO_JIRA_WEBHOOK_TOKEN=el_secreto_copiado
```

Guardar: **Ctrl+O**, **Enter**, **Ctrl+X**. Comprobar sin mostrar los valores (debe decir **2**):

```bash
grep -c '^RESPALDO_JIRA_WEBHOOK_' /srv/riachuelo/deploy/.env.piloto
```

### 3.3 Probar la conexión

```bash
cd /srv/riachuelo && bash -c 'source deploy/respaldo/comun.sh; avisar_jira respaldo_ok prueba "[PRUEBA] conexion VPS-Jira"; echo "Jira: $JIRA_ESTADO"'
```

Debe decir **`Jira: enviado`** 📸. Jira responde «enviado» aunque el secreto esté mal (AUTO-1720), así que la prueba
real es: R-10 → **⋯ → Registro de auditoría** → una ejecución de hace un momento **sin acciones** (con `respaldo_ok` la
condición no se cumple) 📸. Si dice error de autenticación, el secreto quedó mal copiado: repetir 3.1 y 3.2.

### 3.4 Prueba de falla (para la presentación)

```bash
cd /srv/riachuelo && bash -c 'source deploy/respaldo/comun.sh; avisar_jira respaldo_fallido prueba "[PRUEBA] falla simulada del respaldo"; echo "Jira: $JIRA_ESTADO"'
```

Debe aparecer en la cola de Soporte un **INC** «Respaldo semanal falló (SLA-09): prueba» con prioridad **High**,
componente «Respaldo de la base de datos» y etiqueta `respaldo` 📸. Avisar a Claude para resolverlo y cerrarlo.

**Cierra:** P-25 y la evidencia de «falla del respaldo → incidente automático» (SLA-09, punto 8 del docente).

## 4. Etiquetas de versión en GitHub (PF-03)

```powershell
cd C:\Users\lenovo\Videos\agricola-riachuelo-platform
git tag -a v1.6.2 630e4c5 -m "v1.6.2: Reportar un problema"
git tag -a v1.6.2-op1 9d59621 -m "Respaldo semanal y logs (operación 05/12)"
git tag -a v1.6.3 e71122e -m "v1.6.3: /soporte/ y código de soporte (SC-11)"
git push origin --tags
cd C:\Users\lenovo\Documents\riachuelo-mobile
git log --oneline -5
git tag -a app-0.6.1 7a95da6 -m "App 0.6.1: límite de repeticiones"
git tag -a app-0.6.2 c50f4af -m "App 0.6.2: pantalla Soporte (SC-11)"
git push origin --tags
```

📸 GitHub → repositorio → **Tags** (o «Releases»).

## 5. Prueba de carga k6 (PF-10)

**Tener listo:** Docker Desktop abierto (ballena en verde) y una sesión del VPS abierta. **Fuera del horario de
campo** (después de las 14:00 o domingo).

```powershell
cd C:\Users\lenovo\Videos\simdpcvar-documentacion\07-respuesta-docente-semana-17\prueba-de-carga
docker run --rm -v "${PWD}:/scripts" grafana/k6 run --summary-export=/scripts/resumen_k6.json /scripts/k6_carga.js
```

Mientras corre (minuto 1 a 3), en el VPS: `docker stats --no-stream` 📸. Al terminar: 📸 del resumen de k6
(`http_req_duration`, `http_req_failed` y los umbrales ✓/✗). Queda `resumen_k6.json` en la carpeta.

## 6. Prueba del monitor CP-J04 (P-13)

Con la cola «P1 y P2 sin resolver» vacía, enviar desde la cuenta del monitor un correo a la dirección `monitor@` del
portal con asunto «[PRUEBA] Monitor is DOWN: Riachuelo» y, 2 minutos después, «[PRUEBA] Monitor is UP: Riachuelo».
Debe crear un INC P1 y cerrarlo solo 📸.

## 7. Prueba de falla en campo

Con una sesión de monitoreo en curso: apagar (o cerrar la app en) una cámara a mitad de una pasada → el controlador
la marca «sin conexión» y permite pausar → volver a encenderla y continuar 📸 de cada pantalla. Demuestra el punto 10
del docente (qué pasa si falla un celular).

## 8. Revisar que R-05 cerró SOP-10

El 10/12 después de las 09:00: Jira → SOP-10 debe estar **Cerrada** 📸.

---

## Pendientes administrativos (sin urgencia para la presentación)

P-08 exportar JSON de las reglas y confirmar pago por uso desactivado · P-15 y P-19 Word del informe · P-17 casos de
prueba de auditoría (CP-A12, CP-H01, CP-IA01; CP-W68 al Excel) · acta del comité para SC-02…SC-11 · P-20 red de
Supabase y UFW · P-21 aviso del respaldo por Telegram · copia cifrada en Google Drive.

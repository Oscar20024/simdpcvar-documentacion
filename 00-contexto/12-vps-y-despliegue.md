# VPS, Docker, Traefik y despliegue (detalle completo)

Estado al **04/12/2026**. Une lo que dicen el repositorio de la web (`deploy/`, `Dockerfile`, `docs/CONTEXTO_WEB.md` §5–§6 y §10–§11) y la auditoría de solo lectura del VPS hecha por el propietario (inventario del 01/11/2026, actualizado al 25/11/2026). Cada dato dice de dónde sale; lo que no se pudo comprobar está marcado como **sin verificar**.

> **Regla de oro: el VPS es compartido.** En la misma máquina corren otros sistemas personales del propietario que **no tienen relación con Riachuelo** (sección 4). Todo lo que se haga en el VPS debe limitarse a `/srv/riachuelo` y a los contenedores `riachuelo-*`. No se reinicia, recrea, actualiza ni reconfigura nada más, Traefik incluido.

Datos que **nunca** van en este repositorio (es público): la IP del VPS, el nombre del host, usuarios y llaves SSH, contraseñas, el contenido de `.env.piloto` y `.env`, tokens, `DATABASE_URL`, `CLOUDINARY_URL` y el token del bot de Telegram.

## 1. La máquina

| Elemento | Valor | Fuente / fecha |
|---|---|---|
| Proveedor y plan | Hostinger VPS **KVM 1**, con Docker Manager en el panel | Auditoría, 08/2026 |
| Sistema | Ubuntu 24.04 LTS, x86_64; kernel 6.8.0-147 (actualizado y reiniciado el 23/10/2026) | Auditoría, 01/11/2026 |
| CPU | **1 vCPU** (es el recurso más escaso) | Auditoría |
| RAM | 3,8 GiB (≈ 2,3 GiB libres el 01/11) + **2 GiB de swap** | Auditoría |
| Disco `/` | 48 GB, **50 % usado** (era 25 % en agosto) | Auditoría, 01/11/2026 |
| Firewall | **UFW desactivado.** La protección depende del firewall del panel de Hostinger (**sin verificar**) | Auditoría |
| Puertos abiertos a internet | 22 (SSH), 80 y 443 (Traefik). Además un puerto de otro sistema publicado sin necesidad (sección 4) | Auditoría |
| Actualizaciones | 45 paquetes pendientes, ninguno de seguridad (01/11) | Auditoría |
| Zona horaria | El sistema muestra UTC. La operación del piloto se piensa en hora de Lima (UTC−5) | Auditoría |
| Escáner | `monarx-agent` de Hostinger (solo local) | Auditoría |

## 2. Acceso

- **Quién:** el propietario (Oscar). Entra como `root` por SSH con llave desde su PC (alias `vpsroot` en su `~/.ssh/config`) o por la **consola web** del panel de Hostinger.
- **Usuario de auditoría** `claude-audit` (UID 1500, alias `mivps`): solo lectura, con `sudo` limitado a `docker ps`, `docker logs`, `docker compose ls`, `systemctl status`, `ss -tulpn`, `df -h` y `free -h`. **No puede leer `/srv/riachuelo`** ni ejecutar `docker stats` o `docker network inspect`.
- `scp root@<IP>` sin el alias falla con `Permission denied (publickey)`: hay que usar el alias, que indica la llave.
- **Una IA nunca pide, escribe ni recibe la contraseña de root, llaves o secretos.** Prepara los comandos, el propietario los ejecuta y pega la salida (sin secretos).

## 3. Dominio, DNS y HTTPS

| Elemento | Valor |
|---|---|
| Dominio | `agricolariachuelo.org`, comprado en Hostinger; servidores de nombres de Hostinger (`*.dns-parking.com`) |
| Subdominio | `monitoreo.agricolariachuelo.org` → registro **A** `monitoreo` a la IP del VPS, TTL 300. Lo creó el soporte de Hostinger porque el editor DNS mostraba «Order not found» |
| Proxy | **Traefik v3.7.9** (contenedor `traefik-mzks-traefik-1`, imagen `traefik:latest`), en **red host**, puertos 80/443, `docker.sock` montado en solo lectura, `exposedbydefault=false`, dashboard desactivado. Lo instaló la plantilla de otro sistema (OpenClaw); **Riachuelo no lo administra** |
| Entrypoints | `web` (:80, redirige a https) y `websecure` (:443) |
| Certificados | Let's Encrypt por HTTP-01, resolvedor `letsencrypt`, guardados en el volumen `traefik-letsencrypt`. El de `monitoreo` vencía el 03/01/2027 (01/11/2026); Traefik lo renueva solo |
| Rutas de Riachuelo | Router `riachuelo` (Host del dominio, `websecure`, TLS) → `riachuelo-web-1:8000` por la red `riachuelo-proxy`; router `riachuelo-http` (:80) con redirección permanente a https; middleware que vacía la cabecera `Server` (v1.6) |
| Otras rutas | La de OpenClaw responde 502 (no es asunto de Riachuelo). Cualquier otro Host → 404 |

Incidente conocido: el 05/10/2026 falló la emisión del certificado (el DNS aún no existía, NXDOMAIN) y se resolvió en 26 min con `docker compose up -d --force-recreate web`.

## 4. Qué más corre en el VPS (no tocar)

| Sistema (ajeno a Riachuelo) | Contenedores / unidades | Lo que hay que saber |
|---|---|---|
| Traefik | `traefik-mzks-traefik-1` (Compose en `/docker/traefik-mzks`) | Sirve también a Riachuelo. Si se recrea o actualiza, todas las webs del VPS se caen un momento. **No modificar** |
| OpenClaw (asistente personal) | `openclaw-wr93-openclaw-1` (Compose en `/docker/openclaw-wr93`) | Publica el puerto 3000 en todas las interfaces (hallazgo de seguridad pendiente del propietario). **No reiniciar ni recrear**: al arrancar reescribe su configuración y puede cambiar de puerto |
| API de memoria personal | `memory-api` (Compose en `/docker/memory-api`) | Solo red interna; tope 384 MiB y 0,75 CPU |
| Otro sistema personal con tareas programadas | `apuestas-api` (Compose en `/docker/apuestas-sistema`, solo en `127.0.0.1:8010`) y 6 timers `apuestas-*` de systemd | Tope 768 MB y 0,5 CPU. Su trabajo más pesado corre los **lunes a las 07:00 (Lima)** |

Consecuencias para Riachuelo:

- **CPU compartida.** Los topes de Riachuelo suman 1,5 CPU (web 0,8 + worker 0,7) en una máquina de 1 vCPU, y OpenClaw no tiene tope. Evitar construir la imagen (`actualizar.sh`) o reencolar muchas fotos a la IA los lunes entre 07:00 y 08:00 (Lima).
- **RAM justa.** Topes declarados: Riachuelo 1,9 GB (700 MB + 1,2 GB), memoria 384 MiB, el otro sistema 768 MB; OpenClaw sin tope. Si el worker carga un modelo más grande, vigilar `docker stats` (como root).
- **Mismo UID.** Los procesos de Riachuelo (usuario `riachuelo`) y los de `apuestas-api` usan el **UID 10001**. Nunca matar procesos por UID (`pkill -u`): el 01/11/2026 un `pkill` por UID tumbó otros contenedores.
- **Limpieza de Docker.** `actualizar.sh` ejecuta `docker image prune -f` (solo imágenes colgantes). No usar `docker system prune -a`, `docker volume prune` ni `docker network prune`: borrarían recursos de los otros sistemas (por ejemplo el volumen de certificados de Traefik).

## 5. Cómo está desplegado Riachuelo

| Elemento | Valor |
|---|---|
| Carpeta | `/srv/riachuelo` (permisos 700). Es un **clon de git** del repo `OskitarBB/agricola-riachuelo-platform`, rama **`prueba2`** (al principio se instaló desde un `.tar.gz`; `deploy/LEEME.md` aún describe ese método antiguo) |
| Compose | `/srv/riachuelo/deploy/docker-compose.yml`, proyecto **`riachuelo`** |
| Imagen | `riachuelo-plataforma:latest`, construida en el VPS desde el `Dockerfile` (base `python:3.12-slim-bookworm`, usuario `riachuelo` UID/GID 10001, `requirements.txt` + `requirements-ia.txt` con onnxruntime y NumPy, `collectstatic` en la construcción). Una sola imagen para los dos servicios |
| Contenedor `riachuelo-web-1` | `migrate --noinput` y luego `gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 2 --threads 4 --timeout 60 --graceful-timeout 20 --forwarded-allow-ips=*`. Web, API `/api/v1`, admin `/gestion/` y estáticos (WhiteNoise). Tope **700 MB / 0,8 CPU**. Healthcheck cada 30 s a `/api/v1/health` (3 reintentos, 90 s de gracia). Redes `riachuelo-proxy` (Traefik) y `interna` |
| Contenedor `riachuelo-worker-1` | `python manage.py worker_ia`. Análisis de IA, apertura de casos, avisos de Telegram y vaciado de la papelera. **No atiende HTTP.** Tope **1,2 GB / 0,7 CPU**. Espera a que `web` esté *healthy* (migraciones aplicadas). Solo red `interna`. `stop_grace_period` 30 s |
| Endurecimiento (ambos) | `read_only: true` (sistema de archivos de solo lectura), `/tmp` en memoria de 64 MB, `cap_drop: ALL`, `no-new-privileges`, `restart: unless-stopped`, logs json de 10 MB × 3 |
| Volumen | `./modelos` → `/app/modelos` en **solo lectura** (el `.onnx` del modelo de IA; no está en git) |
| Redes | `riachuelo-proxy` (externa, la crea `instalar.sh` porque Traefik está en modo host) y `riachuelo_interna` |
| Variables | `deploy/.env.piloto` (secretos, permisos 600, `env_file`) y `deploy/.env` (sin secretos: `DOMINIO`, `TRAEFIK_NETWORK`, `TRAEFIK_ENTRY_HTTPS`, `TRAEFIK_ENTRY_HTTP`, `TRAEFIK_CERTRESOLVER`; lo genera `instalar.sh`). Ninguno está en git |

### 5.1 Variables de `.env.piloto` (solo nombres y valores no secretos)

| Variable | Valor en piloto | Para qué |
|---|---|---|
| `APP_ENV` | `piloto` | Exige HTTPS, PostgreSQL y Cloudinary; prohíbe la demostración |
| `DJANGO_DEBUG` | `false` | — |
| `DJANGO_SECRET_KEY` | (secreto, la generó `instalar.sh`) | Firma de sesiones y tokens. Cambiarla cierra todas las sesiones |
| `ALLOWED_HOSTS` · `CSRF_TRUSTED_ORIGINS` · `PUBLIC_BASE_URL` | el dominio (`https://monitoreo.agricolariachuelo.org`) | `PUBLIC_BASE_URL` arma los enlaces de los avisos de Telegram |
| `SOPORTE_URL` | URL del portal de Jira | Botón «Reportar un problema» (v1.6.2). Vacío = sin enlace |
| `DATABASE_URL` · `DB_SSLMODE` · `DB_LIMITE_MB` | (secreto) · `require` · `500` | Supabase del piloto por el Session pooler (ver `11-base-de-datos-supabase.md`) |
| `CLOUDINARY_URL` · `CLOUDINARY_ENV_PREFIX` | (secreto) · `piloto` | Fotos privadas. El prefijo separa carpetas de dev y piloto |
| `API_SUBIDA_MULTIPART` | `true` | Compatibilidad con la subida v1 de la app; pasar a `false` cuando solo se use el ticket v2.0 |
| `IA_DETECTOR` · `MODEL_PATH` | `onnx` · `modelos/modelo.onnx` | Sin el archivo, las fotos quedan en cola y se analizan solas cuando llegue |
| `TELEGRAM_BOT_TOKEN` · `TELEGRAM_CON_FOTO` | (secreto) · `true` | Sin token los avisos solo se escriben en el log del worker |
| `PAPELERA_DIAS` | `30` | Días en la papelera antes del borrado definitivo |
| `LOG_LEVEL` · `LOG_REQUESTS` · `LOG_SLOW_MS` · `LOG_COLOR` | `INFO` · `true` · `1500` · `0` | Consola: una línea por petición con su `traceId`; aviso si pasa de 1,5 s |

Otras variables con valor por defecto en `config/settings.py` (no hace falta ponerlas): `DB_CONN_MAX_AGE` 60, `SESSION_COOKIE_AGE` 8 h, `SECURE_HSTS_SECONDS` 1 año, `CLOUDINARY_MAX_UPLOAD_BYTES` 10 MB, `TELEGRAM_FOTO_ANCHO` 1600, `TELEGRAM_TIMEOUT` 20, `IA_DESCARGA_TIMEOUT` 60, `SEGMENTOS_POR_HILERA` 10, `DISTANCIA_ENTRE_PLANTAS_M` 1,5, `WEB_BANDEJA_POLL_SECONDS` 15, `WEB_ACTIVIDAD_POLL_SECONDS` 20.

## 6. Cómo llega un cambio a producción

Dirección única: **PC → GitHub (`prueba2`) → VPS.** Nunca se edita código en el VPS; allí solo se editan `deploy/.env.piloto` y `deploy/modelos/`.

1. **En la PC** (carpeta `C:\Users\lenovo\Videos\agricola-riachuelo-platform`, rama `prueba2`):
   `python manage.py check` · `python manage.py makemigrations --check --dry-run` · `python manage.py test` (309 pruebas en v1.6.2) · entrada nueva en `docs/REPORTE_AVANCE.md` (W-24).
2. `git pull` → `git add -A` → `git commit -m "…"` → `git push`.
3. **En el VPS** (como root): `cd /srv/riachuelo && git pull && bash deploy/actualizar.sh`.
4. `actualizar.sh` reconstruye la imagen, reinicia `web` y `worker`, aplica migraciones al arrancar, espera hasta 200 s a que `web` esté *healthy* (si no, muestra 60 líneas del log y termina con error), borra imágenes colgantes y ejecuta `manage.py diagnostico`. Tarda 1–2 minutos; la web puede no responder unos segundos.
5. **Verificar:** abrir la web y entrar; `cd /srv/riachuelo/deploy && docker compose ps` (ambos *Up*, `web` *healthy*); `curl -s https://monitoreo.agricolariachuelo.org/api/v1/health` → `{"status":"UP"}`; para v1.6.2, que el pie de página tenga «Reportar un problema».

El mismo `actualizar.sh` se usa tras editar `.env.piloto` o copiar un modelo nuevo.

**Estado al 04/12/2026:** GitHub tiene la v1.6.2 (`630e4c5`). **No está confirmado que el VPS la tenga** (si no se ejecutó el paso 3, corre la v1.6). Comprobarlo es lo primero antes de la auditoría entre grupos (CP-W35, CP-W36, CP-W49).

## 7. Operación diaria (desde `cd /srv/riachuelo/deploy`)

| Para | Comando |
|---|---|
| Estado | `docker compose ps` |
| Consola en vivo | `docker compose logs -f --tail 50 web worker` (Ctrl+C para salir) |
| Diagnóstico completo | `docker compose exec web python manage.py diagnostico` (con `--red` incluye pruebas de red) |
| Probar solo la base | `docker compose exec web python manage.py comprobar_bd` |
| Reiniciar solo el worker | `docker compose restart worker` |
| Limpieza técnica semanal | `docker compose exec web python manage.py mantenimiento` |
| Telegram | `docker compose exec web python manage.py telegram` (comprueba el bot, lista chats, envía prueba) |
| Fijar umbrales de triage | `docker compose exec web python manage.py aplicar_triage` |
| Crear un administrador | `docker compose exec web python manage.py createsuperuser` |
| Recursos | `docker stats --no-stream` (como root) |

**Respaldo:** `docker compose exec web python manage.py respaldo` **no funciona dentro del contenedor** (la imagen no trae `pg_dump` y el sistema de archivos es de solo lectura). Ver la sección 8 de `11-base-de-datos-supabase.md` para hacerlo bien.

## 8. Modelo de IA en el VPS

1. Copiar el `.onnx` desde la PC: `scp modelo.onnx vpsroot:/srv/riachuelo/deploy/modelos/` (no va a git).
2. En `https://monitoreo.agricolariachuelo.org/gestion/` → Modelos de IA: nueva configuración con `version` única, `weights_uri` = `modelos/modelo.onnx`, clases en el orden del entrenamiento, `imgsz` del export, umbrales y `tiling` (por ejemplo `{"tile": 1280, "overlap": 0.2}`), marcada **activa** (solo puede haber una).
3. `bash /srv/riachuelo/deploy/actualizar.sh`. El log del worker debe decir «Detector «onnx» listo con el modelo …». Las fotos en cola se analizan solas.
4. Para cambiar de modelo: otro archivo, otra configuración con otra versión, marcarla activa y `actualizar.sh`.

Hoy está activo el modelo **2026.10-v2** (provisional) con el triage de `07-inteligencia-artificial-yolo.md`.

## 9. Problemas ya vistos y su solución

| Síntoma | Causa | Solución |
|---|---|---|
| `collectstatic` falla al construir | `leaflet.js` vendorizado apuntaba a un `sourceMappingURL` inexistente | Se quitó la línea (ya corregido) |
| `instalar.sh` no encontraba la red de Traefik | Traefik está en modo host | Ahora crea la red `riachuelo-proxy` (ya corregido) |
| Error de Cloudinary al arrancar | Se pegó el texto de ejemplo del panel en `CLOUDINARY_URL` | Poner `cloudinary://<api_key>:<api_secret>@<cloud_name>` con valores reales |
| Certificado HTTPS no se emite (NXDOMAIN) | El DNS aún no apuntaba al VPS | Con el registro A activo: `docker compose up -d --force-recreate web` |
| `web` no pasa a *healthy* | Migración fallida, `DATABASE_URL` mal formada (símbolos en la contraseña, puerto 6543, comillas) o Supabase pausado | `docker compose logs --tail 60 web`; `comprobar_bd`; reanudar el proyecto en Supabase si está pausado |
| `/api/v1/health` responde 503 | No hay conexión a la base | Igual que arriba. UptimeRobot abrirá un INC P1 en Jira y lo cerrará solo cuando vuelva |
| Las fotos no se analizan | Falta `modelos/modelo.onnx`, no hay configuración activa o el worker está detenido | `docker compose logs worker`; pantalla «Estado de la IA» de la web; reencolar los errores desde allí |
| Los avisos no llegan a Telegram | Falta el token, el destinatario no tiene chat o no aceptó, o error del bot | Pantalla «Avisos» (columna Error); `manage.py telegram` |
| `git pull` en el VPS se queja de cambios locales | Alguien editó código en el VPS | `git status`; no se edita código allí. Los `.env` no están en git |

## 10. Riesgos y pendientes del VPS

| Riesgo / pendiente | Responsable | Estado |
|---|---|---|
| UFW desactivado; confirmar qué filtra el firewall del panel | Propietario | Pendiente |
| Imágenes sin versión fija (`latest`) en Traefik, OpenClaw y Riachuelo; Traefik con parches atrasados | Propietario | Pendiente. Actualizar Traefik afecta a todos los sistemas: hacerlo en una ventana planificada |
| Sin respaldos automáticos de la base ni de `/srv/riachuelo/deploy/.env.piloto` | Equipo | **Instalado el 05/12** (`deploy/respaldo/`, ver §12) y restauración probada (SLA-09, CP-W68). Primera copia fuera del VPS hecha el 05/12 (PC del propietario, sha256 verificado; ver §12); falta automatizarla. El `.env.piloto` no entra en el respaldo: guardar una copia en un gestor de contraseñas, nunca en git |
| Restringir la red de Supabase a la IP del VPS | Equipo | Pendiente |
| Monitoreo solo de `/api/v1/health` (no detecta worker caído ni avisos que no salen) | Equipo | Pendiente (SC-10 propuesta, ver `06-…`) |
| 45 paquetes de Ubuntu pendientes | Propietario | Ventana de mantenimiento con respaldo previo |
| Confirmar que el VPS corre la v1.6.2 | Equipo | **Hecho (05/12):** la web en producción muestra «Reportar un problema» |

## 11. Qué no hacer en el VPS

1. No tocar nada fuera de `/srv/riachuelo` ni contenedores que no empiecen por `riachuelo-`.
2. No reiniciar, recrear ni actualizar Traefik ni OpenClaw. No editar etiquetas de otros contenedores.
3. No `docker system prune -a`, `docker volume prune`, `docker network prune` ni `pkill -u <UID>`.
4. No editar código en el VPS; tampoco `git reset --hard` sin revisar `git status`.
5. No ejecutar `sembrar_demo`, `flush`, `desinstalar.sh` ni `docker compose down -v` en el piloto. `desinstalar.sh` borra `/srv/riachuelo` entero (solo al terminar el proyecto).
6. No publicar puertos nuevos ni cambiar el router de Traefik sin revisar `docker-compose.yml`.
7. No copiar `.env.piloto` al chat, a capturas ni a git. Si un secreto se filtra: rotarlo en su servicio, actualizar `.env.piloto` y `actualizar.sh`.
8. No hacer cambios pesados los lunes 07:00–08:00 (Lima) por la CPU compartida.

## 12. Respaldo semanal y logs exportados (nuevo, 05/12/2026)

Todo está en el repo web, carpeta `deploy/respaldo/` (guía completa: `deploy/respaldo/LEEME.md`). **Estado: escrito, revisado (88/100, sin bloqueantes, correcciones aplicadas), probado en seco con PostgreSQL real, subido a GitHub (`59094b9` y la corrección `9d59621`, rama `prueba2`) e **instalado en el VPS el 05/12/2026 a las 04:38 Lima**.**

Resultado de la instalación: primer respaldo `riachuelo_2026-12-05_0438.dump` (399 KB, 41 tablas, PostgreSQL 17.11, 8 s); restauración aislada 41/41 tablas, trigger presente, 0 errores, 22 s (**CP-W68 aprobado**). Hallazgos: (1) `--since 7d` no es válido en Docker → corregido a `168h` (`9d59621`); (2) `/srv/riachuelo/datasets/` (16 KB, sin seguimiento) entra en el contexto de build porque `.dockerignore` no lo excluye: si se exportan fotos grandes allí, agregarlo a `.dockerignore` antes de `actualizar.sh`; (3) el timer `m2099-mantenimiento` de otro sistema corre el primer domingo del mes a las 08:30 UTC, igual que el respaldo: no se pisan (solo borra sus imágenes, colgantes y caché de build vieja).

**Copia a la PC (P-09, procedimiento usado el 05/12/2026).** La llave `vps_root` de la PC tiene frase de acceso; si no se tiene a mano, se usa el usuario de solo lectura (`mivps`) con una copia temporal:

```bash
# 1. En el VPS, como root (AAAA-MM-DD_HHMM = el último de respaldo.log)
install -m 600 -o claude-audit -g claude-audit /srv/riachuelo/respaldos/AAAA/riachuelo_AAAA-MM-DD_HHMM.dump* /home/claude-audit/
```
```powershell
# 2. En la PC (PowerShell): carpeta privada fuera de los repositorios y de OneDrive
cd $env:USERPROFILE\Respaldos-Riachuelo
scp "mivps:riachuelo_AAAA-MM-DD_HHMM.dump*" .
(Get-FileHash .\riachuelo_AAAA-MM-DD_HHMM.dump -Algorithm SHA256).Hash.ToLower()   # debe coincidir con el .sha256
```
```bash
# 3. En el VPS, como root: borrar la copia temporal (tiene datos personales)
rm -f /home/claude-audit/riachuelo_AAAA-MM-DD_HHMM.dump /home/claude-audit/riachuelo_AAAA-MM-DD_HHMM.dump.sha256
```

Con la frase de `vps_root` basta un paso: `scp "vpsroot:/srv/riachuelo/respaldos/AAAA/riachuelo_AAAA-MM-DD_HHMM.dump*" .` (un solo `scp` con `*` para que la pida una vez). Automatizarlo (rclone cifrado a Google Drive, `RESPALDO_RCLONE_DESTINO`) queda como mejora.

| Pieza | Qué hace | Dónde deja las cosas |
|---|---|---|
| `riachuelo-respaldo.timer` / `.service` | systemd, **domingo 08:30 UTC = 03:30 Lima** (`Persistent=true`, `Nice=10`, `IOSchedulingClass=idle`, `TimeoutStartSec=70min`). Lejos del trabajo pesado ajeno del lunes 07:00 | `/etc/systemd/system/riachuelo-respaldo.*` (únicos archivos fuera de `/srv/riachuelo`, con prefijo `riachuelo-`) |
| `respaldar.sh` | `pg_dump` en contenedor efímero `postgres:17-alpine` (`--rm --init`, 0,5 CPU, 512 MB); credenciales en archivo temporal 600 (nunca en `ps`); valida; sha256; retención; copia opcional con rclone; avisos Telegram y Jira; `flock` | `/srv/riachuelo/respaldos/AAAA/*.dump` (600), `respaldo.log`, `ultimo_estado.json` |
| `probar_restauracion.sh` | Restaura el último dump en un PostgreSQL **sin red** y lo elimina; cuenta tablas, filas clave y el trigger de auditoría (CP-W68) | `respaldos/pruebas_restauracion.log` |
| `exportar_logs.sh` | Guarda `docker compose logs --since 7d --timestamps web worker` comprimido; lo llaman el respaldo («semanal») y **`actualizar.sh` antes de recrear los contenedores** («despliegue»), porque al recrearlos Docker borra los logs | `/srv/riachuelo/logs/AAAA-MM-DD_HHMM_<motivo>.log.gz` (12 semanas) |
| `instalar_respaldo.sh [--desinstalar]` | Instala o quita solo las dos unidades | — |
| `restaurar_en_produccion.md` | Emergencia: restaurar en un proyecto Supabase nuevo y cambiar `DATABASE_URL` (≤ 4 h) | — |

Instalación (propietario, como root, después del commit y push desde la PC):

```bash
cd /srv/riachuelo && git pull
docker pull postgres:17-alpine                       # una vez (≈ 300 MB), para no depender de internet a las 03:30
bash deploy/respaldo/instalar_respaldo.sh            # instala y activa el timer
systemctl start riachuelo-respaldo.service           # primer respaldo ahora (no esperar al domingo)
journalctl -u riachuelo-respaldo -n 50 --no-pager    # debe terminar en «Listo»
bash deploy/respaldo/probar_restauracion.sh          # evidencia CP-W68
```

Variables opcionales en `deploy/.env.piloto` (no hace falta `actualizar.sh`: el respaldo las lee cada vez): `RESPALDO_TELEGRAM_CHAT_ID`, `RESPALDO_RCLONE_DESTINO` (copia fuera del VPS, muy recomendable), `RESPALDO_JIRA_WEBHOOK_URL` y `RESPALDO_JIRA_WEBHOOK_TOKEN` (regla R-10 de `14-…` §5.3). **Nunca `git clean -x` en `/srv/riachuelo`**: los respaldos y logs viven dentro del clon (ignorados por git). `desinstalar.sh` ahora quita el timer y advierte que borra los respaldos.


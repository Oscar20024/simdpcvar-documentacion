# Comandos del VPS para la exposición

Actualizado: 10/12/2026. Copia de trabajo del documento «Comandos del VPS para la exposición» en Claude.

## Cómo usar esta hoja

Copia cada bloque gris tal cual, pégalo en la terminal del VPS y pulsa Enter. Debajo de cada bloque está lo que vas a ver y una frase para decirle al profesor. Ningún comando de esta hoja borra ni cambia datos.

Orden sugerido: 1) entrar al VPS; 2) el sistema está funcionando; 3) los logs; 4) el respaldo del domingo está listo; 5) respaldo en vivo (solo si lo pide el profesor); 6) prueba de restauración (solo si lo pide); 7) las carpetas del proyecto; 8) cómo se actualiza desde GitHub.

La hora del servidor está en UTC: a la hora de Lima súmale 5 horas (03:30 Lima = 08:30 en el servidor).

## 1. Entrar al VPS

```bash
ssh vpsroot
```

Si no tienes la PC a mano, entra por la consola web del panel de Hostinger. Ya dentro:

```bash
cd /srv/riachuelo/deploy
```

**Qué decir:** «Estamos dentro del servidor donde corre el sistema, en la carpeta del proyecto».

## 2. El sistema está funcionando

```bash
curl -s https://monitoreo.agricolariachuelo.org/api/v1/health; echo
docker compose ps
docker stats --no-stream riachuelo-web-1 riachuelo-worker-1
```

**Vas a ver:** `{"status":"UP", …}`, los contenedores web y worker en Up (la web *healthy*) y la CPU y memoria de cada uno.

```bash
docker compose exec web python manage.py diagnostico
```

**Vas a ver:** una lista de controles en verde que termina con 0 errores.

**Qué decir:** «El servidor responde, la web y la IA están encendidas y el diagnóstico revisa base, fotos, IA y avisos: todo correcto».

## 3. Los logs

Desde `/srv/riachuelo/deploy`.

```bash
# En vivo (navega la web en otra ventana). Salir: Ctrl + C
docker compose logs -f --tail 20 web worker

# Última hora
docker compose logs --no-color --timestamps --since 1h web | tail -n 20

# Solo errores o páginas lentas del último día
docker compose logs --no-color --since 24h web worker | grep -iE "error|lenta" | tail -n 20

# Buscar un código de soporte (reemplaza CODIGO)
docker compose logs --no-color --timestamps web worker | grep CODIGO

# Logs guardados de semanas anteriores (12 semanas, comprimidos)
ls -la /srv/riachuelo/logs/
zgrep CODIGO /srv/riachuelo/logs/*.log.gz
```

**Qué decir:** «Cada llamada queda anotada con su código. Si un usuario reporta un error con ese código, lo encontramos aquí en segundos».

## 4. El respaldo del domingo está listo

Ejecútalo antes de la clase para confirmar que dice OK, y otra vez en la demostración.

```bash
tail -n 3 /srv/riachuelo/respaldos/respaldo.log
cat /srv/riachuelo/respaldos/ultimo_estado.json; echo
ls -la /srv/riachuelo/respaldos/2026/
systemctl list-timers riachuelo-respaldo.timer
df -h /
```

**Vas a ver:** una línea `| OK |` con el archivo (unos 400 KB), 41 tablas y los segundos que tardó; los archivos `.dump` y `.sha256`; el próximo respaldo (domingo 08:30 UTC = 03:30 Lima); el disco de 48 GB con la mitad libre.

**Qué decir:** «Cada domingo de madrugada el servidor copia la base completa solo. Pesa menos de medio megabyte y los respaldos viejos se borran solos: se guardan como máximo 11».

## 5. Respaldo en vivo

Seguro: corre aparte, solo lee la base, no reinicia la web y tarda segundos. Si quedan menos de 500 MB libres, no se ejecuta.

```bash
systemctl start riachuelo-respaldo.service
journalctl -u riachuelo-respaldo -n 30 --no-pager
tail -n 1 /srv/riachuelo/respaldos/respaldo.log
ls -la /srv/riachuelo/respaldos/2026/
```

**Vas a ver:** los pasos del respaldo y al final «Listo en …s»; un archivo nuevo con la hora de hoy.

**Qué decir:** «Acabamos de sacar una copia completa de la base en segundos, sin detener el sistema. El programa la valida antes de darla por buena».

## 6. Probar que el respaldo se puede recuperar

Carga el último respaldo en una base de prueba aparte y la borra al terminar. No toca la base real. Hazlo después del paso 5, no a la vez. Tarda unos 30 segundos.

```bash
bash /srv/riachuelo/deploy/respaldo/probar_restauracion.sh
tail -n 12 /srv/riachuelo/respaldos/pruebas_restauracion.log
```

**Vas a ver:** 41 de 41 tablas, las filas de las tablas principales, 0 errores y el tiempo total.

**Qué decir:** «No basta con copiar: hay que poder recuperar. El respaldo vuelve completo y sin errores, muy por debajo de la meta de 4 horas».

## 7. Las carpetas del proyecto

```bash
cd /srv/riachuelo
ls
ls deploy
ls deploy/respaldo
du -sh respaldos logs
```

| Carpeta | Qué guarda |
| --- | --- |
| `/srv/riachuelo` | El sistema completo: una copia del repositorio de GitHub |
| `deploy` | Cómo se ejecuta en el servidor: `docker-compose.yml`, `actualizar.sh` y las claves (no se muestran) |
| `deploy/respaldo` | Los programas del respaldo y de la prueba de restauración |
| `respaldos` | Las copias de la base, por año, y su registro |
| `logs` | Los logs de cada semana, comprimidos |

No abras `deploy/.env.piloto`: tiene las contraseñas.

## 8. Cómo se actualiza desde GitHub

Camino único: **PC → GitHub → servidor**. En el servidor no se escribe código.

```bash
cd /srv/riachuelo
git remote -v
git branch --show-current
git log --oneline -5
git status --short
```

**Vas a ver:** el repositorio de GitHub, la rama `prueba2` (RiachueloWeb en la presentación), los últimos 5 cambios y nada en el último comando (no hay cambios hechos a mano).

Si `git remote -v` empieza con `git@github.com`, mostrar que la llave del servidor entra a GitHub (con `https://` no usa llave):

```bash
ssh -T git@github.com
```

**Vas a ver:** «Hi …! You've successfully authenticated, but GitHub does not provide shell access».

```bash
git fetch
git status
```

**Vas a ver:** «Your branch is up to date»: el servidor ya tiene la última versión.

Actualización completa (solo explicarla, no ejecutarla en vivo: la web deja de responder unos segundos):

```bash
cd /srv/riachuelo && git pull && bash deploy/actualizar.sh
```

En 1 a 2 minutos guarda los logs, reconstruye los contenedores, aplica los cambios a la base, espera a que la web responda y termina con el diagnóstico.

**Qué decir:** «El servidor trae el cambio de GitHub con su llave y un solo script hace el resto. Antes de subirlo pasan 319 pruebas de la web y 168 de la app».

## Si algo sale mal

| Lo que pasa | Qué hacer |
| --- | --- |
| `docker compose` no encuentra el archivo | `cd /srv/riachuelo/deploy` |
| «Ya hay un respaldo o una prueba de restauración en curso» | Espera unos segundos y mira `journalctl -u riachuelo-respaldo -n 30 --no-pager` |
| El respaldo termina en FALLA | `tail -n 3 /srv/riachuelo/respaldos/respaldo.log` muestra el paso y el motivo |
| `health` no responde | `docker compose ps` y `docker compose logs --tail 40 web`; si Supabase está pausado, reanudarlo desde su panel |
| Un comando se queda corriendo | Ctrl + C |

**No ejecutar en la exposición:** `bash deploy/actualizar.sh`; `cat deploy/.env.piloto`; `docker compose down`, `docker system prune`, `desinstalar.sh` ni nada con `rm`; nada sobre otros contenedores del servidor; el respaldo y la prueba de restauración a la vez. Evitar los lunes de 07:00 a 08:00 (Lima).

# Genera las páginas nuevas del manual de Jira: índice (p. 2), secciones 13–14 actualizadas (p. 24)
# y la Parte 2 «Demostración de logs y respaldos» (secciones 15–19), y las une con el PDF original.
import copy
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, PageBreak, Preformatted, Flowable)
from pypdf import PdfReader, PdfWriter

F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", F + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVI", F + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("DVM", F + "DejaVuSansMono.ttf"))
pdfmetrics.registerFont(TTFont("DVMB", F + "DejaVuSansMono-Bold.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("DV", normal="DV", bold="DVB", italic="DVI", boldItalic="DVB")

AZUL = colors.HexColor("#0B3D91")
AZUL_CLARO = colors.HexColor("#DCE6F5")
ENLACE = colors.HexColor("#0645AD")
VERDE = colors.HexColor("#1B7F3B")
VERDE_CLARO = colors.HexColor("#E3F4E8")
NARANJA = colors.HexColor("#B45309")
NARANJA_CLARO = colors.HexColor("#FDF0DC")
MORADO = colors.HexColor("#6B21A8")
CODIGO_FONDO = colors.HexColor("#EEF2F8")
GRIS = colors.HexColor("#555555")
ROJO = colors.HexColor("#B91C1C")

PIE = "SIMDPCVAR · Manual de configuración del soporte en Jira (espacio SOP) · 05/12/2026"
W, H = A4

# ------------------------------------------------------------------ estilos del manual original (p. 2 y 24)
o_h1 = ParagraphStyle("o_h1", fontName="DVB", fontSize=17, leading=22, textColor=AZUL, spaceAfter=8, spaceBefore=4)
o_toc_t = ParagraphStyle("o_toc_t", fontName="DVB", fontSize=12, leading=16, textColor=AZUL, spaceAfter=6)
o_body = ParagraphStyle("o_body", fontName="DV", fontSize=10, leading=13.5)
o_cell = ParagraphStyle("o_cell", fontName="DV", fontSize=8.6, leading=11)
o_cellb = ParagraphStyle("o_cellb", parent=o_cell, fontName="DVB")


def pie_original(c, doc, numero):
    c.saveState()
    c.setFont("DV", 7)
    c.setFillColor(GRIS)
    c.drawString(56.69, 31.18, PIE)
    c.drawRightString(W - 56.69, 31.18, f"Página {numero}")
    c.restoreState()


def tabla_original(filas, anchos):
    data = [[Paragraph(x, o_cellb if i == 0 else o_cell) for x in f] for i, f in enumerate(filas)]
    t = Table(data, colWidths=anchos, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), AZUL_CLARO),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#999999")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def enlace(texto, url):
    return f'<a href="{url}" color="#0645AD"><u>{texto}</u></a>'


BASE = "https://oscoscantonio.atlassian.net/jira/servicedesk/projects/SOP"


# ------------------------------------------------------------------ estilos de la Parte 2 (grande, simple, con color)
M = 1.3 * cm
p_titulo = ParagraphStyle("p_titulo", fontName="DVB", fontSize=26, leading=32, textColor=AZUL, spaceAfter=6)
p_sub = ParagraphStyle("p_sub", fontName="DV", fontSize=15, leading=20, textColor=GRIS, spaceAfter=14)
p_h1 = ParagraphStyle("p_h1", fontName="DVB", fontSize=22, leading=28, textColor=AZUL, spaceBefore=6, spaceAfter=10)
p_h2 = ParagraphStyle("p_h2", fontName="DVB", fontSize=16.5, leading=22, textColor=MORADO, spaceBefore=12, spaceAfter=6)
p_body = ParagraphStyle("p_body", fontName="DV", fontSize=14, leading=19.5, spaceAfter=6)
p_lab_esc = ParagraphStyle("p_lab_esc", fontName="DVB", fontSize=13.5, leading=18, textColor=AZUL, spaceBefore=2, spaceAfter=3)
p_lab_ver = ParagraphStyle("p_lab_ver", parent=p_body, textColor=colors.black)
p_decir = ParagraphStyle("p_decir", fontName="DV", fontSize=14, leading=19.5, textColor=colors.black)
p_cell = ParagraphStyle("p_cell", fontName="DV", fontSize=12.5, leading=16.5)
p_cellb = ParagraphStyle("p_cellb", parent=p_cell, fontName="DVB", textColor=colors.white)
p_code = ParagraphStyle("p_code", fontName="DVMB", fontSize=12.5, leading=17, textColor=colors.HexColor("#0F172A"))
p_salida = ParagraphStyle("p_salida", fontName="DVM", fontSize=10.5, leading=14, textColor=colors.HexColor("#1F2937"))
p_nota = ParagraphStyle("p_nota", fontName="DV", fontSize=12.5, leading=17, textColor=GRIS)
ANCHO = W - 2 * M


class Marca(Flowable):
    """Marca invisible: guarda en qué página empieza cada sección (para el índice)."""
    def __init__(self, clave):
        super().__init__()
        self.clave = clave
        self.width = self.height = 0

    def draw(self):
        INICIOS[self.clave] = self.canv.getPageNumber()


INICIOS = {}


def codigo(texto):
    t = Table([[Preformatted(texto, p_code)]], colWidths=[ANCHO])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), CODIGO_FONDO),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                           ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    return t


def salida(texto):
    t = Table([[Preformatted(texto, p_salida)]], colWidths=[ANCHO])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F7F7F7")),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t


def caja(etiqueta, texto, color, fondo):
    t = Table([[Paragraph(f'<font name="DVB" color="{color.hexval()}">{etiqueta}</font> {texto}', p_decir)]],
              colWidths=[ANCHO])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), fondo),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                           ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    return t


def paso(titulo, comando, ver, decir, ejemplo=None):
    partes = [Paragraph(titulo, p_h2), Paragraph("▶ Escribe:", p_lab_esc), codigo(comando), Spacer(1, 5),
              caja("✔ Vas a ver:", ver, VERDE, VERDE_CLARO)]
    if ejemplo:
        partes += [Spacer(1, 3), salida(ejemplo)]
    partes += [Spacer(1, 5), caja("✎ Qué decir:", decir, NARANJA, NARANJA_CLARO), Spacer(1, 8)]
    return KeepTogether(partes)


def tabla_p2(filas, anchos):
    data = [[Paragraph(x, p_cellb if i == 0 else p_cell) for x in f] for i, f in enumerate(filas)]
    t = Table(data, colWidths=anchos, repeatRows=1)
    estilo = [("BACKGROUND", (0, 0), (-1, 0), AZUL),
              ("VALIGN", (0, 0), (-1, -1), "TOP"),
              ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
              ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]
    for i in range(1, len(filas)):
        if i % 2 == 0:
            estilo.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F2F5FA")))
    t.setStyle(TableStyle(estilo))
    return t


def numero_parte2(c, doc):
    # Sin líneas, bandas ni cabeceras: solo el número de página, pequeño.
    c.saveState()
    c.setFont("DV", 9)
    c.setFillColor(GRIS)
    c.drawRightString(W - M, 0.7 * cm, f"Página {doc.page + OFFSET}")
    c.restoreState()


OFFSET = 25  # la Parte 2 empieza después de la página 25 (anexo)

# ------------------------------------------------------------------ contenido de la Parte 2
def parte2():
    h = []
    h += [Marca("p2"), Paragraph("Parte 2 · Demostración de logs y respaldos", p_titulo),
          Paragraph("Guía para la presentación: qué escribir en la consola del VPS, qué va a salir y cómo "
                    "explicarlo con palabras simples.", p_sub)]
    h += [Paragraph("Cómo usar esta guía", p_h2),
          Paragraph("Cada paso tiene tres partes:", p_body),
          caja("▶ Escribe:", "el comando. Cópialo tal cual en la consola del VPS.", AZUL, AZUL_CLARO), Spacer(1, 4),
          caja("✔ Vas a ver:", "lo que debe aparecer si todo está bien.", VERDE, VERDE_CLARO), Spacer(1, 4),
          caja("✎ Qué decir:", "una forma sencilla de explicarlo al profesor.", NARANJA, NARANJA_CLARO),
          Spacer(1, 10)]
    h += [Paragraph("Guion rápido (unos 10 minutos)", p_h2),
          tabla_p2([
              ["#", "Qué se demuestra", "Comando", "Paso"],
              ["1", "El sistema está vivo", "curl … /api/v1/health", "16.1"],
              ["2", "Los dos programas están corriendo", "docker compose ps", "16.2"],
              ["3", "Revisión completa del sistema", "manage.py diagnostico", "16.3"],
              ["4", "Los logs en vivo", "docker compose logs -f", "17.1"],
              ["5", "Buscar errores en los logs", "… | grep -i error", "17.3"],
              ["6", "Los logs guardados (12 semanas)", "ls /srv/riachuelo/logs", "17.5"],
              ["7", "El respaldo está programado", "systemctl list-timers", "18.1"],
              ["8", "Último respaldo y sus archivos", "tail respaldo.log", "18.2"],
              ["9", "Restaurar el respaldo (prueba real)", "probar_restauracion.sh", "18.5"],
          ], [1.0 * cm, 7.4 * cm, 7.0 * cm, 2.9 * cm]),
          Spacer(1, 8),
          caja("Consejo:", "antes de la clase agranda la letra de la consola (Ctrl + rueda del mouse) y practica "
               "una vez el guion completo. Todo tarda segundos.", MORADO, colors.HexColor("#F1E8FA")),
          PageBreak()]

    # ---------------- 15
    h += [Marca("15"), Paragraph("15. Antes de empezar", p_h1),
          Paragraph("Cuatro palabras que conviene tener claras para explicar la demostración:", p_body),
          tabla_p2([
              ["Palabra", "Qué significa, en simple"],
              ["VPS", "Una computadora alquilada en internet (Hostinger) que está prendida todo el día. Ahí corre "
                      "el sistema: la web, la API que usa la app y la inteligencia artificial."],
              ["Contenedor", "Una «caja» aislada donde corre un programa. El sistema usa dos: <b>web</b> (páginas "
                             "y API) y <b>worker</b> (analiza las fotos con la IA y manda los avisos)."],
              ["Log", "El «diario» del sistema: una línea por cada cosa que pasa (cada visita, cada error, cada "
                      "foto analizada). Sirve para investigar fallas."],
              ["Respaldo", "Una copia de seguridad de la base de datos. Si se pierde la base, se recupera "
                           "desde el respaldo."],
          ], [3.4 * cm, ANCHO - 3.4 * cm]),
          Spacer(1, 6)]
    h += [paso("15.1 Entrar al VPS",
               "ssh vpsroot",
               "pide la frase de la llave (no se ve al escribirla) y luego aparece la línea "
               "<font name='DVM'>root@…:~#</font>. También se puede entrar con la terminal web del panel de Hostinger.",
               "«Me conecto de forma segura al servidor donde corre el sistema. Entro como administrador "
               "con una llave, no con contraseña.»"),
          paso("15.2 Ir a la carpeta del sistema",
               "cd /srv/riachuelo/deploy",
               "la línea cambia a <font name='DVM'>…:/srv/riachuelo/deploy#</font>. Casi todos los comandos de "
               "esta guía se escriben desde aquí.",
               "«Aquí está la configuración del despliegue: cómo se arrancan la web y el worker.»"),
          caja("⚠ Cuidado:", "no abras en pantalla el archivo <font name='DVM'>.env.piloto</font>: tiene las "
               "contraseñas. Los logs muestran el correo de quien usa la web: no los compartas fuera de clase. "
               "Todos los comandos de esta guía solo <b>leen</b>; los pasos 18.4 y 18.5 crean una copia nueva o "
               "una base de prueba aislada, y son seguros.", ROJO, colors.HexColor("#FDE8E8")),
          PageBreak()]

    # ---------------- 16
    h += [Marca("16"), Paragraph("16. Demostración 1: el sistema está funcionando", p_h1)]
    h += [paso("16.1 ¿La web responde?",
               "curl -s https://monitoreo.agricolariachuelo.org/api/v1/health",
               "una respuesta corta con <font name='DVM'>\"status\":\"UP\"</font> y la hora del servidor.",
               "«Es el mismo chequeo que hace el monitor externo (UptimeRobot) cada 5 minutos. "
               "Si un día no responde, el monitor manda un correo y Jira abre un incidente P1 solo.»",
               '{"status":"UP","serverTime":"2026-12-05T…"}'),
          paso("16.2 ¿Están corriendo los dos programas?",
               "docker compose ps",
               "dos filas: <b>riachuelo-web-1</b> con <font name='DVM'>Up … (healthy)</font> y "
               "<b>riachuelo-worker-1</b> con <font name='DVM'>Up …</font>.",
               "«La web atiende las páginas y la API de la app. El worker analiza las fotos con la IA y manda "
               "los avisos por Telegram. “healthy” significa que Docker lo revisa cada 30 segundos y está bien.»"),
          paso("16.3 Revisión completa del sistema",
               "docker compose exec web python manage.py diagnostico",
               "una lista por temas (configuración, base de datos, catálogos, fotos en Cloudinary, Telegram, "
               "IA y archivos) con ✔ en verde, ! en amarillo o ✖ en rojo, y al final "
               "<font name='DVM'>Resultado: N correctos · N avisos · 0 errores</font>.",
               "«Este comando lo hicimos nosotros: revisa en segundos que todas las piezas estén conectadas. "
               "También corre solo al final de cada despliegue.»"),
          PageBreak()]

    # ---------------- 17
    h += [Marca("17"), Paragraph("17. Demostración 2: los logs", p_h1),
          Paragraph("Primero, la idea principal: <b>no todo se busca en el mismo lugar</b>.", p_body),
          tabla_p2([
              ["Dónde", "Qué se ve", "Cuándo se usa"],
              ["Página web", "Auditoría (quién hizo qué), Avisos (si salió el Telegram) y Estado de la IA",
               "El día a día. Se entra con el navegador"],
              ["VPS (consola)", "Los logs técnicos: cada visita, cada error, las peticiones lentas, la IA y los "
                                "respaldos", "Para investigar una falla. Solo el equipo, por SSH"],
              ["Jira", "El caso: quién lo reportó, la prioridad y el SLA. <b>No guarda logs</b>: guarda el "
                       "<b>código de soporte</b> que apunta al log", "Para gestionar la atención"],
              ["UptimeRobot", "Cuándo se cayó la web y cuánto tiempo", "Para saber si hubo caída"],
          ], [3.8 * cm, 8.3 * cm, ANCHO - 12.1 * cm]),
          Spacer(1, 8),
          caja("✎ Qué decir:", "«Los logs técnicos están solo en el servidor, por seguridad: tienen correos y "
               "detalles internos. En Jira dejamos el código de soporte, la hora y un extracto corto, nunca el log "
               "completo.»", NARANJA, NARANJA_CLARO),
          Spacer(1, 6)]
    h += [paso("17.1 Ver los logs en vivo",
               "docker compose logs -f --tail 20 web",
               "las últimas 20 líneas y luego las nuevas a medida que llegan. Cada línea dice: método, página, "
               "resultado (200 = bien), tiempo en milisegundos y quién la pidió. Cada 30 segundos aparece "
               "<font name='DVM'>/api/v1/health</font>, el chequeo automático. <b>Para salir: Ctrl + C.</b>",
               "«Ahora abro la plataforma en el navegador y vas a ver aparecer mi visita aquí, en el mismo "
               "momento.» (Abre la web y señala la línea nueva.)",
               "GET /api/v1/health → 200 · 4 ms\nGET /bandeja/ → 200 · 85 ms · usuario@…"),
          paso("17.2 Ver lo que pasó en las últimas horas",
               "docker compose logs --timestamps --since 2h web worker | tail -n 30",
               "las últimas 30 líneas de las 2 últimas horas, de la web y del worker, cada una con fecha y hora.",
               "«Puedo pedir cualquier ventana de tiempo: 2 horas, 24 horas, una semana (168h).»"),
          paso("17.3 Buscar solo los errores",
               "docker compose logs --since 24h web worker \\\n  | grep -i -E \"error|traceback\" | tail -n 20",
               "solo las líneas con error del último día. <b>Si no sale nada, no hubo errores</b> (es lo esperado).",
               "«No hace falta leer miles de líneas: filtro por la palabra error. Los errores salen en rojo y "
               "las peticiones de más de 1,5 segundos quedan marcadas como LENTA.»"),
          paso("17.4 Buscar un problema reportado por un usuario",
               "docker compose logs web worker | grep CODIGO\nzgrep CODIGO /srv/riachuelo/logs/*.log.gz",
               "las líneas de ese problema exacto. <font name='DVM'>CODIGO</font> se reemplaza por el "
               "<b>código de soporte</b> que el usuario puso en su ticket de Jira. La primera línea busca en los "
               "logs actuales y la segunda en los guardados.",
               "«Así se une Jira con el servidor: el usuario reporta con un código, y con ese código encuentro "
               "en segundos qué pasó, aunque haya sido hace semanas.»"),
          paso("17.5 Los logs guardados (12 semanas)",
               "ls -lh /srv/riachuelo/logs/\nzcat /srv/riachuelo/logs/ARCHIVO.log.gz | tail -n 20",
               "una lista de archivos comprimidos con fecha, hora y motivo en el nombre "
               "(<font name='DVM'>…_semanal</font>, <font name='DVM'>…_despliegue</font> o "
               "<font name='DVM'>…_manual</font>). La segunda línea muestra el final de uno: cambia "
               "<font name='DVM'>ARCHIVO</font> por el nombre real.",
               "«Docker borra los logs cada vez que actualizamos el sistema. Por eso se guardan comprimidos cada "
               "domingo y antes de cada actualización, y se conservan 12 semanas.»"),
          paso("17.6 Guardar los logs ahora (opcional, en vivo)",
               "bash /srv/riachuelo/deploy/respaldo/exportar_logs.sh manual",
               "<font name='DVM'>Logs guardados: /srv/riachuelo/logs/…_manual.log.gz (N bytes comprimidos)</font> "
               "y la línea de retención.",
               "«Es el mismo script que corre solo cada domingo, pero lo lanzo ahora a mano.»"),
          caja("◷ La hora:", "con <font name='DVM'>--timestamps</font> la fecha sale en hora <b>UTC</b> (la "
               "hora mundial). Para pasar a hora de Lima se <b>restan 5 horas</b>: 15:00 UTC = 10:00 Lima. "
               "El texto de cada línea ya está en hora de Lima.", MORADO, colors.HexColor("#F1E8FA")),
          PageBreak()]

    # ---------------- 18
    h += [Marca("18"), Paragraph("18. Demostración 3: el respaldo", p_h1),
          Paragraph("Qué se configuró: cada <b>domingo a las 03:30 (Lima)</b> el VPS saca una copia de la base de "
                    "datos, comprueba que esté completa (41 tablas), la guarda con una «huella» (sha256) para "
                    "detectar si se daña, borra solo las copias muy viejas y guarda también los logs de la semana.",
                    p_body)]
    h += [paso("18.1 ¿Está programado?",
               "systemctl list-timers riachuelo-respaldo.timer",
               "una fila con <b>NEXT</b> = el próximo domingo a las <font name='DVM'>08:30 UTC</font> (03:30 en "
               "Lima) y <b>LAST</b> = la última vez que corrió.",
               "«El servidor tiene un reloj interno (un “timer” del sistema) que lanza el respaldo solo. Si el "
               "domingo el servidor estaba apagado, lo hace apenas se prenda.»",
               "NEXT                        LEFT  …  UNIT\nSun 2026-12-06 08:3x:xx UTC  …       riachuelo-respaldo.timer"),
          paso("18.2 ¿Cuál fue el último respaldo?",
               "tail -n 3 /srv/riachuelo/respaldos/respaldo.log\ncat /srv/riachuelo/respaldos/ultimo_estado.json",
               "una línea por respaldo con <b>OK</b> o <b>FALLA</b>, el archivo, el tamaño, las tablas (41), la "
               "duración y si salió el aviso. El segundo comando dice el resultado y la fecha del último "
               "respaldo bueno.",
               "«Cada respaldo deja su registro. Si el último bueno tiene más de 8 días, sabemos que el SLA-09 "
               "está en riesgo.»",
               "2026-12-05 04:38:11 -0500 | OK | 2026/riachuelo_2026-12-05_0438.dump | 399KB |\n"
               "  tablas=41 | servidor=17.11 | sha256=8f8cbd9f… | 8s | …"),
          paso("18.3 Los archivos del respaldo",
               "ls -lh /srv/riachuelo/respaldos/2026/",
               "los archivos <font name='DVM'>riachuelo_AAAA-MM-DD_HHMM.dump</font> (la copia) y su "
               "<font name='DVM'>.sha256</font> (la huella). Solo el administrador puede leerlos "
               "(<font name='DVM'>-rw-------</font>).",
               "«La copia está protegida: tiene datos personales, así que solo root la puede abrir.»"),
          paso("18.4 Hacer un respaldo ahora (en vivo)",
               "systemctl start riachuelo-respaldo.service\njournalctl -u riachuelo-respaldo -n 20 --no-pager",
               "el comando tarda unos 10 segundos y no muestra nada; el segundo muestra los pasos y termina en "
               "<font name='DVM'>Listo en …s</font>.",
               "«Es exactamente lo mismo que hace el timer cada domingo. No detiene la web: solo lee la base.»"),
          paso("18.5 La prueba de fuego: restaurar el respaldo",
               "bash /srv/riachuelo/deploy/respaldo/probar_restauracion.sh",
               "en unos 20 segundos, un informe como el de abajo. Lo importante: <b>41 restauradas de 41</b>, "
               "<b>Errores: 0</b> y <b>Resultado: OK</b>.",
               "«Un respaldo que nunca se probó no sirve. Este script crea una base de datos de prueba "
               "<b>aislada y sin internet</b>, carga la copia, cuenta las tablas y los registros, y al final la "
               "borra. Así comprobamos que podemos recuperar el sistema. Es nuestra evidencia del caso CP-W68.»",
               "Tablas:     41 restauradas de 41 en el respaldo\n"
               "Filas:      users=12 field_lots=13 monitoring_sessions=10 captures=255\n"
               "            review_cases=59 human_reviews=6 notifications=20 audit_events=1148\n"
               "Auditoría:  trigger audit_events_solo_insercion presente\n"
               "Errores:    0 (ignorados por inofensivos: 1)\n"
               "Tiempo:     restauración 4s · prueba completa 22s (meta SLA-09: ≤ 4 h)\n"
               "Resultado:  OK, el respaldo se restaura completo (evidencia para CP-W68)"),
          paso("18.6 La copia fuera del servidor (en la PC)",
               "dir $env:USERPROFILE\\Respaldos-Riachuelo",
               "(este se escribe en <b>PowerShell de la PC</b>, no en el VPS) el archivo "
               "<font name='DVM'>.dump</font> y su <font name='DVM'>.sha256</font> copiados el 05/12.",
               "«Si el servidor se perdiera, los respaldos que están dentro se perderían con él. Por eso hay una "
               "copia en otra máquina, y comprobamos con la huella sha256 que llegó idéntica. Hoy la copia es "
               "manual; automatizarla es una mejora pendiente (sección 19).»"),
          KeepTogether([Paragraph("Resultados reales del 05/12/2026", p_h2),
          tabla_p2([
              ["Qué", "Resultado"],
              ["Primer respaldo", "399 KB · 41 tablas · PostgreSQL 17.11 · 8 segundos"],
              ["Prueba de restauración", "41 de 41 tablas · 0 errores · 22 segundos (meta: 4 horas) → <b>CP-W68 aprobado</b>"],
              ["Copia fuera del VPS", "En la PC del Project Manager · huella sha256 idéntica"],
              ["Próximo respaldo automático", "Domingo 06/12/2026, 03:30 (Lima)"],
          ], [5.5 * cm, ANCHO - 5.5 * cm])]),
          Spacer(1, 8),
          Paragraph("Si algo sale mal durante la demostración", p_h2),
          tabla_p2([
              ["Mensaje", "Qué significa y qué hacer"],
              ["Permission denied (publickey)", "La frase de la llave no se escribió o está mal. Repite "
                                                "<font name='DVM'>ssh vpsroot</font> o usa la terminal de Hostinger"],
              ["no configuration file provided", "No estás en la carpeta correcta: escribe "
                                                 "<font name='DVM'>cd /srv/riachuelo/deploy</font>"],
              ["La web no responde (16.1)", "Mira <font name='DVM'>docker compose ps</font> y los logs (17.2). "
                                            "Es justo el caso que abre un incidente P1 en Jira"],
              ["No sale nada al buscar errores (17.3)", "Está bien: no hubo errores en ese tiempo"],
          ], [6.6 * cm, ANCHO - 6.6 * cm]),
          PageBreak()]

    # ---------------- 19
    h += [Marca("19"), Paragraph("19. Pendientes y mejoras futuras", p_h1),
          Paragraph("Lo que quedó pendiente, por qué, y cómo se hará. Sirve para explicarlo al profesor con "
                    "transparencia: el sistema funciona hoy y estas son las mejoras planificadas.", p_body),
          tabla_p2([
              ["Pendiente", "Por qué está pendiente", "Cómo se hará"],
              ["<b>Aviso del respaldo por Telegram</b>",
               "Se decidió dejarlo para después. El respaldo ya funciona; solo falta que avise.",
               "Una línea en la configuración del VPS con el chat de Telegram del responsable. Mientras tanto, "
               "se revisa el registro cada lunes (paso 18.2)."],
              ["<b>Copia automática en Google Drive, cifrada</b> (mejora futura)",
               "Hoy la copia fuera del VPS se hace a mano en la PC. Automatizarla necesita configurar el "
               "programa rclone y una cuenta de Drive.",
               "El script ya está preparado: cada domingo subiría la copia <b>cifrada</b> (nadie la puede leer "
               "sin la clave) a Google Drive. Solo falta configurarlo una vez."],
              ["<b>Incidente automático en Jira si el respaldo falla</b> (regla R-10)",
               "Necesita crear una regla en Jira y conectar el VPS con una URL secreta.",
               "Si el respaldo del domingo falla, Jira abre solo un incidente P2; si sale bien, deja una "
               "constancia en un ticket de control."],
              ["Responder el ticket SOP-8",
               "Se pidieron datos al usuario (web o app, hora, mensaje).",
               "Respuesta desde Jira y estado «Esperando tu respuesta» (el SLA se pausa)."],
              ["Comprobar el cierre automático (regla R-05)",
               "Su primera ejecución es el 05/12 a las 09:00.",
               "Revisar que SOP-4 quedó «Cerrada» y el registro de auditoría de la regla."],
              ["Prueba del monitor (CP-J04)",
               "Hay que enviar un correo de prueba desde la cuenta del monitor.",
               "Correo «DOWN» → Jira abre un P1; correo «UP» → lo cierra."],
              ["Visor web de logs (mejora futura, opcional)",
               "Consume memoria y CPU en un servidor pequeño (1 CPU) compartido.",
               "Herramientas como Grafana + Loki, si el sistema crece. Hoy se consulta por consola (sección 17)."],
              ["Actualizar el informe (14.7.10)",
               "Es un documento Word del equipo.",
               "Con las metas de SLA (sección 8) y lo de esta Parte 2."],
          ], [5.2 * cm, 6.0 * cm, ANCHO - 11.2 * cm]),
          Spacer(1, 10),
          Paragraph("Lo que ya quedó resuelto el 05/12/2026", p_h2),
          Paragraph("✔ Respaldo semanal instalado en el VPS y probado (restauración completa, CP-W68).<br/>"
                    "✔ Primera copia del respaldo fuera del servidor, verificada con su huella.<br/>"
                    "✔ Logs guardados 12 semanas, también antes de cada actualización (se corrigió un error del "
                    "script que impedía guardarlos).<br/>"
                    "✔ Soporte en Jira con prioridades, SLA con pausas, reglas automáticas y colas en español "
                    "(secciones 1 a 12).", p_body),
          Spacer(1, 6),
          caja("✎ Qué decir:", "«El servicio está respaldado y la recuperación está probada. Lo pendiente son "
               "mejoras de comodidad y de automatización: avisos, copia automática en la nube e incidentes "
               "automáticos. Cada una ya tiene definido cómo se hará.»", NARANJA, NARANJA_CLARO)]
    return h


def build_parte2(ruta):
    doc = BaseDocTemplate(ruta, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=M, bottomMargin=1.4 * cm,
                          title="Parte 2", author="Project Manager SIMDPCVAR")
    frame = Frame(M, 1.4 * cm, ANCHO, H - M - 1.4 * cm, id="f", leftPadding=0, rightPadding=0,
                  topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="p2", frames=[frame], onPage=numero_parte2)])
    doc.build(parte2())


# ------------------------------------------------------------------ página 2 (índice) y página 24 (13 y 14)
def build_indice(ruta, inicios):
    entradas = [
        ("1. Mapa de Jira: ¿dónde estoy?", 3), ("2. Entrar al espacio Soporte y usar las colas", 4),
        ("3. Configuración del espacio y configuración global", 5), ("4. Tipo de solicitud INC y su formulario", 8),
        ("5. Nombres de estado que ve el usuario", 11), ("6. Flujo de trabajo de incidentes", 12),
        ("7. Resoluciones (motivo del cierre)", 15), ("8. Acuerdos de nivel de servicio (SLA)", 16),
        ("9. Automatización (reglas)", 18), ("10. Canal de correo y monitor de disponibilidad", 21),
        ("11. Cómo se ve un ticket configurado (evidencia SOP-9)", 22), ("12. Portal del cliente", 23),
        ("13. Logs y respaldos: qué está en Jira y qué no", 24), ("14. Pendientes y cómo continuar", 24),
        ("Anexo: enlaces directos", 25),
        ("<b>Parte 2 · Demostración de logs y respaldos</b>", inicios["p2"]),
        ("15. Antes de empezar", inicios["15"]),
        ("16. Demostración 1: el sistema está funcionando", inicios["16"]),
        ("17. Demostración 2: los logs", inicios["17"]),
        ("18. Demostración 3: el respaldo", inicios["18"]),
        ("19. Pendientes y mejoras futuras", inicios["19"]),
    ]
    st = ParagraphStyle("toc", fontName="DV", fontSize=10, leading=13)
    data = [[Paragraph(t, st), Paragraph(str(p), ParagraphStyle("r", parent=st, alignment=2))] for t, p in entradas]
    t = Table(data, colWidths=[W - 2 * 56.69 - 30 - 20, 30])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (0, -1), 14), ("TOPPADDING", (0, 0), (-1, -1), 3.2),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2)]))
    doc = BaseDocTemplate(ruta, pagesize=A4, leftMargin=56.69, rightMargin=56.69, topMargin=56.69, bottomMargin=56.69)
    fr = Frame(56.69, 56.69, W - 2 * 56.69, H - 2 * 56.69, id="f")
    doc.addPageTemplates([PageTemplate(id="t", frames=[fr], onPage=lambda c, d: pie_original(c, d, 2))])
    doc.build([Paragraph("Contenido", o_toc_t), t])


def build_p24(ruta, inicios):
    h = [Paragraph("13. Logs y respaldos: qué está en Jira y qué no", o_h1),
         tabla_original([
             ["Dónde", "Qué guarda", "Cómo se llega"],
             ["VPS (técnico)", "Logs de Docker de la web y del worker (10 MB × 3 por contenedor), exportación "
                               "comprimida .log.gz (12 semanas: cada domingo y antes de cada actualización), "
                               "registro del respaldo y de la prueba de restauración",
              f"Consola del VPS por SSH; comandos en la sección 17. Se cita en el ticket con el código de soporte"],
             ["Página web (funcional)", "Auditoría (quién hizo qué), Avisos, Estado de la IA",
              "Menús de la web (rol administrador)"],
             ["Jira", "<b>No guarda logs.</b> Guarda el incidente con el código de soporte (traceId), la fecha y "
                      "hora y un extracto en un comentario interno", "Ticket INC"],
         ], [3.2 * cm, 8.4 * cm, W - 2 * 56.69 - 11.6 * cm]),
         Spacer(1, 6),
         Paragraph("<b>Respaldo semanal: instalado y probado el 05/12/2026.</b> El VPS copia la base de datos cada "
                   "domingo a las 03:30 (Lima) con un temporizador del sistema (riachuelo-respaldo), comprueba las "
                   "41 tablas, guarda la copia con su huella sha256 y conserva 8 semanales y 3 mensuales. Primer "
                   "respaldo: 399 KB en 8 s. Prueba de restauración: 41 de 41 tablas, 0 errores, 22 s "
                   "(<b>CP-W68 aprobado</b>). Primera copia fuera del VPS: en la PC del Project Manager, huella "
                   f"verificada. Cómo demostrarlo: secciones 15 a 18 (desde la página {inicios['15']}). Aún no "
                   "avisa por Telegram ni a Jira (sección 19).", o_body),
         Spacer(1, 10),
         Paragraph("14. Pendientes y cómo continuar", o_h1),
         tabla_original([
             ["Pendiente", "Quién", "Dónde"],
             ["Responder a SOP-8 (texto sugerido en BITACORA.md) y luego «Pedir información»", "Project Manager",
              enlace("Colas", BASE + "/queues/custom/8")],
             ["Verificar que R-05 cerró SOP-4 (ejecución del 05/12 09:00)", "Equipo",
              enlace("Automatización → Registro de auditoría", BASE + "/settings/automate")],
             ["Crear R-10: incidente automático si el respaldo falla (webhook entrante + URL y secreto en el VPS)",
              "Responsable del VPS", "Automatización · deploy/respaldo/LEEME.md"],
             ["Aviso del respaldo por Telegram (RESPALDO_TELEGRAM_CHAT_ID)", "Responsable del VPS", ".env.piloto del VPS"],
             ["Mejora futura: copia automática del respaldo en Google Drive cifrado (rclone)", "Responsable del VPS",
              "deploy/respaldo/LEEME.md"],
             ["Prueba CP-J04 del monitor (correo de prueba)", "Equipo", enlace("Correo", BASE + "/settings/email")],
             ["Actualizar 14.7.10 del informe con las metas de la sección 8", "Project Manager", "Informe"],
             ["Agregar la captura de la web (Ayuda → «Reportar un problema»): necesita iniciar sesión",
              "Project Manager", "Web"],
         ], [9.0 * cm, 3.4 * cm, W - 2 * 56.69 - 12.4 * cm]),
         Spacer(1, 6),
         Paragraph(f"Explicación de cada pendiente para el profesor: sección 19 (página {inicios['19']}).", o_body)]
    doc = BaseDocTemplate(ruta, pagesize=A4, leftMargin=56.69, rightMargin=56.69, topMargin=56.69, bottomMargin=56.69)
    fr = Frame(56.69, 56.69, W - 2 * 56.69, H - 2 * 56.69, id="f")
    doc.addPageTemplates([PageTemplate(id="t", frames=[fr], onPage=lambda c, d: pie_original(c, d, 24))])
    doc.build(h)


if __name__ == "__main__":
    build_parte2("parte2.pdf")
    inicios = {k: v + OFFSET for k, v in INICIOS.items()}
    print("inicios", inicios)
    build_indice("indice.pdf", inicios)
    build_p24("p24.pdf", inicios)
    orig = PdfReader("orig.pdf")
    ind, p24, p2 = PdfReader("indice.pdf"), PdfReader("p24.pdf"), PdfReader("parte2.pdf")
    assert len(ind.pages) == 1 and len(p24.pages) == 1, (len(ind.pages), len(p24.pages))
    out = PdfWriter()
    out.append(orig, pages=[0])
    out.add_page(ind.pages[0])
    out.append(orig, pages=list(range(2, 23)))
    out.add_page(p24.pages[0])
    out.append(orig, pages=[24])
    for pg in p2.pages:
        out.add_page(pg)
    out.add_metadata({"/Title": "Manual de configuración del soporte en Jira — SIMDPCVAR",
                      "/Subject": "Jira Service Management, espacio SOP; demostración de logs y respaldos",
                      "/Author": "Project Manager SIMDPCVAR"})
    with open("manual-configuracion-jira-soporte.pdf", "wb") as f:
        out.write(f)
    print("páginas:", len(PdfReader("manual-configuracion-jira-soporte.pdf").pages))


def enlaces_y_marcadores(ruta, inicios):
    """Agrega al índice (p. 2) los enlaces a cada sección y rehace los marcadores del PDF."""
    import re, subprocess
    from pypdf.annotations import Link
    bbox = subprocess.run(["pdftotext", "-bbox", "indice.pdf", "-"], capture_output=True, text=True).stdout
    filas = []
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(\d+)</word>', bbox):
        x0, y0, x1, y1, n = float(m[1]), float(m[2]), float(m[3]), float(m[4]), int(m[5])
        if x0 > 480 and y1 < 780:
            filas.append((y0, y1, n))
    r = PdfReader(ruta)
    w = PdfWriter()
    w.append(r, import_outline=False)
    w.add_metadata(r.metadata)
    for y0, y1, n in filas:
        w.add_annotation(page_number=1, annotation=Link(rect=(56.69, H - y1 - 2, 522.6, H - y0 + 2),
                                                        target_page_index=n - 1))
    titulos = [("1. Mapa de Jira: ¿dónde estoy?", 3), ("2. Entrar al espacio Soporte y usar las colas", 4),
               ("3. Configuración del espacio y configuración global", 5), ("4. Tipo de solicitud INC y su formulario", 8),
               ("5. Nombres de estado que ve el usuario", 11), ("6. Flujo de trabajo de incidentes", 12),
               ("7. Resoluciones (motivo del cierre)", 15), ("8. Acuerdos de nivel de servicio (SLA)", 16),
               ("9. Automatización (reglas)", 18), ("10. Canal de correo y monitor de disponibilidad", 21),
               ("11. Cómo se ve un ticket configurado (evidencia SOP-9)", 22), ("12. Portal del cliente", 23),
               ("13. Logs y respaldos: qué está en Jira y qué no", 24), ("14. Pendientes y cómo continuar", 24),
               ("Anexo: enlaces directos", 25)]
    for t, p in titulos:
        w.add_outline_item(t, p - 1)
    padre = w.add_outline_item("Parte 2 · Demostración de logs y respaldos", inicios["p2"] - 1)
    for t, k in [("15. Antes de empezar", "15"), ("16. Demostración 1: el sistema está funcionando", "16"),
                 ("17. Demostración 2: los logs", "17"), ("18. Demostración 3: el respaldo", "18"), ("19. Pendientes y mejoras futuras", "19")]:
        w.add_outline_item(t, inicios[k] - 1, parent=padre)
    with open(ruta, "wb") as f:
        w.write(f)
    return len(filas)


if __name__ == "__main__":
    print("enlaces del índice:", enlaces_y_marcadores("manual-configuracion-jira-soporte.pdf", inicios))

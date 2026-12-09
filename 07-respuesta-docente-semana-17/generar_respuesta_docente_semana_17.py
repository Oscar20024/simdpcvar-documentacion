# Guía de exposición de la semana 17 (con «qué decir» y pendientes). El documento para entregar al docente es
# respuesta-docente-semana-17.pdf, generado con generar_resultados_semana_17.py.
import sys
from PIL import Image as PILImage
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, PageBreak, Preformatted, Image, NextPageTemplate, CondPageBreak)
from reportlab.platypus.tableofcontents import TableOfContents

L = "/usr/share/fonts/truetype/liberation/"
for n, f in [("TR", "Regular"), ("TRB", "Bold"), ("TRI", "Italic"), ("TRBI", "BoldItalic")]:
    pdfmetrics.registerFont(TTFont(n, L + f"LiberationSerif-{f}.ttf"))
pdfmetrics.registerFont(TTFont("MO", L + "LiberationMono-Regular.ttf"))
registerFontFamily("TR", normal="TR", bold="TRB", italic="TRI", boldItalic="TRBI")

W, H = A4
M = 2.5 * cm
ANCHO = W - 2 * M
U = "/mnt/user-data/uploads/simdpcvar-documentacion/"
INF = U + "01-documentacion-principal/media/image%s"
WEB = U + "03-manuales/media/web/%s.jpeg"
APP = U + "03-manuales/media/app/%s.jpeg"
JIRA = "/home/claude/pdfwork/img/f-%03d.jpg"
EV = (sys.argv[2] if len(sys.argv) > 2 else "/home/claude/ev") + "/%s.png"
EVJ = EV[:-4] + ".jpg"  # capturas del 07/12/2026 (navegador)

cuerpo = ParagraphStyle("cuerpo", fontName="TR", fontSize=12, leading=18, alignment=TA_JUSTIFY, spaceAfter=8)
lista = ParagraphStyle("lista", parent=cuerpo, leftIndent=18, bulletIndent=4, spaceAfter=4)
h1 = ParagraphStyle("h1", fontName="TRB", fontSize=14, leading=20, spaceBefore=4, spaceAfter=10, keepWithNext=1)
h2 = ParagraphStyle("h2", fontName="TRB", fontSize=12, leading=18, spaceBefore=8, spaceAfter=6, keepWithNext=1)
fig_num = ParagraphStyle("fn", fontName="TRB", fontSize=12, leading=16, spaceBefore=6, keepWithNext=1)
fig_tit = ParagraphStyle("ft", fontName="TRI", fontSize=12, leading=16, spaceAfter=4, keepWithNext=1)
nota = ParagraphStyle("nota", fontName="TR", fontSize=10.5, leading=14, alignment=TA_JUSTIFY, spaceAfter=10)
pie_img = ParagraphStyle("pi", fontName="TRI", fontSize=10, leading=12, alignment=TA_CENTER)
celda = ParagraphStyle("celda", fontName="TR", fontSize=10.5, leading=13.5)
celda_b = ParagraphStyle("celda_b", parent=celda, fontName="TRB")
codigo = ParagraphStyle("codigo", fontName="MO", fontSize=10, leading=14, leftIndent=24, spaceBefore=2, spaceAfter=8)
portada_t = ParagraphStyle("pt", fontName="TRB", fontSize=20, leading=28, alignment=TA_CENTER, spaceAfter=18)
portada = ParagraphStyle("p", fontName="TR", fontSize=13, leading=20, alignment=TA_CENTER)
toc_t = ParagraphStyle("toc_t", fontName="TRB", fontSize=14, leading=20, alignment=TA_CENTER, spaceAfter=14)
CONT = {"fig": 0, "tab": 0}


class Doc(BaseDocTemplate):
    def __init__(self, ruta):
        super().__init__(ruta, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=M, bottomMargin=M,
                         title="Respuesta al docente – Semana 17: puntos solicitados y evidencias (SIMDPCVAR)",
                         author="Equipo SIMDPCVAR")
        fr = Frame(M, M, ANCHO, H - 2 * M, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        frh = Frame(M, M, H - 2 * M, W - 2 * M, id="fh", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="portada", frames=[fr]),
                               PageTemplate(id="normal", frames=[fr], onPage=self.pie),
                               PageTemplate(id="horizontal", frames=[frh], onPage=self.pie_h, pagesize=(H, W))])

    @staticmethod
    def pie_h(c, doc):
        c.saveState(); c.setFont("TR", 11); c.drawCentredString(H / 2, 1.3 * cm, str(doc.page)); c.restoreState()

    @staticmethod
    def pie(c, doc):
        c.saveState(); c.setFont("TR", 11); c.drawCentredString(W / 2, 1.3 * cm, str(doc.page)); c.restoreState()

    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name in ("h1", "h2"):
            nivel = 0 if f.style.name == "h1" else 1
            texto = f.getPlainText(); clave = f"s{id(f)}"
            self.canv.bookmarkPage(clave)
            self.canv.addOutlineEntry(texto, clave, level=nivel, closed=False)
            self.notify("TOCEntry", (nivel, texto, self.page, clave))


def P(t, s=cuerpo):
    return Paragraph(t, s)


def V(items):
    return [Paragraph(x, lista, bulletText="•") for x in items]


def img(ruta, ancho_max, alto_max):
    w, h = PILImage.open(ruta).size
    esc = min(ancho_max / w, alto_max / h)
    return Image(ruta, width=w * esc, height=h * esc)


def figura(ruta, titulo, nota_txt, ancho=ANCHO, alto=11.5 * cm):
    CONT["fig"] += 1
    return [KeepTogether([P(f"Figura {CONT['fig']}", fig_num), P(titulo, fig_tit), img(ruta, ancho, alto),
                          P(f"<i>Nota.</i> {nota_txt}", nota)])]


def figura_girada(ruta, titulo, nota_txt, alto=None):
    """Diagramas muy anchos: van solos en una página horizontal para que se lean completos."""
    CONT["fig"] += 1
    ancho_h, alto_h = H - 2 * M, W - 2 * M - 3.2 * cm
    return [NextPageTemplate("horizontal"), PageBreak(),
            KeepTogether([P(f"Figura {CONT['fig']}", fig_num), P(titulo, fig_tit), img(ruta, ancho_h, alto_h),
                          P(f"<i>Nota.</i> {nota_txt}", nota)]),
            NextPageTemplate("normal"), PageBreak()]


def figura2(r1, r2, e1, e2, titulo, nota_txt, alto=10.5 * cm):
    CONT["fig"] += 1
    col = ANCHO / 2 - 0.3 * cm
    t = Table([[img(r1, col, alto), img(r2, col, alto)], [P(e1, pie_img), P(e2, pie_img)]],
              colWidths=[ANCHO / 2, ANCHO / 2])
    t.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, 0), "MIDDLE")]))
    return [KeepTogether([P(f"Figura {CONT['fig']}", fig_num), P(titulo, fig_tit), t,
                          P(f"<i>Nota.</i> {nota_txt}", nota)])]


def tabla(titulo, filas, anchos, nota_txt=None):
    CONT["tab"] += 1
    data = [[Paragraph(x, celda_b if i == 0 else celda) for x in f] for i, f in enumerate(filas)]
    t = Table(data, colWidths=anchos, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.black), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    partes = [P(f"Tabla {CONT['tab']}", fig_num), P(titulo, fig_tit), t]
    partes.append(P(f"<i>Nota.</i> {nota_txt}", nota) if nota_txt else Spacer(1, 10))
    return [KeepTogether(partes)]


def bloque(pide, decir):
    return [P(f"<b>Qué pide el docente.</b> {pide}"),
            P(f"<b>Qué decir en la presentación.</b> <i>«{decir}»</i>")]


def pendiente(txt):
    return [P(f"<b>Evidencia por completar.</b> {txt}")]


def cmd(t):
    return Preformatted(t, codigo)


def contenido():
    h = [NextPageTemplate("portada"), Spacer(1, 3.5 * cm),
         P("Respuesta al docente – Semana 17", portada_t), P("Puntos solicitados para la exposición y sus evidencias", portada), Spacer(1, 0.5 * cm),
         P("Sistema inteligente para el monitoreo y detección de plagas en cultivos de vid (SIMDPCVAR)", portada),
         Spacer(1, 0.5 * cm), P("Agrícola Riachuelo S.A.C.", portada), Spacer(1, 3 * cm),
         P("Curso Integrador II: Sistemas", portada), P("Facultad de Ingeniería de Sistemas e Informática", portada),
         P("Universidad Tecnológica del Perú", portada), Spacer(1, 0.5 * cm), P("Ica, diciembre de 2026", portada),
         NextPageTemplate("normal"), PageBreak()]
    toc = TableOfContents(dotsMinLevel=0)
    toc.levelStyles = [ParagraphStyle("t0", fontName="TR", fontSize=12, leading=17),
                       ParagraphStyle("t1", fontName="TR", fontSize=11, leading=15, leftIndent=18)]
    h += [P("Índice", toc_t), toc, PageBreak()]

    # Introducción
    h += [P("Introducción", h1),
          P("En la semana 17 el docente pidió diez puntos para la exposición que, en conjunto, buscan comprobar que SIMDPCVAR "
            "se gestiona como un servicio de TI real: que se planificó, que sus riesgos se conocen, que cumple niveles "
            "de servicio medibles, que sus datos son íntegros, que es seguro, que se despliega de forma controlada, que "
            "las solicitudes se atienden con trazabilidad, que los cambios se controlan y que se conoce su capacidad."),
          P("Este documento responde cada punto con cuatro elementos: <b>qué pide el docente</b>, <b>cómo lo cumple el "
            "proyecto</b>, las <b>evidencias</b> (capturas de pantalla del prototipo, del sistema en producción, de Jira "
            "y de la consola del servidor) y <b>qué decir en la presentación</b>. Cuando una evidencia todavía no existe, "
            "se indica qué captura falta y cómo obtenerla."),
          P("Las capturas del servidor se tomaron el 05/12/2026 (instalación del respaldo semanal) y el 07/12/2026 "
            "(despliegue de la v1.6.3); se ocultaron el nombre del servidor y los correos. Las capturas del sistema son las "
            "de los manuales de usuario v1.6.2 (web) y v0.6.1 (app), más las tomadas en producción el 07/12/2026 (Jira, "
            "PageSpeed, mediciones y GitHub). Los diagramas de arquitectura, navegación y entidad-relación se generaron el "
            "07/12/2026 a partir del código desplegado. Los prototipos son los del capítulo 9 del informe."),
          P("Este documento complementa al informe principal (documento final del proyecto). Su contenido está pensado "
            "para integrarse más adelante en los capítulos correspondientes del informe (6, 9, 10, 12, 13 y 14).")]
    h += tabla("Los diez puntos del docente y dónde se responden", [
        ["N.º", "Punto del docente", "Estado de la evidencia"],
        ["1", "Versiones (primera vs actual), solicitud de servicio e historial de APIs", "Completa"],
        ["2", "Planificación (PMBOK): herramientas, versiones, roles, arquitectura e infraestructura", "Completa"],
        ["3", "Gestión de riesgos: prototipo frente al sistema y riesgos de desarrollo y despliegue", "Completa (mapas de navegación y tabla prototipo vs sistema)"],
        ["4", "SLA: optimización de imagen, velocidad de página, KPI y página responsiva", "Completa (PageSpeed 100, tiempos con sesión y peso de imágenes)"],
        ["5", "Integración con la base de datos", "Completa"],
        ["6", "Gestión de seguridad y límite de tiempo", "Completa"],
        ["7", "Servicio de despliegue", "Completa"],
        ["8", "Gestión de solicitudes de servicio", "Completa (SOL de punta a punta SOP-10; faltan capturas de la app 0.6.2)"],
        ["9", "Control de cambios: commits y RFC", "Completa"],
        ["10", "Rendimiento y capacidad", "Parcial (prueba de carga lista para correr)"],
    ], [1.2 * cm, 10.0 * cm, ANCHO - 11.2 * cm])
    h += [PageBreak()]

    # ---------------- 1
    h += [P("1. Versiones, solicitud de servicio e historial de APIs", h1)]
    h += bloque("ver cómo era la primera versión (el prototipo y el primer despliegue) frente a la versión actual, "
                "que existe un canal formal para pedir servicios y que las llamadas a la API quedan registradas.",
                "Empezamos con un prototipo de diseño y una primera versión con otra arquitectura. Con la solicitud de "
                "cambio SC-01 la simplificamos, y desde ahí cada cambio quedó en una versión con su decisión de diseño. "
                "Estas capturas muestran el antes y el después.")
    h += [P("1.1 Primera versión frente a la versión actual", h2),
          P("La primera versión (Deployment V1, capítulo 13.5 del informe) se desplegó en un entorno de prueba con "
            "Spring Boot, Angular, RabbitMQ y Amazon S3. La solicitud SC-01 (aprobada el 25/09/2026) la reemplazó por "
            "Django, Supabase y Cloudinary, más simple de mantener para el fundo. Las pantallas también evolucionaron "
            "desde el prototipo de diseño hasta la versión en producción.")]
    h += tabla("Primera versión frente a la versión actual", [
        ["Aspecto", "Primera versión (Deployment V1)", "Versión actual (web v1.6.3 · app 0.6.2)"],
        ["Servidor", "Spring Boot", "Django 5.2 + API /api/v1 con JWT"],
        ["Web", "Angular (pruebas locales)", "Django + HTMX + Leaflet, responsiva"],
        ["Base de datos", "PostgreSQL tradicional", "Supabase PostgreSQL 17.11 (41 tablas)"],
        ["Fotos", "Amazon S3", "Cloudinary (subida directa y miniaturas)"],
        ["IA", "RabbitMQ + microservicio", "Worker con cola en la base y YOLO26n (ONNX)"],
        ["Avisos", "WhatsApp (diseño)", "Telegram (SC-02)"],
        ["App", "Compilación de desarrollo", "APK 0.6.2, trabajo sin internet, 3 celulares, pantalla Soporte"],
        ["Servidor en la nube", "VPS de prueba", "VPS con Docker, Traefik y HTTPS; respaldo semanal"],
    ], [3.2 * cm, 5.4 * cm, ANCHO - 8.6 * cm], "Fuente: capítulo 13 del informe, solicitudes de cambio (anexo 37) y "
                                               "REPORTE_AVANCE.md del repositorio web.")
    h += figura2(INF % "22.jpeg", APP % "p08-15", "Prototipo: selección de rol", "Versión actual: función del celular",
                 "App: del prototipo a la versión actual (elegir la función del celular)",
                 "El prototipo proponía roles; la versión actual hace que cada celular elija ser Controlador, Cámara 1 o Cámara 2 "
                 "después de ingresar (ADR 0005).")
    h += figura2(INF % "24.jpeg", APP % "p17-42", "Prototipo: recorrido activo", "Versión actual: pasada activa",
                 "App: del prototipo a la versión actual (captura en la hilera)",
                 "La versión actual trabaja por pasadas (lateral A y B) y segmentos fijos de cada hilera (SC-04, ADR 0011).")
    h += figura2(INF % "28.jpeg", APP % "p25-67", "Prototipo: sincronización", "Versión actual: sincronización pendiente",
                 "App: del prototipo a la versión actual (sincronización)",
                 "Lo capturado sin internet queda en el celular y se sube a la plataforma cuando hay señal.")
    h += figura2(INF % "45.jpeg", INF % "47.jpeg", "Ingreso (primera versión)", "Panel del controlador (primera versión)",
                 "Evidencia de la primera versión desplegada de la app",
                 "Capturas del entorno de desarrollo (informe, sección 13.7), con cuentas de demostración.")
    h += figura2(INF % "30.jpeg", WEB % "p09-19", "Prototipo: dashboard", "Versión actual: panel del fundo",
                 "Web: del prototipo (mockup) al panel actual", "El prototipo tenía tema oscuro y módulos que no se "
                 "implementaron (tratamientos, reportes PDF); la versión actual muestra los indicadores del fundo.", alto=7.5 * cm)
    h += figura2(INF % "32.jpeg", WEB % "p13-25", "Prototipo: revisión de detecciones", "Versión actual: revisar un caso",
                 "Web: revisión de los indicios de la IA", "El especialista confirma o descarta lo que sugiere la IA.", alto=7.5 * cm)
    h += tabla("Versiones de la plataforma web", [
        ["Versión", "Fecha", "Qué agregó"],
        ["v1.0", "05/10/2026", "Base: datos, API de la app, web de revisión, worker de IA y diagnóstico"],
        ["v1.3", "08/10", "Alertas automáticas de la IA, mapa satelital y «Ubicar plaga»"],
        ["v1.3.1–v1.3.3", "09/10", "Triage de la IA, miniaturas, «Descartadas por la IA», decisión con dos cámaras"],
        ["v1.4 / v1.4.1", "20–30/10", "Segmentos fijos por hilera; pulido de interfaz"],
        ["v1.5 / v1.5.1", "05/11", "Avisos por Telegram y papelera de fotos"],
        ["v1.6 / v1.6.1", "14/11", "Ayuda y manuales, auditoría, cabeceras de seguridad, aprobar cuentas"],
        ["v1.6.2", "19/11", "«Reportar un problema» (portal de soporte en Jira)"],
        ["Operación", "05/12", "Respaldo semanal y exportación de logs"],
        ["v1.6.3", "07/12", "Enlace /soporte/ para la app; «Código de soporte» en errores y Auditoría (SC-11)"],
        ["App 0.6.2", "07/12", "Pantalla Soporte: correo al portal, enlace al portal y código de soporte (SC-11)"],
    ], [3.0 * cm, 2.6 * cm, ANCHO - 5.6 * cm], "La app pasó de 0.2.0 a 0.6.1 entre el 03/10 y el 29/10, y a 0.6.2 el 07/12 "
        "(docs/CAMBIOS.md).")
    h += [P("1.2 Solicitud de servicio", h2),
          P("Los usuarios piden ayuda desde el portal de soporte (Jira Service Management): «INC» para reportar una falla "
            "y «SOL» para pedir un servicio (alta de cuenta, cambio de rol, catálogos, etc.). La web tiene el botón "
            "«Reportar un problema» que lleva directo al portal. El detalle de la gestión está en el punto 8.")]
    h += figura(JIRA % 21, "Portal de soporte donde el usuario crea su solicitud",
                "Los marcos rojos señalan «Solicitudes» (lo que el usuario ya reportó) y el texto que explica cuándo usar INC o SOL.")
    h += [P("1.3 Historial de APIs", h2),
          P("La API (/api/v1) tiene 19 servicios versionados. Cada llamada queda en el log del servidor con la hora, el "
            "servicio, el resultado, el tiempo de respuesta, quién llamó y un código de soporte; el log se guarda 12 "
            "semanas. La captura siguiente se tomó en vivo el 05/12/2026.")]
    h += figura(EV % "vps_logs_vivo", "Log de la API en vivo (consola del servidor)",
                "Cada 30 s aparece el chequeo de salud (/api/v1/health); la línea HEAD es el monitor externo; la línea "
                "«GET /» es una visita real (462 ms). El texto entre corchetes es el código de soporte. Correo ocultado.", alto=7 * cm)
    h += [P("Comandos para consultar el historial (desde /srv/riachuelo/deploy):"),
          cmd('docker compose logs --since 24h web | grep "/api/v1/" | grep -v health | tail -n 30\n'
              'zgrep "/api/v1/" /srv/riachuelo/logs/*.log.gz | grep -v health | tail -n 30')]

    # ---------------- 2
    h += [PageBreak(), P("2. Planificación del proyecto (PMBOK)", h1)]
    h += bloque("comprobar que la planificación se llevó a la práctica: gestión de las herramientas de software "
                "(repositorios de GitHub y versiones), roles, arquitectura e infraestructura.",
                "La planificación se hizo con PMBOK: acta, alcance, cronograma, roles con matriz RAM y riesgos. Las "
                "herramientas de software se gestionan con tres repositorios en GitHub, ramas de trabajo y versiones "
                "registradas, y la arquitectura planificada es la que hoy corre en el servidor.")
    h += tabla("Gestión de herramientas de software", [
        ["Herramienta", "Para qué", "Dónde / versión"],
        ["GitHub (repositorio web)", "Código de la plataforma Django", "Rama prueba2; último commit 9d59621"],
        ["GitHub (repositorio app)", "Código de la app móvil", "Rama fase4-sincronizacion; commit 7a95da6"],
        ["GitHub (documentación)", "Informe, manuales, bitácora", "Rama main (público, sin secretos)"],
        ["Jira Software", "Scrum: backlog y sprints", "Tablero SCRUM «Equipo1»"],
        ["Jira Service Management", "Soporte: INC, SOL y SLA", "Espacio SOP"],
        ["Docker y Traefik", "Ejecutar el sistema con HTTPS", "VPS Hostinger"],
        ["Supabase / Cloudinary", "Base de datos / fotos", "PostgreSQL 17.11 / plan Free"],
        ["Expo EAS", "Compilar el APK", "Perfil piloto, app 0.6.2"],
        ["Google Colab y Roboflow", "Entrenar la IA", "Modelo 2026.10-v2"],
        ["UptimeRobot / Telegram", "Monitoreo externo / avisos", "Cada 5 min / bot del sistema"],
    ], [4.6 * cm, 5.0 * cm, ANCHO - 9.6 * cm], "Cada versión queda en el mensaje del commit y en REPORTE_AVANCE.md "
                                               "(web) o CAMBIOS.md (app).")
    h += figura(INF % "11.jpeg", "Cronograma del proyecto (diagrama de Gantt)", "Informe, sección 6.7.", alto=10 * cm)
    h += figura(INF % "52.png", "Organigrama del proyecto", "Anexo 23 (AP-24).", alto=10 * cm)
    h += figura(INF % "12.jpeg", "Matriz de responsabilidades (RAM/RACI)", "Informe, sección 6.12; anexo 24 (AP-25).", alto=10 * cm)
    h += figura(INF % "16.jpeg", "Arquitectura lógica en capas (planificada)", "Informe, 8.9. Algunos elementos "
                "cambiaron con SC-01, SC-02 y SC-07 (por ejemplo, Telegram en vez de WhatsApp).", alto=10 * cm)
    h += figura(INF % "17.jpeg", "Arquitectura física (planificada)", "Informe, 8.10. La infraestructura real se "
                "muestra en el punto 7.", alto=10 * cm)
    h += figura(INF % "79.jpeg", "Burndown del sprint 4 (migración y despliegue)", "Anexo 60 (AS-12).", alto=8 * cm)
    h += [P("2.1 Arquitectura e infraestructura reales (diciembre 2026)", h2),
          P("Los dos diagramas siguientes muestran el sistema tal como funciona hoy, no como se planificó. Frente a la "
            "arquitectura planificada: el backend es un solo Django (SC-01) en lugar de varios servicios, la IA corre como "
            "un proceso de fondo con YOLO en ONNX (sin FastAPI), no se usa PostGIS, los avisos salen por Telegram (SC-02) y "
            "se agregó toda la capa de operación: Jira, respaldo semanal, monitor externo y control de versiones.")]
    h += figura_girada(EV % "pf04_arquitectura_solucion", "Arquitectura de la solución: campo, servidor y servicios en la nube",
                       "Elaborado a partir de la configuración real (deploy/docker-compose.yml, variables de entorno y "
                       "código).")
    h += figura_girada(EV % "pf04_infraestructura_operacion", "Infraestructura de operación: despliegue, respaldo, monitoreo y soporte",
                       "Cada flecha es un mecanismo en funcionamiento y probado (ver puntos 7, 8 y 9).")
    h += pendiente("captura de los repositorios en GitHub con sus etiquetas de versión (las crea el PM con los comandos "
                   "del archivo 17 de la documentación).")

    # ---------------- 3
    h += [PageBreak(), P("3. Gestión de riesgos: prototipo y riesgos de desarrollo y despliegue", h1)]
    h += bloque("que se validó el prototipo contra lo construido (navegación, formularios, diseño y componentes) y que "
                "se conocen los riesgos que aparecieron al desarrollar y desplegar.",
                "Comparamos el prototipo con el sistema: la navegación y los formularios principales se mantuvieron, y "
                "lo que cambió está justificado con una solicitud de cambio. Además registramos los riesgos que sí "
                "ocurrieron y la respuesta que aplicamos.")
    h += figura(INF % "53.jpeg", "Matriz de probabilidad e impacto (plan de riesgos)", "Anexo 28 (AP-29).", alto=9 * cm)
    h += tabla("Prototipo frente al sistema implementado", [
        ["Pantalla del prototipo", "Pantalla real", "Resultado"],
        ["Dashboard fitosanitario", "Panel del fundo", "Se mantiene (indicadores); tema claro"],
        ["Revisión de detecciones", "Bandeja y revisar un caso", "Se mantiene; decisión con observación obligatoria"],
        ["Mapa operativo", "Mapa del fundo y plano de hileras", "Se mantiene; satélite Esri + OpenStreetMap"],
        ["Sesiones de captura", "Sesiones de monitoreo", "Se mantiene"],
        ["Usuarios", "Usuarios y celulares", "Se mantiene; se agregó revocar celulares"],
        ["Alertas", "Destinatarios de avisos (Telegram)", "Cambió: Telegram en vez de WhatsApp (SC-02)"],
        ["Tratamientos / Reportes PDF", "Reportes CSV", "No se implementó tratamientos; reportes en CSV (SC-06/SC-09)"],
        ["App: selección de rol", "Función del celular", "Cambió: Controlador, Cámara 1 y Cámara 2"],
    ], [4.6 * cm, 4.6 * cm, ANCHO - 9.2 * cm])
    h += figura2(INF % "33.jpeg", WEB % "p18-35", "Prototipo: mapa operativo", "Versión actual: mapa del fundo",
                 "Mapa: prototipo frente a la versión actual", "Se mantuvo la idea del mapa con los hallazgos.", alto=7.5 * cm)
    h += figura2(INF % "31.jpeg", WEB % "p20-40", "Prototipo: sesiones de captura", "Versión actual: sesiones",
                 "Sesiones: prototipo frente a la versión actual", "Listado de sesiones con su detalle.", alto=7.5 * cm)
    h += figura2(INF % "37.jpeg", WEB % "p24-50", "Prototipo: configuración de alertas", "Versión actual: avisos por Telegram",
                 "Alertas: prototipo frente a la versión actual", "Cambio justificado con SC-02.", alto=7.5 * cm)
    h += tabla("Riesgos que ocurrieron durante el desarrollo y el despliegue", [
        ["Riesgo", "Qué pasó", "Respuesta aplicada"],
        ["Borrar evidencia con la limpieza automática", "20/10: se perdieron 246 fotos de campo", "Papelera con días de gracia (v1.5)"],
        ["Afectar otros sistemas del servidor compartido", "01/11: un comando detuvo otros contenedores", "Reglas de operación: solo se tocan los recursos de Riachuelo"],
        ["Falla del certificado HTTPS", "05/10: 26 minutos sin HTTPS", "Verificar DNS antes; monitor externo"],
        ["Pérdida de la base (plan gratuito sin respaldos)", "Detectado el 04/12", "Respaldo semanal probado y copia fuera del servidor (05/12)"],
        ["Perder los logs al actualizar", "05/12: error del script", "Exportación antes de cada actualización (corregida)"],
        ["Cámaras desconectadas si el controlador se minimiza", "Pruebas de campo", "Mantener la app en pantalla (manual)"],
        ["Baja precisión inicial de la IA", "Recall bajo del modelo provisional", "La IA solo sugiere; decide el especialista; modelo v3"],
        ["Romper la app al cambiar la API", "Riesgo", "No se quitan campos; los nuevos son opcionales"],
    ], [4.6 * cm, 4.6 * cm, ANCHO - 9.2 * cm])
    h += [P("3.1 Mapa de navegación del sistema implementado", h2),
          P("Los mapas muestran todas las pantallas y cómo se llega a cada una. En la web, cada pantalla exige un permiso "
            "según el rol; en la app, las rutas se habilitan según el estado de la sesión, el rol y la función del celular.")]
    h += figura(EV % "pf05_navegacion_web", "Mapa de navegación de la plataforma web v1.6.3",
                "Generado a partir de web/urls.py y web/permissions.py.", alto=15 * cm)
    h += figura(EV % "pf05_navegacion_app", "Mapa de navegación de la app móvil 0.6.2",
                "Generado a partir de las rutas de Expo Router (carpeta app/) y sus guardas.", alto=15 * cm)
    h += tabla("Prototipo frente a lo implementado", [
        ["Pantalla del prototipo", "Pantalla implementada", "Qué cambió"],
        ["Selección de rol", "Elegir función (app)", "Se elige la función del celular: Controlador, Cámara 1 o Cámara 2"],
        ["Recorrido activo", "Pasada activa (app)", "Lateral A/B, segmentos fijos y repetición máx. 2 (SC-04, SC-05)"],
        ["Sincronización", "Sincronizar (app)", "Sin internet en campo: se sincroniza al volver la señal, sin duplicar"],
        ["Dashboard", "Panel del fundo (web)", "Indicadores y actividad en vivo"],
        ["Revisión de detecciones", "Revisar un caso (web)", "Solo decide el especialista; la IA sugiere (SC-03)"],
        ["Mapa operativo", "Mapa del fundo y plano (web)", "Capas por lote y edición de catálogos"],
        ["Sesiones de captura", "Sesiones y detalle de foto (web)", "Miniatura en pantalla y original a pedido"],
        ["Configuración de alertas", "Destinatarios de Telegram (web)", "Telegram en vez de WhatsApp (SC-02)"],
        ["—", "Ubicar plaga · Papelera · Ayuda · Soporte · Prueba corta · Auditoría", "Agregadas durante el piloto (SC-09, SC-11)"],
    ], [4.0 * cm, 5.0 * cm, ANCHO - 9.0 * cm])
    h += pendiente("capturas del prototipo en Figma Make, si se quieren mostrar junto a las del informe.")

    # ---------------- 4
    h += [PageBreak(), P("4. Niveles de servicio (SLA): imagen, velocidad, KPI y página responsiva", h1)]
    h += bloque("ver números: cuánto tarda una página, cómo se optimizan las imágenes, qué indicadores (KPI) se miden y "
                "que la web funciona en el celular.",
                "Los niveles de servicio están definidos y configurados en Jira, cada pantalla debe responder en menos "
                "de 1,5 segundos y el sistema marca como LENTA la que se pasa. Las fotos se muestran como miniaturas y "
                "la web se adapta al celular.")
    h += tabla("Metas de servicio y cómo se miden", [
        ["Indicador", "Meta", "Cómo se mide / evidencia"],
        ["Velocidad de cada pantalla", "< 1,5 s (RNF-W01)", "Log del servidor (ms por petición; «LENTA» si se pasa). Ejemplo: inicio 462 ms"],
        ["Disponibilidad", "Monitoreo cada 5 min", "UptimeRobot + /api/v1/health; caída → incidente P1 en Jira"],
        ["Primera respuesta a incidentes", "P1 30 min · P2 1 h · P3 4 h · P4 8 h", "SLA en Jira (horario del piloto)"],
        ["Restablecimiento", "P1 4 h · P2 8 h · P3 24 h · P4 96 h", "SLA en Jira, con pausa si se espera al usuario"],
        ["Respaldo (SLA-09)", "Semanal; recuperación ≤ 4 h", "Respaldo 8 s; restauración 22 s (05/12)"],
        ["Imágenes", "Ligeras en pantalla", "Foto de 12 MP (JPEG 85) en Cloudinary; la web muestra miniaturas"],
    ], [4.2 * cm, 4.6 * cm, ANCHO - 8.8 * cm], "Los KPI completos (KPI-01 a KPI-18) están en el informe, sección 14.8.")
    h += figura(JIRA % 14, "SLA configurados en Jira con metas por prioridad", "Primera respuesta y restablecimiento, con "
                "el calendario del piloto (lunes a sábado, 06:00–14:00).", alto=9.5 * cm)
    h += figura2(WEB % "p42-85", WEB % "p42-87", "Bandeja de casos en celular", "Revisar un caso en celular",
                 "Página responsiva: la web en un celular", "Las tablas pasan a tarjetas y el menú a una barra.", alto=11 * cm)
    h += figura(WEB % "p22-44", "Detalle de una foto: miniatura en pantalla y original a pedido", "La foto original se abre "
                "solo cuando se necesita; así la página carga rápido.", alto=9 * cm)
    h += [P("4.1 Velocidad medida con PageSpeed Insights (Lighthouse)", h2),
          P("El 07/12/2026 se midió la página de ingreso del piloto con PageSpeed Insights de Google, que usa Lighthouse "
            "y simula un celular de gama media con 4G lenta. Es la primera pantalla que ve todo usuario y la única pública "
            "(las demás piden sesión, así que Lighthouse no puede entrar a ellas).")]
    h += tabla("Resultado de PageSpeed Insights en la página de ingreso (07/12/2026)", [
        ["Medida", "Celular (4G lenta)", "Computadora", "Meta"],
        ["Rendimiento", "100", "100", "≥ 90"],
        ["Accesibilidad", "100", "100", "≥ 90"],
        ["Prácticas recomendadas", "100", "96", "≥ 90"],
        ["SEO", "91", "90", "No aplica (sistema interno)"],
        ["Primer contenido visible (FCP)", "1,0 s", "0,4 s", "< 1,8 s"],
        ["Mayor elemento visible (LCP)", "1,3 s", "0,5 s", "< 2,5 s"],
        ["Bloqueo total (TBT)", "0 ms", "0 ms", "< 200 ms"],
        ["Cambio de diseño (CLS)", "0", "0", "< 0,1"],
        ["Índice de velocidad", "2,5 s", "0,9 s", "< 3,4 s"],
    ], [5.2 * cm, 3.4 * cm, 3.0 * cm, ANCHO - 11.6 * cm],
        "Metas de Google para una experiencia «buena». La única observación de SEO es la falta de metadescripción, "
        "irrelevante para un sistema interno que no debe aparecer en buscadores.")
    h += figura2(EVJ % "lighthouse_movil_puntajes", EVJ % "lighthouse_ordenador_puntajes", "Celular", "Computadora",
                 "Puntajes de PageSpeed Insights de la página de ingreso",
                 "Captura del 07/12/2026 en pagespeed.web.dev.", alto=11 * cm)
    h += figura(EVJ % "lighthouse_movil_metricas", "Tiempos de carga medidos en el celular simulado (4G lenta)",
                "La página se ve en 1,0 s y queda completa en 1,3 s; no bloquea ni se mueve al cargar.", alto=11 * cm)
    h += [P("4.2 Velocidad con sesión iniciada y optimización de imágenes", h2),
          P("Las páginas con sesión no se pueden medir desde PageSpeed (exigen ingresar), así que se midieron desde el "
            "navegador con sesión de administrador en producción: cinco lecturas de cada página. Todas responden muy por "
            "debajo de la meta de 1,5 s (RNF-W01). La foto es lo que más pesa: por eso la web nunca muestra el original, sino una "
            "versión reducida que genera Cloudinary según dónde se ve.")]
    h += figura_girada(EV % "pf07_imagenes_y_tiempos", "Peso de las imágenes y tiempos de respuesta medidos el 07/12/2026",
                       "Una bandeja con 25 casos descarga unos 0,8 MB de miniaturas; con las fotos originales serían unos "
                       "47 MB.", alto=16 * cm)
    h += tabla("KPI de velocidad e imagen (07/12/2026)", [
        ["Indicador", "Valor medido", "Meta"],
        ["Rendimiento PageSpeed (celular / computadora)", "100 / 100", "≥ 90"],
        ["Respuesta del servidor, páginas con sesión (mediana)", "160 a 424 ms", "< 1,5 s (RNF-W01)"],
        ["Peso de la miniatura frente al original", "32 KB frente a 1.899 KB (−98 %)", "Miniatura en listas"],
        ["Peso del visor del caso frente al original", "539 KB frente a 1.899 KB (−72 %)", "Original solo a pedido"],
    ], [7.0 * cm, 5.0 * cm, ANCHO - 12.0 * cm])

    # ---------------- 5
    h += [PageBreak(), P("5. Integración con la base de datos", h1)]
    h += bloque("el esquema físico, las relaciones y restricciones, cómo llegan los datos desde la API y el front, y "
                "pruebas de que los datos persisten.",
                "La base tiene 41 tablas con relaciones y restricciones definidas en el código. La app y la web solo "
                "llegan a la base a través de Django. La prueba de restauración demuestra que todos los datos se "
                "conservan y se pueden recuperar.")
    h += figura(INF % "41.png", "Modelo conceptual de datos", "Informe, 10.1.", alto=10 * cm)
    h += figura(INF % "43.png", "Modelo físico de datos", "Informe, 10.3. El diccionario completo de las 41 tablas está "
                "en 00-contexto/11-base-de-datos-supabase.md.", alto=11 * cm)
    h += tabla("Cómo se protege la integridad de los datos", [
        ["Mecanismo", "Qué asegura"],
        ["Claves foráneas", "Cada foto pertenece a una sesión, una pasada y un lote existentes"],
        ["Restricciones UNIQUE y CHECK", "No hay duplicados (por ejemplo, la misma foto dos veces) ni valores fuera de rango"],
        ["Trigger de auditoría", "La tabla audit_events solo permite agregar registros: no se pueden editar ni borrar"],
        ["Sincronización idempotente", "Si la app reenvía datos por una mala señal, no se duplican"],
        ["Acceso único por Django", "RLS y REVOKE impiden entrar a la base por la API pública de Supabase"],
        ["Migraciones", "El esquema solo cambia con migraciones versionadas de Django"],
    ], [5.0 * cm, ANCHO - 5.0 * cm])
    h += figura(EV % "vps_respaldo", "Prueba de persistencia: respaldo y restauración de la base (05/12/2026)",
                "Se restauraron 41 de 41 tablas en una base aislada, con las filas de las tablas clave (users 12, captures "
                "255, review_cases 59, audit_events 1148), el trigger presente y 0 errores. Caso de prueba CP-W68.", alto=7.5 * cm)
    h += figura(EV % "pc_copia_hash", "Copia del respaldo fuera del servidor, verificada con su huella (sha256)",
                "La huella calculada en la computadora (8f8cbd9f…7b29cfb) es igual a la registrada en el servidor: la copia "
                "llegó idéntica.", alto=4 * cm)
    h += [P("5.1 Modelo entidad-relación del esquema real", h2),
          P("El diagrama se generó leyendo los modelos de Django del código desplegado: 28 tablas del dominio agrupadas por "
            "módulo, con sus llaves foráneas (la pata de gallo marca el lado «muchos»). Las 13 tablas restantes de las 41 son "
            "internas de Django (sesiones, permisos, migraciones) y la tabla intermedia de destinatarios por lote. Para que "
            "se lea, no se dibujan las referencias a «users» (se indican con «→ users») ni las copias de acceso rápido que "
            "guarda review_cases (lote, hilera, segmento, sesión).")]
    h += figura_girada(EV % "pf08_entidad_relacion", "Modelo entidad-relación del esquema real (28 tablas del dominio)",
                       "Fuente: campo, cuentas, monitoreo, evidencias, ia, revision, notificaciones y auditoria (models.py).")
    h += figura(EVJ % "web_auditoria_filtros", "Persistencia comprobada: cada acción queda guardada en la Auditoría",
                "Registro de producción del 07/12/2026 (ingreso a la web); la tabla audit_events no admite cambios ni borrados.",
                alto=10 * cm)

    # ---------------- 6
    h += [PageBreak(), P("6. Gestión de seguridad y límite de tiempo", h1)]
    h += bloque("que todas las operaciones estén protegidas: contraseñas, historial de credenciales, roles, endpoints "
                "protegidos, sesiones con límite de tiempo y controles reconocidos.",
                "Cada operación pasa por al menos un control: contraseñas con política, bloqueo por intentos, sesiones "
                "que vencen, roles y una auditoría que no se puede borrar. Los ordenamos según la ISO 27001 y OWASP.")
    h += tabla("Controles de seguridad implementados", [
        ["Control", "Cómo funciona en SIMDPCVAR", "Referencia"],
        ["Contraseñas", "Mínimo 8 caracteres, letras y números, no comunes; guardadas con hash; cambio obligatorio en el primer ingreso", "ISO 27001 A.5.17"],
        ["Bloqueo por intentos", "5 intentos fallidos → ingreso bloqueado 15 minutos; la API limita el ingreso a 10 por minuto", "A.8.5"],
        ["Límite de tiempo", "Sesión web de 8 horas que se cierra al cerrar el navegador; token de la app de 15 minutos que se renueva y rota", "A.8.5 · OWASP V3"],
        ["Roles", "Administrador, Especialista, Supervisor y Operador; cada pantalla y servicio exige su permiso", "A.5.15 · A.8.2"],
        ["Endpoints protegidos", "La API exige token y un celular autorizado; un celular revocado queda bloqueado", "A.8.3"],
        ["Cifrado y cabeceras", "HTTPS obligatorio, HSTS, CSP, cookies seguras", "A.8.24"],
        ["Historial", "Auditoría de solo inserción; registro de pedidos de cambio de contraseña; última actividad de cada celular", "A.8.15"],
        ["Respaldo y monitoreo", "Respaldo semanal probado; logs de 12 semanas; monitor externo", "A.8.13 · A.8.16"],
    ], [3.4 * cm, 9.0 * cm, ANCHO - 12.4 * cm], "Verificado en el código (config/settings.py, api/, cuentas/).")
    h += figura2(WEB % "p05-07", WEB % "p06-09", "Ingreso a la web", "Ingreso con error",
                 "Ingreso a la plataforma web y mensaje de error", "Tras 5 intentos fallidos el ingreso queda bloqueado 15 minutos.", alto=7 * cm)
    h += figura2(WEB % "p06-11", APP % "p07-12", "Cambiar contraseña (web)", "Recuperar contraseña (app)",
                 "Mecanismo de contraseñas en la web y en la app", "El pedido de la app queda registrado y lo atiende el administrador.", alto=9 * cm)
    h += figura(WEB % "p16-29", "Control por roles: un usuario sin permiso no puede decidir un caso",
                "Un usuario sin permiso para decidir (por ejemplo, un supervisor) ve el caso, pero no el botón de decisión.", alto=9 * cm)
    h += figura2(WEB % "p28-58", WEB % "p29-60", "Usuarios y roles", "Celulares (se pueden revocar)",
                 "Gestión de usuarios y de celulares autorizados", "Solo el administrador crea cuentas, asigna roles y revoca celulares.", alto=7 * cm)
    h += figura(WEB % "p39-80", "Auditoría: historial de quién hizo qué", "Cada acción queda registrada y no se puede "
                "modificar (trigger de solo inserción).", alto=9 * cm)
    h += pendiente("si el docente entiende «historial de credenciales» como impedir reutilizar contraseñas anteriores, "
                   "hay que programarlo (v1.6.4); también un cierre por inactividad.")

    # ---------------- 7
    h += [PageBreak(), P("7. Servicio de despliegue", h1)]
    h += bloque("que el despliegue es un proceso documentado y repetible: en qué nube y versión corre, cómo se configura, "
                "qué errores aparecieron, cómo se valida y qué cambió entre la primera versión y la nueva.",
                "El servidor central corre en un VPS en la nube con Docker. Desplegar es repetible: se sube el código a "
                "GitHub, en el servidor se hace git pull y un script guarda los logs, reconstruye, aplica migraciones, "
                "espera a que la web esté sana y ejecuta un diagnóstico.")
    h += figura(INF % "19.jpeg", "Diagrama de despliegue", "Informe, 8.13.", alto=10 * cm)
    h += tabla("Datos del despliegue", [
        ["Tema", "Detalle"],
        ["Nube", "VPS Hostinger (1 vCPU, 3,8 GB, Ubuntu 24.04) + Supabase PostgreSQL 17.11 (sa-east-1) + Cloudinary"],
        ["Contenedores", "Web (2 procesos × 4 hilos; 0,8 CPU / 700 MB) y worker de IA (0,7 CPU / 1,2 GB), detrás de Traefik con HTTPS"],
        ["Versión", "Web v1.6.3 (servidor en el commit e71122e, desplegado el 07/12), app 0.6.2, modelo de IA 2026.10-v2"],
        ["Variables de entorno", "DJANGO_SECRET_KEY, ALLOWED_HOSTS, DATABASE_URL, CLOUDINARY_URL, TELEGRAM_BOT_TOKEN, MODEL_PATH, SOPORTE_URL, LOG_SLOW_MS y otras; los valores están solo en el servidor"],
        ["Validaciones", "Antes de subir: check, migraciones y 309 pruebas. En el servidor: healthcheck cada 30 s, diagnóstico y /api/v1/health"],
        ["Bitácora", "BITACORA.md, REPORTE_AVANCE.md e historial de GitHub"],
    ], [3.6 * cm, ANCHO - 3.6 * cm])
    h += figura(EV % "vps_revision", "Revisión del servidor antes de desplegar (05/12/2026)",
                "Versión en la rama prueba2, disco, memoria, herramientas, base de datos por el puerto 5432 (contraseña "
                "oculta) y contenedores sanos.", alto=8 * cm)
    h += figura(EV % "pc_git_push", "Desde la computadora: commit y envío a GitHub", "El cambio se sube con su mensaje "
                "descriptivo (commit 9d59621).", alto=7 * cm)
    h += figura(EV % "vps_pull_logs", "En el servidor: git pull, exportación de logs y contenedores actualizados",
                "Nombre del servidor ocultado.", alto=9 * cm)
    h += [P("7.1 Despliegue más reciente: v1.6.3 (07/12/2026)", h2),
          P("El ciclo completo se repitió con la v1.6.3: pruebas en la computadora (check, migraciones y 319 pruebas), "
            "commit y envío a GitHub, actualización en el servidor con el diagnóstico automático (26 correctos, 0 errores) "
            "y verificación en producción con curl. Durante la verificación apareció un detalle (la ruta /soporte/ "
            "respondía 405 a las peticiones HEAD); se corrigió con una prueba nueva y se volvió a desplegar el mismo día.")]
    h += figura(EV % "vps_v163_soporte_302", "Verificación en producción de la v1.6.3: diagnóstico y /soporte/ → 302 al portal",
                "Nombre del servidor ocultado.", alto=10 * cm)
    h += figura(EV % "pc_app_062_commit_push", "App 0.6.2: commit y envío a GitHub tras «npm run validate» (19 grupos, 168 pruebas)",
                "Luego se compila el APK con Expo EAS (perfil piloto) y se instala en los tres celulares.", alto=9 * cm)
    h += tabla("Errores al desplegar y su solución", [
        ["Error", "Causa", "Solución"],
        ["Falla al construir los archivos estáticos", "Referencia rota en leaflet.js", "Se quitó la referencia"],
        ["Certificado HTTPS sin emitir", "El DNS aún no apuntaba al servidor", "Recrear la web con el DNS activo"],
        ["La web no quedaba sana", "Cadena de conexión mal formada o base pausada", "Usar el pooler de sesión; reanudar Supabase"],
        ["Error de Cloudinary al arrancar", "Se pegó el texto de ejemplo", "Valor real de la cuenta"],
        ["Respaldo desde Django no funcionaba", "La imagen no trae pg_dump", "Respaldo en un contenedor aparte"],
        ["Logs no se guardaban", "Opción «7d» no válida en Docker", "«168h» (commit 9d59621)"],
    ], [5.0 * cm, 5.0 * cm, ANCHO - 10.0 * cm])

    # ---------------- 8
    h += [PageBreak(), P("8. Gestión de solicitudes de servicio", h1)]
    h += bloque("el mecanismo para pedir y atender servicios: cómo se registra una solicitud, qué acceso tiene cada quien, "
                "qué datos se piden, en qué estado está y dónde quedan los registros y logs.",
                "Toda solicitud entra por un solo punto, el portal de soporte. Cada una tiene tipo, prioridad, estado y "
                "tiempo de servicio medido, y queda registrada con su historial. El usuario ve solo lo suyo; el equipo "
                "ve todo desde las colas.")
    h += tabla("Ciclo de una solicitud", [
        ["Paso", "Qué pasa", "Registro"],
        ["1. Crear", "El usuario elige INC (falla) o SOL (servicio) y llena el formulario", "Ticket SOP-n con fecha y autor"],
        ["2. Clasificar", "La regla R-01 pone la prioridad según impacto y urgencia", "Prioridad y metas de SLA"],
        ["3. Atender", "El agente toma el ticket («En atención»)", "Historial del ticket"],
        ["4. Pedir datos", "Si falta información: «Esperando tu respuesta» (el reloj se pausa)", "SLA en pausa"],
        ["5. Resolver", "Se resuelve con un motivo de cierre (resolución)", "Resolución"],
        ["6. Cerrar", "La regla R-05 cierra lo resuelto hace 2 días", "Registro de auditoría de la regla"],
    ], [2.6 * cm, 8.0 * cm, ANCHO - 10.6 * cm])
    h += figura(JIRA % 0, "Colas del equipo de soporte", "Todos los abiertos, asignados a mí, P1 y P2, esperando al usuario y SLA por vencer.", alto=9 * cm)
    h += figura(JIRA % 7, "Formulario de incidente (datos que se piden)", "Componente, impacto, urgencia, fecha y código de soporte.", alto=9 * cm)
    h += figura(JIRA % 8, "Estados que ve el usuario", "Recibido, En atención, Esperando tu respuesta, Resuelto, Cerrado y Cancelado.", alto=9 * cm)
    h += figura(JIRA % 20, "Ticket de prueba SOP-9 con estado, resolución, SLA y prioridad", "Evidencia de las pruebas CP-J01, CP-J03 y CP-J05.", alto=9 * cm)
    h += figura(WEB % "p41-83", "Ayuda de la web con el acceso «Reportar un problema»", "Lleva al portal de soporte.", alto=9 * cm)
    h += [P("8.1 Soporte desde la app móvil (SC-11)", h2),
          P("El operador de campo usa solo la app, a menudo sin señal, y no tiene cuenta en la web. Por eso la versión "
            "0.6.2 de la app agrega una pantalla <b>Soporte</b>, disponible desde el ingreso y desde Ajustes, que funciona "
            "sin internet:")]
    h += V(["<b>Reportar por correo:</b> abre el correo con el mensaje ya escrito (asunto «[App móvil] …», preguntas y "
            "datos del celular) hacia el canal de correo del portal. Jira crea el ticket solo. Sin señal, el correo "
            "espera en la bandeja de salida.",
            "<b>Abrir portal:</b> abre la dirección fija <font name=\"MO\">/soporte/</font> de la plataforma, que redirige "
            "al portal vigente. Si el portal cambia, no hace falta instalar otra app.",
            "<b>Código de soporte:</b> el celular muestra el último código de error que le dio el servidor; con él se "
            "encuentra el error en los logs y en Auditoría. La web 1.6.3 también lo muestra en sus páginas de error."])
    h += tabla("Cómo se construyó y se configuró el soporte de la app", [
        ["Pieza", "Dónde", "Qué se configuró"],
        ["Pantalla Soporte", "App 0.6.2: app/support.tsx", "Ruta sin guarda (con o sin sesión), botones y datos del celular"],
        ["Correo redactado", "src/support/supportMessage.ts", "Asunto, cuerpo y enlace mailto:; correo en EXPO_PUBLIC_SUPPORT_EMAIL"],
        ["Enlace estable", "Web 1.6.3: /soporte/", "Redirige a SOPORTE_URL del servidor; no acepta destinos de la petición"],
        ["Código de soporte", "Web 1.6.3", "Páginas 500/404/403 y aviso de error con el código; búsqueda en Auditoría"],
        ["Canal de correo", "Jira, espacio SOP", "Correo del portal con acceso abierto: cada correo crea un ticket"],
        ["Control de cambio", "SC-11, ADR-W-015, ADR 0013", "Registrada en los anexos 37 y 42; 10 pruebas web y 4 de la app"],
    ], [3.4 * cm, 4.6 * cm, ANCHO - 8.0 * cm])
    h += figura(EVJ % "jira_correo_support_inc", "Canal de correo del portal: support@ y monitor@ crean incidentes (INC)",
                "Configuración del 07/12/2026. Los correos que envía la app con «Reportar por correo» entran como INC.",
                alto=9 * cm)
    h += [P("8.2 Una solicitud de servicio de punta a punta (SOP-10)", h2),
          P("El 07/12/2026 se recorrió el ciclo completo de una solicitud de servicio de prueba (SOL-07, capacitación o "
            "soporte de uso): el usuario la creó en el portal, el agente se la asignó, la pasó a «En curso» con una "
            "respuesta visible para el cliente y la resolvió con el motivo «Resuelto». La regla R-05 la cierra sola "
            "cuando pasan 2 días sin reclamos.")]
    h += figura2(EVJ % "jira_sol_01_formulario", EVJ % "jira_sol_02_creada", "Formulario SOL-07", "Solicitud creada",
                 "El usuario crea la solicitud en el portal de soporte",
                 "Correo del usuario tapado. La solicitud recibe el código SOP-10.", alto=10.5 * cm)
    h += figura2(EVJ % "jira_sol_03_agente_sla", EVJ % "jira_sol_04_resuelta", "Vista del agente con su SLA",
                 "Resuelta con su motivo", "El agente atiende la solicitud dentro de su SLA",
                 "Plazo de atención de 16 h de servicio, en pausa fuera del horario (lunes a sábado, 06:00–14:00).",
                 alto=10.5 * cm)
    h += figura(EVJ % "jira_sol_05_portal_cliente", "Lo que ve el usuario en el portal: la respuesta y cada cambio de estado",
                "Cada transición avisa al usuario por correo.", alto=10 * cm)
    h += [P("8.3 Incidente automático si falla el respaldo (regla R-10)", h2),
          P("La regla R-10 recibe el resultado del respaldo semanal desde el servidor (webhook entrante). Si el respaldo "
            "o la prueba de restauración fallan, abre sola un incidente INC con prioridad High (P2), componente "
            "«Respaldo de la base de datos» y etiqueta «respaldo». Así una falla del respaldo no depende de que alguien "
            "lea el log.")]
    h += figura(EVJ % "jira_r10_flujo", "Regla R-10 habilitada en Jira Automation",
                "Webhook entrante → condición sobre el evento → crear INC → prioridad High y etiqueta.", alto=11 * cm)
    h += pendiente("capturas de la pantalla Soporte en el celular (desde el ingreso y desde Ajustes), del correo "
                   "redactado y del ticket que se crea en Jira; el cierre automático de SOP-10 por R-05; y la prueba de "
                   "R-10 desde el servidor cuando se configure su secreto.")

    # ---------------- 9
    h += [PageBreak(), P("9. Control de cambios: commits y RFC", h1)]
    h += bloque("que ningún cambio entre sin control: cada cambio tiene una solicitud (RFC), se evalúa, se registra y queda "
                "trazado hasta el commit que lo implementa.",
                "Cada cambio importante nace como una solicitud de cambio en formato FGPR-410-06, se registra, se decide "
                "en un ADR, se implementa en una versión y queda en un commit de GitHub.")
    h += tabla("Trazabilidad: solicitud de cambio → decisión → versión → commit", [
        ["RFC", "Cambio", "Versión", "Commit", "Estado"],
        ["SC-01", "Arquitectura Django + Supabase + Cloudinary", "Web v1.0 · app 0.2.0", "22f7b48 (app, 02/10)", "Aprobada"],
        ["SC-02", "Avisos por Telegram", "v1.5 · v1.5.1", "9ef42e5 · 994de52", "En revisión"],
        ["SC-03", "Confirmación automática por la IA", "v1.3 · v1.3.1", "a94b73c · 7590182", "En revisión"],
        ["SC-04", "Laterales A y B", "app 0.4.x–0.6.1", "037b946 y siguientes", "En revisión"],
        ["SC-05", "Límite de repeticiones", "app 0.6.1", "7a95da6", "En revisión"],
        ["SC-08", "Aprobar cuentas sin rol", "v1.6.1", "630e4c5", "En revisión"],
        ["SC-09", "Funciones del piloto", "v1.3–v1.6", "9ef42e5 · 97575dc", "En revisión"],
        ["SC-10", "Soporte en Jira, respaldo y logs", "v1.6.2 · 05/12", "630e4c5 · 59094b9 · 9d59621", "En revisión"],
        ["SC-11", "Soporte desde la app y código de soporte", "v1.6.3 · app 0.6.2", "8ae7a7a · e71122e (web) · c50f4af (app)", "En revisión"],
    ], [1.6 * cm, 5.4 * cm, 3.0 * cm, 3.6 * cm, ANCHO - 13.6 * cm],
        "SC-06 y SC-07 son aclaraciones de documento, sin código. SC-10 y SC-11 se registraron el 07/12/2026 en los "
        "anexos 37 (formato de solicitud) y 42 (registro).")
    h += [P("El envío de un cambio a GitHub, con su mensaje descriptivo y los archivos modificados, se muestra en el "
            "punto 7 (captura «Desde la computadora: commit y envío a GitHub»).")]
    h += figura(EVJ % "github_commits_prueba2", "Historial de commits en GitHub (rama prueba2 de la plataforma)",
                "Cada commit describe el cambio y su evidencia; por ejemplo, el respaldo semanal (SLA-09) y la "
                "corrección de la exportación de logs (CP-W68).", alto=12 * cm)
    h += pendiente("captura del formato de una solicitud de cambio (anexo 37, SC-11) y de las etiquetas de versión en "
                   "GitHub cuando se creen.")

    # ---------------- 10
    h += [PageBreak(), P("10. Rendimiento y capacidad", h1)]
    h += bloque("que el equipo conozca los límites: cuántos usuarios soporta a la vez, cuánta CPU y RAM tiene, y qué pasa "
                "si falla un celular al tomar una foto o falla el controlador.",
                "El servidor tiene 1 CPU y 3,8 GB, y la web atiende 8 peticiones a la vez, suficiente para los 10 a 20 "
                "operadores del piloto. En el campo nada depende de internet: si un celular falla, lo capturado queda "
                "guardado y se sincroniza después.")
    h += tabla("Capacidad configurada", [
        ["Recurso", "Valor"],
        ["Servidor", "1 vCPU, 3,8 GB de RAM y 2 GB de swap (compartido con otros sistemas)"],
        ["Web", "2 procesos × 4 hilos = 8 peticiones simultáneas; tope 0,8 CPU y 700 MB"],
        ["Worker de IA", "Tope 0,7 CPU y 1,2 GB; analiza las fotos en segundo plano, sin frenar la sincronización"],
        ["Usuarios del piloto", "10–20 operadores en campo y 3 roles en la web"],
        ["Uso real (05/12)", "RAM disponible 2,2 GB; disco 58 %; respuestas típicas de 40 a 460 ms"],
    ], [3.6 * cm, ANCHO - 3.6 * cm])
    h += tabla("Qué pasa si falla un celular en el campo", [
        ["Falla", "Qué hace el sistema"],
        ["Una cámara toma una foto mala", "El controlador pide repetir (máximo 2 veces) y sigue; la otra cámara también fotografía el mismo punto"],
        ["Una cámara se apaga", "La pasada se puede pausar y retomar; lo ya capturado queda guardado"],
        ["Falla el controlador", "La sesión queda guardada en su base local hasta sincronizar; no se pierde lo capturado"],
        ["No hay internet", "Todo se guarda en el celular y se sincroniza al volver la señal, sin duplicar"],
        ["El controlador pasa a segundo plano", "Las cámaras se desconectan: hay que mantener la app en pantalla (riesgo conocido)"],
    ], [5.0 * cm, ANCHO - 5.0 * cm])
    h += figura2(APP % "p18-45", APP % "p18-47", "Repetir cámara (intento 1 de 2)", "Repetir cámara (intento 2 de 2)",
                 "Falla al tomar una foto: el controlador pide repetir", "Límite de repeticiones (SC-05).", alto=10.5 * cm)
    h += figura2(APP % "p20-52", APP % "p24-64", "Pasada en pausa", "Sesión cerrada con datos sin sincronizar",
                 "La sesión no se pierde si algo falla", "Lo capturado queda en el celular hasta sincronizar.", alto=10.5 * cm)
    h += figura2(APP % "p14-34", APP % "p14-36", "Prueba corta antes de ejecutar", "Prueba corta aprobada",
                 "Prueba corta: se verifica que los tres celulares responden antes de empezar", "Reduce las fallas en el campo.", alto=10.5 * cm)
    h += [P("10.1 Prueba de carga preparada", h2),
          P("Se dejó lista una prueba de carga con k6 (carpeta <font name=\"MO\">prueba-de-carga/</font> de este "
            "documento): hasta 20 usuarios a la vez durante 3 minutos contra el ingreso y la salud de la API, sin iniciar "
            "sesión ni crear datos. Los umbrales de aprobación son menos de 1 % de errores y que el 95 % de las "
            "respuestas tarde menos de 0,8 s. Se corre fuera del horario de campo con un solo comando:")]
    h += [cmd("docker run --rm -i grafana/k6 run - < k6_carga.js")]
    h += pendiente("correr la prueba de carga y capturar su resumen junto con docker stats en el servidor; y la prueba "
                   "de falla en campo (apagar una cámara a mitad de una pasada).")

    # Cierre
    h += [PageBreak(), P("Resumen de evidencias pendientes", h1)]
    h += tabla("Capturas y pruebas que faltan para completar la presentación", [
        ["Punto", "Qué falta", "Cómo obtenerlo"],
        ["2", "Etiquetas de versión en GitHub", "Crear las etiquetas (archivo 17) y capturar GitHub"],
        ["3", "Capturas del prototipo en Figma (opcional)", "Exportar desde Figma Make"],
        ["6", "Historial de contraseñas (si se pide)", "Programar en v1.6.4"],
        ["8", "Soporte en la app; cierre de SOP-10; prueba de R-10", "Instalar la app 0.6.2 y capturar; ver SOP-10 el 10/12; configurar el secreto de R-10"],
        ["9", "Formato de RFC; etiquetas de versión", "Captura del anexo 37 (SC-11); crear etiquetas en GitHub"],
        ["10", "Correr la prueba de carga; prueba de falla en campo", "k6 (script listo) + docker stats; prueba con los celulares"],
    ], [1.4 * cm, 6.6 * cm, ANCHO - 8.0 * cm])
    return h


if __name__ == "__main__":
    doc = Doc(sys.argv[1])
    crudo = contenido()
    # Dos páginas horizontales seguidas: quitar la vuelta a la vertical entre ambas (evita una página en blanco).
    def _plantilla(f):
        return getattr(f, "action", (None, None))[1] if isinstance(f, NextPageTemplate) else None
    limpio, i = [], 0
    while i < len(crudo):
        if (i + 3 < len(crudo) and _plantilla(crudo[i]) == "normal" and isinstance(crudo[i + 1], PageBreak)
                and _plantilla(crudo[i + 2]) == "horizontal" and isinstance(crudo[i + 3], PageBreak)):
            limpio += [crudo[i + 2], crudo[i + 3]]
            i += 4
            continue
        limpio.append(crudo[i])
        i += 1
    crudo = limpio
    historia = []
    for f in crudo:
        if isinstance(f, Paragraph) and f.style.name in ("h1", "h2"):
            historia.append(CondPageBreak(6 * cm))
        historia.append(f)
    doc.multiBuild(historia)

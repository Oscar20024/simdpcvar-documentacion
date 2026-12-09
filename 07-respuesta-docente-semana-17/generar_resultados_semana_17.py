# Documento «Respuesta al docente – Semana 17: resultados» — versión para entregar al docente (formato simple,
# sin colores ni guion de exposición). La guía interna con «qué decir» se genera con generar_respuesta_docente_semana_17.py.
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
                         title="Respuesta al docente – Semana 17: resultados (SIMDPCVAR)",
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


def pide(txt):
    return [P(f"<b>Lo solicitado.</b> {txt}")]


def resultado(txt):
    return [P(f"<b>Resultado.</b> {txt}")]


def contenido():
    h = [NextPageTemplate("portada"), Spacer(1, 3.5 * cm),
         P("Respuesta al docente – Semana 17", portada_t),
         P("Resultados de los puntos solicitados para la exposición", portada), Spacer(1, 0.5 * cm),
         P("Sistema inteligente para el monitoreo y detección de plagas en cultivos de vid (SIMDPCVAR)", portada),
         Spacer(1, 0.5 * cm), P("Agrícola Riachuelo S.A.C.", portada), Spacer(1, 3 * cm),
         P("Curso Integrador II: Sistemas", portada), P("Facultad de Ingeniería de Sistemas e Informática", portada),
         P("Universidad Tecnológica del Perú", portada), Spacer(1, 0.5 * cm), P("Ica, diciembre de 2026", portada),
         NextPageTemplate("normal"), PageBreak()]
    toc = TableOfContents(dotsMinLevel=0)
    toc.levelStyles = [ParagraphStyle("t0", fontName="TR", fontSize=12, leading=17),
                       ParagraphStyle("t1", fontName="TR", fontSize=11, leading=15, leftIndent=18)]
    h += [P("Índice", toc_t), toc, PageBreak()]

    # ---------------- Introducción
    h += [P("Introducción", h1),
          P("Este documento responde los diez puntos solicitados en la semana 17 con los resultados obtenidos en el "
            "sistema en producción. Para cada punto se indica lo solicitado, el resultado y las evidencias (capturas, "
            "tablas y diagramas). Complementa al informe principal del proyecto, donde se integrará su contenido."),
          P("Versiones al 08/12/2026: plataforma web <b>v1.6.3</b> (desplegada el 07/12/2026 en "
            "monitoreo.agricolariachuelo.org), app móvil <b>0.6.2</b> y modelo de inteligencia artificial "
            "<b>2026.10-v2</b>. Las capturas del servidor ocultan su nombre y los correos personales.")]
    h += tabla("Resumen de resultados por punto", [
        ["N.º", "Punto", "Resultado principal"],
        ["1", "Versiones, solicitud de servicio e historial de APIs", "De Spring Boot/Angular a Django + Supabase + Cloudinary (SC-01); versiones registradas en cada commit; portal de soporte; log de la API con 12 semanas de historial"],
        ["2", "Planificación PMBOK: herramientas, roles, arquitectura e infraestructura", "3 repositorios en GitHub, roles con matriz RACI y diagramas de la arquitectura e infraestructura reales"],
        ["3", "Riesgos: prototipo frente al sistema y riesgos de desarrollo y despliegue", "Mapas de navegación, comparación pantalla por pantalla y 8 riesgos ocurridos con su respuesta"],
        ["4", "SLA: imágenes, velocidad, KPI y página responsiva", "PageSpeed 100/100; páginas con sesión en 160–424 ms; miniatura 98 % más liviana que el original"],
        ["5", "Integración con la base de datos", "41 tablas (28 del dominio con su diagrama entidad-relación); restauración completa probada"],
        ["6", "Seguridad y límite de tiempo", "8 controles (ISO 27001 / OWASP): sesión de 8 h, token de 15 min, bloqueo por intentos, roles y auditoría"],
        ["7", "Servicio de despliegue", "Despliegue repetible en VPS con Docker; v1.6.3 desplegada y verificada (26 correctos, 0 errores)"],
        ["8", "Gestión de solicitudes de servicio", "Portal con INC y SOL, SLA y colas; solicitud de punta a punta (SOP-10); soporte desde la app"],
        ["9", "Control de cambios: commits y RFC", "11 solicitudes de cambio trazadas hasta sus commits"],
        ["10", "Rendimiento y capacidad", "8 peticiones simultáneas con 1 vCPU; comportamiento ante fallas de los celulares en campo"],
    ], [1.0 * cm, 5.6 * cm, ANCHO - 6.6 * cm])
    h += [PageBreak()]

    # ---------------- 1
    h += [P("1. Versiones, solicitud de servicio e historial de APIs", h1)]
    h += pide("comparar la primera versión con la actual, contar con un mecanismo de solicitud de servicio y "
              "mantener un historial de las llamadas a la API.")
    h += resultado("la primera versión (Deployment V1) usaba Spring Boot, Angular, RabbitMQ y Amazon S3. La solicitud "
                   "de cambio SC-01 (aprobada el 25/09/2026) la reemplazó por una arquitectura más simple de mantener: "
                   "Django, Supabase y Cloudinary. Desde entonces cada cambio quedó registrado en una versión.")
    h += [P("1.1 Primera versión frente a la versión actual", h2)]
    h += tabla("Primera versión frente a la versión actual", [
        ["Aspecto", "Primera versión (Deployment V1)", "Versión actual (web v1.6.3 · app 0.6.2)"],
        ["Servidor", "Spring Boot", "Django 5.2 con API REST /api/v1 (JWT)"],
        ["Web", "Angular (pruebas locales)", "Django + HTMX + Leaflet, adaptable al celular"],
        ["Base de datos", "PostgreSQL tradicional", "Supabase PostgreSQL 17 (41 tablas)"],
        ["Fotos", "Amazon S3", "Cloudinary (subida directa y miniaturas)"],
        ["Inteligencia artificial", "RabbitMQ + microservicio", "Proceso de fondo con cola en la base y YOLO (ONNX)"],
        ["Avisos", "WhatsApp (diseño)", "Telegram (SC-02)"],
        ["App", "Compilación de desarrollo", "APK 0.6.2, sin internet en campo, 3 celulares, pantalla Soporte"],
        ["Infraestructura", "VPS de prueba", "VPS con Docker, HTTPS, respaldo semanal y monitoreo externo"],
    ], [3.4 * cm, 5.2 * cm, ANCHO - 8.6 * cm])
    h += figura2(INF % "22.jpeg", APP % "p08-15", "Prototipo: selección de rol", "Versión actual: función del celular",
                 "App: del prototipo a la versión actual",
                 "Cada celular elige ser Controlador, Cámara 1 o Cámara 2 después de ingresar.")
    h += figura2(INF % "30.jpeg", WEB % "p09-19", "Prototipo: dashboard", "Versión actual: panel del fundo",
                 "Web: del prototipo al panel actual", "El panel actual muestra los indicadores del fundo.", alto=7.5 * cm)
    h += tabla("Versiones registradas", [
        ["Versión", "Fecha", "Qué agregó"],
        ["Web v1.0", "05/10/2026", "Base: datos, API de la app, web de revisión, IA y diagnóstico"],
        ["Web v1.3", "08/10", "Alertas automáticas de la IA, mapa satelital y «Ubicar plaga»"],
        ["Web v1.3.1–v1.3.3", "09/10", "Triage de la IA, miniaturas y decisión con dos cámaras"],
        ["Web v1.4 / v1.4.1", "20–30/10", "Segmentos fijos por hilera"],
        ["Web v1.5 / v1.5.1", "05/11", "Avisos por Telegram y papelera de fotos"],
        ["Web v1.6 / v1.6.1", "14/11", "Ayuda y manuales, auditoría, cabeceras de seguridad"],
        ["Web v1.6.2", "19/11", "«Reportar un problema» (portal de soporte)"],
        ["Operación", "05/12", "Respaldo semanal y exportación de logs"],
        ["Web v1.6.3", "07/12", "Enlace de soporte para la app y «Código de soporte» en errores"],
        ["App 0.2.0 → 0.6.1", "03/10–29/10", "Sincronización, laterales A/B, segmentos y límite de repeticiones"],
        ["App 0.6.2", "07/12", "Pantalla Soporte (correo al portal y código de soporte)"],
    ], [3.4 * cm, 2.6 * cm, ANCHO - 6.0 * cm])
    h += [P("1.2 Solicitud de servicio", h2),
          P("Los usuarios piden ayuda en un solo portal (Jira Service Management): «INC» para reportar una falla y «SOL» "
            "para pedir un servicio (alta de cuenta, cambio de rol, catálogos, capacitación, etc.). Se llega desde la web "
            "(«Reportar un problema») y desde la app (pantalla Soporte). El funcionamiento completo está en el punto 8.")]
    h += figura(JIRA % 21, "Portal de soporte donde el usuario crea su solicitud",
                "El usuario elige INC o SOL y ve sus solicitudes anteriores.", alto=9 * cm)
    h += [P("1.3 Historial de APIs", h2),
          P("La API /api/v1 tiene 19 servicios. Cada llamada queda en el log del servidor con la hora, el servicio, el "
            "resultado, el tiempo de respuesta, quién llamó y un código de soporte que permite ubicarla después. El log "
            "se exporta cada semana y se guarda 12 semanas.")]
    h += figura(EV % "vps_logs_vivo", "Log de la API en vivo en el servidor (05/12/2026)",
                "Cada línea es una llamada; el texto entre corchetes es el código de soporte. Correo ocultado.", alto=7 * cm)

    # ---------------- 2
    h += [PageBreak(), P("2. Planificación del proyecto (PMBOK)", h1)]
    h += pide("mostrar la gestión de las herramientas de software (repositorios y versiones), los roles, la "
              "arquitectura y la infraestructura.")
    h += resultado("la planificación se hizo con PMBOK (acta, alcance, cronograma, roles y riesgos) y se llevó a la "
                   "práctica: el código vive en tres repositorios de GitHub con ramas y versiones, los roles están en "
                   "la matriz RACI y la arquitectura que corre hoy está documentada en dos diagramas.")
    h += tabla("Herramientas de software y su uso", [
        ["Herramienta", "Para qué", "Dónde / versión"],
        ["GitHub (plataforma)", "Código de la web y la API", "Rama prueba2; versión v1.6.3"],
        ["GitHub (app)", "Código de la app móvil", "Rama fase4-sincronizacion; versión 0.6.2"],
        ["GitHub (documentación)", "Informe, manuales y bitácora", "Rama main"],
        ["Jira Software", "Scrum: backlog y sprints", "Tablero SCRUM"],
        ["Jira Service Management", "Soporte: INC, SOL y SLA", "Espacio SOP"],
        ["Docker y Traefik", "Ejecutar el sistema con HTTPS", "VPS Hostinger"],
        ["Supabase / Cloudinary", "Base de datos / fotos", "PostgreSQL 17 / plan Free"],
        ["Expo EAS", "Compilar la app (APK)", "Perfil piloto, app 0.6.2"],
        ["Google Colab y Roboflow", "Entrenar la IA", "Modelo 2026.10-v2"],
        ["UptimeRobot / Telegram", "Monitoreo externo / avisos", "Cada 5 min / bot del sistema"],
    ], [4.4 * cm, 5.0 * cm, ANCHO - 9.4 * cm])
    h += figura(INF % "11.jpeg", "Cronograma del proyecto (diagrama de Gantt)", "Informe, sección 6.7.", alto=9 * cm)
    h += figura(INF % "52.png", "Organigrama del proyecto", "Anexo 23 (AP-24).", alto=9 * cm)
    h += figura(INF % "12.jpeg", "Matriz de responsabilidades (RACI)", "Informe, sección 6.12.", alto=9 * cm)
    h += [P("2.1 Arquitectura e infraestructura reales", h2),
          P("Frente a lo planificado: el servidor es un solo Django (SC-01), la IA corre en segundo plano con YOLO en "
            "ONNX, los avisos salen por Telegram (SC-02) y se sumó la capa de operación (soporte en Jira, respaldo "
            "semanal, monitoreo externo y control de versiones). Los diagramas siguientes muestran el sistema real.")]
    h += figura_girada(EV % "pf04_arquitectura_solucion", "Arquitectura de la solución: campo, servidor y servicios en la nube",
                       "Elaborado a partir de la configuración real del servidor y del código.")
    h += figura_girada(EV % "pf04_infraestructura_operacion",
                       "Infraestructura de operación: despliegue, respaldo, monitoreo y soporte",
                       "Cada flecha es un mecanismo en funcionamiento (ver puntos 7, 8 y 9).")

    # ---------------- 3
    h += [P("3. Gestión de riesgos: prototipo y riesgos de desarrollo y despliegue", h1)]
    h += pide("validar el prototipo frente al sistema construido (navegación, formularios, diseño y componentes) y "
              "presentar los riesgos de desarrollo y despliegue.")
    h += resultado("la navegación y los formularios principales del prototipo se mantuvieron; lo que cambió está "
                   "justificado con una solicitud de cambio. Ocurrieron ocho riesgos durante el desarrollo y el "
                   "despliegue, y cada uno tuvo una respuesta aplicada.")
    h += tabla("Prototipo frente al sistema implementado", [
        ["Pantalla del prototipo", "Pantalla implementada", "Qué cambió"],
        ["Selección de rol", "Elegir función (app)", "Cada celular es Controlador, Cámara 1 o Cámara 2"],
        ["Recorrido activo", "Pasada activa (app)", "Lateral A/B, segmentos fijos y repetición máx. 2 (SC-04, SC-05)"],
        ["Sincronización", "Sincronizar (app)", "Funciona sin internet y sincroniza al volver la señal, sin duplicar"],
        ["Dashboard", "Panel del fundo (web)", "Se mantiene, con tema claro"],
        ["Revisión de detecciones", "Revisar un caso (web)", "Solo decide el especialista; la IA sugiere (SC-03)"],
        ["Mapa operativo", "Mapa del fundo y plano (web)", "Se mantiene; satélite y capas por lote"],
        ["Sesiones de captura", "Sesiones y detalle de foto (web)", "Miniatura en pantalla y original a pedido"],
        ["Configuración de alertas", "Destinatarios de Telegram (web)", "Telegram en vez de WhatsApp (SC-02)"],
        ["Tratamientos / Reportes PDF", "Reportes CSV", "Tratamientos no se implementó; reportes en CSV"],
        ["—", "Ubicar plaga, Papelera, Ayuda, Soporte, Prueba corta, Auditoría", "Agregadas durante el piloto (SC-09, SC-11)"],
    ], [4.0 * cm, 5.0 * cm, ANCHO - 9.0 * cm])
    h += figura2(INF % "33.jpeg", WEB % "p18-35", "Prototipo: mapa operativo", "Versión actual: mapa del fundo",
                 "Mapa: prototipo frente a la versión actual", "Se mantuvo el mapa con los hallazgos.", alto=7.5 * cm)
    h += figura(EV % "pf05_navegacion_web", "Mapa de navegación de la plataforma web v1.6.3",
                "A = Administrador, E = Especialista, S = Supervisor. Cada pantalla exige su permiso.", alto=15 * cm)
    h += figura(EV % "pf05_navegacion_app", "Mapa de navegación de la app móvil 0.6.2",
                "Las pantallas se habilitan según la sesión, el rol y la función del celular.", alto=15 * cm)
    h += figura(INF % "53.jpeg", "Matriz de probabilidad e impacto (plan de riesgos)", "Anexo 28 (AP-29).", alto=8 * cm)
    h += tabla("Riesgos que ocurrieron durante el desarrollo y el despliegue", [
        ["Riesgo", "Qué pasó", "Respuesta aplicada"],
        ["Borrar evidencia con la limpieza automática", "20/10: se perdieron 246 fotos de campo", "Papelera con días de gracia (v1.5)"],
        ["Afectar otros sistemas del servidor compartido", "01/11: un comando detuvo otros contenedores", "Reglas de operación: solo se tocan los recursos de Riachuelo"],
        ["Falla del certificado HTTPS", "05/10: 26 minutos sin HTTPS", "Verificar DNS antes; monitor externo"],
        ["Pérdida de la base (plan gratuito sin respaldos)", "Detectado el 04/12", "Respaldo semanal probado y copia fuera del servidor"],
        ["Perder los logs al actualizar", "05/12: error del script", "Exportación de logs corregida"],
        ["Cámaras desconectadas si el controlador se minimiza", "Pruebas de campo", "Mantener la app en pantalla (manual)"],
        ["Baja precisión inicial de la IA", "Modelo provisional con pocas detecciones", "La IA solo sugiere; decide el especialista"],
        ["Romper la app al cambiar la API", "Riesgo vigente", "No se quitan campos; los nuevos son opcionales"],
    ], [4.6 * cm, 4.6 * cm, ANCHO - 9.2 * cm])

    # ---------------- 4
    h += [PageBreak(), P("4. Niveles de servicio (SLA): imagen, velocidad, KPI y página responsiva", h1)]
    h += pide("presentar la optimización de imágenes, la velocidad de las páginas, los indicadores (KPI) y la "
              "adaptación a celulares.")
    h += resultado("la página de ingreso obtuvo 100 de rendimiento en PageSpeed (celular y computadora). Las páginas "
                   "con sesión responden entre 160 y 424 ms, muy por debajo de la meta de 1,5 s. La web nunca muestra "
                   "la foto original en las listas: la miniatura pesa 98 % menos. La web se adapta al celular.")
    h += tabla("Indicadores (KPI) medidos el 07/12/2026", [
        ["Indicador", "Meta", "Resultado"],
        ["Rendimiento PageSpeed (celular / computadora)", "≥ 90", "100 / 100"],
        ["Primer contenido visible en celular con 4G lenta", "< 1,8 s", "1,0 s"],
        ["Respuesta de las páginas con sesión (mediana)", "< 1,5 s (RNF-W01)", "160 a 424 ms"],
        ["Peso de la miniatura frente al original", "Lo menor posible", "32 KB frente a 1.899 KB (−98 %)"],
        ["Peso del visor del caso frente al original", "Original solo a pedido", "539 KB frente a 1.899 KB (−72 %)"],
        ["Disponibilidad", "Monitoreo cada 5 min", "UptimeRobot; una caída abre un incidente P1"],
        ["Respaldo (SLA-09)", "Semanal; recuperación ≤ 4 h", "Respaldo 8 s; restauración 22 s"],
    ], [7.0 * cm, 4.0 * cm, ANCHO - 11.0 * cm])
    h += figura2(EVJ % "lighthouse_movil_puntajes", EVJ % "lighthouse_ordenador_puntajes", "Celular", "Computadora",
                 "PageSpeed Insights de la página de ingreso (07/12/2026)",
                 "Rendimiento, accesibilidad y prácticas recomendadas en 100 en el celular.", alto=10.5 * cm)
    h += figura_girada(EV % "pf07_imagenes_y_tiempos", "Peso de las imágenes y tiempos de respuesta (07/12/2026)",
                       "Una bandeja de 25 casos descarga unos 0,8 MB de miniaturas; con las fotos originales serían unos 47 MB.")
    h += tabla("Metas de atención de incidentes (SLA configurados en Jira)", [
        ["Prioridad", "Primera respuesta", "Restablecimiento"],
        ["P1 (crítica)", "30 min", "4 h"],
        ["P2 (alta)", "1 h", "8 h"],
        ["P3 (media)", "4 h", "24 h"],
        ["P4 (baja)", "8 h", "96 h"],
    ], [5.0 * cm, 5.0 * cm, ANCHO - 10.0 * cm], "Horas de servicio: lunes a sábado, 06:00 a 14:00 (hora de Lima). El "
                                                  "reloj se pausa mientras se espera respuesta del usuario.")
    h += figura2(WEB % "p42-85", WEB % "p42-87", "Bandeja de casos en celular", "Revisar un caso en celular",
                 "Página responsiva: la web en un celular", "Las tablas pasan a tarjetas y el menú a una barra.", alto=10.5 * cm)

    # ---------------- 5
    h += [PageBreak(), P("5. Integración con la base de datos", h1)]
    h += pide("mostrar el esquema físico, las relaciones y restricciones, la integración con la API y el front, y la "
              "persistencia de los datos.")
    h += resultado("la base tiene 41 tablas: 28 del sistema (en el diagrama entidad-relación) y 13 internas de Django. "
                   "La app y la web llegan a la base solo a través de Django. La restauración completa de un respaldo "
                   "demostró que los datos persisten: 41 de 41 tablas recuperadas sin errores.")
    h += figura_girada(EV % "pf08_entidad_relacion", "Modelo entidad-relación del esquema real (28 tablas del sistema)",
                       "Generado desde el código desplegado. La pata de gallo marca el lado «muchos»; «→ users» indica cuántas "
                       "referencias a usuarios tiene cada tabla.")
    h += tabla("Cómo se protege la integridad de los datos", [
        ["Mecanismo", "Qué asegura"],
        ["Claves foráneas", "Cada foto pertenece a una sesión, una pasada y un lote existentes"],
        ["Restricciones CHECK (54) y UNIQUE", "No hay duplicados ni valores fuera de rango (estados, coordenadas)"],
        ["Auditoría de solo inserción", "Los registros de auditoría no se pueden editar ni borrar"],
        ["Sincronización sin duplicados", "Si la app reenvía datos por mala señal, no se duplican"],
        ["Acceso solo por Django", "Seguridad a nivel de fila (RLS) bloquea el acceso directo a la base"],
        ["Migraciones versionadas", "El esquema solo cambia con migraciones registradas"],
    ], [5.4 * cm, ANCHO - 5.4 * cm])
    h += figura(EV % "vps_respaldo", "Persistencia: respaldo y restauración de la base (05/12/2026)",
                "41 de 41 tablas restauradas en una base aislada, con sus filas y 0 errores (prueba CP-W68).", alto=7.5 * cm)
    h += figura(EVJ % "web_auditoria_filtros", "Cada acción queda guardada en la Auditoría",
                "Registro de producción del 07/12/2026.", alto=9 * cm)

    # ---------------- 6
    h += [PageBreak(), P("6. Gestión de seguridad y límite de tiempo", h1)]
    h += pide("demostrar que todas las operaciones están protegidas: contraseñas, historial de credenciales, roles, "
              "servicios protegidos y límite de tiempo de las sesiones.")
    h += resultado("cada operación pasa por al menos un control. La sesión de la web vence a las 8 horas y el acceso de "
                   "la app a los 15 minutos (se renueva solo). Cinco intentos fallidos bloquean el ingreso 15 minutos. "
                   "Los controles se ordenaron según la ISO 27001 y OWASP.")
    h += tabla("Controles de seguridad implementados", [
        ["Control", "Cómo funciona", "Referencia"],
        ["Contraseñas", "Mínimo 8 caracteres con letras y números, no comunes; guardadas cifradas (hash); cambio obligatorio en el primer ingreso", "ISO 27001 A.5.17"],
        ["Bloqueo por intentos", "5 intentos fallidos → bloqueo de 15 minutos; la API admite 10 ingresos por minuto", "A.8.5"],
        ["Límite de tiempo", "Sesión web de 8 horas que se cierra al cerrar el navegador; acceso de la app de 15 minutos que se renueva", "A.8.5 · OWASP V3"],
        ["Roles", "Administrador, Especialista, Supervisor y Operador; cada pantalla y servicio exige su permiso", "A.5.15 · A.8.2"],
        ["Servicios protegidos", "La API exige identificación y un celular autorizado; un celular revocado queda bloqueado", "A.8.3"],
        ["Cifrado", "HTTPS obligatorio y cabeceras de seguridad (HSTS, CSP, cookies seguras)", "A.8.24"],
        ["Historial", "Auditoría que no se puede borrar; registro de pedidos de cambio de contraseña y de cada celular", "A.8.15"],
        ["Respaldo y monitoreo", "Respaldo semanal probado; logs de 12 semanas; monitor externo", "A.8.13 · A.8.16"],
    ], [3.4 * cm, 9.2 * cm, ANCHO - 12.6 * cm])
    h += figura2(WEB % "p05-07", WEB % "p06-09", "Ingreso a la web", "Ingreso con error",
                 "Ingreso y mensaje de error", "Tras 5 intentos fallidos el ingreso queda bloqueado 15 minutos.", alto=7 * cm)
    h += figura(WEB % "p16-29", "Control por roles: un usuario sin permiso no puede decidir un caso",
                "El supervisor ve el caso, pero no el botón de decisión.", alto=8.5 * cm)
    h += figura2(WEB % "p28-58", WEB % "p29-60", "Usuarios y roles", "Celulares autorizados",
                 "Gestión de usuarios y celulares", "Solo el administrador crea cuentas, asigna roles y revoca celulares.", alto=7 * cm)

    # ---------------- 7
    h += [PageBreak(), P("7. Servicio de despliegue", h1)]
    h += pide("documentar el despliegue: en qué nube y versión corre, su configuración, los errores encontrados, las "
              "pruebas y la diferencia entre la primera versión y la nueva.")
    h += resultado("el sistema corre en un VPS en la nube con Docker y HTTPS. Desplegar es un proceso repetible: se "
                   "prueba en la computadora, se sube a GitHub y en el servidor un script guarda los logs, reconstruye, "
                   "aplica migraciones y ejecuta un diagnóstico. La v1.6.3 se desplegó y verificó el 07/12/2026.")
    h += tabla("Datos del despliegue", [
        ["Tema", "Detalle"],
        ["Nube", "VPS Hostinger (1 vCPU, 3,8 GB, Ubuntu) + Supabase PostgreSQL 17 + Cloudinary"],
        ["Contenedores", "Web (8 peticiones simultáneas; 0,8 CPU / 700 MB) y proceso de IA (0,7 CPU / 1,2 GB), con HTTPS"],
        ["Versión en producción", "Web v1.6.3 (07/12/2026), app 0.6.2, modelo de IA 2026.10-v2"],
        ["Configuración", "Variables de entorno en el servidor (claves de la base, fotos, Telegram, soporte); nunca en el código"],
        ["Pruebas antes de desplegar", "Revisión de configuración, migraciones y 319 pruebas automáticas (web); 168 (app)"],
        ["Pruebas después de desplegar", "Chequeo de salud cada 30 s, diagnóstico (26 correctos, 0 errores) y verificación en producción"],
        ["Registro", "Bitácora del proyecto, reporte de avance por versión e historial de GitHub"],
    ], [4.2 * cm, ANCHO - 4.2 * cm])
    h += figura(EV % "pc_git_push", "Paso 1: desde la computadora, commit y envío a GitHub",
                "Cada cambio se sube con un mensaje que lo describe.", alto=7 * cm)
    h += figura(EV % "vps_pull_logs", "Paso 2: en el servidor, actualización y contenedores sanos",
                "Nombre del servidor ocultado.", alto=8.5 * cm)
    h += figura(EV % "vps_v163_soporte_302", "Paso 3: verificación en producción de la v1.6.3 (07/12/2026)",
                "Diagnóstico con 26 correctos y 0 errores; el enlace de soporte responde y lleva al portal.", alto=9.5 * cm)
    h += tabla("Errores encontrados al desplegar y su solución", [
        ["Error", "Causa", "Solución"],
        ["Falla al construir los archivos estáticos", "Referencia rota en una librería", "Se quitó la referencia"],
        ["Certificado HTTPS sin emitir", "El dominio aún no apuntaba al servidor", "Volver a crear la web con el dominio activo"],
        ["La web no arrancaba", "Conexión a la base mal escrita o base pausada", "Conexión corregida; base reactivada"],
        ["Respaldo no funcionaba desde Django", "Faltaba la herramienta de respaldo", "Respaldo en un contenedor aparte"],
        ["Los logs no se guardaban", "Formato de tiempo no aceptado", "Corregido y probado"],
        ["Enlace de soporte respondía 405", "Solo aceptaba un tipo de petición", "Corregido con una prueba nueva (07/12)"],
    ], [5.0 * cm, 5.0 * cm, ANCHO - 10.0 * cm])

    # ---------------- 8
    h += [PageBreak(), P("8. Gestión de solicitudes de servicio", h1)]
    h += pide("presentar el mecanismo de solicitudes: cómo se registran, qué acceso tiene cada quien, qué datos se piden, "
              "sus estados y dónde quedan los registros.")
    h += resultado("toda solicitud entra por un solo portal. Cada una tiene tipo, prioridad, estado y tiempo de atención "
                   "medido, y queda registrada con su historial. El usuario ve solo lo suyo; el equipo atiende desde "
                   "colas. Se comprobó el ciclo completo con la solicitud SOP-10 y se agregó el soporte desde la app.")
    h += tabla("Ciclo de una solicitud", [
        ["Paso", "Qué pasa", "Registro"],
        ["1. Crear", "El usuario elige INC (falla) o SOL (servicio) y llena el formulario", "Ticket con fecha y autor"],
        ["2. Clasificar", "Una regla automática pone la prioridad según impacto y urgencia", "Prioridad y metas de SLA"],
        ["3. Atender", "El agente toma el ticket", "Historial del ticket"],
        ["4. Pedir datos", "Si falta información, el ticket espera al usuario (el reloj se pausa)", "SLA en pausa"],
        ["5. Resolver", "Se resuelve con un motivo de cierre", "Resolución"],
        ["6. Cerrar", "Una regla cierra lo resuelto a los 2 días sin reclamos", "Registro de la regla"],
    ], [2.6 * cm, 8.4 * cm, ANCHO - 11.0 * cm])
    h += tabla("Acceso por tipo de usuario", [
        ["Usuario", "Cómo llega", "Qué ve"],
        ["Operador de campo", "App → Soporte (correo ya redactado) o portal", "Solo sus solicitudes"],
        ["Especialista, supervisor, administrador", "Web → «Reportar un problema» o portal", "Solo sus solicitudes"],
        ["Equipo de soporte (agentes)", "Jira Service Management", "Todas, por colas y con SLA"],
        ["Monitor externo", "Correo automático", "Abre un incidente P1 si el sistema cae"],
        ["Servidor (respaldo)", "Aviso automático (regla R-10)", "Abre un incidente P2 si el respaldo falla"],
    ], [4.6 * cm, 6.0 * cm, ANCHO - 10.6 * cm])
    h += figura(JIRA % 7, "Formulario de incidente: datos que se piden",
                "Componente, impacto, urgencia, fecha y código de soporte.", alto=8.5 * cm)
    h += figura(JIRA % 0, "Colas del equipo de soporte", "Abiertos, asignados, P1 y P2, esperando al usuario y SLA por vencer.", alto=8.5 * cm)
    h += [P("8.1 Una solicitud de punta a punta (SOP-10, 07/12/2026)", h2)]
    h += figura2(EVJ % "jira_sol_01_formulario", EVJ % "jira_sol_02_creada", "Formulario SOL-07", "Solicitud creada",
                 "El usuario crea la solicitud en el portal", "Correo del usuario tapado.", alto=10 * cm)
    h += figura2(EVJ % "jira_sol_03_agente_sla", EVJ % "jira_sol_04_resuelta", "El agente la atiende con su SLA",
                 "Resuelta con su motivo", "Atención y resolución",
                 "Plazo de atención de 16 h de servicio, en pausa fuera del horario.", alto=10 * cm)
    h += figura(EVJ % "jira_sol_05_portal_cliente", "Lo que ve el usuario: la respuesta y cada cambio de estado",
                "Cada cambio de estado también le llega por correo.", alto=9 * cm)
    h += [P("8.2 Soporte desde la app móvil y avisos automáticos", h2),
          P("El operador de campo usa solo la app, a menudo sin señal. La app 0.6.2 agrega la pantalla <b>Soporte</b> "
            "(desde el ingreso y desde Ajustes): abre el correo ya redactado con los datos del celular y el último código "
            "de soporte, que crea un incidente en el portal; sin señal, el correo espera en la bandeja de salida. También "
            "abre el portal y exporta el diagnóstico. Además, si el respaldo semanal falla, la regla R-10 abre sola un "
            "incidente de prioridad alta.")]
    h += figura(EVJ % "jira_correo_support_inc", "Canal de correo del portal: los correos crean incidentes",
                "Configuración del 07/12/2026.", alto=8.5 * cm)
    h += figura(EVJ % "jira_r10_flujo", "Regla R-10: falla del respaldo → incidente automático",
                "Aviso del servidor → condición → crear incidente → prioridad alta y etiqueta «respaldo».", alto=10 * cm)

    # ---------------- 9
    h += [PageBreak(), P("9. Control de cambios: commits y RFC", h1)]
    h += pide("demostrar que los cambios se controlan con solicitudes de cambio (RFC) y quedan trazados en los commits.")
    h += resultado("cada cambio importante nace como una solicitud de cambio (formato FGPR-410-06, anexo 37), se "
                   "registra (anexo 42), se decide en un documento de decisión (ADR), se implementa en una versión y "
                   "queda en un commit de GitHub. Hay 11 solicitudes registradas.")
    h += tabla("Trazabilidad: solicitud de cambio → versión → commit", [
        ["RFC", "Cambio", "Versión", "Commit", "Estado"],
        ["SC-01", "Arquitectura Django + Supabase + Cloudinary", "Web v1.0 · app 0.2.0", "22f7b48", "Aprobada"],
        ["SC-02", "Avisos por Telegram", "v1.5 · v1.5.1", "9ef42e5 · 994de52", "En revisión"],
        ["SC-03", "Confirmación automática por la IA", "v1.3 · v1.3.1", "a94b73c · 7590182", "En revisión"],
        ["SC-04", "Laterales A y B", "app 0.4.x–0.6.1", "037b946 y siguientes", "En revisión"],
        ["SC-05", "Límite de repeticiones", "app 0.6.1", "7a95da6", "En revisión"],
        ["SC-08", "Aprobar cuentas de la app sin rol", "v1.6.1", "630e4c5", "En revisión"],
        ["SC-09", "Funciones agregadas en el piloto", "v1.3–v1.6", "9ef42e5 · 97575dc", "En revisión"],
        ["SC-10", "Soporte en Jira, respaldo y logs", "v1.6.2 · 05/12", "59094b9 · 9d59621", "En revisión"],
        ["SC-11", "Soporte desde la app", "v1.6.3 · app 0.6.2", "8ae7a7a · e71122e · c50f4af", "En revisión"],
    ], [1.5 * cm, 5.2 * cm, 3.0 * cm, 4.0 * cm, ANCHO - 13.7 * cm],
        "SC-06 y SC-07 son aclaraciones de documento, sin código. «En revisión»: implementadas y pendientes del acta "
        "del Comité de Control de Cambios.")
    h += figura(EVJ % "github_commits_prueba2", "Historial de commits en GitHub",
                "Cada commit describe el cambio y su evidencia.", alto=11 * cm)
    h += figura(EV % "pc_app_062_commit_push", "Commit de la app 0.6.2 (SC-11) después de sus pruebas (168 correctas)",
                "El mensaje del commit cita la solicitud de cambio y la decisión de diseño.", alto=8.5 * cm)

    # ---------------- 10
    h += [PageBreak(), P("10. Rendimiento y capacidad", h1)]
    h += pide("conocer los límites: usuarios simultáneos, CPU y memoria, y qué pasa si falla un celular al tomar una "
              "foto o falla el controlador.")
    h += resultado("el servidor tiene 1 vCPU y 3,8 GB y la web atiende 8 peticiones a la vez, suficiente para los 10 a 20 "
                   "operadores del piloto; las páginas con sesión responden entre 160 y 424 ms. En el campo nada depende de "
                   "internet: si un celular falla, lo capturado queda guardado y se sincroniza después.")
    h += tabla("Capacidad configurada y uso real", [
        ["Recurso", "Valor"],
        ["Servidor", "1 vCPU, 3,8 GB de RAM y 2 GB de memoria de intercambio (compartido con otros sistemas)"],
        ["Web", "2 procesos × 4 hilos = 8 peticiones simultáneas; tope 0,8 CPU y 700 MB"],
        ["Proceso de IA", "Tope 0,7 CPU y 1,2 GB; analiza las fotos en segundo plano sin frenar la sincronización"],
        ["Usuarios del piloto", "10 a 20 operadores en campo y 3 roles en la web"],
        ["Uso real", "RAM disponible 2,2 GB; disco al 58 %; páginas con sesión en 160 a 424 ms (07/12)"],
    ], [3.6 * cm, ANCHO - 3.6 * cm])
    h += tabla("Qué pasa si falla un celular en el campo", [
        ["Falla", "Qué hace el sistema"],
        ["Una cámara toma una foto mala", "El controlador pide repetirla (máximo 2 veces) y sigue"],
        ["Una cámara se apaga", "La pasada se pausa y se retoma; lo capturado queda guardado"],
        ["Falla el controlador", "La sesión queda guardada en el celular hasta sincronizar; no se pierde lo capturado"],
        ["No hay internet", "Todo se guarda en el celular y se sincroniza al volver la señal, sin duplicar"],
        ["El controlador pasa a segundo plano", "Las cámaras se desconectan: se debe mantener la app en pantalla"],
    ], [5.0 * cm, ANCHO - 5.0 * cm])
    h += figura2(APP % "p18-45", APP % "p18-47", "Repetir cámara (intento 1 de 2)", "Repetir cámara (intento 2 de 2)",
                 "Si una foto sale mal, el controlador pide repetir", "Límite de repeticiones (SC-05).", alto=10 * cm)
    h += figura2(APP % "p20-52", APP % "p24-64", "Pasada en pausa", "Sesión con datos sin sincronizar",
                 "La sesión no se pierde si algo falla", "Lo capturado queda en el celular hasta sincronizar.", alto=10 * cm)

    # ---------------- Cierre
    h += [PageBreak(), P("Estado de cierre", h1),
          P("Los diez puntos tienen su resultado y su evidencia. Al 08/12/2026 quedan en curso cuatro acciones de cierre "
            "que no cambian los resultados presentados:")]
    h += V(["Compilar e instalar la app 0.6.2 en los tres celulares del piloto y probar la pantalla Soporte en campo.",
            "Conectar el servidor con la regla R-10 (dirección y clave del aviso) y probar un aviso de falla simulada.",
            "Ejecutar la prueba de carga preparada (hasta 20 usuarios a la vez durante 3 minutos; aprueba con menos de "
            "1 % de errores y el 95 % de las respuestas en menos de 0,8 s), fuera del horario de campo.",
            "Etiquetar las versiones en GitHub y llevar las solicitudes SC-02 a SC-11 al acta del comité."])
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

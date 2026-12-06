# Manual de configuración del soporte en Jira — versión de formato tradicional (sin diseño).
# Letra serif negra, títulos numerados, tablas de líneas simples, figuras con su número y título, márgenes normales.
# Las capturas (con sus marcos y señalizaciones rojas) se extraen del PDF anterior con: pdfimages -j orig.pdf img/f
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, PageBreak, Preformatted, Image, NextPageTemplate)
from reportlab.platypus.tableofcontents import TableOfContents

L = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("TR", L + "LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("TRB", L + "LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("TRI", L + "LiberationSerif-Italic.ttf"))
pdfmetrics.registerFont(TTFont("TRBI", L + "LiberationSerif-BoldItalic.ttf"))
pdfmetrics.registerFont(TTFont("MO", L + "LiberationMono-Regular.ttf"))
registerFontFamily("TR", normal="TR", bold="TRB", italic="TRI", boldItalic="TRBI")

W, H = A4
MARGEN = 2.5 * cm
ANCHO = W - 2 * MARGEN
NEGRO = colors.black
IMG = "img/f-%03d.jpg"
J = "https://oscoscantonio.atlassian.net"
SOP = J + "/jira/servicedesk/projects/SOP"

# ------------------------------------------------------------------ estilos
cuerpo = ParagraphStyle("cuerpo", fontName="TR", fontSize=12, leading=18, alignment=TA_JUSTIFY, spaceAfter=8)
lista = ParagraphStyle("lista", parent=cuerpo, leftIndent=18, bulletIndent=4, spaceAfter=4)
h1 = ParagraphStyle("h1", keepWithNext=1, fontName="TRB", fontSize=14, leading=20, spaceBefore=6, spaceAfter=10, textColor=NEGRO)
h2 = ParagraphStyle("h2", keepWithNext=1, fontName="TRB", fontSize=12, leading=18, spaceBefore=8, spaceAfter=6)
h3 = ParagraphStyle("h3", keepWithNext=1, fontName="TRBI", fontSize=12, leading=18, spaceBefore=4, spaceAfter=4)
fig_num = ParagraphStyle("fig_num", fontName="TRB", fontSize=12, leading=16, spaceBefore=6)
fig_tit = ParagraphStyle("fig_tit", fontName="TRI", fontSize=12, leading=16, spaceAfter=4)
nota = ParagraphStyle("nota", fontName="TR", fontSize=10.5, leading=14, alignment=TA_JUSTIFY, spaceAfter=10)
celda = ParagraphStyle("celda", fontName="TR", fontSize=10.5, leading=13.5)
celda_b = ParagraphStyle("celda_b", parent=celda, fontName="TRB")
codigo = ParagraphStyle("codigo", fontName="MO", fontSize=10, leading=14, leftIndent=24, spaceBefore=2, spaceAfter=8)
portada_t = ParagraphStyle("pt", fontName="TRB", fontSize=20, leading=28, alignment=TA_CENTER, spaceAfter=18)
portada = ParagraphStyle("p", fontName="TR", fontSize=13, leading=20, alignment=TA_CENTER)
toc_t = ParagraphStyle("toc_t", fontName="TRB", fontSize=14, leading=20, alignment=TA_CENTER, spaceAfter=14)

CONT = {"fig": 0, "tab": 0}


class Doc(BaseDocTemplate):
    def __init__(self, ruta):
        super().__init__(ruta, pagesize=A4, leftMargin=MARGEN, rightMargin=MARGEN, topMargin=MARGEN,
                         bottomMargin=MARGEN, title="Manual de configuración del soporte en Jira — SIMDPCVAR",
                         author="Project Manager SIMDPCVAR",
                         subject="Jira Service Management (espacio SOP); demostración de logs y respaldos")
        fr = Frame(MARGEN, MARGEN, ANCHO, H - 2 * MARGEN, id="f", leftPadding=0, rightPadding=0, topPadding=0,
                   bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="portada", frames=[fr]),
                               PageTemplate(id="normal", frames=[fr], onPage=self.pie)])

    @staticmethod
    def pie(c, doc):
        c.saveState()
        c.setFont("TR", 11)
        c.drawCentredString(W / 2, 1.3 * cm, str(doc.page))
        c.restoreState()

    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name in ("h1", "h2"):
            nivel = 0 if f.style.name == "h1" else 1
            texto = f.getPlainText()
            clave = f"s{id(f)}"
            self.canv.bookmarkPage(clave)
            self.canv.addOutlineEntry(texto, clave, level=nivel, closed=nivel == 0)
            self.notify("TOCEntry", (nivel, texto, self.page, clave))


def P(t, s=cuerpo):
    return Paragraph(t, s)


def V(items):
    return [Paragraph(x, lista, bulletText="•") for x in items]


def N(items):
    return [Paragraph(x, lista, bulletText=f"{i}.") for i, x in enumerate(items, 1)]


def enlace(texto, url):
    return f'<a href="{url}"><u>{texto}</u></a>'


def tabla(titulo, filas, anchos, nota_txt=None):
    CONT["tab"] += 1
    data = [[Paragraph(x, celda_b if i == 0 else celda) for x in f] for i, f in enumerate(filas)]
    t = Table(data, colWidths=anchos, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, NEGRO), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    cab = [P(f"Tabla {CONT['tab']}", fig_num), P(titulo, fig_tit)]
    partes = cab + [t]
    if nota_txt:
        partes.append(P(f"<i>Nota.</i> {nota_txt}", nota))
    else:
        partes.append(Spacer(1, 10))
    return KeepTogether(partes)


def figura(n_img, titulo, pasos=None, nota_txt=None):
    CONT["fig"] += 1
    ancho = 14 * cm
    alto = ancho * (1018 if n_img in (13, 21) else 1004) / 1600
    partes = [P(f"Figura {CONT['fig']}", fig_num), P(titulo, fig_tit), Image(IMG % n_img, width=ancho, height=alto)]
    partes.append(P("<i>Nota.</i> " + (nota_txt or "Los marcos rojos numerados señalan dónde hacer clic; el número "
                                        "coincide con el globo explicativo y con el paso del procedimiento."), nota))
    bloque = [KeepTogether(partes)]
    if pasos:
        bloque += N(pasos) + [Spacer(1, 6)]
    return bloque


def ubicacion(ruta, enlaces):
    txt = f"<b>Ubicación.</b> {ruta}."
    if enlaces:
        txt += " Enlace directo: " + "; ".join(enlace(t, u) for t, u in enlaces) + "."
    return P(txt)


def justificacion(items):
    return [KeepTogether([P("<b>Justificación.</b>")] + V(items))]


def comando(txt):
    return Preformatted(txt, codigo)


def paso(titulo, cmd, resultado, explicacion, salida=None):
    b = [P(titulo, h3), P("<b>Comando:</b>"), comando(cmd), P(f"<b>Resultado esperado:</b> {resultado}")]
    if salida:
        b += [P("Ejemplo de salida:"), comando(salida)]
    b.append(P(f"<b>Explicación para la presentación:</b> <i>{explicacion}</i>"))
    return [KeepTogether(b)]


# ------------------------------------------------------------------ contenido
def contenido():
    h = []
    # Portada
    h += [NextPageTemplate("portada"), Spacer(1, 4 * cm),
          P("Manual de configuración del soporte en Jira", portada_t),
          P("Sistema inteligente para el monitoreo y detección de plagas en cultivos de vid (SIMDPCVAR)", portada),
          Spacer(1, 0.6 * cm), P("Agrícola Riachuelo S.A.C.", portada),
          Spacer(1, 2.5 * cm),
          P("Jira Service Management (plan Free) · espacio Soporte (clave SOP)", portada),
          P("Incluye la demostración de logs y respaldos del servidor (VPS)", portada),
          Spacer(1, 3.5 * cm),
          P("Curso Integrador II: Sistemas", portada),
          P("Facultad de Ingeniería de Sistemas e Informática", portada),
          P("Universidad Tecnológica del Perú", portada),
          Spacer(1, 0.6 * cm), P("Ica, diciembre de 2026", portada),
          NextPageTemplate("normal"), PageBreak()]

    # Índice
    toc = TableOfContents(dotsMinLevel=0)
    toc.levelStyles = [ParagraphStyle("t0", fontName="TR", fontSize=12, leading=17, leftIndent=0, firstLineIndent=0),
                       ParagraphStyle("t1", fontName="TR", fontSize=11, leading=15, leftIndent=18, firstLineIndent=0)]
    h += [P("Índice", toc_t), toc, PageBreak()]

    # Presentación
    h += [P("Presentación", h1),
          P("Este manual explica <b>dónde</b> está cada parte de la configuración del soporte en Jira, <b>cómo</b> se "
            "llega a ella y se revisa, y <b>por qué</b> se configuró de esa manera, de modo que pueda explicarse al "
            "profesor o a un auditor. La configuración se aplicó y se probó el 05/12/2026 (núcleo mínimo). El detalle "
            "técnico está en <i>00-contexto/14-soporte-jira-incidentes-sla-y-logs.md</i> de la carpeta de "
            "documentación."),
          P("La segunda parte (secciones 15 a 19) es una guía para demostrar en la consola del servidor que los "
            "registros (logs) se guardan y que el respaldo semanal de la base de datos funciona, con el comando, el "
            "resultado esperado y una explicación sencilla para cada paso."),
          P("<b>Cómo leer las capturas.</b> Cada captura tiene marcos rojos numerados. El número del marco es el mismo "
            "del globo rojo con la explicación y del paso del procedimiento; la flecha une el globo con el lugar donde "
            "hacer clic. Los textos subrayados del documento son enlaces que abren la pantalla exacta en Jira (hay que "
            "haber iniciado sesión en el sitio de soporte). Los correos de las capturas se taparon a propósito, porque "
            "la carpeta de documentación es pública."),
          PageBreak()]

    # 1
    h += [P("Parte 1. Configuración del soporte en Jira", h1),
          P("1. Mapa de Jira: ¿dónde estoy?", h2),
          P("Jira reúne cinco «zonas» que se parecen mucho, y casi toda la confusión viene de entrar en la zona "
            "equivocada. Antes de buscar una opción conviene ubicar en cuál de ellas se está (Tabla 1).")]
    h += [tabla("Zonas de Jira y qué contiene cada una", [
        ["Zona", "Cómo se llega", "Qué hay ahí"],
        ["A. Espacio Soporte (vista del agente)", "Menú izquierdo → Espacio → Soporte",
         "Colas, tickets (SOP-8, SOP-9…) e informes. Aquí se trabaja cada día. " + enlace("Colas", SOP + "/queues/custom/8")],
        ["B. Configuración del espacio", "En «Soporte», botón ··· → Configuración del espacio",
         "Tipos de solicitud, formulario INC, nombres de estado para el cliente, SLA, automatización, correo y colas. "
         "Casi todo el soporte se configura aquí. " + enlace("Configuración", SOP + "/settings/details")],
        ["C. Configuración global (rueda de engranaje)", "Rueda de engranaje arriba a la derecha → Actividades",
         "Resoluciones, campos personalizados, pantallas y editor de flujos. Afecta a todo el sitio, no solo a SOP. "
         + enlace("Resoluciones", J + "/secure/admin/ViewResolutions.jspa")],
        ["D. Portal del cliente", "Enlace del portal (lo usan los usuarios)",
         "Lo que ve el usuario: bienvenida, formulario INC y «Solicitudes». " + enlace("Portal", J + "/servicedesk/customer/portal/1")],
        ["E. Aplicaciones", "Menú izquierdo → Aplicaciones, o rueda de engranaje → Aplicaciones",
         "Catálogo de aplicaciones del Marketplace. No tiene nada del soporte y no se usa."],
    ], [4.0 * cm, 4.6 * cm, ANCHO - 8.6 * cm])]
    h += [P("<b>Confusiones frecuentes.</b>", ParagraphStyle("kn", parent=cuerpo, keepWithNext=1))] + V([
        "«Formularios» (dentro de Configuración del espacio) no es el formulario del portal. El formulario INC se "
        "edita en Tipos de solicitudes → Incidentes → INC; «Formularios» está vacío a propósito.",
        "«Aplicaciones» no es «Soporte». Para ver tickets se entra por Espacio → Soporte.",
        "Hay dos sitios de Atlassian: el de soporte (oscoscantonio.atlassian.net, espacio SOP) y el del equipo de "
        "desarrollo (agricolariachuelo.atlassian.net, tablero SCRUM). Si no aparece «Soporte», hay que revisar en qué "
        "sitio se está.",
        "La rueda de engranaje es la configuración global: lo que se cambie ahí (por ejemplo, una resolución) se aplica a todos "
        "los espacios."])
    h += [tabla("Cómo se reparte la configuración del soporte entre las zonas", [
        ["Qué se configuró", "Zona", "Sección"],
        ["Colas del agente", "A / B", "2"],
        ["Tipo de solicitud y formulario INC (Impacto, Urgencia, Componente, Fecha, Código de soporte)", "B (campos: C)", "4"],
        ["Nombres de estado que ve el usuario", "B", "5"],
        ["Flujo de trabajo (estado «Esperando por el cliente», transiciones 131 y 141)", "B → editor de C", "6"],
        ["Resoluciones (motivo del cierre)", "C", "7"],
        ["SLA (primera respuesta y restablecimiento, calendario, pausas)", "B", "8"],
        ["Automatización (R-01, R-04, R-05 y reglas del monitor)", "B", "9"],
        ["Canal de correo del monitor", "B", "10"],
        ["Portal del cliente", "D", "12"],
    ], [ANCHO - 5.4 * cm, 3.4 * cm, 2.0 * cm])]

    # 2
    h += [P("2. Entrar al espacio Soporte y usar las colas", h2),
          ubicacion("Menú izquierdo → Espacio → Soporte → Colas", [("Todos los abiertos (cola 8)", SOP + "/queues/custom/8")])]
    h += figura(0, "Vista del agente: el espacio «Soporte» y sus colas", [
        "Abrir el espacio <b>Soporte</b> en el menú izquierdo (marco 1).",
        "Desplegar <b>Colas</b> (marco 2) y elegir la que se necesita.",
        "No entrar por «Aplicaciones» (marco 3) ni por la rueda de engranaje (marco 4) para trabajar tickets."])
    h += [tabla("Colas del espacio Soporte", [
        ["Cola (ID)", "Qué muestra", "Uso"],
        ["Todos los abiertos (8)", "Todo lo que no está terminado", "Revisión general al inicio del turno"],
        ["Asignados a mí (9)", "Lo asignado a quien mira", "Trabajo personal del agente"],
        ["P1 y P2 sin resolver (10)", "Incidentes de prioridad Highest y High abiertos", "Atender primero (triage)"],
        ["Esperando al usuario (34)", "Tickets en «Esperando por el cliente»", "Seguimiento: el SLA está en pausa"],
        ["SLA por vencer, menos de 1 h (35)", "Tickets con menos de 1 h de SLA o ya vencidos", "Evitar incumplimientos"],
    ], [4.6 * cm, 6.0 * cm, ANCHO - 10.6 * cm])]
    h += justificacion([
        "Las colas en inglés que traía la plantilla («All open», «Open tasks») mezclaban tickets terminados con "
        "abiertos porque dependían de la resolución. Las nuevas filtran por estado y están en español.",
        "Ordenan el trabajo según ITIL 4 (gestión de incidentes): primero lo de mayor prioridad, después lo que está por "
        "vencer, y aparte lo que depende del usuario."])

    # 3
    h += [P("3. Configuración del espacio y configuración global", h2),
          ubicacion("Soporte → ··· → Configuración del espacio (zona B); rueda de engranaje → Actividades (zona C)",
                    [("Configuración del espacio SOP", SOP + "/settings/details"),
                     ("Resoluciones", J + "/secure/admin/ViewResolutions.jspa")])]
    h += figura(1, "El botón «···» junto a «Soporte» lleva a la configuración del espacio", [
        "Pasar el mouse sobre «Soporte» y hacer clic en <b>···</b> (marco 1).",
        "Elegir <b>Configuración del espacio</b> (marco 2)."])
    h += figura(2, "Dentro de la configuración del espacio SOP el menú izquierdo cambia", [
        "Comprobar arriba a la izquierda que diga «Configuración del espacio» y «Soporte» (marco 1).",
        "<b>Gestión de solicitudes</b> (marco 2) agrupa tipos de solicitud, flujos, colas y SLA.",
        "<b>Automatización</b> (marco 3) tiene las reglas.",
        "La clave <b>SOP</b> (marco 4) es el prefijo de los tickets y no se cambia."])
    h += figura(3, "La rueda de engranaje abre la configuración global de Jira", [
        "La rueda de engranaje (marco 1) es para lo que afecta a todo el sitio.",
        "<b>Sistema</b> (marco 2): zona horaria y ajustes generales.",
        "<b>Espacio</b> (marco 3): la lista de espacios.",
        "<b>Actividades</b> (marco 4): resoluciones, campos personalizados y pantallas."])
    h += justificacion([
        "Separar las dos zonas evita romper otros espacios: en la configuración del espacio solo cambia SOP; en la rueda de engranaje cambia "
        "todo el sitio. Por eso las resoluciones y los campos (globales) se crearon una sola vez y luego se usaron en SOP."])

    # 4
    h += [P("4. Tipo de solicitud INC y su formulario", h2),
          ubicacion("Configuración del espacio → Gestión de solicitudes → Tipos de solicitudes → Incidentes → «INC – "
                    "Reportar un incidente del sistema»",
                    [("Tipos de solicitud: Incidentes", SOP + "/settings/request-types/category/incidents"),
                     ("Formulario INC", SOP + "/settings/request-types/category/incidents/request-type/10/request-form")])]
    h += figura(4, "Menú «Gestión de solicitudes» y la opción «Formularios», que no se usa", [
        "Abrir <b>Tipos de solicitudes → Incidentes</b> (marco 1).",
        "No usar «Formularios» (marco 2): es otra función (formularios avanzados) y no se usa.",
        "Desde aquí también se llega a <b>Flujos de trabajo</b> (marco 3) y <b>SLA</b> (marco 4)."])
    h += figura(5, "Tipos de solicitud de la categoría Incidentes", [
        "Hacer clic en el nombre <b>INC – Reportar un incidente del sistema</b> (marco 1)."])
    h += figura(6, "Editor del formulario INC (lo que el usuario llena en el portal)", [
        "En la pestaña <b>Formulario de solicitud</b> (marco 1) están los campos (marco 2). Se ordenan arrastrando; con "
        "la flecha de la derecha se edita la ayuda de cada uno.",
        "Para guardar cambios se pulsa <b>Guardar cambios</b> abajo. La pestaña <b>Estados del flujo de trabajo</b> "
        "(marco 3) se explica en la sección 5."])
    h += [tabla("Campos del formulario INC", [
        ["Campo (ID)", "Obligatorio", "Para qué sirve"],
        ["Resumen", "Sí", "Título corto del problema"],
        ["Componente afectado (customfield_10096)", "No", "App, web, API, IA, sincronización, avisos, inicio de sesión… "
                                                            "Orienta al agente correcto"],
        ["Impacto (customfield_10004)", "No", "Crítico / Alto / Medio / Bajo: cuánta gente y trabajo se detiene"],
        ["Urgencia (customfield_10046)", "No", "Alta / Media / Baja: si hay forma de seguir trabajando"],
        ["Fecha y hora en que ocurrió (customfield_10097)", "No", "Para buscar el momento en los logs del VPS"],
        ["Código de soporte (traceId) (customfield_10098)", "No", "El código que muestra la app o la web al fallar; une "
                                                                   "el ticket con el log exacto"],
        ["Descripción", "No", "Detalle libre"],
    ], [5.6 * cm, 2.4 * cm, ANCHO - 8.0 * cm])]
    h += justificacion([
        "Impacto × Urgencia es la forma que recomienda ITIL 4 para fijar la prioridad sin depender de la opinión de quien "
        "atiende: la regla R-01 la calcula sola (sección 9).",
        "El Código de soporte (traceId) y la fecha responden a la pregunta «¿dónde están los logs?»: Jira no guarda "
        "logs, guarda el código que apunta al log del VPS.",
        "Los campos nuevos son opcionales a propósito: el monitor de disponibilidad crea tickets INC por correo y no "
        "puede llenar campos; si fueran obligatorios, esos correos dejarían de crear tickets.",
        "Los campos son globales (zona C): se crearon una vez y se agregaron a las pantallas 10001 y 10002 de incidentes "
        "para que aparezcan en el editor (" + enlace("campos personalizados", J + "/jira/settings/issues/fields") + ", "
        + enlace("pantallas", J + "/secure/admin/ViewFieldScreens.jspa") + ")."])
    h += figura(7, "El mismo formulario visto por el usuario en el portal",
                nota_txt="El correo del usuario está oculto.")

    # 5
    h += [P("5. Nombres de estado que ve el usuario", h2),
          ubicacion("Formulario INC → pestaña «Estados del flujo de trabajo»",
                    [("Formulario INC", SOP + "/settings/request-types/category/incidents/request-type/10/request-form")])]
    h += figura(8, "A la izquierda el estado interno; a la derecha lo que lee el usuario", [
        "La columna izquierda (marco 1) es el estado interno de Jira; no se edita aquí.",
        "En la columna derecha (marco 2) se escribe el nombre que verá el usuario.",
        "Se pulsa <b>Guardar</b> (marco 3)."])
    h += [tabla("Estados internos y nombres para el usuario", [
        ["Estado interno", "Lo que ve el usuario"],
        ["Abierta", "Recibido"], ["Work in progress", "En atención"], ["Pending", "En espera de un proveedor externo"],
        ["Esperando por el cliente", "Esperando tu respuesta"], ["Completado", "Resuelto: avísanos si sigue fallando"],
        ["Cerrada", "Cerrado"], ["Cancelado", "Cancelado"],
    ], [6.0 * cm, ANCHO - 6.0 * cm])]
    h += justificacion([
        "Los usuarios son personal de campo: necesitan frases claras en español y saber si les toca hacer algo "
        "(«Esperando tu respuesta»).",
        "No se renombraron los estados globales (en inglés) porque los usan el JQL de los SLA, las colas y las reglas; "
        "cambiar solo el nombre para el cliente no rompe nada."])

    # 6
    h += [P("6. Flujo de trabajo de incidentes", h2),
          ubicacion("Formulario INC → «Gestionar flujo de trabajo» → «Visualizar y editar flujo de trabajo»",
                    [("Editor del flujo «SOP: Incident Management workflow»",
                      J + "/jira/settings/issues/workflows/ca8b1749-f2ab-4456-a134-ab960f41c452"),
                     ("Flujos del espacio SOP", J + "/plugins/servlet/project-config/SOP/workflows")])]
    h += figura(9, "Acceso al editor del flujo desde el tipo de solicitud", [
        "Abrir <b>Gestionar flujo de trabajo</b> (marco 1).",
        "Elegir <b>Visualizar y editar flujo de trabajo</b> (marco 2)."])
    h += figura(10, "Editor del flujo en modo diagrama", [
        "Cambiar a <b>Texto</b> (marco 1) para ver los identificadores.",
        "El diagrama (marco 2) muestra los estados y las flechas (transiciones)."])
    h += figura(11, "Vista «Texto»: transiciones desde Open")
    h += figura(12, "Vista «Texto»: el estado «Esperando por el cliente» y su salida")
    h += [tabla("Transiciones del flujo de incidentes", [
        ["Transición (ID)", "De → a", "Quién la usa"],
        ["Investigate (31)", "Abierta → Work in progress", "Agente, al empezar"],
        ["Pending (51)", "Abierta / En atención → Pending", "Agente, si depende de un proveedor"],
        ["Pedir información (131) — nueva", "Abierta / Work in progress → Esperando por el cliente (10004)",
         "Agente, cuando le falta un dato al usuario"],
        ["Respuesta del usuario (141) — nueva", "Esperando por el cliente → Work in progress", "Regla R-04, cuando el usuario comenta"],
        ["Resolve (111)", "→ Completado (también desde 10004 y Pending)", "Agente; pide resolución"],
        ["Cancel (101)", "→ Cancelado (también desde 10004)", "Agente; pide resolución"],
        ["Back to work in progress (121)", "Completado → Work in progress", "Reapertura; borra la resolución"],
        ["Close (91)", "→ Cerrada", "Regla R-05 o agente"],
    ], [5.0 * cm, 6.0 * cm, ANCHO - 11.0 * cm])]
    h += justificacion([
        "Cada estado dice quién tiene la tarea (ITIL 4): el equipo (Work in progress), un tercero (Pending) o el usuario "
        "(Esperando por el cliente). Así el SLA solo se pausa cuando la espera no depende del equipo.",
        "Antes no existía «Esperando por el cliente»: pedir un dato al usuario dejaba el reloj corriendo. Se agregó con "
        "las transiciones 131 y 141 sin borrar ni renombrar ningún estado (cambio aditivo y de bajo riesgo).",
        "Resolver y Cancelar exigen una resolución para saber cómo terminó cada caso (sección 7).",
        "Se cambió con la API de flujos, validando antes de publicar (0 errores). Para editar a mano: «Añadir transición» "
        "en la barra superior y «Actualizar flujo de trabajo»."])

    # 7
    h += [P("7. Resoluciones (motivo del cierre)", h2),
          ubicacion("Rueda de engranaje → Actividades → Resoluciones (zona C, global)",
                    [("Ver resoluciones", J + "/secure/admin/ViewResolutions.jspa")])]
    h += figura(13, "Resoluciones del sitio", [
        "Confirmar arriba que se está en <b>Actividades</b> (marco 1).",
        "La tabla (marco 2) lista las resoluciones; «Editar» cambia el nombre o la descripción."])
    h += [tabla("Resoluciones configuradas", [
        ["Resolución (ID)", "Cuándo se usa"],
        ["Resuelto (10000)", "Se atendió con una solución definitiva"],
        ["Cancelado por el usuario (10001)", "El usuario retiró el pedido o el problema desapareció"],
        ["Resuelto con solución temporal (10002)", "Se restableció con un rodeo; la causa raíz va al Product Backlog"],
        ["Duplicado (10003)", "Ya existía otro ticket del mismo problema (se enlaza)"],
        ["Reclasificado (10004)", "Era una solicitud y no un incidente, o al revés"],
        ["Sin respuesta del usuario (10005)", "El usuario no respondió cuando se le pidió información"],
    ], [6.4 * cm, ANCHO - 6.4 * cm])]
    h += justificacion([
        "El sitio no tenía ninguna resolución: las colas mostraban tickets cerrados como abiertos y no se podía marcar un "
        "duplicado. El estado dice dónde está el ticket; la resolución dice cómo terminó (ITIL 4).",
        "Permiten medir bien los KPI: los Duplicado y Reclasificado se excluyen de los indicadores de incidentes.",
        "Prueba: al cancelar SOP-9 quedó «Cancelado por el usuario»."])

    # 8
    h += [P("8. Acuerdos de nivel de servicio (SLA)", h2),
          ubicacion("Configuración del espacio → Gestión de solicitudes → SLA", [("SLA del espacio SOP", SOP + "/settings/sla")])]
    h += figura(14, "Lista de SLA y metas del tiempo de restablecimiento", [
        "<b>Tiempo de primera respuesta</b> (marco 1): cuánto tarda el equipo en contestar.",
        "<b>Tiempo de restablecimiento</b> (marco 2): cuánto tarda en volver a funcionar. Se abre con la flecha de la "
        "derecha.",
        "Cada meta usa el calendario <b>Horario piloto Riachuelo</b> y depende de la prioridad (marco 3). El calendario "
        "se ve con el icono de calendario junto a «Añadir SLA»."])
    h += figura(15, "Condiciones del SLA de restablecimiento: inicio, pausa y fin", [
        "Empieza al crear la incidencia (marco 1).",
        "Se pausa en «Esperando por el cliente» y «Pending» (marco 2).",
        "Termina en Cancelado, Completado o Cerrada (marco 3).",
        "Después de editar se pulsa «Guardar» al final de la página."])
    h += [tabla("Metas de SLA por prioridad", [
        ["Prioridad", "Restablecimiento", "Primera respuesta"],
        ["P1 Highest", "4 h", "30 min"], ["P2 High", "8 h", "1 h (comprobado en SOP-9)"],
        ["P3 Medium", "24 h", "4 h"], ["P4 Low", "96 h", "8 h"],
    ], [4.0 * cm, 5.0 * cm, ANCHO - 9.0 * cm],
        "Las horas son de servicio: lunes a sábado de 06:00 a 14:00 (hora de Lima). Un P2 reportado a las 13:00 vence "
        "el día hábil siguiente.")]
    h += justificacion([
        "Las metas vienen del informe (14.7.5) y se cuentan en el horario real del piloto: no tiene sentido medir de "
        "noche cuando nadie atiende.",
        "La pausa evita castigar al equipo por esperas que no controla (usuario o proveedor).",
        "Simplificación aceptada: Completado detiene el SLA; si el usuario reabre, Jira abre un ciclo nuevo "
        "(comportamiento estándar).",
        "Prueba con SOP-9 (CP-J03 y CP-J05): primera respuesta cumplida al pedir información; restablecimiento en pausa "
        "y luego corriendo al responder el usuario."])

    # 9
    h += [P("9. Automatización (reglas)", h2),
          ubicacion("Configuración del espacio → Automatización", [("Automatización del espacio SOP", SOP + "/settings/automate")])]
    h += figura(16, "Pantalla de automatización del espacio", [
        "<b>Flujos</b> (marco 1) es la lista de reglas.",
        "<b>Registro de auditoría</b> (marco 2) muestra cada ejecución y sirve como evidencia de que una regla funcionó.",
        "<b>Uso</b> (marco 3) muestra cuántas ejecuciones se gastaron en el mes (el plan Free tiene cupo).",
        "El interruptor <b>Habilitado</b> (marco 4) activa o pausa una regla sin borrarla."])
    h += figura(17, "Lista de reglas con su interruptor")
    h += figura(18, "Ejemplo: regla R-04 abierta (disparador, condiciones y acción)", [
        "Se hace clic en el nombre de la regla para abrirla. Arriba está el disparador (marco 1).",
        "Las condiciones (marcos 2 y 3) filtran cuándo actúa.",
        "La acción (marco 4) es lo que hace. Para guardar cambios: «Save», arriba a la derecha."])
    h += [tabla("Reglas de automatización activas", [
        ["Regla", "Qué hace", "Por qué"],
        ["R-01 Prioridad P1…P4 (4 reglas)", "Pone la prioridad según Impacto × Urgencia (Tabla siguiente)",
         "Prioridad objetiva (ITIL 4); el SLA elige su meta por prioridad"],
        ["R-04 El usuario responde", "Si el informante comenta un INC en «Esperando por el cliente», lo pasa a «En "
                                     "atención» (transición 141)", "El reloj vuelve a correr solo"],
        ["R-05 Cierre automático", "Todos los días a las 09:00 (Lima) cierra los tickets en Completado sin cambios en 2 días",
         "Deja al usuario 2 días para decir «sigue fallando»"],
        ["Monitor: P1 para caídas", "Pone P1 a los tickets que crea el correo del monitor", "Una caída total es lo más grave"],
        ["Monitor: cerrar cuando vuelve", "Cierra el incidente cuando el monitor avisa que el servicio volvió",
         "Registro automático del restablecimiento"],
    ], [4.2 * cm, 6.4 * cm, ANCHO - 10.6 * cm])]
    h += [tabla("Matriz de prioridad que aplica R-01 (Impacto × Urgencia)", [
        ["Impacto \\ Urgencia", "Alta", "Media", "Baja"],
        ["Crítico", "P1", "P1", "P1"], ["Alto", "P1", "P1", "P1"], ["Medio", "P2", "P2", "P3"], ["Bajo", "P3", "P3", "P4"],
    ], [4.6 * cm, 3.0 * cm, 3.0 * cm, 3.0 * cm])]
    h += justificacion([
        "Cada regla de R-01 tiene una condición JQL por identificador de opción (por ejemplo, P2: cf[10004] = 10002 AND "
        "cf[10046] in (10020, 10021)). En el plan Free, las ejecuciones que no llegan a la acción no gastan cupo; por eso "
        "se usaron 4 reglas simples en vez de una con ramas.",
        "Prueba CP-J01: SOP-9 con Impacto Medio y Urgencia Alta quedó en High (P2) con metas de 1 h y 8 h. R-04 se probó "
        "con SOP-9: volvió a «En atención» en menos de 12 segundos.",
        "Las dos reglas del monitor no se tocaron (ya funcionaban)."])

    # 10
    h += [P("10. Canal de correo y monitor de disponibilidad", h2),
          ubicacion("Configuración del espacio → Canales y autoservicio → Correo electrónico",
                    [("Canal de correo del espacio SOP", SOP + "/settings/email")])]
    h += figura(19, "Buzones conectados (direcciones ocultas)", [
        "El buzón del monitor (marco 1) convierte cada alerta en un ticket del tipo INC.",
        "El buzón general (marco 2) crea «Emailed request».",
        "«Ver registros» muestra los correos recibidos y si se creó el ticket."])
    h += justificacion([
        "Cuando el servicio se cae, el monitor (UptimeRobot) envía un correo y Jira abre el incidente solo, sin esperar a "
        "que un usuario lo reporte.",
        "Se creó un tipo oculto «INC-MON» (id 43), pero Jira no lo ofrece en el selector del correo; por eso el monitor "
        "sigue usando INC. Funciona igual porque los campos nuevos son opcionales."])

    # 11
    h += [P("11. Cómo se ve un ticket configurado (evidencia SOP-9)", h2),
          ubicacion("Cola o buscador → SOP-9", [("SOP-9 (ticket de prueba, cancelado)", J + "/browse/SOP-9")])]
    h += figura(20, "Ticket de prueba SOP-9 con estado, resolución, SLA y campos", [
        "Arriba a la derecha están el estado y la resolución (marco 1). Para cambiar el estado se hace clic en el botón "
        "del estado.",
        "El panel SLA (marco 2) muestra las metas según la prioridad.",
        "Impacto y Urgencia (marco 3) son los que usa R-01."])
    h += justificacion([
        "SOP-9 se creó solo para probar (etiqueta «prueba») y se canceló al terminar. Sirve como evidencia de CP-J01, "
        "CP-J03, CP-J05 y de la cancelación con resolución."])

    # 12
    h += [P("12. Portal del cliente", h2),
          ubicacion("Portal de soporte (lo que ve el usuario)",
                    [("Portal", J + "/servicedesk/customer/portal/1"),
                     ("Formulario INC del portal", J + "/servicedesk/customer/portal/1/create/10")])]
    h += figura(21, "Portada del portal de soporte", [
        "«Solicitudes» (marco 1) muestra al usuario lo que ya reportó y en qué estado está (con los nombres de la sección 5).",
        "El texto de bienvenida (marco 2) explica cuándo usar INC (fallas) y cuándo SOL (pedidos), y el horario de atención."])
    h += justificacion([
        "Un solo punto de contacto (ITIL 4, mesa de servicio). La web también ofrece en Ayuda la opción «Reportar un "
        "problema» para llegar al soporte."])

    # 13
    h += [P("13. Logs y respaldos: qué está en Jira y qué no", h2)]
    h += [tabla("Dónde se guarda cada registro", [
        ["Dónde", "Qué guarda", "Cómo se llega"],
        ["VPS (técnico)", "Logs de Docker de la web y del worker (10 MB × 3 por contenedor), exportación comprimida "
                          ".log.gz (12 semanas: cada domingo y antes de cada actualización), registro del respaldo y de "
                          "la prueba de restauración", "Consola del VPS por SSH (sección 17). Se cita en el ticket con el "
                                                        "código de soporte"],
        ["Página web (funcional)", "Auditoría (quién hizo qué), Avisos y Estado de la IA", "Menús de la web (rol administrador)"],
        ["Jira", "No guarda logs. Guarda el incidente con el código de soporte (traceId), la fecha y hora y un extracto "
                 "en un comentario interno", "Ticket INC"],
    ], [3.4 * cm, 7.6 * cm, ANCHO - 11.0 * cm])]
    h += [P("<b>Respaldo semanal: instalado y probado el 05/12/2026.</b> El VPS copia la base de datos cada domingo a las "
            "03:30 (hora de Lima) con un temporizador del sistema (riachuelo-respaldo), comprueba las 41 tablas, guarda la "
            "copia con su huella sha256 y conserva 8 copias semanales y 3 mensuales. Primer respaldo: 399 KB en 8 "
            "segundos. Prueba de restauración: 41 de 41 tablas, 0 errores, 22 segundos (caso CP-W68 aprobado). Primera "
            "copia fuera del VPS: en la computadora del Project Manager, con la huella verificada. La forma de "
            "demostrarlo está en las secciones 15 a 18; todavía no avisa por Telegram ni a Jira (sección 19).")]

    # 14
    h += [P("14. Pendientes y cómo continuar", h2)]
    h += [tabla("Pendientes de la configuración del soporte", [
        ["Pendiente", "Responsable", "Dónde"],
        ["Responder a SOP-8 y luego aplicar «Pedir información»", "Project Manager", enlace("Colas", SOP + "/queues/custom/8")],
        ["Verificar que R-05 cerró SOP-4 (ejecución del 05/12 a las 09:00)", "Equipo",
         enlace("Automatización → Registro de auditoría", SOP + "/settings/automate")],
        ["Crear R-10: incidente automático si el respaldo falla (webhook entrante; URL y secreto en el VPS)",
         "Responsable del VPS", "Automatización; deploy/respaldo/LEEME.md"],
        ["Aviso del respaldo por Telegram (RESPALDO_TELEGRAM_CHAT_ID)", "Responsable del VPS", ".env.piloto del VPS"],
        ["Mejora futura: copia automática del respaldo en Google Drive cifrado (rclone)", "Responsable del VPS",
         "deploy/respaldo/LEEME.md"],
        ["Prueba CP-J04 del monitor (correo de prueba)", "Equipo", enlace("Correo", SOP + "/settings/email")],
        ["Actualizar 14.7.10 del informe con las metas de la sección 8", "Project Manager", "Informe"],
        ["Agregar la captura de la web (Ayuda → «Reportar un problema»)", "Project Manager", "Web"],
    ], [8.4 * cm, 3.6 * cm, ANCHO - 12.0 * cm], "La explicación de cada pendiente está en la sección 19.")]
    h += [PageBreak()]

    # ------------------------------------------------------------------ Parte 2
    h += [P("Parte 2. Demostración de logs y respaldos en el servidor", h1),
          P("Esta parte es una guía para la presentación. Cada paso indica el <b>comando</b> que se escribe en la "
            "consola del VPS, el <b>resultado esperado</b> y una <b>explicación</b> sencilla para el profesor. Todo "
            "tarda pocos segundos; conviene practicar el orden una vez antes de la clase y agrandar la letra de la "
            "consola (Ctrl + rueda del mouse).")]
    h += [tabla("Orden sugerido de la demostración (unos 10 minutos)", [
        ["N.º", "Qué se demuestra", "Paso"],
        ["1", "El sistema está en línea", "16.1"], ["2", "Los dos programas están corriendo", "16.2"],
        ["3", "Revisión completa del sistema", "16.3"], ["4", "Los logs en vivo", "17.1"],
        ["5", "Búsqueda de errores en los logs", "17.3"], ["6", "Los logs guardados (12 semanas)", "17.5"],
        ["7", "El respaldo está programado", "18.1"], ["8", "Último respaldo y sus archivos", "18.2"],
        ["9", "Restauración del respaldo (prueba real)", "18.5"],
    ], [1.4 * cm, ANCHO - 3.6 * cm, 2.2 * cm])]

    h += [P("15. Antes de empezar", h2),
          P("Conviene tener claras cuatro palabras para explicar la demostración (Tabla siguiente).")]
    h += [tabla("Términos básicos", [
        ["Término", "Significado"],
        ["VPS", "Computadora alquilada en internet (Hostinger) que está encendida todo el día. Ahí corre el sistema: "
                "la web, la API que usa la app y la inteligencia artificial."],
        ["Contenedor", "Espacio aislado donde corre un programa. El sistema usa dos: web (páginas y API) y worker "
                       "(analiza las fotos con la IA y envía los avisos)."],
        ["Log", "Registro del sistema: una línea por cada cosa que ocurre (cada visita, cada error, cada foto analizada). "
                "Sirve para investigar fallas."],
        ["Respaldo", "Copia de seguridad de la base de datos. Si se pierde la base, se recupera desde el respaldo."],
    ], [3.2 * cm, ANCHO - 3.2 * cm])]
    h += paso("15.1 Entrar al VPS", "ssh vpsroot",
              "se pide la frase de la llave (no se ve al escribirla) y aparece la línea «root@…:~#». También se puede "
              "entrar con la terminal web del panel de Hostinger.",
              "«Me conecto de forma segura al servidor donde corre el sistema, como administrador y con una llave, no con "
              "contraseña.»")
    h += paso("15.2 Ir a la carpeta del sistema", "cd /srv/riachuelo/deploy",
              "la línea cambia a «…:/srv/riachuelo/deploy#». Casi todos los comandos de esta guía se escriben desde aquí.",
              "«Aquí está la configuración del despliegue: cómo se arrancan la web y el worker.»")
    h += [P("<b>Precauciones.</b> No se debe abrir en pantalla el archivo .env.piloto, porque contiene las contraseñas. "
            "Los logs muestran el correo de quien usa la web, por lo que no se comparten fuera de la clase. Todos los "
            "comandos de esta guía solo leen información; los pasos 18.4 y 18.5 crean una copia nueva o una base de "
            "prueba aislada y son seguros.")]

    h += [P("16. Demostración 1: el sistema está funcionando", h2)]
    h += paso("16.1 Comprobar que la web responde", "curl -s https://monitoreo.agricolariachuelo.org/api/v1/health",
              "una respuesta corta con \"status\":\"UP\" y la hora del servidor.",
              "«Es el mismo chequeo que hace el monitor externo (UptimeRobot) cada 5 minutos. Si un día no responde, el "
              "monitor envía un correo y Jira abre solo un incidente P1.»", '{"status":"UP","serverTime":"2026-12-05T…"}')
    h += paso("16.2 Comprobar que los dos programas están corriendo", "docker compose ps",
              "dos filas: riachuelo-web-1 con «Up … (healthy)» y riachuelo-worker-1 con «Up …».",
              "«La web atiende las páginas y la API de la app; el worker analiza las fotos con la IA y envía los avisos "
              "por Telegram. “Healthy” significa que Docker lo revisa cada 30 segundos y está bien.»")
    h += paso("16.3 Revisión completa del sistema", "docker compose exec web python manage.py diagnostico",
              "una lista por temas (configuración, base de datos, catálogos, fotos en Cloudinary, Telegram, IA y "
              "archivos) marcadas como correctas, con aviso o con error, y al final «Resultado: N correctos · N avisos · 0 "
              "errores».",
              "«Este comando lo desarrollamos nosotros: revisa en segundos que todas las piezas estén conectadas. "
              "También se ejecuta solo al final de cada despliegue.»")

    h += [P("17. Demostración 2: los logs", h2),
          P("La idea principal es que no todo se busca en el mismo lugar (Tabla siguiente).")]
    h += [tabla("Dónde se consulta cada tipo de registro", [
        ["Dónde", "Qué se ve", "Cuándo se usa"],
        ["Página web", "Auditoría (quién hizo qué), Avisos (si salió el Telegram) y Estado de la IA", "En el día a día, con el navegador"],
        ["VPS (consola)", "Logs técnicos: cada visita, cada error, las peticiones lentas, la IA y los respaldos",
         "Para investigar una falla; solo el equipo, por SSH"],
        ["Jira", "El caso: quién lo reportó, la prioridad y el SLA. No guarda logs: guarda el código de soporte que "
                 "apunta al log", "Para gestionar la atención"],
        ["UptimeRobot", "Cuándo se cayó la web y cuánto tiempo", "Para saber si hubo una caída"],
    ], [3.2 * cm, 7.8 * cm, ANCHO - 11.0 * cm],
        "Los logs técnicos están solo en el servidor por seguridad, porque contienen correos y detalles internos. En "
        "Jira se deja el código de soporte, la hora y un extracto corto, nunca el log completo.")]
    h += paso("17.1 Ver los logs en vivo", "docker compose logs -f --tail 20 web",
              "las últimas 20 líneas y luego las nuevas a medida que llegan. Cada línea indica el método, la página, el "
              "resultado (200 = correcto), el tiempo en milisegundos y quién la pidió. Cada 30 segundos aparece "
              "/api/v1/health, el chequeo automático. Para salir se presiona Ctrl + C.",
              "«Ahora abro la plataforma en el navegador y mi visita aparece aquí en el mismo momento.»",
              "GET /api/v1/health → 200 · 4 ms\nGET /bandeja/ → 200 · 85 ms · usuario@…")
    h += paso("17.2 Ver lo ocurrido en las últimas horas",
              "docker compose logs --timestamps --since 2h web worker | tail -n 30",
              "las últimas 30 líneas de las 2 últimas horas, de la web y del worker, cada una con fecha y hora.",
              "«Se puede pedir cualquier ventana de tiempo: 2 horas, 24 horas o una semana (168h).»")
    h += paso("17.3 Buscar solo los errores",
              "docker compose logs --since 24h web worker \\\n  | grep -i -E \"error|traceback\" | tail -n 20",
              "solo las líneas con error del último día. Si no aparece nada, no hubo errores, que es lo esperado.",
              "«No hace falta leer miles de líneas: se filtra por la palabra error. Las peticiones de más de 1,5 segundos "
              "quedan marcadas como LENTA.»")
    h += paso("17.4 Buscar un problema reportado por un usuario",
              "docker compose logs web worker | grep CODIGO\nzgrep CODIGO /srv/riachuelo/logs/*.log.gz",
              "las líneas de ese problema. CODIGO se reemplaza por el código de soporte que el usuario escribió en su "
              "ticket de Jira. La primera línea busca en los logs actuales y la segunda en los guardados.",
              "«Así se une Jira con el servidor: el usuario reporta con un código y con ese código se encuentra en "
              "segundos qué pasó, aunque haya sido hace semanas.»")
    h += paso("17.5 Revisar los logs guardados (12 semanas)",
              "ls -lh /srv/riachuelo/logs/\nzcat /srv/riachuelo/logs/ARCHIVO.log.gz | tail -n 20",
              "una lista de archivos comprimidos con la fecha, la hora y el motivo en el nombre (semanal, despliegue o "
              "manual). La segunda línea muestra el final de uno; ARCHIVO se reemplaza por el nombre real.",
              "«Docker borra los logs cada vez que se actualiza el sistema. Por eso se guardan comprimidos cada domingo "
              "y antes de cada actualización, y se conservan 12 semanas.»")
    h += paso("17.6 Guardar los logs en ese momento (opcional)",
              "bash /srv/riachuelo/deploy/respaldo/exportar_logs.sh manual",
              "«Logs guardados: /srv/riachuelo/logs/…_manual.log.gz (N bytes comprimidos)» y la línea de retención.",
              "«Es el mismo script que corre solo cada domingo, ejecutado a mano.»")
    h += paso("17.7 Historial de llamadas a la API",
              "docker compose logs --since 24h web | grep \"/api/v1/\" \\\n  | grep -v health | tail -n 30\n"
              "docker compose logs --since 24h web | grep \"/api/v1/\" \\\n  | grep -E \" [45][0-9][0-9] · \"\n"
              "docker compose logs --since 168h web | grep \"celular 3fa2b1c9\"\n"
              "zgrep \"/api/v1/\" /srv/riachuelo/logs/*.log.gz | grep -v health | tail -n 30",
              "la primera línea muestra las últimas 30 llamadas de la app a la API (sin los chequeos de salud); la "
              "segunda, solo las que terminaron con error (códigos 4xx o 5xx); la tercera, todo lo que hizo un celular "
              "(se reemplaza 3fa2b1c9 por los primeros 8 caracteres de su identificador, visibles en la pantalla "
              "Celulares de la web); la cuarta busca en los logs guardados de semanas anteriores.",
              "«La API no tiene un historial aparte: cada llamada de la app queda en el log con la hora, el servicio, "
              "el resultado, quién llamó y un código de soporte, y se conserva 12 semanas. Lo que esa llamada produjo "
              "(sesiones, fotos, cambios) queda permanente en la base de datos y se ve en la web.»",
              "POST /api/v1/sessions → 200 · 120 ms · celular 3fa2b1c9\n"
              "POST /api/v1/captures/upload → 400 · 35 ms · celular 3fa2b1c9 · VALIDATION_ERROR")
    h += paso("17.8 Catálogo de servicios de la API (documentación OpenAPI)",
              "curl -s https://monitoreo.agricolariachuelo.org/api/v1/schema | head -n 40",
              "el inicio de la descripción técnica de la API (formato OpenAPI) con la lista de sus 19 servicios.",
              "«La API está versionada (/api/v1) y documentada automáticamente; si cambia, la app antigua sigue "
              "funcionando porque nunca se quitan campos.»")
    h += [P("<b>Sobre la hora.</b> Con --timestamps la fecha aparece en hora UTC (hora universal). Para pasarla a hora de "
            "Lima se restan 5 horas: 15:00 UTC equivale a 10:00 en Lima. El texto de cada línea ya está en hora de Lima.")]

    h += [P("18. Demostración 3: el respaldo", h2),
          P("Cada domingo a las 03:30 (hora de Lima) el VPS saca una copia de la base de datos, comprueba que esté "
            "completa (41 tablas), la guarda con una huella (sha256) para detectar si se daña, elimina solo las copias "
            "muy antiguas y guarda también los logs de la semana.")]
    h += paso("18.1 Comprobar que está programado", "systemctl list-timers riachuelo-respaldo.timer",
              "una fila con NEXT (el próximo domingo a las 08:30 UTC, es decir, 03:30 en Lima) y LAST (la última vez que "
              "se ejecutó).",
              "«El servidor tiene un temporizador del sistema que lanza el respaldo solo. Si el domingo el servidor "
              "estaba apagado, lo hace apenas se enciende.»")
    h += paso("18.2 Consultar el último respaldo",
              "tail -n 3 /srv/riachuelo/respaldos/respaldo.log\ncat /srv/riachuelo/respaldos/ultimo_estado.json",
              "una línea por respaldo con OK o FALLA, el archivo, el tamaño, las tablas (41), la duración y si salió el "
              "aviso. El segundo comando indica el resultado y la fecha del último respaldo correcto.",
              "«Cada respaldo deja su registro. Si el último correcto tiene más de 8 días, el SLA-09 está en riesgo.»",
              "2026-12-05 04:38:11 -0500 | OK | 2026/riachuelo_2026-12-05_0438.dump | 399KB |\n"
              "  tablas=41 | servidor=17.11 | sha256=8f8cbd9f… | 8s | …")
    h += paso("18.3 Ver los archivos del respaldo", "ls -lh /srv/riachuelo/respaldos/2026/",
              "los archivos riachuelo_AAAA-MM-DD_HHMM.dump (la copia) y su .sha256 (la huella), con permisos "
              "-rw------- (solo el administrador puede leerlos).",
              "«La copia está protegida porque contiene datos personales: solo el administrador la puede abrir.»")
    h += paso("18.4 Hacer un respaldo en ese momento",
              "systemctl start riachuelo-respaldo.service\njournalctl -u riachuelo-respaldo -n 20 --no-pager",
              "el primer comando tarda unos 10 segundos y no muestra nada; el segundo muestra los pasos y termina en "
              "«Listo en …s».",
              "«Es exactamente lo que hace el temporizador cada domingo. No detiene la web: solo lee la base de datos.»")
    h += paso("18.5 Restaurar el respaldo (prueba real)", "bash /srv/riachuelo/deploy/respaldo/probar_restauracion.sh",
              "en unos 20 segundos, un informe como el del ejemplo. Lo importante es «41 restauradas de 41», «Errores: 0» "
              "y «Resultado: OK».",
              "«Un respaldo que nunca se probó no garantiza nada. Este script crea una base de datos de prueba aislada y "
              "sin internet, carga la copia, cuenta las tablas y los registros y al final la elimina. Así se comprueba "
              "que el sistema se puede recuperar. Es la evidencia del caso CP-W68.»",
              "Tablas:     41 restauradas de 41 en el respaldo\n"
              "Filas:      users=12 field_lots=13 monitoring_sessions=10 captures=255\n"
              "            review_cases=59 human_reviews=6 notifications=20 audit_events=1148\n"
              "Auditoría:  trigger audit_events_solo_insercion presente\n"
              "Errores:    0 (ignorados por inofensivos: 1)\n"
              "Tiempo:     restauración 4s · prueba completa 22s (meta SLA-09: ≤ 4 h)\n"
              "Resultado:  OK, el respaldo se restaura completo (evidencia para CP-W68)")
    h += paso("18.6 Mostrar la copia fuera del servidor", "dir $env:USERPROFILE\\Respaldos-Riachuelo",
              "este comando se escribe en PowerShell de la computadora, no en el VPS; muestra el archivo .dump y su "
              ".sha256 copiados el 05/12.",
              "«Si el servidor se perdiera, los respaldos que tiene dentro se perderían con él. Por eso hay una copia en "
              "otra máquina, y se comprobó con la huella sha256 que llegó idéntica. Hoy la copia es manual; "
              "automatizarla es una mejora pendiente.»")
    h += [tabla("Resultados obtenidos el 05/12/2026", [
        ["Prueba", "Resultado"],
        ["Primer respaldo", "399 KB · 41 tablas · PostgreSQL 17.11 · 8 segundos"],
        ["Prueba de restauración", "41 de 41 tablas · 0 errores · 22 segundos (meta: 4 horas); caso CP-W68 aprobado"],
        ["Copia fuera del VPS", "En la computadora del Project Manager; huella sha256 idéntica"],
        ["Próximo respaldo automático", "Domingo 06/12/2026 a las 03:30 (hora de Lima)"],
    ], [5.2 * cm, ANCHO - 5.2 * cm])]
    h += [tabla("Problemas posibles durante la demostración", [
        ["Mensaje", "Significado y solución"],
        ["Permission denied (publickey)", "La frase de la llave no se escribió o es incorrecta. Repetir ssh vpsroot o usar la terminal de Hostinger"],
        ["no configuration file provided", "No se está en la carpeta correcta: escribir cd /srv/riachuelo/deploy"],
        ["La web no responde (16.1)", "Revisar docker compose ps y los logs (17.2). Es justamente el caso que abre un incidente P1 en Jira"],
        ["No aparece nada al buscar errores (17.3)", "Es correcto: no hubo errores en ese periodo"],
    ], [5.6 * cm, ANCHO - 5.6 * cm])]

    h += [P("19. Pendientes y mejoras futuras", h2),
          P("A continuación se explica lo que quedó pendiente, por qué y cómo se hará. El servicio funciona hoy; estos "
            "puntos son mejoras planificadas (Tabla siguiente).")]
    h += [tabla("Pendientes y mejoras futuras", [
        ["Pendiente", "Motivo", "Cómo se hará"],
        ["Aviso del respaldo por Telegram", "Se decidió dejarlo para después; el respaldo ya funciona y solo falta que avise.",
         "Una línea en la configuración del VPS con el chat de Telegram del responsable. Mientras tanto, se revisa el "
         "registro cada lunes (paso 18.2)."],
        ["Copia automática en Google Drive, cifrada (mejora futura)",
         "Hoy la copia fuera del VPS se hace a mano. Automatizarla requiere configurar el programa rclone y una cuenta de Drive.",
         "El script ya está preparado: cada domingo subiría la copia cifrada (nadie la puede leer sin la clave) a "
         "Google Drive. Falta configurarlo una vez."],
        ["Incidente automático en Jira si el respaldo falla (regla R-10)",
         "Requiere crear una regla en Jira y conectar el VPS mediante una URL secreta.",
         "Si el respaldo falla, Jira abre solo un incidente P2; si sale bien, deja una constancia en un ticket de control."],
        ["Responder el ticket SOP-8", "Se deben pedir datos al usuario (web o app, hora, mensaje).",
         "Respuesta desde Jira y estado «Esperando tu respuesta» (el SLA se pausa)."],
        ["Comprobar el cierre automático (regla R-05)", "Su primera ejecución fue el 05/12 a las 09:00.",
         "Revisar que SOP-4 quedó «Cerrada» y el registro de auditoría de la regla."],
        ["Prueba del monitor (CP-J04)", "Requiere enviar un correo de prueba desde la cuenta del monitor.",
         "Correo «DOWN»: Jira abre un P1; correo «UP»: lo cierra."],
        ["Visor web de logs (mejora futura, opcional)", "Consume memoria y CPU en un servidor pequeño (1 CPU) compartido.",
         "Herramientas como Grafana y Loki, si el sistema crece. Hoy se consulta por consola (sección 17)."],
        ["Actualizar el informe (14.7.10)", "Es un documento Word del equipo.", "Con las metas de la sección 8 y lo de la Parte 2."],
    ], [4.6 * cm, 5.4 * cm, ANCHO - 10.0 * cm])]
    h += [KeepTogether([P("<b>Resuelto el 05/12/2026.</b>")] + V([
        "Respaldo semanal instalado en el VPS y probado con una restauración completa (caso CP-W68).",
        "Primera copia del respaldo fuera del servidor, verificada con su huella.",
        "Logs guardados durante 12 semanas, también antes de cada actualización (se corrigió un error del script que "
        "impedía guardarlos).",
        "Soporte en Jira con prioridades, SLA con pausas, reglas automáticas y colas en español (secciones 1 a 12)."]) + [
          P("<b>Conclusión para la presentación.</b> <i>«El servicio está respaldado y su recuperación está probada. Lo "
            "pendiente son mejoras de comodidad y automatización —avisos, copia automática en la nube e incidentes "
            "automáticos— y cada una tiene definido cómo se hará.»</i>")])]

    # Anexo
    h += [PageBreak(), P("Anexo. Enlaces directos", h1)]
    filas = [["Pantalla", "Enlace"]] + [[a, enlace(b, b)] for a, b in [
        ("Colas", SOP + "/queues/custom/8"), ("Configuración del espacio", SOP + "/settings/details"),
        ("Tipos de solicitud: Incidentes", SOP + "/settings/request-types/category/incidents"),
        ("Formulario INC", SOP + "/settings/request-types/category/incidents/request-type/10/request-form"),
        ("Editor del flujo de incidentes", J + "/jira/settings/issues/workflows/ca8b1749-f2ab-4456-a134-ab960f41c452"),
        ("SLA", SOP + "/settings/sla"), ("Automatización", SOP + "/settings/automate"), ("Correo", SOP + "/settings/email"),
        ("Componentes", J + "/plugins/servlet/project-config/SOP/administer-components"),
        ("Resoluciones (global)", J + "/secure/admin/ViewResolutions.jspa"),
        ("Campos personalizados (global)", J + "/jira/settings/issues/fields"),
        ("Pantallas (global)", J + "/secure/admin/ViewFieldScreens.jspa"),
        ("Portal", J + "/servicedesk/customer/portal/1"),
        ("Formulario INC del portal", J + "/servicedesk/customer/portal/1/create/10")]]
    h += [tabla("Enlaces directos a cada pantalla de Jira", filas, [4.6 * cm, ANCHO - 4.6 * cm])]
    return h


if __name__ == "__main__":
    import sys
    doc = Doc(sys.argv[1] if len(sys.argv) > 1 else "manual-tradicional.pdf")
    from reportlab.platypus import CondPageBreak
    crudo = contenido()
    historia, i = [], 0
    while i < len(crudo):
        f = crudo[i]
        if isinstance(f, Paragraph) and f.style.name in ("h1", "h2"):
            historia.append(CondPageBreak(7 * cm))
            grupo, j = [f], i + 1
            while j < len(crudo) and isinstance(crudo[j], Paragraph) and crudo[j].style.name in ("h2", "cuerpo") \
                    and len(grupo) < 3:
                grupo.append(crudo[j]); j += 1
            if j < len(crudo) and isinstance(crudo[j], KeepTogether) and len(grupo) <= 3:
                grupo.append(crudo[j]); j += 1
            historia.append(KeepTogether(grupo)); i = j
            continue
        historia.append(f); i += 1
    doc.multiBuild(historia)

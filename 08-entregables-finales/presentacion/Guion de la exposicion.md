---
title: "Guion de la exposición · Monitoreo y detección de plagas en vid"
lang: es
---

# Cómo usar este guion

Este guion acompaña a las 38 diapositivas y dice, para cada una, qué señalar y qué decir. La exposición dura de 10 a 15 minutos, más el tiempo de la demostración en vivo.

- **Señalar:** la parte de la diapositiva que se muestra con la mano o el puntero mientras se habla.
- **Decir:** el texto para leer o contar con palabras propias. Está escrito para explicar, no para repetir lo que ya se ve en pantalla.
- **Tiempo:** unos 20 a 30 segundos por diapositiva de evidencia y unos 15 segundos por diapositiva de apertura de cada punto.

El tono es descriptivo: primero se ubica al público («en este apartado se puede ver…») y después se explica qué significa y por qué importa.

# Portada

**Señalar:** el título y la lista de integrantes.

**Decir:** «Buenos días, profesor. Somos el equipo del proyecto Sistema inteligente para el monitoreo y detección de plagas en cultivos de vid en Agrícola Riachuelo. En las sesiones anteriores ya mostramos cómo funciona el sistema. Hoy vamos a recordar primero lo que planteamos al inicio, después recorreremos uno por uno los diez puntos que usted nos pidió: cómo lo construimos, cómo lo configuramos y qué resultados obtuvimos, con capturas reales. Al final haremos una demostración en vivo y cerraremos con los resultados y las conclusiones.»

> **Para entender** · diapositiva 1
>
> **En una frase:** Es solo la presentación: saludas y anuncias el orden. Primero el planteamiento, luego los 10 puntos del docente, después la demostración y al final los resultados.
>
> - **Agrícola Riachuelo:** la empresa de Ica dueña del fundo de vid donde se usa el sistema.
> - **Chanchito blanco:** la plaga de la vid que buscamos; deja una sustancia pegajosa llamada melaza.

# Planteamiento

## Diapositiva 2 · El problema que planteamos al inicio

**Señalar:** la foto del campo y después las tres tarjetas, de arriba hacia abajo.

**Decir:** «En esta foto se puede ver cómo se hacía el monitoreo antes del sistema: entre 10 y 20 personas recorren las hileras, revisan las plantas a ojo y anotan en papel o en un Excel. Así no queda una foto como evidencia, ni el lugar exacto, ni un seguimiento de cada hallazgo. Por eso nos planteamos esta pregunta: ¿en qué medida un sistema tecnológico de monitoreo mejora el desempeño de ese proceso? Para responderla usamos un diseño preexperimental: medimos los mismos 12 segmentos de 25 plantas antes del sistema, en el pretest, y después del sistema, en el postest.»

> **Para entender** · diapositiva 2
>
> **En una frase:** Antes todo se hacía a ojo y en papel. Queremos demostrar que, con el sistema, el monitoreo mejora.
>
> - **Monitoreo fitosanitario:** revisar las plantas buscando plagas o enfermedades.
> - **Pretest y postest:** medir antes y después de usar el sistema para comparar.
> - **Diseño preexperimental:** un solo grupo, medido antes y después, sin grupo de comparación.
> - **Segmento:** un tramo fijo de unos 20 m de una hilera.

## Diapositiva 3 · Cuatro objetivos y cuatro hipótesis

**Señalar:** la tabla, fila por fila, empezando por la fila dorada.

**Decir:** «En esta tabla se pueden ver los cuatro objetivos y las cuatro hipótesis. La fila dorada es la general: determinar en qué medida el sistema mejora el desempeño del monitoreo fitosanitario, con la hipótesis de que lo mejora significativamente. Las otras tres filas son las dimensiones de ese desempeño. La eficiencia operativa la medimos con las plantas que revisa cada operador al día y con las horas que pasan hasta que el especialista confirma. La efectividad, con las fotos que no sirven como evidencia. Y la trazabilidad, con los registros que tienen errores de ubicación y el tiempo hasta que se emite la alerta de un foco. Al final volvemos a esta tabla con los resultados. Con esto presente, pasamos a los diez puntos.»

> **Para entender** · diapositiva 3
>
> **En una frase:** Hay una pregunta grande, «¿el sistema mejora el monitoreo?», partida en tres: rapidez, calidad de la evidencia y poder ubicar cada hallazgo.
>
> - **Hipótesis:** lo que esperamos comprobar.
> - **Eficiencia:** hacer más en menos tiempo.
> - **Efectividad:** que lo registrado sirva, por ejemplo fotos útiles.
> - **Trazabilidad:** saber dónde está cada hallazgo y qué pasó con él.

# Punto 1 · Versiones, solicitud de servicio e historial de la API

## Diapositiva 4 · De Spring Boot a Django

**Señalar:** el panel verde de la izquierda y, después, la tabla de la derecha, fila por fila.

**Decir:** «En este primer punto se puede ver cómo cambió el sistema desde su primera versión. La primera versión usaba Spring Boot para el servidor, Angular para la web, RabbitMQ para las tareas de la IA y Amazon S3 para las fotos: cinco piezas distintas que mantener. Con la solicitud de cambio SC-01, aprobada el 25 de septiembre, pasamos a un solo servidor en Django, la base de datos en Supabase y las fotos en Cloudinary. En la tabla se ve el antes y el después de cada parte: por ejemplo, los avisos pasaron de WhatsApp a Telegram y la app ahora funciona sin internet en el campo.»

> **Para entender** · diapositiva 4
>
> **En una frase:** La primera versión tenía demasiadas piezas. Se simplificó a un solo servidor y servicios en la nube, con un cambio aprobado: la SC-01.
>
> - **Spring Boot, Angular, Django:** tecnologías para programar el servidor y la web; Django hace las dos cosas a la vez.
> - **SC (solicitud de cambio):** documento formal que pide y justifica un cambio al plan.
> - **Supabase:** la base de datos en la nube.
> - **Cloudinary:** el servicio donde se guardan las fotos.

## Diapositiva 5 · Así creció el sistema, versión por versión

**Señalar:** la tabla de la izquierda (web) de arriba hacia abajo; luego la de la derecha (app); al final, las dos filas doradas.

**Decir:** «En este apartado se puede ver la historia de las versiones. A la izquierda está la plataforma web: empezó el 5 de octubre con la base de datos, la API y la revisión de casos, y en nueve entregas fue sumando las alertas de la IA, los segmentos por hilera, los avisos por Telegram, la ayuda y la auditoría. A la derecha está la app móvil, con sus 18 commits: los 6 primeros en la rama main son el inicio del proyecto, y los otros 12 en la rama RiachueloApp traen la sincronización, Ubicar plaga, los segmentos fijos y el límite de repeticiones. Las dos filas doradas son lo más reciente y están conectadas: el enlace de soporte de la web es el que abre la nueva pantalla Soporte de la app.»

> **Para entender** · diapositiva 5
>
> **En una frase:** El sistema no se hizo de golpe: se fue entregando por partes. La web en 9 versiones y la app en 18 commits.
>
> - **Versión:** una entrega con número, por ejemplo v1.6.3.
> - **Commit:** cada cambio guardado en GitHub.
> - **Rama:** una línea de trabajo separada en GitHub: RiachueloWeb y RiachueloApp.

## Diapositiva 6 · Un portal de ayuda y un log de cada llamada

**Señalar:** la captura del portal (arriba a la izquierda), los números 19 y 12, y después la franja negra del log.

**Decir:** «Aquí se ven las otras dos partes del punto. Arriba está el portal donde el usuario pide ayuda: elige INC si quiere reportar una falla o SOL si necesita un servicio, como una cuenta nueva o una capacitación. Abajo se ve el historial de la API: nuestra API tiene 19 servicios y cada llamada queda escrita en el log del servidor con la hora, el servicio, el resultado, el tiempo de respuesta y un código de soporte entre corchetes. Ese código nos permite encontrar una llamada exacta cuando alguien reporta un problema. El log se exporta cada semana y se guarda 12 semanas.»

> **Para entender** · diapositiva 6
>
> **En una frase:** El usuario pide ayuda en un portal, y cada llamada al servidor queda anotada con un código para encontrarla después.
>
> - **INC (incidente):** algo que falla.
> - **SOL (solicitud):** algo que se pide, como una cuenta nueva.
> - **API:** la puerta por donde la app habla con el servidor; tiene 19 servicios.
> - **Log:** el registro escrito de cada llamada.
> - **Código de soporte:** un identificador de cada petición; sirve para buscarla.

# Punto 2 · Planificación, arquitectura e infraestructura

## Diapositiva 7 · Planificado con PMBOK, ejecutado en tres repositorios

**Señalar:** la tabla de herramientas, de arriba hacia abajo.

**Decir:** «En este punto se puede ver cómo pasamos del plan a la práctica. La planificación se hizo con PMBOK y cada herramienta tiene un uso definido. El código vive en tres repositorios de GitHub: la rama RiachueloWeb para la plataforma y la API, la rama RiachueloApp para la aplicación móvil, y uno más para la documentación. Jira Software lo usamos para el Scrum y Jira Service Management para el soporte. Docker y Traefik ejecutan el sistema con HTTPS, Supabase guarda la base de datos y Cloudinary las fotos. Expo compila la app, Colab y Roboflow entrenaron la IA, y UptimeRobot y Telegram se encargan del monitoreo y de los avisos.»

> **Para entender** · diapositiva 7
>
> **En una frase:** Cada herramienta tiene un trabajo concreto; ninguna está de adorno.
>
> - **PMBOK:** guía de buenas prácticas para dirigir proyectos.
> - **Scrum:** forma de trabajar en bloques cortos llamados sprints.
> - **Docker:** empaqueta el sistema en contenedores para que corra igual en cualquier servidor.
> - **Traefik:** la puerta de entrada al servidor; pone el HTTPS (el candado).
> - **Colab y Roboflow:** herramientas para preparar las fotos y entrenar la IA.

## Diapositiva 8 · Cada integrante tiene un rol y un responsable que aprueba

**Señalar:** el organigrama de la derecha, de arriba hacia abajo; después la tabla de roles.

**Decir:** «En este apartado se puede ver cómo está organizado el proyecto. Arriba del organigrama está la Gerencia, que patrocina el proyecto y aprueba su inicio y su cierre. Debajo está el Jefe de Fundo, que actúa como Product Owner, y los especialistas fitosanitarios, que validan la parte técnica. El Project Manager coordina al equipo: en la tabla se ve el rol de cada integrante. Y en la base están los operadores de monitoreo, que son los usuarios finales en el campo.»

> **Para entender** · diapositiva 8
>
> **En una frase:** Cada persona tiene un rol, y siempre hay alguien que aprueba.
>
> - **Patrocinador:** la Gerencia: pone los recursos y aprueba el inicio y el cierre.
> - **Product Owner:** quien decide qué se construye; aquí, el Jefe de Fundo.
> - **Project Manager:** quien coordina al equipo.

## Diapositiva 9 · 12 semanas en 6 sprints de dos semanas

**Señalar:** el diagrama de Gantt, la matriz RACI debajo y la lista de fases a la derecha.

**Decir:** «Aquí se ve el cronograma. El proyecto se dividió en 12 semanas, en seis sprints de dos semanas cada uno. Las fases, en orden, fueron: iniciación y análisis, prototipo físico y app, modelo de IA, plataforma web, integración, y finalmente piloto y cierre. Debajo está la matriz RACI, que dice para cada entregable quién lo hace, quién lo aprueba, a quién se consulta y a quién se informa. Cada entregable tiene un solo aprobador, para que no haya dudas sobre quién decide.»

> **Para entender** · diapositiva 9
>
> **En una frase:** El proyecto duró 12 semanas en 6 bloques de 2 semanas, y para cada entregable se sabe quién lo hace y quién lo aprueba.
>
> - **Sprint:** un bloque de 2 semanas de trabajo.
> - **Gantt:** el gráfico de barras del cronograma.
> - **RACI:** R = lo hace, A = lo aprueba, C = se le consulta, I = se le informa.

## Diapositiva 10 · Lo que corre hoy: campo, servidor y nube

**Señalar:** las tres franjas de arriba (campo, servidor y personas), los cinco pasos de izquierda a derecha y la franja de la nube.

**Decir:** «En este diagrama se puede ver la arquitectura real siguiendo el camino de una foto. Primero, en la hilera, dos cámaras montadas en un soporte T fotografían el mismo punto y el Controlador dirige la pasada; todo se guarda en el celular, aunque no haya internet. Segundo, cuando vuelve la señal, el Controlador sincroniza con el servidor y cada foto sube directo a la nube. Tercero, en el servidor, un solo Django atiende la web y la API, y el worker analiza cada foto con el modelo YOLO para marcar indicios de chanchito blanco y melaza. Cuarto, el especialista revisa esos indicios en la web y confirma o descarta. Y quinto, cuando el caso se confirma, el bot de Telegram avisa al jefe de fundo con la foto y la ubicación. Abajo está la nube: Supabase guarda la base de datos, Cloudinary las fotos y Telegram envía los avisos. Los dos cambios frente al plan son un solo servidor, por la SC-01, y los avisos por Telegram, por la SC-02.»

> **Para entender** · diapositiva 10
>
> **En una frase:** Sigue el camino de una foto: se toma en la hilera, sube al servidor, la IA la revisa, el especialista decide y Telegram avisa.
>
> - **Controlador:** el celular que dirige; los otros dos son las cámaras.
> - **Sincronizar:** enviar al servidor lo guardado cuando vuelve la señal.
> - **Worker:** el proceso que analiza las fotos en segundo plano.
> - **YOLO:** el modelo de IA que dibuja cajas donde ve la plaga.
> - **Melaza:** la sustancia pegajosa que deja el chanchito blanco.

## Diapositiva 11 · La operación que sostiene el sistema

**Señalar:** cada columna de arriba abajo: actualizar, respaldar, vigilar y atender.

**Decir:** «En este apartado se puede ver la operación, es decir, lo que mantiene el sistema funcionando día a día. La primera columna es actualizar: el cambio se prueba en la computadora del desarrollador, se sube a GitHub y llega al servidor con un solo script; a los celulares llega como un APK nuevo. La segunda es respaldar: cada domingo a las 3:30 se copia la base completa, se guardan doce semanas de copias y una copia se lleva fuera del servidor. La tercera es vigilar: UptimeRobot revisa la web cada cinco minutos y, si no responde, Jira abre solo un incidente P1. Y la cuarta es atender: el usuario reporta desde la web o desde la app y su pedido entra al portal de soporte de Jira con su tiempo de atención.»

> **Para entender** · diapositiva 11
>
> **En una frase:** Cuatro tareas mantienen vivo el sistema: actualizarlo, respaldarlo, vigilar que no se caiga y atender a los usuarios.
>
> - **Script:** un archivo que ejecuta varios pasos solo (actualizar.sh).
> - **APK:** el instalador de la app en Android.
> - **Respaldo:** copia de seguridad de la base de datos.
> - **UptimeRobot:** servicio que entra a la web cada 5 minutos para ver si responde.
> - **P1:** la prioridad más alta.

## Diapositiva 12 · Cuatro preguntas que responde la operación

**Señalar:** cada tarjeta en orden, del 1 al 4.

**Decir:** «Para explicarlo mejor, lo planteamos como cuatro preguntas. La primera: ¿cómo llega un cambio al sistema? Todo sale de GitHub y se aplica con un solo script; el paso a paso lo mostramos en el punto 7. La segunda: ¿qué pasa si se pierden los datos? Cada semana se copia la base y una copia queda fuera del servidor; la prueba de restauración está en el punto 5. La tercera: ¿cómo sabemos si el sistema se cae? Un servicio externo revisa la web cada 5 minutos y, si no responde, abre solo un incidente de prioridad máxima, sin esperar a que un usuario avise. Y la cuarta: ¿a dónde va un usuario con un problema? Al portal de soporte, desde la web o la app; el ciclo completo lo vemos en el punto 8.»

> **Para entender** · diapositiva 12
>
> **En una frase:** Es la misma operación de la diapositiva anterior, contada como las 4 preguntas que haría cualquier jefe.
>
> - **Incidente:** un problema reportado que hay que resolver.
> - **Restauración:** volver a cargar la copia de seguridad si se pierden los datos.

# Punto 3 · Prototipo y riesgos

## Diapositiva 13 · El prototipo se respetó; lo que cambió tiene su RFC

**Señalar:** cada fila: la pantalla del prototipo, la flecha, la pantalla real y el texto «Qué cambió».

**Decir:** «En este punto se puede ver la comparación entre el prototipo y el sistema construido. En la primera fila, la pantalla de selección de rol del prototipo se convirtió en la función del celular: cada teléfono elige si será Controlador, Cámara 1 o Cámara 2. En la segunda fila, el dashboard del prototipo es hoy el panel del fundo, con sus indicadores. En la tercera, el mapa se mantuvo y ahora tiene vista satelital y capas por lote. Abajo se ve lo que no se hizo, como tratamientos, y lo que agregamos durante el piloto. Todo lo que cambió tiene su solicitud de cambio.»

> **Para entender** · diapositiva 13
>
> **En una frase:** Lo que se diseñó en el prototipo es lo que se construyó. Lo que cambió tiene su solicitud de cambio.
>
> - **Prototipo:** el diseño de las pantallas antes de programar.
> - **RFC:** otro nombre de la solicitud de cambio.
> - **Panel o dashboard:** la pantalla de indicadores.

## Diapositiva 14 · Toda la navegación, pantalla por pantalla

**Señalar:** a la izquierda, los dos grupos de la web con las letras de rol; a la derecha, el recorrido de la app de arriba abajo.

**Decir:** «Aquí se ven los mapas de navegación. A la izquierda, la web: después del ingreso todos llegan al Panel del fundo. Las pantallas de operación, como los casos, el mapa y las sesiones, las ven los tres roles, pero decidir un caso solo lo hace el especialista. Las de administración son del administrador, salvo los catálogos, que también ve el supervisor, y el estado de la IA, que también ve el especialista. Las letras A, E y S indican quién entra. A la derecha, la app: sin sesión solo están el ingreso, que funciona sin internet, y la creación de cuenta. Con sesión, el celular elige su función. El Controlador crea la sesión, vincula las cámaras con un QR, hace la pasada por el lateral A o B y sincroniza; las cámaras esperan el vínculo, se prueban y toman la foto cuando el Controlador lo ordena. Ubicar plaga, fotos guardadas, soporte y ajustes están disponibles para todos.»

> **Para entender** · diapositiva 14
>
> **En una frase:** Es el mapa de pantallas: en la web cada rol ve solo lo suyo y en la app cada celular cumple una función.
>
> - **A, E, S:** Administrador, Especialista y Supervisor.
> - **Vincular por QR:** el Controlador muestra un código y las cámaras lo escanean para conectarse.
> - **Lateral A y B:** cada lado de la hilera.

## Diapositiva 15 · Ocho riesgos ocurrieron; los ocho tienen respuesta

**Señalar:** la tabla, fila por fila, sobre todo la primera.

**Decir:** «En esta tabla se pueden ver los riesgos que realmente ocurrieron durante el desarrollo y el despliegue, no riesgos imaginados. Cada fila dice qué pasó y qué respuesta aplicamos. El más serio fue el 20 de octubre: la limpieza automática borró 246 fotos de campo. Desde la versión 1.5 nada se borra directamente: pasa primero por una papelera con días de gracia. Otro ejemplo: detectamos que el plan gratuito de la base no tenía respaldos, y por eso armamos el respaldo semanal que ya probamos.»

> **Para entender** · diapositiva 15
>
> **En una frase:** No son riesgos imaginados: son problemas que pasaron de verdad y cómo los resolvimos.
>
> - **Riesgo:** algo que puede salir mal.
> - **Papelera:** donde queda lo borrado unos días antes de eliminarse.
> - **Plan gratuito:** la versión sin costo de un servicio; aquí, sin respaldos.

# Punto 4 · SLA, velocidad, imágenes y página responsiva

## Diapositiva 16 · Más rápido que la meta, en celular y en computadora

**Señalar:** los tres números grandes, después las dos capturas de PageSpeed y, al final, las tres notas de abajo.

**Decir:** «En este punto se puede ver qué tan rápido es el sistema. El primer número es 100: es el puntaje de rendimiento que nos dio PageSpeed, la herramienta de Google que califica de 0 a 100 cómo carga una página. Lo obtuvimos tanto en celular como en computadora, y la meta era 90. En las capturas se ven las cuatro notas que da la herramienta: rendimiento, accesibilidad, buenas prácticas y SEO; todas están en verde, que es el rango de 90 a 100. En celular, la prueba simula un teléfono con una conexión 4G lenta, y aun así el contenido aparece en un segundo. El segundo número, 424 milisegundos, es lo que tarda la página más lenta una vez iniciada la sesión: medimos cada página cinco veces y todas responden entre 160 y 424 milisegundos, cuando la meta del requerimiento RNF04 es un segundo y medio. Y el tercero, menos 98 %, es cuánto menos pesa la miniatura frente a la foto original: la original pesa casi 1,9 megabytes, el visor del caso usa una versión de 539 kilobytes y la bandeja solo una miniatura de 32 kilobytes. Por eso las pantallas cargan rápido aunque haya muchas fotos.»

> **Para entender** · diapositiva 16
>
> **En una frase:** El sistema carga más rápido que la meta, en celular y en computadora, y las fotos pesan poco.
>
> - **PageSpeed:** herramienta de Google que pone nota de 0 a 100.
> - **ms (milisegundo):** una milésima de segundo; 424 ms es menos de medio segundo.
> - **Miniatura:** la versión pequeña de la foto.
> - **RNF04:** el requerimiento de velocidad: menos de 1,5 s.
> - **SEO:** qué tan bien encuentran la página los buscadores.

## Diapositiva 17 · Una bandeja de 25 casos baja 0,8 MB, no 47 MB

**Señalar:** las barras del gráfico de la izquierda y después las tarjetas de la derecha.

**Decir:** «En este gráfico se puede ver por qué la web es rápida. Una foto original pesa casi 1.900 KB. En el detalle de un caso mostramos una versión de 539 KB, 72 % más liviana, y en la bandeja una miniatura de solo 32 KB. Por eso abrir una bandeja de 25 casos descarga menos de 1 MB en vez de 47 MB. La foto original solo se abre si el especialista la pide. A la derecha del gráfico están los tiempos de cada página, todos muy por debajo de la meta.»

> **Para entender** · diapositiva 17
>
> **En una frase:** Mostrar fotos pequeñas donde no hace falta la grande hace la web unas 50 veces más liviana.
>
> - **KB y MB:** tamaño de un archivo; 1 MB son unos 1.000 KB.
> - **Bandeja:** la lista de casos por revisar.

## Diapositiva 18 · Metas de atención y una web que cabe en el celular

**Señalar:** la tabla de prioridades, la tarjeta de abajo y los dos celulares de la derecha.

**Decir:** «En este apartado se pueden ver los niveles de servicio. La tabla dice cuánto tiempo tenemos para responder y para resolver un incidente según su prioridad: un incidente crítico, P1, se responde en 30 minutos y se resuelve en 4 horas. Estos tiempos están configurados en Jira y se miden solos, de lunes a sábado de 6 de la mañana a 2 de la tarde. La tarjeta del respaldo indica que la restauración está muy por debajo de la meta de 4 horas; la prueba completa la vemos en el punto 5. A la derecha se ve la web en un celular: las tablas se vuelven tarjetas, así el supervisor puede revisar un caso desde el campo.»

> **Para entender** · diapositiva 18
>
> **En una frase:** Cada tipo de problema tiene un plazo para responder y resolver, y la web se acomoda a la pantalla del celular.
>
> - **SLA:** acuerdo de nivel de servicio: el plazo prometido.
> - **P1 a P4:** prioridades; P1 es la más urgente.
> - **Responsiva:** que la página se acomoda a cualquier pantalla.

# Punto 5 · Base de datos

## Diapositiva 19 · 41 tablas y una sola puerta: Django

**Señalar:** los dos números de arriba y después las tarjetas.

**Decir:** «En este punto se puede ver cómo está integrada la base de datos. Tiene 41 tablas: 28 son las del sistema y 13 son internas de Django. Tiene 54 restricciones que impiden guardar datos fuera de rango o repetidos. Y la puerta es una sola: ni la app ni la web tocan la base directamente, todo pasa por Django. Las tarjetas explican cómo se protege la información: cada foto está amarrada a una sesión, una pasada y un lote; la auditoría no se puede editar ni borrar; si la app reenvía datos por mala señal, no se duplican; y el esquema solo cambia con migraciones registradas.»

> **Para entender** · diapositiva 19
>
> **En una frase:** La base de datos tiene 41 tablas y solo Django puede entrar; así nadie la daña por error.
>
> - **Tabla:** como una hoja de Excel dentro de la base.
> - **Restricción:** una regla que impide guardar datos malos.
> - **Migración:** un cambio registrado al diseño de la base.
> - **Auditoría:** el historial de quién hizo qué.

## Diapositiva 20 · El esquema real: 28 tablas y sus relaciones

**Señalar:** las cuatro franjas de arriba abajo y la cadena de flechas.

**Decir:** «Aquí se ve el modelo entidad-relación del código en producción, ordenado en cuatro bloques. Arriba, el fundo y las cuentas: un lote tiene hileras, cada hilera tiene segmentos y cada segmento su marcador; también están los usuarios y los celulares. Luego el campo: una sesión tiene pasadas por el lateral A o B, cada pasada recorre una hilera y se divide en secuencias, y cada secuencia guarda las fotos de las dos cámaras. Después la IA y la revisión: cada foto tiene su análisis con sus cajas detectadas; si hay indicios se abre un caso y el especialista registra su revisión. Al final están los avisos por Telegram a cada destinatario y la auditoría, que registra cada acción. Con las 11 tablas de apoyo del recuadro suman 28.»

> **Para entender** · diapositiva 20
>
> **En una frase:** Muestra cómo se conectan los datos: del lote hasta el aviso, siguiendo las flechas.
>
> - **Entidad-relación:** el dibujo de las tablas y cómo se unen.
> - **1:n:** uno a muchos: un lote tiene muchas hileras.
> - **Secuencia:** cada parada en la hilera donde se toman las fotos.

## Diapositiva 21 · Los datos sobreviven a una restauración completa

**Señalar:** la terminal negra, los tres números y la captura de la Auditoría a la derecha.

**Decir:** «En este apartado se puede ver la prueba de que los datos persisten. El 5 de diciembre hicimos un respaldo completo de la base, que tardó 8 segundos, y lo restauramos en una base aparte en 22 segundos. Volvieron las 41 tablas con todas sus filas y sin ningún error. A la derecha se ve la Auditoría: cada acción que hace un usuario queda registrada.»

> **Para entender** · diapositiva 21
>
> **En una frase:** Probamos que, si se pierde la base, se recupera completa: la copia tarda 8 s y la restauración 22 s.
>
> - **Restaurar:** volver a cargar la copia de seguridad.
> - **Respaldo completo:** copia de todas las tablas con todas sus filas.

# Punto 6 · Seguridad y límite de tiempo

## Diapositiva 22 · Cada operación pasa por al menos un control

**Señalar:** los tres números del panel verde (8 h, 15, 5) y después la tabla, fila por fila.

**Decir:** «En este punto se puede ver cómo protegemos el sistema. En el panel están los tres números clave: la sesión de la web dura 8 horas, una jornada de campo; en la app el acceso dura 15 minutos y se renueva solo; y después de 5 intentos fallidos el ingreso se bloquea 15 minutos. En la tabla están los ocho controles, ordenados según la norma ISO 27001 y OWASP: las contraseñas se guardan cifradas, cada rol solo ve sus pantallas, la API exige un celular autorizado, todo viaja por HTTPS y queda un historial que no se puede borrar.»

> **Para entender** · diapositiva 22
>
> **En una frase:** Para entrar o hacer algo en el sistema hay que pasar al menos un control de seguridad.
>
> - **Sesión:** el tiempo que dura el ingreso sin volver a poner la clave.
> - **Token:** la llave temporal de la app; dura 15 minutos y se renueva sola.
> - **ISO 27001 y OWASP:** normas y guías de seguridad.
> - **HTTPS:** la conexión cifrada (el candado).

## Diapositiva 23 · Lo que ve cada rol, y lo que no puede hacer

**Señalar:** las cuatro capturas, de izquierda a derecha.

**Decir:** «Aquí se ven los controles en pantalla. En la primera captura, un ingreso con error: a los cinco intentos se bloquea. En la segunda, un supervisor abre un caso, pero no ve el botón para decidir, porque eso solo lo hace el especialista. En la tercera, la gestión de usuarios: solo el administrador crea cuentas y asigna roles. Y en la cuarta, los celulares autorizados: si uno se pierde, el administrador lo revoca y queda bloqueado.»

> **Para entender** · diapositiva 23
>
> **En una frase:** Se ven los controles en pantalla: bloqueo por intentos, roles sin permiso y celulares revocados.
>
> - **Rol:** tipo de usuario con sus permisos.
> - **Revocar:** quitar el permiso a un celular perdido.

# Punto 7 · Despliegue

## Diapositiva 24 · Desplegar es repetible: git pull y un script

**Señalar:** la tabla de datos.

**Decir:** «En este punto se puede ver cómo y dónde corre el sistema. Está en un servidor en la nube de Hostinger, junto con Supabase para la base y Cloudinary para las fotos. Corre en dos contenedores, uno para la web y otro para la IA; sus límites de CPU y memoria los vemos en el punto 10. Las claves y contraseñas viven en variables del servidor, nunca en el código. Antes de desplegar pasan 319 pruebas automáticas de la web y 168 de la app; después, un diagnóstico revisa todo. Y desplegar se reduce a traer los cambios de GitHub y ejecutar un script, como se ve en la siguiente diapositiva.»

> **Para entender** · diapositiva 24
>
> **En una frase:** Poner una versión nueva en el servidor siempre es igual: traer los cambios y correr un script, con pruebas antes y diagnóstico después.
>
> - **Desplegar:** publicar la versión nueva en el servidor real.
> - **Contenedor:** una caja aislada donde corre una parte: la web o la IA.
> - **Variables del servidor:** donde se guardan las claves, fuera del código.
> - **Pruebas automáticas:** programas que verifican que nada se rompió: 319 en la web y 168 en la app.

## Diapositiva 25 · Tres pasos, de la computadora a producción

**Señalar:** las tres capturas, en orden 1, 2 y 3.

**Decir:** «Aquí se puede ver un despliegue real, paso a paso. En el paso 1, desde la computadora, se hace el commit con un mensaje que describe el cambio y se sube a GitHub. En el paso 2, ya en el servidor, se ejecuta la actualización: el script reconstruye los contenedores, actualiza la base y deja todo funcionando. En el paso 3 se verifica en producción: el diagnóstico dio 26 controles correctos y 0 errores, y el enlace de soporte respondió como debía.»

> **Para entender** · diapositiva 25
>
> **En una frase:** Es un despliegue real en 3 pasos: subir el cambio, actualizar el servidor y verificar.
>
> - **git pull:** traer los cambios de GitHub al servidor.
> - **Producción:** el sistema real que usan los usuarios.
> - **Diagnóstico:** revisión automática: 26 controles y 0 errores.

## Diapositiva 26 · Seis errores al desplegar, seis soluciones

**Señalar:** la tabla, sobre todo la última fila.

**Decir:** «En esta tabla se pueden ver los errores que encontramos al desplegar, cuál fue la causa y cómo lo solucionamos. Por ejemplo, el certificado de seguridad no se emitía porque el dominio todavía no apuntaba al servidor. El último error apareció en la verificación más reciente: el enlace de soporte respondía con un error 405. Lo corregimos el mismo día y agregamos una prueba automática para que no vuelva a pasar.»

> **Para entender** · diapositiva 26
>
> **En una frase:** Al desplegar aparecieron errores; cada uno tiene su causa y su solución.
>
> - **Certificado:** lo que permite el HTTPS.
> - **Dominio:** la dirección web: monitoreo.agricolariachuelo.org.
> - **Error 405:** el servidor rechaza ese tipo de petición.

# Punto 8 · Solicitudes de servicio

## Diapositiva 27 · Toda solicitud entra por un solo portal

**Señalar:** las seis tarjetas del ciclo, del 1 al 6, y después la tabla de abajo.

**Decir:** «En este punto se puede ver cómo se atienden los pedidos de los usuarios. Las seis tarjetas son el ciclo de una solicitud: el usuario la crea, una regla le pone la prioridad según el impacto y la urgencia, un agente la atiende, si falta información se le pregunta al usuario y el reloj se detiene, después se resuelve con un motivo y, si nadie reclama en dos días, se cierra sola. En la tabla se ve quién llega y cómo: el operador desde la app, el especialista y el supervisor desde la web, los agentes desde Jira, y dos avisos automáticos, el del monitor y el del respaldo, que abren incidentes sin intervención de nadie.»

> **Para entender** · diapositiva 27
>
> **En una frase:** Todos los pedidos entran por un solo portal y siguen un ciclo de 6 pasos hasta cerrarse.
>
> - **Agente:** la persona del equipo que atiende en Jira.
> - **Impacto y urgencia:** con esos dos datos se calcula la prioridad.
> - **Cierre automático:** si en 2 días nadie reclama, se cierra solo.

## Diapositiva 28 · Una solicitud real, del formulario a la respuesta

**Señalar:** las cuatro capturas, en orden.

**Decir:** «Aquí se puede ver una solicitud real, la SOP-10, de principio a fin. En la primera captura el usuario llena el formulario en el portal. En la segunda, el agente la toma y se ve su tiempo de atención de 16 horas de servicio. En la tercera, la solicitud queda resuelta con su motivo. Y en la cuarta se ve lo que ve el usuario: la respuesta y cada cambio de estado, que además le llega por correo.»

> **Para entender** · diapositiva 28
>
> **En una frase:** Es un caso real, la SOP-10, de principio a fin con capturas.
>
> - **SOP-10:** el número del pedido en Jira.
> - **Horas de servicio:** solo cuentan las horas del horario de atención.

## Diapositiva 29 · El operador reporta desde la app, incluso sin señal

**Señalar:** las tres tarjetas de la izquierda y las dos capturas de Jira.

**Decir:** «En este apartado se puede ver lo más nuevo. El operador de campo solo usa la app y muchas veces no tiene señal. Por eso la app tiene ahora una pantalla Soporte: abre un correo ya redactado con los datos del celular y el último código de soporte, y ese correo crea un incidente en el portal. Si no hay señal, el correo espera en la bandeja de salida y se envía cuando vuelve. En las capturas se ve el canal de correo configurado en Jira y la regla R-10: si el respaldo semanal falla, el servidor avisa y se abre un incidente de prioridad alta.»

> **Para entender** · diapositiva 29
>
> **En una frase:** El operador de campo también puede pedir ayuda desde la app, aunque no tenga señal.
>
> - **Bandeja de salida:** el correo espera ahí hasta que haya señal.
> - **Regla R-10:** automatización de Jira que abre un incidente si falla el respaldo.

# Punto 9 · Control de cambios

## Diapositiva 30 · Ningún cambio entra sin su solicitud

**Señalar:** la línea del panel verde (RFC → registro → ADR → versión → commit) y después la tabla.

**Decir:** «En este punto se puede ver cómo controlamos los cambios. Cada cambio importante sigue el mismo camino, que está en el panel: nace como una solicitud de cambio con el formato oficial, se registra, se decide en un documento de decisión, se implementa en una versión y termina en un commit de GitHub. En la tabla están las once solicitudes con su versión y su commit. La SC-01 está aprobada; las demás ya están implementadas y esperan el acta del comité. La SC-06 y la SC-07 son aclaraciones del documento, sin código.»

> **Para entender** · diapositiva 30
>
> **En una frase:** Ningún cambio se hace sin papel: solicitud, registro, decisión, versión y commit.
>
> - **ADR:** documento que explica por qué se decidió algo.
> - **Comité de cambios:** quienes aprueban las solicitudes; la SC-01 está aprobada y las demás esperan el acta.

## Diapositiva 31 · El commit cita la solicitud y la decisión

**Señalar:** la terminal grande, las tres tarjetas de abajo y el historial de GitHub a la derecha.

**Decir:** «Aquí se puede ver un ejemplo concreto, la SC-11, que es el soporte desde la app. Primero se corrieron las 168 pruebas de la app y todas pasaron. Después se hizo el commit, y su mensaje cita la solicitud SC-11 y la decisión de diseño. Por último, queda en el historial de GitHub con su autor y su fecha, que es lo que se ve a la derecha.»

> **Para entender** · diapositiva 31
>
> **En una frase:** Es un ejemplo real: el commit de la SC-11 cita su solicitud y su decisión, y pasó las 168 pruebas.
>
> - **Mensaje de commit:** la descripción del cambio guardado.
> - **Historial de GitHub:** la lista de todos los cambios con autor y fecha.

# Punto 10 · Rendimiento y capacidad

## Diapositiva 32 · Un servidor pequeño, bien repartido

**Señalar:** los tres números y después la tabla.

**Decir:** «En este último punto se pueden ver los límites del sistema. El servidor tiene 1 procesador y 3,8 GB de memoria. La web atiende 8 peticiones a la vez, porque corre en 2 procesos con 4 hilos cada uno. Eso alcanza para el piloto, que tiene de 10 a 20 operadores en campo más los tres roles de la web. Como el servidor es compartido, cada parte tiene un tope: la web hasta 0,8 de CPU y 700 MB, y la IA hasta 0,7 de CPU y 1,2 GB. La prueba de carga ya está preparada para 20 usuarios durante 3 minutos y se ejecutará fuera del horario de campo.»

> **Para entender** · diapositiva 32
>
> **En una frase:** El servidor es pequeño, pero alcanza para el piloto porque cada parte tiene su límite.
>
> - **CPU:** el procesador.
> - **Petición:** cada vez que alguien pide una página o un dato.
> - **Prueba de carga:** simular muchos usuarios a la vez.

## Diapositiva 33 · Si algo falla en campo, lo capturado no se pierde

**Señalar:** la tabla de fallas, fila por fila, y los dos celulares de la derecha.

**Decir:** «En este apartado se puede ver qué pasa si falla un celular. Si una cámara toma una foto mala, el Controlador pide repetirla, como máximo dos veces, para que no se trabe la pasada; eso se ve en el primer celular. Si una cámara se apaga, la pasada se pausa y se retoma después. Si falla el Controlador, la sesión queda guardada en el teléfono hasta sincronizar, como se ve en el segundo celular. Y si no hay internet, todo se guarda y se sincroniza al volver la señal, sin duplicar nada. El único cuidado es no minimizar la app del Controlador, porque las cámaras se desconectan.»

> **Para entender** · diapositiva 33
>
> **En una frase:** Si falla un celular o la señal, lo que ya se capturó no se pierde.
>
> - **Repetir foto:** como máximo 2 veces por punto, para no trabar la pasada.
> - **Minimizar la app:** dejarla en segundo plano; el Controlador no debe hacerlo.

# Demostración en vivo

Antes de empezar: sesión iniciada en la web como administrador, Jira abierto en el espacio de soporte, una terminal conectada al servidor y un celular con la app instalada. No ejecutar el script de actualización ni pruebas de carga en vivo. Cada clic en la diapositiva ilumina el paso siguiente.

## Diapositiva 34 · Recorrido por la web en producción

**Decir al abrir:** «Ahora vamos a ver todo esto funcionando en la web real.»

1. **Bandeja:** «En la bandeja se ven los casos con su miniatura, no la foto original; por eso carga rápido.»
2. **Revisar un caso:** «Al abrir un caso se ve lo que sugiere la IA, pero la decisión la toma el especialista con estos botones.»
3. **Auditoría:** «Aquí queda cada acción. Si buscamos un código de soporte, aparece exactamente qué pasó.»
4. **Página de error:** «Si algo falla, la página muestra un código de soporte y un enlace para reportarlo.»
5. **Jira:** «Este es el portal: aquí está la SOP-10, las colas del equipo y el tiempo de atención de cada solicitud.»
6. **Servidor:** «En la terminal se ve el último commit desplegado y los contenedores funcionando.»

> **Para entender** · diapositiva 34
>
> **En una frase:** Es la demostración en la web real: bandeja, caso, auditoría, página de error, Jira y servidor.
>
> - **Terminal:** la ventana de comandos del servidor.
> - **Código de soporte:** si algo falla en vivo, búscalo en la Auditoría.

## Diapositiva 35 · Una pasada en el celular

**Decir al abrir:** «Ahora la app, que es lo que usa el operador en el campo.»

1. **Función:** «Después de ingresar, cada celular elige si será Controlador, Cámara 1 o Cámara 2.»
2. **Prueba corta:** «Antes de salir al campo se prueba que las dos cámaras respondan.»
3. **Pasada activa:** «Aquí se toman las fotos; si una sale mal, el Controlador pide repetirla, como máximo dos veces.»
4. **Sincronizar:** «Cuando vuelve la señal, todo sube al servidor sin duplicar nada.»
5. **Ajustes y Soporte:** «Esta es la pantalla nueva: abre un correo ya redactado con el código de soporte, y si no hay señal queda en la bandeja de salida.»
6. **Ubicar plaga:** «El especialista ve en el mapa dónde están las alertas para ir al lugar.»

**Si algo falla en vivo:** mostrar el código de soporte de la página de error y buscarlo en la Auditoría: así también se demuestra el soporte.

> **Para entender** · diapositiva 35
>
> **En una frase:** Es la demostración en el celular: elegir función, probar, tomar fotos, sincronizar y pedir soporte.
>
> - **Prueba corta:** comprobar que las dos cámaras responden antes de salir.
> - **Ubicar plaga:** el mapa que lleva al lugar de la alerta.

# Resultados, conclusiones y cierre

## Diapositiva 36 · Resultados por hipótesis

**Señalar:** la tabla fila por fila; en cada fila, primero el pretest y después el postest.

**Decir:** «En esta tabla se pueden ver los resultados por hipótesis, tomados de los anexos 48 y 50 del informe. En la eficiencia operativa, cada operador pasó de revisar 339 plantas al día a 841, y el tiempo hasta que el especialista confirma bajó de 51 horas a poco más de una hora. En la efectividad, las fotos que no servían como evidencia pasaron de 41 % a 0 %, porque el celular rechaza la foto borrosa antes de enviarla. En la trazabilidad, los registros con error de ubicación pasaron de 67 % a 0 %, y la alerta de un foco pasó de 31 horas a segundos, por Telegram. Los cinco indicadores mejoran, así que se cumplen las tres hipótesis específicas y, con ellas, la general.»

> **Para entender** · diapositiva 36
>
> **En una frase:** Antes y después: con el sistema todos los indicadores mejoraron, así que las hipótesis se cumplen.
>
> - **Indicador:** el número que se mide.
> - **Pretest y postest:** antes y después del sistema.
> - **Se cumple:** el resultado mejoró como esperábamos.

## Diapositiva 37 · Conclusiones

**Señalar:** las cuatro tarjetas, en orden, y al final la línea de siguientes pasos.

**Decir:** «Para cerrar, tenemos una conclusión por cada objetivo. La general: el sistema está en producción y une la captura en campo, el análisis con IA, la revisión del especialista y el seguimiento. Sobre la eficiencia: la evidencia se registra en el mismo recorrido, sin transcribir a Excel y sin depender de internet. Sobre la efectividad: cada hallazgo queda documentado con doble foto y revisado por el especialista, porque la IA solo sugiere. Y sobre la trazabilidad: cada caso guarda su ubicación exacta, se encuentra en el mapa y su historial queda registrado. Como siguientes pasos nos queda instalar la app en los tres celulares del piloto, probar la regla del respaldo en el servidor y ejecutar la prueba de carga.»

> **Para entender** · diapositiva 37
>
> **En una frase:** Una conclusión por cada objetivo y, al final, lo que falta hacer.
>
> - **Siguientes pasos:** lo pendiente después del curso: app en los 3 celulares, regla R-10 y prueba de carga.

## Diapositiva 38 · Gracias

**Señalar:** la palabra «Gracias».

**Decir:** «Muchas gracias, profesor, por su atención y por la guía durante el curso. Quedamos atentos a sus preguntas.»

> **Para entender** · diapositiva 38
>
> **En una frase:** Cierra y da paso a las preguntas.
>
> - **Si no sabes una respuesta:** usa la tabla «Preguntas probables» al final de este guion.

## Preguntas probables

| Pregunta | Respuesta corta |
| --- | --- |
| ¿Por qué Jira y no un sistema propio? | Es gratis hasta 3 agentes y ya trae portal y tiempos de atención; hacer uno propio era otro sistema que mantener. |
| ¿Qué pasa si se cae la base? | Hay un respaldo semanal probado y una copia fuera del servidor; si el respaldo falla, la regla R-10 abre un incidente. |
| ¿Cómo saben que la IA no se equivoca? | La IA no decide: solo sugiere indicios, y el especialista confirma o descarta cada caso. |
| ¿Por qué no se ve la foto original? | Por velocidad: la bandeja usa miniaturas y el original se abre solo si se pide. |
| ¿Por qué las ramas se llaman RiachueloWeb y RiachueloApp? | Son los nombres que usamos en la presentación para la rama de la plataforma web y la de la app móvil. |

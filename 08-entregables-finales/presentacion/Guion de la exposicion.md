---
title: "Guion de la exposición · Monitoreo y detección de plagas en vid"
lang: es
---

# Cómo usar este guion

La exposición tiene **31 diapositivas** y dura unos **14 a 15 minutos** hablando a ritmo lento (unos 12 a ritmo normal), con la demostración incluida. Después de «Gracias» no hay más diapositivas.

- **Señalar:** la parte de la diapositiva que se muestra con la mano o el puntero.
- **Decir:** el texto para leer o contar con palabras propias. Es corto a propósito: de 10 a 30 segundos por diapositiva.
- **Para entender:** el recuadro verde explica la diapositiva en simple. Es para quien expone; no se lee en voz alta.
- **Demostración:** tres pasos en la web y tres en la app, unos 2 minutos en total. Lo demás, solo si sobra tiempo.

## Diapositiva 1 · Portada

**Señalar:** el título y los integrantes.

**Decir:** «Buenos días, profesor. Somos el equipo del sistema de monitoreo y detección de plagas en vid para Agrícola Riachuelo. Primero recordaremos el planteamiento, luego los diez puntos que nos pidió, una demostración corta y, al final, los resultados.»

> **Para entender** · diapositiva 1
>
> **En una frase:** Es solo la presentación: saludas y anuncias el orden. Primero el planteamiento, luego los 10 puntos del docente, después la demostración y al final los resultados.
>
> - **Agrícola Riachuelo:** la empresa de Ica dueña del fundo de vid donde se usa el sistema.
> - **Chanchito blanco:** la plaga de la vid que buscamos; deja una sustancia pegajosa llamada melaza.

# Planteamiento

## Diapositiva 2 · El problema que planteamos al inicio

**Señalar:** la foto y las tres tarjetas.

**Decir:** «Antes del sistema, entre 10 y 20 personas revisaban las hileras a ojo y anotaban en papel o en Excel: sin foto, sin lugar exacto y sin seguimiento. Nuestra pregunta fue en qué medida un sistema tecnológico mejora ese monitoreo, y lo medimos antes y después del sistema: pretest y postest.»

> **Para entender** · diapositiva 2
>
> **En una frase:** Antes todo se hacía a ojo y en papel. Queremos demostrar que, con el sistema, el monitoreo mejora.
>
> - **Monitoreo fitosanitario:** revisar las plantas buscando plagas o enfermedades.
> - **Pretest y postest:** medir antes y después de usar el sistema para comparar.
> - **Diseño preexperimental:** un solo grupo, medido antes y después, sin grupo de comparación.
> - **Segmento:** un tramo fijo de unos 20 m de una hilera.

## Diapositiva 3 · Cuatro objetivos y cuatro hipótesis

**Señalar:** la tabla, fila por fila.

**Decir:** «Tenemos un objetivo general y tres específicos, cada uno con su hipótesis. La eficiencia la medimos con las plantas revisadas y las horas hasta la confirmación; la efectividad, con las fotos que no sirven; y la trazabilidad, con los errores de ubicación y el tiempo de la alerta.»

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

**Señalar:** el panel verde y la tabla.

**Decir:** «Punto uno: de la primera versión a la actual. Teníamos Spring Boot, Angular, RabbitMQ y Amazon S3; con la SC-01 pasamos a un solo servidor en Django, con la base en Supabase y las fotos en Cloudinary. Los avisos pasaron a Telegram.»

> **Para entender** · diapositiva 4
>
> **En una frase:** La primera versión tenía demasiadas piezas. Se simplificó a un solo servidor y servicios en la nube, con un cambio aprobado: la SC-01.
>
> - **Spring Boot, Angular, Django:** tecnologías para programar el servidor y la web; Django hace las dos cosas a la vez.
> - **SC (solicitud de cambio):** documento formal que pide y justifica un cambio al plan.
> - **Supabase:** la base de datos en la nube.
> - **Cloudinary:** el servicio donde se guardan las fotos.

## Diapositiva 5 · Así creció el sistema, versión por versión

**Señalar:** las dos tablas y las filas doradas.

**Decir:** «Estas son las versiones: la web tuvo nueve entregas y la app 18 commits. Lo más reciente es el soporte desde la app.»

> **Para entender** · diapositiva 5
>
> **En una frase:** El sistema no se hizo de golpe: se fue entregando por partes. La web en 9 versiones y la app en 18 commits.
>
> - **Versión:** una entrega con número, por ejemplo v1.6.3.
> - **Commit:** cada cambio guardado en GitHub.
> - **Rama:** una línea de trabajo separada en GitHub: RiachueloWeb y RiachueloApp.

## Diapositiva 6 · Un portal de ayuda y un log de cada llamada

**Señalar:** el portal y la franja negra del log.

**Decir:** «Este es el portal de soporte: INC para reportar una falla y SOL para pedir un servicio. Y cada llamada a la API queda en el log con un código de soporte para encontrarla.»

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

**Señalar:** la tabla de herramientas.

**Decir:** «Punto dos. Planificamos con PMBOK y Scrum, en seis sprints de dos semanas. Cada herramienta tiene su uso: GitHub, Jira, Docker con Traefik, Supabase y Cloudinary.»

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

**Señalar:** el organigrama.

**Decir:** «Cada integrante tiene su rol: la Gerencia aprueba, el Jefe de Fundo decide qué se construye y el Project Manager coordina al equipo.»

> **Para entender** · diapositiva 8
>
> **En una frase:** Cada persona tiene un rol, y siempre hay alguien que aprueba.
>
> - **Patrocinador:** la Gerencia: pone los recursos y aprueba el inicio y el cierre.
> - **Product Owner:** quien decide qué se construye; aquí, el Jefe de Fundo.
> - **Project Manager:** quien coordina al equipo.

## Diapositiva 9 · Lo que corre hoy: campo, servidor y nube

**Señalar:** los cinco pasos, de izquierda a derecha.

**Decir:** «Esta es la arquitectura, siguiendo una foto. Dos cámaras la toman en la hilera, aun sin internet. Al volver la señal, se envía al servidor. Allí la IA marca los indicios de chanchito blanco. El especialista confirma o descarta en la web y Telegram avisa al jefe de fundo.»

> **Para entender** · diapositiva 9
>
> **En una frase:** Sigue el camino de una foto: se toma en la hilera, sube al servidor, la IA la revisa, el especialista decide y Telegram avisa.
>
> - **Controlador:** el celular que dirige; los otros dos son las cámaras.
> - **Sincronizar:** enviar al servidor lo guardado cuando vuelve la señal.
> - **Worker:** el proceso que analiza las fotos en segundo plano.
> - **YOLO:** el modelo de IA que dibuja cajas donde ve la plaga.
> - **Melaza:** la sustancia pegajosa que deja el chanchito blanco.

## Diapositiva 10 · La operación que sostiene el sistema

**Señalar:** las cuatro columnas.

**Decir:** «Y esta es la operación que lo sostiene. Actualizar: el cambio va de GitHub al servidor con un solo script. Respaldar: cada domingo se copia la base completa. Vigilar: un monitor revisa la web cada cinco minutos y, si cae, abre un incidente. Atender: el usuario reporta y su pedido llega a Jira.»

> **Para entender** · diapositiva 10
>
> **En una frase:** Cuatro tareas mantienen vivo el sistema: actualizarlo, respaldarlo, vigilar que no se caiga y atender a los usuarios.
>
> - **Script:** un archivo que ejecuta varios pasos solo (actualizar.sh).
> - **APK:** el instalador de la app en Android.
> - **Respaldo:** copia de seguridad de la base de datos.
> - **UptimeRobot:** servicio que entra a la web cada 5 minutos para ver si responde.
> - **P1:** la prioridad más alta.

# Punto 3 · Prototipo y riesgos

## Diapositiva 11 · El prototipo se respetó; lo que cambió tiene su RFC

**Señalar:** cada fila: prototipo, flecha y pantalla real.

**Decir:** «Punto tres. El prototipo se respetó: la selección de rol pasó a ser la función del celular, el dashboard es el panel del fundo y el mapa ganó la vista satelital. Todo lo que cambió tiene su solicitud de cambio.»

> **Para entender** · diapositiva 11
>
> **En una frase:** Lo que se diseñó en el prototipo es lo que se construyó. Lo que cambió tiene su solicitud de cambio.
>
> - **Prototipo:** el diseño de las pantallas antes de programar.
> - **RFC:** otro nombre de la solicitud de cambio.
> - **Panel o dashboard:** la pantalla de indicadores.

## Diapositiva 12 · Ocho riesgos ocurrieron; los ocho tienen respuesta

**Señalar:** la tabla, sobre todo la primera fila.

**Decir:** «Estos son los riesgos que sí ocurrieron y cómo respondimos. El más serio: una limpieza automática borró 246 fotos; desde entonces todo pasa primero por una papelera.»

> **Para entender** · diapositiva 12
>
> **En una frase:** No son riesgos imaginados: son problemas que pasaron de verdad y cómo los resolvimos.
>
> - **Riesgo:** algo que puede salir mal.
> - **Papelera:** donde queda lo borrado unos días antes de eliminarse.
> - **Plan gratuito:** la versión sin costo de un servicio; aquí, sin respaldos.

# Punto 4 · SLA, velocidad, imágenes y página responsiva

## Diapositiva 13 · Más rápido que la meta, en celular y en computadora

**Señalar:** los tres números grandes.

**Decir:** «Punto cuatro: la velocidad. PageSpeed de Google nos dio 100 en rendimiento, en celular y en computadora, con una meta de 90. La página más lenta con sesión tarda 424 milisegundos, frente a una meta de un segundo y medio. Y la miniatura pesa 98 % menos que la foto original.»

> **Para entender** · diapositiva 13
>
> **En una frase:** El sistema carga más rápido que la meta, en celular y en computadora, y las fotos pesan poco.
>
> - **PageSpeed:** herramienta de Google que pone nota de 0 a 100.
> - **ms (milisegundo):** una milésima de segundo; 424 ms es menos de medio segundo.
> - **Miniatura:** la versión pequeña de la foto.
> - **RNF04:** el requerimiento de velocidad: menos de 1,5 s.
> - **SEO:** qué tan bien encuentran la página los buscadores.

## Diapositiva 14 · Metas de atención y una web que cabe en el celular

**Señalar:** la tabla de prioridades y los celulares.

**Decir:** «Los tiempos de atención están configurados en Jira: un incidente crítico se responde en 30 minutos y se resuelve en 4 horas. Y la web es responsiva: en el celular las tablas se vuelven tarjetas, así el supervisor revisa un caso desde el campo.»

> **Para entender** · diapositiva 14
>
> **En una frase:** Cada tipo de problema tiene un plazo para responder y resolver, y la web se acomoda a la pantalla del celular.
>
> - **SLA:** acuerdo de nivel de servicio: el plazo prometido.
> - **P1 a P4:** prioridades; P1 es la más urgente.
> - **Responsiva:** que la página se acomoda a cualquier pantalla.

# Punto 5 · Base de datos

## Diapositiva 15 · 41 tablas y una sola puerta: Django

**Señalar:** los dos números y las tarjetas.

**Decir:** «Punto cinco: la base de datos. Tiene 41 tablas y 54 restricciones que impiden guardar datos malos. Y tiene una sola puerta: ni la app ni la web entran directo, todo pasa por Django. La auditoría no se puede editar ni borrar.»

> **Para entender** · diapositiva 15
>
> **En una frase:** La base de datos tiene 41 tablas y solo Django puede entrar; así nadie la daña por error.
>
> - **Tabla:** como una hoja de Excel dentro de la base.
> - **Restricción:** una regla que impide guardar datos malos.
> - **Migración:** un cambio registrado al diseño de la base.
> - **Auditoría:** el historial de quién hizo qué.

## Diapositiva 16 · El esquema real: 28 tablas y sus relaciones

**Señalar:** las cuatro franjas, de arriba abajo.

**Decir:** «Este es el esquema real. Sigue el trabajo de campo: lote, hilera, pasada, foto, análisis de la IA, caso, revisión del especialista y aviso por Telegram.»

> **Para entender** · diapositiva 16
>
> **En una frase:** Muestra cómo se conectan los datos: del lote hasta el aviso, siguiendo las flechas.
>
> - **Entidad-relación:** el dibujo de las tablas y cómo se unen.
> - **1:n:** uno a muchos: un lote tiene muchas hileras.
> - **Secuencia:** cada parada en la hilera donde se toman las fotos.

## Diapositiva 17 · Los datos sobreviven a una restauración completa

**Señalar:** la terminal y los tres números.

**Decir:** «Y los datos persisten: el 5 de diciembre respaldamos la base en 8 segundos y la restauramos aparte en 22. Volvieron las 41 tablas sin un solo error.»

> **Para entender** · diapositiva 17
>
> **En una frase:** Probamos que, si se pierde la base, se recupera completa: la copia tarda 8 s y la restauración 22 s.
>
> - **Restaurar:** volver a cargar la copia de seguridad.
> - **Respaldo completo:** copia de todas las tablas con todas sus filas.

# Punto 6 · Seguridad y límite de tiempo

## Diapositiva 18 · Cada operación pasa por al menos un control

**Señalar:** los tres números y la tabla.

**Decir:** «Punto seis: la seguridad. La sesión web dura 8 horas; en la app el acceso dura 15 minutos y se renueva solo; y tras 5 intentos fallidos el ingreso se bloquea. Además, cada rol ve solo sus pantallas, todo viaja por HTTPS y el historial no se puede borrar.»

> **Para entender** · diapositiva 18
>
> **En una frase:** Para entrar o hacer algo en el sistema hay que pasar al menos un control de seguridad.
>
> - **Sesión:** el tiempo que dura el ingreso sin volver a poner la clave.
> - **Token:** la llave temporal de la app; dura 15 minutos y se renueva sola.
> - **ISO 27001 y OWASP:** normas y guías de seguridad.
> - **HTTPS:** la conexión cifrada (el candado).

# Punto 7 · Despliegue

## Diapositiva 19 · Desplegar es repetible: git pull y un script

**Señalar:** la tabla de datos.

**Decir:** «Punto siete: el sistema corre en un servidor de Hostinger, en dos contenedores: la web y la IA. Antes de desplegar pasan 319 pruebas de la web y 168 de la app.»

> **Para entender** · diapositiva 19
>
> **En una frase:** Poner una versión nueva en el servidor siempre es igual: traer los cambios y correr un script, con pruebas antes y diagnóstico después.
>
> - **Desplegar:** publicar la versión nueva en el servidor real.
> - **Contenedor:** una caja aislada donde corre una parte: la web o la IA.
> - **Variables del servidor:** donde se guardan las claves, fuera del código.
> - **Pruebas automáticas:** programas que verifican que nada se rompió: 319 en la web y 168 en la app.

## Diapositiva 20 · Tres pasos, de la computadora a producción

**Señalar:** las tres capturas.

**Decir:** «Así se ve un despliegue real: commit, actualización en el servidor con un script y verificación con cero errores.»

> **Para entender** · diapositiva 20
>
> **En una frase:** Es un despliegue real en 3 pasos: subir el cambio, actualizar el servidor y verificar.
>
> - **git pull:** traer los cambios de GitHub al servidor.
> - **Producción:** el sistema real que usan los usuarios.
> - **Diagnóstico:** revisión automática: 26 controles y 0 errores.

# Punto 8 · Solicitudes de servicio

## Diapositiva 21 · Toda solicitud entra por un solo portal

**Señalar:** las seis tarjetas del ciclo.

**Decir:** «Punto ocho: toda solicitud entra por un solo portal. Una regla le pone la prioridad, un agente la atiende, se resuelve con un motivo y, si nadie reclama en dos días, se cierra sola.»

> **Para entender** · diapositiva 21
>
> **En una frase:** Todos los pedidos entran por un solo portal y siguen un ciclo de 6 pasos hasta cerrarse.
>
> - **Agente:** la persona del equipo que atiende en Jira.
> - **Impacto y urgencia:** con esos dos datos se calcula la prioridad.
> - **Cierre automático:** si en 2 días nadie reclama, se cierra solo.

## Diapositiva 22 · Una solicitud real, del formulario a la respuesta

**Señalar:** las cuatro capturas.

**Decir:** «Esta es una solicitud real, la SOP-10: del formulario a la respuesta, con su tiempo de atención.»

> **Para entender** · diapositiva 22
>
> **En una frase:** Es un caso real, la SOP-10, de principio a fin con capturas.
>
> - **SOP-10:** el número del pedido en Jira.
> - **Horas de servicio:** solo cuentan las horas del horario de atención.

## Diapositiva 23 · El operador reporta desde la app, incluso sin señal

**Señalar:** las tarjetas y las capturas de Jira.

**Decir:** «El operador también pide ayuda desde la app; si no hay señal, el correo sale cuando vuelve.»

> **Para entender** · diapositiva 23
>
> **En una frase:** El operador de campo también puede pedir ayuda desde la app, aunque no tenga señal.
>
> - **Bandeja de salida:** el correo espera ahí hasta que haya señal.
> - **Regla R-10:** automatización de Jira que abre un incidente si falla el respaldo.

# Punto 9 · Control de cambios

## Diapositiva 24 · Ningún cambio entra sin su solicitud

**Señalar:** la línea del panel verde y la tabla.

**Decir:** «Punto nueve: ningún cambio entra sin su solicitud. Cada una se registra, se decide en un documento, se implementa en una versión y termina en un commit. La SC-01 está aprobada; las demás esperan el acta del comité.»

> **Para entender** · diapositiva 24
>
> **En una frase:** Ningún cambio se hace sin papel: solicitud, registro, decisión, versión y commit.
>
> - **ADR:** documento que explica por qué se decidió algo.
> - **Comité de cambios:** quienes aprueban las solicitudes; la SC-01 está aprobada y las demás esperan el acta.

# Punto 10 · Rendimiento y capacidad

## Diapositiva 25 · Un servidor pequeño, bien repartido

**Señalar:** los tres números.

**Decir:** «Punto diez: la capacidad. El servidor tiene un procesador y 3,8 GB de memoria, y la web atiende 8 peticiones a la vez: alcanza para el piloto. Cada parte tiene su tope para no afectar a las demás.»

> **Para entender** · diapositiva 25
>
> **En una frase:** El servidor es pequeño, pero alcanza para el piloto porque cada parte tiene su límite.
>
> - **CPU:** el procesador.
> - **Petición:** cada vez que alguien pide una página o un dato.
> - **Prueba de carga:** simular muchos usuarios a la vez.

## Diapositiva 26 · Si algo falla en campo, lo capturado no se pierde

**Señalar:** la tabla de fallas.

**Decir:** «Y si falla un celular o la señal, lo capturado no se pierde: se guarda en el teléfono y se sincroniza después.»

> **Para entender** · diapositiva 26
>
> **En una frase:** Si falla un celular o la señal, lo que ya se capturó no se pierde.
>
> - **Repetir foto:** como máximo 2 veces por punto, para no trabar la pasada.
> - **Minimizar la app:** dejarla en segundo plano; el Controlador no debe hacerlo.

# Demostración en vivo

## Diapositiva 27 · Recorrido por la web en producción

**Decir al abrir:** «Ahora lo vemos en la web real.»

1. **Bandeja:** «Aquí están los casos con su miniatura; por eso carga rápido.»
2. **Abrir un caso:** «La IA sugiere los indicios y el especialista decide con estos botones.»
3. **Auditoría:** «Cada acción queda registrada con quién la hizo.»

**Si sobra tiempo:** la página de error con su código de soporte, Jira (SOP-10) y el servidor.

> **Para entender** · diapositiva 27
>
> **En una frase:** Es la demostración en la web real: bandeja, caso y auditoría. Lo demás, solo si sobra tiempo.
>
> - **Terminal:** la ventana de comandos del servidor.
> - **Código de soporte:** si algo falla en vivo, búscalo en la Auditoría.

## Diapositiva 28 · Una pasada en el celular

**Decir al abrir:** «Y esta es la app del operador.»

1. **Función:** «Cada celular elige si será Controlador, Cámara 1 o Cámara 2.»
2. **Pasada:** «Se toman las fotos; si una sale mal, se repite.»
3. **Soporte:** «Desde aquí pide ayuda, aun sin señal.»

**Si sobra tiempo:** la prueba corta, sincronizar y Ubicar plaga.

> **Para entender** · diapositiva 28
>
> **En una frase:** Es la demostración en el celular: elegir la función, hacer la pasada y pedir soporte. Lo demás, solo si sobra tiempo.
>
> - **Ubicar plaga:** el mapa que lleva al lugar de la alerta.

# Resultados, conclusiones y cierre

## Diapositiva 29 · Resultados por hipótesis

**Señalar:** la tabla, fila por fila.

**Decir:** «Los resultados, según los anexos del informe: cada operador pasó de 339 a 841 plantas al día; la confirmación bajó de 51 horas a poco más de una; las fotos inútiles y los errores de ubicación bajaron a cero, y la alerta pasó de 31 horas a segundos. Las cuatro hipótesis se cumplen.»

> **Para entender** · diapositiva 29
>
> **En una frase:** Antes y después: con el sistema todos los indicadores mejoraron, así que las hipótesis se cumplen.
>
> - **Indicador:** el número que se mide.
> - **Pretest y postest:** antes y después del sistema.
> - **Se cumple:** el resultado mejoró como esperábamos.

## Diapositiva 30 · Conclusiones

**Señalar:** las cuatro tarjetas.

**Decir:** «En conclusión: el sistema está en producción y cubre todo el proceso; la evidencia se registra en el mismo recorrido; cada hallazgo queda documentado y revisado por el especialista; y cada caso se puede ubicar y seguir. Nos queda instalar la app en los celulares del piloto y la prueba de carga.»

> **Para entender** · diapositiva 30
>
> **En una frase:** Una conclusión por cada objetivo y, al final, lo que falta hacer.
>
> - **Siguientes pasos:** lo pendiente después del curso: app en los 3 celulares, regla R-10 y prueba de carga.

## Diapositiva 31 · Gracias

**Señalar:** la palabra «Gracias».

**Decir:** «Muchas gracias, profesor. Quedamos atentos a sus preguntas.»

> **Para entender** · diapositiva 31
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

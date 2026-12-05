# 01 · El proceso de entrevista en 2026

Un proceso típico de una empresa mediana o grande a finales de 2026 tiene entre cuatro y seis pasos: screening con recruiter, una prueba técnica (online o en vivo), un "loop" de tres a cinco entrevistas y una conversación final con el hiring manager. Lo que ha cambiado en los dos últimos años no es el embudo, sino **qué se puede medir sin que la IA lo resuelva por ti**. Por eso conviven dos tendencias opuestas: empresas que te dejan (o te obligan a) usar IA en la entrevista y empresas que vuelven a pedir al menos una ronda presencial.

---

### El embudo completo y qué se decide en cada paso `Junior`

**Qué es.** La secuencia de filtros entre que envías el CV y recibes una oferta. Cada paso responde a una pregunta distinta: ¿encaja en el puesto? (recruiter), ¿sabe lo básico? (prueba técnica), ¿sabe hacer el trabajo y a qué nivel? (loop), ¿lo quiero en mi equipo? (hiring manager), ¿qué nivel y cuánto le pagamos? (comité y oferta).

**Por qué importa.** Si sabes qué pregunta responde cada ronda, preparas lo que toca. Mucha gente suspende el screening por no saber explicar en dos minutos qué ha hecho, o el loop de senior por resolver el ejercicio pero no hablar de trade-offs. En empresas grandes el **nivel** (Mid, Senior, Staff) se decide con las señales de todo el loop, no con una sola ronda: una ronda de system design floja puede hacer que te ofrezcan un nivel menos aunque apruebes.

**Lo que te preguntan.**
- "Cuéntame tu proceso con otras empresas." Sé honesto y breve: en qué fase estás, sin dar nombres si no quieres. Tener otros procesos acelera el tuyo.
- "¿Tienes alguna duda sobre el proceso?" Pregunta cuántas rondas hay, qué evalúa cada una, si se permite IA y si alguna es presencial. Es información legítima y casi siempre te la dan.

**Dónde estudiarlo.**
- [interviewing.io: guía del proceso de contratación](https://interviewing.io/guides/hiring-process) (gratis): cómo funcionan los procesos en empresas grandes, desde dentro.
- [Tech Interview Handbook](https://www.techinterviewhandbook.org/) (gratis): la guía abierta más completa para preparar cada fase; escrita por un ex-ingeniero de Meta.

---

### Screening con recruiter `Junior`

**Qué es.** Una llamada de 20-30 minutos con alguien de talent acquisition, casi nunca técnico. Comprueba que tu experiencia encaja con el puesto, tu motivación, tu disponibilidad, tu ubicación o permiso de trabajo y tus expectativas económicas.

**Por qué importa.** Es el filtro con más rechazos y el que menos se prepara. El recruiter rellena un formulario y lo pasa al hiring manager: si no le das frases claras que copiar ("lideró la migración de X que redujo Y"), no las tendrá. También es donde suele aparecer la pregunta del salario; ver [06 Negociación](06-negociacion-de-oferta.md).

**Lo que te preguntan.**
- "Háblame de ti." Un pitch de 60-90 segundos: quién eres, el proyecto más relevante para *este* puesto con un resultado concreto, por qué esta empresa ahora.
- "¿Por qué quieres dejar tu trabajo actual?" Habla de lo que buscas, no de lo que odias.
- "¿Cuáles son tus expectativas salariales?" Pospón el número o da un rango basado en datos (ver capítulo 06).

**Dónde estudiarlo.**
- [Tech Interview Handbook: autopresentación](https://www.techinterviewhandbook.org/self-introduction/) (gratis): estructura del "háblame de ti" con ejemplos.

---

### Prueba técnica u *online assessment* (OA) `Junior`

**Qué es.** Un ejercicio cronometrado en una plataforma (HackerRank, CodeSignal, CoderPad y similares): uno a cuatro problemas de algoritmos o de código práctico corregidos con tests automáticos. Algunas empresas lo sustituyen por un quiz de lectura de código o por una llamada técnica corta.

**Por qué importa.** Es el filtro más afectado por la IA: un problema de LeetCode conocido lo resuelve cualquier modelo en segundos. Las empresas responden con problemas propios o variantes, con supervisión (cámara, pantalla compartida, detección de pegado) o pasando el peso a rondas en vivo. Usar IA no autorizada en un OA es la forma más rápida de acabar en una lista negra: muchas plataformas registran el comportamiento del teclado y las pestañas.

**Lo que te preguntan.**
- Problemas de arrays, strings, hash maps, grafos y programación dinámica sencilla. Se aprueban con patrones, no con memoria: dos punteros, ventana deslizante, BFS/DFS, heap.
- Lee las condiciones: si dicen "sin IA", es sin IA. Si no lo dicen, pregunta.

**Dónde estudiarlo.**
- [Grind 75](https://www.techinterviewhandbook.org/grind75) (gratis): lista de problemas priorizada y ajustable a las semanas que tengas.
- [NeetCode Roadmap](https://neetcode.io/roadmap) (gratis, con parte de pago): los mismos patrones organizados como árbol, con vídeos de explicación.

---

### Coding en vivo `Mid`

**Qué es.** 45-60 minutos resolviendo un problema con un ingeniero delante, en un editor compartido. Se evalúa el proceso, no solo el resultado: cómo entiendes el problema, cómo eliges un enfoque, cómo escribes y pruebas el código y cómo te comunicas.

**Por qué importa.** Sigue siendo la ronda más común en empresas grandes. En 2026 los problemas tienden a ser más prácticos o de varias partes (primero la versión simple, luego "¿y si hay un millón de elementos?", luego "¿y si llegan en streaming?"), precisamente para que no baste con recordar una solución. La rúbrica habitual tiene cuatro ejes: comunicación, resolución del problema, competencia técnica y testing. Ver [04 Comunicar](04-comunicar-en-la-entrevista-tecnica.md).

**Lo que te preguntan.**
- Un problema de estructuras de datos con extensiones. Idea: aclara entradas y casos límite, di la solución de fuerza bruta y su complejidad, propone la mejor, escríbela y pruébala tú mismo con un ejemplo antes de que te lo pidan.
- "¿Qué complejidad tiene?" Tiempo y espacio, y qué cambia si los datos no caben en memoria.

**Dónde estudiarlo.**
- [Tech Interview Handbook: técnicas para la entrevista de código](https://www.techinterviewhandbook.org/coding-interview-techniques/) (gratis): qué hacer antes, durante y después de escribir código.
- [Tech Interview Handbook: rúbricas](https://www.techinterviewhandbook.org/coding-interview-rubrics/) (gratis): cómo puntúan los entrevistadores cada eje.
- [Beyond Cracking the Coding Interview](https://www.beyondctci.com/) (de pago, con capítulos gratis): la secuela del libro clásico, escrita con interviewing.io.

---

### Code review y "bug squash" `Mid`

**Qué es.** Te dan código existente (un PR, un módulo, un repositorio pequeño) y tienes que revisarlo, encontrar y arreglar un bug, o añadir una funcionalidad sin romper nada. En el "bug squash" hay un test que falla o un comportamiento incorrecto y tienes que llegar a la causa.

**Por qué importa.** Es el formato que mejor encaja con la tesis de este playbook: si la IA escribe el código, lo que te diferencia es leerlo. Cada vez más empresas lo usan porque mide lo que haces el 80 % del día (leer, navegar un código que no escribiste, razonar sobre efectos secundarios) y porque es difícil de resolver pegando el enunciado en un chat. Prepara esta ronda con el capítulo [01 Leer código](../01-leer-codigo/).

**Cómo reconocerlo en el código.** Las señales que buscan que detectes: estados compartidos mutables, errores silenciados (`catch` vacío), condiciones de carrera, *off-by-one*, consultas N+1, validación en el sitio equivocado, nombres que mienten sobre lo que hace la función, tests que no prueban nada.

**Lo que te preguntan.**
- "Revisa este PR como lo harías en tu equipo." Ordena tus comentarios por gravedad (bug, seguridad, diseño, estilo), propone el cambio, no solo el problema, y di qué aprobarías y qué bloquearías.
- "Este test falla, encuentra por qué." Explica tu método: reproducir, leer el stack trace, acotar con prints o el depurador, formular una hipótesis y comprobarla. Narra cada paso.

**Dónde estudiarlo.**
- [Google Engineering Practices: guía del revisor](https://google.github.io/eng-practices/review/reviewer/) (gratis): qué mirar en una revisión y cómo escribir comentarios útiles.
- Capítulo [01 Leer código](../01-leer-codigo/) de este playbook.

---

### System design `Senior`

**Qué es.** 45-60 minutos diseñando un sistema a partir de un enunciado abierto ("diseña un acortador de URLs", "diseña las notificaciones de una app con 50 millones de usuarios"). Se evalúa cómo acotas requisitos, estimas carga, eliges componentes, identificas cuellos de botella y defiendes trade-offs.

**Por qué importa.** Es la ronda que más pesa para decidir entre Mid, Senior y Staff. Un mid enumera componentes; un senior parte de los requisitos, cuantifica, elige con razones y sabe qué fallará primero; un staff además pregunta por el contexto organizativo (quién lo mantiene, cómo se migra desde lo que existe). La IA no ayuda aquí en tiempo real: o tienes el criterio o no. Prepáralo con el capítulo [06 System design](../06-system-design/).

**Lo que te preguntan.**
- "Diseña X." Estructura: requisitos funcionales y no funcionales, estimaciones rápidas, API, modelo de datos, diseño de alto nivel, profundizar en una o dos piezas, fallos y escalado.
- "¿Qué pasa si se cae este componente?" Habla de redundancia, degradación controlada y qué ve el usuario.

**Dónde estudiarlo.**
- [interviewing.io: guía de system design](https://interviewing.io/guides/system-design-interview) (gratis): guía larga escrita desde el lado del entrevistador.
- [System Design Primer](https://github.com/donnemartin/system-design-primer) (gratis): el repositorio de referencia para conceptos y ejercicios.
- Capítulo [06 System design](../06-system-design/) de este playbook.

---

### Behavioral `Mid`

**Qué es.** Una entrevista de 45-60 minutos con preguntas del tipo "cuéntame una vez que...". Busca evidencia de cómo te has comportado en situaciones reales: conflicto, fracaso, liderazgo, presión, ambigüedad.

**Por qué importa.** En empresas grandes tiene poder de veto y también ayuda a fijar el nivel: la misma pregunta ("un conflicto técnico") se puntúa distinto según el alcance de tu historia. En Amazon es la columna vertebral del proceso: cada ronda, técnica o no, incluye preguntas ligadas a sus Leadership Principles. El detalle y la preparación están en [03 Behavioral](03-behavioral-y-historias.md).

**Lo que te preguntan.**
- "Cuéntame un desacuerdo técnico con un compañero." Idea: el desacuerdo concreto, cómo buscaste datos, cómo se decidió y qué pasó después.

**Dónde estudiarlo.**
- [Amazon: guía de entrevistas](https://www.aboutamazon.com/news/workplace/amazon-interview-guide) (gratis): la propia Amazon explica el método STAR y qué espera en cada respuesta.

---

### Take-home `Mid`

**Qué es.** Un proyecto pequeño para hacer en casa (de 2 a 8 horas, aunque a veces se alargan), normalmente seguido de una entrevista donde lo defiendes y lo extiendes en vivo.

**Por qué importa.** Con agentes de IA, el código de un take-home ya no demuestra casi nada; lo que demuestra es **la defensa**: por qué esa estructura, qué dejaste fuera, cómo lo probarías, qué harías con más tiempo. Varias empresas lo han abandonado o lo han convertido en "hazlo con IA y luego explícalo". Fíjate en las reglas: algunas prohíben la IA en el take-home aunque la permitan en otras fases (Anthropic, por ejemplo, pide hacerlo sin su asistente salvo que se indique lo contrario). Trade-off para ti: un take-home largo te come días; pregunta el tiempo esperado y no lo superes mucho.

**Lo que te preguntan.**
- "¿Por qué lo estructuraste así?" Ten una respuesta para cada decisión y un README que liste supuestos, trade-offs y lo que harías después.
- "Añade ahora esta funcionalidad." Si entiendes tu código, es fácil. Si lo generó un agente y no lo leíste, se nota en dos minutos.

**Dónde estudiarlo.**
- [Anthropic: guía de uso de IA para candidatos](https://www.anthropic.com/candidate-ai-guidance) (gratis): ejemplo real de una política que distingue fases con y sin IA.

---

### Rondas con IA permitida `Mid`

**Qué es.** Entrevistas de código donde se espera que uses un asistente o agente (Copilot, Cursor, Claude u otro integrado en la plataforma). El problema suele ser más grande y más ambiguo que un ejercicio clásico, y la evaluación se centra en cómo diriges la herramienta y cómo revisas lo que produce.

**Por qué importa.** Es el formato que más ha crecido. Canva lo anunció en junio de 2025 para backend, frontend y ML, sustituyendo su ronda de fundamentos por una de "programación asistida por IA". Meta empezó en 2025 a probar entrevistas con IA dentro del loop presencial, con el argumento de que se parece más al trabajo real y reduce la ventaja de hacer trampas. Lo que evalúan: si aclaras requisitos antes de pedir código, si partes el problema y delegas piezas bien definidas, si lees y corriges lo generado, si detectas cuándo la IA se equivoca y si mantienes tú el control de la solución. Aceptar sin leer es la señal más negativa.

**Lo que te preguntan.**
- "Implementa esta funcionalidad en este repositorio; usa la IA como quieras." Idea: primero lee el código y explica tu plan; pide a la IA tareas acotadas; revisa cada diff en voz alta; ejecuta tests; di qué no te convence de lo que generó.
- "¿Por qué no aceptaste esa sugerencia?" Es la pregunta que buscan provocar. Ten un motivo concreto (rompía un invariante, no manejaba un caso límite, añadía una dependencia innecesaria).

**Dónde estudiarlo.**
- [Canva: "Yes, you can use AI in our interviews"](https://canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews) (gratis): por qué cambiaron el formato y qué esperan.
- [Canva: guía del entrevistador para la ronda con IA](https://www.canva.dev/blog/engineering/ai-interview-success/) (gratis): qué hacen los candidatos fuertes y los débiles.
- [interviewing.io: cómo usar la IA en la entrevista asistida de Meta](https://interviewing.io/blog/how-to-use-ai-in-meta-s-ai-assisted-coding-interview-with-real-prompts-and-examples) (gratis): ejemplos de prompts y de flujo de trabajo.
- [404 Media sobre el piloto de Meta](https://www.404media.co/meta-is-going-to-let-job-candidates-use-ai-during-coding-tests/) (gratis): la noticia original de julio de 2025.
- Capítulo [08 Ingeniería con IA](../08-ingenieria-con-ia/) de este playbook.

---

### Entrevista con el hiring manager `Senior`

**Qué es.** Conversación de 30-60 minutos con quien será tu manager. Mezcla behavioral, motivación, conversación técnica sobre tus proyectos ("explícame la arquitectura del sistema en el que trabajas") y encaje con el equipo.

**Por qué importa.** El hiring manager suele tener la última palabra y es quien defiende tu nivel ante el comité. Busca tres cosas: que entiendas el impacto de negocio de tu trabajo, que puedas trabajar con autonomía al nivel que pides y que no le vayas a crear problemas. También es tu mejor oportunidad para evaluar el puesto: el manager es el factor que más influye en tu día a día.

**Lo que te preguntan.**
- "Explícame el proyecto del que estás más orgulloso." Contexto de negocio, tu papel exacto, la decisión técnica más difícil y su trade-off, resultado medible, qué harías distinto.
- "¿Qué buscas en tu próximo puesto?" Conecta tu respuesta con lo que el equipo necesita.
- Lleva tus preguntas: ver [04 Comunicar](04-comunicar-en-la-entrevista-tecnica.md#preguntas-para-hacerle-al-entrevistador-mid).

**Dónde estudiarlo.**
- [The Manager's Path](https://www.oreilly.com/library/view/the-managers-path/9781491973882/) (de pago, Camille Fournier, O'Reilly): entender cómo piensa un manager te ayuda a responderle.

---

### Fraude con IA y vuelta a lo presencial `Mid`

**Qué es.** Desde 2024 hay herramientas que escuchan la entrevista y muestran respuestas en pantalla sin que el entrevistador lo vea, perfiles falsos con CV generados y hasta suplantación de identidad por vídeo. Las empresas responden con preguntas propias, más repreguntas, verificación de identidad y rondas presenciales.

**Por qué importa.** Cambia cómo te van a entrevistar, y te conviene saberlo para no parecer sospechoso sin querer (mirar fijamente a un lado, pausas largas antes de cada respuesta, respuestas perfectas pero sin poder profundizar). Los datos:

- Google: Sundar Pichai dijo en junio de 2025 que añadirán al menos una ronda presencial para comprobar los fundamentos.
- Una encuesta de interviewing.io a 67 entrevistadores (la mayoría de FAANG) encontró que el 81 % de los de FAANG sospechaba de candidatos usando IA para hacer trampas, alrededor de un tercio había pillado a alguien, y más de la mitad había cambiado el tipo de preguntas algorítmicas que hace.
- Gartner predice que hacia 2028 uno de cada cuatro perfiles de candidato en el mundo será falso; en su encuesta, un 6 % de candidatos admitió haber participado en fraude en entrevistas.
- El Departamento de Justicia de EE. UU. ha desmantelado redes de falsos trabajadores remotos de TI vinculados a Corea del Norte que usaban identidades robadas para conseguir empleos en más de cien empresas estadounidenses.

Consecuencia práctica: espera que te pidan encender la cámara, enseñar un documento, compartir pantalla completa o viajar a una oficina para la ronda final. Es razonable preguntar al principio qué rondas serán presenciales.

**Lo que te preguntan.**
- "Explícame esa línea." Si has usado ayuda no permitida, aquí se cae todo. La mejor defensa es no necesitarla.
- "¿Qué herramientas puedes usar en esta ronda?" Si no te lo dicen, pregunta tú antes de empezar.

**Dónde estudiarlo.**
- [Pichai en el podcast de Lex Fridman (#471, transcripción)](https://lexfridman.com/sundar-pichai-transcript) (gratis): la mención a la ronda presencial está en la parte sobre programación e IA.
- [interviewing.io: cómo está cambiando la IA los procesos](https://interviewing.io/blog/how-is-ai-changing-interview-processes-not-much-and-a-whole-lot) (gratis): la encuesta a entrevistadores con datos por empresa.
- [interviewing.io: ¿es fácil hacer trampas con ChatGPT?](https://interviewing.io/blog/how-hard-is-it-to-cheat-with-chatgpt-in-technical-interviews) (gratis): el experimento de 2023 que mostró que las preguntas conocidas ya no sirven.
- [HR Dive sobre la predicción de Gartner](https://www.hrdive.com/news/fake-job-candidates-ai/757126/) (gratis): resumen del informe y recomendaciones para empresas.
- [Departamento de Justicia de EE. UU.: acciones contra falsos trabajadores remotos de TI](https://www.justice.gov/opa/pr/justice-department-announces-coordinated-nationwide-actions-combat-north-korean-remote) (gratis): el caso oficial de junio de 2025.

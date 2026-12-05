# 04 · Comunicar en una entrevista técnica

En una entrevista técnica el entrevistador no puede leer tu mente: solo puntúa lo que dices y escribes. Dos candidatos que llegan a la misma solución pueden recibir notas opuestas según cómo la hayan comunicado. En 2026, con la IA capaz de resolver casi cualquier ejercicio, **el razonamiento en voz alta es la señal principal** de que entiendes lo que haces.

---

### Pensar en voz alta `Junior`

**Qué es.** Narrar tu razonamiento mientras trabajas: qué estás considerando, qué descartas y por qué, qué vas a escribir a continuación. No es hablar sin parar; es hacer visible lo importante.

**Por qué importa.** Si te quedas callado diez minutos, el entrevistador no puede ayudarte ni darte puntos por el proceso. Además, cuando narras, el entrevistador puede darte pistas a tiempo. En las rondas con IA permitida, narrar por qué aceptas o rechazas lo que propone la herramienta es exactamente lo que evalúan.

**Cómo hacerlo.**
- Antes de escribir: "Voy a probar primero con fuerza bruta, que es O(n²), y luego vemos si un hash map lo baja a O(n)".
- Mientras escribes: frases cortas sobre la intención, no lectura literal del código.
- Si te atascas: di dónde estás atascado. "No sé cómo manejar los duplicados aquí; estoy pensando en dos opciones..."
- Cuando hay silencio necesario: "Dame 30 segundos para pensar esto".

**Lo que te preguntan.**
- "¿Qué estás pensando?" Si te lo preguntan, es que llevas demasiado tiempo callado.

**Dónde estudiarlo.**
- [Tech Interview Handbook: técnicas para la entrevista de código](https://www.techinterviewhandbook.org/coding-interview-techniques/) (gratis): qué decir en cada fase.

---

### Aclarar requisitos antes de resolver `Mid`

**Qué es.** Hacer preguntas al principio para acotar el problema: tamaño y tipo de las entradas, casos límite, qué se optimiza (tiempo, memoria, simplicidad), qué está fuera de alcance. En system design: usuarios, volumen, latencia aceptable, consistencia necesaria.

**Por qué importa.** Los enunciados son ambiguos a propósito. Lanzarte a escribir sin preguntar es una señal junior; resolver bien un problema distinto del que te pedían cuenta como suspenso. En el trabajo real pasa igual: el error más caro es construir lo que no hacía falta. Y con agentes de IA aún más: un agente ejecuta muy bien una especificación mala.

**Lo que te preguntan.**
- "Implementa una caché." Preguntas útiles: ¿qué política de expulsión? ¿tamaño máximo? ¿acceso concurrente? ¿TTL? Escribe las respuestas como comentarios en el editor.
- "Diseña un sistema de notificaciones." ¿Qué canales? ¿cuántos usuarios y mensajes por día? ¿se toleran duplicados? ¿hay prioridades?

**Dónde estudiarlo.**
- [interviewing.io: guía de system design](https://interviewing.io/guides/system-design-interview) (gratis): dedica una parte entera a cómo acotar requisitos.

---

### Hablar de trade-offs `Senior`

**Qué es.** Explicar qué ganas y qué pierdes con cada opción, en lugar de presentar una solución como la única correcta. Ejemplos: memoria contra velocidad, consistencia contra disponibilidad, simplicidad contra flexibilidad, coste de construir contra coste de comprar, tiempo de entrega contra deuda técnica.

**Por qué importa.** Es la señal más clara de nivel senior. Un senior no sabe más respuestas; sabe que toda decisión tiene un coste y lo dice antes de que se lo pregunten. También es lo que te piden en un design doc o en una revisión de arquitectura (ver [08 Trabajo diario](08-trabajo-diario-del-senior.md)).

**Cómo hacerlo.** Fórmula: "Puedo hacer A o B. A es mejor en X pero peor en Y. Dado que [requisito], elijo A. Si [condición cambia], cambiaría a B."

**Lo que te preguntan.**
- "¿Por qué no usaste una base de datos NoSQL?" No defiendas tu elección como dogma; explica qué requisito la justifica y cuándo NoSQL sería mejor.
- "¿Y si el tráfico se multiplica por diez?" Di qué se rompe primero y qué cambiarías, no rediseñes todo.

**Dónde estudiarlo.**
- Capítulo [06 System design](../06-system-design/) de este playbook.
- [Design docs at Google (Malte Ubl)](https://www.industrialempathy.com/posts/design-docs-at-google/) (gratis): un buen design doc es, sobre todo, una lista de trade-offs justificados.

---

### Admitir lo que no sabes `Mid`

**Qué es.** Decir con claridad "no lo sé" o "no estoy seguro" cuando es verdad, y a continuación razonar cómo lo averiguarías o qué supondrías.

**Por qué importa.** Inventarse una respuesta es de las peores señales posibles: en el trabajo, un ingeniero que no reconoce sus límites causa incidentes. En cambio, "no he usado Kafka en producción, pero entiendo que es un log distribuido particionado; si lo necesito para esto, lo que me preocuparía es el orden dentro de cada partición" demuestra honestidad y razonamiento.

**Lo que te preguntan.**
- Una pregunta sobre una tecnología que no conoces. Idea: dilo, conecta con lo que sí conoces y razona desde principios.
- "¿Estás seguro?" A veces lo preguntan aunque tengas razón. Revisa tu razonamiento en voz alta; si sigue siendo correcto, mantenlo con calma.

**Dónde estudiarlo.**
- [Google re:Work: entrevistas estructuradas](https://rework.withgoogle.com/en/guides/hiring-use-structured-interviewing) (gratis): explica cómo diseñan las empresas las preguntas y rúbricas; entenderlo te ayuda a ver qué buscan.

---

### Rúbrica de señales: junior, mid y senior `Senior`

**Qué es.** Lo que distingue cada nivel en una misma entrevista técnica. Basado en las rúbricas habituales (comunicación, resolución de problemas, competencia técnica y testing) y en los ladders del capítulo [02](02-niveles-mid-senior-staff.md).

| Señal | Junior | Mid | Senior |
| --- | --- | --- | --- |
| **Requisitos** | Empieza a escribir enseguida | Pregunta lo básico (entradas, casos límite) | Acota el problema, prioriza qué importa y lo deja escrito |
| **Enfoque** | Una solución, la primera que encuentra | Compara dos enfoques por complejidad | Compara varios por complejidad, mantenibilidad y riesgo; elige con razones |
| **Código** | Funciona con ayuda | Funciona, legible, con pocos fallos | Limpio, con buenos nombres y estructura que otro puede extender |
| **Testing** | Prueba si se lo piden | Prueba el caso típico y algún límite | Diseña los casos antes, prueba límites y errores, encuentra sus propios bugs |
| **Trade-offs** | No los menciona | Los menciona si se le pregunta | Los plantea solo y conecta con el negocio |
| **Ambigüedad** | Se bloquea | Pregunta y avanza | Propone supuestos razonables y sigue |
| **Uso de IA** (si se permite) | Acepta lo generado | Revisa lo generado | Dirige a la IA con un plan, rechaza con argumentos y verifica con tests |
| **Comunicación** | Silencios largos | Narra lo que hace | Narra por qué lo hace y adapta el ritmo al entrevistador |

**Por qué importa.** Te sirve para autoevaluarte en simulacros y para entender un *down-level*. Si haces simulacros, pide al compañero que te puntúe con esta tabla.

**Lo que te preguntan.**
- Nadie te pregunta por la rúbrica, pero cada pregunta del entrevistador busca una de estas señales. "¿Cómo lo probarías?" busca testing; "¿hay otra forma?" busca enfoque y trade-offs.

**Dónde estudiarlo.**
- [Tech Interview Handbook: rúbricas de la entrevista de código](https://www.techinterviewhandbook.org/coding-interview-rubrics/) (gratis): los cuatro ejes con ejemplos de cada puntuación.

---

### Preguntas para hacerle al entrevistador `Mid`

**Qué es.** Los últimos cinco o diez minutos de casi todas las rondas son para tus preguntas. Son una señal más (curiosidad, criterio) y, sobre todo, tu oportunidad de evaluar la empresa.

**Por qué importa.** "No tengo preguntas" transmite desinterés. Preguntas genéricas ("¿qué te gusta de trabajar aquí?") dan poca información. Las buenas preguntas son específicas para cada entrevistador y te ayudan a decidir.

**Preguntas útiles, por interlocutor.**
- **A un ingeniero:** ¿Cómo es el ciclo de un cambio desde el ticket hasta producción? ¿Cuánto tarda una revisión de código? ¿Cómo es la guardia (*on-call*) y cuántas alertas tuviste la última semana? ¿Qué parte del código da más miedo tocar? ¿Cómo usáis los agentes de IA y quién revisa lo que generan?
- **Al hiring manager:** ¿Qué tendría que haber conseguido en seis meses para que pienses que fue una buena contratación? ¿Cuál es el mayor problema del equipo ahora mismo? ¿Cómo se decide la hoja de ruta? ¿Cómo funcionan las promociones y cuándo fue la última del equipo?
- **A alguien senior o staff:** ¿Qué decisión técnica cambiaríais si pudierais? ¿Cómo se toman las decisiones que afectan a varios equipos? ¿Hay design docs o RFCs, y quién los aprueba?
- **Al recruiter:** ¿Qué rondas quedan, qué evalúa cada una y cuáles son presenciales? ¿Se permite IA en alguna? ¿Cuál es el calendario de decisión?

**Lo que te preguntan.**
- "¿Tienes alguna pregunta?" Lleva tres o cuatro preparadas por ronda y adapta según lo que haya salido.

**Dónde estudiarlo.**
- [Tech Interview Handbook: preguntas finales](https://www.techinterviewhandbook.org/final-questions/) (gratis): lista organizada por tema (cultura, técnica, producto).
- [reverse-interview](https://github.com/viraptor/reverse-interview) (gratis): repositorio colaborativo con preguntas para entrevistar a la empresa; elige las que te importen, no las hagas todas.

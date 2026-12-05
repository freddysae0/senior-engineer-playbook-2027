# 03 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió

Cada pocos meses alguien anuncia la muerte de LeetCode. A finales de 2026 los datos dicen otra cosa: la ronda algorítmica sigue en casi todas las grandes, y lo que cambió es lo que se añade alrededor (rondas con IA permitida, más preguntas de seguimiento, vuelta a lo presencial). Este archivo resume lo que se sabe, con fuentes, para que decidas cuánto tiempo invertir.

---

### Las rondas algorítmicas siguen en Big Tech `Junior`

**Qué es.** La entrevista clásica: uno o dos problemas de estructuras de datos y algoritmos en 45-60 minutos, explicando en voz alta, con un entrevistador que valora razonamiento, código y análisis de complejidad. Es el formato de Google, Meta, Amazon, Microsoft y Apple, y de buena parte de las empresas que copian su proceso.

**Por qué importa.** Si apuntas a una empresa grande, necesitas prepararla. En la encuesta de interviewing.io a 67 entrevistadores (52 de FAANG), ninguno de los de FAANG dijo que su empresa hubiera abandonado las preguntas algorítmicas, aunque más de la mitad esperaba que pierdan peso en 2-5 años. The Pragmatic Engineer, con datos de la misma encuesta (septiembre de 2025), llega a la misma conclusión: Big Tech se mueve despacio. LeadDev (mayo de 2026) confirma que la mayoría de empresas mantienen preguntas tipo LeetCode, aunque algunas les dan menos peso. El argumento que se repite: los mandos intermedios quieren comprobar que sabes programar sin IA para poder detectar cuándo la IA se equivoca.

**Lo que te preguntan.**
- Lo mismo de siempre, con un matiz: más variantes de problemas públicos (no el enunciado literal de LeetCode) y más preguntas de seguimiento ("¿y si la entrada no cabe en memoria?", "¿por qué esta estructura?") para comprobar que entiendes lo que escribes.

**Dónde estudiarlo.**
- [interviewing.io: How is AI changing interview processes?](https://interviewing.io/blog/how-is-ai-changing-interview-processes-not-much-and-a-whole-lot): encuesta a entrevistadores de FAANG, empresas medianas y startups; la fuente primaria de muchos titulares. (gratis)
- [The Pragmatic Engineer: How AI is changing tech interviews](https://newsletter.pragmaticengineer.com/p/the-pulse-146): análisis de Gergely Orosz sobre esa encuesta, con detalle por tipo de empresa. (parte del contenido de pago)
- [LeadDev: Think the technical interview is dead? Think again](https://leaddev.com/hiring/think-the-technical-interview-is-dead-think-again): artículo de mayo de 2026 con la visión de coaches y responsables de contratación. (gratis)

---

### La respuesta al "cheating" con IA `Mid`

**Qué es.** Desde 2024 existen herramientas que leen el enunciado en pantalla y dictan la solución durante una entrevista remota. Las empresas han respondido con preguntas personalizadas o variantes, más seguimiento oral, compartir pantalla completa, herramientas de detección y, en algunos casos, vuelta a la entrevista presencial.

**Por qué importa.** Cambia cómo te evalúan: memorizar soluciones vale menos y explicar decisiones vale más. Según la encuesta de interviewing.io, el 81 % de los entrevistadores de FAANG sospechaba de candidatos usando IA y alrededor de un tercio había pillado a alguno; el 58 % había cambiado el tipo de preguntas. Hello Interview describía ya en marzo de 2025 la tendencia de Big Tech: más vigilancia, problemas más difíciles y vuelta a lo presencial. Además del riesgo ético, hacer trampa es mala estrategia: si entras sin saber leer código, el trabajo te descubre en semanas.

**Lo que te preguntan.**
- "Explícame por qué esta línea es necesaria" o "cambia el requisito: ahora los datos llegan en streaming". Si no entiendes tu propia solución, se nota en el primer seguimiento.

**Dónde estudiarlo.**
- [Hello Interview: How tech coding assessments are splintering](https://hellointerview.substack.com/p/how-tech-coding-assessments-are-splintering): cómo divergen Big Tech, empresas medianas y startups. (gratis)

---

### Las rondas con IA permitida (Meta, Google, Canva) `Mid`

**Qué es.** Un formato nuevo en el que el candidato trabaja con un asistente de IA integrado en el entorno de la entrevista, normalmente sobre un proyecto con varios archivos o una base de código existente en lugar de un puzle aislado. Se evalúa cómo descompones el problema, cómo validas lo que genera la IA, si encuentras sus errores y si puedes explicar cada línea que entregas.

**Por qué importa.** Es la tesis de este playbook convertida en entrevista. Los casos documentados:
- **Canva** (junio de 2025) sustituyó su ronda de *Computer Science Fundamentals* por una de *AI-Assisted Coding* para perfiles backend y frontend, con problemas ambiguos de producto. Evalúa si detectas y corriges problemas en el código generado y si la solución cumple estándares de producción. Dice que sigue evaluando fundamentos, ahora dentro del nuevo formato.
- **Meta** empezó a pilotar en octubre de 2025 una ronda de 60 minutos con asistente integrado en CoderPad (varios modelos a elegir) que sustituye a una de las dos rondas de código del *onsite*. No sustituye la ronda algorítmica de cribado. 404 Media adelantó el plan en julio de 2025 a partir de comunicaciones internas.
- **Google** pilota en 2026 un formato de "comprensión de código" con Gemini para perfiles junior y mid en algunos equipos de EE. UU.: leer, depurar y optimizar una base de código existente. Penaliza depender de la IA sin demostrar comprensión propia. Este dato procede de guías de servicios de carreras universitarios que citan un documento interno, no de un anuncio oficial de Google.
- Las startups son las que más han cambiado: en la encuesta de interviewing.io, el 67 % dijo que la IA había cambiado de forma significativa sus entrevistas.
- No todas van en esa dirección: LeadDev cita a Anthropic como ejemplo de empresa que evalúa la capacidad de programar sin asistencia.

**Cómo reconocerlo en el código.** En estas rondas, el código de la IA tendrá los mismos fallos que en el trabajo: casos límite sin cubrir, consultas en bucle, complejidad cuadrática, errores silenciados. Los fundamentos de esta carpeta son exactamente lo que necesitas para encontrarlos.

**Lo que te preguntan.**
- "Antes de aceptar este cambio de la IA, ¿cómo sabes que es correcto?" → Lees el diff, razonas casos límite, escribes o ejecutas tests, compruebas la complejidad.
- "¿Por qué no aceptaste la primera propuesta del asistente?" → Explica el fallo que viste o el trade-off que no te convencía.

**Dónde estudiarlo.**
- [Canva: Yes, You Can Use AI in Our Interviews](https://canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews): el anuncio original, con el razonamiento y qué evalúan. (gratis)
- [interviewing.io: cómo usar la IA en la ronda AI-assisted de Meta](https://interviewing.io/blog/how-to-use-ai-in-meta-s-ai-assisted-coding-interview-with-real-prompts-and-examples): formato, modelos disponibles y ejemplos de prompts. (gratis)
- [404 Media: Meta is going to let job candidates use AI during coding tests](https://www.404media.co/meta-is-going-to-let-job-candidates-use-ai-during-coding-tests/): la noticia de julio de 2025, basada en comunicaciones internas.
- [Northeastern University Careers: Google's AI-Assisted Coding Interview (2026 Guide)](https://careers.northeastern.edu/blog/2026/05/13/googles-ai-assisted-coding-interview-2026-guide/): resumen del piloto de Google y qué evalúa. (gratis)

---

### Cómo preparar en 2026 `Senior`

**Qué es.** Una estrategia de preparación que asume ambos mundos: rondas sin IA (algoritmos clásicos) y rondas con IA (leer, depurar y extender código ajeno).

**Por qué importa.** El tiempo es limitado. Lo razonable, según lo que muestran las fuentes de arriba:
1. **Patrones antes que volumen.** 100-150 problemas bien entendidos por patrón (ver [02 · Algoritmos y patrones](02-algoritmos-y-patrones.md)) rinden más que 500 resueltos de memoria.
2. **Habla mientras resuelves.** Las preguntas de seguimiento son la herramienta anti-trampa principal; entrénalas.
3. **Practica leer código que no escribiste.** Abre un repositorio open source, elige un issue y arréglalo; o pide a la IA una implementación y búscale tres fallos antes de ejecutarla.
4. **Pregunta el formato.** Cada empresa es distinta y los pilotos cambian; el reclutador te dirá si la ronda permite IA y con qué herramienta.
5. **Para senior, el peso se va a diseño de sistemas y comportamiento.** El algoritmo es un filtro; la decisión de nivel se toma en otras rondas.

**Lo que te preguntan.**
- "¿Cómo usas la IA en tu trabajo diario?" → Pregunta cada vez más habitual. Respuesta concreta: para qué la usas, cómo verificas lo que produce y un ejemplo de un error suyo que detectaste.

**Dónde estudiarlo.**
- [Tech Interview Handbook](https://www.techinterviewhandbook.org/): guía de preparación completa, desde algoritmos hasta negociación. (gratis)
- [NeetCode Roadmap](https://neetcode.io/roadmap): la ruta por patrones más usada. (lista gratis)

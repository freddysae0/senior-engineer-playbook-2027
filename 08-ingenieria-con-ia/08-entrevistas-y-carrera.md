# 08 · Entrevistas, habilidades y cuándo no usar IA

Las empresas están cambiando lo que evalúan porque el trabajo ha cambiado. Este archivo cubre cómo son las nuevas entrevistas, qué habilidades suben y bajan de valor, el riesgo real para quien empieza y los casos en los que la mejor decisión es no usar IA.

---

### Rondas de entrevista con IA permitida `Mid`

**Qué es.** Formatos de entrevista técnica en los que el candidato trabaja con un asistente de IA, en vez de prohibirlo. Casos públicos:

- **Canva** (junio de 2025): sustituyó su prueba de fundamentos por una entrevista de "AI-Assisted Coding" para backend y frontend, con problemas más ambiguos y realistas, y espera que el candidato use Copilot, Cursor o Claude.
- **Meta**: según comunicaciones internas publicadas por 404 Media en julio de 2025, iba a permitir un asistente de IA a algunos candidatos. Guías de preparación describen una ronda piloto desde octubre de 2025 de unos 60 minutos, en un entorno tipo CoderPad con chat de IA integrado y varios modelos a elegir, sobre un proyecto de varios archivos, que sustituye a una de las dos rondas de código.
- **Google** (mayo de 2026, según un documento interno del que informó Business Insider): piloto para perfiles junior y mid en algunos equipos de EE. UU., con Gemini como asistente en una ronda de comprensión de código (encontrar bugs y mejorar código existente) y evaluación explícita de "AI fluency": formular instrucciones, validar la salida y depurar.

Otras empresas siguen el camino contrario en partes del proceso: Anthropic, por ejemplo, pide no usar IA en entrevistas en directo salvo que se indique lo contrario.

**Por qué importa.** Ya no basta con prepararte para resolver algoritmos de memoria, ni tampoco para "dejar que la IA lo haga". Lo que se mide es cómo trabajas *con* ella. Ojo: los detalles de Meta y Google proceden en parte de filtraciones y guías de terceros, y ambos son pilotos; confirma el formato con quien te entreviste.

**Lo que te preguntan.**
- Más que una pregunta, es una situación: el entrevistador te ve usar la IA. Piensa en voz alta, explica qué le pides y por qué, lee lo que devuelve antes de aceptarlo, ejecútalo y corrige. Aceptar en bloque sin leer es la forma más rápida de suspender.

**Dónde estudiarlo.**
- [Yes, You Can Use AI in Our Interviews, Canva Engineering](https://canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews) (gratis): el razonamiento del cambio y qué evalúan.
- [Meta is going to let job candidates use AI during coding tests, 404 Media](https://www.404media.co/meta-is-going-to-let-job-candidates-use-ai-during-coding-tests/) (puede requerir suscripción): la noticia original sobre Meta.
- [How to use AI in Meta's AI-assisted coding interview, interviewing.io](https://interviewing.io/blog/how-to-use-ai-in-meta-s-ai-assisted-coding-interview-with-real-prompts-and-examples) (gratis): guía de preparación con ejemplos; fuente secundaria.
- [Google is testing a new rule that could transform job interviews, Entrepreneur](https://www.entrepreneur.com/business-news/google-is-testing-a-new-rule-transform-job-interviews) (gratis): resumen del piloto de Google.

---

### Qué se evalúa ahora `Mid`

**Qué es.** Lo que comparten los formatos anteriores, resumido en cuatro ejes:

1. **Criterio y descomposición.** Aclarar requisitos ambiguos, partir el problema y decidir qué delegar a la IA y qué no.
2. **Verificación.** Leer el código generado, detectar el fallo, probar casos límite, no fiarse de "parece que funciona".
3. **Comunicación.** Explicar tu razonamiento y tus decisiones mientras trabajas.
4. **Responsabilidad.** El código es tuyo aunque lo haya escrito la IA: tienes que poder defender cada línea.

Los fundamentos (estructuras de datos, complejidad, diseño) siguen contando: los necesitas para saber si lo que propone la IA es correcto o eficiente. Las rondas de comprensión de código y de diseño basado en proyectos pasados ganan peso.

**Por qué importa.** Te dice cómo prepararte: practicar con problemas abiertos y bases de código existentes, no solo con ejercicios cerrados; y practicar *revisar* código generado tanto como escribirlo.

**Lo que te preguntan.**
- *"La IA te ha dado una solución que pasa los tests de ejemplo. ¿La entregas?"* No sin entenderla: reviso la complejidad, pruebo casos límite (vacío, duplicados, valores extremos) y explico por qué es correcta.

**Dónde estudiarlo.**
- [Yes, You Can Use AI in Our Interviews, Canva Engineering](https://canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews) (gratis): lista explícita de lo que evalúan.

---

### Política de uso de IA en entrevistas y candidaturas `Junior`

**Qué es.** Cada empresa define qué uso de IA permite en cada fase: escribir el CV o la carta, preparar la entrevista, pruebas para casa y entrevistas en directo. Las políticas varían mucho y cambian rápido. Anthropic, por ejemplo, permite usar Claude para pulir materiales escritos por ti y para prepararte, pero no para escribir las respuestas ni durante entrevistas en directo salvo indicación.

**Por qué importa.** Usar IA donde no está permitido se trata como deshonestidad, y es fácil de detectar cuando el entrevistador profundiza. Usarla bien donde sí lo está es una ventaja. Si la política no está clara, pregunta antes: es una pregunta profesional, no sospechosa.

**Lo que te preguntan.**
- *"¿Has usado IA para preparar esta prueba?"* Responde con honestidad y precisión: qué usaste, para qué y qué hiciste tú.

**Dónde estudiarlo.**
- [How to collaborate with Claude during our hiring process, Anthropic](https://www.anthropic.com/candidate-ai-guidance) (gratis): ejemplo de política detallada por fases.

---

### Habilidades que suben y bajan de valor `Senior`

**Qué es.** Un balance razonado, no una profecía:

| Suben | Bajan |
|---|---|
| Leer y revisar código ajeno con rapidez y profundidad | Teclear código repetitivo y *boilerplate* |
| Especificar: requisitos, criterios de aceptación, casos límite | Memorizar APIs y sintaxis |
| Diseño de sistemas, modelado de datos y trade-offs | Traducir mecánicamente entre lenguajes o frameworks |
| Testing y verificación (incluidas evals) | Escribir tests triviales a mano |
| Depuración y operación en producción | Buscar en foros respuestas a errores comunes |
| Seguridad (modelo de amenazas, revisión) | Migraciones mecánicas a mano |
| Conocimiento del dominio y del negocio | |
| Comunicación escrita (specs, PR, decisiones) | |
| Context engineering y gestión de agentes | |

**Por qué importa.** "Bajan" no significa "sobran": necesitas saber sintaxis para leer y detectar errores; simplemente ya no es lo que te diferencia. La encuesta de Stack Overflow de 2026 refleja la tendencia: solo una minoría usa la IA para operar producción, y el interés en aprender habilidades de IA convive con seguir aprendiendo a programar.

**Lo que te preguntan.**
- *"¿Qué habilidad estás desarrollando para los próximos años?"* Una concreta y defendible (por ejemplo, revisión de seguridad o diseño de evals), con un ejemplo de cómo la estás practicando.

**Dónde estudiarlo.**
- [Vibe engineering, Simon Willison](https://simonwillison.net/2025/Oct/7/vibe-engineering/) (gratis): las habilidades que hacen rendir a un ingeniero con agentes.
- [Stack Overflow Developer Survey 2026](https://survey.stackoverflow.co/2026/) (gratis): datos sobre qué tareas se delegan a la IA y cuáles no.

---

### Riesgos para juniors: atrofia y aprendizaje con IA `Junior`

**Qué es.** El riesgo de que delegar en la IA impida formar las habilidades que luego hacen falta para supervisarla. Dos estudios relevantes:

- **Anthropic (enero de 2026):** ensayo aleatorizado con 52 ingenieros, mayoritariamente junior, aprendiendo una librería de Python que no conocían (Trio). El grupo con IA terminó algo antes, sin diferencia estadísticamente significativa, pero sacó un 50 % en el test posterior frente al 67 % del grupo sin IA; la mayor diferencia estuvo en preguntas de depuración. Los que usaron la IA para entender (preguntar por qué, pedir explicaciones) aprendieron más que los que delegaron por completo. Límites: muestra pequeña, medición inmediata y no a largo plazo, y la relación con el estilo de uso es asociativa.
- **Microsoft Research y Carnegie Mellon (CHI 2025):** encuesta a 319 trabajadores del conocimiento. Más confianza en la IA se asociaba con menos pensamiento crítico, y más confianza en uno mismo, con más. El trabajo crítico se desplaza de producir a verificar e integrar. Límite: es autodeclarado.

**Por qué importa.** Si no sabes depurar, no puedes verificar; y si no puedes verificar, no puedes responder por el código. La paradoja es que la habilidad que más valor gana (supervisar) depende de las que la IA te tienta a no practicar.

**Lo que te preguntan.**
- *"¿Cómo aprendes algo nuevo si la IA te lo da hecho?"* Con reglas: intento primero yo; uso la IA para que me explique y me haga preguntas, no para que me dé la solución; reescribo sin mirar lo que me dio; y cuando algo falla, depuro yo antes de preguntar.

**Cómo mitigarlo.**
- Usa modos de aprendizaje o explicativos de tu herramienta cuando estés aprendiendo, y el modo normal cuando ya dominas la tarea.
- Reserva práctica deliberada sin IA (katas, depuración, leer código de proyectos conocidos).
- Pide explicaciones y contraejemplos, no solo código. Explica tú el código generado antes de aceptarlo.
- Para quien dirige un equipo: revisiones en las que el junior defiende el PR, *pairing* y tareas de depuración guiada.

**Dónde estudiarlo.**
- [How AI assistance impacts the formation of coding skills, Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills) (gratis): resumen del estudio y de los patrones de uso que funcionan.
- [El paper en arXiv](https://arxiv.org/abs/2601.20245) (gratis): metodología completa.
- [The Impact of Generative AI on Critical Thinking, Microsoft Research (PDF)](https://www.microsoft.com/en-us/research/wp-content/uploads/2025/01/lee_2025_ai_critical_thinking_survey.pdf) (gratis): el estudio de CHI 2025.
- [Claude Code: output styles](https://code.claude.com/docs/en/output-styles) (gratis): modos explicativo y de aprendizaje como ejemplo de herramienta pensada para aprender.

---

### Cuándo NO usar IA `Senior`

**Qué es.** Saber reconocer las situaciones en las que la IA resta en vez de sumar:

- **Cuando no podrías verificar el resultado.** Si no entiendes el dominio lo bastante para detectar un error, el agente no te ahorra trabajo: te traslada el riesgo.
- **Cuando estás aprendiendo la habilidad en sí.** El esfuerzo es el aprendizaje (ver el tema anterior).
- **Cuando el contexto no se puede compartir.** Datos personales, secretos, código bajo restricciones legales o contractuales, o herramientas no aprobadas por tu empresa.
- **Cuando la tarea es más rápida a mano.** Un cambio de una línea que ya sabes hacer no necesita un ciclo de prompt, espera y revisión.
- **Cuando la responsabilidad no se puede delegar.** Decisiones de seguridad, criptografía, cálculo de dinero, cumplimiento normativo o incidentes de producción en curso: la IA puede ayudar a investigar, pero cada acción la decides y la ejecutas tú.
- **Cuando hace falta determinismo.** Si una regla debe cumplirse siempre, va en código, un *hook* o la CI, no en una instrucción a un modelo.
- **Cuando el agente da vueltas.** Si tras dos o tres correcciones sigue fallando, para, limpia el contexto y replantea, o hazlo tú.

**Por qué importa.** El criterio para no usar una herramienta es parte de dominarla. En una entrevista o en una revisión, "aquí decidí no usar IA porque..." demuestra más madurez que cualquier truco de prompts.

**Lo que te preguntan.**
- *"¿Hay algo que nunca delegarías a un agente?"* Ejecutar acciones irreversibles en producción sin revisión, decidir sobre seguridad o datos sensibles, y cualquier cambio que no pueda verificar. Lo demás depende del contexto y de la red de seguridad.

**Dónde estudiarlo.**
- [Here's how I use LLMs to help me write code, Simon Willison](https://simonwillison.net/2025/Mar/11/using-llms-for-code/) (gratis): expectativas realistas y límites del uso de LLM para programar.
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) (gratis): "Enforce the rules that can't have exceptions", sobre qué no debe depender de instrucciones al modelo.

# 07 · Construir productos con LLMs

Además de usar agentes para programar, cada vez más productos llevan un LLM dentro: un asistente, un clasificador, una búsqueda semántica, un agente que opera sobre datos del cliente. Aquí está lo que tienes que entender para diseñarlos, revisarlos y operarlos. La regla de fondo: un LLM es una dependencia **no determinista, cara y con latencia alta**, y se diseña alrededor de eso.

---

### Llamadas a la API de un LLM `Junior`

**Qué es.** Una petición HTTP con una lista de mensajes (sistema, usuario, asistente) y parámetros (modelo, máximo de tokens, temperatura), que devuelve texto u otras estructuras y un recuento de tokens de entrada y salida. Se paga por token, y la conversación no tiene memoria: cada llamada envía el historial completo que quieras que el modelo vea.

**Por qué importa.** De ahí salen casi todas las decisiones de diseño: el coste crece con el historial que reenvías, la latencia con los tokens que generas (por eso se usa *streaming* para mostrar la respuesta mientras llega), y la misma entrada puede dar salidas distintas. Hay que tratar errores de límite de tasa, *timeouts* y respuestas truncadas como en cualquier dependencia externa: reintentos con *backoff*, idempotencia y límites de gasto.

**Cómo reconocerlo en el código.** Clientes del SDK del proveedor, prompts de sistema en constantes o plantillas, y (si está bien hecho) registro de tokens usados, coste por petición y manejo explícito de `stop_reason` o `finish_reason`.

**Lo que te preguntan.**
- *"¿Por qué una conversación larga con un chatbot se vuelve más cara y lenta?"* Porque cada turno reenvía todo el historial. Se mitiga resumiendo, recortando o usando caché de prompt.

**Dónde estudiarlo.**
- [Claude API: tool use (introducción)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) (gratis): además de herramientas, muestra la estructura de mensajes y respuestas.
- [AI Engineering, Chip Huyen (O'Reilly, 2025)](https://huyenchip.com/books/) (de pago): el libro de referencia sobre construir aplicaciones con modelos fundacionales.

---

### Tool use / function calling `Mid`

**Qué es.** Le declaras al modelo una lista de herramientas (nombre, descripción y esquema JSON de parámetros). El modelo no las ejecuta: responde pidiendo llamar a una con ciertos argumentos; **tu código** la ejecuta y le devuelve el resultado, y el bucle sigue hasta que el modelo responde al usuario. Es la base de todo agente.

**Por qué importa.** La calidad de las herramientas determina la del agente. Anthropic recomienda herramientas pocas, claramente distintas entre sí, con nombres y descripciones pensados para el modelo, y respuestas eficientes en tokens (devolver lo relevante, no un volcado de 10.000 filas). Y como tu código ejecuta lo que el modelo pide, los argumentos son entrada no confiable: valídalos y aplica los permisos del usuario final, no los de una cuenta de servicio.

**Lo que te preguntan.**
- *"¿Quién ejecuta la función en function calling?"* Tu aplicación. El modelo solo propone la llamada; tú decides si se ejecuta y con qué permisos.

**Dónde estudiarlo.**
- [Claude API: tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) (gratis): el bucle de herramientas con ejemplos.
- [OpenAI: function calling](https://developers.openai.com/api/docs/guides/function-calling) (gratis): el mismo concepto en la API de OpenAI.
- [Writing effective tools for agents, Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents) (gratis): cómo diseñar y evaluar herramientas para que el modelo las use bien.

---

### Structured outputs `Mid`

**Qué es.** Hacer que el modelo devuelva datos que cumplen un esquema JSON concreto, no texto libre que luego hay que parsear. Los proveedores distinguen entre un "modo JSON" (garantiza JSON válido) y *structured outputs* (garantiza que cumple tu esquema).

**Por qué importa.** Convierte al LLM en un componente integrable: extracción de campos, clasificación, rellenar formularios. Elimina una categoría de errores de parseo, pero no la de errores de contenido: el JSON puede ser válido y los datos falsos. Siguen haciendo falta validación de reglas de negocio y manejo de rechazos o respuestas incompletas.

**Lo que te preguntan.**
- *"¿Structured outputs garantiza que la extracción es correcta?"* Garantiza la forma, no el fondo. La corrección se mide con evals.

**Dónde estudiarlo.**
- [OpenAI: structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs) (gratis): diferencia entre modo JSON y adherencia al esquema.
- [Claude API: structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) (gratis): el equivalente en la API de Anthropic.

---

### RAG y embeddings `Mid`

**Qué es.** *Retrieval-Augmented Generation*: antes de llamar al modelo, buscas documentos relevantes y los incluyes en el contexto. La búsqueda suele usar **embeddings** (vectores que representan el significado de un texto; textos parecidos quedan cerca) en una base vectorial, a menudo combinada con búsqueda léxica (BM25) y un paso de *reranking*. El pipeline típico: trocear documentos (*chunking*), generar embeddings, indexar, recuperar los *k* mejores y generar la respuesta citándolos.

**Por qué importa.** Es la forma estándar de que un modelo responda sobre datos privados o recientes sin reentrenarlo. La mayoría de los fallos de un RAG están en la recuperación, no en el modelo: trozos que pierden su contexto, el documento correcto que no aparece entre los *k* primeros, documentos obsoletos. Anthropic mostró que añadir a cada trozo un breve contexto generado antes de indexarlo, combinado con BM25, reduce los fallos de recuperación un 49 %, y un 67 % con *reranking*. También es superficie de ataque: un documento indexado puede contener prompt injection (OWASP *Vector and Embedding Weaknesses*) y hay que respetar los permisos de cada documento al recuperar.

**Cómo reconocerlo en el código.** Llamadas a un modelo de embeddings, una base vectorial (pgvector, Elasticsearch/OpenSearch, servicios gestionados), funciones de *chunking* y un prompt que inserta "contexto recuperado".

**Lo que te preguntan.**
- *"El RAG responde mal. ¿Por dónde empiezas?"* Separar recuperación de generación: medir si el documento correcto está entre los recuperados (*recall@k*) antes de tocar el prompt.
- *"¿RAG o ventana de contexto larga?"* Si el corpus cabe y cambia poco, meterlo entero (con caché) puede ser más simple. Si es grande, cambia o tiene permisos por usuario, RAG.

**Dónde estudiarlo.**
- [Introducing Contextual Retrieval, Anthropic](https://www.anthropic.com/engineering/contextual-retrieval) (gratis): mejora de RAG con datos de recuperación medidos.
- [OpenAI: embeddings](https://developers.openai.com/api/docs/guides/embeddings) (gratis): qué son y casos de uso (búsqueda, clustering, clasificación).

---

### Agentes y patrones de diseño `Senior`

**Qué es.** Anthropic distingue entre **workflows** (el LLM y las herramientas siguen caminos definidos en código) y **agentes** (el LLM decide dinámicamente qué pasos dar y qué herramientas usar). Describe cinco patrones de workflow: *prompt chaining* (pasos encadenados), *routing* (clasificar y derivar), *parallelization* (varias llamadas a la vez, por secciones o por votación), *orchestrator-workers* (un LLM reparte subtareas) y *evaluator-optimizer* (uno genera, otro critica, se itera).

**Por qué importa.** El mensaje principal del texto es de contención: empieza por lo más simple (una llamada bien hecha con recuperación y ejemplos) y añade complejidad solo cuando mejora resultados medidos. Los agentes ganan flexibilidad a cambio de coste, latencia y errores que se acumulan. Muchos "agentes" en producción deberían ser workflows: más predecibles, más baratos y más fáciles de probar.

**Lo que te preguntan.**
- *"Diseña un sistema que responda tickets de soporte con un LLM."* Empieza por un *routing* (tipo de ticket), RAG sobre la base de conocimiento, respuesta con *structured output*, umbral de confianza para derivar a humano, evals sobre tickets históricos y métricas de coste y latencia. Justifica por qué no empiezas con un agente autónomo.

**Dónde estudiarlo.**
- [Building effective agents, Anthropic](https://www.anthropic.com/engineering/building-effective-agents) (gratis): los patrones y cuándo usar cada uno; lectura obligatoria.
- [Agents, Chip Huyen](https://huyenchip.com/2025/01/07/agents.html) (gratis): herramientas, planificación y modos de fallo de los agentes.

---

### Evals y guardrails en producto `Senior`

**Qué es.** **Evals**: conjuntos de casos con criterio de éxito que se ejecutan en cada cambio de prompt, modelo o recuperación (ver también [04-verificar-trabajo-ia.md](04-verificar-trabajo-ia.md)). **Guardrails**: controles alrededor del modelo que filtran o validan entradas y salidas (detección de datos personales, temas prohibidos, validación de esquema, comprobación de que la respuesta se apoya en las fuentes recuperadas).

**Por qué importa.** Sin evals no puedes cambiar de modelo, ajustar un prompt ni demostrar que algo mejoró. El enfoque más eficaz empieza por **leer trazas reales** y clasificar los fallos (análisis de errores) antes de automatizar métricas genéricas. Los guardrails reducen riesgo, pero son también modelos o heurísticas que fallan; no sustituyen a limitar lo que el sistema puede hacer (permisos, *Excessive Agency*).

**Lo que te preguntan.**
- *"¿Cómo sabes que tu cambio de prompt no ha roto nada?"* Suite de regresión con casos reales y fallos pasados, ejecutada en CI, con evaluación automática donde se pueda y LLM-juez calibrado contra humanos donde no.

**Dónde estudiarlo.**
- [AI Evals FAQ, Hamel Husain y Shreya Shankar](https://hamel.dev/blog/posts/evals-faq/) (gratis): análisis de errores, LLM-juez y cuánto invertir en evals.
- [Demystifying evals for AI agents, Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (gratis): evals para sistemas agénticos.
- [Claude API: reducir alucinaciones](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) (gratis): técnicas concretas como citar fuentes y permitir "no lo sé".

---

### Observabilidad, coste y latencia de LLM `Senior`

**Qué es.** Registrar cada llamada al modelo como parte de una traza: prompt (o su versión), herramientas llamadas, tokens de entrada y salida, latencia, coste, modelo y resultado. OpenTelemetry tiene convenciones semánticas específicas para IA generativa. Las palancas de coste y latencia: elegir el modelo más pequeño que pasa las evals, **caché de prompt** (reutilizar el prefijo común entre llamadas), procesamiento por lotes para trabajo no interactivo, *streaming* para la latencia percibida, y límites de gasto por usuario.

**Por qué importa.** Un LLM en producción falla de formas silenciosas: respuestas peores tras un cambio de modelo, un bucle de agente que gasta cientos de dólares, latencias que se disparan con el historial. Sin trazas no puedes depurarlo ni hacer el análisis de errores que alimenta las evals. *Unbounded Consumption* es un riesgo del OWASP Top 10 precisamente por esto.

**Cómo reconocerlo en el código.** *Spans* alrededor de las llamadas al modelo, métricas de tokens y coste, versionado de prompts, `cache_control` o equivalentes, y límites de iteraciones en los bucles de agente.

**Lo que te preguntan.**
- *"La factura del LLM se ha triplicado este mes. ¿Cómo lo investigas?"* Trazas por funcionalidad y usuario, tokens por petición, bucles de agente sin límite, historial reenviado sin recortar, caché que dejó de acertar por un cambio en el prefijo.

**Dónde estudiarlo.**
- [OpenTelemetry: semantic conventions for generative AI](https://opentelemetry.io/docs/specs/semconv/gen-ai/) (gratis): el estándar abierto para instrumentar llamadas a modelos.
- [Claude API: prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) (gratis): cómo funciona la caché de prefijos y su impacto en coste y latencia.
- [Claude API: batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) (gratis): procesamiento asíncrono más barato para trabajo no interactivo.

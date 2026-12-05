# 07 · Diseñar sistemas con LLMs

Desde 2025 es habitual que una entrevista de system design incluya un componente con un modelo de lenguaje: un asistente sobre documentos internos, un clasificador de tickets, un agente. Las piezas son las mismas de este capítulo (colas, cachés, rate limiting, idempotencia), con tres diferencias: cada llamada es lenta (segundos), cara (se paga por token) y no determinista. Aquí va lo mínimo para diseñarlo; el detalle de modelos, evaluación y agentes está en el capítulo [08 · Ingeniería con IA](../08-ingenieria-con-ia/README.md), sobre todo en [Productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md).

---

### RAG: retrieval-augmented generation `Mid`

**Qué es.** En lugar de esperar que el modelo "sepa" algo, recuperas los fragmentos relevantes de tus propios datos y se los pasas en el prompt. El pipeline: trocear documentos (*chunking*), calcular *embeddings*, guardarlos en un índice vectorial, y en cada pregunta buscar los fragmentos más parecidos (a menudo con búsqueda híbrida, vectorial + palabras clave, y un *reranker*) para construir el contexto.

**Por qué importa.** Es la arquitectura por defecto para preguntas sobre datos privados o cambiantes. Decisiones de diseño: tamaño y solapamiento de los fragmentos; dónde vive el índice (pgvector si ya usas Postgres, OpenSearch si ya tienes búsqueda, una base vectorial dedicada a gran escala); cómo se reindexa cuando cambian los documentos (la misma sincronización por eventos o CDC que con cualquier índice de búsqueda); y **permisos**: el usuario solo debe recuperar fragmentos de documentos que puede ver, filtrando en la consulta, no después.

**Cómo reconocerlo en el código.** Llamadas a un modelo de embeddings, tablas con columna `vector`, un paso de *retrieve* antes de la llamada al modelo, prompts con "usa solo el siguiente contexto".

**Lo que te preguntan.**
- *"Diseña un asistente que responde sobre la documentación interna."* Ingesta asíncrona (cola + workers que trocean y calculan embeddings), índice híbrido con filtro por permisos, servicio de consulta que recupera, rerankea y llama al modelo, y registro de preguntas y respuestas para evaluar calidad.

**Dónde estudiarlo.**
- [Anthropic: Contextual retrieval](https://www.anthropic.com/engineering/contextual-retrieval) (gratis): mejora del chunking añadiendo contexto a cada fragmento, con búsqueda híbrida y reranking medidos.
- [pgvector](https://github.com/pgvector/pgvector) (gratis): índices vectoriales (HNSW, IVFFlat) dentro de Postgres.

---

### Colas para inferencia `Mid`

**Qué es.** Tratar las llamadas al modelo como trabajo asíncrono cuando no hace falta respuesta inmediata: el cliente crea un trabajo, una cola lo reparte entre workers que llaman al modelo (propio en GPU o de un proveedor), y el resultado se recoge por polling, webhook o streaming.

**Por qué importa.** La inferencia tiene capacidad escasa: las GPUs propias son caras y los proveedores imponen límites de peticiones y de tokens por minuto. Una cola aplica back-pressure, permite priorizar (interactivo antes que lotes), reintentar con backoff ante `429` y agrupar peticiones. Los proveedores ofrecen APIs de lotes asíncronas con descuento: la Message Batches API de Anthropic, por ejemplo, cuesta un 50 % menos a cambio de no tener respuesta inmediata. Para modelos propios, servidores como vLLM hacen *continuous batching* para aprovechar la GPU.

**Cómo reconocerlo en el código.** Jobs con estado (`queued`, `running`, `done`), workers con límites de concurrencia por proveedor, manejo de `429` con `Retry-After`, timeouts largos y streaming de tokens al cliente.

**Lo que te preguntan.**
- *"Tienes que clasificar 5 millones de tickets antiguos y además atender clasificaciones en tiempo real."* Dos colas: la interactiva con capacidad reservada y la histórica por API de lotes o con baja prioridad, ambas con idempotencia por ticket.

**Dónde estudiarlo.**
- [Anthropic: Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) (gratis): cómo funciona una API de lotes y su descuento.
- [OpenAI: Batch API](https://platform.openai.com/docs/guides/batch) (gratis): la misma idea en otro proveedor.
- [vLLM: documentación](https://docs.vllm.ai/en/latest/) (gratis): servidor de inferencia con continuous batching para modelos propios.

---

### Caché semántica y prompt caching `Senior`

**Qué es.** Dos cachés distintas que se confunden a menudo:
- **Caché semántica**: guardas pares pregunta-respuesta y, si llega una pregunta parecida (por similitud de embeddings por encima de un umbral), devuelves la respuesta guardada sin llamar al modelo.
- **Prompt caching** del proveedor: el proveedor reutiliza el procesamiento de un prefijo del prompt que se repite (instrucciones de sistema, documentos largos). No evita la llamada, pero abarata y acelera los tokens de entrada repetidos; en la API de Anthropic, leer de caché cuesta en torno al 10 % del precio normal de entrada, con una vida por defecto de 5 minutos.

**Por qué importa.** La caché semántica ahorra mucho en preguntas repetitivas (soporte, FAQ), pero tiene un riesgo serio: dos preguntas parecidas pueden necesitar respuestas distintas ("¿cómo cancelo mi pedido?" frente a "¿cómo cancelo mi suscripción?"), y una respuesta personalizada puede filtrarse a otro usuario. Úsala con umbral conservador, por usuario o por contexto cuando haya datos privados, y con TTL. El prompt caching es casi siempre beneficioso: diseña los prompts con la parte fija al principio y la variable al final.

**Cómo reconocerlo en el código.** Una búsqueda vectorial antes de la llamada al modelo con un umbral de similitud; marcas de caché (`cache_control`) en el prompt; métricas de aciertos de caché.

**Lo que te preguntan.**
- *"¿Cómo reduces a la mitad el coste de este asistente sin empeorar respuestas?"* Prompt caching del prefijo fijo, modelo más pequeño para las consultas fáciles, caché semántica para las preguntas frecuentes no personalizadas, y medir calidad antes y después.

**Dónde estudiarlo.**
- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) (gratis): cómo se estructura el prompt para aprovechar la caché y cuánto ahorra.
- [Redis LangCache](https://redis.io/docs/latest/develop/ai/langcache/) (gratis): un servicio de caché semántica, útil para ver qué parámetros hay que decidir.

---

### Costes y límites de un sistema con LLMs `Senior`

**Qué es.** El coste de una llamada es (tokens de entrada × precio) + (tokens de salida × precio), multiplicado por el número de llamadas, que en un agente puede ser decenas por tarea. Los límites son peticiones y tokens por minuto, ventana de contexto y latencia (segundos por respuesta larga).

**Por qué importa.** La estimación back-of-the-envelope cambia de unidad: además de QPS y GB, calculas tokens por día y euros por día. Un asistente con 1 millón de preguntas diarias y 5.000 tokens de contexto por pregunta procesa 5.000 millones de tokens de entrada al día; el modelo elegido puede hacer que eso cueste cientos o decenas de miles de euros. Palancas: elegir el modelo más pequeño que cumpla la calidad (enrutado por dificultad), recortar el contexto (mejor retrieval), prompt caching, lotes para lo no urgente, límites de gasto por usuario o tenant, y timeouts y presupuestos de pasos en agentes para que un bucle no consuma sin fin.

**Cómo reconocerlo en el código.** Registro de tokens por petición y por cliente, selección de modelo según el tipo de tarea, límites de iteraciones en bucles de agentes, alertas de gasto.

**Lo que te preguntan.**
- *"¿Cómo evitas que un usuario o un bug te genere una factura enorme?"* Rate limiting por tokens (no solo por peticiones), presupuestos por tenant, máximo de pasos en agentes y alertas de gasto en tiempo casi real.

**Dónde estudiarlo.**
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (gratis): patrones de agentes y por qué empezar por el flujo más simple, lo que también controla el coste.
- [08 · Productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md): el capítulo del playbook que trata en detalle cómo construir productos sobre modelos.

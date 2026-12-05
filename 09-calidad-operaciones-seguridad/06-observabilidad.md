# 06 · Observabilidad

Responder por un código en producción significa poder contestar "¿qué está pasando y por qué?" sin desplegar nada nuevo. Eso solo es posible si el código emite las señales adecuadas. El agente las añade si se lo pides; decidir cuáles importan es tu trabajo.

---

### Los tres pilares: logs, métricas y trazas `Junior`

**Qué es.**
- **Logs**: registros de eventos individuales con marca de tiempo. **Estructurados** significa en formato clave-valor (normalmente JSON), no frases libres, para poder filtrarlos y agregarlos.
- **Métricas**: valores numéricos agregados en el tiempo (peticiones por segundo, latencia p99, uso de memoria). Baratas de guardar y perfectas para alertas y dashboards.
- **Trazas distribuidas**: el recorrido de una petición a través de varios servicios, compuesto de *spans* (cada operación con su duración) unidos por un *trace ID* que se propaga entre servicios.

**Por qué importa.** Cada señal responde a una pregunta distinta. Las métricas dicen **que** algo va mal (la latencia ha subido). Las trazas dicen **dónde** (el servicio de inventario tarda 2 s en esta llamada). Los logs dicen **qué** pasó exactamente en esa petición. Un log en texto libre (`"Error al procesar pedido de Juan"`) no se puede agregar ni buscar bien, y además filtra datos personales. Correlacionar las tres (el mismo `trace_id` en logs y trazas) es lo que convierte horas de búsqueda en minutos.

**Cómo reconocerlo en el código.** Lo sano: `logger.info("order_created", { order_id, user_id, amount_cents, trace_id })`. Señales de alarma: `console.log` y `print` en código de servidor, logs con datos personales o tokens, `catch (e) {}` que traga el error sin registrarlo, ningún identificador de petición.

**Lo que te preguntan.**
- *¿Qué diferencia hay entre monitorización y observabilidad?* La monitorización vigila preguntas que conoces de antemano (¿está caído?). La observabilidad permite responder preguntas nuevas sobre el sistema a partir de los datos que emite, sin desplegar código nuevo.
- *¿Por qué logs estructurados?* Para poder filtrar, agregar y correlacionar por campos, y para controlar qué datos se registran.

**Dónde estudiarlo.**
- [Signals (OpenTelemetry)](https://opentelemetry.io/docs/concepts/signals/): definición de cada señal (trazas, métricas, logs, *baggage*) en la documentación oficial.
- [The Twelve-Factor App: Logs](https://12factor.net/logs): tratar los logs como flujo de eventos que la aplicación escribe en stdout y la plataforma recoge.
- [Logging Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html): qué registrar, qué no registrar nunca y cómo proteger los logs.
- [Observability Engineering, 2.ª ed. (Majors, Fong-Jones, Miranda, Parker; O'Reilly)](https://www.honeycomb.io/observability-engineering-oreilly-book): el libro de referencia sobre observabilidad moderna, reescrito en 2026 con capítulos sobre IA. Honeycomb, la empresa de los autores, ofrece el ebook gratis (probablemente a cambio de tus datos de contacto).

---

### OpenTelemetry `Mid`

**Qué es.** OpenTelemetry (OTel) es el estándar abierto de la CNCF para instrumentar código y emitir trazas, métricas y logs: APIs y SDKs por lenguaje, instrumentación automática para librerías comunes, un protocolo (OTLP) y un **Collector** que recibe, procesa y reenvía la telemetría a cualquier backend (Grafana, Datadog, Honeycomb, Jaeger, Prometheus...). Define también **convenciones semánticas**: nombres estándar para atributos como `http.request.method` o `db.system`. A finales de 2026, trazas, métricas y logs son señales soportadas; *profiles* sigue en desarrollo.

**Por qué importa.** Antes de OTel, cambiar de proveedor de observabilidad significaba reinstrumentar todo el código. Con OTel instrumentas una vez y eliges (o cambias) el backend en la configuración del Collector. La propagación de contexto (cabecera W3C `traceparent`) es lo que permite que una traza cruce servicios escritos en lenguajes distintos.

**Cómo reconocerlo en el código.** Dependencias `@opentelemetry/*` u `opentelemetry-*`, variables `OTEL_SERVICE_NAME` y `OTEL_EXPORTER_OTLP_ENDPOINT`, un `otel-collector-config.yaml`, cabeceras `traceparent` en las peticiones salientes. Señal de alarma: un servicio que llama a otros sin propagar contexto, lo que rompe las trazas en dos.

**Lo que te preguntan.**
- *¿Cómo se une una traza entre dos servicios?* El servicio que llama añade la cabecera `traceparent` con el trace ID y el span padre; el que recibe la lee y crea sus spans como hijos.

**Dónde estudiarlo.**
- [What is OpenTelemetry?](https://opentelemetry.io/docs/what-is-opentelemetry/): visión general oficial.
- [Context propagation (OpenTelemetry)](https://opentelemetry.io/docs/concepts/context-propagation/): cómo viaja el contexto entre servicios.
- [Semantic Conventions (OpenTelemetry)](https://opentelemetry.io/docs/concepts/semantic-conventions/): los nombres estándar de atributos.
- [Trace Context (W3C)](https://www.w3.org/TR/trace-context/): la especificación de la cabecera `traceparent`.

---

### Métodos RED, USE y las cuatro golden signals `Mid`

**Qué es.** Tres listas cortas para decidir qué medir:
- **Golden signals** (Google SRE): latencia, tráfico, errores y saturación. Para cualquier sistema orientado a usuarios.
- **RED** (Tom Wilkie): *Rate* (peticiones por segundo), *Errors* (peticiones fallidas), *Duration* (distribución de latencia). Para **servicios**.
- **USE** (Brendan Gregg): *Utilization* (cuánto tiempo está ocupado el recurso), *Saturation* (cuánto trabajo espera en cola), *Errors*. Para **recursos**: CPU, memoria, disco, red, pools de conexiones.

**Por qué importa.** Sin un método, los dashboards se llenan de gráficas que nadie mira. RED te dice si tus usuarios sufren; USE te dice qué recurso es el cuello de botella. La latencia se mide con **percentiles** (p50, p95, p99) y no con la media, porque la media esconde la cola lenta, que es justo lo que notan los usuarios. Separa también la latencia de las peticiones correctas de la de las fallidas: un error rápido baja la media y engaña.

**Cómo reconocerlo en el código.** Histogramas (`http_server_request_duration_seconds_bucket`) en lugar de solo una media; contadores de peticiones etiquetados por código de estado; métricas del pool de conexiones a base de datos (en uso, en espera). Señal de alarma: solo métricas de CPU y memoria, ninguna de lo que ve el usuario.

**Lo que te preguntan.**
- *¿Qué métricas pondrías en un servicio nuevo?* RED por endpoint (con percentiles de latencia) y USE de sus recursos críticos, sobre todo los pools y las colas.
- *¿Por qué p99 y no la media?* Porque la media oculta la cola: con un 1% de peticiones de 10 s, la media puede parecer bien mientras cientos de usuarios esperan.

**Dónde estudiarlo.**
- [Monitoring Distributed Systems (Google SRE Book)](https://sre.google/sre-book/monitoring-distributed-systems/): el capítulo de las cuatro golden signals y de qué hace una buena alerta (gratis).
- [The RED Method (Grafana Labs)](https://grafana.com/blog/2018/08/02/the-red-method-how-to-instrument-your-services/): el método explicado por su autor.
- [The USE Method (Brendan Gregg)](https://www.brendangregg.com/usemethod.html): el método original con listas de comprobación por sistema operativo.
- [Histograms and summaries (Prometheus)](https://prometheus.io/docs/practices/histograms/): cómo medir latencias para poder calcular percentiles bien.

---

### Dashboards, alertas útiles y cardinalidad `Senior`

**Qué es.** Un **dashboard** útil responde una pregunta concreta ("¿está sano el checkout?"), empieza por los síntomas de usuario y baja a las causas. Una **alerta** útil despierta a alguien solo si hay impacto real en usuarios (o lo habrá pronto) y requiere acción humana. La **cardinalidad** es el número de combinaciones distintas de valores de etiquetas de una métrica; cada combinación es una serie temporal separada.

**Por qué importa.** Las alertas por causas ("CPU > 80%") generan ruido: la CPU alta sin impacto no es un problema, y el equipo aprende a ignorar alertas (fatiga de alertas). Alerta por **síntomas** ligados a SLOs (tasa de errores, latencia, consumo del *error budget*) y deja las causas para los dashboards. Cada alerta que despierta a alguien debería enlazar a un runbook. La cardinalidad es el error que más dinero cuesta en observabilidad: añadir `user_id` o la URL completa como etiqueta de una métrica en Prometheus puede crear millones de series, tumbar el sistema de métricas o multiplicar la factura. Los identificadores de alta cardinalidad van en logs y trazas, no en etiquetas de métricas.

**Cómo reconocerlo en el código.** `counter.inc({ user_id, path: req.url })` es una bomba de cardinalidad; lo sano es `{ route: "/orders/:id", status_class: "5xx" }`. En reglas de alertas: umbrales sobre CPU sin relación con usuarios, alertas sin `runbook_url`, alertas que se disparan y resuelven solas varias veces al día.

**Lo que te preguntan.**
- *¿Qué hace que una alerta sea buena?* Es urgente, tiene impacto en usuarios, requiere acción humana y dice qué hacer (runbook). Si no cumple eso, es un ticket o una línea de dashboard, no un aviso a las 3 de la mañana.
- *Un compañero añade el ID de usuario como etiqueta de una métrica. ¿Qué le dices?* Que crea una serie temporal por usuario; ese dato va en trazas o logs.

**Dónde estudiarlo.**
- [Alerting (Prometheus)](https://prometheus.io/docs/practices/alerting/): alertar sobre síntomas, no sobre causas, en una página.
- [Metric and label naming (Prometheus)](https://prometheus.io/docs/practices/naming/): incluye la advertencia sobre etiquetas de alta cardinalidad.
- [Instrumentation (Prometheus)](https://prometheus.io/docs/practices/instrumentation/): qué instrumentar en cada tipo de sistema.
- [What are cardinality spikes and why do they matter? (Grafana Labs)](https://grafana.com/blog/2022/02/15/what-are-cardinality-spikes-and-why-do-they-matter/): ejemplos de cómo explota la cardinalidad y cómo controlarla.
- [Alerting on SLOs (Google SRE Workbook)](https://sre.google/workbook/alerting-on-slos/): alertas por ritmo de consumo del *error budget* (*burn rate*), la técnica más recomendada hoy (gratis).

# 04 · Patrones de sistemas distribuidos (nivel arquitectura)

En cuanto un sistema tiene más de un proceso con datos propios, aparecen problemas que no existen en un monolito: no hay transacciones que abarquen varios servicios, la red falla y los servicios cambian a ritmos distintos. Estos patrones son las respuestas estándar. Si un agente te propone partir un servicio, estos son los problemas que tienes que tener resueltos antes de aprobarlo.

Este archivo se queda en el nivel de arquitectura. Los detalles de consistencia, replicación y consenso están en el capítulo de diseño de sistemas.

---

### Saga (orquestación frente a coreografía) `Senior`

**Qué es.** Una forma de mantener la consistencia de datos en una operación de negocio que abarca varios servicios sin una transacción distribuida. La saga es una secuencia de transacciones locales; si un paso falla, se ejecutan **transacciones compensatorias** que deshacen semánticamente los pasos anteriores (reembolsar un cobro, liberar un stock reservado). Hay dos formas de coordinarla:
- **Orquestación:** un orquestador central dice a cada servicio qué hacer y gestiona las compensaciones.
- **Coreografía:** no hay coordinador; cada servicio reacciona a eventos de los demás y emite los suyos.

**Por qué importa.** Es la respuesta habitual a "¿cómo hago una transacción entre microservicios?". La coreografía está más desacoplada pero el flujo se vuelve invisible y difícil de cambiar cuando hay más de tres o cuatro pasos; la orquestación centraliza la lógica, es más fácil de seguir y depurar, pero el orquestador concentra conocimiento. Las compensaciones no son un *rollback*: otros pueden haber visto el estado intermedio (falta de aislamiento), y eso hay que diseñarlo. Los motores de *workflows* duraderos (Temporal, AWS Step Functions, Azure Durable Functions) son la forma habitual de implementar orquestación a finales de 2026.

**Cómo reconocerlo en el código.** Orquestación: clases `OrderSaga` o `CheckoutWorkflow` con pasos y compensaciones explícitas; definiciones de Temporal o Step Functions. Coreografía: cadenas de consumidores (`on PaymentCompleted → reserveStock`), estados intermedios en las entidades (`PENDING_PAYMENT`, `PENDING_STOCK`).

**Lo que te preguntan.**
- *¿Cómo implementas un checkout con pago, stock y envío en tres servicios?* Saga: transacciones locales y compensaciones; orquestada si el flujo es complejo o cambiante.
- *¿Por qué no usar two-phase commit?* Bloquea recursos, reduce disponibilidad, acopla los servicios y muchos *brokers* y bases de datos modernos no lo soportan.

**Dónde estudiarlo.**
- [Pattern: Saga (microservices.io, Chris Richardson)](https://microservices.io/patterns/data/saga.html): las dos variantes con ejemplos y sus problemas. (gratis)
- [Saga distributed transactions pattern (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga): orquestación y coreografía con sus ventajas e inconvenientes. (gratis)

---

### Transactional outbox `Senior`

**Qué es.** Resuelve el problema de la **escritura dual**: guardar un cambio en la base de datos y publicar un evento no se puede hacer de forma atómica, así que uno puede fallar y el otro no. Con *outbox*, el servicio escribe el cambio de negocio **y** el evento en una tabla `outbox` dentro de la misma transacción local. Un proceso aparte (un *poller* o una herramienta de *change data capture* como Debezium) lee esa tabla y publica los eventos en el *broker*.

**Por qué importa.** Sin outbox, tarde o temprano tendrás pedidos guardados cuyo evento nunca salió, o eventos de pedidos que no existen. Garantiza entrega **al menos una vez**, así que los consumidores tienen que ser idempotentes. Su pareja es el *inbox* (o tabla de mensajes procesados) en el consumidor, para descartar duplicados.

**Cómo reconocerlo en el código.** Una tabla `outbox` o `outbox_events` con `aggregate_id`, `type`, `payload`, `published_at`; un *worker* o un conector CDC que la vacía. Señal de que falta: `repository.save(order)` seguido de `broker.publish(event)` sin transacción común.

```python
with db.transaction():
    orders.save(order)
    outbox.add(OrderPlaced(order.id, order.total))  # misma transacción
# Un relay aparte publica las filas pendientes de outbox en el broker.
```

**Lo que te preguntan.**
- *¿Qué pasa si guardas en base de datos y luego falla la publicación del evento?* Inconsistencia. Solución: outbox, más consumidores idempotentes porque el relay puede publicar dos veces.

**Dónde estudiarlo.**
- [Pattern: Transactional outbox (microservices.io)](https://microservices.io/patterns/data/transactional-outbox.html): problema, solución y variantes de relay. (gratis)
- [Transactional outbox pattern (AWS Prescriptive Guidance)](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html): implementación con servicios de AWS. (gratis)

---

### API gateway `Mid`

**Qué es.** Un único punto de entrada para los clientes que enruta peticiones a los servicios internos y concentra preocupaciones transversales: autenticación, *rate limiting*, terminación TLS, agregación de respuestas, transformación de protocolos y observabilidad.

**Por qué importa.** Evita que los clientes conozcan la topología interna y que cada servicio reimplemente autenticación y límites. El riesgo: convertirlo en un lugar donde vive lógica de negocio (un "monolito en el gateway") o en un cuello de botella que todos los equipos necesitan tocar para desplegar.

**Cómo reconocerlo en el código.** Configuración de Kong, Envoy, NGINX, Traefik, AWS API Gateway o recursos de la Gateway API de Kubernetes (`HTTPRoute`); un repo o carpeta `gateway/` con rutas a servicios.

**Lo que te preguntan.**
- *¿Qué pondrías en el gateway y qué no?* Sí: autenticación, límites, enrutado, TLS, métricas. No: reglas de negocio.

**Dónde estudiarlo.**
- [Pattern: API Gateway / Backends for Frontends (microservices.io)](https://microservices.io/patterns/apigateway.html): el gateway y su variante BFF explicados juntos. (gratis)
- [Use API gateways in microservices (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/gateway): funciones típicas del gateway y opciones de implementación. (gratis)

---

### Backend for Frontend (BFF) `Mid`

**Qué es.** En vez de un único backend o gateway genérico para todos los clientes, cada tipo de cliente (web, iOS, Android, socios externos) tiene su propio backend, normalmente mantenido por el mismo equipo que ese cliente. El BFF agrega y adapta datos de los servicios internos a lo que necesita esa interfaz.

**Por qué importa.** Evita una API genérica llena de casos especiales para cada cliente y reduce el número de llamadas desde el dispositivo. Coste: duplicación entre BFFs y más servicios que mantener. Los frameworks *full-stack* (Next.js, Remix, SvelteKit) a menudo actúan como BFF de facto con sus rutas de servidor.

**Cómo reconocerlo en el código.** Servicios llamados `web-bff`, `mobile-bff`, `api-mobile`; capas GraphQL que agregan varios servicios para una aplicación concreta; rutas `app/api/` en un proyecto Next.js que solo llaman a servicios internos.

**Lo que te preguntan.**
- *¿BFF o GraphQL?* No se excluyen: un servidor GraphQL puede ser el BFF. La pregunta es quién posee la capa y si un solo esquema sirve bien a todos los clientes.

**Dónde estudiarlo.**
- [Backends For Frontends (Sam Newman)](https://samnewman.io/patterns/architectural/bff/): el artículo que dio forma al patrón, con sus variantes y riesgos. (gratis)
- [Backends for Frontends pattern (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends): contexto, problemas y cuándo usarlo. (gratis)

---

### Strangler fig `Senior`

**Qué es.** Estrategia para reemplazar un sistema heredado de forma gradual: pones una fachada o un *proxy* delante, construyes la funcionalidad nueva al lado y vas desviando tráfico, funcionalidad por funcionalidad, hasta que el sistema viejo deja de recibir llamadas y se apaga. El nombre viene de la higuera estranguladora, que crece alrededor de un árbol hasta sustituirlo.

**Por qué importa.** Las reescrituras completas ("big bang") fallan con frecuencia: tardan más de lo previsto, el sistema viejo sigue cambiando y el valor llega al final o nunca. El strangler fig entrega valor pronto y reduce riesgo, a cambio de convivir un tiempo con dos sistemas y de necesitar una capa de enrutado. Es también el patrón natural para extraer servicios de un monolito.

**Cómo reconocerlo en el código.** Reglas de enrutado por ruta en un proxy (`/orders/*` al servicio nuevo, todo lo demás al heredado); *feature flags* que desvían tráfico por porcentaje; código del sistema nuevo con una capa anticorrupción hacia el viejo.

**Lo que te preguntan.**
- *Te piden reescribir un monolito de 10 años. ¿Cómo lo planteas?* Strangler fig: identificar costuras, fachada de enrutado, extraer primero lo de más valor o más cambio, medir y apagar lo viejo por partes.

**Dónde estudiarlo.**
- [Strangler Fig Application (Martin Fowler)](https://martinfowler.com/bliki/StranglerFigApplication.html): la metáfora original y cómo aplicarla. (gratis)
- [Strangler Fig pattern (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig): pasos y consideraciones prácticas. (gratis)
- [How to break a Monolith into Microservices (Zhamak Dehghani, en martinfowler.com)](https://martinfowler.com/articles/break-monolith-into-microservices.html): criterios para decidir qué extraer primero. (gratis)

---

### Anti-corruption layer (capa anticorrupción) `Senior`

**Qué es.** Concepto de *Domain-Driven Design* (Eric Evans): una capa de traducción entre tu modelo y el de otro sistema (heredado, de un tercero o de otro *bounded context*), para que los conceptos y defectos del modelo ajeno no contaminen el tuyo.

**Por qué importa.** Sin ella, tu código nuevo acaba usando los nombres raros, los códigos de estado mágicos y las rarezas del sistema viejo, y la migración nunca termina. Es la versión arquitectónica del patrón adapter. Coste: una capa más que mantener y algo de latencia.

**Cómo reconocerlo en el código.** Carpetas `acl/`, `legacy/`, `integration/` o `translators/`; clases que convierten `LegacyCustomerDTO` (con campos como `CUST_STAT_CD`) en tu `Customer` de dominio; clientes de terceros que nunca salen de un módulo concreto.

**Lo que te preguntan.**
- *¿Cómo integras un ERP antiguo sin que su modelo invada tu servicio?* Capa anticorrupción: traduce en el borde y el resto de tu código solo ve tu modelo.

**Dónde estudiarlo.**
- [Anti-corruption Layer pattern (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer): problema, solución y consideraciones. (gratis)
- [Pattern: Anti-corruption layer (microservices.io)](https://microservices.io/patterns/refactoring/anti-corruption-layer.html): uso en la migración de monolito a microservicios. (gratis)

---

### Circuit breaker `Mid`

**Qué es.** Un envoltorio alrededor de las llamadas a un servicio remoto que cuenta fallos. Si superan un umbral, el circuito se **abre** y las llamadas fallan inmediatamente sin intentar la red; tras un tiempo pasa a **semiabierto** y deja pasar alguna llamada de prueba; si funciona, se **cierra** de nuevo. Lo popularizó Michael Nygard en *Release It!*.

**Por qué importa.** Evita fallos en cascada: sin él, un servicio lento consume todos los hilos o conexiones de quienes lo llaman, y la caída se propaga. Se combina con *timeouts*, reintentos con *backoff* y *jitter*, *bulkheads* (aislar recursos) y respuestas de reserva (*fallbacks*). Un senior sabe que los reintentos sin circuit breaker pueden empeorar la caída.

**Cómo reconocerlo en el código.** Librerías como Resilience4j (Java), Polly (.NET), `opossum` (Node), o la configuración del *service mesh* (*outlier detection* en Envoy o Istio). Anotaciones `@CircuitBreaker`; *fallbacks* que devuelven datos en caché.

**Lo que te preguntan.**
- *Un servicio del que dependes va lento. ¿Qué haces?* *Timeouts* agresivos, circuit breaker, *fallback* razonable, reintentos limitados con *backoff* y *jitter*, y alertas.

**Dónde estudiarlo.**
- [CircuitBreaker (Martin Fowler)](https://martinfowler.com/bliki/CircuitBreaker.html): explicación con código y diagrama de estados. (gratis)
- [Circuit Breaker pattern (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker): estados, consideraciones y relación con el patrón de reintentos. (gratis)

---

### Sidecar y service mesh `Senior`

**Qué es.** Un **sidecar** es un proceso auxiliar que se despliega junto a cada instancia de un servicio (en el mismo *pod* de Kubernetes) y le añade capacidades sin tocar su código: proxy de red, TLS, recogida de logs y métricas. Un **service mesh** (Istio, Linkerd) es una red de estos proxies con un plano de control central que gestiona mTLS entre servicios, reintentos, *timeouts*, circuit breaking, enrutado de tráfico (*canary*) y telemetría.

**Por qué importa.** Saca la resiliencia y la seguridad de red del código de cada servicio y la hace uniforme en todos los lenguajes. El coste es complejidad operativa, latencia y recursos extra por cada sidecar. Por eso la tendencia reciente son los modos **sin sidecar**: el *ambient mode* de Istio (estable desde finales de 2024) usa proxies por nodo y proxies de capa 7 opcionales. Un mesh tiene sentido con muchos servicios y requisitos de seguridad fuertes; con cinco servicios suele sobrar.

**Cómo reconocerlo en el código.** Recursos `VirtualService`, `DestinationRule` o `AuthorizationPolicy` (Istio), `ServiceProfile` (Linkerd); anotaciones de inyección de sidecar en los manifiestos; contenedores `istio-proxy` o `linkerd-proxy` en los *pods*.

**Lo que te preguntan.**
- *¿Pondrías la lógica de reintentos en el código o en el mesh?* En el mesh para la política uniforme de red; en el código cuando depende del negocio (qué operación es idempotente, qué *fallback* tiene sentido).

**Dónde estudiarlo.**
- [Sidecar pattern (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/patterns/sidecar): el patrón general, más allá del mesh. (gratis)
- [What is Istio? (documentación oficial)](https://istio.io/latest/docs/overview/what-is-istio/): qué hace un service mesh y los modos con y sin sidecar. (gratis)

---

### Catálogos de patrones para consultar `Mid`

**Qué es.** Colecciones de referencia de patrones de sistemas distribuidos y de nube.

**Por qué importa.** No vas a memorizar todos los patrones. Saber dónde buscar el nombre correcto de un problema ("esto es un *competing consumers*") acelera las revisiones y las conversaciones de diseño.

**Lo que te preguntan.**
- *¿Qué patrones de resiliencia conoces?* Circuit breaker, reintentos con *backoff*, *timeouts*, *bulkhead*, *rate limiting*, *load shedding*, colas para amortiguar picos.

**Dónde estudiarlo.**
- [Cloud design patterns (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/patterns/): catálogo de patrones de nube con problema, solución y cuándo usarlos; la mayoría no depende de Azure. (gratis)
- [Catalog of Patterns of Distributed Systems (Unmesh Joshi, en martinfowler.com)](https://martinfowler.com/articles/patterns-of-distributed-systems/): patrones de bajo nivel (líder y seguidores, *write-ahead log*, quórum) que hay debajo de bases de datos y *brokers*. (gratis)
- [Monolith to Microservices (Sam Newman)](https://samnewman.io/books/monolith-to-microservices/): libro centrado en patrones de migración: strangler fig, *branch by abstraction*, separación de bases de datos. (de pago)

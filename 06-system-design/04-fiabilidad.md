# 04 · Fiabilidad

Los sistemas no fallan por el caso feliz que el agente de IA programó bien; fallan por un timeout que nadie configuró, un reintento que multiplicó la carga o un mensaje duplicado que cobró dos veces. Esta parte del diseño casi nunca aparece en el prompt, así que la tienes que pedir y revisar tú.

---

### SLA, SLO, SLI y los "nueves" `Mid`

**Qué es.** Un **SLI** (*indicator*) es una métrica medida: porcentaje de peticiones correctas, latencia p99. Un **SLO** (*objective*) es el objetivo interno para ese SLI: "99,9 % de peticiones correctas en 30 días". Un **SLA** (*agreement*) es el compromiso contractual con clientes, con penalizaciones; siempre más laxo que el SLO. Lo que sobra entre el 100 % y el SLO es el **error budget**: el margen que puedes "gastar" en despliegues y experimentos.

| Disponibilidad | Caída permitida al año | Al mes (30 días) |
|---|---|---|
| 99 % | ~3,65 días | ~7,2 horas |
| 99,9 % | ~8,8 horas | ~43 minutos |
| 99,95 % | ~4,4 horas | ~22 minutos |
| 99,99 % | ~53 minutos | ~4,3 minutos |
| 99,999 % | ~5,3 minutos | ~26 segundos |

**Por qué importa.** Cada nueve extra cuesta aproximadamente un orden de magnitud más en redundancia, automatización y personas de guardia. Además las dependencias en serie multiplican: si tu servicio depende de tres componentes al 99,9 %, tu techo es ~99,7 %. Un SLO bien elegido decide cuándo frenar despliegues y cuándo invertir en fiabilidad en lugar de funcionalidades.

**Cómo reconocerlo en el código.** Dashboards y alertas basadas en *burn rate* del error budget, definiciones de SLO como código (Sloth, OpenSLO, Prometheus). Señal de alarma: alertas por CPU alta en lugar de por síntomas que nota el usuario.

**Lo que te preguntan.**
- *"¿Qué SLO le pondrías a este sistema?"* Uno que refleje lo que el usuario nota (éxito y latencia de la acción principal) y que sea alcanzable con la arquitectura propuesta; no "cinco nueves" por defecto.

**Dónde estudiarlo.**
- [Google SRE Book: Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) (gratis): el capítulo de referencia sobre SLI, SLO y SLA.
- [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/) (gratis): cómo elegir SLIs, calcular error budgets y alertar sobre ellos.

---

### Redundancia y failover `Mid`

**Qué es.** Redundancia es tener más de una instancia de cada componente para que la caída de una no tumbe el servicio. Failover es el proceso de pasar el tráfico de la instancia caída a la sana, de forma manual o automática. Se mide con **RTO** (cuánto tardas en recuperarte) y **RPO** (cuántos datos puedes perder).

**Por qué importa.** Las opciones van de activo-pasivo (una réplica en espera, más barata, con tiempo de conmutación) a activo-activo (todas sirven tráfico, más caro y complejo con datos). Hay que decidir el dominio de fallo: varias instancias en una zona no te protegen de la caída de la zona; multi-región protege de más, pero obliga a decidir qué pasa con las escrituras. Un failover automático mal hecho es peor que ninguno: *split brain* y oscilaciones.

**Cómo reconocerlo en el código.** Despliegues repartidos por zonas, bases de datos gestionadas en modo multi-AZ, health checks profundos vs superficiales, runbooks de failover. Pregunta clave en una revisión: ¿se ha probado alguna vez el failover?

**Lo que te preguntan.**
- *"¿Qué pasa si cae una zona de disponibilidad entera?"* Capacidad suficiente en las demás (N+1 por zona), base de datos con réplica en otra zona y DNS/balanceador que deja de enviar tráfico.

**Dónde estudiarlo.**
- [AWS Well-Architected: Reliability pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html) (gratis): principios de diseño para redundancia, recuperación y pruebas de fallo.
- [Google Cloud Architecture Framework: Reliability](https://docs.cloud.google.com/architecture/framework/reliability) (gratis): la misma visión desde otro proveedor.

---

### Timeouts, retries, backoff y jitter `Mid`

**Qué es.** Un **timeout** limita cuánto esperas a una dependencia. Un **retry** repite una operación que falló por un error transitorio. **Backoff exponencial** espera cada vez más entre reintentos (100 ms, 200 ms, 400 ms...). **Jitter** añade aleatoriedad a esa espera para que miles de clientes no reintenten en el mismo instante.

**Por qué importa.** Sin timeout, una dependencia lenta agota hilos y conexiones y tira tu servicio. Con reintentos sin control, un fallo pequeño se convierte en una tormenta: si cada una de cinco capas reintenta tres veces, la base de datos recibe hasta 3⁵ = 243 veces la carga. Reglas prácticas: timeouts en *todas* las llamadas de red, ajustados al p99 de la dependencia; reintentar solo errores transitorios y solo operaciones idempotentes; reintentar en una sola capa; limitar con un *retry budget* (por ejemplo, máximo un 10 % de peticiones extra); y siempre con jitter.

**Cómo reconocerlo en el código.** Clientes HTTP sin timeout explícito (muchos tienen infinito por defecto), bucles `for` de reintentos sin espera, reintentos de POST sin clave de idempotencia. Son errores que los agentes de IA cometen con frecuencia.

```python
# Backoff exponencial con "full jitter"
def espera(intento, base=0.1, tope=10.0):
    return random.uniform(0, min(tope, base * 2 ** intento))
```

**Lo que te preguntan.**
- *"¿Por qué jitter?"* Sin él, todos los clientes que fallaron a la vez reintentan a la vez y vuelven a tumbar el servicio en oleadas sincronizadas.

**Dónde estudiarlo.**
- [AWS Builders' Library: Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) (gratis): cómo lo hace Amazon, con la amplificación de reintentos entre capas.
- [AWS Architecture Blog: Exponential backoff and jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) (gratis): simulación que compara variantes de jitter.
- [Marc Brooker: Metastability and distributed systems](https://brooker.co.za/blog/2021/05/24/metastable.html) (gratis): por qué los reintentos pueden dejar un sistema caído aunque la causa original haya desaparecido.

---

### Circuit breaker `Mid`

**Qué es.** Un interruptor entre tu servicio y una dependencia. Si el porcentaje de fallos supera un umbral, se **abre** y las llamadas fallan al instante sin intentar la dependencia. Tras un tiempo pasa a **semiabierto** y deja pasar unas pocas de prueba; si van bien, se **cierra** de nuevo.

**Por qué importa.** Evita gastar hilos y tiempo en una dependencia que ya sabes que está caída, y le da espacio para recuperarse. El diseño importante es qué haces con el circuito abierto: devolver un valor por defecto, servir desde caché o degradar la funcionalidad. Mal calibrado, se abre por ruido y provoca caídas que no existían.

**Cómo reconocerlo en el código.** Librerías como Resilience4j (Java), Polly (.NET), `opossum` (Node), o la configuración de *outlier detection* en un service mesh (Envoy, Istio).

**Lo que te preguntan.**
- *"¿Diferencia entre retry y circuit breaker?"* El retry apuesta a que el fallo es transitorio; el circuit breaker detecta que no lo es y deja de insistir. Se usan juntos.

**Dónde estudiarlo.**
- [Martin Fowler: CircuitBreaker](https://martinfowler.com/bliki/CircuitBreaker.html) (gratis): la explicación de referencia con estados y ejemplo.
- [Microsoft: Circuit Breaker pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) (gratis): consideraciones de diseño y cuándo no usarlo.
- [Resilience4j: CircuitBreaker](https://resilience4j.readme.io/docs/circuitbreaker) (gratis): implementación real con ventanas deslizantes y umbrales configurables.

---

### Bulkhead `Senior`

**Qué es.** Aislar recursos (pools de hilos, conexiones, instancias) por dependencia o por tipo de cliente, como los compartimentos estancos de un barco: si uno se inunda, los demás siguen a flote.

**Por qué importa.** Sin aislamiento, una dependencia lenta consume todo el pool de conexiones y bloquea también las peticiones que no la usan. Variantes: pools separados por dependencia, instancias dedicadas para clientes grandes o tráfico interno, y *shuffle sharding* (asignar a cada cliente un subconjunto aleatorio de nodos, para que un cliente problemático solo afecte a quien comparte exactamente su combinación). Coste: menos aprovechamiento de recursos.

**Cómo reconocerlo en el código.** Varios pools de conexiones o ejecutores con nombres por dependencia, colas separadas por prioridad, despliegues por *cell* o por *tenant*.

**Lo que te preguntan.**
- *"Un cliente enorme está degradando el servicio para el resto. ¿Qué haces?"* Rate limiting por cliente a corto plazo; a medio, bulkhead: aislarlo en su propio pool o celda.

**Dónde estudiarlo.**
- [Microsoft: Bulkhead pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) (gratis): el patrón con ejemplos de aislamiento por consumidor y por servicio.
- [AWS Builders' Library: Workload isolation using shuffle-sharding](https://aws.amazon.com/builders-library/workload-isolation-using-shuffle-sharding/) (gratis): cómo reduce Amazon el radio de impacto de un cliente problemático.

---

### Back-pressure y load shedding `Senior`

**Qué es.** **Back-pressure** es la señal de un componente saturado hacia quien le envía trabajo para que frene: colas acotadas que rechazan, flujo de control en streams, respuestas `429` o `503` con `Retry-After`. **Load shedding** es descartar a propósito parte de la carga (la menos prioritaria) para servir bien el resto.

**Por qué importa.** Un sistema sin límites acepta más trabajo del que puede hacer, las colas crecen, la latencia se dispara y al final no sirve a nadie. Es mejor rechazar rápido un 10 % que responder tarde al 100 %. La pregunta de diseño es qué se descarta primero: tráfico de fondo antes que interactivo, peticiones que ya superaron su plazo antes que nuevas.

**Cómo reconocerlo en el código.** Colas con tamaño máximo, semáforos de concurrencia, límites adaptativos de concurrencia, prioridades por tipo de petición. Señal de alarma: colas en memoria sin límite (`new LinkedBlockingQueue()` sin capacidad, listas que crecen sin fin).

**Lo que te preguntan.**
- *"La cola de procesamiento crece sin parar. ¿Qué haces?"* Escalar consumidores si el cuello está ahí; si no, aplicar back-pressure al productor y descartar o aplazar el trabajo de baja prioridad. Nunca dejar la cola sin límite.

**Dónde estudiarlo.**
- [Google SRE Book: Handling overload](https://sre.google/sre-book/handling-overload/) (gratis): criticidad de peticiones, límites por cliente y cómo rechazar con criterio.
- [AWS Builders' Library: Using load shedding to avoid overload](https://aws.amazon.com/builders-library/using-load-shedding-to-avoid-overload/) (gratis): cómo y cuándo descartar carga en servicios de Amazon.

---

### Thundering herd y cache stampede `Senior`

**Qué es.** Muchos clientes hacen lo mismo a la vez: miles de peticiones recalculan una clave de caché que acaba de expirar, o miles de clientes se reconectan en el mismo segundo tras una caída o un despliegue.

**Por qué importa.** El pico simultáneo tumba el componente que estaba protegido (la base de datos detrás de la caché, el servidor que acaba de volver). Soluciones:
- **Coalescing / single-flight**: solo una petición recalcula; el resto espera su resultado.
- **Lock o lease** sobre la clave mientras se recalcula.
- **Expiración anticipada probabilística** o refresco en segundo plano antes de que caduque.
- **TTL con jitter** para que las claves no caduquen todas a la vez.
- **Reconexiones con backoff y jitter**, y admisión gradual en el servidor.

**Cómo reconocerlo en el código.** TTL fijos e idénticos para muchas claves, clientes que reconectan con un intervalo constante, cron jobs que arrancan todos a las 00:00.

**Lo que te preguntan.**
- *"Se reinicia el clúster de caché. ¿Qué pasa?"* Caché fría: toda la carga va a la base de datos. Mitigación: calentar antes de enviar tráfico, coalescing y limitar la concurrencia hacia la base de datos.

**Dónde estudiarlo.**
- [Scaling Memcache at Facebook (NSDI 2013)](https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala) (gratis): *leases* para evitar stampedes y calentamiento de clústeres fríos.
- [Google SRE Book: Addressing cascading failures](https://sre.google/sre-book/addressing-cascading-failures/) (gratis): cómo un pico se convierte en caída en cascada y cómo cortarla.

---

### Idempotencia `Mid`

**Qué es.** Una operación es idempotente si ejecutarla varias veces deja el mismo resultado que ejecutarla una. GET, PUT y DELETE lo son por definición en HTTP; POST no. Para hacer idempotente una operación que crea algo, el cliente envía una **clave de idempotencia** única y el servidor guarda el resultado asociado a esa clave: si llega repetida, devuelve el resultado guardado sin volver a ejecutar.

**Por qué importa.** Con redes que fallan, reintentos y colas at-least-once, las duplicaciones son seguras. La idempotencia es lo que convierte "puede llegar dos veces" en "no pasa nada si llega dos veces". Imprescindible en pagos, pedidos y cualquier consumidor de colas. Detalles que importan: guardar la clave y el efecto en la misma transacción, caducidad de las claves y qué pasa si llega la misma clave con un cuerpo distinto (error).

**Cómo reconocerlo en el código.** Cabecera `Idempotency-Key`, restricciones `UNIQUE` sobre ids de evento, tablas de mensajes procesados, `INSERT ... ON CONFLICT DO NOTHING`.

**Lo que te preguntan.**
- *"El cliente pulsa 'pagar', hay timeout y vuelve a pulsar. ¿Cómo evitas cobrar dos veces?"* Clave de idempotencia generada en el cliente al iniciar el pago y reutilizada en los reintentos.

**Dónde estudiarlo.**
- [Stripe: Designing robust and predictable APIs with idempotency](https://stripe.com/blog/idempotency) (gratis): el artículo de referencia sobre claves de idempotencia.
- [AWS Builders' Library: Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) (gratis): diseño de APIs idempotentes en Amazon.
- [IETF: borrador de la cabecera Idempotency-Key](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) (gratis): el intento de estandarizar la cabecera.

---

### Rate limiting: token bucket, leaky bucket y sliding window `Mid`

**Qué es.** Limitar cuántas peticiones acepta un cliente en un periodo. Algoritmos:
- **Token bucket**: un cubo se rellena con tokens a ritmo fijo hasta un máximo; cada petición gasta uno. Permite ráfagas hasta el tamaño del cubo. El más usado.
- **Leaky bucket**: las peticiones entran en una cola que se vacía a ritmo constante. Suaviza el tráfico de salida; no permite ráfagas.
- **Fixed window**: contador por ventana (por minuto). Simple, pero permite el doble del límite en el borde entre dos ventanas.
- **Sliding window log**: guarda el timestamp de cada petición. Exacto, pero caro en memoria.
- **Sliding window counter**: combina la ventana actual y la anterior ponderada. Aproximado, barato y con error muy bajo en la práctica.

**Por qué importa.** Protege de abusos, reparte capacidad de forma justa y es la primera línea de load shedding. Decisiones: por qué clave limitas (usuario, API key, IP), dónde (gateway o servicio), si el contador es local (rápido, impreciso con muchos nodos) o centralizado en Redis/Valkey (preciso, añade una llamada de red), y qué haces al superar el límite (`429` con `Retry-After`).

**Cómo reconocerlo en el código.** Scripts Lua en Redis con `INCR` y `EXPIRE`, middleware de rate limiting, cabeceras `X-RateLimit-*` o `RateLimit-*`.

**Lo que te preguntan.**
- *"¿Qué algoritmo eliges para una API pública?"* Token bucket: tolera ráfagas legítimas y es sencillo de implementar de forma atómica.
- *"¿Qué pasa si cae el Redis del rate limiter?"* Decide de antemano: *fail open* (dejar pasar, prioriza disponibilidad) o *fail closed* (bloquear, prioriza protección). Para la mayoría de APIs, fail open con límite local de respaldo.

**Dónde estudiarlo.**
- [Stripe: Scaling your API with rate limiters](https://stripe.com/blog/rate-limiters) (gratis): los cuatro tipos de limitadores que usa Stripe, con token bucket en Redis.
- [Cloudflare: How we built rate limiting capable of scaling to millions of domains](https://blog.cloudflare.com/counting-things-a-lot-of-different-things/) (gratis): el sliding window counter y su error medido en producción.
- [ByteByteGo: Design a rate limiter](https://bytebytego.com/courses/system-design-interview/design-a-rate-limiter) (de pago, con capítulos gratis): los cinco algoritmos comparados.

---

### Degradación elegante `Senior`

**Qué es.** Diseñar el sistema para que, cuando falla una parte, siga ofreciendo la función principal con menos calidad en lugar de caerse entero. Ejemplos: mostrar el catálogo sin recomendaciones personalizadas, servir el feed desde caché aunque tenga minutos, desactivar la búsqueda pero dejar comprar.

**Por qué importa.** Obliga a clasificar dependencias en críticas y opcionales, y a tener un plan para cada opcional caída. Los *feature flags* y *kill switches* permiten apagar funciones caras durante un incidente. Es lo que distingue un sistema que "aguanta" de uno que solo funciona cuando todo va bien.

**Cómo reconocerlo en el código.** Valores por defecto en los fallbacks de los circuit breakers, timeouts cortos en dependencias opcionales, feature flags operativos, páginas que se renderizan aunque falle un widget.

**Lo que te preguntan.**
- *"El servicio de recomendaciones está caído. ¿Qué ve el usuario?"* Una lista genérica (más populares, cacheada) tras un timeout corto, sin error visible.

**Dónde estudiarlo.**
- [Google SRE Book: Addressing cascading failures](https://sre.google/sre-book/addressing-cascading-failures/) (gratis): degradación, load shedding y límites como defensa conjunta.
- [AWS Well-Architected: Reliability pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html) (gratis): incluye prácticas de degradación elegante de dependencias.

# 01 · Domain-Driven Design (DDD)

DDD es la metodología que más vas a oír en entrevistas de backend senior y la que más se malinterpreta. No es un patrón de carpetas: es una forma de decidir **dónde están las fronteras del sistema y qué palabras usa cada parte**. Con agentes de IA escribiendo el código, esto pesa más que antes. Un agente sin un modelo de dominio claro produce código que compila pero mezcla conceptos, y eso es exactamente lo que DDD intenta evitar.

Se divide en dos mitades:

- **DDD estratégico**: cómo partir el problema (dominio, subdominios, bounded contexts, mapas de contexto). Es lo que más valor da y lo que menos se practica.
- **DDD táctico**: cómo modelar dentro de un contexto (entidades, value objects, agregados, eventos, repositorios, servicios).

---

### DDD en una página `Mid`

**Qué es.** Un enfoque de diseño que Eric Evans formalizó en 2003 en *Domain-Driven Design: Tackling Complexity in the Heart of Software* (el "libro azul"). Dice que, en software con lógica de negocio compleja, el código debe reflejar un modelo del dominio construido junto con los expertos del negocio, con un vocabulario compartido y fronteras explícitas.

**Por qué importa.** La mayoría de los sistemas grandes no fallan por la tecnología, sino porque "cliente", "pedido" o "cuenta" significan cosas distintas en cada equipo y el código lo mezcla todo. DDD te da herramientas para separar esos significados. El trade-off: cuesta tiempo de modelado y conversación con negocio. Si el dominio es simple (un CRUD), ese coste no se recupera.

**El flujo.**
1. Habla con los expertos del dominio y explora el negocio (Event Storming es la técnica más usada).
2. Identifica subdominios y clasifícalos: core, supporting, generic.
3. Dibuja bounded contexts y cómo se relacionan (context map).
4. Dentro de cada contexto, fija el lenguaje ubicuo y modela con los patrones tácticos solo donde la complejidad lo justifique.
5. Revisa el modelo cuando el negocio cambie. Es iterativo, no un diseño previo único.

**Cuándo sí y cuándo no.** Sí: dominios con reglas de negocio ricas (banca, seguros, logística, salud), varios equipos tocando el mismo negocio, sistemas que van a vivir años. No: CRUDs, prototipos, scripts de datos, productos que todavía buscan su mercado y cambian de idea cada mes.

**Con agentes de IA.** El lenguaje ubicuo y los bounded contexts son contexto de altísimo valor para un agente: un glosario por contexto en el repo (o en el fichero de instrucciones del agente) reduce que el agente invente nombres o cruce fronteras. El agente escribe bien entidades y repositorios; lo que no sabe hacer es decidir dónde va la frontera. Esa decisión es tuya.

**Cómo reconocerlo en el código.** Módulos o paquetes con nombre de negocio (`billing/`, `shipping/`) en vez de técnico (`services/`, `utils/`). Clases con comportamiento (`order.cancel()`) en vez de solo getters y setters. Cada contexto con su propio modelo de `Customer`, aunque se llame igual.

**Lo que te preguntan.**
- *¿Qué es DDD y cuándo no lo usarías?* Diseño guiado por un modelo del dominio compartido con negocio, con fronteras explícitas. No lo usarías en un CRUD o en un producto sin lógica de negocio estable.
- *¿Qué parte de DDD es más importante?* La estratégica. Puedes tener bounded contexts bien trazados sin un solo agregado "de libro"; al revés no sirve de mucho.

**Dónde estudiarlo.**
- [Domain-Driven Design, Eric Evans (Domain Language)](https://www.domainlanguage.com/ddd/blue-book/): página del libro original en la web del autor. (de pago)
- [DDD Reference, Eric Evans](https://www.domainlanguage.com/ddd/reference/): resumen oficial de todos los patrones, escrito por Evans. (gratis)
- [Domain Driven Design, Martin Fowler](https://martinfowler.com/bliki/DomainDrivenDesign.html): introducción corta y con enlaces a los demás conceptos.
- [Domain-Driven Design Distilled, Vaughn Vernon](https://www.informit.com/store/domain-driven-design-distilled-9780134434421): el libro más corto para empezar, centrado en lo estratégico. (de pago)
- [DDD Starter Modelling Process (DDD Crew)](https://github.com/ddd-crew/ddd-starter-modelling-process): guía práctica paso a paso para arrancar DDD en un proyecto real. (gratis)

---

### Dominio y subdominios: core, supporting y generic `Senior`

**Qué es.** El *dominio* es el área de negocio que el software resuelve. Se divide en *subdominios*: el **core** es lo que diferencia a la empresa (donde se gana dinero frente a la competencia); los **supporting** son necesarios y específicos del negocio pero no diferencian; los **generic** son problemas resueltos para todo el mundo (autenticación, facturación estándar, envío de emails).

**Por qué importa.** Es la decisión de inversión más importante de un sistema: dónde pones a tus mejores ingenieros y dónde compras o usas SaaS. Construir tu propio sistema de login cuando tu negocio es la optimización de rutas es dinero mal gastado. Al revés, externalizar tu core te deja sin ventaja.

**Cuándo sí y cuándo no.** Esta clasificación sirve siempre, incluso si no aplicas nada más de DDD. Es barata y evita errores caros.

**Con agentes de IA.** Un agente produce rápido código para subdominios genéricos, lo que tienta a construir lo que deberías comprar. "Lo puede hacer la IA en una tarde" no cuenta el mantenimiento, la seguridad ni las actualizaciones de los próximos cinco años.

**Cómo reconocerlo en el código.** El core suele tener el modelo más rico, más tests de dominio y más cambios. Los genéricos aparecen como integraciones con terceros (Auth0, Stripe) detrás de una interfaz.

**Lo que te preguntan.**
- *Te piden construir un sistema de reservas para una cadena de clínicas. ¿Qué es core y qué no?* Core: la lógica de agenda y asignación de recursos si es lo que diferencia. Supporting: gestión de historias clínicas propias. Generic: pagos, notificaciones, identidad. Justifica "build vs buy" con esa clasificación.

**Dónde estudiarlo.**
- [Core Domain Charts (DDD Crew)](https://github.com/ddd-crew/core-domain-charts): herramienta visual para clasificar subdominios por complejidad y diferenciación. (gratis)
- [Domain analysis for microservices (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis): ejemplo completo de análisis de dominio aplicado a un caso de drones de reparto. (gratis)

---

### Lenguaje ubicuo `Mid`

**Qué es.** Un vocabulario común entre negocio e ingeniería, usado igual en conversaciones, documentos, tests y código. Si negocio dice "póliza suspendida", el código tiene `Policy.suspend()` y no `updateStatus(3)`. Es *ubicuo dentro de un bounded context*, no en toda la empresa.

**Por qué importa.** Cada traducción entre lo que dice negocio y lo que pone el código es un sitio donde se cuelan bugs. Además, un código con el lenguaje del negocio se puede revisar con alguien de producto.

**Con agentes de IA.** Un glosario en el repo (`docs/glossary.md` o en las instrucciones del agente) es de lo más rentable que puedes darle. Sin él, el agente usará sinónimos genéricos (`item`, `data`, `record`) o mezclará términos de contextos distintos.

**Cómo reconocerlo en el código.** Nombres de clases y métodos que un experto de negocio entendería. Señal de que falta: `Manager`, `Helper`, `Processor`, `data`, estados como enteros mágicos.

**Lo que te preguntan.**
- *¿Por qué no basta con un glosario de empresa?* Porque la misma palabra significa cosas distintas en ventas y en logística. Forzar una definición única crea un modelo gigante que no sirve a nadie; por eso el lenguaje vive dentro de cada bounded context.

**Dónde estudiarlo.**
- [Ubiquitous Language, Martin Fowler](https://martinfowler.com/bliki/UbiquitousLanguage.html): definición breve con el porqué.

---

### Bounded contexts `Senior`

**Qué es.** Una frontera explícita dentro de la cual un modelo y su lenguaje son consistentes. Fuera de ella, la misma palabra puede significar otra cosa. "Producto" en el catálogo tiene fotos y descripciones; en almacén tiene peso y ubicación; son modelos distintos en contextos distintos.

**Por qué importa.** Es la herramienta principal para partir sistemas grandes y repartir trabajo entre equipos. Un bounded context suele ser una buena candidata a módulo, servicio o equipo, aunque no tiene por qué ser un microservicio. El error típico es un único modelo "canónico" de `Customer` que acaba con 80 campos y que nadie puede cambiar sin romper a otro.

**Cuándo sí y cuándo no.** Útil en cuanto hay dos equipos o dos áreas de negocio. En un monolito modular también aplica: cada módulo es un contexto con su API interna.

**Con agentes de IA.** Una frontera física (módulo, paquete, servicio) protege mejor que una convención. Los agentes tienden a importar lo que tengan a mano; reglas de dependencias verificadas en CI (por ejemplo, prohibir que `billing` importe internos de `shipping`) frenan la erosión.

**Cómo reconocerlo en el código.** Módulos con su propio modelo y una API pública pequeña. Traducción explícita en las fronteras (mappers, eventos). Señal de que falta: una tabla `users` que leen y escriben diez servicios.

**Lo que te preguntan.**
- *¿Bounded context es lo mismo que microservicio?* No. Un contexto es una frontera de modelo; un microservicio es una unidad de despliegue. Un contexto puede ser varios servicios o un módulo de un monolito.
- *¿Cómo decides dónde trazar la frontera?* Donde cambia el lenguaje, donde cambian los expertos de negocio, donde cambian las reglas y el ritmo de cambio.

**Dónde estudiarlo.**
- [Bounded Context, Martin Fowler](https://martinfowler.com/bliki/BoundedContext.html): explicación con el ejemplo de "cliente" en ventas y soporte.
- [Bounded Context Canvas (DDD Crew)](https://github.com/ddd-crew/bounded-context-canvas): plantilla para documentar cada contexto (propósito, lenguaje, entradas y salidas). (gratis)

---

### Context mapping `Senior`

**Qué es.** El mapa de cómo se relacionan los bounded contexts y los equipos que los poseen. Los patrones más citados: **Partnership** (dos equipos coordinan), **Shared Kernel** (comparten una parte del modelo), **Customer/Supplier** (uno depende del otro y negocia), **Conformist** (el de abajo acepta el modelo del de arriba tal cual), **Anticorruption Layer** (una capa traduce el modelo externo para que no contamine el tuyo), **Open Host Service** y **Published Language** (API pública y formato estándar), **Separate Ways** (no integrarse).

**Por qué importa.** Las integraciones son donde más duelen los cambios. Saber que tu relación con el sistema legado es "conformista" te dice que cualquier cambio suyo te rompe, y justifica invertir en una anticorruption layer. Es tanto un mapa técnico como político: refleja quién manda sobre qué.

**Con agentes de IA.** Si el agente integra con un sistema externo, pídele explícitamente la capa de traducción. Por defecto tenderá a usar los tipos del proveedor en todo tu código.

**Cómo reconocerlo en el código.** Una ACL se ve como un módulo `adapters/` o `integration/legacy_crm/` que convierte DTOs externos a tu modelo. Señal de que falta: tipos generados de un SDK externo usados en tu lógica de dominio.

**Lo que te preguntan.**
- *Tienes que integrar con un ERP antiguo que no puedes cambiar. ¿Qué haces?* Anticorruption layer: traduces en la frontera y tu modelo no depende del suyo. Si mañana cambias de ERP, solo cambias la capa.

**Dónde estudiarlo.**
- [Context Mapping (DDD Crew)](https://github.com/ddd-crew/context-mapping): todos los patrones con diagramas y una hoja de referencia. (gratis)

---

### Event Storming `Mid`

**Qué es.** Un taller creado por Alberto Brandolini para explorar un dominio con negocio e ingeniería en la misma sala (o pizarra online). Se pegan notas naranjas con **eventos de dominio** en pasado ("Pedido realizado", "Pago rechazado") en una línea temporal, y luego se añaden comandos, actores, políticas, sistemas externos y puntos calientes (dudas, conflictos).

**Por qué importa.** Saca a la luz en horas lo que de otra forma descubres en meses de bugs: reglas que nadie había escrito, departamentos que usan la misma palabra con significados distintos, procesos que nadie entiende de punta a punta. Los grupos de eventos suelen sugerir bounded contexts.

**El flujo.**
1. *Big picture*: todos escriben eventos sin orden; luego se ordenan en el tiempo.
2. Se marcan los puntos calientes y las fronteras naturales.
3. *Process level*: se añaden comandos, actores, políticas ("cuando ocurre X, hacemos Y") y sistemas.
4. *Design level*: se identifican agregados y sus invariantes, ya cerca del código.

**Cuándo sí y cuándo no.** Sí al empezar un sistema, al heredar uno que nadie entiende o al planificar una migración. No para una funcionalidad pequeña y bien conocida.

**Con agentes de IA.** El resultado del taller (lista de eventos, comandos y políticas) es una entrada excelente para un agente: puede generar el esqueleto de eventos, handlers y tests. La sesión con negocio no la puede sustituir.

**Lo que te preguntan.**
- *¿Cómo empezarías a entender un dominio que no conoces?* Un Event Storming de big picture con expertos, para sacar eventos, actores y puntos calientes antes de diseñar nada.

**Dónde estudiarlo.**
- [EventStorming.com](https://www.eventstorming.com/): web oficial de la técnica, con recursos y material de su autor.
- [Introducing EventStorming, Alberto Brandolini (Leanpub)](https://leanpub.com/introducing_eventstorming): el libro del creador. (de pago)

---

### Entidades y value objects `Junior`

**Qué es.** Una **entidad** tiene identidad propia que se mantiene aunque cambien sus atributos (un `Pedido` con id 123 sigue siendo el mismo aunque cambie la dirección). Un **value object** se define solo por sus valores, es inmutable y no tiene identidad (`Dinero(10, EUR)`, `Email`, `RangoDeFechas`); dos con los mismos valores son iguales.

**Por qué importa.** Los value objects eliminan una clase entera de bugs: sumar euros con dólares, emails sin validar, fechas de fin anteriores a las de inicio. Al ser inmutables, son seguros de compartir. El error común es la "obsesión por primitivos": todo es `string` o `number`.

**Con agentes de IA.** Pídele value objects de forma explícita. Por defecto un agente modela `price: number` y `currency: string` por separado. Un tipo `Money` con validación en el constructor lo hace imposible de usar mal, también para el siguiente agente que toque el código.

**Cómo reconocerlo en el código.** Clases pequeñas e inmutables con validación en el constructor e igualdad por valor (`record` en Java/C#, `@dataclass(frozen=True)` en Python, tipos *branded* en TypeScript).

```python
@dataclass(frozen=True)
class Money:
    amount: Decimal
    currency: str

    def __add__(self, other: "Money") -> "Money":
        if self.currency != other.currency:
            raise ValueError("No se suman monedas distintas")
        return Money(self.amount + other.amount, self.currency)
```

**Lo que te preguntan.**
- *¿Diferencia entre entidad y value object?* Identidad frente a valor. Pregunta de control: "si cambio este atributo, ¿sigue siendo la misma cosa?".

**Dónde estudiarlo.**
- [Value Object, Martin Fowler](https://martinfowler.com/bliki/ValueObject.html): definición y la trampa del aliasing con objetos mutables.

---

### Agregados e invariantes `Senior`

**Qué es.** Un **agregado** es un grupo de entidades y value objects que se tratan como una unidad de consistencia, con una **raíz** por la que pasa todo acceso. Una **invariante** es una regla que debe cumplirse siempre (por ejemplo, "un pedido confirmado no puede tener líneas con cantidad cero" o "el total de líneas no supera el límite de crédito"). El agregado garantiza sus invariantes dentro de una transacción.

**Por qué importa.** Es la decisión táctica más difícil y la que más impacta en rendimiento y concurrencia. Agregados grandes provocan bloqueos y conflictos; agregados demasiado pequeños dejan invariantes sin proteger. Las reglas prácticas de Vaughn Vernon: agregados pequeños, referencias a otros agregados solo por id, una transacción modifica un solo agregado y la consistencia entre agregados es eventual (vía eventos).

**Con agentes de IA.** Aquí los agentes fallan a menudo: exponen colecciones internas con setters públicos o modifican varios agregados en una misma transacción. Al revisar, busca si alguien puede romper la invariante sin pasar por la raíz.

**Cómo reconocerlo en el código.** La raíz expone métodos de negocio (`order.addLine(...)`) y no colecciones mutables. Un repositorio por agregado, no por tabla. Señal de que falta: código de servicio que hace `order.lines.push(...)` y luego valida "a mano".

**Lo que te preguntan.**
- *¿Cómo decides el tamaño de un agregado?* Por las invariantes que deben cumplirse de forma inmediata (transaccional). Lo que puede ser consistente unos segundos después va en otro agregado y se sincroniza con eventos.
- *¿Por qué referenciar otros agregados solo por id?* Para no cargar grafos enormes, evitar transacciones que tocan varios agregados y mantener las fronteras claras.

**Dónde estudiarlo.**
- [DDD Aggregate, Martin Fowler](https://martinfowler.com/bliki/DDD_Aggregate.html): definición clara y relación con transacciones.
- [Implementing Domain-Driven Design, Vaughn Vernon](https://www.informit.com/store/implementing-domain-driven-design-9780321834577): el libro "rojo", con los capítulos de referencia sobre diseño de agregados. (de pago)

---

### Domain events `Mid`

**Qué es.** Un hecho de negocio que ya ocurrió y que interesa a alguien, nombrado en pasado: `PedidoConfirmado`, `PagoRechazado`. Lo emite un agregado cuando cambia su estado. Otros agregados o contextos reaccionan a él.

**Por qué importa.** Es la forma de mantener consistencia entre agregados y entre contextos sin acoplarlos: facturación escucha `PedidoConfirmado` en lugar de que pedidos llame a facturación. Abre la puerta a arquitecturas orientadas a eventos y a Event Sourcing, con su coste: consistencia eventual, depuración más difícil y versionado de eventos.

**Con agentes de IA.** Los eventos son contratos. Un agente puede renombrar un campo de un evento "por limpieza" y romper a consumidores que no ve. Trátalos como una API pública, con esquema versionado.

**Cómo reconocerlo en el código.** Clases inmutables con nombre en pasado, un *outbox* o publicador de eventos, handlers suscritos. Distingue eventos de dominio (dentro del contexto) de eventos de integración (publicados a otros contextos, con contrato estable).

**Lo que te preguntan.**
- *¿Qué es el patrón outbox y por qué hace falta?* Guardas el evento en la misma transacción que el cambio de estado, en una tabla, y un proceso aparte lo publica. Evita el problema de "guardé en la base de datos pero falló la publicación" (o al revés).

**Dónde estudiarlo.**
- [Event Sourcing, Martin Fowler](https://martinfowler.com/eaaDev/EventSourcing.html): el paso siguiente a los domain events y cuándo merece la pena.

---

### Repositorios `Mid`

**Qué es.** Una abstracción que da la ilusión de una colección de agregados en memoria: `orders.get(id)`, `orders.save(order)`. Oculta la base de datos al modelo de dominio. Hay un repositorio por agregado raíz, no uno por tabla.

**Por qué importa.** Permite testear el dominio sin base de datos y mantener las reglas de negocio libres de SQL. El coste: otra capa más. En aplicaciones simples, un ORM usado directamente es suficiente, y un repositorio genérico `Repository<T>` con 30 métodos no aporta nada.

**Con agentes de IA.** Los agentes tienden a generar repositorios genéricos con todos los métodos posibles. Pide solo los que el dominio necesita, con nombres de negocio (`findOverdueInvoices()`), no `findByStatusAndDateLessThan()`.

**Cómo reconocerlo en el código.** Una interfaz en la capa de dominio (`OrderRepository`) y su implementación en infraestructura (`PostgresOrderRepository`).

**Lo que te preguntan.**
- *¿Repositorio y DAO son lo mismo?* No exactamente. El DAO se orienta a tablas y operaciones de datos; el repositorio, a agregados del dominio y a su ciclo de vida.

**Dónde estudiarlo.**
- [DDD Reference, Eric Evans](https://www.domainlanguage.com/ddd/reference/): la definición canónica de Repository junto al resto de patrones. (gratis)

---

### Domain services y application services `Mid`

**Qué es.** Un **domain service** contiene lógica de negocio que no pertenece de forma natural a una sola entidad (por ejemplo, calcular el precio de un envío usando reglas de tarifas y la ruta). Un **application service** orquesta un caso de uso: carga agregados del repositorio, llama al dominio, guarda, publica eventos y gestiona la transacción. No contiene reglas de negocio.

**Por qué importa.** Confundirlos es la causa del **modelo anémico**: entidades que son bolsas de datos y servicios gigantes con toda la lógica. Funciona al principio y se vuelve inmantenible.

**Con agentes de IA.** El agente pone la lógica donde le resulta más fácil, normalmente en el servicio de aplicación o en el controlador. En la revisión, pregunta: "si negocio cambia esta regla, ¿cuántos ficheros toco?".

**Cómo reconocerlo en el código.**

```ts
// Application service: orquesta, no decide
async function confirmOrder(cmd: ConfirmOrder) {
  const order = await orders.get(cmd.orderId);
  order.confirm(clock.now());          // la regla vive en el agregado
  await orders.save(order);
  await events.publish(order.pullEvents());
}
```

Si dentro de `confirmOrder` ves `if (order.status === ...)` con reglas de negocio, la lógica se ha escapado del dominio.

**Lo que te preguntan.**
- *¿Qué es un modelo anémico y por qué es un problema?* Entidades sin comportamiento; la lógica vive en servicios. Pierdes encapsulación y las invariantes se validan (o no) en muchos sitios.

**Dónde estudiarlo.**
- [Anemic Domain Model, Martin Fowler](https://martinfowler.com/bliki/AnemicDomainModel.html): el antipatrón explicado por quien le puso nombre.
- [Domain Modeling Made Functional, Scott Wlaschin](https://pragprog.com/titles/swdddf/domain-modeling-made-functional/): DDD táctico con tipos y funciones en vez de clases; muy útil para ver los patrones sin la carga de la OOP. (de pago)

---

### Cuándo DDD es excesivo `Senior`

**Qué es.** El criterio para no aplicar DDD (o aplicar solo la parte estratégica). DDD táctico completo tiene un coste alto de capas, abstracciones y conversaciones, y solo se recupera cuando la complejidad del dominio es real.

**Por qué importa.** Un senior se distingue tanto por saber aplicar DDD como por saber no aplicarlo. Ver un CRUD de cuatro tablas con agregados, repositorios, domain services, eventos y CQRS es una señal de ingeniería por currículum.

**Señales de que es excesivo.**
- La lógica es "guardar y mostrar" con validaciones simples.
- No hay expertos de dominio disponibles, o el negocio aún no sabe qué quiere.
- Equipo pequeño, un solo contexto, vida corta del producto.
- Los "domain services" solo llaman al repositorio.

**Lo que suele funcionar.** Lenguaje ubicuo y bounded contexts casi siempre (son baratos). Patrones tácticos solo en el subdominio core. En los genéricos y supporting, código simple, ORM directo o un SaaS.

**Con agentes de IA.** Los agentes generan capas "por si acaso" con facilidad, porque el código cuesta poco de escribir. Pero sigue costando leerlo, revisarlo y mantenerlo. Que el agente lo escriba gratis no significa que sea gratis.

**Lo que te preguntan.**
- *¿Usarías DDD en este proyecto?* Respuesta senior: depende del subdominio. Explica qué parte aplicarías (estratégica sí, táctica solo en el core) y por qué.

**Dónde estudiarlo.**
- [CQRS, Martin Fowler](https://martinfowler.com/bliki/CQRS.html): ejemplo de patrón asociado a DDD con una advertencia clara de que la mayoría de sistemas no lo necesitan.
- [Core Domain Charts (DDD Crew)](https://github.com/ddd-crew/core-domain-charts): para decidir en qué subdominios merece la pena el esfuerzo de modelado y en cuáles no. (gratis)

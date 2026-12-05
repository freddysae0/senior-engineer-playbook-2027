# 03 · Estilos de arquitectura

Un estilo de arquitectura es una forma reconocible de organizar un sistema: qué partes hay, cómo se comunican y qué reglas de dependencia siguen. Ninguno es mejor en abstracto. Cada uno optimiza unos atributos de calidad (velocidad de cambio, escalabilidad, simplicidad operativa) a costa de otros.

Para cada estilo verás qué es, cómo reconocerlo por la estructura de carpetas, cuándo sí y cuándo no. Las estructuras son **típicas**, no obligatorias: un repo puede llamarse "hexagonal" y no serlo, o serlo sin nombrarlo. Lo que manda es la dirección de los imports.

Hay dos ejes que conviene separar al leer:
- **Organización interna del código** (capas, hexagonal, clean, onion, vertical slice, plugins): cómo se estructura un desplegable por dentro.
- **Topología de despliegue y comunicación** (monolito modular, microservicios, serverless, event-driven, actores, micro-frontends): cuántas piezas se despliegan y cómo hablan.

Un sistema real combina varios: microservicios, cada uno con arquitectura hexagonal, comunicados por eventos.

---

### Arquitectura en capas y MVC `Junior`

**Qué es.** El código se divide en capas horizontales con responsabilidades distintas, típicamente presentación, negocio (servicios) y datos (persistencia). Cada capa solo llama a la de abajo. **MVC** (Modelo-Vista-Controlador) es su versión para aplicaciones con interfaz: el controlador recibe la petición, el modelo tiene datos y reglas, la vista presenta.

**Por qué importa.** Es el estilo por defecto de la mayoría de frameworks (Rails, Django, Spring, Laravel, ASP.NET MVC) y lo que vas a encontrar en la mayoría de repos. Es fácil de entender y de arrancar. Su debilidad: la capa de datos queda en el fondo y todo depende de ella, así que el modelo de negocio acaba moldeado por el esquema de la base de datos. Y como se organiza por tipo técnico, una funcionalidad queda repartida en todas las capas.

**Cómo reconocerlo en el código.**
```
src/
  controllers/   UserController, OrderController
  services/      UserService, OrderService
  repositories/  UserRepository, OrderRepository
  models/        User, Order
  views/ o templates/
```
La flecha va siempre hacia abajo: controlador → servicio → repositorio → base de datos.

**Cuándo sí.** CRUDs, aplicaciones pequeñas o medianas, equipos pequeños, cuando el framework ya lo trae.
**Cuándo no.** Dominio con reglas complejas, muchos equipos sobre el mismo código o necesidad de cambiar la infraestructura sin tocar el negocio.

**Lo que te preguntan.**
- *¿Qué problema tiene la arquitectura en capas?* El negocio depende de la persistencia, los cambios funcionales atraviesan todas las capas y tiende a degenerar en "capa de servicios anémica" que solo pasa datos.

**Dónde estudiarlo.**
- [GUI Architectures (Martin Fowler)](https://martinfowler.com/eaaDev/uiArchs.html): historia y variantes de MVC, MVP y otras, y por qué "MVC" significa cosas distintas según quién lo diga. (gratis)
- [N-tier architecture style (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier): capas lógicas y físicas, cuándo usarlas y buenas prácticas. (gratis)

---

### Hexagonal (ports & adapters) `Mid`

**Qué es.** Propuesta por Alistair Cockburn: la aplicación (dominio y casos de uso) está en el centro y no conoce ninguna tecnología. Se comunica con el exterior a través de **puertos** (interfaces que define la propia aplicación) y **adaptadores** (implementaciones concretas: un controlador HTTP, un consumidor de colas, un repositorio SQL, un cliente de Stripe). Hay adaptadores de entrada (*driving*: quien llama a la app) y de salida (*driven*: lo que la app llama).

**Por qué importa.** Permite testear toda la lógica sin infraestructura y cambiar tecnología tocando solo un adaptador. El dibujo del hexágono no significa seis lados: solo representa que no hay "arriba" ni "abajo", sino dentro y fuera. El coste: más interfaces y más archivos, que solo compensan si el dominio tiene lógica de verdad.

**Cómo reconocerlo en el código.**
```
src/
  domain/          entidades y reglas, sin imports de frameworks
  application/
    ports/in/      CreateOrderUseCase (interfaz)
    ports/out/     OrderRepository, PaymentGateway (interfaces)
    services/      implementan los casos de uso
  adapters/
    in/web/        OrderController
    in/messaging/  OrderEventsConsumer
    out/persistence/  JpaOrderRepository
    out/payments/     StripePaymentGateway
```
Prueba de fuego: `domain/` y `application/` no importan nada de `adapters/` ni del framework.

**Cuándo sí.** Dominio con reglas complejas, varias formas de entrada (API, colas, CLI), necesidad de cambiar proveedores o de tests rápidos del núcleo.
**Cuándo no.** CRUD fino sobre una base de datos, prototipos, scripts.

**Lo que te preguntan.**
- *¿Qué es un puerto y qué es un adaptador?* Puerto: interfaz definida por la aplicación en sus propios términos. Adaptador: traducción entre esa interfaz y una tecnología concreta.
- *¿Quién define la interfaz del repositorio?* La aplicación (puerto de salida); la infraestructura la implementa.

**Dónde estudiarlo.**
- [Hexagonal Architecture (Alistair Cockburn)](https://alistair.cockburn.us/hexagonal-architecture/): el artículo original del autor del patrón. (gratis)
- [Badri on Hexagonal Rails (martinfowler.com)](https://martinfowler.com/articles/badri-hexagonal/): aplicación práctica en una aplicación Rails. (gratis)

---

### Clean Architecture `Mid`

**Qué es.** Propuesta por Robert C. Martin (2012, libro en 2017). Organiza el código en círculos concéntricos: **entidades** (reglas de negocio de la empresa), **casos de uso** (reglas de la aplicación), **adaptadores de interfaz** (controladores, presentadores, *gateways*) y **frameworks y drivers** (web, base de datos, UI). La **regla de dependencia**: el código fuente solo puede depender hacia dentro.

**Por qué importa.** Es una síntesis de hexagonal, onion y otras con el mismo objetivo: un núcleo independiente de frameworks, UI y base de datos. Se pone de moda con frecuencia en plantillas de proyecto, y por eso a menudo se aplica de forma ceremonial: cuatro capas y mapeos de DTO para un CRUD de tres tablas. Saber cuándo es excesiva es tan importante como saber aplicarla.

**Cómo reconocerlo en el código.**
```
src/
  domain/ o entities/
  application/ o usecases/     CreateOrder, CancelOrder (un archivo por caso de uso)
  interface-adapters/ o presentation/   controllers, presenters, DTOs
  infrastructure/ o frameworks/          db, http, config
```
Muchos objetos de entrada y salida por caso de uso (`CreateOrderRequest`, `CreateOrderResponse`) y mapeadores entre capas.

**Cuándo sí.** Aplicaciones de vida larga con lógica de negocio rica, varios frontends o canales.
**Cuándo no.** Servicios pequeños, CRUDs, equipos que no van a mantener la disciplina (se degrada en capas con más ceremonia).

**Lo que te preguntan.**
- *Diferencia entre clean, hexagonal y onion.* Comparten la idea central (dependencias hacia el dominio, infraestructura en el borde). Cambia el vocabulario y cuántas capas internas nombra cada uno.

**Dónde estudiarlo.**
- [The Clean Architecture (Robert C. Martin)](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html): el artículo original con el diagrama de círculos. (gratis)
- [Clean Architecture (Robert C. Martin, InformIT)](https://www.informit.com/store/clean-architecture-a-craftsmans-guide-to-software-structure-9780134494166): el libro, con principios de componentes (cohesión y acoplamiento a nivel de paquete). (de pago)

---

### Onion Architecture `Mid`

**Qué es.** Propuesta por Jeffrey Palermo en 2008. Capas concéntricas: **modelo de dominio** en el centro, **servicios de dominio** alrededor, **servicios de aplicación** después y en el anillo exterior la infraestructura, la UI y los tests. Todas las dependencias apuntan hacia el centro.

**Por qué importa.** Popular en el ecosistema .NET. Es casi equivalente a clean architecture; la conocerás por nombre en repos y entrevistas. La diferencia práctica con hexagonal: onion nombra explícitamente las capas internas, hexagonal solo distingue dentro y fuera.

**Cómo reconocerlo en el código.** Soluciones .NET con proyectos separados: `MyApp.Domain`, `MyApp.Domain.Services`, `MyApp.Application`, `MyApp.Infrastructure`, `MyApp.Api`. Las referencias entre proyectos solo van hacia `Domain`.

**Cuándo sí / cuándo no.** Igual que clean architecture.

**Lo que te preguntan.**
- *¿Por qué el núcleo no conoce la base de datos?* Para que las reglas de negocio se puedan probar y evolucionar sin depender de la tecnología de persistencia.

**Dónde estudiarlo.**
- [The Onion Architecture: part 1 (Jeffrey Palermo)](https://jeffreypalermo.com/2008/07/the-onion-architecture-part-1/): el artículo original. (gratis)

---

### Vertical Slice Architecture `Mid`

**Qué es.** Popularizada por Jimmy Bogard. En vez de capas horizontales, el código se organiza por **funcionalidad** (*feature*): cada "rebanada" contiene todo lo necesario para un caso de uso (endpoint, validación, lógica, acceso a datos). Se minimiza lo compartido entre rebanadas y se acepta algo de duplicación.

**Por qué importa.** Añadir o cambiar una funcionalidad toca una sola carpeta, lo que mejora la cohesión y reduce el miedo a romper otras cosas. Cada rebanada puede usar la complejidad que necesite: una consulta SQL directa para un listado, un modelo de dominio rico para una operación compleja. Riesgo: sin cuidado, la lógica de negocio común se duplica de forma inconsistente.

**Cómo reconocerlo en el código.**
```
src/features/
  orders/
    create-order/   CreateOrderEndpoint, CreateOrderHandler, CreateOrderValidator
    cancel-order/
    list-orders/
  users/
    register/
```
Suele ir con un mediador (MediatR en .NET) o con un manejador por comando o consulta.

**Cuándo sí.** APIs con muchos casos de uso independientes, equipos que añaden funcionalidades constantemente, cuando las capas generan demasiada ceremonia.
**Cuándo no.** Cuando hay un modelo de dominio rico y muy compartido entre casos de uso (ahí conviene un núcleo de dominio común).

**Lo que te preguntan.**
- *¿Cómo evitas la duplicación entre slices?* Extraes al dominio solo lo que de verdad es una regla de negocio compartida; el resto se acepta duplicado.

**Dónde estudiarlo.**
- [Vertical Slice Architecture (Jimmy Bogard)](https://www.jimmybogard.com/vertical-slice-architecture/): el artículo que popularizó el término. (gratis)

---

### Monolito modular `Mid`

**Qué es.** Una sola aplicación desplegable dividida internamente en **módulos con límites explícitos**, normalmente alineados con subdominios de negocio. Cada módulo tiene una API pública pequeña y sus datos propios (esquema o tablas que solo él toca), y los demás no pueden acceder a sus internos.

**Por qué importa.** Para la mayoría de equipos es el punto de partida recomendado a finales de 2026: te da casi toda la ventaja organizativa de los microservicios (límites claros, propiedad por equipo) sin el coste de un sistema distribuido (red, consistencia eventual, observabilidad distribuida). Si un módulo necesita escalar o desplegarse aparte, extraerlo es mucho más fácil porque los límites ya existen. Shopify es el caso de estudio más citado. Los límites solo se mantienen si una herramienta los hace cumplir.

**Cómo reconocerlo en el código.**
```
modules/ (o packages/, components/, bounded-contexts/)
  billing/
    api/        lo único importable desde fuera
    internal/   dominio, persistencia, todo privado
  catalog/
  shipping/
```
Señales de que es de verdad: reglas de dependencia comprobadas en CI (Spring Modulith, ArchUnit, *dependency-cruiser*, *import-linter*, Packwerk en Rails), un esquema de base de datos por módulo, comunicación entre módulos por API pública o eventos internos.

**Cuándo sí.** Casi siempre como primer paso: producto nuevo, equipos de hasta unas decenas de personas, dominio aún en descubrimiento.
**Cuándo no.** Cuando partes del sistema tienen necesidades de escalado, disponibilidad o tecnología radicalmente distintas, o cuando muchos equipos necesitan desplegar de forma totalmente independiente.

**Lo que te preguntan.**
- *¿Monolito modular o microservicios para un producto nuevo?* Monolito modular, con límites hechos cumplir por herramientas, y extracción de servicios cuando haya una razón medible.
- *¿Cómo evitas que el monolito modular se convierta en una bola de barro?* Tests de arquitectura en CI, datos por módulo y APIs públicas pequeñas.

**Dónde estudiarlo.**
- [Modular Monolith: A Primer (Kamil Grzybek)](https://www.kamilgrzybek.com/blog/posts/modular-monolith-primer): definición, atributos y diferencias con otros estilos. (gratis)
- [Under Deconstruction: The State of Shopify's Monolith (Shopify Engineering, 2020)](https://shopify.engineering/shopify-monolith): cómo un monolito Rails de millones de líneas se dividió en componentes, con Packwerk bloqueando en cada PR las dependencias no permitidas. (gratis)
- [How modular can your monolith go? (Chris Richardson, microservices.io)](https://microservices.io/post/architecture/2023/07/31/how-modular-can-your-monolith-go-part-1.html): serie sobre cómo modularizar de verdad un monolito. (gratis)
- [Spring Modulith (documentación)](https://docs.spring.io/spring-modulith/reference/): herramienta oficial de Spring para verificar módulos y sus dependencias. (gratis)

---

### Microservicios `Mid`

**Qué es.** El sistema se compone de servicios pequeños, desplegables de forma independiente, cada uno alrededor de una capacidad de negocio, con **su propia base de datos** y comunicados por red (HTTP, gRPC, mensajería). Cada servicio lo posee un equipo.

**Por qué importa.** Su ventaja principal es **organizativa**: muchos equipos pueden desplegar sin coordinarse. También permite escalar y elegir tecnología por servicio. El coste es alto y se paga desde el primer día: consistencia eventual, transacciones distribuidas (sagas), observabilidad distribuida, versionado de contratos, latencia de red, fallos parciales y una plataforma (CI/CD, *service discovery*, *tracing*) que alguien tiene que mantener. Fowler lo llama la "prima de microservicios": solo compensa por encima de cierta complejidad.

**Cómo reconocerlo en el código.** Varios repos (`orders-service`, `payments-service`) o un monorepo con `services/*`, cada uno con su `Dockerfile`, su `migrations/` y su pipeline; contratos en `openapi.yaml`, `.proto` o esquemas AsyncAPI; manifiestos de Kubernetes o Helm; clientes HTTP o gRPC entre servicios; un *API gateway* delante.

**Cuándo sí.** Organizaciones con muchos equipos, dominio bien entendido con límites estables, necesidades de escalado o disponibilidad muy distintas por parte del sistema, y madurez de plataforma y DevOps.
**Cuándo no.** Startups y productos nuevos, equipos pequeños, dominio cambiante (los límites equivocados son carísimos de mover entre servicios), sin observabilidad ni CI/CD maduros.

**Lo que te preguntan.**
- *¿Cuándo NO usarías microservicios?* Equipo pequeño, dominio sin explorar, sin plataforma madura. Empieza por un monolito modular.
- *¿Cómo decides los límites de un servicio?* Por capacidad de negocio o *bounded context* (DDD), buscando alta cohesión interna y poca comunicación síncrona entre servicios.

**Dónde estudiarlo.**
- [Microservices (James Lewis y Martin Fowler)](https://martinfowler.com/articles/microservices.html): el artículo de 2014 que definió las características del estilo. (gratis)
- [Microservice Premium (Martin Fowler)](https://martinfowler.com/bliki/MicroservicePremium.html): por qué los microservicios tienen un coste que solo compensa en sistemas complejos. (gratis)
- [Monolith First (Martin Fowler)](https://martinfowler.com/bliki/MonolithFirst.html): el argumento para empezar con un monolito. (gratis)
- [Microservice Architecture pattern (microservices.io, Chris Richardson)](https://microservices.io/patterns/microservices.html): definición, ventajas, inconvenientes y patrones relacionados. (gratis)
- [Building Microservices, 2.ª ed. (Sam Newman)](https://samnewman.io/books/building_microservices_2nd_edition/): el libro de referencia, muy honesto sobre cuándo no usarlos. (de pago)

---

### Arquitectura orientada a eventos (event-driven) `Mid`

**Qué es.** Los componentes se comunican emitiendo **eventos** (hechos que ya ocurrieron: `OrderPlaced`, `PaymentFailed`) a un *broker* (Kafka, RabbitMQ, SNS/SQS, EventBridge, NATS), y otros componentes reaccionan sin que el emisor sepa quiénes son. Fowler distingue cuatro cosas que la gente llama "event-driven": notificación de eventos, transferencia de estado en el evento (*event-carried state transfer*), *event sourcing* y CQRS.

**Por qué importa.** Desacopla en el tiempo y en el conocimiento: el emisor sigue funcionando aunque los consumidores estén caídos, y añadir un consumidor nuevo no cambia al emisor. El coste: el flujo de negocio deja de ser visible en un solo lugar, la consistencia es eventual, hay que diseñar para mensajes duplicados (consumidores idempotentes), desordenados o envenenados (*dead letter queues*), y versionar esquemas de eventos.

**Cómo reconocerlo en el código.** Carpetas `events/`, `consumers/`, `handlers/`, `subscribers/`, `listeners/`; esquemas en Avro, Protobuf o JSON Schema con un *schema registry*; configuración de *topics* y colas; especificaciones AsyncAPI; clases de evento con nombre en pasado.

**Cuándo sí.** Integración entre servicios o sistemas, flujos asíncronos (notificaciones, analítica, procesamiento en segundo plano), picos de carga que hay que amortiguar, varios consumidores del mismo hecho.
**Cuándo no.** Flujos que necesitan respuesta inmediata y consistencia fuerte, equipos sin observabilidad para seguir un evento entre servicios, o cuando "todo es un evento" esconde lo que en realidad es una llamada con respuesta.

**Lo que te preguntan.**
- *¿Evento o comando?* Un comando pide algo a un destinatario concreto (`ChargeCard`) y puede rechazarse; un evento anuncia algo que ya pasó (`CardCharged`) a quien le interese.
- *¿Cómo manejas mensajes duplicados?* Consumidores idempotentes: clave de idempotencia, tabla de mensajes procesados u operaciones naturalmente idempotentes.

**Dónde estudiarlo.**
- [What do you mean by "Event-Driven"? (Martin Fowler)](https://martinfowler.com/articles/201701-event-driven.html): los cuatro patrones que se confunden bajo la misma etiqueta. (gratis)
- [Event-driven architecture style (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven): modelos pub/sub y *event streaming*, ventajas y retos. (gratis)

---

### CQRS (Command Query Responsibility Segregation) `Senior`

**Qué es.** Separar el modelo que **escribe** (comandos que cambian estado y validan reglas) del modelo que **lee** (consultas optimizadas para mostrar datos). Puede ser tan simple como dos conjuntos de clases sobre la misma base de datos, o tan complejo como dos almacenes distintos sincronizados por eventos.

**Por qué importa.** Útil cuando lectura y escritura tienen necesidades muy distintas: escrituras con reglas complejas y lecturas masivas con vistas desnormalizadas. Fowler advierte que añade complejidad notable y que en la mayoría de sistemas no compensa; debe aplicarse a partes concretas del sistema, no a todo. Si los modelos están en almacenes distintos, el usuario puede no ver su propio cambio de inmediato.

**Cómo reconocerlo en el código.** Carpetas `commands/` y `queries/` con sus manejadores; modelos de lectura (*read models*, *projections*) separados de los agregados; tablas o índices de solo lectura alimentados por eventos.

**Cuándo sí.** Dominios complejos con mucha más lectura que escritura, o con vistas muy distintas del mismo dato; a menudo junto con *event sourcing*.
**Cuándo no.** CRUD, dominios simples, equipos que no necesitan escalar lectura y escritura por separado.

**Lo que te preguntan.**
- *¿CQRS implica event sourcing?* No. Se combinan a menudo, pero CQRS solo separa modelos de lectura y escritura.

**Dónde estudiarlo.**
- [CQRS (Martin Fowler)](https://martinfowler.com/bliki/CQRS.html): explicación y advertencia de que es arriesgado usarlo por defecto. (gratis)
- [CQRS pattern (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs): contexto, problemas, consideraciones y cuándo usarlo. (gratis)

---

### Event Sourcing `Senior`

**Qué es.** En lugar de guardar el estado actual de una entidad, guardas la **secuencia inmutable de eventos** que le pasaron (`AccountOpened`, `MoneyDeposited`, `MoneyWithdrawn`). El estado actual se obtiene reproduciendo los eventos, normalmente con *snapshots* para no reproducir miles cada vez.

**Por qué importa.** Te da auditoría completa, la posibilidad de reconstruir el estado en cualquier momento del pasado y de crear proyecciones nuevas a partir del histórico. El coste es alto: versionar eventos que no se pueden modificar, consultas que necesitan proyecciones (casi siempre con CQRS), el derecho al olvido del RGPD frente a un log inmutable (se suele resolver cifrando datos personales y borrando la clave), y una curva de aprendizaje fuerte para el equipo.

**Cómo reconocerlo en el código.** Tablas `events` o `event_store` con columnas tipo `stream_id`, `version`, `type`, `payload`; agregados con métodos `apply(event)`; carpetas `projections/`; bases de datos especializadas como KurrentDB (antes EventStoreDB) o librerías como Axon o Marten.

**Cuándo sí.** Dominios donde el histórico es el negocio (contabilidad, banca, logística, sistemas regulados), necesidad fuerte de auditoría.
**Cuándo no.** Casi todo lo demás. Es uno de los estilos con más casos de arrepentimiento cuando se adopta por moda.

**Lo que te preguntan.**
- *¿Cómo cambias el esquema de un evento ya guardado?* No lo modificas: versionas el evento y usas *upcasters* que transforman versiones antiguas al leerlas.

**Dónde estudiarlo.**
- [Event Sourcing (Martin Fowler)](https://martinfowler.com/eaaDev/EventSourcing.html): descripción del patrón con ejemplos. (gratis)
- [Event Sourcing pattern (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing): problemas que resuelve, consideraciones y cuándo no usarlo. (gratis)

---

### Serverless `Mid`

**Qué es.** Ejecutas código en funciones gestionadas por un proveedor (AWS Lambda, Azure Functions, Google Cloud Run functions, Cloudflare Workers) que se activan por eventos (peticiones HTTP, mensajes, archivos subidos, cron), escalan solas, incluso a cero, y se pagan por uso. Normalmente se combina con servicios gestionados (bases de datos, colas, autenticación): eso también es "serverless".

**Por qué importa.** Elimina la gestión de servidores y es muy barato con carga baja o irregular. A cambio: arranques en frío (*cold starts*), límites de duración y memoria, dependencia del proveedor, depuración y pruebas locales más difíciles, y costes que pueden dispararse con tráfico alto y constante. Cuidado con la "maraña de funciones": cientos de funciones pequeñas encadenadas son un monolito distribuido difícil de seguir.

**Cómo reconocerlo en el código.** Archivos `serverless.yml`, `template.yaml` (AWS SAM), `wrangler.toml` (Cloudflare), proyectos de AWS CDK, SST o Terraform; carpetas `functions/` o `handlers/` con una función por archivo y firmas `handler(event, context)`.

**Cuándo sí.** Cargas irregulares o con picos, tareas en respuesta a eventos (procesar archivos, webhooks, cron), prototipos y productos con poco tráfico, equipos sin capacidad de operar infraestructura.
**Cuándo no.** Procesos largos, cargas altas y constantes (sale más caro), latencia muy baja garantizada, necesidad de portabilidad entre nubes.

**Lo que te preguntan.**
- *¿Qué es un cold start y cómo lo mitigas?* El tiempo de inicializar un entorno nuevo cuando no hay instancias calientes. Se mitiga con concurrencia aprovisionada, *runtimes* ligeros, paquetes pequeños e inicialización perezosa.

**Dónde estudiarlo.**
- [Serverless Architectures (Mike Roberts, en martinfowler.com)](https://martinfowler.com/articles/serverless.html): definición, ventajas e inconvenientes, con mucha claridad. (gratis)

---

### Modelo de actores `Senior`

**Qué es.** Modelo de concurrencia (Carl Hewitt, 1973) donde la unidad básica es el **actor**: una entidad con estado privado que solo se comunica enviando y recibiendo mensajes asíncronos. Cada actor procesa sus mensajes de uno en uno, así que no hay memoria compartida ni bloqueos. Los actores se organizan en jerarquías de supervisión: si uno falla, su supervisor decide reiniciarlo.

**Por qué importa.** Es la base de sistemas con millones de entidades concurrentes y alta disponibilidad: Erlang/OTP (telecomunicaciones, WhatsApp), Elixir, Akka y su bifurcación libre Apache Pekko en la JVM, Microsoft Orleans (actores "virtuales") en .NET. La filosofía "déjalo fallar" (*let it crash*) con supervisores cambia cómo piensas el manejo de errores. Coste: depurar flujos asíncronos de mensajes es difícil y requiere herramientas específicas.

**Cómo reconocerlo en el código.** Módulos con `GenServer` y `Supervisor` (Elixir/Erlang), clases que extienden `Actor` o `AbstractBehavior` (Akka/Pekko), `Grain` (Orleans); llamadas `send`, `tell` o `ask`; un actor por entidad (por usuario, por partida, por dispositivo).

**Cuándo sí.** Sistemas con mucho estado concurrente por entidad (chat, juegos en línea, IoT, telefonía), alta disponibilidad con tolerancia a fallos.
**Cuándo no.** Aplicaciones CRUD típicas, equipos sin experiencia en sistemas asíncronos.

**Lo que te preguntan.**
- *¿Por qué los actores evitan los problemas de concurrencia?* Porque el estado es privado y cada actor procesa un mensaje a la vez; no hay memoria compartida que proteger con bloqueos.

**Dónde estudiarlo.**
- [How the Actor Model Meets the Needs of Modern, Distributed Systems (documentación de Akka)](https://doc.akka.io/libraries/akka-core/current/typed/guide/actors-intro.html): por qué existen los actores, explicado desde los problemas que resuelven. (gratis)
- [Erlang/OTP Design Principles (documentación oficial)](https://www.erlang.org/doc/system/design_principles.html): árboles de supervisión y comportamientos, el origen práctico del modelo. (gratis)

---

### Micro-frontends `Senior`

**Qué es.** Aplicar la idea de microservicios al frontend: la interfaz se divide en partes que pertenecen a equipos distintos, se desarrollan y despliegan de forma independiente y se componen en una sola experiencia (en el servidor, en el *build* o en el navegador con *Module Federation*, *single-spa* o *web components*).

**Por qué importa.** Resuelve un problema **organizativo**: muchos equipos bloqueados sobre un frontend monolítico. A cambio: experiencia de usuario inconsistente si no hay un sistema de diseño común, dependencias duplicadas que inflan el tamaño de descarga, comunicación entre micro-frontends complicada y más infraestructura. Para la mayoría de equipos, un monorepo bien modularizado es suficiente.

**Cómo reconocerlo en el código.** Una aplicación *shell* o *host* y varias aplicaciones *remote*; configuración de Module Federation (`remotes`, `exposes`); un `root-config` de single-spa; varios despliegues de frontend con rutas asignadas por equipo.

**Cuándo sí.** Organizaciones grandes con muchos equipos de frontend que necesitan desplegar de forma independiente, o migraciones graduales desde un frontend antiguo.
**Cuándo no.** Uno o pocos equipos de frontend.

**Lo que te preguntan.**
- *¿Qué problemas trae dividir el frontend?* Consistencia visual, tamaño de descarga, estado compartido, versionado de dependencias comunes y coste operativo.

**Dónde estudiarlo.**
- [Micro Frontends (Cam Jackson, en martinfowler.com)](https://martinfowler.com/articles/micro-frontends.html): beneficios, formas de integración y desventajas, con un ejemplo completo. (gratis)

---

### Arquitectura de plugins (microkernel) `Mid`

**Qué es.** Un **núcleo** mínimo y estable que define puntos de extensión (contratos), y **plugins** independientes que añaden funcionalidad implementándolos. El núcleo descubre y carga los plugins, a menudo en tiempo de ejecución.

**Por qué importa.** Es lo que hace extensibles a editores (VS Code, IntelliJ), navegadores, herramientas de *build* (Vite, webpack, ESLint, Babel) y CMS como WordPress. El núcleo evoluciona despacio y el ecosistema crece sin tocarlo. El reto es diseñar y versionar la API de extensión: por la Ley de Hyrum, cada detalle expuesto se convierte en contrato para miles de plugins.

**Cómo reconocerlo en el código.** Carpetas `plugins/` o `extensions/`; interfaces tipo `Plugin` con métodos `activate`, `setup` o *hooks*; un registro (`registerPlugin`, `app.use(plugin)`); manifiestos (`package.json` con `contributes`, `plugin.xml`); carga dinámica de módulos.

**Cuándo sí.** Productos que terceros o clientes van a extender, herramientas con muchas variantes opcionales, software empaquetado que se personaliza por cliente.
**Cuándo no.** Aplicaciones internas sin extensibilidad real: el contrato de plugins es un coste permanente.

**Lo que te preguntan.**
- *¿Cómo versionarías la API de plugins?* Contratos mínimos y explícitos, versionado semántico, periodos de obsolescencia y aislamiento de los plugins (procesos separados, permisos) para que uno no tumbe al núcleo.

**Dónde estudiarlo.**
- [Extension API de Visual Studio Code (documentación oficial)](https://code.visualstudio.com/api): un sistema de plugins moderno bien documentado: puntos de contribución, activación perezosa y aislamiento en un proceso aparte. (gratis)

---

### Pipes & filters `Mid`

**Qué es.** El procesamiento se divide en **filtros** independientes que reciben datos, los transforman y los pasan por **tuberías** al siguiente. Cada filtro hace una cosa y no conoce a los demás.

**Por qué importa.** Es el estilo de la shell de Unix (`cat | grep | sort`), de los compiladores (léxico → sintáctico → semántico → generación), de los pipelines ETL y de datos, del procesamiento de *streams* (Kafka Streams, Flink, Beam) y de los pipelines de agentes y RAG. Los filtros se pueden reordenar, reutilizar, probar por separado y escalar de forma independiente. Coste: si hay que compartir mucho estado entre etapas, el modelo se fuerza; y cada etapa añade latencia y serialización.

**Cómo reconocerlo en el código.** Carpetas `pipeline/`, `stages/`, `steps/`, `transforms/`; funciones componibles encadenadas (`pipe(parse, validate, enrich, save)`); DAGs de Airflow, Dagster o dbt; topologías de *streaming*.

**Cuándo sí.** Transformación de datos, procesamiento por lotes o en *streaming*, compiladores, procesamiento de documentos o medios.
**Cuándo no.** Flujos interactivos con mucha lógica condicional y estado compartido.

**Lo que te preguntan.**
- *¿Cómo manejas un error en mitad de un pipeline?* Reintentos por etapa, etapas idempotentes, *dead letter queue* para los elementos que fallan y puntos de control para reanudar.

**Dónde estudiarlo.**
- [Pipes and Filters (Enterprise Integration Patterns, Hohpe y Woolf)](https://www.enterpriseintegrationpatterns.com/patterns/messaging/PipesAndFilters.html): la descripción del patrón en el catálogo clásico de integración. (gratis)

---

### Panorama oficial de estilos `Junior`

**Qué es.** Un mapa de referencia de los estilos más comunes, con cuándo usar cada uno, mantenido por un proveedor de nube.

**Por qué importa.** Sirve para tener vocabulario común antes de una revisión de diseño y para comparar estilos con los mismos criterios.

**Lo que te preguntan.**
- *¿Qué estilos conoces y cuándo usarías cada uno?* Ten en la cabeza la tabla comparativa del archivo [08](08-leer-la-arquitectura-de-un-repo.md).

**Dónde estudiarlo.**
- [Architecture styles (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/): resumen de los estilos principales con restricciones, retos y buenas prácticas. (gratis)
- [Fundamentals of Software Architecture, 2.ª ed. (Richards y Ford)](https://fundamentalsofsoftwarearchitecture.com/): la segunda mitad del libro analiza cada estilo con puntuaciones por atributo de calidad. (de pago)

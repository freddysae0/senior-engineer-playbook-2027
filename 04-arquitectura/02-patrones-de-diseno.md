# 02 · Patrones de diseño que vas a leer

No necesitas recitar los 23 patrones del libro de la *Gang of Four* (Gamma, Helm, Johnson y Vlissides, 1994). Necesitas **reconocer** los que aparecen en código moderno, porque son el atajo para entender en segundos qué hace una clase que no escribiste tú. Muchos ya no se ven como clases con el nombre del patrón: en lenguajes con funciones de primera clase, un strategy es una función que se pasa como parámetro, y un decorator es una función que envuelve a otra.

Regla práctica al revisar código de IA: un patrón está bien si resuelve una variación que existe hoy. Si solo hay una implementación y ninguna en el horizonte, probablemente sobra.

---

### Strategy `Junior`

**Qué es.** Encapsula una familia de algoritmos intercambiables detrás de una misma interfaz, y el cliente elige cuál usar sin conocer sus detalles.

**Por qué importa.** Es la alternativa limpia a un `if/else` o `switch` que crece con cada caso nuevo (cálculo de envío por país, métodos de pago, políticas de precios). Coste: más piezas; si solo hay dos casos estables, un `if` es más legible.

**Cómo reconocerlo en el código.** Una interfaz con un método (`PricingPolicy.calculate()`) y varias implementaciones; un mapa de clave a función (`handlers = { pdf: renderPdf, csv: renderCsv }`); un parámetro que es una función (`sort(items, compareFn)`).

**Lo que te preguntan.**
- *¿Cómo eliminarías este `switch` de tipos de pago?* Strategy: una implementación por método de pago y un registro o *factory* que elige la correcta.

**Dónde estudiarlo.**
- [Strategy (Refactoring.Guru)](https://refactoring.guru/es/design-patterns/strategy): explicación con diagramas y código en varios lenguajes. (gratis, en español)

---

### Factory (Factory Method y Abstract Factory) `Junior`

**Qué es.** Delega la creación de objetos a un método o un objeto dedicado, para que el cliente pida "dame un notificador" sin saber qué clase concreta recibe.

**Por qué importa.** Centraliza la decisión de qué implementación construir (según configuración, entorno o tipo de dato). Suele ir de la mano de strategy. En código con inyección de dependencias, el contenedor hace buena parte del trabajo de las *factories*.

**Cómo reconocerlo en el código.** Funciones `createX()`, `XFactory`, `fromConfig()`, `of()`; métodos estáticos que devuelven una interfaz; un `switch` sobre configuración que devuelve distintas implementaciones.

**Lo que te preguntan.**
- *Diferencia entre Factory Method y Abstract Factory.* El primero crea un producto mediante un método que las subclases pueden redefinir; el segundo crea familias de productos relacionados que deben ser compatibles entre sí.

**Dónde estudiarlo.**
- [Factory Method (Refactoring.Guru)](https://refactoring.guru/design-patterns/factory-method): el patrón con su relación con Abstract Factory. (gratis)

---

### Builder `Junior`

**Qué es.** Construye un objeto complejo paso a paso con una interfaz fluida, separando la construcción de la representación final.

**Por qué importa.** Evita constructores con diez parámetros opcionales y permite validar al final (`build()`). Muy común en clientes de SDK, consultas SQL y tests (*test data builders*).

**Cómo reconocerlo en el código.** Cadenas de métodos que terminan en `.build()`, `.create()` o `.execute()`: `Request.newBuilder().url(u).timeout(5).build()`, `db.select().from(users).where(...)`.

**Lo que te preguntan.**
- *¿Builder o constructor con parámetros con nombre?* En lenguajes con parámetros con nombre y valores por defecto (Kotlin, Python), el builder aporta menos; sigue siendo útil si la construcción tiene pasos o validación.

**Dónde estudiarlo.**
- [Builder (Refactoring.Guru)](https://refactoring.guru/design-patterns/builder): el patrón con el papel opcional del "director". (gratis)

---

### Adapter `Junior`

**Qué es.** Convierte la interfaz de una clase en otra que el cliente espera, para que dos piezas incompatibles trabajen juntas sin modificar ninguna.

**Por qué importa.** Es la pieza central de la arquitectura hexagonal: cada integración con algo externo (Stripe, S3, una API heredada) es un adaptador que traduce entre el lenguaje del proveedor y el de tu dominio. Si cambias de proveedor, cambias un adaptador.

**Cómo reconocerlo en el código.** Clases `StripePaymentAdapter implements PaymentGateway`, carpetas `adapters/` o `infrastructure/`; funciones que reciben el objeto de una librería y devuelven un objeto propio.

**Lo que te preguntan.**
- *Adapter frente a facade.* Adapter hace compatible una interfaz existente con otra esperada; facade ofrece una interfaz nueva y más simple sobre un subsistema complejo.

**Dónde estudiarlo.**
- [Adapter (Refactoring.Guru)](https://refactoring.guru/design-patterns/adapter): ejemplos de adaptador de objeto y de clase. (gratis)

---

### Decorator `Mid`

**Qué es.** Envuelve un objeto con otro que tiene la misma interfaz y añade comportamiento antes o después de delegar, sin cambiar la clase original. Los decoradores se pueden apilar.

**Por qué importa.** Es como se añaden preocupaciones transversales (logging, caché, reintentos, métricas, autorización) sin ensuciar la lógica de negocio. El riesgo es la depuración: con cinco capas, una traza de error atraviesa mucho código que no esperabas.

**Cómo reconocerlo en el código.** `CachedUserRepository` que recibe un `UserRepository` y lo envuelve; funciones de orden superior `withRetry(fn)`; anotaciones o decoradores de lenguaje (`@cache`, `@retry`, `@Transactional`), que suelen implementar el patrón por debajo.

**Lo que te preguntan.**
- *¿Cómo añadirías caché a un repositorio sin tocarlo?* Un decorator que implementa la misma interfaz, consulta la caché y delega en el repositorio real si no hay acierto.

**Dónde estudiarlo.**
- [Decorator (Refactoring.Guru)](https://refactoring.guru/design-patterns/decorator): el patrón y su diferencia con la herencia. (gratis)

---

### Observer (y publish/subscribe) `Junior`

**Qué es.** Un objeto (sujeto) mantiene una lista de interesados (observadores) y les avisa cuando cambia su estado, sin conocer qué hacen con el aviso. *Publish/subscribe* es la versión con un intermediario (un bus o *broker*) entre quien publica y quien escucha.

**Por qué importa.** Desacopla al emisor de los receptores; es la semilla de la arquitectura orientada a eventos. El coste: el flujo deja de ser visible leyendo el código de arriba abajo, y aparecen bugs de orden, fugas de memoria por suscripciones que nadie cancela y cascadas de eventos difíciles de seguir.

**Cómo reconocerlo en el código.** `addEventListener`, `on('evento', ...)`, `emit`, `subscribe`, *signals* y estado reactivo en frameworks de UI, `EventEmitter`, *domain events* que se publican al guardar una entidad.

**Lo que te preguntan.**
- *¿Qué problemas tiene abusar de eventos?* Flujo implícito difícil de depurar, orden no garantizado y errores que se pierden si nadie los gestiona.

**Dónde estudiarlo.**
- [Observer (Refactoring.Guru)](https://refactoring.guru/design-patterns/observer): estructura, ejemplo y relación con otros patrones. (gratis)

---

### Facade `Junior`

**Qué es.** Ofrece una interfaz simple y de alto nivel sobre un subsistema complejo, ocultando cuántas piezas hay detrás.

**Por qué importa.** Define el punto de entrada público de un módulo. En un monolito modular, la fachada de cada módulo es lo único que los demás deberían importar; el resto es privado. El riesgo es que la fachada crezca hasta convertirse en una *god class*.

**Cómo reconocerlo en el código.** Un `index.ts` o `__init__.py` que reexporta solo unas pocas funciones; clases `XService` o `XClient` con métodos de alto nivel (`checkout(cart)`) que orquestan muchas llamadas internas; SDKs.

**Lo que te preguntan.**
- *¿Cómo expondrías un módulo de facturación al resto del sistema?* Con una fachada o API pública pequeña; los internos no se importan desde fuera, y una regla de lint o un test de arquitectura lo hace cumplir.

**Dónde estudiarlo.**
- [Facade (Refactoring.Guru)](https://refactoring.guru/design-patterns/facade): el patrón con sus riesgos. (gratis)

---

### Singleton (y por qué se critica) `Mid`

**Qué es.** Garantiza que una clase tenga una sola instancia y ofrece un punto de acceso global a ella.

**Por qué importa.** Es el patrón más criticado del libro original. Un singleton es estado global con otro nombre: oculta dependencias (no aparecen en el constructor), complica los tests (el estado se arrastra entre ellos), da problemas de concurrencia y acopla todo el código a una implementación concreta. Que exista **una instancia** puede estar bien (un *pool* de conexiones); lo problemático es el **acceso global**. La alternativa moderna: crear una única instancia en el *composition root* e inyectarla.

**Cómo reconocerlo en el código.** `getInstance()`, variables globales a nivel de módulo que se importan desde cualquier sitio (`import { db } from './db'`), clases con constructor privado y un campo estático.

**Lo que te preguntan.**
- *¿Qué problemas tiene el singleton?* Estado global, dependencias ocultas, tests acoplados y difíciles de aislar, concurrencia. Mejor una instancia única gestionada por el contenedor de DI.

**Dónde estudiarlo.**
- [Singleton (Game Programming Patterns, Robert Nystrom)](https://gameprogrammingpatterns.com/singleton.html): capítulo gratuito que explica con claridad por qué suele ser mala idea y qué usar en su lugar. (gratis)
- [Singleton (Refactoring.Guru)](https://refactoring.guru/design-patterns/singleton): el patrón y sus pros y contras. (gratis)

---

### Repository y Unit of Work `Mid`

**Qué es.** **Repository** media entre el dominio y la persistencia ofreciendo una interfaz tipo colección (`orders.get(id)`, `orders.add(order)`) que oculta cómo se guardan los datos. **Unit of Work** registra los cambios hechos durante una operación de negocio y los confirma (o deshace) juntos, normalmente en una transacción. Ambos están catalogados en *Patterns of Enterprise Application Architecture* (Fowler, 2002).

**Por qué importa.** Permiten testear el dominio sin base de datos y aplicar inversión de dependencias. Muchos ORMs ya los implementan: el `DbContext` de Entity Framework o la `Session` de SQLAlchemy son unidades de trabajo. Envolver un ORM en un repositorio genérico (`Repository<T>` con `getAll`, `find(predicate)`) suele ser una abstracción que gotea y no aporta nada. Un repositorio por agregado, con métodos con significado de negocio, sí aporta.

**Cómo reconocerlo en el código.** Interfaces `OrderRepository` en el dominio e implementaciones `SqlOrderRepository` en infraestructura; objetos `uow` o `session` que se abren al principio del caso de uso y hacen `commit()` al final.

**Lo que te preguntan.**
- *¿Pondrías un repositorio encima de tu ORM?* Depende: sí si quieres aislar el dominio y testearlo sin base de datos; no si es un CRUD sencillo donde solo añade indirección.

**Dónde estudiarlo.**
- [Repository (Catálogo de P of EAA, Martin Fowler)](https://martinfowler.com/eaaCatalog/repository.html): ficha original del patrón. (gratis)
- [Unit of Work (Catálogo de P of EAA, Martin Fowler)](https://martinfowler.com/eaaCatalog/unitOfWork.html): ficha original del patrón. (gratis)
- [Architecture Patterns with Python (Cosmic Python)](https://www.cosmicpython.com/): libro gratuito online que implementa repository, unit of work, service layer y eventos paso a paso. (gratis online)

---

### Inyección de dependencias como patrón `Mid`

**Qué es.** Un objeto recibe sus dependencias desde fuera (por constructor, parámetro o propiedad) en lugar de crearlas o buscarlas. Un contenedor de DI (Spring, NestJS, ASP.NET Core, Dagger) automatiza el cableado, pero el patrón funciona sin contenedor.

**Por qué importa.** Es lo que vuelve el código testeable y sustituible. Al leer un repo, el *composition root* es el mapa del sistema: ahí ves qué implementación se usa en cada entorno. El abuso típico: contenedores mágicos donde no sabes de dónde sale una instancia, o *service locator* (pedir dependencias a un registro global), que vuelve a ocultarlas.

**Cómo reconocerlo en el código.** Constructores con dependencias como parámetros; anotaciones `@Injectable`, `@Autowired`, `@Inject`; registros tipo `services.AddScoped<IOrderRepo, SqlOrderRepo>()`.

**Lo que te preguntan.**
- *¿Por qué inyección por constructor y no por propiedad?* Hace las dependencias explícitas y obligatorias, permite objetos inmutables y deja ver cuándo una clase tiene demasiadas.

**Dónde estudiarlo.**
- [Inversion of Control Containers and the Dependency Injection pattern (Martin Fowler)](https://martinfowler.com/articles/injection.html): compara inyección por constructor, por *setter* y *service locator*. (gratis)

---

### Middleware y Chain of Responsibility `Mid`

**Qué es.** **Chain of Responsibility** pasa una petición por una cadena de manejadores; cada uno decide si la procesa, la modifica o la pasa al siguiente. El **middleware** de los frameworks web es su forma más común: autenticación, logging, CORS, compresión y *rate limiting* se encadenan alrededor del manejador final.

**Por qué importa.** Es como se organizan las preocupaciones transversales en una API. El **orden importa** y es una fuente clásica de bugs: si el logging va antes de la autenticación, registras peticiones anónimas; si el manejo de errores va al final, no captura los errores de los anteriores.

**Cómo reconocerlo en el código.** `app.use(...)` en Express o Koa, `middleware.ts` en Next.js, *interceptors* en NestJS o gRPC, *filters* en Spring, funciones con firma `(req, res, next)` o `handler(next)`.

```ts
app.use(requestId());      // 1. añade un id de traza
app.use(logger());         // 2. registra con ese id
app.use(authenticate());   // 3. corta con 401 si no hay sesión
app.use(rateLimit());      // 4. ya sabe quién es el usuario
app.post('/orders', createOrder);
```

**Lo que te preguntan.**
- *¿En qué orden pondrías estos middlewares?* Razona dependencias: el id de traza primero, el manejo de errores envolviendo a todos, el *rate limit* después de saber quién es el usuario si el límite es por usuario.

**Dónde estudiarlo.**
- [Chain of Responsibility (Refactoring.Guru)](https://refactoring.guru/design-patterns/chain-of-responsibility): el patrón con un ejemplo de filtros de autenticación. (gratis)

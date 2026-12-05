# 05 · Anti-patrones de arquitectura

Un anti-patrón es una solución que parece razonable, se repite mucho y produce más problemas de los que resuelve. Reconocerlos al leer un repo, o en la propuesta de un agente, es una de las habilidades más rentables de un senior: casi todos se pueden evitar si se detectan pronto y casi ninguno se arregla barato después.

---

### Big ball of mud `Junior`

**Qué es.** Término de Brian Foote y Joseph Yoder (1997) para un sistema sin estructura reconocible: código enmarañado, dependencias en todas direcciones, información compartida de forma promiscua y arreglos sobre arreglos. Los autores señalan que es la arquitectura más común en la práctica, no una rareza.

**Por qué importa.** Nadie lo diseña a propósito: llega por presión de plazos, rotación de equipos y falta de límites que se hagan cumplir. Con agentes de IA puede llegar más rápido, porque generan código que funciona localmente sin respetar límites que nadie les ha dicho. La salida no suele ser reescribir, sino introducir costuras poco a poco: módulos con API pública, tests de arquitectura y strangler fig.

**Cómo reconocerlo en el código.** Ciclos de dependencias entre paquetes; nadie sabe dónde poner una funcionalidad nueva; archivos de miles de líneas; cambios pequeños con efectos inesperados lejos; tests escasos o lentísimos; una carpeta `utils/` con cientos de funciones. Herramientas de análisis de dependencias (dependency-cruiser, ArchUnit, los grafos del IDE) lo muestran en minutos.

**Lo que te preguntan.**
- *Heredas un sistema sin estructura. ¿Por dónde empiezas?* Tests de caracterización en las zonas que más cambian, mapa de dependencias, identificar límites de dominio, extraer módulos uno a uno y hacer cumplir los límites en CI.

**Dónde estudiarlo.**
- [Big Ball of Mud (Brian Foote y Joseph Yoder)](http://www.laputan.org/mud/): el artículo original, con las fuerzas que llevan a este estado y patrones para salir. (gratis)
- [Modularity, mortality, and the importance of skin in the game (Thoughtworks)](https://www.thoughtworks.com/insights/blog/architecture/modularity-mortality-importance-skin-game): artículo de 2026 sobre por qué la modularidad se degrada en las empresas y qué cambia con los agentes de IA. (gratis)

---

### Monolito distribuido `Senior`

**Qué es.** Un sistema partido en servicios que se despliegan por separado pero **no se pueden cambiar ni desplegar de forma independiente**: comparten base de datos o librerías con lógica de negocio, se llaman en cadenas síncronas largas y cualquier cambio exige coordinar varios equipos y despliegues. Tiene los costes de los microservicios y los problemas del monolito.

**Por qué importa.** Es el resultado más común de migrar a microservicios cortando por capas técnicas o sin entender el dominio. Señal clara: si para lanzar una funcionalidad tienes que desplegar cinco servicios en un orden concreto, no tienes microservicios.

**Cómo reconocerlo en el código.** Despliegues coordinados ("primero `users`, luego `orders`, luego `gateway`"); una librería `common` o `shared-models` que todos importan y que cambia a menudo; cadenas de llamadas síncronas A→B→C→D para atender una petición; servicios que no funcionan si otro está caído; versiones de contrato bloqueadas entre sí.

**Lo que te preguntan.**
- *¿Cómo sabes si tus microservicios son en realidad un monolito distribuido?* Mira si puedes desplegar cada servicio de forma independiente, si cada uno es dueño de sus datos y si una caída de uno tumba a los demás.
- *¿Cómo sales?* Reagrupar servicios demasiado acoplados (a veces fusionarlos), separar datos, pasar comunicación síncrona a asíncrona donde tenga sentido, contratos versionados.

**Dónde estudiarlo.**
- [Microservice Premium (Martin Fowler)](https://martinfowler.com/bliki/MicroservicePremium.html): por qué partir demasiado pronto lleva a este estado. (gratis)
- [Software Architecture: The Hard Parts (Ford, Richards, Sadalage y Dehghani)](https://nealford.com/books/): página de los libros de Neal Ford; este dedica capítulos a granularidad de servicios y separación de datos. (de pago)

---

### Microservicios prematuros `Mid`

**Qué es.** Adoptar microservicios antes de que existan los problemas que resuelven: un equipo pequeño, un producto que aún busca su encaje en el mercado o un dominio sin límites claros.

**Por qué importa.** Los límites de servicio son muy caros de mover; los de un módulo, baratos. Si partes antes de entender el dominio, partes mal, y luego cada cambio cruza servicios. Además pagas desde el principio la infraestructura (CI/CD por servicio, *tracing*, gestión de contratos, entorno local con 15 contenedores). Hay casos públicos de equipos que volvieron a un monolito para reducir coste y complejidad. Con agentes de IA es tentador generar diez servicios en una tarde; operarlos sigue siendo trabajo humano.

**Cómo reconocerlo en el código.** Más servicios que ingenieros; servicios con un solo *endpoint*; `docker-compose.yml` con decenas de contenedores para un producto sin usuarios; mucha más configuración de infraestructura que lógica de negocio.

**Lo que te preguntan.**
- *Una startup de 5 personas quiere empezar con microservicios. ¿Qué le dices?* Monolito modular con límites claros; extraer servicios cuando una razón concreta (escalado, equipo, disponibilidad) lo justifique.

**Dónde estudiarlo.**
- [Monolith First (Martin Fowler)](https://martinfowler.com/bliki/MonolithFirst.html): por qué casi todos los casos de éxito con microservicios empezaron como monolito. (gratis)

---

### Base de datos compartida entre servicios `Mid`

**Qué es.** Varios servicios leen y escriben directamente las mismas tablas. Chris Richardson lo cataloga como patrón (*shared database*) precisamente para explicar sus inconvenientes frente a *database per service*.

**Por qué importa.** La base de datos se convierte en una API pública sin contrato: nadie puede cambiar una columna sin coordinar con todos, aparecen bloqueos y problemas de rendimiento cruzados y no hay un dueño claro de los datos ni de sus reglas. Es la forma más rápida de crear un monolito distribuido. La alternativa: cada servicio es dueño de sus datos y los demás acceden por API o eventos (con réplicas de lectura propias si las necesitan). Como paso intermedio en una migración puede ser aceptable, con un plan para salir.

**Cómo reconocerlo en el código.** La misma cadena de conexión en la configuración de varios servicios; migraciones del esquema en un repo distinto al de los servicios que lo usan; consultas con `JOIN` a tablas que pertenecen a otro equipo; *triggers* o procedimientos almacenados con lógica que usan varios servicios.

**Lo que te preguntan.**
- *¿Por qué cada microservicio debería tener su base de datos?* Para poder cambiar el esquema y desplegar de forma independiente, y para que el dueño de los datos lo sea también de sus reglas.
- *¿Y cómo haces consultas que cruzan servicios?* Composición en una API, réplicas de lectura alimentadas por eventos (CQRS) o un almacén analítico aparte.

**Dónde estudiarlo.**
- [Pattern: Shared database (microservices.io)](https://microservices.io/patterns/data/shared-database.html): cuándo se usa y por qué acopla. (gratis)
- [Pattern: Database per service (microservices.io)](https://microservices.io/patterns/data/database-per-service.html): la alternativa y sus retos. (gratis)

---

### God class (objeto dios) `Junior`

**Qué es.** Una clase o módulo que sabe y hace demasiado: concentra gran parte de la lógica del sistema, tiene miles de líneas, decenas de dependencias y casi todo el código depende de ella.

**Por qué importa.** Se convierte en el punto de conflicto de todos los *merges*, en la zona que nadie se atreve a tocar y en un imán de bugs. Viola SRP y alta cohesión. Los agentes de IA tienden a engordarla porque es el lugar "donde ya está todo"; si no lo frenas en revisión, crece en cada PR.

**Cómo reconocerlo en el código.** `Manager`, `Helper`, `Utils`, `Service` o `Core` con más de mil líneas; un constructor con más de diez dependencias; aparece en casi todos los *diffs*; métodos que no comparten estado entre sí. Las métricas de *hotspots* (archivos grandes que cambian mucho) la delatan.

**Lo que te preguntan.**
- *¿Cómo partirías una clase de 5.000 líneas?* Tests de caracterización, agrupar métodos por los datos y los motivos de cambio que comparten, extraer clases o módulos por responsabilidad, y migrar los llamadores poco a poco.

**Dónde estudiarlo.**
- [How long should a function be? (Adam Tornhill)](https://adamtornhill.substack.com/p/how-long-should-a-function-be-and): sobre estructura frente a métricas de longitud, y por qué la estructura importa también para los modelos de IA. (gratis)

---

### Modelo de dominio anémico (y su debate) `Senior`

**Qué es.** Término de Martin Fowler (2003): objetos de dominio que solo tienen datos (getters y setters) y ninguna regla, mientras toda la lógica vive en clases de servicio que los manipulan. Fowler lo considera un anti-patrón porque pierde las ventajas de la orientación a objetos y deja las invariantes sin proteger.

**Por qué importa.** Hay un debate real. A favor de Fowler: con lógica rica, un dominio anémico dispersa las reglas por servicios y cualquiera puede dejar un objeto en estado inválido. En contra: en lenguajes y estilos funcionales separar datos inmutables de funciones puras es lo natural y no es un error; en CRUDs no hay reglas que encapsular; y en arquitecturas de *transaction script* o *vertical slice* el modelo anémico es una elección consciente. La pregunta útil no es "¿es anémico?", sino "¿dónde están las invariantes y quién las protege?".

**Cómo reconocerlo en el código.** Entidades con todos los campos públicos o con *setters* y sin métodos de comportamiento; servicios como `OrderService.addItem(order, item)` que validan y mutan; la misma validación repetida en varios servicios. Lo contrario: `order.addItem(item)` que valida stock y límites dentro.

**Lo que te preguntan.**
- *¿El modelo anémico es siempre malo?* No. Es un problema cuando hay reglas de negocio complejas que quedan desprotegidas; en CRUDs o con estilo funcional es aceptable.

**Dónde estudiarlo.**
- [Anemic Domain Model (Martin Fowler)](https://martinfowler.com/bliki/AnemicDomainModel.html): la crítica original. (gratis)
- [Domain Driven Design (Martin Fowler)](https://martinfowler.com/bliki/DomainDrivenDesign.html): resumen de DDD y enlaces a sus conceptos tácticos y estratégicos. (gratis)

# 01 · Principios de diseño

Los principios son el vocabulario con el que justificas una decisión de arquitectura. Un agente de IA puede generar mil líneas que compilan; tú tienes que poder decir si esas líneas dejan el sistema más fácil o más difícil de cambiar. Casi todo se reduce a dos preguntas: ¿qué cosas cambian juntas? y ¿qué sabe cada pieza de las demás?

---

### Cohesión y acoplamiento `Junior`

**Qué es.** La **cohesión** mide cuánto se relacionan entre sí las cosas que viven dentro de un mismo módulo: alta cohesión significa que todo lo que hay dentro sirve a un mismo propósito. El **acoplamiento** mide cuánto depende un módulo de otro: bajo acoplamiento significa que puedes cambiar uno sin tocar el otro. El objetivo clásico es alta cohesión y bajo acoplamiento.

**Por qué importa.** Es el criterio que está detrás de casi todos los demás principios y estilos. Cuando revisas un *pull request* que toca 14 archivos de 6 carpetas para añadir un campo, estás viendo baja cohesión y alto acoplamiento. El acoplamiento no se elimina, se elige: hay acoplamiento barato (depender de una interfaz estable) y caro (depender de los detalles internos de otro módulo, de su base de datos o del orden en que hace las cosas). En sistemas distribuidos aparecen formas nuevas: acoplamiento temporal (los dos servicios tienen que estar vivos a la vez) y de despliegue (no puedes desplegar uno sin el otro).

**Cómo reconocerlo en el código.** Baja cohesión: carpetas `utils/`, `helpers/` o `common/` enormes; clases con métodos que no comparten ningún campo. Alto acoplamiento: imports cruzados en todas direcciones, ciclos entre paquetes, un cambio pequeño que obliga a recompilar o redesplegar medio sistema, tests que necesitan levantar diez dependencias.

**Lo que te preguntan.**
- *¿Qué es acoplamiento y cómo lo reduces?* Dependencia entre módulos. Se reduce dependiendo de abstracciones estables, ocultando detalles internos, agrupando lo que cambia junto y comunicando por contratos explícitos.
- *¿Todo acoplamiento es malo?* No. Un sistema sin acoplamiento no hace nada. La pregunta es si el acoplamiento es explícito, estable y en la dirección correcta.

**Dónde estudiarlo.**
- [Reducing Coupling (Martin Fowler, IEEE Software, PDF)](https://martinfowler.com/ieeeSoftware/coupling.pdf): artículo corto y clásico sobre por qué y cómo reducir dependencias. (gratis)
- [Fundamentals of Software Architecture, 2.ª ed. (Richards y Ford)](https://fundamentalsofsoftwarearchitecture.com/): web del libro; los capítulos de modularidad definen cohesión, acoplamiento y *connascence* con métricas. (de pago)

---

### SOLID `Junior`

**Qué es.** Cinco principios de diseño orientado a objetos agrupados por Robert C. Martin: **S**ingle Responsibility (un módulo tiene un solo motivo para cambiar), **O**pen/Closed (abierto a extensión, cerrado a modificación), **L**iskov Substitution (un subtipo debe poder usarse donde se espera el tipo base sin romper nada), **I**nterface Segregation (interfaces pequeñas y específicas mejor que una gigante) y **D**ependency Inversion (los módulos de alto nivel dependen de abstracciones, no de detalles).

**Por qué importa.** Son la base de casi todo lo que verás en arquitecturas como hexagonal o clean. Pero aplicados a ciegas producen el problema contrario: interfaces con una sola implementación, capas de indirección sin motivo y diez archivos para algo que cabía en uno. Un senior sabe cuándo un principio está pagando su coste y cuándo no. El SRP se entiende mal a menudo: no es "una clase hace una cosa", es "una clase responde ante un solo actor o motivo de cambio".

**Cómo reconocerlo en el código.** Violaciones típicas: un `switch` sobre un tipo que crece cada vez que hay un caso nuevo (OCP); una subclase que lanza `NotImplementedException` en un método heredado (LSP); una interfaz con 30 métodos de la que cada cliente usa tres (ISP); lógica de negocio que hace `new PostgresClient()` dentro (DIP).

**Lo que te preguntan.**
- *Explica SOLID con ejemplos.* Uno por letra, con un caso real; mejor si es de algo que hayas refactorizado.
- *¿Cuándo no aplicarías SOLID?* En código pequeño, de vida corta o con una sola implementación previsible: la abstracción cuesta más de lo que protege.

**Dónde estudiarlo.**
- [SOLID (Wikipedia)](https://en.wikipedia.org/wiki/SOLID): resumen de las cinco letras con referencias a los textos originales. (gratis)
- [The Single Responsibility Principle (Robert C. Martin)](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html): el autor aclara qué quería decir con "un motivo para cambiar". (gratis)

---

### DRY, KISS y YAGNI `Junior`

**Qué es.** **DRY** (*Don't Repeat Yourself*): cada pieza de conocimiento debe tener una única representación en el sistema. **KISS** (*Keep It Simple*): la solución más simple que funciona suele ser la mejor. **YAGNI** (*You Aren't Gonna Need It*): no construyas capacidades para un futuro que todavía no ha llegado.

**Por qué importa.** Son los frenos contra los dos errores opuestos: duplicar conocimiento y sobrediseñar. DRY trata de **conocimiento**, no de texto: dos funciones que se parecen pero representan reglas de negocio distintas no deben unirse, porque evolucionarán por separado (la abstracción prematura es peor que la duplicación). YAGNI es especialmente relevante con IA: los agentes tienden a añadir configurabilidad, *flags* y capas "por si acaso". Tu trabajo en la revisión es borrar lo que nadie pidió.

**Cómo reconocerlo en el código.** Violación de DRY: la misma validación de email copiada en el frontend, el backend y un *job*, con reglas ligeramente distintas. Violación de YAGNI/KISS: una "estrategia de cacheo configurable" con una sola implementación; una jerarquía de clases genérica para un único caso de uso.

**Lo que te preguntan.**
- *¿Cuándo prefieres duplicar código?* Cuando las dos copias representan conceptos distintos que solo coinciden hoy. "Regla de tres": abstrae cuando aparece el tercer caso, no el segundo.
- *¿Cómo equilibras YAGNI con diseñar para el cambio?* No construyas la funcionalidad futura, pero mantén el código fácil de cambiar (buenos límites, tests). Eso es barato; la funcionalidad especulativa no.

**Dónde estudiarlo.**
- [Yagni (Martin Fowler)](https://martinfowler.com/bliki/Yagni.html): distingue el coste de construir, el de retrasar y el de llevar código especulativo. (gratis)
- [Beck Design Rules (Martin Fowler)](https://martinfowler.com/bliki/BeckDesignRules.html): las cuatro reglas del diseño simple de Kent Beck, que integran DRY y KISS en un orden de prioridad. (gratis)

---

### Separación de responsabilidades (separation of concerns) `Junior`

**Qué es.** Dividir el sistema en partes que se ocupan de asuntos distintos (presentación, reglas de negocio, persistencia, integración con terceros) para que cada parte se pueda entender y cambiar por separado.

**Por qué importa.** Es el origen de las capas, de MVC y de los *ports & adapters*. La decisión difícil no es "separar o no", sino **por qué eje separar**: por tipo técnico (controladores, servicios, repositorios) o por funcionalidad de negocio (pedidos, pagos, usuarios). Separar por capa técnica es fácil al principio; separar por dominio escala mejor cuando hay muchos equipos o mucha lógica.

**Cómo reconocerlo en el código.** Buena señal: puedes cambiar la base de datos o el framework web tocando una sola zona. Mala señal: consultas SQL dentro de componentes de UI, reglas de negocio dentro de controladores HTTP, formato de respuesta JSON decidido en el repositorio.

**Lo que te preguntan.**
- *¿Dónde pondrías la regla "un cliente premium tiene envío gratis"?* En el dominio o la capa de servicio, nunca en el controlador ni en la vista. Así la usan igual la API, un *job* o un test.

**Dónde estudiarlo.**
- [Presentation Domain Data Layering (Martin Fowler)](https://martinfowler.com/bliki/PresentationDomainDataLayering.html): la separación básica en tres capas y por qué conviene dividir antes por dominio. (gratis)

---

### Inversión de dependencias e inyección de dependencias `Mid`

**Qué es.** La **inversión de dependencias** (la D de SOLID) dice que la política de alto nivel (reglas de negocio) no debe depender de los detalles (base de datos, HTTP); ambos dependen de una abstracción, y esa abstracción la define y la posee el lado de alto nivel. La **inyección de dependencias** es la técnica habitual para lograrlo: un objeto recibe sus colaboradores desde fuera (constructor, parámetro) en lugar de crearlos.

**Por qué importa.** Es el mecanismo que hace posibles hexagonal, clean y onion: el dominio declara "necesito algo que guarde pedidos" y la infraestructura lo implementa. Permite testear sin base de datos real y sustituir proveedores. El matiz que distingue a un senior: inversión de dependencias (dirección de las flechas del diseño) no es lo mismo que usar un contenedor de DI (una herramienta). Puedes tener contenedor y seguir con el dominio dependiendo de la infraestructura.

**Cómo reconocerlo en el código.** Constructores que reciben interfaces (`OrderRepository`) en vez de clases concretas; un `composition root` (`main`, `Program.cs`, módulo de Spring o NestJS) donde se cablea todo. Señal de que falta: `new StripeClient()` o `import db from '../db'` dentro de la lógica de negocio.

**Lo que te preguntan.**
- *Diferencia entre DIP, DI e IoC.* DIP es el principio (dependa de abstracciones). DI es una técnica (pasar dependencias desde fuera). IoC es la idea general de que el framework te llama a ti.
- *¿Dónde vive la interfaz del repositorio?* En el dominio o la aplicación, no en la infraestructura. Si vive con la implementación, la dependencia no está invertida.

**Dónde estudiarlo.**
- [DIP in the Wild (Brett Schuchert, en martinfowler.com)](https://martinfowler.com/articles/dipInTheWild.html): ejemplos reales de inversión de dependencias, y de cuándo se abusa. (gratis)
- [Inversion of Control Containers and the Dependency Injection pattern (Martin Fowler)](https://martinfowler.com/articles/injection.html): el artículo que dio nombre a la inyección de dependencias. (gratis)

---

### Composición frente a herencia `Mid`

**Qué es.** Dos formas de reutilizar comportamiento. La **herencia** crea una relación "es un" fija en tiempo de compilación. La **composición** construye objetos que "tienen un" colaborador al que delegan. El consejo clásico del libro de la *Gang of Four* (1994) es preferir composición.

**Por qué importa.** Las jerarquías profundas acoplan la subclase a los detalles internos de la clase base (el problema de la "clase base frágil"): un cambio arriba rompe algo tres niveles abajo. La composición permite combinar comportamientos en tiempo de ejecución y es lo que usan casi todos los patrones modernos (strategy, decorator, middleware). La herencia sigue siendo razonable para jerarquías poco profundas y estables, o cuando un framework la exige.

**Cómo reconocerlo en el código.** Herencia problemática: `BaseService` → `AbstractUserService` → `UserServiceImpl` → `AdminUserService`; métodos sobrescritos que llaman a `super` en un orden delicado. Composición: objetos que reciben otros objetos y les delegan; en lenguajes como Go o Rust ni siquiera hay herencia de implementación, solo composición e interfaces o *traits*.

**Lo que te preguntan.**
- *¿Por qué preferir composición?* Menos acoplamiento, comportamiento intercambiable en ejecución, sin clase base frágil, tests más fáciles.

**Dónde estudiarlo.**
- [Catálogo de patrones de diseño (Refactoring.Guru)](https://refactoring.guru/es/design-patterns): casi todos los patrones del catálogo son ejemplos de composición; leer strategy y decorator lo deja claro. (gratis, en español)

---

### Ley de Conway y la maniobra inversa `Senior`

**Qué es.** La **Ley de Conway** (Melvin Conway, 1968) dice que las organizaciones que diseñan sistemas acaban produciendo diseños que copian su estructura de comunicación. Si tres equipos hacen un compilador, saldrá un compilador de tres pasadas. La **maniobra inversa de Conway** (*inverse Conway maneuver*) usa esa ley a propósito: organizas los equipos según la arquitectura que quieres obtener.

**Por qué importa.** Explica por qué una arquitectura de microservicios fracasa cuando un solo equipo mantiene veinte servicios, o por qué un monolito se degrada cuando seis equipos tocan las mismas carpetas sin límites. Cualquier decisión de arquitectura grande es también una decisión organizativa. *Team Topologies* (Skelton y Pais) convirtió esta idea en un modelo práctico de tipos de equipo y formas de interacción.

**Cómo reconocerlo en el código.** Los límites entre módulos o servicios coinciden con los límites entre equipos (mira `CODEOWNERS`). Módulos "de nadie" que todos tocan suelen ser los más degradados. Dos servicios que siempre se despliegan juntos y los mantiene el mismo equipo probablemente deberían ser uno.

**Lo que te preguntan.**
- *¿Qué es la Ley de Conway y cómo afecta a microservicios?* Los límites de servicio acaban siguiendo los límites de equipo; si no coinciden, aparecen coordinación constante y despliegues acoplados.
- *¿Reorganizarías equipos para cambiar la arquitectura?* Es la maniobra inversa: sí, si la arquitectura objetivo está clara y la organización la va a sostener.

**Dónde estudiarlo.**
- [Conway's Law (Martin Fowler)](https://martinfowler.com/bliki/ConwaysLaw.html): explicación breve con las tres respuestas posibles: ignorarla, aceptarla o usar la maniobra inversa. (gratis)
- [How Do Committees Invent? (Melvin Conway)](https://www.melconway.com/Home/Conways_Law.html): la página del autor con el artículo original de 1968. (gratis)
- [Inverse Conway Maneuver (Thoughtworks Technology Radar)](https://www.thoughtworks.com/radar/techniques/inverse-conway-maneuver): la técnica tal como la recomendó el Radar. (gratis)
- [Team Topologies](https://teamtopologies.com/): web del libro y del modelo de cuatro tipos de equipo. (libro de pago, material web gratis)

---

### Ley de Hyrum `Senior`

**Qué es.** Formulada por Hyrum Wright en Google: con suficientes usuarios de una API, da igual lo que prometa el contrato; todo comportamiento observable del sistema acabará siendo una dependencia de alguien. El orden de una lista, un mensaje de error, la latencia o un campo que "no estaba documentado" pasan a formar parte del contrato real.

**Por qué importa.** Te obliga a ser humilde cuando decides que un cambio "no rompe nada porque no está en la especificación". Es la razón para versionar APIs, para exponer lo mínimo y para usar despliegues graduales. También explica por qué un agente que "solo optimizó" una función puede romper a un consumidor que dependía de un efecto secundario.

**Cómo reconocerlo en el código.** Tests de clientes que comprueban el texto exacto de un error; código que depende del orden de iteración de un mapa; comentarios tipo "no cambiar, el servicio X depende de esto". Prevención: devolver colecciones en orden aleatorio a propósito en desarrollo, contratos explícitos, tests de contrato.

**Lo que te preguntan.**
- *Cambiaste un detalle interno y rompiste a un cliente. ¿Qué aprendes?* Ley de Hyrum: el comportamiento observable es contrato. Se mitiga exponiendo menos, versionando y desplegando de forma gradual con métricas.

**Dónde estudiarlo.**
- [Hyrum's Law](https://www.hyrumslaw.com/): la página oficial con el enunciado y su contexto. (gratis)

---

### Abstracciones que gotean (leaky abstractions) `Mid`

**Qué es.** Joel Spolsky formuló en 2002 que toda abstracción no trivial gotea en algún grado: tarde o temprano los detalles que esconde se filtran y tienes que entenderlos. Un ORM esconde SQL hasta que una consulta N+1 te tumba la base de datos; una llamada remota parece una función local hasta que hay latencia o un *timeout*.

**Por qué importa.** Es el argumento para que un senior entienda la capa de abajo aunque casi nunca la toque. También es un criterio de diseño: una buena abstracción reconoce sus límites (expone *timeouts*, errores y costes) en lugar de fingir que no existen. Con IA esto pesa más: el agente usa la abstracción con soltura, y tú tienes que saber qué pasa por debajo cuando falla.

**Cómo reconocerlo en el código.** Llamadas a un ORM dentro de bucles; un cliente HTTP envuelto en una interfaz que no permite configurar reintentos ni *timeouts*; un "repositorio genérico" que obliga a hacer consultas extrañas para esquivar sus limitaciones.

**Lo que te preguntan.**
- *Da un ejemplo de abstracción que gotea.* ORM y N+1, TCP sobre una red que pierde paquetes, sistemas de archivos de red que parecen locales, llamadas RPC que parecen locales.

**Dónde estudiarlo.**
- [The Law of Leaky Abstractions (Joel Spolsky)](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/): el texto original, corto y con ejemplos. (gratis)

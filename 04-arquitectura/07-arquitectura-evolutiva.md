# 07 · Arquitectura evolutiva y trade-offs

La arquitectura no se decide una vez: el negocio cambia, la carga crece, el equipo rota y ahora los agentes modifican el código a un ritmo que ningún humano puede revisar línea por línea. Este archivo trata de cómo decidir con criterio (atributos de calidad y trade-offs) y de cómo proteger las decisiones con automatización (*fitness functions*) para que la arquitectura no se degrade sola.

---

### Atributos de calidad `Mid`

**Qué es.** Las características no funcionales que un sistema debe tener además de "hacer lo que se pide": rendimiento, escalabilidad, disponibilidad, fiabilidad, seguridad, mantenibilidad, testabilidad, desplegabilidad, observabilidad, coste, usabilidad. También se llaman "-ilities" o requisitos no funcionales. La norma ISO/IEC 25010 ofrece una taxonomía de referencia (revisada en 2023).

**Por qué importa.** Son los que deciden la arquitectura: dos sistemas con las mismas funcionalidades pueden necesitar arquitecturas opuestas según si priorizan latencia, coste o velocidad de cambio. No puedes maximizarlos todos, porque compiten entre sí (más disponibilidad cuesta más dinero; más seguridad suele restar usabilidad). Tienen que ser **medibles**: "rápido" no sirve; "p99 por debajo de 300 ms con 2.000 peticiones por segundo" sí.

**Cómo reconocerlo en el código.** SLOs definidos y alertas asociadas, pruebas de carga en el pipeline, presupuestos de rendimiento en el frontend, cobertura y tiempos de build vigilados. Si nada de esto existe, los atributos de calidad no se están gestionando, solo se espera que salgan bien.

**Lo que te preguntan.**
- *¿Qué requisitos no funcionales preguntarías antes de diseñar?* Usuarios y carga (media y picos), latencia aceptable, disponibilidad, consistencia necesaria, volumen de datos y crecimiento, seguridad y regulación, presupuesto, tamaño y experiencia del equipo.
- *Elige los tres atributos más importantes para un sistema de pagos.* Fiabilidad y consistencia, seguridad, auditabilidad; y justifica qué sacrificas (por ejemplo, algo de latencia).

**Dónde estudiarlo.**
- [ISO/IEC 25010 (iso25000.com)](https://iso25000.com/en/iso-25000-standards/iso-25010): resumen del modelo de calidad de producto de la norma. (gratis)
- [Fundamentals of Software Architecture, 2.ª ed. (Richards y Ford)](https://fundamentalsofsoftwarearchitecture.com/): capítulos dedicados a identificar y medir características de arquitectura. (de pago)

---

### Trade-offs y el "depende" bien argumentado `Senior`

**Qué es.** En arquitectura toda decisión mejora algo a costa de otra cosa. Richards y Ford lo formulan como su primera ley: todo en arquitectura de software es un trade-off; y si crees que has encontrado algo que no lo es, es que todavía no has identificado el trade-off. La segunda: el *por qué* es más importante que el *cómo*.

**Por qué importa.** "Depende" es la respuesta correcta y a la vez la peor si se queda ahí. La versión senior es: **depende de X e Y; si X, elijo A porque gano P y pierdo Q; si Y, elijo B**. Con la IA esto es aún más importante: un agente siempre te dará una respuesta segura; tu valor es saber qué se sacrifica y si ese sacrificio es aceptable para este negocio. Herramientas útiles: matrices de decisión con criterios ponderados, prototipos para reducir incertidumbre y la distinción de Bezos entre decisiones reversibles (decide rápido) e irreversibles (decide despacio).

**Cómo reconocerlo en el código.** Los ADRs con una sección de "consecuencias" honesta (negativas incluidas) son la señal de que el equipo razona en trade-offs. Una decisión documentada solo con ventajas es una señal de alarma.

**Lo que te preguntan.**
- *¿SQL o NoSQL? ¿Síncrono o asíncrono? ¿Monolito o microservicios?* Nunca respondas con una tecnología directamente. Pregunta por los requisitos, nombra dos opciones, compara en dos o tres atributos de calidad y elige con un motivo y un plan B.
- *Cuéntame una decisión de arquitectura de la que te arrepientas.* Lo que se valora es que identifiques qué trade-off subestimaste y qué señal te avisó.

**Dónde estudiarlo.**
- [Software Architecture: The Hard Parts (Ford, Richards, Sadalage y Dehghani)](https://nealford.com/books/): el libro entero es un método para analizar trade-offs en sistemas distribuidos. (de pago)
- [Is High Quality Software Worth the Cost? (Martin Fowler)](https://martinfowler.com/articles/is-quality-worth-cost.html): por qué la calidad interna no es un trade-off frente a la velocidad a medio plazo. (gratis)

---

### Fitness functions y arquitectura evolutiva `Senior`

**Qué es.** Una *fitness function* (función de aptitud) es cualquier mecanismo que evalúa de forma objetiva si el sistema cumple una característica de arquitectura: un test que prohíbe que el dominio importe la infraestructura, un umbral de latencia en una prueba de carga, un límite de dependencias cíclicas, un escaneo de seguridad, un presupuesto de tamaño del *bundle*. El concepto viene de *Building Evolutionary Architectures* (Ford, Parsons, Kua y Sadalage), que define una arquitectura evolutiva como la que soporta cambios guiados e incrementales en varias dimensiones.

**Por qué importa.** Convierte las decisiones de arquitectura en algo que **se comprueba automáticamente en cada PR**, en lugar de depender de que un humano lo note en revisión. Con agentes de IA es la diferencia entre una arquitectura que aguanta y una que se erosiona: el agente ve el test fallar y corrige, sin que tú tengas que leer cada línea. En 2026 se habla de ellas como parte del "arnés" (*harness*) que rodea a los agentes de código.

**Cómo reconocerlo en el código.** Tests de arquitectura con ArchUnit (Java), ArchUnitNET (.NET), dependency-cruiser (JavaScript/TypeScript), import-linter (Python), Packwerk (Rails) o los módulos verificados de Spring Modulith; reglas de lint personalizadas; umbrales de rendimiento en CI; comprobaciones de complejidad o tamaño de archivo.

```java
@ArchTest
static final ArchRule domain_is_pure =
    noClasses().that().resideInAPackage("..domain..")
        .should().dependOnClassesThat()
        .resideInAnyPackage("..infrastructure..", "org.springframework..");
```

**Lo que te preguntan.**
- *¿Cómo evitas que la arquitectura se degrade con el tiempo?* Fitness functions en CI (tests de dependencias, umbrales de rendimiento), ADRs, revisión periódica de *hotspots* y límites de módulo que el compilador o el linter hagan cumplir.
- *Pon un ejemplo de fitness function.* "El paquete `domain` no puede importar nada de `infrastructure`", comprobado con ArchUnit en cada build.

**Dónde estudiarlo.**
- [Building Evolutionary Architectures, 2.ª ed. (web oficial)](https://evolutionaryarchitecture.com/): web del libro que definió las fitness functions. (libro de pago)
- [Fitness function-driven development (Thoughtworks)](https://www.thoughtworks.com/insights/articles/fitness-function-driven-development): cómo aplicarlas como si fueran tests, con categorías y ejemplos. (gratis)
- [Architectural fitness function (Thoughtworks Technology Radar)](https://www.thoughtworks.com/radar/techniques/architectural-fitness-function): la técnica tal como la recomendó el Radar. (gratis)
- [ArchUnit](https://www.archunit.org/): librería para escribir tests de arquitectura en Java; su guía muestra reglas de capas, ciclos y nombres. (gratis)
- [dependency-cruiser](https://github.com/sverweij/dependency-cruiser): valida y visualiza dependencias en proyectos JavaScript y TypeScript. (gratis)
- [import-linter](https://import-linter.readthedocs.io/): contratos de dependencias entre paquetes Python, comprobados en CI. (gratis)

---

### ATAM (Architecture Tradeoff Analysis Method) a nivel conceptual `Senior`

**Qué es.** Un método del Software Engineering Institute (SEI, Carnegie Mellon) para evaluar una arquitectura frente a sus atributos de calidad **antes** de construirla o cambiarla. Las piezas clave: un **árbol de utilidad** (atributos de calidad desglosados en escenarios concretos y priorizados por importancia y dificultad), y el análisis de cada decisión para encontrar **puntos de sensibilidad** (una decisión que afecta mucho a un atributo), **puntos de trade-off** (una decisión que afecta a varios atributos en direcciones opuestas), **riesgos** y **no riesgos**.

**Por qué importa.** Casi nadie ejecuta ATAM completo (es un proceso formal de varios días con muchos participantes), pero sus ideas son la forma correcta de revisar cualquier diseño: escribir **escenarios de calidad** concretos ("si cae una zona de disponibilidad en hora punta, el checkout sigue funcionando con menos de un 1% de errores") y comprobar qué decisiones los cumplen o los ponen en riesgo. Es la base de cualquier revisión de diseño seria.

**Cómo reconocerlo en el código.** No está en el código, sino en los documentos: design docs con escenarios de calidad, listas explícitas de riesgos y trade-offs, revisiones de arquitectura con actas.

**Lo que te preguntan.**
- *¿Cómo evaluarías si una arquitectura propuesta es buena?* Definir escenarios de calidad concretos y priorizados, recorrer el diseño para cada uno e identificar riesgos, puntos de sensibilidad y trade-offs.
- *¿Qué es un escenario de calidad?* Estímulo, entorno, artefacto, respuesta y medida: "con 10.000 usuarios simultáneos (estímulo) en hora punta (entorno), la búsqueda (artefacto) responde (respuesta) en menos de 500 ms el 99% de las veces (medida)".

**Dónde estudiarlo.**
- [The Architecture Tradeoff Analysis Method (SEI, Carnegie Mellon)](https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/): descripción oficial del método. (gratis)
- [Architecture Tradeoff Analysis Method Collection (SEI)](https://www.sei.cmu.edu/library/architecture-tradeoff-analysis-method-collection/): colección de informes técnicos y casos del método. (gratis)

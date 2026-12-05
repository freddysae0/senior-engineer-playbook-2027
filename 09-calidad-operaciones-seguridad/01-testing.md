# 01 · Testing

Cuando un agente escribe el código, también escribe los tests. Y un test escrito por la misma mano que el código tiende a confirmar lo que el código hace, no lo que debería hacer. Tu trabajo aquí no es teclear tests: es leer una suite y decidir si de verdad protege algo.

---

### Tipos de test: unitario, integración, end-to-end y contrato `Junior`

**Qué es.** Un test **unitario** comprueba una pieza pequeña (una función, una clase) aislada de la red, el disco y la base de datos. Un test de **integración** comprueba que varias piezas reales funcionan juntas (tu código + Postgres de verdad, por ejemplo). Un test **end-to-end (e2e)** recorre el sistema completo como lo haría un usuario, normalmente con un navegador automatizado. Un test de **contrato** verifica que un consumidor y un proveedor de una API siguen de acuerdo sobre el formato de las peticiones y respuestas, sin levantar los dos a la vez.

**Por qué importa.** Cada tipo atrapa una clase distinta de bug. El unitario es rápido y localiza el fallo con precisión, pero no ve errores de cableado. El de integración ve el SQL mal escrito o el *timeout* mal configurado. El e2e ve que el botón no hace nada, pero es lento, caro y frágil. El de contrato evita que un equipo rompa a otro al cambiar un campo de la API. El trade-off es siempre confianza contra velocidad y estabilidad.

**Cómo reconocerlo en el código.** Carpetas `unit/`, `integration/`, `e2e/`; ficheros `*.spec.ts` con `page.goto(...)` (Playwright, e2e); tests que arrancan contenedores (`Testcontainers`, integración); ficheros `pacts/*.json` o dependencias de Pact (contrato). Si un repositorio de microservicios no tiene ni tests de contrato ni de integración entre servicios, cada despliegue es una apuesta.

**Lo que te preguntan.**
- *¿Qué diferencia hay entre un test de integración y uno e2e?* El de integración prueba un trozo del sistema con dependencias reales; el e2e prueba el flujo completo desde fuera, por la interfaz pública.
- *¿Cuándo usarías tests de contrato?* Cuando varios equipos o servicios dependen de una API y no quieres levantar todo el ecosistema para saber si un cambio rompe a alguien.

**Dónde estudiarlo.**
- [The Practical Test Pyramid (Ham Vocke, martinfowler.com)](https://martinfowler.com/articles/practical-test-pyramid.html): recorrido completo por cada tipo de test con ejemplos de código. El mejor punto de partida (gratis).
- [Testing Strategies in a Microservice Architecture (martinfowler.com)](https://martinfowler.com/articles/microservice-testing/): qué tipo de test aplica a cada capa de un microservicio, con diagramas.
- [Contract Test (Martin Fowler)](https://martinfowler.com/bliki/ContractTest.html): definición corta de qué es y qué no es un test de contrato.

---

### Pirámide, trofeo y "honeycomb" `Mid`

**Qué es.** Son tres modelos de cómo repartir el esfuerzo de testing. La **pirámide** (Mike Cohn, popularizada por Fowler) pide muchos tests unitarios, menos de integración y muy pocos e2e. El **trofeo** (Kent C. Dodds) pone el grueso en tests de integración, con análisis estático (tipos, linters) como base. El **honeycomb** (Spotify) propone, para microservicios, centrarse en tests de integración del servicio contra sus dependencias reales y tener muy pocos tests de detalles de implementación.

**Por qué importa.** No hay un modelo correcto: depende de dónde vive el riesgo. En una librería de cálculo, el riesgo está en la lógica y la pirámide encaja. En un frontend o un microservicio que es casi todo "pegamento" entre APIs y base de datos, los unitarios con todo mockeado prueban poco y el trofeo o el honeycomb dan más confianza por euro invertido. Lo que los tres comparten: los e2e son pocos y cubren los flujos críticos.

**Cómo reconocerlo en el código.** Cuenta tests por carpeta. Si hay 2.000 unitarios que mockean el repositorio y ningún test toca una base de datos real, la suite tiene forma de pirámide pero deja sin cubrir justo donde fallan los servicios CRUD. Si hay 300 e2e que tardan 40 minutos, es un "cono de helado" invertido: lento y frágil.

**Lo que te preguntan.**
- *¿Qué forma debería tener la suite de un servicio CRUD?* Más integración que unitarios: el riesgo está en el SQL, la serialización y la configuración, no en la lógica. Unitarios para la poca lógica de dominio que haya.
- *¿Por qué no todo e2e, si es lo que más se parece al usuario?* Lentos, no deterministas y cuando fallan no dicen dónde está el problema.

**Dónde estudiarlo.**
- [Test Pyramid (Martin Fowler)](https://martinfowler.com/bliki/TestPyramid.html): la idea original en una página.
- [The Testing Trophy and Testing Classifications (Kent C. Dodds)](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications): por qué poner el peso en integración, desde el mundo frontend.
- [Testing of Microservices (Spotify Engineering)](https://engineering.atspotify.com/2018/01/testing-of-microservices): el artículo que introduce el honeycomb.

---

### Test doubles: mock, stub, fake y spy (y el riesgo de sobremockear) `Mid`

**Qué es.** Un *test double* sustituye a una dependencia real en un test. Un **stub** devuelve respuestas preparadas. Un **fake** es una implementación simplificada que funciona de verdad (una base de datos en memoria). Un **spy** registra cómo se le llamó para comprobarlo después. Un **mock** viene programado con las llamadas que espera recibir y falla si no ocurren. Un **dummy** solo rellena un parámetro.

**Por qué importa.** Los dobles hacen los tests rápidos y deterministas, pero cada uno es una suposición sobre cómo se comporta la dependencia real. Si la suposición es falsa, el test pasa y producción falla. Sobremockear tiene dos costes: tests que verifican la implementación (qué método se llamó y en qué orden) en lugar del resultado, y que por eso se rompen con cada refactor; y tests que nunca ejercitan el código de verdad. Los agentes de IA tienden a mockear todo porque así el test "pasa" a la primera. Prefiere objetos reales cuando son baratos, fakes cuando no, y mocks solo en los bordes (red, pagos, correo).

**Cómo reconocerlo en el código.** `jest.mock(...)` o `vi.mock(...)` de módulos propios del proyecto, `expect(repo.save).toHaveBeenCalledWith(...)` como única aserción, `unittest.mock.patch` encadenados cinco veces sobre el mismo test. Señal de alarma: un test que sigue pasando si borras el cuerpo de la función que dice probar.

**Lo que te preguntan.**
- *¿Mock o stub?* El stub da datos para que el código avance (verificas estado); el mock verifica interacciones (verificas comportamiento). Fowler llama a esto escuela clásica vs. "mockista".
- *¿Qué problema tiene mockear la base de datos en un servicio CRUD?* Que el SQL, los índices, las restricciones y las transacciones nunca se prueban. Mejor una base real en contenedor.

**Dónde estudiarlo.**
- [Test Double (Martin Fowler)](https://martinfowler.com/bliki/TestDouble.html): las definiciones canónicas de dummy, fake, stub, spy y mock.
- [Mocks Aren't Stubs (Martin Fowler)](https://martinfowler.com/articles/mocksArentStubs.html): el ensayo clásico sobre verificación de estado vs. comportamiento.
- [Software Engineering at Google, cap. 13: Test Doubles](https://abseil.io/resources/swe-book/html/ch13.html): por qué Google prefiere objetos reales y fakes antes que mocks, con ejemplos (gratis).
- [Unit Testing Principles, Practices, and Patterns (Vladimir Khorikov, Manning)](https://www.manning.com/books/unit-testing): el libro más claro sobre qué hace valioso un test y cuándo mockear (de pago).

---

### Tests deterministas: inyectar reloj, aleatoriedad y red `Mid`

**Qué es.** Un test determinista da el mismo resultado cada vez que se ejecuta con el mismo código. Para lograrlo, todo lo que varía entre ejecuciones (la hora actual, los números aleatorios, los UUID, el orden de los hilos, la red) tiene que entrar al código como dependencia que el test pueda controlar.

**Por qué importa.** Un test que depende de `Date.now()` falla a medianoche, el 29 de febrero o en otra zona horaria. Uno que depende de `Math.random()` falla una vez de cada mil y nadie lo reproduce. La solución es de diseño: el código recibe un reloj (`Clock`) y un generador con semilla, y el test pasa versiones fijas. Esto también hace el código más fácil de leer, porque las dependencias ocultas se vuelven explícitas.

**Cómo reconocerlo en el código.** `new Date()`, `datetime.now()`, `random()`, `uuid4()` llamados en mitad de la lógica de negocio; `sleep(2000)` en un test esperando a que "algo termine". Lo sano: un parámetro `clock`/`now`, `vi.useFakeTimers()`, `freezegun`, semillas fijas, y esperas por condición (`await expect(...).toBeVisible()`) en lugar de por tiempo.

```ts
// Difícil de testear: la hora está escondida
function isExpired(token) { return token.expiresAt < Date.now(); }

// Fácil de testear: la hora entra como dependencia
function isExpired(token, now: number) { return token.expiresAt < now; }
```

**Lo que te preguntan.**
- *¿Cómo testeas una función que caduca suscripciones a fin de mes?* Inyectando el reloj y probando los bordes: último segundo del mes, años bisiestos, cambio de horario.

**Dónde estudiarlo.**
- [Eradicating Non-Determinism in Tests (Martin Fowler)](https://martinfowler.com/articles/nonDeterminism.html): las causas típicas (aislamiento, asincronía, servicios remotos, tiempo) y cómo atacarlas.
- [Vitest: guía](https://vitest.dev/guide/): incluye *fake timers* y control del sistema de módulos para tests de JavaScript/TypeScript.

---

### Tests flaky `Mid`

**Qué es.** Un test *flaky* pasa o falla sin que cambie el código. Las causas habituales: dependencia del tiempo o del orden de ejecución, estado compartido entre tests, condiciones de carrera, esperas fijas, servicios externos y recursos limitados en CI.

**Por qué importa.** Un test flaky es peor que no tener test: enseña al equipo a pulsar "re-run" y a ignorar el rojo, y entonces el fallo real también se ignora. La política sana es ponerlo en cuarentena (se ejecuta pero no bloquea), abrir una tarea con dueño y arreglarlo o borrarlo en días, no meses. Reintentar automáticamente oculta el síntoma y a veces un bug real de concurrencia en el producto.

**Cómo reconocerlo en el código.** `retries: 3` en la configuración de Playwright o Jest sin comentario; `@flaky`, `skip` o `xit` acumulados; tests que fallan solo cuando se ejecutan en paralelo; historial de CI con el mismo job relanzado varias veces en un PR.

**Lo que te preguntan.**
- *Un test e2e falla un 5% de las veces. ¿Qué haces?* Reproducirlo en bucle localmente o en CI, mirar trazas y vídeos del runner, buscar esperas por tiempo y estado compartido; mientras tanto, cuarentena con dueño. Nunca subir los reintentos y olvidarlo.

**Dónde estudiarlo.**
- [Flaky Tests at Google and How We Mitigate Them (Google Testing Blog)](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html): datos reales de cuánto flaky hay a escala y qué hacen con ellos.
- [Playwright: documentación](https://playwright.dev/docs/intro): sus esperas automáticas (*auto-waiting*) y el *trace viewer* son la herramienta principal contra el e2e flaky.

---

### Property-based testing `Senior`

**Qué es.** En lugar de escribir ejemplos concretos (`sumar(2, 3) == 5`), describes una propiedad que debe cumplirse para cualquier entrada (`decode(encode(x)) == x`) y la herramienta genera cientos de entradas aleatorias. Cuando encuentra un fallo, lo "encoge" (*shrinking*) hasta el caso mínimo que lo reproduce.

**Por qué importa.** Los ejemplos que escribe una persona, o un agente, cubren los casos en los que ya pensó. Las propiedades encuentran los que nadie pensó: cadena vacía, Unicode raro, números negativos, listas con duplicados. Es especialmente útil para serializadores, parsers, funciones de dinero, estructuras de datos y cualquier cosa con una operación inversa o un invariante claro. El coste: pensar propiedades es más difícil que pensar ejemplos y los tests tardan más.

**Cómo reconocerlo en el código.** Imports de `hypothesis` (`@given(st.text())`), `fast-check` (`fc.assert(fc.property(...))`), `jqwik`, `proptest`. Si un parser o un cálculo financiero solo tiene tres tests de ejemplo, falta esto.

**Lo que te preguntan.**
- *Dame propiedades para probar una función de ordenación.* La salida tiene la misma longitud y los mismos elementos que la entrada; cada elemento es menor o igual que el siguiente; ordenar dos veces da lo mismo que ordenar una.

**Dónde estudiarlo.**
- [Hypothesis (documentación)](https://hypothesis.readthedocs.io/en/latest/): la librería de referencia en Python, con buena explicación del concepto.
- [fast-check](https://fast-check.dev/): el equivalente para JavaScript/TypeScript.
- [In praise of property-based testing (Increment)](https://increment.com/testing/in-praise-of-property-based-testing/): artículo del autor de Hypothesis sobre por qué funciona y cómo empezar.

---

### Fuzzing `Senior`

**Qué es.** El fuzzing alimenta un programa con entradas generadas o mutadas automáticamente, millones de veces, buscando caídas, cuelgues, fugas de memoria o violaciones de aserciones. El fuzzing guiado por cobertura (libFuzzer, AFL++, el fuzzing nativo de Go) observa qué ramas del código ejecuta cada entrada y muta las que llegan más lejos.

**Por qué importa.** Es la técnica que más vulnerabilidades encuentra en código que procesa entrada no confiable: parsers, decodificadores de imágenes, protocolos, deserializadores. Se parece al property-based testing, pero busca fallos de robustez y seguridad más que de lógica, y corre durante horas o de forma continua. Si tu servicio parsea formatos de terceros, un fuzzer en CI es barato comparado con un CVE.

**Cómo reconocerlo en el código.** Funciones `FuzzXxx(f *testing.F)` en Go, `LLVMFuzzerTestOneInput` en C/C++, carpetas `fuzz/` con corpus de entradas, integración del proyecto con OSS-Fuzz.

**Lo que te preguntan.**
- *¿Diferencia entre fuzzing y property-based testing?* Mismo principio (entradas generadas), distinto objetivo y escala: el fuzzing busca caídas y fallos de seguridad durante horas, guiado por cobertura; el PBT comprueba propiedades lógicas en cada ejecución de la suite.

**Dónde estudiarlo.**
- [Go Fuzzing](https://go.dev/doc/security/fuzz/): la forma más sencilla de probar fuzzing guiado por cobertura, integrado en `go test`.
- [The Fuzzing Book](https://www.fuzzingbook.org/): libro interactivo y gratuito sobre cómo funcionan los fuzzers por dentro.
- [OSS-Fuzz](https://google.github.io/oss-fuzz/): el servicio de Google que fuzzea proyectos open source de forma continua; la documentación explica cómo integrar uno.

---

### Cobertura y mutation testing `Senior`

**Qué es.** La **cobertura** mide qué líneas o ramas se ejecutaron durante los tests. El **mutation testing** introduce pequeños cambios en el código (cambiar `>` por `>=`, borrar una línea, devolver `null`) y comprueba si algún test falla. Cada mutante que sobrevive es un cambio de comportamiento que tu suite no detecta.

**Por qué importa.** Cobertura alta no significa tests buenos: un test sin aserciones da 100% de cobertura. La cobertura sirve para encontrar código **no** probado, no para certificar que lo probado está bien. El mutation testing responde la pregunta que importa (¿mis tests detectarían un bug aquí?), pero es caro: se aplica a módulos críticos o solo a las líneas cambiadas en un PR, como hace Google. Con código generado por IA, que suele traer tests que "pasan" sin comprobar mucho, es la herramienta más honesta que tienes.

**Cómo reconocerlo en el código.** Umbrales de cobertura en CI (`coverageThreshold`, `--cov-fail-under`) sin ninguna otra métrica de calidad; tests con `expect(result).toBeDefined()` como única aserción. Lo sano: Stryker (JS/TS, C#, Scala), PIT (Java) o mutmut (Python) en la parte crítica del dominio.

**Lo que te preguntan.**
- *Tenemos 90% de cobertura. ¿Estamos bien?* No necesariamente. Pregunta por la calidad de las aserciones, por las ramas de error y por cuántos mutantes sobreviven en el código crítico.

**Dónde estudiarlo.**
- [Test Coverage (Martin Fowler)](https://martinfowler.com/bliki/TestCoverage.html): por qué la cobertura es útil para encontrar huecos e inútil como objetivo numérico.
- [State of Mutation Testing at Google (Google Research)](https://research.google/pubs/state-of-mutation-testing-at-google/): cómo hacerlo viable a escala mostrando mutantes solo en el diff de la revisión de código.
- [Stryker Mutator](https://stryker-mutator.io/) y [PIT](https://pitest.org/): las herramientas de referencia para JS/TS/C# y Java.

---

### Herramientas de testing que vas a leer `Junior`

**Qué es.** El mapa mínimo de herramientas a finales de 2026:
- **Vitest** y **Jest**: *test runners* de JavaScript/TypeScript. Vitest es el habitual en proyectos con Vite y tiene API compatible con Jest.
- **pytest**: el estándar de facto en Python; *fixtures* para preparar estado y *parametrize* para tablas de casos.
- **Playwright**: e2e de navegador (Chromium, Firefox, WebKit) con esperas automáticas, trazas y ejecución en paralelo.
- **Testcontainers**: levanta dependencias reales (Postgres, Kafka, Redis) en contenedores desechables desde el propio test.
- **Pact**: tests de contrato dirigidos por el consumidor.

**Por qué importa.** No necesitas memorizar sus APIs (el agente las conoce), pero sí entender qué garantiza cada una para leer un PR y saber qué se está probando y qué no.

**Cómo reconocerlo en el código.** `vitest.config.ts`, `jest.config.js`, `conftest.py`, `playwright.config.ts`, `new PostgreSqlContainer()`, carpetas `pacts/`.

**Lo que te preguntan.**
- *¿Cómo probarías el repositorio de datos de un servicio?* Con Testcontainers y la misma versión de base de datos que producción, aplicando las migraciones reales antes de los tests.

**Dónde estudiarlo.**
- [Vitest](https://vitest.dev/guide/), [Jest](https://jestjs.io/docs/getting-started), [pytest](https://docs.pytest.org/en/stable/), [Playwright](https://playwright.dev/docs/intro): documentación oficial; lee la sección de conceptos, no la API entera.
- [Testcontainers](https://testcontainers.com/): guías por lenguaje para tests de integración con dependencias reales.
- [Pact Docs](https://docs.pact.io/): qué es el *consumer-driven contract testing* y cómo funciona el *broker*.

---

### Leer una suite de tests y saber si protege algo `Senior`

**Qué es.** Es la habilidad central del capítulo: abrir los tests de un PR (a menudo generados junto al código) y juzgar si detectarían una regresión real. Un test protege algo cuando falla si el comportamiento cambia y no falla si solo cambia la implementación.

**Por qué importa.** Un agente puede producir 40 tests verdes en un minuto. Si son tautológicos (comprueban que el mock devuelve lo que se le dijo que devolviera), te dan falsa seguridad, que es peor que ninguna. Revisar tests es tan importante como revisar el código, y es donde más bugs de IA se escapan.

**Cómo reconocerlo en el código.** Preguntas que te haces al leer:
1. **¿Qué aserción falla si rompo la lógica?** Haz el experimento mental (o real) de invertir una condición. Si nada falla, el test no vale.
2. **¿Prueba comportamiento o implementación?** `toHaveBeenCalledTimes(3)` sobre métodos internos es implementación.
3. **¿Cubre los caminos tristes?** Errores, entradas vacías, límites, permisos denegados, *timeouts*.
4. **¿El nombre describe un requisito?** `should_reject_expired_token` dice qué protege; `test1` no.
5. **¿Es determinista y aislado?** Sin dependencia del orden, la hora ni la red.
6. **¿Hay un test de regresión por cada bug arreglado?**
7. **¿Lo que se mockea es el borde del sistema o el propio código que se prueba?**

**Lo que te preguntan.**
- *Te paso un PR con código y tests generados por IA. ¿Qué miras primero?* Las aserciones y los mocks: si los tests podrían pasar con una implementación vacía o incorrecta. Después, los casos límite que faltan.
- *¿Cómo sabes si una suite es buena sin leer los 3.000 tests?* Mutation testing en el módulo crítico, historial de bugs que se escaparon a producción y tasa de flaky.

**Dónde estudiarlo.**
- [Software Engineering at Google, cap. 11: Testing Overview](https://abseil.io/resources/swe-book/html/ch11.html) y [cap. 14: Larger Testing](https://abseil.io/resources/swe-book/html/ch14.html): cómo piensa Google el tamaño, el alcance y el valor de los tests (gratis).
- [Unit Testing Principles, Practices, and Patterns (Manning)](https://www.manning.com/books/unit-testing): sus "cuatro pilares" de un buen test (protección frente a regresiones, resistencia a refactors, feedback rápido, mantenibilidad) son la mejor rúbrica para revisar tests (de pago).

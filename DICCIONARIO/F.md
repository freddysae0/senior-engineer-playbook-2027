# Diccionario · F

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*F12* → [Go to definition](G.md#go-to-definition)

### FAANG

*Facebook, Apple, Amazon, Netflix, Google* · También: MAANG, big tech

Siglas que agrupan a las grandes tecnológicas de EE. UU. Se usa como sinónimo de empresa tecnológica grande, con procesos de selección exigentes y salarios altos.

Aparece en: [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

### Facade

También: fachada, patrón facade

Patrón que ofrece una interfaz simple sobre un subsistema complejo. En un monolito modular, la fachada de cada módulo es lo único que los demás deberían importar.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Factor de carga

También: load factor, redimensionado

Proporción entre elementos guardados y cubos disponibles en un hash map. Cuando supera un umbral, el map se redimensiona (crea más cubos y recoloca todo) para mantener las búsquedas rápidas.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### Factory

También: factories, factoría, Factory Method, Abstract Factory, fábrica

Patrón que delega la creación de objetos en un método u objeto dedicado: pides «un notificador» sin saber qué clase recibes. Abstract Factory crea familias de objetos compatibles entre sí.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Fail open / fail closed

También: fail open, fail closed

Qué hace un sistema de control cuando falla: fail open deja pasar todo (prioriza disponibilidad); fail closed bloquea todo (prioriza protección).

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Failover

También: conmutación por error

Proceso de pasar el tráfico de una instancia caída a una sana, de forma manual o automática. Un failover automático mal diseñado puede provocar split brain.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*failure domain* → [Dominio de fallo](D.md#dominio-de-fallo)

### Fake

También: fakes

Doble de test que es una implementación simplificada pero funcional de la dependencia, por ejemplo una base de datos en memoria. Suele dar más confianza que un mock.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Fake timers

También: vi.useFakeTimers, freezegun, temporizadores falsos, useFakeTimers

Función de las herramientas de testing (Vitest, Jest) que sustituye el reloj y los temporizadores reales por unos que el test controla y puede avanzar a voluntad.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Fallar abierto

También: fail open, fail-open, fallar cerrado, fail closed

Cuando un sistema, ante un error, permite el acceso en lugar de denegarlo, como un catch que devuelve true en una comprobación de permisos. Lo seguro es fallar cerrado: ante la duda, denegar.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Fallback

También: alternativa de respaldo, respuesta de reserva, fallbacks, valor por defecto, plan B

Respuesta alternativa cuando una dependencia falla: un valor por defecto, datos de caché o una versión reducida de la funcionalidad.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Fallo de caché

También: cache miss, acierto de caché, cache hit

Ocurre cuando el dato que busca la CPU no está en la caché y hay que traerlo de un nivel más lento. Un fallo que llega a la RAM cuesta unas 100 veces más que un acierto en L1.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Fallo en cascada

También: cascading failure

Cuando la caída o lentitud de un servicio agota los recursos de quienes lo llaman y la avería se propaga por el sistema.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

*fallo metaestable* → [Metaestabilidad](M.md#metaestabilidad)

*fallos criptográficos* → [Cryptographic Failures](C.md#cryptographic-failures)

*fallos de autenticación* → [Authentication Failures](A.md#authentication-failures)

### False sharing

También: compartición falsa

Problema de rendimiento en el que dos hilos escriben variables distintas que caen en la misma línea de caché, y los núcleos se la quitan mutuamente una y otra vez.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Falso positivo

También: falsos positivos, false positive

Alerta de un test o herramienta que señala un problema que no existe. En pruebas visuales los causan fuentes, animaciones o diferencias de sistema operativo.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Falsy

También: truthy, valor falsy

Valor que JavaScript trata como falso en una condición: `false`, `0`, `""`, `null`, `undefined` y `NaN`. Por eso `if (count)` falla cuando count es 0.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*familia de bugs* → [Clase de bug](C.md#clase-de-bug)

### Fan-out

También: fanout, fan-out en escritura, fan-out en lectura, fan-out on write, fan-out on read

Repartir un mensaje o dato a muchos destinatarios. En un feed, "on write" copia cada post al feed de cada seguidor al publicar (lectura barata); "on read" junta los posts al leer (escritura barata).

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*Fargate* → [ECS](E.md#ecs)

### fast-check

Librería de property-based testing para JavaScript y TypeScript, equivalente a Hypothesis en Python.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Fast-forward

Merge en el que la rama destino no ha avanzado, así que Git solo mueve el puntero hacia delante, sin crear commit de merge.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### FastAPI

También: Depends

Framework web de Python para APIs que usa las anotaciones de tipos para validar datos y generar documentación OpenAPI. Se reconoce por `app = FastAPI()`.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · HTTP](../03-backend/02-http.md)

### Fastify

También: fastify.register

Framework minimalista de Node.js centrado en el rendimiento, con validación por JSON Schema integrada, hooks de ciclo de vida y plugins.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Fastly

Proveedor de CDN y computación en el borde, conocido por su invalidación de caché muy rápida.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Fatiga de alertas

También: alert fatigue

Lo que pasa cuando hay demasiadas alertas irrelevantes: el equipo aprende a ignorarlas y acaba ignorando también las importantes.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### FCM

*Firebase Cloud Messaging*

Servicio de Google para enviar notificaciones push a Android, iOS y web.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*fd* → [Descriptor de fichero](D.md#descriptor-de-fichero)

### feat

También: fix, chore, docs, refactor, perf

Tipos de Conventional Commits: `feat` añade funcionalidad, `fix` corrige un error, `chore` es mantenimiento, `docs` documentación, `refactor` reestructura sin cambiar comportamiento y `perf` mejora el rendimiento.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### .feature

También: fichero .feature, feature file

Fichero de texto con escenarios escritos en Gherkin que ejecuta Cucumber o una herramienta equivalente.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### Feature branch

También: rama de feature

Rama creada para desarrollar una funcionalidad concreta, que se integra en la principal al terminar.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Feature Envy

También: envidia de funcionalidad

Code smell: un método que usa más datos de otra clase que de la suya. Suele indicar que debería vivir en esa otra clase (*Move Function*).

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Feature flag

También: feature flags, flag de funcionalidad, feature toggle, interruptor de funcionalidad, toggle, flags, feature toggles, toggles

Condiciones en el código que activan o desactivan una funcionalidad sin volver a desplegar. Separan desplegar de lanzar y permiten lanzamientos progresivos; los que no se retiran se vuelven deuda técnica.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### Feature-Driven Development

*Feature-Driven Development* · También: FDD

Metodología ágil de finales de los 90 (Jeff De Luca y Peter Coad) que organiza el trabajo en cinco actividades alrededor de un modelo del dominio y una lista de funcionalidades pequeñas.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Federación

También: federation

Dividir la base de datos por función (usuarios en una, productos en otra) en lugar de por rango de claves.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*federado* → [Modelo centralizado, federado e híbrido](M.md#modelo-centralizado-federado-e-híbrido)

*feed* → [News feed](N.md#news-feed)

### Feedback

También: retroalimentación

Comentarios sobre el trabajo o el comportamiento de alguien para que mejore. Útil cuando es concreto, a tiempo y sobre hechos.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

### Fencing token

También: token de vallado, fencing, token de fencing

Número que aumenta cada vez que se asigna un líder o un lock. El recurso rechaza peticiones con un número antiguo, de modo que un líder "zombi" que vuelve no puede escribir.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### fetch

También: res.json()

API nativa del navegador (y de Node) para hacer peticiones HTTP. Hace innecesarias librerías extra para peticiones sencillas.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### fetchpriority

También: fetchpriority="high"

Atributo HTML que indica al navegador la prioridad de descarga de un recurso. `fetchpriority="high"` en la imagen principal mejora el LCP.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*Fibonacci* → [Serie de Fibonacci](S.md#serie-de-fibonacci)

*fichero de bloqueo* → [Lockfile](L.md#lockfile)

### Fichero de dependencias

También: package.json, pyproject.toml, go.mod, pom.xml, build.gradle

Fichero que declara las librerías de un proyecto y revela qué framework usa: `package.json` (Node), `pyproject.toml` (Python), `go.mod` (Go), `pom.xml`/`build.gradle` (Java).

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### FID

*First Input Delay*

Antigua Core Web Vital que medía el retraso de la primera interacción. INP la sustituyó en marzo de 2024 porque mide todas las interacciones.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### FIDO2

También: FIDO

Conjunto de estándares de la FIDO Alliance para autenticación sin contraseña con criptografía de clave pública; incluye WebAuthn.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

*field data* → [Datos de laboratorio y de campo](D.md#datos-de-laboratorio-y-de-campo)

*field-level encryption* → [Cifrado a nivel de campo](C.md#cifrado-a-nivel-de-campo)

### FIFO

*First In, First Out*

Orden en el que sale primero el elemento que entró antes, como la cola del supermercado. Es el comportamiento de una cola (queue).

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### Figma

Herramienta de diseño colaborativo en el navegador, la más usada para diseñar interfaces. Tiene componentes, variables (tokens), Dev Mode, Code Connect y un servidor MCP para agentes.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Figma Dev Mode

También: Dev Mode

Vista de Figma para desarrollo: muestra medidas, las variables aplicadas a cada capa, estilos de texto, recursos exportables y fragmentos de código. Requiere asiento de pago.

Aparece en: [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Figma Library Analytics

También: library analytics

Función de Figma que muestra cuánto se usan los componentes y variables de una librería: inserciones, desvinculaciones y equipos que los usan. Requiere plan de pago.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

*Figma MCP server* → [Servidor MCP de Figma](S.md#servidor-mcp-de-figma)

### Figma Variables

También: variables de Figma

Sistema nativo de tokens de Figma: colecciones, modos, alias y scopes. Admite menos tipos que DTCG (color, número, string, booleano). Figma anunció importación y exportación en formato DTCG.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md)

*figma.config.json* → [Code Connect](C.md#code-connect)

**.figma.tsx* → [Code Connect](C.md#code-connect)

### Fijar a SHA

*Secure Hash Algorithm (el hash que identifica un commit)* · También: pinning, pin, fijado a commit, SHA

Referenciar una dependencia (una action, una imagen) por el hash exacto de su contenido o commit en vez de por un tag como v4. Un tag se puede mover; un SHA no, así que nadie puede colarte código nuevo.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*fijar por digest* → [Digest](D.md#digest)

### Fijar por SHA

También: pinning, pin por SHA

Referenciar una dependencia (como una GitHub Action) por el hash exacto de un commit en vez de por una etiqueta como `@v4`, que puede moverse a otro código.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*file descriptor* → [Descriptor de fichero](D.md#descriptor-de-fichero)

*file-based routing* → [Routing basado en archivos](R.md#routing-basado-en-archivos)

*filter* → [map, filter, reduce](M.md#map-filter-reduce)

*filtro de Bloom* → [Bloom filter](B.md#bloom-filter)

### Fin de vida

También: EOL, end of life

Momento a partir del cual una versión deja de recibir correcciones y parches de seguridad. Seguir usándola es un riesgo.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### finally

También: using

Bloque que se ejecuta siempre al salir de un `try`, haya error o no; se usa para liberar recursos. `using` es la versión nueva de JavaScript que libera el recurso automáticamente.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Find references

También: buscar referencias, Shift+F12

Operación del editor que lista todos los sitios donde se usa realmente un símbolo, entendiendo el lenguaje (no coincidencias de texto).

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md)

*finish_reason* → [stop_reason](S.md#stop_reason)

### FIPS

*Federal Information Processing Standards* · También: FIPS 140

Estándares del gobierno de EE. UU. que fijan qué algoritmos criptográficos están aprobados. Algunos clientes o sectores exigen cumplirlos.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

*FIPS 203* → [ML-KEM](M.md#ml-kem)

### Fire and forget

También: dispara y olvida

Enviar un mensaje sin esperar confirmación ni guardarlo. Si nadie lo recibe en ese momento, se pierde (es lo que hace Redis Pub/Sub simple).

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

### Firewall

También: cortafuegos

Sistema que filtra el tráfico de red según reglas, dejando pasar o bloqueando conexiones.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md)

### Firma

También: firma de función, signature

La declaración de una función con sus parámetros, tipos y valor de retorno. Es su contrato con quien la llama.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Firma de webhook

También: verificación de firma, Stripe-Signature

HMAC que el proveedor calcula sobre el cuerpo y una marca de tiempo con un secreto compartido. Al verificarla sabes que el webhook viene de él y no se ha modificado.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Firma digital

También: firmar, firma, signature, firmas

Valor que se calcula con la clave privada sobre unos datos y que cualquiera puede verificar con la clave pública. Demuestra quién los emitió y que no se han alterado.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*firma HMAC* → [HMAC](H.md#hmac)

*first rule of ARIA* → [Primera regla de ARIA](P.md#primera-regla-de-aria)

### --first-parent

Opción de `git log` que sigue solo la línea principal de una rama, mostrando un commit por cada merge o squash en vez de todos los commits internos.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md)

*fish* → [Shell](S.md#shell)

### Fitness function

También: fitness functions, función de aptitud

Mecanismo que comprueba automáticamente que el sistema cumple una característica de arquitectura: un test que prohíbe que el dominio importe infraestructura o un umbral de latencia en CI.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*fix forward* → [Roll-forward](R.md#roll-forward)

*fixed time, variable scope* → [Tiempo fijo, alcance variable](T.md#tiempo-fijo-alcance-variable)

### Fixed window

También: ventana deslizante, sliding window, ventana fija

Algoritmo de rate limiting con un contador por ventana de tiempo (por minuto). Es simple, pero en el borde entre dos ventanas deja pasar hasta el doble del límite.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · System design](../06-system-design/README.md)

### Fixture

También: fixtures

Código o datos que preparan el estado que un test necesita (una base de datos con registros, un usuario autenticado) y lo limpian después. En pytest se declaran con @pytest.fixture.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*FK* → [Clave foránea](C.md#clave-foránea)

### Flagger

Herramienta de Kubernetes que automatiza despliegues canary y blue-green analizando métricas y haciendo rollback si empeoran.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*Flagsmith* → [LaunchDarkly](L.md#launchdarkly)

*flaky* → [Test flaky](T.md#test-flaky)

*flaky test* → [Test frágil](T.md#test-frágil)

### Flame graph

También: flame graphs, gráfico de llama

Visualización de un perfil en la que cada caja es una función, el ancho es la proporción de muestras en que aparece y la altura es la profundidad de la pila. Las mesetas anchas arriba son donde se va el tiempo; el eje X no es el tiempo.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Flask

Microframework web de Python, pequeño y con código muy legible. `flask routes` lista sus rutas.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

*Flink* → [Apache Flink](A.md#apache-flink)

*float* → [Dinero en float](D.md#dinero-en-float)

*floating point* → [Coma flotante](C.md#coma-flotante)

### Floating promise

También: floating promises, promesa flotante, promesas sin await

Promesa que se lanza sin `await` ni `.catch`: el código sigue sin esperar y sus errores se pierden. La regla `no-floating-promises` de typescript-eslint las detecta.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Floating UI

Librería para posicionar elementos flotantes (tooltips, popovers, menús) junto a su ancla, gestionando bordes de pantalla y scroll.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### Fluent 2

También: @fluentui/react-components, makeStyles

Design system de Microsoft para Windows, Microsoft 365 y Teams, con implementaciones para web, iOS, Android y Windows. Organiza los tokens en globales y alias; en React se usa con `tokens.*` y `makeStyles`.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*fluent interface* → [Interfaz fluida](I.md#interfaz-fluida)

*fluidez con IA* → [AI fluency](A.md#ai-fluency)

*flujo authorization code* → [Authorization Code](A.md#authorization-code)

*flujo de cuatro fases* → [Explorar → planificar → implementar → verificar](E.md#explorar--planificar--implementar--verificar)

*flujo de trabajo* → [Workflow](W.md#workflow)

*flujo de valor* → [Value stream map](V.md#value-stream-map)

### Flujo implicit

También: implicit flow, flujo password, password grant

Flujos antiguos de OAuth: implicit devolvía el token directamente en la URL; password hacía que la app recogiera la contraseña del usuario. OAuth 2.1 los elimina por inseguros.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### Flujos estándar

También: stdin, stdout, stderr, salida estándar

Los tres canales que recibe todo programa: entrada estándar (stdin), salida estándar (stdout) y salida de error (stderr). En contenedores, los logs deben ir a la salida estándar.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Flutter

Framework de Google para crear apps multiplataforma (móvil, web, escritorio) con un solo código en Dart.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### Fly.io

Plataforma para desplegar contenedores cerca de los usuarios en muchas regiones sin gestionar infraestructura.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### Flyway

También: Alembic

Herramienta de migraciones de base de datos basada en scripts SQL versionados, muy usada en Java.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*foco atrapado* → [Trampa de foco](T.md#trampa-de-foco)

*focus management* → [Gestión del foco](G.md#gestión-del-foco)

*focus order* → [Orden de foco](O.md#orden-de-foco)

*focus ring* → [Anillo de foco](A.md#anillo-de-foco)

*focus trap* → [Trampa de foco](T.md#trampa-de-foco)

*--focus-ring* → [Anillo de foco](A.md#anillo-de-foco)

### :focus-visible

También: :focus

Pseudoclase CSS que muestra el indicador de foco solo cuando el navegador estima que hace falta (navegación por teclado), no al hacer clic. `:focus` se aplica siempre que el elemento tiene foco.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*--follow* → [git log](G.md#git-log)

### font-display

Propiedad de `@font-face` que decide qué hace el navegador mientras carga una fuente web: esperar, mostrar una de respaldo o cambiar al llegar (`swap`).

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

*FOR UPDATE* → [SELECT ... FOR UPDATE](S.md#select--for-update)

*FOR UPDATE SKIP LOCKED* → [SKIP LOCKED](S.md#skip-locked)

*--force* → [--no-verify](N.md#--no-verify)

*force multiplier* → [Multiplicar a otros](M.md#multiplicar-a-otros)

*force push* → [git push --force](G.md#git-push---force)

*--force-with-lease* → [git push --force](G.md#git-push---force)

### Forces replacement

También: reemplazo, -/+, replace

Aviso del plan de Terraform que indica que un cambio obliga a destruir el recurso y crear otro nuevo. Sobre una base de datos de producción significa perder los datos.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*foreign key* → [Clave foránea](C.md#clave-foránea)

### Fork

También: forks, execve, bifurcación, forkear, bifurcar

Copia de un repositorio bajo otra cuenta, desde la que se pueden proponer cambios mediante PR. También se llama fork a un proyecto que se separa del original, como OpenTofu respecto a Terraform.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Forma exec

También: exec form, forma shell

Escribir `CMD` como lista (`CMD ["node", "server.js"]`): el proceso recibe directamente las señales de parada. En forma shell (`CMD node server.js`) pasa por una shell que no las reenvía.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Format (módulo DTCG)

También: Format module

Módulo de la especificación DTCG que define la estructura del JSON de tokens: `$value`, `$type`, grupos, tipos y referencias.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*formato columnar* → [Parquet](P.md#parquet)

*forward compatibility* → [Compatibilidad hacia atrás](C.md#compatibilidad-hacia-atrás)

### Forward proxy

También: proxy de salida

Proxy que actúa en nombre del cliente al salir a Internet (por ejemplo, el de una oficina). Es lo contrario del reverse proxy, que actúa en nombre del servidor.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

*Forwarded* → [X-Forwarded-For](X.md#x-forwarded-for)

*foundation model* → [Modelo fundacional](M.md#modelo-fundacional)

### Foundations

También: fundamentos

Capa base de un design system: color, tipografía, espaciado, elevación, movimiento, iconografía y rejilla. Se expresan como design tokens y los usan todos los componentes.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

*four keys* → [DORA](D.md#dora)

*FP* → [Programación funcional](P.md#programación-funcional)

*fragile base class* → [Clase base frágil](C.md#clase-base-frágil)

### Fragment Refs

Novedad de React 19.3 que permite obtener una referencia a un Fragment para actuar sobre los nodos DOM que agrupa.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md)

*fragmentación* → [Chunking](C.md#chunking)

### Frame

También: frames

En Figma, contenedor que agrupa capas, normalmente una pantalla o un componente. Es lo que se enlaza en un PR o se pasa al agente.

Aparece en: [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md)

### Framework

También: frameworks, marco de trabajo

Conjunto de librerías y convenciones que da la estructura de una aplicación y llama a tu código en los puntos previstos. Ejemplos: Express, Django, Spring Boot, Next.js.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

*framework de carrera* → [Career ladder](C.md#career-ladder)

### Fraude con IA

También: trampas con IA, candidatos falsos

Uso no permitido de IA en una entrevista: herramientas que escuchan y muestran respuestas en pantalla, CV generados, perfiles falsos o suplantación de identidad por vídeo. Ha hecho que vuelvan las rondas presenciales y la verificación de identidad.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · El mercado laboral de 2026 con IA](../10-carrera-y-entrevistas/09-mercado-laboral-2026.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### Frecuencia de despliegue

Métrica DORA: cada cuánto se despliega a producción. Los mejores equipos despliegan cambios pequeños varias veces al día.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*free list* → [Allocator](A.md#allocator)

### Free-threaded

También: sin GIL, free threading

Versión de Python que funciona sin GIL, de modo que los hilos pueden ejecutar código Python en paralelo en varios núcleos. Tiene soporte oficial desde Python 3.14, pero es opcional.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### freezegun

Librería de Python que congela o fija la fecha y hora actual durante un test, para que el código que llama a datetime.now() sea determinista.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*FROM* → [Imagen base](I.md#imagen-base)

### Frontend

También: front

Parte de una aplicación que se ejecuta en el navegador o en el dispositivo del usuario. Todo lo que hay en ella, incluidas sus variables de entorno, lo puede ver cualquiera.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md)

### Frontera de confianza

También: trust boundary, fronteras de confianza

Punto de un sistema donde los datos pasan de una zona no confiable a otra confiable (por ejemplo, de internet a tu API). Ahí es donde hay que validar y autorizar.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*frontera de URLs* → [URL frontier](U.md#url-frontier)

*frontier model* → [Modelo de frontera](M.md#modelo-de-frontera)

### Frontmatter

Bloque de metadatos al principio de un archivo Markdown, entre líneas de tres guiones, normalmente en YAML. En una skill indica su nombre y descripción.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### fsync

Syscall que obliga a escribir en el disco físico los datos de un fichero que aún están en la caché de páginas. Sin ella, un corte de luz puede perder datos que parecían escritos.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*fuente de eventos* → [Event sourcing](E.md#event-sourcing)

### Fuente de verdad

También: source of truth, fuente única de verdad

El sitio que manda cuando hay copias de un mismo dato: si difieren, se corrige la copia. En tokens puede ser Figma, un JSON en el repo o una plataforma intermedia; en estado de una app, el backend para los datos del servidor.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*fuera del alcance* → [Cambio fuera del alcance](C.md#cambio-fuera-del-alcance)

### Fuerza bruta

También: brute force, solución de fuerza bruta

Resolver un problema probando todas las posibilidades, sin trucos. Suele ser lenta, pero es un buen punto de partida en una entrevista antes de optimizar.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Fuga de descriptores

También: file descriptor leak, fuga de recursos

Bug en el que el programa abre ficheros o conexiones y no los cierra, hasta agotar el límite del sistema y fallar con "too many open files".

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Fuga de goroutines

También: goroutine leak, fugas

Goroutines que nunca terminan, por ejemplo esperando en un canal que nadie cierra, y consumen memoria indefinidamente.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Fuga de memoria

También: memory leak, fugas

Memoria que un programa reserva y nunca libera, de modo que el consumo crece hasta agotarla. Las pruebas soak sirven para detectarlas.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

*full jitter* → [Jitter](J.md#jitter)

*full table scan* → [Seq Scan](S.md#seq-scan)

*full-text search* → [Búsqueda de texto completo](B.md#búsqueda-de-texto-completo)

*func main* → [main](M.md#main)

*función auxiliar* → [Helper](H.md#helper)

*función de comparación* → [Comparador](C.md#comparador)

### Función de orden superior

También: higher-order function

Función que recibe otra función como parámetro o devuelve una función, como withRetry(fn). Es una forma habitual de implementar decoradores.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

*función de retorno* → [Callback](C.md#callback)

*función larga* → [Long Function](L.md#long-function)

### Función pura

También: pure function, funciones puras

Función que siempre devuelve lo mismo para la misma entrada y no tiene efectos secundarios (no modifica nada fuera, no hace E/S). Es fácil de probar y de cachear.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

*función recursiva* → [Recursión](R.md#recursión)

*funcional* → [Programación funcional](P.md#programación-funcional)

### Funciones de primera clase

También: first-class functions

Característica de un lenguaje en la que las funciones son valores: se pueden pasar como parámetro, devolver o guardar en variables. Hace que patrones como strategy sean una simple función.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

*funciones serverless* → [Serverless](S.md#serverless)

*function calling* → [Tool use](T.md#tool-use)

*functional index* → [Índice funcional](I.md#índice-funcional)

*functional programming* → [Programación funcional](P.md#programación-funcional)

*functional requirements* → [Requisitos funcionales](R.md#requisitos-funcionales)

*functools.cache* → [@lru_cache](L.md#lru_cache)

*funnel* → [Embudo de contratación](E.md#embudo-de-contratación)

*fusión* → [Merge](M.md#merge)

*fusión de declaraciones* → [Declaration merging](D.md#declaration-merging)

*fusionar* → [Merge](M.md#merge)

*future* → [Promesa](P.md#promesa)

### Fuzzing

También: fuzzer, fuzz testing, fuzzear

Técnica que alimenta un programa con millones de entradas generadas o mutadas automáticamente buscando caídas, cuelgues o fugas de memoria. Es la que más vulnerabilidades encuentra en parsers y código que procesa entrada no confiable.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Fuzzing guiado por cobertura

También: coverage-guided fuzzing

Tipo de fuzzing que observa qué ramas del código ejecuta cada entrada y prioriza mutar las que llegan más lejos. Así explora el programa mucho mejor que generar entradas a ciegas.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

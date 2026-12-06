# Diccionario · J

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*Jaeger* → [Backend de observabilidad](B.md#backend-de-observabilidad)

### Java

También: JVM

Lenguaje orientado a objetos muy usado en empresas grandes; corre sobre la JVM (Java Virtual Machine), igual que Kotlin y Scala.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### JavaScript

También: JS

El lenguaje de los navegadores, también usado en servidores con Node.js. Tiene tipado dinámico.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*javascript: URL* → [URL javascript:](U.md#url-javascript)

*JAWS* → [Lector de pantalla](L.md#lector-de-pantalla)

*jdtls* → [Servidor de lenguaje](S.md#servidor-de-lenguaje)

### Jenkins

También: Jenkinsfile

Servidor de CI/CD open source veterano y muy configurable; sus pipelines se definen en un Jenkinsfile.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

### JEP

*JDK Enhancement Proposal* · También: JEP 395

Propuesta formal de mejora para Java. Cada novedad tiene su número, como JEP 444 para los hilos virtuales.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*JEP 444* → [Hilos virtuales](H.md#hilos-virtuales)

*jerarquía de llamadas* → [Call hierarchy](C.md#call-hierarchy)

### Jest

Test runner de JavaScript/TypeScript creado por Meta, durante años el estándar en el ecosistema de Node y React.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*jest-axe* → [axe-core](A.md#axe-core)

### jest.mock

También: vi.mock, unittest.mock.patch

Funciones de Jest, Vitest y Python que sustituyen un módulo por un mock en un test. Usarlas sobre el propio módulo que se prueba anula el test.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### JetBrains

También: IntelliJ

Empresa y familia de IDEs (IntelliJ IDEA, PyCharm, GoLand...) con navegación y refactorings muy completos.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Jetpack Compose

También: Compose

Framework declarativo de Google para interfaces Android en Kotlin. Usa Material 3 por defecto; los tokens se consumen con `MaterialTheme.colorScheme` o `MaterialTheme.typography`.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### JIT

*Just-In-Time compilation* · También: just-in-time, compilador JIT

Compilación que ocurre mientras el programa se ejecuta, optimizando el código más usado (JavaScript, Java). Por eso las primeras iteraciones de un benchmark son más lentas.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Jitter

También: full jitter, aleatoriedad

Aleatoriedad añadida a las esperas entre reintentos o a los TTL, para que miles de clientes no actúen en el mismo instante. "Full jitter" elige la espera al azar entre 0 y el máximo del backoff.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Caché](../03-backend/09-cache.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md)

### JMH

*Java Microbenchmark Harness* · También: @Benchmark

Herramienta estándar para escribir microbenchmarks fiables en Java, que gestiona calentamiento y repeticiones.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Job

También: jobs, trabajo en segundo plano, trabajo, tarea, job de CI, stage, stages

Unidad de trabajo dentro de un pipeline de CI, que agrupa varios pasos y se ejecuta en una máquina (runner). Los jobs pueden correr en paralelo o en secuencia; varios jobs forman etapas (stages).

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

*job programado* → [Cron](C.md#cron)

### Join

También: LEFT JOIN, INNER JOIN, joins, join en memoria

Operación de SQL que combina filas de dos tablas. `INNER JOIN` solo deja las que coinciden; `LEFT JOIN` conserva todas las de la izquierda. Una condición en el `WHERE` puede convertir un LEFT en INNER sin querer.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

*JOIN FETCH* → [Eager loading](E.md#eager-loading)

*journalctl* → [systemctl](S.md#systemctl)

### jq

Herramienta de terminal para filtrar y transformar JSON, muy usada para leer logs estructurados (`jq 'select(.level=="error")'`).

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### jqwik

Librería de property-based testing para Java que se integra con JUnit 5.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### JSDoc

Comentarios con formato especial (`/** ... */`) encima de funciones o props que documentan qué hacen. Los editores y herramientas como Storybook los muestran como ayuda.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

### JSON

*JavaScript Object Notation*

Formato de texto para datos estructurados con objetos, listas, cadenas y números. Es el formato habitual de las APIs y de las salidas estructuradas de los LLM.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md)

*JSON mode* → [Modo JSON](M.md#modo-json)

*JSON Pointer* → [$ref](R.md#ref)

### JSON Schema

Estándar para describir la forma que debe tener un JSON (tipos, campos obligatorios, límites). Fastify y OpenAPI lo usan para validar.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### JSON.parse

Función de JavaScript que convierte un texto JSON en un objeto. Devuelve `any`: su resultado es un dato externo que hay que validar.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### JSONB

Tipo de columna de PostgreSQL que guarda JSON en formato binario, con índices y consultas sobre sus campos. Permite tener datos flexibles dentro de una base relacional.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md)

### JSONL

*JSON Lines*

Formato de fichero con un objeto JSON por línea. Se usa mucho para datasets de evals porque se puede leer y añadir línea a línea.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md)

### JSONP

*JSON with Padding*

Técnica antigua que carga datos de otro dominio con una etiqueta `<script>` que llama a una función. Un dominio que lo ofrece permite saltarse una CSP basada en listas de dominios.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### Jump hash

También: jump consistent hash

Algoritmo de Google de hash consistente muy rápido y sin memoria extra, pensado para nodos numerados de forma consecutiva.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Junior, Mid, Senior

También: niveles, junior, mid, senior

Etiquetas de nivel que usa el playbook: Junior es lo imprescindible para entrar, Mid para trabajar solo y Senior para decidir y enseñar.

Aparece en: [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md)

*just-in-time retrieval* → [Recuperación justo a tiempo](R.md#recuperación-justo-a-tiempo)

### JVM

*Java Virtual Machine*

Máquina virtual que ejecuta Java, Scala, Kotlin y otros lenguajes compilados a su bytecode.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### JWT

*JSON Web Token* · También: token JWT, jwt.verify, jwt.decode

Token firmado que contiene datos (quién eres, cuándo caduca) en formato JSON. Escala sin estado en el servidor, pero es difícil de revocar; hay que verificar siempre firma, audiencia y expiración (jwt.verify, no jwt.decode).

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

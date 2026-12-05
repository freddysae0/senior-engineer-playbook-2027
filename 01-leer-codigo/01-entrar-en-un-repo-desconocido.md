# 01 · Entrar en un repositorio desconocido

Cuando un agente te entrega 2.000 líneas en un repo que nunca has visto, o cuando entras a un equipo nuevo, la pregunta no es "¿qué hace cada línea?", sino "¿dónde está lo importante y cómo encaja?". Leer código es una habilidad que se entrena con método, igual que escribirlo. Este archivo te da ese método.

## El método en 90 minutos (para practicar)

Hazlo con cualquier repo de la lista de [11-plan-de-practica.md](11-plan-de-practica.md). Pon un cronómetro y escribe notas en un archivo aparte.

| Paso | Tiempo | Qué haces | Qué sale |
|---|---|---|---|
| 0. Objetivo | 2 min | Escribe una pregunta concreta: "¿cómo se crea un pedido?", "¿dónde se valida el login?" | Una frase que guía todo lo demás |
| 1. Orientación | 10 min | README, CONTRIBUTING, `docs/`, ADRs. Manifiestos (`package.json`, `go.mod`, `pyproject.toml`), scripts, `Makefile`, Dockerfile, CI | Cómo se ejecuta, cómo se prueba, qué stack usa |
| 2. Forma | 10 min | Árbol de carpetas a 2 niveles, líneas por lenguaje (`scc`), dónde está el grueso | Un mapa de módulos a mano alzada |
| 3. Entrypoints | 10 min | `main`, servidor HTTP, router, workers, CLI, cron | La lista de puertas de entrada |
| 4. Datos | 15 min | Esquema, migraciones, modelos/ORM, tipos del dominio | Las 5-10 entidades clave y sus relaciones |
| 5. Un camino entero | 25 min | Sigue una petición desde la ruta hasta la base de datos y vuelta | Un diagrama de secuencia con archivo:línea |
| 6. Tests | 10 min | Lee los tests del camino que seguiste | Las reglas de negocio explícitas y los casos borde |
| 7. Comprobación | 8 min | Haz un cambio mínimo (un log, un test nuevo) y ejecútalo | Prueba de que tu mapa mental es correcto |

Al terminar, deberías poder explicar en voz alta, en dos minutos, qué hace el sistema, por dónde entra una petición y dónde están los datos. Si no puedes, repite el paso 5 con otro camino.

---

### Orientarse antes de leer: README, manifiestos y cómo se ejecuta `Junior`

**Qué es.** La primera pasada no lee lógica: lee los archivos que describen el proyecto. El README dice qué promete, los manifiestos dicen de qué depende, los scripts y el CI dicen cómo se construye y se prueba de verdad.

**Por qué importa.** El CI es la documentación que no miente: si el README dice `npm test` pero el workflow ejecuta `pnpm turbo run test --filter=...`, manda el workflow. En diez minutos sabes el lenguaje, el framework, la base de datos, si es un monorepo y qué comandos usa el equipo. Sin eso, lees código sin contexto y te equivocas de capa.

**Cómo reconocerlo en el código.**
- `package.json` → campo `scripts`, `workspaces` (monorepo), dependencias que delatan el framework (`next`, `express`, `@nestjs/core`).
- `go.mod`, `pyproject.toml`, `pom.xml`/`build.gradle.kts`, `Cargo.toml`: lo mismo en otros ecosistemas.
- `docker-compose.yml`: qué servicios necesita (Postgres, Redis, colas). Es un diagrama de arquitectura en texto.
- `.github/workflows/*.yml`: los pasos reales de build, lint y test.
- `docs/adr/` o `docs/decisions/`: decisiones de arquitectura con su porqué.

**Lo que te preguntan.**
- *"Te doy acceso a un repo que no conoces. ¿Qué haces la primera hora?"* → Describe el método: objetivo concreto, archivos de orientación, cómo se ejecuta, entrypoints, modelo de datos, un camino entero, tests. Termina con "y lo ejecuto en local para confirmar".
- *"¿Cómo sabes qué versión del lenguaje o del runtime usa el proyecto?"* → `engines` en `package.json`, `.nvmrc`/`.tool-versions`, imagen base del Dockerfile, matriz del CI.

**Dónde estudiarlo.**
- [The Programmer's Brain (Manning)](https://www.manning.com/books/the-programmers-brain): libro sobre cómo procesa código el cerebro y técnicas para leer repos ajenos (de pago).
- [Code Reading, de Diomidis Spinellis](https://www.spinellis.gr/codereading/): el libro clásico sobre leer código ajeno, con ejemplos de proyectos open source reales (de pago).
- [The Architecture of Open Source Applications](https://aosabook.org/en/): los propios autores explican la arquitectura de proyectos conocidos. Léelo antes de abrir el repo para comparar (gratis).

---

### Encontrar los entrypoints y las rutas `Junior`

**Qué es.** Un entrypoint es el punto donde el sistema empieza a ejecutar tu código: la función `main`, el arranque del servidor HTTP, la definición de rutas, el consumidor de una cola, un comando de CLI o un job programado. Todo lo demás se llama desde ahí.

**Por qué importa.** Leer un repo por orden alfabético de carpetas es la forma más lenta de entenderlo. Desde los entrypoints sigues el flujo real y descartas el código muerto. Además, la lista de entrypoints es la superficie de ataque y de fallo: cada ruta pública es algo que validar, autenticar y monitorizar.

**Cómo reconocerlo en el código.**
- Node/TS: `"main"` o `"bin"` en `package.json`, `app.listen(`, `createServer(`, carpetas `app/` o `pages/` (Next.js usa el sistema de archivos como router), `@Controller` (NestJS).
- Python: `if __name__ == "__main__":`, `app = FastAPI()`, `urls.py` (Django), `[project.scripts]` en `pyproject.toml`.
- Go: `func main()` dentro de `cmd/<nombre>/main.go`, `http.HandleFunc`, `r.Get(` (chi).
- Java/Kotlin: `@SpringBootApplication`, `@RestController`, `@GetMapping`.
- Trabajo asíncrono: `cron`, `schedule`, `consumer`, `worker`, `queue`, `@Scheduled`.

Una búsqueda rápida: `rg -n "listen\(|HandleFunc|@(Get|Post)Mapping|@app\.(get|post)|router\.(get|post)"`.

**Lo que te preguntan.**
- *"¿Cómo encuentras todas las rutas HTTP de un servicio?"* → Buscar el registro del router o los decoradores; si el framework lo permite, imprimir la tabla de rutas (`flask routes`, Actuator en Spring, `php artisan route:list`); comprobar también los jobs y consumidores, que no son HTTP pero también son puertas de entrada.

**Dónde estudiarlo.**
- [ripgrep: guía de uso](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md): para localizar entrypoints con búsquedas como las de arriba (gratis).
- [RealWorld](https://github.com/gothinkster/realworld): la misma aplicación implementada en decenas de stacks; compara dónde vive el router en cada una (gratis).

---

### Leer el modelo de datos primero `Mid`

**Qué es.** El modelo de datos es el conjunto de entidades, campos y relaciones que el sistema guarda: tablas y migraciones, esquemas del ORM, tipos del dominio, mensajes de una cola. Leerlo antes que la lógica te dice qué es importante para el negocio.

**Por qué importa.** El código cambia cada semana; el esquema cambia poco y con cuidado. Si entiendes que un `Order` tiene muchas `OrderLine`, que `status` es un enum con cinco valores y que `deleted_at` existe (borrado lógico), la mitad de la lógica se explica sola. También es donde viven los errores más caros: una columna sin `NOT NULL`, una relación sin índice, un dinero guardado como `float`.

**Cómo reconocerlo en el código.**
- Carpetas `migrations/`, `db/`, `prisma/schema.prisma`, `models.py`, `entities/`, `*.sql`.
- Tipos del dominio en `types/`, `domain/`, `schemas/` (zod, pydantic).
- Señales a anotar: claves foráneas y su `ON DELETE`, columnas únicas, enums de estado (son máquinas de estados implícitas), campos de auditoría (`created_at`, `updated_by`), multi-tenancy (`tenant_id`, `organization_id` en todas las tablas).

**Lo que te preguntan.**
- *"¿Qué miras primero para entender un sistema CRUD grande?"* → El esquema: entidades, relaciones, restricciones y estados. Después, quién escribe en cada tabla.
- *"Ves una columna `status` de tipo texto libre. ¿Qué te preocupa?"* → Que no hay restricción de valores, que las transiciones no están controladas en un solo sitio y que habrá datos inconsistentes. Propones un enum o un `CHECK` y una función de transición única.

**Dónde estudiarlo.**
- [PostgreSQL: bloqueos explícitos](https://www.postgresql.org/docs/current/explicit-locking.html): para entender qué implica cada cambio de esquema que leas en una migración (gratis).
- [Use The Index, Luke](https://use-the-index-luke.com/): explica por qué ciertas claves y consultas necesitan índices; útil al leer un esquema (gratis).

---

### Seguir una petición de punta a punta `Mid`

**Qué es.** Elegir una acción concreta del usuario ("crear un pedido") y recorrer el código que la atiende, capa por capa: ruta, middleware, controlador, servicio, repositorio, base de datos, y el camino de vuelta con la respuesta y los efectos secundarios (eventos, emails, colas).

**Por qué importa.** Es la técnica que más rápido convierte un repo desconocido en uno familiar. Te enseña las convenciones del proyecto (dónde se valida, dónde se autoriza, cómo se manejan errores y transacciones) con un solo ejemplo, y las demás rutas suelen seguir el mismo patrón. Es también lo que te piden en una entrevista de debugging.

**Cómo reconocerlo en el código.** Anota cada salto con `archivo:línea` y una frase. Al terminar tendrás algo así:

```text
POST /orders
  routes/orders.ts:12        -> authMiddleware, validate(CreateOrderSchema)
  controllers/orders.ts:40   -> orderService.create(user, body)
  services/order.ts:88       -> abre transacción, calcula total, reserva stock
  repos/order.ts:23          -> INSERT orders, INSERT order_lines
  services/order.ts:120      -> emite "order.created" (cola) -- ¿fuera de la transacción?
  controllers/orders.ts:47   -> 201 + OrderDTO
```

La última pregunta de la anotación es el tipo de hallazgo que justifica la técnica.

Herramientas: "go to definition" del editor, un breakpoint en el controlador y avanzar con *step into*, o una traza distribuida si el sistema tiene OpenTelemetry.

**Lo que te preguntan.**
- *"Explícame cómo funciona el checkout de este repo."* → No describas carpetas: recorre una petición y nombra las decisiones (dónde valida, dónde abre la transacción, qué pasa si falla el pago).
- *"¿Cómo sigues una petición que cruza tres servicios?"* → Con el *trace id* en logs o trazas distribuidas, y leyendo los contratos (OpenAPI, protobuf) entre servicios.

**Dónde estudiarlo.**
- [OpenTelemetry: trazas](https://opentelemetry.io/docs/concepts/signals/traces/): qué son los *spans* y cómo una traza muestra el recorrido real de una petición (gratis).
- [VS Code: navegación de código](https://code.visualstudio.com/docs/editing/editingevolved): go to definition, peek, references y breadcrumbs, las herramientas para dar cada salto (gratis).

---

### Leer los tests como especificación `Mid`

**Qué es.** Los tests describen, en código ejecutable, qué se espera que haga el sistema y en qué casos. Un buen nombre de test (`rejects_refund_after_30_days`) es una regla de negocio escrita por alguien que la conocía.

**Por qué importa.** La documentación se queda vieja; un test que pasa en el CI está vigente por definición. Leer los tests te da los casos borde que al autor le preocuparon, los ejemplos de uso de una API y los límites del sistema. Y te dice qué *no* está probado, que es donde mirar primero cuando algo falla. Un aviso: con código generado por IA, los tests también pueden ser generados y no probar nada (ver [05-leer-codigo-generado-por-ia.md](05-leer-codigo-generado-por-ia.md)).

**Cómo reconocerlo en el código.**
- Busca primero los tests de integración o *end-to-end*: describen comportamiento completo.
- Lee los nombres de los `describe`/`it` o las funciones `test_*` sin leer el cuerpo: es un índice de reglas.
- Fixtures y factories (`fixtures/`, `factories.py`, `seed.ts`): muestran datos realistas.
- Señales de alarma: tests marcados `skip`/`xfail` desde hace meses, carpetas de tests casi vacías para módulos críticos, todo mockeado.

**Lo que te preguntan.**
- *"No hay documentación. ¿Cómo entiendes qué debe hacer este módulo?"* → Tests, después ejemplos de uso con "find references", después el historial de commits.
- *"¿Qué te dice que un módulo tenga muchos tests de unidad y ninguno de integración?"* → Que las piezas funcionan solas pero nadie comprueba que encajan; los bugs estarán en los bordes entre módulos.

**Dónde estudiarlo.**
- [The Practical Test Pyramid (martinfowler.com)](https://martinfowler.com/articles/practical-test-pyramid.html): tipos de tests y qué garantiza cada uno; te ayuda a juzgar lo que lees (gratis).
- [Software Engineering at Google, libro online](https://abseil.io/resources/swe-book): los capítulos de testing explican cómo un equipo grande usa los tests como contrato (gratis).

---

### Mapear módulos, dependencias y zonas calientes `Mid`

**Qué es.** Construir un mapa de qué módulos existen, quién depende de quién y qué partes cambian más. Tres capas: tamaño (dónde está el código), dependencias (cómo se conecta) e historial (qué se toca a menudo).

**Por qué importa.** Te dice dónde invertir tu tiempo de lectura. Un módulo grande que nadie toca desde hace tres años puede esperar; un archivo mediano que cambia cada semana y del que dependen veinte módulos es donde vivirán los bugs y los conflictos. Las dependencias circulares y las capas que se saltan (el controlador que llama directo a SQL) son decisiones de diseño que tienes que conocer antes de aceptar un cambio.

**Cómo reconocerlo en el código.**
- Tamaño por lenguaje y carpeta: `scc` o `tokei`.
- Grafo de imports: `dependency-cruiser` o `madge` en JS/TS, `go mod graph` y `go list -deps` en Go, `pipdeptree` en Python.
- Archivos que más cambian en el último año:

```bash
git log --since="1 year ago" --format= --name-only \
  | grep -v '^$' | sort | uniq -c | sort -rn | head -20
```

Cruza esa lista con la complejidad: archivo grande + muchos cambios = *hotspot*.

**Lo que te preguntan.**
- *"¿Cómo decides qué partes de un sistema legacy refactorizar primero?"* → Hotspots: cruzar frecuencia de cambio con complejidad; el código feo que nadie toca no es prioritario.
- *"¿Cómo detectas que la arquitectura en capas no se respeta?"* → Reglas de dependencias en CI (dependency-cruiser, ArchUnit) o buscando imports prohibidos con `rg`.

**Dónde estudiarlo.**
- [Your Code as a Crime Scene, 2.ª ed. (Pragmatic Bookshelf)](https://pragprog.com/titles/atcrime2/your-code-as-a-crime-scene-second-edition/): análisis del historial de git para encontrar hotspots y acoplamientos (de pago).
- [dependency-cruiser](https://github.com/sverweij/dependency-cruiser): valida y dibuja dependencias en JS/TS; permite convertir reglas de arquitectura en checks de CI (gratis).
- [scc](https://github.com/boyter/scc): cuenta líneas y estima complejidad por lenguaje en segundos (gratis).

---

### Las preguntas que te haces mientras lees `Senior`

**Qué es.** Leer bien no es pasar la vista por las líneas: es hacerle preguntas al código y buscar la respuesta. Un lector senior tiene una lista mental fija que aplica a cualquier repo.

**Por qué importa.** Las preguntas convierten la lectura pasiva en búsqueda activa y te protegen de la carga cognitiva: en vez de intentar retener todo, retienes respuestas. Son también lo que distingue una explicación senior en una entrevista ("aquí la transacción no cubre el envío del evento") de una junior ("esta función crea el pedido").

**Cómo reconocerlo en el código.** La lista, agrupada:
- **Propósito:** ¿qué problema resuelve esto? ¿quién lo llama? ¿qué pasaría si lo borro?
- **Datos:** ¿de dónde viene cada valor? ¿quién más lo escribe? ¿puede ser `null`, vacío, enorme o negativo?
- **Errores:** ¿qué pasa si esta llamada falla o tarda 30 segundos? ¿quién se entera?
- **Estado y concurrencia:** ¿qué estado compartido hay? ¿qué pasa si esto se ejecuta dos veces a la vez, o dos veces seguidas (idempotencia)?
- **Fronteras:** ¿dónde se valida la entrada? ¿dónde se comprueba el permiso? ¿qué sale del sistema (logs, eventos, respuestas) y lleva datos sensibles?
- **Historia:** ¿por qué está escrito así y no de la forma obvia? (Ver [03-arqueologia-con-git.md](03-arqueologia-con-git.md).)

Técnicas de *The Programmer's Brain* que ayudan: buscar *beacons* (nombres y patrones que delatan la intención, como `retry`, `cache`, `lock`), resumir cada función en una frase al margen y dibujar el grafo de llamadas cuando el flujo no te cabe en la cabeza.

**Lo que te preguntan.**
- *"¿Qué buscas cuando lees código que va a producción?"* → Datos de entrada sin validar, errores que se tragan, operaciones no idempotentes que se reintentan, estado compartido, permisos.
- *"¿Cómo lees código cuando la memoria no te da para todo?"* → Notas externas, diagramas, resumir por función, limitar el alcance con una pregunta concreta.

**Dónde estudiarlo.**
- [The Programmer's Brain (Manning)](https://www.manning.com/books/the-programmers-brain): capítulos sobre memoria de trabajo, *chunking* y ejercicios de lectura (de pago).
- [A Philosophy of Software Design (Stanford)](https://web.stanford.edu/~ouster/cgi-bin/book.php): vocabulario para juzgar complejidad (módulos profundos, información filtrada entre capas) (de pago).

---

### Usar un agente de IA para leer sin delegar el entendimiento `Mid`

**Qué es.** Pedirle a un agente (Claude Code, Copilot, Cursor u otro) que te explique un repo, te resuma un módulo o te encuentre dónde se hace algo. Es un acelerador de lectura, no un sustituto: la explicación es una hipótesis hasta que la compruebas en el código.

**Por qué importa.** En 2026 es la forma más rápida de obtener un primer mapa. El riesgo es que el agente describa cómo *suele* funcionar un sistema de ese tipo en lugar de cómo funciona *este*, con nombres de funciones plausibles que no existen. Si repites esa explicación en una revisión o en una entrevista sin verificarla, respondes por algo que no has leído.

**Cómo reconocerlo en el código.** Reglas de uso:
- Pide siempre referencias concretas: "responde con archivo:línea para cada afirmación". Abre cada referencia.
- Haz preguntas cerradas y comprobables ("¿dónde se comprueba que el usuario es dueño del pedido?") en vez de abiertas ("explícame el repo").
- Contrasta con una fuente independiente: un test, un breakpoint, un `rg`.
- Desconfía de las respuestas sin dudas: un repo real tiene rarezas, y un resumen que no menciona ninguna probablemente no lo ha leído entero.

**Lo que te preguntan.**
- *"¿Usas IA para entender código? ¿Cómo sabes que la explicación es correcta?"* → Sí, para el primer mapa; verifico cada afirmación importante en el código, con tests o con el debugger, y me fío más de lo que ejecuto que de lo que leo.

**Dónde estudiarlo.**
- [Claude Code: best practices (Anthropic)](https://www.anthropic.com/engineering/claude-code-best-practices): incluye el uso del agente para explorar y entender un código antes de cambiarlo (gratis).
- [Hallucinations in code are the least dangerous form of LLM mistakes (Simon Willison)](https://simonwillison.net/2025/Mar/2/hallucinations-in-code/): por qué hay que ejecutar y probar lo que produce un modelo, no solo leerlo (gratis).

# 12 · Frameworks del ecosistema

No te van a pedir que escribas un framework de memoria, pero sí que leas un repositorio que no conoces y te orientes en minutos. Si sabes qué es cada framework y cómo organiza el código, sabes dónde buscar las rutas, los middlewares, la validación y el acceso a datos que genere la IA. Versiones a finales de 2026: cambian rápido, así que comprueba la documentación oficial antes de citar números.

---

### Cómo leer un framework que no conoces `Junior`

**Qué es.** Todos los frameworks web resuelven lo mismo: arrancar un servidor, enrutar, encadenar middlewares, parsear y validar entradas, inyectar dependencias, hablar con la base de datos y manejar errores. Lo que cambia es el estilo: **minimalistas** (Express, Hono, Flask, el `net/http` de Go: tú eliges las piezas) frente a **con opiniones** o "baterías incluidas" (NestJS, Django, Spring Boot, Laravel, Rails: estructura, ORM, autenticación y convenciones ya decididas).

**Por qué importa.** En un framework con opiniones, buena parte del comportamiento ocurre por convención o por decoradores, sin una llamada explícita: si no conoces la convención, no ves dónde se valida o se autoriza. En uno minimalista, todo es explícito pero cada proyecto lo organiza a su manera. Orden de lectura que funciona en todos: punto de entrada → registro de middlewares → rutas → un controlador → su servicio → el acceso a datos → configuración y variables de entorno.

**Cómo reconocerlo en el código.** `package.json`, `pyproject.toml`, `go.mod`, `pom.xml`/`build.gradle` dicen qué framework es. Los nombres de carpetas (`controllers/`, `modules/`, `apps/`, `cmd/`, `internal/`) dicen qué estilo sigue.

**Lo que te preguntan.**
- *"Te doy un repositorio que no conoces. ¿Cómo lo abordas?"* Leer el README y el fichero de dependencias, arrancarlo, seguir una petición de punta a punta, mirar los tests para entender el comportamiento esperado y la configuración de CI y despliegue.

**Dónde estudiarlo.**
- [roadmap.sh: Backend Developer](https://roadmap.sh/backend): mapa visual de lenguajes, frameworks y conceptos de backend, gratis. Útil para situar cada pieza.

---

### Node.js y TypeScript: Express, Fastify, NestJS y Hono `Junior`

**Qué es.**
- **Express**: el veterano minimalista. La versión 5 es la estable desde finales de 2024 (maneja errores de funciones `async` sin envoltorios). Lo verás en muchísimo código existente.
- **Fastify**: minimalista y centrado en rendimiento, con validación y serialización por JSON Schema integradas y un sistema de *plugins* con encapsulación.
- **NestJS**: con opiniones, inspirado en Angular: módulos, controladores, proveedores, inyección de dependencias y decoradores (`@Controller`, `@Get`, `@Injectable`). Por debajo usa Express o Fastify. Habitual en equipos grandes y empresas.
- **Hono**: pequeño y basado en estándares web (`Request`/`Response`), corre igual en Node, Bun, Deno, Cloudflare Workers y otros entornos *edge*.

**Por qué importa.** Saber leer el ciclo de vida de cada uno: en Express y Hono, middlewares en orden; en Fastify, *hooks* (`onRequest`, `preHandler`...) y *plugins*; en NestJS, la cadena de *guards* (autorización), *pipes* (validación y transformación), *interceptors* y *exception filters*. Un error común al revisar NestJS es creer que una ruta está protegida porque el módulo tiene un *guard*, cuando no está registrado de forma global ni en ese controlador.

**Cómo reconocerlo en el código.** `app.use(...)` y `app.get(...)` (Express/Hono); `fastify.register(...)` y esquemas en las rutas (Fastify); decoradores y ficheros `*.module.ts`, `*.controller.ts`, `*.service.ts` (NestJS).

**Lo que te preguntan.**
- *"¿Express o NestJS para un proyecto nuevo con cinco equipos?"* NestJS aporta estructura común e inyección de dependencias, lo que ayuda a que muchos equipos escriban igual; Express o Hono son más ligeros y flexibles para servicios pequeños.

**Dónde estudiarlo.**
- [Express](https://expressjs.com/): documentación oficial.
- [Fastify: Lifecycle](https://fastify.dev/docs/latest/Reference/Lifecycle/): el orden de *hooks* de una petición en Fastify.
- [NestJS: Middleware](https://docs.nestjs.com/middleware): punto de entrada a la documentación; desde ahí, *guards*, *pipes* e *interceptors* explican el ciclo de vida.
- [Hono](https://hono.dev/): documentación oficial, corta y con ejemplos por entorno de ejecución.

---

### Python: FastAPI y Django `Junior`

**Qué es.**
- **FastAPI**: framework asíncrono que usa los *type hints* de Python y Pydantic para validar entradas, serializar salidas y generar OpenAPI automáticamente. Las dependencias se declaran con `Depends()`. Muy usado en APIs y en servicios de IA.
- **Django**: el "baterías incluidas" de Python: ORM, migraciones, panel de administración, autenticación, formularios y plantillas. Las APIs se suelen hacer con Django REST Framework o Django Ninja. Desde Django 6.0 trae además un marco integrado para tareas en segundo plano.

**Por qué importa.** En FastAPI la validación está en la firma de la función: si el parámetro está tipado con un modelo Pydantic, se valida solo; si recibe un `dict`, no. Cuidado con mezclar código bloqueante (un driver síncrono) dentro de rutas `async def`: bloquea el bucle de eventos. En Django, el ORM y sus *lazy querysets* son la fuente típica de N+1 (ver [08-bases-de-datos.md](08-bases-de-datos.md)), y los permisos viven en *middlewares*, decoradores o clases de permisos de DRF.

**Cómo reconocerlo en el código.** `@app.get("/items/{id}")` con modelos `BaseModel` (FastAPI); `settings.py`, `urls.py`, `models.py`, `views.py` y carpetas de *apps* (Django).

**Lo que te preguntan.**
- *"¿FastAPI o Django?"* FastAPI para APIs ligeras, asíncronas y con OpenAPI automático. Django cuando quieres panel de administración, autenticación y ORM integrados y un producto web completo rápido.

**Dónde estudiarlo.**
- [FastAPI](https://fastapi.tiangolo.com/): documentación oficial con tutorial paso a paso, muy clara.
- [Django](https://www.djangoproject.com/): web oficial; el tutorial de la documentación es el mejor punto de entrada.
- [Django REST Framework](https://www.django-rest-framework.org/): la librería estándar para APIs en Django.

---

### Go y Java/Spring `Mid`

**Qué es.**
- **Go**: muchos servicios usan solo la librería estándar `net/http`, que desde Go 1.22 admite rutas con método y comodines (`GET /orders/{id}`); otros usan *routers* ligeros como chi o Gin. El código es explícito: errores devueltos como valores (`if err != nil`), `context.Context` para cancelación y *timeouts*, *goroutines* para concurrencia.
- **Java con Spring Boot**: el estándar en grandes empresas. Anotaciones (`@RestController`, `@Service`, `@Repository`, `@Transactional`), inyección de dependencias, Spring Data para acceso a datos y Spring Security para autenticación. Spring Boot 4 (sobre Spring Framework 7) salió en noviembre de 2025. Kotlin se usa a menudo con Spring.

**Por qué importa.** En Go, al revisar, mira que cada error se maneje (no `_ = err`), que el `context` se propague hasta las llamadas a base de datos y HTTP, y que las *goroutines* no se queden colgadas. En Spring, mucho comportamiento es implícito: `@Transactional` solo funciona en llamadas que pasan por el *proxy* de Spring (una llamada interna dentro de la misma clase no abre transacción), y la configuración de seguridad decide qué rutas están abiertas.

**Cómo reconocerlo en el código.** `go.mod`, `cmd/`, `internal/`, `http.HandleFunc` o `r.Get(...)` (Go); `pom.xml` o `build.gradle`, `application.yml`, clases anotadas (Spring).

**Lo que te preguntan.**
- *"¿Por qué `@Transactional` no hace rollback en este método?"* Causas típicas: se llama desde la misma clase (no pasa por el *proxy*), el método no es público, o la excepción es *checked* y por defecto no provoca rollback.
- *"¿Para qué sirve `context.Context` en Go?"* Para propagar cancelación, plazos y valores de la petición a todas las operaciones que dependen de ella: si el cliente se va, se cancelan las consultas en curso.

**Dónde estudiarlo.**
- [Go: Routing Enhancements for Go 1.22](https://go.dev/blog/routing-enhancements): el artículo oficial sobre los patrones de rutas de la librería estándar.
- [Go: paquete `net/http`](https://pkg.go.dev/net/http): referencia oficial.
- [Spring Boot](https://spring.io/projects/spring-boot): página oficial del proyecto, con guías de inicio.
- [Spring Framework: Spring Web MVC](https://docs.spring.io/spring-framework/reference/web/webmvc.html): cómo procesa Spring una petición web.

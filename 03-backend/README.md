# 03 · Backend: todo lo que te preguntan

Este capítulo recorre lo que sale en casi cualquier entrevista de backend y en casi cualquier revisión de código de servidor: el viaje de una petición, HTTP, el diseño de APIs, la autenticación, los datos sensibles, los webhooks y los pagos, el trabajo asíncrono, las bases de datos, la caché, el escalado y las defensas que hacen que un servicio aguante. En 2026 un agente te escribe el *endpoint*, la migración y el *worker* en minutos. Lo que no hace por ti es decidir si ese `POST` necesita *idempotency key*, si la migración bloquea una tabla de 50 millones de filas o si el webhook se puede falsificar. Cada tema está escrito para que sepas leer ese código, encontrar lo que falta y defender la decisión.

## Índice

| Archivo | Qué cubre |
| --- | --- |
| [01-viaje-de-una-peticion.md](01-viaje-de-una-peticion.md) | DNS, *reverse proxy* y TLS, balanceador, router, middleware, controlador, servicio y repositorio |
| [02-http.md](02-http.md) | Versiones de HTTP, métodos e idempotencia, códigos de estado (401/403, 400/422, 409, 429, 502/503/504), cabeceras, CORS, cookies |
| [03-diseno-de-apis.md](03-diseno-de-apis.md) | REST, versionado, paginación cursor vs offset, errores RFC 9457, OpenAPI, GraphQL, gRPC, WebSockets vs SSE vs long polling |
| [04-autenticacion-y-autorizacion.md](04-autenticacion-y-autorizacion.md) | Authn vs authz, hashing de contraseñas, sesiones vs JWT, access + refresh tokens, OAuth 2.0/2.1 y OIDC, passkeys y MFA, RBAC/ABAC/ReBAC |
| [05-datos-sensibles.md](05-datos-sensibles.md) | PCI DSS y por qué delegar en Stripe, RGPD, cifrado en tránsito y en reposo, secretos |
| [06-webhooks-y-pagos.md](06-webhooks-y-pagos.md) | Verificación de firma, duplicados y orden, flujo de pago con PaymentIntents, emitir webhooks propios |
| [07-trabajo-asincrono.md](07-trabajo-asincrono.md) | Event loop y async/await, cron, colas y workers, backoff y DLQ, pub/sub y streams, outbox |
| [08-bases-de-datos.md](08-bases-de-datos.md) | SQL vs NoSQL, índices, ACID y aislamiento, bloqueo optimista vs pesimista, N+1, ORM y SQL injection, migraciones expand/contract, pooling, Redis |
| [09-cache.md](09-cache.md) | Caché HTTP y CDN, cache-aside / write-through / write-behind, invalidación y TTL, cache stampede |
| [10-stateless-y-escalado.md](10-stateless-y-escalado.md) | Stateless vs stateful, sesiones con varias instancias, estado en memoria y afinidad |
| [11-robustez.md](11-robustez.md) | Validación en el borde, manejo de errores, logs estructurados, timeouts, retries e idempotency keys, rate limiting, tests deterministas |
| [12-frameworks.md](12-frameworks.md) | Cómo leer un framework; Express, Fastify, NestJS, Hono, FastAPI, Django, Go y Spring |

El diseño de sistemas a gran escala (réplicas, *sharding*, microservicios, colas a millones de mensajes) tiene su propio capítulo: [06-system-design](../06-system-design/).

## Si solo tienes una semana

1. **Día 1:** [01-viaje-de-una-peticion.md](01-viaje-de-una-peticion.md) y [02-http.md](02-http.md). Practica contar en voz alta qué pasa desde el clic hasta la base de datos, y la tabla de códigos de estado.
2. **Día 2:** [04-autenticacion-y-autorizacion.md](04-autenticacion-y-autorizacion.md): hashing, sesiones vs JWT, refresh tokens y el fallo de autorización por objeto (BOLA).
3. **Día 3:** [08-bases-de-datos.md](08-bases-de-datos.md): índices, transacciones, N+1 y migraciones sin parada. Haz un `EXPLAIN ANALYZE` de verdad.
4. **Día 4:** [06-webhooks-y-pagos.md](06-webhooks-y-pagos.md) y [07-trabajo-asincrono.md](07-trabajo-asincrono.md): el flujo de pago con Stripe de principio a fin y por qué todo lo asíncrono tiene que ser idempotente.
5. **Día 5:** [11-robustez.md](11-robustez.md): validación en el borde, timeouts, retries con idempotency keys y rate limiting.
6. **Día 6:** [09-cache.md](09-cache.md) y [10-stateless-y-escalado.md](10-stateless-y-escalado.md).
7. **Día 7:** responde la autoevaluación de abajo sin mirar. Repasa solo lo que fallaste.

## Autoevaluación

Si puedes responder a todas sin consultar, dominas el capítulo.

1. Un usuario ve un 504 al pagar. Recorre las capas por las que pasa la petición y di qué miras en cada una.
2. ¿Qué diferencia hay entre 401 y 403, entre 400 y 422, y entre 502, 503 y 504? Pon un ejemplo de cada uno.
3. ¿Por qué `POST` no es idempotente y cómo haces que un `POST /payments` se pueda reintentar sin cobrar dos veces?
4. Tu listado paginado con `OFFSET` tarda segundos en las páginas altas. ¿Por qué, y cómo lo rediseñas?
5. Un juego multijugador por turnos necesita avisar a todos los jugadores cuando alguien mueve. ¿WebSocket, SSE + `POST` o long polling? Justifica y di qué cambia al pasar de una instancia a varias.
6. ¿Cómo guardas contraseñas y por qué no vale SHA-256 con sal?
7. Sesiones en cookie frente a JWT: ¿cómo cierras la sesión de un usuario en cada caso? ¿Para qué sirve rotar el refresh token?
8. Un endpoint tiene middleware de login y devuelve `findById(req.params.id)`. ¿Qué vulnerabilidad tiene y cómo se llama?
9. Explica el flujo de pago con PaymentIntents. ¿En qué momento exacto marcas el pedido como pagado y por qué no antes?
10. Te llegan webhooks duplicados y desordenados. ¿Cómo haces el procesamiento idempotente y robusto al orden?
11. Guardas un pedido y publicas un evento en una cola; a veces llegan eventos de pedidos que no existen. ¿Qué pasa y qué patrón lo resuelve?
12. Dos personas compran la última unidad a la vez. Da dos soluciones distintas (una optimista, una pesimista o atómica).
13. Hay que renombrar una columna en una tabla enorme sin parar el servicio. Describe los pasos.
14. ¿Cache-aside o write-through para un catálogo de productos? ¿Qué es un cache stampede y cómo lo evitas?
15. Si usas TypeScript, ¿por qué necesitas validar los datos de entrada con Zod o similar?

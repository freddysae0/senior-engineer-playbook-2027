# 02 · HTTP

HTTP es el idioma de casi todo backend. La IA genera rutas y respuestas sin dudar, pero a menudo con el método o el código de estado equivocado. Tú tienes que saber cuál toca y por qué, porque de eso dependen las cachés, los reintentos y los clientes que consumen tu API.

---

### Anatomía de una petición y versiones de HTTP `Junior`

**Qué es.** Una petición tiene método, ruta, cabeceras y, opcionalmente, cuerpo. Una respuesta tiene código de estado, cabeceras y cuerpo. HTTP/1.1 es texto sobre TCP, una petición por conexión a la vez. HTTP/2 multiplexa muchas peticiones en una conexión con tramas binarias. HTTP/3 hace lo mismo sobre QUIC (UDP), lo que evita que un paquete perdido bloquee todas las peticiones.

**Por qué importa.** Explica decisiones que ves en la infraestructura: por qué ya no hace falta juntar todos los JS en un fichero, por qué gRPC exige HTTP/2, por qué una CDN mejora la latencia en móviles. La semántica (métodos, códigos, cabeceras) es la misma en las tres versiones y está definida en RFC 9110.

**Cómo reconocerlo en el código.** `listen 443 ssl http2;` o `quic` en Nginx; clientes HTTP configurados con `http2: true`; herramientas como `curl -v` mostrando `HTTP/2 200`.

**Lo que te preguntan.**
- *"¿Qué mejora HTTP/2 sobre HTTP/1.1?"* Multiplexación en una sola conexión, compresión de cabeceras y priorización. HTTP/3 elimina además el bloqueo de cabeza de línea de TCP.

**Dónde estudiarlo.**
- [MDN: Evolution of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Evolution_of_HTTP): historia corta de HTTP/0.9 a HTTP/3.
- [High Performance Browser Networking](https://hpbn.co/): libro de Ilya Grigorik, gratis online. Algo antiguo en HTTP/3, pero sigue siendo la mejor explicación de TCP, TLS y HTTP/2.

---

### Métodos, seguridad e idempotencia `Junior`

**Qué es.** Un método es *seguro* si no cambia estado (`GET`, `HEAD`, `OPTIONS`). Es *idempotente* si repetirlo deja el servidor igual que hacerlo una vez (`GET`, `PUT`, `DELETE`, y los seguros). `POST` no es idempotente: dos `POST /payments` pueden crear dos cobros. `PATCH` no lo es por definición, aunque puede serlo según cómo lo implementes.

**Por qué importa.** Las redes fallan y los clientes, proxies y librerías reintentan. Un reintento de un método idempotente es inofensivo; uno de `POST` puede duplicar un pedido. Por eso en operaciones críticas se añade una *idempotency key* (ver [11-robustez.md](11-robustez.md)). Además, las cachés y los *prefetch* de los navegadores asumen que `GET` no tiene efectos: un `GET /logout` o `GET /delete?id=3` es un bug.

**Cómo reconocerlo en el código.** Rutas `GET` que escriben en la base de datos; `DELETE` que devuelve error la segunda vez (está bien devolver 404, el estado del servidor no cambia); `PUT` que en realidad suma (`stock = stock + 1`), lo que rompe la idempotencia.

**Lo que te preguntan.**
- *"¿Diferencia entre PUT y PATCH?"* `PUT` reemplaza el recurso entero con lo que envías; `PATCH` aplica cambios parciales.
- *"¿Es DELETE idempotente si la segunda vez devuelve 404?"* Sí. La idempotencia habla del estado del servidor, no del código de respuesta.

**Dónde estudiarlo.**
- [MDN: HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods): cada método con su semántica.
- [MDN: Idempotent](https://developer.mozilla.org/en-US/docs/Glossary/Idempotent): definición corta con ejemplos.
- [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110): la especificación vigente; las secciones de métodos y códigos de estado se leen bien.

---

### Códigos de estado que importan `Junior`

**Qué es.** Tres cifras que resumen el resultado. 2xx éxito, 3xx redirección, 4xx error del cliente (no reintentes igual), 5xx error del servidor (puede tener sentido reintentar).

**Por qué importa.** Los clientes, los balanceadores, las alertas y los reintentos automáticos deciden con el código. Un error de validación devuelto como `200 { ok: false }` rompe los dashboards; un 500 por datos inválidos dispara alertas falsas.

Los que tienes que saber y los que se confunden:

| Código | Cuándo |
| --- | --- |
| 200 / 201 / 204 | OK / creado (con `Location`) / OK sin cuerpo |
| 301 / 302 / 304 | Movido permanente / temporal / no ha cambiado (caché válida) |
| **400 vs 422** | 400: la petición está mal formada (JSON roto, tipo incorrecto). 422 (*Unprocessable Content*): se entiende, pero no pasa las reglas (email repetido, fecha en el pasado). Muchas APIs usan 400 para ambos; lo importante es ser coherente. |
| **401 vs 403** | 401: no sé quién eres (falta o caducó la credencial; debe ir con `WWW-Authenticate`). 403: sé quién eres y no puedes. |
| 404 | No existe, o no quieres revelar que existe a quien no tiene permiso. |
| **409** | Conflicto con el estado actual: versión desactualizada, recurso duplicado, transición inválida. |
| **429** | Demasiadas peticiones; acompáñalo de `Retry-After`. |
| 500 | Bug no controlado en tu código. |
| **502 vs 503 vs 504** | 502: el proxy recibió una respuesta inválida del servidor de detrás (la app se cayó o cerró la conexión). 503: el servicio no está disponible ahora (mantenimiento, sobrecarga); admite `Retry-After`. 504: el proxy se cansó de esperar a la app. |

**Cómo reconocerlo en el código.** Un manejador de errores central que traduce excepciones del dominio a códigos (`NotFoundError → 404`, `ConflictError → 409`). Señal de alarma: `catch (e) { res.status(500) }` para todo, o `res.json({ error })` sin código.

**Lo que te preguntan.**
- *"¿401 o 403 si un usuario logueado intenta ver el pedido de otro?"* 403, o 404 si no quieres confirmar que ese pedido existe.
- *"Te salta un pico de 504. ¿Qué miras?"* Que la app esté tardando más que el *timeout* del proxy: consultas lentas, una dependencia externa colgada, el *pool* de conexiones agotado.

**Dónde estudiarlo.**
- [MDN: HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status): lista completa con una página por código.
- [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585): define 428, 429, 431 y 511; corta.

---

### Cabeceras que tienes que reconocer `Mid`

**Qué es.** Metadatos de la petición o respuesta. Las que más aparecen al leer un backend: `Content-Type` y `Accept` (formato), `Authorization` (credencial), `Cookie`/`Set-Cookie`, `Cache-Control`, `ETag` + `If-None-Match` (caché condicional), `If-Match` (control de concurrencia), `Location` (dónde está lo creado), `Retry-After`, `X-Forwarded-For`/`Forwarded`, `Idempotency-Key`, y las de seguridad: `Strict-Transport-Security`, `Content-Security-Policy`, `X-Content-Type-Options`.

**Por qué importa.** Muchos bugs de producción son de cabeceras: una respuesta privada cacheada por la CDN porque faltaba `Cache-Control: private`, un cliente que no parsea JSON porque llegó `text/html`, un login que no funciona porque la cookie no tiene los atributos correctos.

**Cómo reconocerlo en el código.** Librerías como `helmet` (Node) o middlewares de seguridad del framework; `ETag` generados por el servidor; respuestas `201` que incluyen `Location`.

**Lo que te preguntan.**
- *"¿Cómo evitas que dos usuarios se pisen al editar el mismo documento por API?"* Devuelves un `ETag` con la versión y exiges `If-Match` en el `PUT`; si no coincide, 412 *Precondition Failed* (o 409, según la API).

**Dónde estudiarlo.**
- [MDN: HTTP headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers): referencia agrupada por función.

---

### CORS `Mid`

**Qué es.** *Cross-Origin Resource Sharing*. El navegador, por la *same-origin policy*, impide que JavaScript de `app.com` lea respuestas de `api.otro.com` salvo que el servidor lo permita con cabeceras `Access-Control-Allow-*`. Para peticiones "no simples" (JSON, cabeceras propias, `PUT`/`DELETE`), el navegador manda antes un *preflight* `OPTIONS`.

**Por qué importa.** CORS lo aplica el navegador, no el servidor: no protege tu API de `curl` ni de otro backend. Su función es proteger al usuario. El error clásico es "arreglarlo" con `Access-Control-Allow-Origin: *` junto con credenciales (no funciona) o reflejar cualquier `Origin` que llegue con `Allow-Credentials: true` (eso sí funciona, y abre la API a cualquier web).

**Cómo reconocerlo en el código.** `cors({ origin: [...] })` en Express/Hono, `CORSMiddleware` en FastAPI, configuración en Nginx. Revisa que la lista de orígenes sea explícita.

**Lo que te preguntan.**
- *"El front da error de CORS pero con Postman funciona. ¿Por qué?"* Postman no es un navegador y no aplica la *same-origin policy*. Hay que configurar el servidor para ese origen, y responder bien al *preflight*.
- *"¿CORS protege mi API?"* No. Protege a usuarios del navegador. La API se protege con autenticación y autorización.

**Dónde estudiarlo.**
- [MDN: Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS): la explicación de referencia, con diagramas del *preflight*.

---

### Cookies `Mid`

**Qué es.** Datos que el servidor pide guardar al navegador con `Set-Cookie` y que el navegador devuelve automáticamente en cada petición a ese dominio. Atributos clave: `HttpOnly` (JavaScript no la lee), `Secure` (solo HTTPS), `SameSite` (`Strict`, `Lax` o `None`: cuándo se envía en peticiones desde otro sitio), `Domain`, `Path`, `Max-Age`/`Expires`.

**Por qué importa.** Son el transporte habitual de la sesión. Como se envían solas, abren la puerta al CSRF (otra web provoca una petición con tu cookie). `SameSite=Lax`, que los navegadores aplican por defecto si no se indica, corta la mayoría de casos; para formularios críticos se añade un token anti-CSRF. `HttpOnly` evita que un XSS robe la sesión.

**Cómo reconocerlo en el código.** `res.cookie('sid', id, { httpOnly: true, secure: true, sameSite: 'lax' })`. Señal de alarma: tokens de sesión guardados en `localStorage` sin motivo, o cookies de sesión sin `HttpOnly`.

**Lo que te preguntan.**
- *"¿Dónde guardas el token en una SPA, cookie o localStorage?"* Cookie `HttpOnly` + `Secure` + `SameSite`: el JavaScript no la puede leer, así que un XSS no se la lleva. `localStorage` es accesible para cualquier script de la página.
- *"¿Qué es CSRF y cómo lo evitas?"* Una petición forzada desde otro sitio que aprovecha que el navegador manda tus cookies. `SameSite`, tokens anti-CSRF y no usar `GET` para cambiar estado.

**Dónde estudiarlo.**
- [MDN: Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies): atributos y ejemplos.
- [web.dev: SameSite cookies explained](https://web.dev/articles/samesite-cookies-explained): qué hace cada valor de `SameSite`.
- [OWASP: CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html): defensas recomendadas, en orden de preferencia.

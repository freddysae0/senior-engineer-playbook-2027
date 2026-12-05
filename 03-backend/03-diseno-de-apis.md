# 03 · Diseño de APIs

Una API es un contrato que otros van a usar durante años. La IA te genera los *endpoints* en segundos; lo que no decide bien sola es la forma del contrato: cómo se pagina, cómo se versiona, cómo se devuelven los errores y qué protocolo encaja con el problema. Eso es lo que te van a pedir que defiendas.

---

### REST bien hecho `Junior`

**Qué es.** Un estilo de API sobre HTTP en el que expones **recursos** (sustantivos: `/orders`, `/orders/42/items`) y usas los métodos HTTP como verbos. El modelo de madurez de Richardson lo resume en niveles: un solo endpoint para todo (nivel 0), recursos (1), métodos y códigos HTTP correctos (2) e hipermedia (3, poco usado en la práctica).

**Por qué importa.** Una API REST coherente se entiende sin leer la documentación: si existe `GET /orders/42`, adivinas `DELETE /orders/42`. Las acciones que no encajan en CRUD (`cancelar`, `reembolsar`) se modelan como sub-recurso (`POST /orders/42/cancellation`) o como acción explícita (`POST /orders/42:cancel`, estilo Google). Lo importante es elegir una convención y mantenerla.

**Cómo reconocerlo en el código.** Rutas con verbos (`/getOrders`, `/createUser`) indican RPC disfrazado de REST. Respuestas `200` con `{"error": ...}` indican que no se usan los códigos HTTP.

**Lo que te preguntan.**
- *"Diseña la API de un carrito de compra."* Recursos (`/carts/{id}`, `/carts/{id}/items`), métodos, códigos (201 al añadir, 409 si no hay stock), qué es idempotente y qué necesita *idempotency key* (el checkout).
- *"¿Cómo modelas una acción como 'aprobar factura'?"* Como cambio de estado (`PATCH` del campo `status`) si es simple, o como recurso/acción propia si tiene reglas y efectos (`POST /invoices/{id}/approval`).

**Dónde estudiarlo.**
- [Martin Fowler: Richardson Maturity Model](https://martinfowler.com/articles/richardsonMaturityModel.html): los niveles de REST explicados con un ejemplo.
- [Google AIP](https://google.aip.dev/): las guías de diseño de APIs de Google. Opinadas y muy completas: recursos, métodos estándar y personalizados, nombres.
- [OWASP: REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html): lo mínimo de seguridad que toda API REST debería cumplir.

---

### Versionado `Mid`

**Qué es.** La estrategia para cambiar la API sin romper a los clientes que ya existen. Opciones: en la ruta (`/v1/orders`), en una cabecera (`Api-Version: 2026-11-01`) o por fecha fijada a la cuenta, como hace Stripe.

**Por qué importa.** Añadir campos opcionales no rompe a nadie; renombrar, quitar campos o cambiar tipos sí. Un senior intenta no necesitar `v2`: diseña para evolucionar añadiendo, y cuando hay un cambio incompatible lo encapsula en una capa de transformación por versión en vez de duplicar todo el código. El coste de mantener versiones viejas es real: hay que medir quién las usa y anunciar su retirada (cabeceras `Deprecation` y `Sunset`).

**Cómo reconocerlo en el código.** Prefijos `/v1` en el router, *middlewares* que leen una cabecera de versión, transformadores de respuesta por versión.

**Lo que te preguntan.**
- *"¿Ruta o cabecera para versionar?"* Ruta: visible, fácil de enrutar y cachear. Cabecera o fecha: URLs estables y versiones más finas, pero menos evidente para quien depura. Ambas valen; explica el trade-off.
- *"¿Qué cambios rompen un contrato?"* Quitar o renombrar campos, cambiar tipos, hacer obligatorio algo opcional, cambiar códigos de error o el significado de un valor.

**Dónde estudiarlo.**
- [Stripe: APIs as infrastructure: future-proofing Stripe with versioning](https://stripe.com/blog/api-versioning): cómo Stripe mantiene muchas versiones con capas de compatibilidad. Artículo de ingeniería de referencia.

---

### Paginación, filtros y orden `Mid`

**Qué es.** Formas de devolver listas grandes por trozos. **Offset**: `?limit=20&offset=40` (o `page=3`). **Cursor** (o *keyset*): `?limit=20&after=<cursor>`, donde el cursor codifica el último elemento visto (por ejemplo, su fecha y su id).

**Por qué importa.** Offset es simple y permite saltar a la página 50, pero la base de datos tiene que recorrer y descartar todas las filas anteriores (cada vez más lento) y, si se insertan filas mientras paginas, ves duplicados o te saltas elementos. Cursor es estable y rápido a cualquier profundidad porque usa un índice, pero no permite saltar a una página arbitraria. Para *feeds*, APIs públicas y tablas grandes: cursor.

**Cómo reconocerlo en el código.**

```sql
-- offset: lee y descarta 10 000 filas
SELECT * FROM orders ORDER BY created_at DESC, id DESC LIMIT 20 OFFSET 10000;

-- cursor/keyset: salta directo con el índice (created_at, id)
SELECT * FROM orders
WHERE (created_at, id) < ($1, $2)
ORDER BY created_at DESC, id DESC
LIMIT 20;
```

Los filtros y el orden deben ir contra una lista blanca de campos: un `?sort=` que se pega directamente al SQL es una inyección.

**Lo que te preguntan.**
- *"¿Por qué la página 5000 de nuestro listado tarda 3 segundos?"* Por `OFFSET`: la base de datos recorre todas las filas anteriores. Cambiar a paginación por cursor con un índice que cubra el orden.
- *"¿Por qué el cursor incluye el id además de la fecha?"* Para desempatar: dos filas pueden tener la misma fecha, y sin desempate el orden no es estable.

**Dónde estudiarlo.**
- [Use The Index, Luke: No Offset](https://use-the-index-luke.com/no-offset): por qué `OFFSET` escala mal y cómo funciona la paginación *keyset*.
- [Google AIP-158: Pagination](https://google.aip.dev/158): convención de `page_token` opaco y `page_size` para APIs.

---

### Errores con forma estándar: RFC 9457 `Mid`

**Qué es.** RFC 9457 (*Problem Details for HTTP APIs*, sustituye a la RFC 7807) define un formato JSON para errores, con `Content-Type: application/problem+json` y campos `type` (URI que identifica el tipo de error), `title`, `status`, `detail` e `instance`, más los campos propios que necesites.

**Por qué importa.** Los clientes pueden tratar los errores de forma genérica y tus equipos dejan de inventar un formato por servicio. El campo `type` es un código estable sobre el que el cliente decide, en vez de parsear mensajes. Y obliga a pensar qué contar: el detalle útil para el cliente, nunca trazas ni SQL.

**Cómo reconocerlo en el código.**

```json
{
  "type": "https://api.ejemplo.com/problems/insufficient-stock",
  "title": "No hay stock suficiente",
  "status": 409,
  "detail": "Pediste 3 unidades y quedan 1.",
  "instance": "/orders/8812",
  "sku": "TSHIRT-M"
}
```

**Lo que te preguntan.**
- *"¿Cómo devuelves errores de validación de un formulario con varios campos?"* Un 400/422 con *problem details* y una extensión (por ejemplo `errors: [{field, message}]`) para que el front marque cada campo.
- *"¿Qué no debe aparecer nunca en un error?"* Trazas, SQL, rutas internas, versiones de librerías o si un email existe (enumeración de usuarios).

**Dónde estudiarlo.**
- [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457): corta y legible.
- [OWASP: Error Handling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html): qué contar al cliente y qué guardar solo en logs.

---

### OpenAPI y el contrato primero `Mid`

**Qué es.** OpenAPI es una especificación (YAML/JSON) que describe una API HTTP: rutas, parámetros, cuerpos, respuestas, esquemas y seguridad. La versión vigente es la 3.2 (septiembre de 2025), compatible hacia atrás con 3.1. Con ella se generan documentación, clientes, mocks y validaciones.

**Por qué importa.** Con agentes de IA escribiendo el código, el contrato es lo que tú revisas y apruebas: si la especificación es correcta, el código generado se puede validar contra ella. Dos enfoques: *code-first* (el framework genera el OpenAPI desde el código, como FastAPI o NestJS) y *contract-first* (escribes el OpenAPI y generas o validas el código). Lo crítico es que el documento no se desincronice de la realidad: se valida en CI.

**Cómo reconocerlo en el código.** Un `openapi.yaml`, una ruta `/docs` o `/openapi.json`, decoradores de esquema en los controladores, un paso de CI que ejecuta un *linter* de OpenAPI o detecta cambios incompatibles.

**Lo que te preguntan.**
- *"¿Cómo evitas que la documentación de la API mienta?"* Generándola del código o validando el código contra ella en CI, con tests de contrato.

**Dónde estudiarlo.**
- [OpenAPI Specification v3.2.0](https://spec.openapis.org/oas/v3.2.0.html): la especificación oficial.
- [OpenAPI Initiative](https://www.openapis.org/): web del proyecto, con guías de introducción y noticias de versiones.

---

### GraphQL `Mid`

**Qué es.** Un lenguaje de consulta para APIs: hay un único endpoint y el cliente pide exactamente los campos que quiere en una consulta tipada contra un esquema. Cada campo se resuelve con una función (*resolver*).

**Por qué importa.** Encaja cuando muchos clientes distintos (web, móvil, terceros) necesitan formas distintas de los mismos datos, y evita tanto pedir de más como encadenar muchas llamadas. Su coste: la caché HTTP deja de servir (todo es `POST` a un endpoint), el problema N+1 aparece en los *resolvers* (se resuelve con *DataLoader*, que agrupa las cargas) y hay que limitar la complejidad de las consultas o un cliente puede tumbar la base de datos con una consulta anidada.

**Cómo reconocerlo en el código.** Ficheros `.graphql` o `schema.gql`, *resolvers* por tipo, `DataLoader`, librerías como Apollo o GraphQL Yoga.

**Lo que te preguntan.**
- *"¿REST o GraphQL?"* REST para APIs públicas simples, cacheables y con recursos claros. GraphQL cuando hay muchos clientes con necesidades distintas y un equipo dispuesto a gestionar complejidad de consultas y N+1.
- *"¿Cómo se manifiesta el N+1 en GraphQL?"* Una lista de 50 pedidos con su cliente dispara 1 + 50 consultas, una por *resolver*. *DataLoader* las agrupa en una.

**Dónde estudiarlo.**
- [GraphQL: Learn](https://graphql.org/learn/): introducción oficial, de esquema a ejecución.
- [GraphQL: Performance](https://graphql.org/learn/performance/): N+1, *DataLoader* y límites de consultas, de la documentación oficial.

---

### gRPC `Mid`

**Qué es.** Un *framework* de llamadas a procedimientos remotos. Defines servicios y mensajes en Protocol Buffers (`.proto`), generas cliente y servidor en varios lenguajes, y viaja en binario sobre HTTP/2, con *streaming* en ambos sentidos.

**Por qué importa.** Es habitual entre microservicios internos: contrato fuerte, mensajes pequeños, baja latencia y código generado. No encaja tan bien hacia navegadores (necesita gRPC-Web o Connect) ni para APIs públicas que la gente quiere probar con `curl`. Evolucionar los `.proto` tiene reglas: no reutilices números de campo.

**Cómo reconocerlo en el código.** Ficheros `.proto`, código generado (`*_pb.ts`, `*_pb2.py`, `*.pb.go`), puertos y clientes gRPC.

**Lo que te preguntan.**
- *"¿Por qué usarías gRPC entre servicios en vez de REST?"* Contrato tipado con código generado, binario más compacto, HTTP/2 y *streaming*. A cambio, depuración menos directa y peor soporte en navegador.

**Dónde estudiarlo.**
- [gRPC: Introduction](https://grpc.io/docs/what-is-grpc/introduction/): visión general oficial.
- [Protocol Buffers](https://protobuf.dev/): documentación oficial del formato, incluidas las reglas para evolucionar mensajes.

---

### Tiempo real: WebSockets, SSE y long polling `Mid`

**Qué es.** Tres formas de que el servidor empuje datos al cliente. **Long polling**: el cliente pide y el servidor retiene la respuesta hasta que hay algo nuevo; luego el cliente vuelve a pedir. **SSE** (*Server-Sent Events*): una respuesta HTTP que no se cierra y por la que el servidor manda eventos de texto, solo de servidor a cliente, con reconexión automática del navegador. **WebSocket**: una conexión persistente y bidireccional que empieza como HTTP y se "actualiza" (`Upgrade`) a otro protocolo.

**Por qué importa.** La elección cambia la infraestructura:

| | Long polling | SSE | WebSocket |
| --- | --- | --- | --- |
| Dirección | Servidor → cliente (simulado) | Servidor → cliente | Ambas |
| Protocolo | HTTP normal | HTTP normal (va bien por HTTP/2, proxies y CDN) | Protocolo propio tras el `Upgrade` |
| Reconexión | La haces tú | El navegador, con `Last-Event-ID` | La haces tú |
| Encaja en | *Fallback*, entornos restrictivos | Notificaciones, *dashboards*, respuestas de un LLM en *streaming* | Chat, juegos, edición colaborativa |

Con SSE, lo que el cliente envía va por `POST` normales: suele bastar cuando el cliente manda poco. WebSocket da además una señal de presencia (la conexión abierta *es* "está conectado"). En los dos casos de conexión larga, escalar horizontalmente obliga a resolver a qué instancia está conectado cada usuario.

**Cómo reconocerlo en el código.** `Content-Type: text/event-stream` y `EventSource` en el cliente (SSE); `new WebSocket('wss://...')`, librerías `ws` o Socket.IO, *heartbeats* `ping`/`pong`; en el proxy, cabeceras `Upgrade` y *timeouts* largos.

**Lo que te preguntan.**
- *"Un juego multijugador por turnos, con el estado de cada partida en memoria del servidor, usa WebSocket. ¿Por qué? ¿Habría algo mejor?"* Porque el servidor tiene que avisar a todos al instante cuando alguien juega, y la conexión abierta sirve para saber quién está conectado. SSE + `POST` sería una alternativa igual de válida si el cliente envía poco (un clic cada varios segundos): pasa mejor por proxies y reconecta solo, pero la presencia hay que resolverla aparte. Long polling solo como *fallback*. "WebSocket porque es lo moderno", sin explicar el *push* y la presencia, es la respuesta floja.
- *"¿Por qué mandar el estado completo de la partida en cada cambio y no solo el evento?"* Porque es idempotente y se corrige solo: si se pierde un mensaje o el cliente reconecta, el siguiente lo deja bien. Los deltas compensan con estados grandes o muchos espectadores.
- *"¿Cómo autenticas un WebSocket?"* En el *handshake* (cookie de sesión o un token de un solo uso obtenido por HTTP), validando el `Origin`. Nunca confíes en un identificador que el cliente genera y manda en un mensaje.

**Dónde estudiarlo.**
- [MDN: Using server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events): formato de eventos, `EventSource` y reconexión.
- [MDN: The WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API): API del navegador, con guía para escribir un servidor.
- [OWASP: WebSocket Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html): autenticación, validación de `Origin` y de mensajes.

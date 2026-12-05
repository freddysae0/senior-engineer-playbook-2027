# 01 · El viaje de una petición

La pregunta más repetida en entrevistas de backend es una variante de "¿qué pasa desde que el usuario pulsa un botón hasta que ve la respuesta?". Si sabes contar ese viaje capa por capa, sabes dónde mirar cuando algo falla y dónde va cada pieza del código que te entrega la IA.

---

### El viaje completo, de un vistazo `Junior`

**Qué es.** El recorrido de una petición HTTP: el navegador resuelve el dominio (DNS), abre una conexión TLS con un *reverse proxy* o balanceador, este la reenvía a una instancia de tu aplicación, el *router* elige el manejador, los *middlewares* la preparan, el controlador la traduce, el servicio aplica la lógica, el repositorio habla con la base de datos y la respuesta deshace el camino.

**Por qué importa.** Cada capa tiene sus propios fallos y sus propios logs. Un 502 no se investiga igual que un 500: el primero lo genera el proxy porque tu aplicación no contestó bien; el segundo lo genera tu código. Saber en qué capa estás te ahorra horas.

**Cómo reconocerlo en el código.** Un fichero de configuración de Nginx, Caddy o del balanceador del proveedor cloud; un `app.ts`/`main.py` donde se registran middlewares y rutas; carpetas `routes/` o `controllers/`, `services/`, `repositories/` o `models/`.

```text
Navegador → DNS → CDN/balanceador → reverse proxy (TLS) → app
  app: router → middlewares (logs, auth, parseo) → controlador
       → servicio (reglas de negocio) → repositorio → base de datos
  y vuelta: filas → objetos → DTO → JSON → cabeceras → navegador
```

**Lo que te preguntan.**
- *"Cuéntame qué pasa cuando escribo una URL y pulso Enter."* Recorre las capas en orden y para en las que dominas: DNS, TCP + TLS, HTTP, proxy, aplicación, base de datos, renderizado. Lo que valoran es el orden y saber qué falla en cada una.
- *"¿Dónde pondrías la comprobación de que el usuario está logueado?"* En un middleware, antes del controlador, para no repetirla en cada ruta. La comprobación de *si puede tocar ese recurso concreto* va más adentro (servicio), porque necesita datos.

**Dónde estudiarlo.**
- [what-happens-when](https://github.com/alex/what-happens-when): repositorio clásico que detalla, paso a paso, qué ocurre al escribir una URL. Útil para ver la profundidad que puede tener la pregunta.
- [MDN: Overview of HTTP](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Overview): visión general de HTTP, en español.

---

### DNS `Junior`

**Qué es.** El sistema que traduce un nombre (`api.ejemplo.com`) a una dirección IP. El cliente pregunta a un *resolver*, que consulta a los servidores raíz, a los del dominio de primer nivel y al servidor autoritativo de tu dominio. Las respuestas se cachean según su TTL.

**Por qué importa.** Un cambio de DNS no es instantáneo: tarda lo que dure el TTL en las cachés. Si vas a migrar de servidor, bajas el TTL días antes. También es la primera capa de reparto de carga (varios registros A, DNS geográfico) y un punto de fallo que tumba todo aunque tu servidor esté sano.

**Cómo reconocerlo en el código.** Ficheros de infraestructura (Terraform, configuración del proveedor) con registros `A`, `AAAA`, `CNAME`, `TXT` y sus TTL. Registros `TXT` para verificar dominios o configurar el correo (SPF, DKIM).

**Lo que te preguntan.**
- *"Cambiamos la IP del servidor y la mitad de los usuarios siguen yendo al viejo. ¿Por qué?"* Por las cachés de DNS con el TTL anterior. Se mitiga bajando el TTL antes de la migración y manteniendo el servidor viejo vivo un tiempo.
- *"¿Diferencia entre un registro A y un CNAME?"* A apunta a una IP; CNAME apunta a otro nombre, que a su vez se resuelve.

**Dónde estudiarlo.**
- [Cloudflare Learning: What is DNS?](https://www.cloudflare.com/learning/dns/what-is-dns/): explicación clara del recorrido de una consulta DNS, con diagramas (gratis).

---

### Reverse proxy y TLS `Junior`

**Qué es.** Un servidor (Nginx, Caddy, HAProxy, Envoy) que recibe las peticiones de Internet en nombre de tu aplicación y se las reenvía. Suele terminar TLS (descifra HTTPS), servir estáticos, comprimir, limitar tamaño de cuerpo, añadir cabeceras y aplicar *timeouts*.

**Por qué importa.** Tu aplicación no debería exponerse directamente: el proxy absorbe conexiones lentas, gestiona certificados y protege. Pero también introduce errores propios: 502 (la app respondió mal o cerró la conexión), 504 (la app tardó más que el *timeout* del proxy), 413 (cuerpo demasiado grande). Y como la app ya no ve la IP real del cliente, tiene que leerla de `X-Forwarded-For` o `Forwarded`, confiando solo en el proxy propio.

**Cómo reconocerlo en el código.** Bloques `location` con `proxy_pass` en Nginx, un `Caddyfile`, opciones tipo `trust proxy` en Express o `ProxyHeadersMiddleware` en Python. Si ves que la app lee `X-Forwarded-For` sin configurar en quién confía, es un fallo: cualquiera puede falsear esa cabecera.

**Lo que te preguntan.**
- *"¿Para qué pones Nginx delante de Node si Node ya sirve HTTP?"* TLS, estáticos, compresión, *buffering* de clientes lentos, límites y varias instancias detrás. Node se queda con la lógica.
- *"Los WebSockets no funcionan detrás del proxy. ¿Qué miras?"* Que el proxy reenvíe las cabeceras `Upgrade` y `Connection` y que su *timeout* de lectura no corte conexiones largas.

**Dónde estudiarlo.**
- [Cloudflare Learning: What is a reverse proxy?](https://www.cloudflare.com/learning/cdn/glossary/reverse-proxy/): diferencia entre *forward proxy* y *reverse proxy*, y para qué sirve cada uno.
- [Nginx: módulo `ngx_http_proxy_module`](https://nginx.org/en/docs/http/ngx_http_proxy_module.html): referencia oficial de `proxy_pass`, cabeceras y *timeouts*. Para consultar al leer una configuración.
- [Cloudflare Learning: What happens in a TLS handshake?](https://www.cloudflare.com/learning/ssl/what-happens-in-a-tls-handshake/): el saludo TLS explicado sin matemáticas.

---

### Balanceador de carga `Mid`

**Qué es.** El componente que reparte las peticiones entre varias instancias de tu aplicación. Trabaja en capa 4 (TCP, sin mirar el contenido) o en capa 7 (HTTP, puede enrutar por ruta o cabecera). Algoritmos típicos: *round robin*, menos conexiones, hash por IP o por clave.

**Por qué importa.** Es lo que permite escalar horizontalmente y desplegar sin cortes: saca de la rotación a las instancias que fallan el *health check* y drena conexiones antes de apagarlas. La decisión importante es si necesitas afinidad (*sticky sessions*): si la necesitas, tu aplicación guarda estado en memoria y eso limita el escalado (ver [10-stateless-y-escalado.md](10-stateless-y-escalado.md)).

**Cómo reconocerlo en el código.** Bloques `upstream` en Nginx, un endpoint `/health` o `/ready` en la app, configuración de *target groups* en el cloud, manejo de `SIGTERM` para cerrar limpio.

**Lo que te preguntan.**
- *"¿Qué diferencia hay entre *liveness* y *readiness*?"* *Liveness*: el proceso está vivo (si falla, se reinicia). *Readiness*: puede recibir tráfico (si falla, se saca de la rotación sin reiniciar; por ejemplo, mientras calienta cachés o si la base de datos no responde).
- *"¿Qué pasa con las peticiones en curso cuando despliegas?"* Si la app no atiende `SIGTERM` y el balanceador no drena, se cortan. Lo correcto: dejar de aceptar nuevas, terminar las que hay y salir.

**Dónde estudiarlo.**
- [Cloudflare Learning: What is load balancing?](https://www.cloudflare.com/learning/performance/what-is-load-balancing/): algoritmos y tipos de balanceo.
- [Nginx: Using nginx as HTTP load balancer](https://nginx.org/en/docs/http/load_balancing.html): documentación oficial corta con los métodos de reparto y la persistencia de sesión.

---

### Router, middleware y controlador `Junior`

**Qué es.** El *router* asocia método + ruta (`GET /orders/:id`) a una función. Los *middlewares* son funciones encadenadas que se ejecutan antes (y a veces después) del manejador: parsear el cuerpo, generar un id de petición, registrar logs, autenticar, aplicar CORS o *rate limiting*. El controlador recibe la petición ya preparada, extrae y valida lo que necesita, llama al servicio y construye la respuesta HTTP.

**Por qué importa.** El orden de los middlewares es lógica: si el de autenticación va después de la ruta, la ruta queda abierta; si el de logs va después del de errores, no registra los fallos. Al revisar código generado por IA, el orden de registro es de lo primero que hay que leer.

**Cómo reconocerlo en el código.**

```ts
const app = new Hono();
app.use('*', requestId());          // 1. id para correlacionar logs
app.use('*', logger());             // 2. log de cada petición
app.use('/api/*', requireAuth);     // 3. solo /api exige sesión
app.get('/api/orders/:id', async (c) => {
  const order = await orders.getForUser(c.get('user'), c.req.param('id'));
  return order ? c.json(order) : c.json({ title: 'Not found' }, 404);
});
```

**Lo que te preguntan.**
- *"¿Qué es un middleware y pon tres ejemplos?"* Una función en la cadena de la petición con acceso a petición, respuesta y "siguiente". Logs, autenticación, parseo de JSON, CORS, compresión.
- *"¿Qué debería hacer un controlador y qué no?"* Traducir HTTP a llamadas de dominio y de vuelta. No debería tener SQL ni reglas de negocio: así esas reglas se pueden reutilizar desde una cola o un CLI y testear sin HTTP.

**Dónde estudiarlo.**
- [Express: Using middleware](https://expressjs.com/en/guide/using-middleware.html): guía oficial; la explicación de referencia del patrón en Node (aplicación, router, errores).
- [Hono: Middleware](https://hono.dev/docs/guides/middleware): el mismo patrón con una API moderna basada en estándares web; explica el orden de ejecución "en cebolla".

---

### Capas: controlador, servicio, repositorio `Mid`

**Qué es.** Una forma común de separar responsabilidades. El controlador habla HTTP. El servicio contiene los casos de uso y las reglas ("no se puede cancelar un pedido enviado"). El repositorio (o el modelo de un ORM) encapsula el acceso a datos y devuelve objetos del dominio. Es una "capa de abstracción": el servicio no sabe si debajo hay Postgres, una API externa o un mock.

**Por qué importa.** Te deja cambiar una pieza sin romper las otras y testear la lógica sin base de datos. El trade-off: en una app pequeña, tres capas para un CRUD son ceremonia. Un buen criterio es separar cuando hay reglas reales o más de una entrada (HTTP, colas, cron) a la misma lógica.

**Cómo reconocerlo en el código.** Carpetas `controllers/`, `services/`, `repositories/`; inyección de dependencias en constructores (NestJS, Spring); o, en frameworks tipo Django/Rails, modelos con métodos de negocio (*Active Record*). Señal de alarma: SQL o llamadas a Stripe dentro del controlador, o servicios que devuelven objetos HTTP.

**Lo que te preguntan.**
- *"¿Repository o Active Record?"* Active Record (Django, Rails, Eloquent) mezcla datos y persistencia en el mismo objeto: rápido para CRUD. Repository los separa: más código, más fácil de testear y de cambiar de almacenamiento.
- *"¿Dónde va la transacción?"* En el servicio, que es quien sabe qué operaciones forman una unidad de negocio.

**Dónde estudiarlo.**
- [Martin Fowler: Repository](https://martinfowler.com/eaaCatalog/repository.html): definición canónica del patrón, del catálogo de *Patterns of Enterprise Application Architecture*.

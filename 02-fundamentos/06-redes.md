# 06 · Redes

Casi todo el código que revisas habla con algo por la red: una base de datos, una API, un LLM, un navegador. La IA escribe la llamada `fetch` en un segundo; lo que no decide por ti es qué timeout poner, qué pasa si la conexión se corta a mitad, por qué un certificado falla solo en un entorno o por qué una respuesta tarda 300 ms antes de enviar el primer byte. Para eso necesitas el modelo mental de las capas.

---

### IP, TCP y UDP `Junior`

**Qué es.** IP entrega paquetes entre máquinas identificadas por direcciones (IPv4, IPv6), sin garantías: pueden perderse, duplicarse o llegar desordenados. TCP, encima, ofrece una conexión fiable y ordenada: *handshake* de tres pasos (SYN, SYN-ACK, ACK), retransmisiones, control de flujo y de congestión. UDP solo añade puertos y una suma de verificación: sin conexión, sin orden y sin retransmisión, pero sin esperas.

**Por qué importa.** Abrir una conexión TCP cuesta al menos una ida y vuelta de red, antes de mandar datos; por eso se reutilizan conexiones (*keep-alive*, *pools*). TCP entrega los bytes en orden, así que un paquete perdido detiene todo lo que viene detrás (*head-of-line blocking*). UDP se usa donde llegar tarde equivale a no llegar (voz, vídeo en directo, juegos) y como base de QUIC.

**Cómo reconocerlo en el código.** Clientes HTTP o de base de datos creados en cada petición en lugar de reutilizarse (sin pool de conexiones); llamadas de red sin timeout (un servidor que no responde deja colgado el hilo o la petición para siempre); reintentos sin *backoff*.

**Lo que te preguntan.**
- "¿TCP o UDP para un chat? ¿Y para videollamadas?" → Chat: TCP (o WebSockets encima), cada mensaje importa. Vídeo: UDP (o WebRTC), mejor perder un fotograma que retrasar todos.
- "¿Qué es el *handshake* de TCP y por qué cuesta?" → Tres mensajes para sincronizar números de secuencia; añade una ida y vuelta antes del primer dato.

**Dónde estudiarlo.**
- [High Performance Browser Networking (Ilya Grigorik)](https://hpbn.co/): libro sobre TCP, UDP, TLS, HTTP y redes móviles desde la perspectiva del rendimiento web. (gratis en la web)
- [Beej's Guide to Network Programming](https://beej.us/guide/bgnet/): sockets explicados con código C; la mejor forma de ver qué hay debajo de cualquier cliente HTTP. (gratis)
- [RFC 9293: Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293): la especificación vigente de TCP (2022). Para consultar, no para leer de corrido. (gratis)

---

### DNS `Junior`

**Qué es.** El sistema que traduce nombres (`api.ejemplo.com`) a direcciones IP. Es jerárquico y distribuido: tu máquina pregunta a un resolvedor recursivo, que consulta a los servidores raíz, a los del dominio de primer nivel (`.com`) y a los autoritativos del dominio. Cada respuesta tiene un TTL que indica cuánto tiempo se puede cachear. Tipos de registro habituales: `A` (IPv4), `AAAA` (IPv6), `CNAME` (alias), `MX` (correo), `TXT` (verificaciones, SPF).

**Por qué importa.** "Siempre es DNS" es un chiste de operaciones por algo: migraciones que tardan horas en propagarse porque el TTL era de un día, servicios que cachean una IP para siempre y no ven el cambio, resoluciones lentas que suman latencia a cada conexión nueva. Bajar el TTL antes de una migración es una decisión que tienes que tomar con antelación.

**Cómo reconocerlo en el código.** Clientes que resuelven el nombre una vez al arrancar y nunca más (rompen con IPs que cambian, como balanceadores en la nube); configuraciones con IPs fijas donde debería ir un nombre.

**Lo que te preguntan.**
- "Cambiaste el registro DNS y algunos usuarios siguen yendo al servidor viejo. ¿Por qué?" → Cachés con el TTL antiguo en resolvedores, sistemas operativos, navegadores o aplicaciones.

**Dónde estudiarlo.**
- [How DNS Works](https://howdns.works/): cómic corto que explica la resolución recursiva paso a paso. (gratis)

---

### TLS y HTTPS `Mid`

**Qué es.** TLS cifra y autentica una conexión. En el *handshake*, cliente y servidor acuerdan claves con criptografía asimétrica (intercambio Diffie-Hellman) y el servidor demuestra su identidad con un certificado firmado por una autoridad de certificación en la que confía el cliente; después todo viaja con cifrado simétrico. TLS 1.3 (RFC 8446) reduce el *handshake* a una ida y vuelta y elimina algoritmos inseguros. HTTPS es HTTP sobre TLS.

**Por qué importa.** Errores de certificado (caducado, cadena incompleta, nombre que no coincide) son una causa frecuente de caídas. Desactivar la verificación de certificados "para que funcione en local" y que llegue a producción es un fallo de seguridad grave que la IA sugiere con facilidad. A finales de 2025, Cloudflare informó de que más de la mitad del tráfico humano que recibe ya usa un intercambio de claves híbrido post-cuántico (X25519MLKEM768), activado por defecto en los navegadores principales: el cambio fue transparente para las aplicaciones.

**Cómo reconocerlo en el código.** `verify=False`, `rejectUnauthorized: false`, `InsecureSkipVerify: true`, `NODE_TLS_REJECT_UNAUTHORIZED=0`: deben levantar alarma en cualquier revisión. Certificados en el repositorio. URLs `http://` hacia servicios externos.

**Lo que te preguntan.**
- "¿Cómo sabe el navegador que habla con el servidor correcto?" → Valida la cadena de certificados hasta una raíz de confianza, que el nombre coincide y que no está caducado; el servidor demuestra que posee la clave privada durante el *handshake*.
- "¿Por qué TLS usa cifrado asimétrico y simétrico?" → Asimétrico para acordar claves y autenticar; simétrico para los datos, porque es mucho más rápido.

**Dónde estudiarlo.**
- [RFC 8446: TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446): la especificación; la introducción y el resumen del protocolo se leen bien. (gratis)
- [High Performance Browser Networking: TLS](https://hpbn.co/): capítulo sobre el coste del *handshake*, reanudación de sesión y optimización. (gratis)
- [Cloudflare: State of the post-quantum Internet in 2025](https://blog.cloudflare.com/pq-2025/): estado de la criptografía post-cuántica en TLS con datos de tráfico real. (gratis)

---

### HTTP/1.1, HTTP/2 y HTTP/3 (QUIC) `Mid`

**Qué es.** HTTP/1.1 es texto, con una petición en curso por conexión (los navegadores abren varias en paralelo). HTTP/2 es binario y multiplexa muchas peticiones en una sola conexión TCP, con compresión de cabeceras; pero si se pierde un paquete TCP, se paran todas. HTTP/3 corre sobre QUIC, un protocolo sobre UDP con TLS 1.3 integrado: cada flujo es independiente, el establecimiento de conexión es más rápido y la conexión sobrevive a cambios de red (de wifi a móvil). La semántica (métodos, cabeceras, códigos de estado) es la misma en las tres.

**Por qué importa.** Para la mayoría de aplicaciones, la versión la negocian el navegador y el CDN o balanceador sin que toques código. Importa al diagnosticar rendimiento en redes con pérdidas (móviles), al configurar proxies y balanceadores, y para saber que trucos de HTTP/1.1 como juntar ficheros o repartir recursos en varios dominios ya no ayudan, y pueden empeorar las cosas, con HTTP/2 y HTTP/3. gRPC necesita HTTP/2.

**Lo que te preguntan.**
- "¿Qué problema resuelve HTTP/3 que HTTP/2 no?" → El *head-of-line blocking* de TCP: en QUIC, un paquete perdido solo bloquea su flujo.
- "¿Por qué QUIC va sobre UDP y no es un protocolo nuevo encima de IP?" → Porque routers, firewalls y NAT de Internet solo dejan pasar TCP y UDP; además, implementarlo en espacio de usuario permite evolucionarlo sin cambiar kernels.

**Dónde estudiarlo.**
- [MDN: Evolution of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Evolution_of_HTTP): historia de HTTP/0.9 a HTTP/3 con lo que cambió en cada versión. (gratis)
- [HTTP/3 explained (Daniel Stenberg)](https://http3-explained.haxx.se/): libro corto del autor de curl sobre QUIC y HTTP/3. (gratis)
- [RFC 9000: QUIC](https://www.rfc-editor.org/rfc/rfc9000) y [RFC 9114: HTTP/3](https://www.rfc-editor.org/rfc/rfc9114): especificaciones oficiales. (gratis)

---

### Qué pasa cuando escribes una URL `Junior`

**Qué es.** La pregunta clásica que recorre toda la pila: el navegador interpreta la URL, comprueba cachés, resuelve el nombre por DNS, abre conexión (TCP + TLS, o QUIC), envía la petición HTTP, el servidor (pasando quizá por CDN, balanceador y proxy inverso) genera la respuesta, y el navegador analiza el HTML, pide CSS, JS e imágenes, construye el DOM y pinta.

**Por qué importa.** Es el mapa para depurar cualquier problema web: cada paso tiene sus fallos y sus herramientas (`dig` para DNS, `curl -v` para conexión y TLS, la pestaña Network del navegador para tiempos). Saber en qué paso se va el tiempo es la mitad de cualquier optimización.

**Lo que te preguntan.**
- La pregunta tal cual. No hay respuesta única: elige una profundidad, recorre los pasos en orden y detente donde el entrevistador muestre interés.

**Dónde estudiarlo.**
- [What happens when... (GitHub)](https://github.com/alex/what-happens-when): respuesta colaborativa y muy detallada, desde la pulsación de la tecla hasta el renderizado. (gratis)

---

### WebSockets y comunicación en tiempo real `Mid`

**Qué es.** WebSocket (RFC 6455) convierte una conexión HTTP, mediante un *upgrade*, en un canal bidireccional y persistente: servidor y cliente pueden enviar mensajes cuando quieran. Alternativas: *Server-Sent Events* (SSE, solo servidor → cliente, sobre HTTP normal; es lo que usan muchas APIs de LLM para el *streaming* de tokens), *long polling* y WebTransport.

**Por qué importa.** Chats, colaboración en tiempo real, notificaciones y paneles en vivo. El coste es operativo: conexiones de larga duración que el balanceador debe soportar, estado por conexión, reconexión cuando se cae la red, y escalar horizontalmente necesita un bus (Redis pub/sub, por ejemplo) para que un mensaje llegue a usuarios conectados a otras instancias. Si solo necesitas enviar del servidor al cliente, SSE suele ser más simple.

**Cómo reconocerlo en el código.** `new WebSocket(...)` sin lógica de reconexión ni *heartbeat*; servidores WebSocket que guardan el estado en memoria de una sola instancia; *polling* cada segundo donde bastaría SSE.

**Lo que te preguntan.**
- "¿WebSocket, SSE o polling para notificaciones?" → SSE si es unidireccional y quieres simplicidad; WebSocket si el cliente también envía con frecuencia; polling si las actualizaciones son raras y la infraestructura no soporta conexiones largas.

**Dónde estudiarlo.**
- [MDN: The WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API): guía y referencia oficial de la API en el navegador. (gratis)
- [RFC 6455: The WebSocket Protocol](https://www.rfc-editor.org/rfc/rfc6455): la especificación, con el *handshake* de upgrade explicado. (gratis)

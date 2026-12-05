# 09 · Caché

Una caché guarda el resultado de algo caro para no repetirlo. Es la forma más barata de ganar rendimiento y una de las más rápidas de servir datos incorrectos. La pregunta que te harán siempre es: "¿y cómo invalidas?".

---

### Capas de caché, caché HTTP y CDN `Mid`

**Qué es.** Hay caché en muchas capas: el navegador, la **CDN** (servidores repartidos por el mundo que guardan copias cerca del usuario), el *reverse proxy*, la aplicación (en memoria del proceso o en Redis) y la propia base de datos. La caché HTTP se controla con cabeceras: `Cache-Control` (`max-age`, `s-maxage` para cachés compartidas, `private`, `no-store`, `stale-while-revalidate`), `ETag` y `Last-Modified` para validar (respuesta `304 Not Modified`).

**Por qué importa.** Lo más barato es no recibir la petición: estáticos con nombre versionado (`app.3f9a.js`) y `Cache-Control: max-age=31536000, immutable` se sirven desde la CDN para siempre. El riesgo es cachear lo que no debes: una respuesta con datos de un usuario cacheada en la CDN y servida a otros. Toda respuesta personalizada debe llevar `private` o `no-store`, y si la respuesta depende de una cabecera, `Vary`.

**Cómo reconocerlo en el código.** Cabeceras `Cache-Control` en las respuestas o en la configuración de la CDN, reglas de caché por ruta, nombres de ficheros con *hash* generados por el *bundler*, llamadas de "purga" a la API de la CDN tras publicar.

**Lo que te preguntan.**
- *"¿Qué es una CDN y qué pondrías en ella?"* Una red de servidores de borde que cachea cerca del usuario. Estáticos siempre; respuestas públicas de API que cambian poco con un `s-maxage` corto; nunca respuestas personalizadas sin `private`.
- *"Un usuario ve el perfil de otro tras un despliegue. ¿Qué sospechas?"* Una respuesta personalizada cacheada en una capa compartida por falta de `Cache-Control: private` o por una clave de caché que no incluye al usuario.

**Dónde estudiarlo.**
- [MDN: HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching): cómo funcionan las cachés privadas y compartidas, frescura y validación.
- [Cloudflare Learning: What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/): qué hace una CDN y por qué reduce latencia.

---

### Estrategias: cache-aside, write-through y write-behind `Mid`

**Qué es.** **Cache-aside** (o *lazy loading*): la aplicación mira en caché; si no está (*miss*), lee de la base de datos y guarda en caché. **Write-through**: cada escritura va a la caché y a la base de datos a la vez, así que la caché siempre está al día. **Write-behind** (o *write-back*): se escribe en caché y se vuelca a la base de datos después, en segundo plano.

**Por qué importa.** Cache-aside es el más común y simple: solo cachea lo que se pide; su riesgo es servir datos obsoletos hasta que caduquen o se invaliden. Write-through mantiene coherencia a costa de escrituras más lentas y de cachear cosas que quizá nadie lea. Write-behind da escrituras rapidísimas pero puedes perder datos si la caché cae antes de volcar; tiene sentido para estado efímero que cambia mucho (por ejemplo, guardar el estado de una partida en Redis tras cada jugada sin bloquear la respuesta).

**Cómo reconocerlo en el código.**

```ts
async function getProduct(id: string) {
  const hit = await redis.get(`product:${id}`);
  if (hit) return JSON.parse(hit);                       // hit
  const product = await db.product.findUnique({ where: { id } });
  await redis.set(`product:${id}`, JSON.stringify(product), 'EX', 300);
  return product;                                        // miss: cachea 5 min
}
```

**Lo que te preguntan.**
- *"¿Qué estrategia de caché usarías para el catálogo de productos?"* Cache-aside con TTL y, además, invalidación al editar un producto. Explica qué pasa con los datos obsoletos en ese intervalo.

**Dónde estudiarlo.**
- [AWS Builders' Library: Caching challenges and strategies](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/): cómo cachea Amazon y qué problemas aparecen a escala. El mejor artículo del tema.

---

### Invalidación y TTL `Mid`

**Qué es.** **TTL**: cada entrada caduca sola tras un tiempo. **Invalidación explícita**: al cambiar un dato, borras (o actualizas) su entrada. **Versionado de claves**: incluyes una versión en la clave (`product:42:v7`) y al cambiar el dato cambias la versión, de modo que la entrada vieja simplemente deja de leerse.

**Por qué importa.** La invalidación es difícil porque un dato aparece en muchas claves (el producto, la lista de su categoría, la página de búsqueda) y porque hay carreras: borras la caché, una lectura concurrente vuelve a meter el valor viejo que leyó un instante antes. Por eso casi siempre se combina invalidación explícita **con** un TTL de seguridad. El TTL se elige según cuánto tiempo es aceptable mostrar un dato viejo: un precio, poco; un recuento de *likes*, mucho.

**Cómo reconocerlo en el código.** `redis.del(...)` después de un `update`; eventos "producto actualizado" que disparan purgas; claves con versión o con *hash* del contenido.

**Lo que te preguntan.**
- *"Actualizas un producto y la web sigue mostrando el precio viejo. ¿Dónde puede estar el problema?"* En cualquier capa: caché de aplicación sin invalidar, CDN, navegador. Se revisa de dentro hacia fuera y se decide qué capa debe invalidarse y cuál basta con un TTL corto.

**Dónde estudiarlo.**
- [Martin Fowler: TwoHardThings](https://martinfowler.com/bliki/TwoHardThings.html): la famosa frase sobre la invalidación de caché, en contexto.
- [MDN: Cache-Control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control): todas las directivas de la cabecera.

---

### Cache stampede `Senior`

**Qué es.** Cuando una entrada muy consultada caduca, todas las peticiones que llegan a la vez fallan en caché y van a la vez a la base de datos a recalcular lo mismo. También se llama *dog-piling* o *thundering herd*.

**Por qué importa.** Puede tumbar la base de datos justo en el momento de más tráfico, aunque normalmente la caché absorba el 99 %. Mitigaciones: ***request coalescing*** o *single-flight* (solo una petición recalcula y las demás esperan su resultado), un ***lock*** sobre la clave mientras se recalcula, **refresco anticipado** probabilístico antes de que caduque, ***stale-while-revalidate*** (servir el valor viejo mientras se recalcula en segundo plano) y añadir ***jitter*** al TTL para que no caduquen muchas claves a la vez.

**Cómo reconocerlo en el código.** Picos de carga en la base de datos con periodicidad igual al TTL; en el código, ausencia de *locks* o de *single-flight* alrededor de cálculos caros cacheados; TTL idénticos para miles de claves creadas a la vez.

**Lo que te preguntan.**
- *"Cada hora, a en punto, la base de datos se dispara. ¿Qué puede ser?"* Claves cacheadas a la vez con el mismo TTL que caducan juntas: *stampede*. TTL con *jitter*, *single-flight* y refresco anticipado.

**Dónde estudiarlo.**
- [Wikipedia: Cache stampede](https://en.wikipedia.org/wiki/Cache_stampede): resumen de las técnicas de mitigación (*locking*, recálculo externo, expiración probabilística).
- [AWS Builders' Library: Caching challenges and strategies](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/): incluye cómo se protege Amazon frente a caídas de caché y avalanchas de *misses*.

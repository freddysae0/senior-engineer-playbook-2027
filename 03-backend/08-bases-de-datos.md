# 08 · Bases de datos

La base de datos es la parte del sistema que más dura y la más difícil de cambiar. El código generado por IA suele funcionar con diez filas y hundirse con diez millones: consultas sin índice, N+1, migraciones que bloquean tablas. Leer una consulta y prever cómo se comporta en producción es una habilidad senior.

---

### SQL frente a NoSQL `Junior`

**Qué es.** Las bases **relacionales** (PostgreSQL, MySQL, SQLite) guardan tablas con esquema, relaciones por claves, SQL y transacciones ACID. **NoSQL** agrupa modelos distintos: documentos (MongoDB), clave-valor (Redis, DynamoDB), columnas anchas (Cassandra), grafos (Neo4j). Muchas relacionales hacen hoy buena parte de lo "NoSQL": Postgres tiene `JSONB`, búsqueda de texto completo y vectores con `pgvector`.

**Por qué importa.** La pregunta correcta no es "cuál es mejor" sino "cómo voy a consultar estos datos". Relacional por defecto: datos con relaciones, consultas que no conoces de antemano, necesidad de integridad y transacciones. NoSQL cuando el patrón de acceso es conocido y simple a gran escala (DynamoDB por clave), cuando el dato es naturalmente un documento que se lee entero, o para casos específicos (caché, grafos, series temporales). El coste de NoSQL: diseñas el modelo según las consultas y las consultas nuevas pueden obligarte a duplicar datos.

**Cómo reconocerlo en el código.** Migraciones SQL y un ORM: relacional. Colecciones con documentos anidados y sin *joins*: documental. Una "tabla única" en DynamoDB con claves compuestas tipo `USER#123`: diseño orientado a patrones de acceso.

**Lo que te preguntan.**
- *"¿Por qué elegirías Postgres para un e-commerce?"* Pedidos, líneas, productos y usuarios están relacionados; necesitas transacciones (no vender stock que no hay) y consultas variadas para informes.
- *"¿Cuándo usarías MongoDB o DynamoDB?"* Cuando el acceso es por clave o por documento completo, el esquema varía mucho, o necesitas escalar escrituras horizontalmente con patrones conocidos.

**Dónde estudiarlo.**
- [Designing Data-Intensive Applications](https://dataintensive.net/): el libro de Martin Kleppmann, la referencia sobre modelos de datos, replicación y transacciones (de pago).
- [MongoDB: Data Modeling](https://www.mongodb.com/docs/manual/data-modeling/): cómo se piensa un modelo documental, de la documentación oficial.
- [DynamoDB: NoSQL design](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-general-nosql-design.html): por qué en NoSQL se diseña desde los patrones de acceso.

---

### Índices `Mid`

**Qué es.** Una estructura auxiliar (normalmente un **B-tree**) que permite encontrar filas sin recorrer toda la tabla. Tipos que reconocerás: B-tree (el defecto; igualdad, rangos, orden), *hash*, GIN (`JSONB`, arrays, texto completo), GiST, índices parciales (`WHERE deleted_at IS NULL`) y compuestos (varias columnas).

**Por qué importa.** Un índice acelera lecturas y ralentiza escrituras (cada `INSERT` actualiza todos los índices), además de ocupar espacio. En un índice **compuesto** el orden de columnas importa: `(user_id, created_at)` sirve para `WHERE user_id = ?` y para `WHERE user_id = ? ORDER BY created_at`, pero no para `WHERE created_at > ?` a secas. Cuándo un índice **no ayuda**: funciones sobre la columna (`WHERE lower(email) = ?` sin índice de expresión), `LIKE '%texto'` con comodín inicial, columnas con muy pocos valores distintos, o cuando la consulta devuelve gran parte de la tabla y es más barato leerla entera. Un detalle actual: los UUID v4 aleatorios como clave primaria dispersan las inserciones por todo el B-tree; UUID v7 (ordenado por tiempo, con función `uuidv7()` nativa desde PostgreSQL 18) lo evita.

**Cómo reconocerlo en el código.** `CREATE INDEX` en migraciones, `@@index` en Prisma, `index=True` en Django. La herramienta para comprobar es `EXPLAIN ANALYZE`: `Seq Scan` sobre una tabla grande en una consulta frecuente es la señal de que falta un índice.

**Lo que te preguntan.**
- *"Esta consulta tarda 2 segundos. ¿Qué haces?"* `EXPLAIN ANALYZE`, ver si hace *seq scan*, cuántas filas estima y cuántas lee, y crear el índice adecuado (en Postgres, con `CREATE INDEX CONCURRENTLY` para no bloquear escrituras).
- *"Tengo un índice en `(a, b)`. ¿Sirve para filtrar solo por `b`?"* Normalmente no de forma eficiente: el índice está ordenado primero por `a`.

**Dónde estudiarlo.**
- [Use The Index, Luke](https://use-the-index-luke.com/es): libro gratuito online de Markus Winand sobre índices para desarrolladores, en español. El mejor recurso del tema.
- [PostgreSQL: Indexes](https://www.postgresql.org/docs/current/indexes.html): capítulo oficial (tipos, multicolumna, parciales, de expresión).
- [PostgreSQL: Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html): cómo leer un plan de ejecución.

---

### Transacciones ACID y niveles de aislamiento `Mid`

**Qué es.** Una transacción agrupa operaciones que se aplican todas o ninguna. **ACID**: Atomicidad (todo o nada), Consistencia (se respetan las restricciones), Aislamiento (las transacciones concurrentes no se pisan... según el nivel) y Durabilidad (lo confirmado sobrevive a una caída). Niveles de aislamiento del estándar SQL: *Read Uncommitted*, *Read Committed* (el defecto en Postgres), *Repeatable Read* y *Serializable*.

**Por qué importa.** El nivel por defecto **no** evita todos los problemas de concurrencia. Con *Read Committed*, dos peticiones que leen el saldo, restan y escriben pueden perder una de las actualizaciones (*lost update*). Las anomalías a conocer: lectura sucia, lectura no repetible, lectura fantasma y *write skew* (dos médicos de guardia se dan de baja a la vez porque cada uno vio que quedaba el otro). Opciones: subir el aislamiento (con *Serializable* la base de datos aborta una de las transacciones y tienes que reintentar), usar operaciones atómicas (`UPDATE ... SET stock = stock - 1 WHERE stock > 0`) o bloquear.

**Cómo reconocerlo en el código.** `BEGIN/COMMIT`, `prisma.$transaction`, `with transaction.atomic()` en Django, `@Transactional` en Spring. Señal de alarma: leer un valor, calcular en la aplicación y escribirlo, sin transacción ni bloqueo; o llamadas HTTP lentas dentro de una transacción abierta.

**Lo que te preguntan.**
- *"Dos usuarios compran la última unidad a la vez. ¿Cómo evitas vender dos?"* `UPDATE products SET stock = stock - 1 WHERE id = ? AND stock > 0` y comprobar las filas afectadas; o `SELECT ... FOR UPDATE` dentro de una transacción; o una restricción `CHECK (stock >= 0)`.
- *"¿Qué nivel de aislamiento usa Postgres por defecto y qué permite?"* *Read Committed*: cada sentencia ve lo confirmado al empezar esa sentencia, así que dentro de una transacción dos lecturas pueden dar resultados distintos.

**Dónde estudiarlo.**
- [PostgreSQL: Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html): los niveles y qué anomalías permite cada uno, explicado con precisión.
- [PostgreSQL: Introduction to MVCC](https://www.postgresql.org/docs/current/mvcc-intro.html): cómo Postgres da aislamiento sin bloquear lecturas.

---

### Bloqueo optimista frente a pesimista `Mid`

**Qué es.** **Pesimista**: bloqueas la fila al leerla (`SELECT ... FOR UPDATE`) y nadie más puede modificarla hasta que terminas. **Optimista**: no bloqueas; guardas una versión (`version` o `updated_at`) y al escribir compruebas que no ha cambiado (`UPDATE ... WHERE id = ? AND version = ?`). Si no se actualizó ninguna fila, alguien se te adelantó: devuelves 409 o reintentas.

**Por qué importa.** Pesimista va bien con mucha contención y transacciones cortas, pero con bloqueos largos se crean colas y riesgo de *deadlocks*. Optimista va bien cuando los conflictos son raros y la edición es larga (un usuario edita un formulario durante minutos): no mantienes nada bloqueado. Es el mismo patrón que `ETag` + `If-Match` en HTTP. En juegos o sistemas con "ventanas" de respuesta, un identificador de ronda o de ventana en cada mensaje hace lo mismo: el servidor descarta respuestas dirigidas a una ronda que ya se cerró.

**Cómo reconocerlo en el código.**

```sql
-- optimista
UPDATE documents SET body = $1, version = version + 1
WHERE id = $2 AND version = $3;      -- 0 filas => conflicto (409)

-- pesimista, para colas de trabajo en SQL
SELECT id FROM jobs WHERE status = 'pending'
ORDER BY created_at LIMIT 10 FOR UPDATE SKIP LOCKED;
```

**Lo que te preguntan.**
- *"Dos administradores editan el mismo producto y el segundo pisa al primero sin saberlo. ¿Cómo lo evitas?"* Bloqueo optimista con versión; al segundo le devuelves un conflicto y le enseñas los cambios.
- *"En un juego por turnos, tras cada jugada se abre una ronda de 30 segundos en la que los demás pueden reaccionar, y dos jugadores responden a la vez. ¿Cómo evitas que una respuesta tardía se aplique a la ronda siguiente?"* Cada ventana tiene un id; cada respuesta lo incluye; el servidor descarta las que no coinciden con la ventana abierta. Es control de concurrencia optimista e idempotencia a la vez.

**Dónde estudiarlo.**
- [PostgreSQL: Explicit Locking](https://www.postgresql.org/docs/current/explicit-locking.html): tipos de bloqueo, `FOR UPDATE`, `SKIP LOCKED` y *deadlocks*.

---

### El problema N+1 `Junior`

**Qué es.** Haces 1 consulta para traer N elementos y luego, en un bucle, 1 consulta más por cada uno para traer algo relacionado: N+1 viajes a la base de datos. Lo provoca casi siempre la **carga perezosa** (*lazy loading*) de un ORM, que oculta la consulta detrás de un acceso a propiedad.

**Por qué importa.** Con 10 elementos en local no se nota; con 500 en producción son 501 consultas y segundos de latencia. Es de los fallos más frecuentes en código generado por IA, porque el código "se lee bien". Soluciones: carga ansiosa (`include`, `select_related`/`prefetch_related`, `JOIN FETCH`), un `JOIN` o `WHERE id IN (...)` manual, o *DataLoader* en GraphQL.

**Cómo reconocerlo en el código.**

```python
# N+1: una consulta por pedido para traer el cliente
for order in Order.objects.all()[:100]:
    print(order.customer.name)

# 2 consultas en total (o 1 con JOIN)
for order in Order.objects.select_related("customer")[:100]:
    print(order.customer.name)
```

En los logs de SQL lo ves como la misma consulta repetida con distinto id.

**Lo que te preguntan.**
- *"¿Qué es el N+1 y cómo lo detectas?"* Lo de arriba; se detecta activando el log de consultas, con herramientas de APM que cuentan consultas por petición o con tests que fijan un máximo de consultas.

**Dónde estudiarlo.**
- [Django: QuerySet API, `select_related` y `prefetch_related`](https://docs.djangoproject.com/en/stable/ref/models/querysets/): documentación oficial de la carga ansiosa en Django.
- [Rails Guides: Eager Loading Associations](https://guides.rubyonrails.org/active_record_querying.html): la explicación clásica del N+1 con ejemplos en Active Record.
- [Prisma: Query optimization](https://www.prisma.io/docs/orm/prisma-client/queries/query-optimization-performance): cómo resolver N+1 en Prisma (TypeScript).

---

### ORM frente a SQL, y SQL injection `Junior`

**Qué es.** Un **ORM** (Prisma, Drizzle, TypeORM, SQLAlchemy, Django ORM, Hibernate, Eloquent) mapea tablas a objetos y genera el SQL. Un *query builder* (Knex, Kysely) te deja componer SQL con tipos. El SQL a mano te da control total. **SQL injection** es cuando un dato del usuario se concatena en una consulta y se interpreta como código SQL.

**Por qué importa.** El ORM acelera el CRUD, da tipos y migraciones, y protege de inyección si lo usas bien. Su coste: oculta lo que ejecuta (N+1, `SELECT *`), y en consultas complejas o de informes el SQL directo es más claro y rápido. Lo razonable es usar ORM para lo habitual y SQL para lo complejo, **siempre con parámetros**. La inyección sigue apareciendo en métodos "raw" del ORM con interpolación de *strings*, y en nombres de columnas u órdenes que llegan del cliente (los parámetros no sirven para identificadores: ahí hace falta lista blanca).

**Cómo reconocerlo en el código.**

```ts
// vulnerable: el email puede ser  ' OR '1'='1
db.query(`SELECT * FROM users WHERE email = '${email}'`);

// seguro: consulta parametrizada
db.query('SELECT * FROM users WHERE email = $1', [email]);

// ojo: $queryRawUnsafe / raw() con interpolación vuelven a ser vulnerables
```

**Lo que te preguntan.**
- *"¿Usarías ORM o SQL?"* ORM para CRUD y productividad; SQL para consultas complejas y rendimiento; nunca concatenar datos del usuario.
- *"¿Cómo previenes la SQL injection?"* Consultas parametrizadas, lista blanca para identificadores dinámicos (columnas de orden), mínimo privilegio para el usuario de la base de datos.

**Dónde estudiarlo.**
- [OWASP: SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html): defensas en orden de preferencia.
- [Drizzle ORM](https://orm.drizzle.team/): un ORM TypeScript cercano al SQL; su documentación muestra bien la relación entre el código y el SQL que genera.
- [SQLAlchemy](https://docs.sqlalchemy.org/): el ORM de referencia en Python, con capa ORM y capa SQL explícitas.

---

### Migraciones sin downtime (expand/contract) `Senior`

**Qué es.** Una migración es un cambio versionado del esquema que se aplica en orden en todos los entornos. **Expand/contract** (o *parallel change*) es la técnica para hacer cambios incompatibles sin cortar el servicio: (1) **expandir** añadiendo lo nuevo sin quitar lo viejo, (2) desplegar código que escribe en ambos y lee de lo nuevo, (3) migrar los datos existentes por lotes, (4) **contraer** quitando lo viejo cuando ya nadie lo usa.

**Por qué importa.** Durante un despliegue conviven la versión vieja y la nueva del código contra el mismo esquema. Renombrar una columna en un paso rompe la versión vieja. Además, algunas operaciones bloquean la tabla: crear un índice sin `CONCURRENTLY`, añadir una columna con un valor por defecto calculado, cambiar un tipo, añadir un `NOT NULL` que obliga a revisar toda la tabla. En una tabla grande, eso es una caída. Revisar migraciones generadas por IA con esta lente es trabajo senior.

**Cómo reconocerlo en el código.** Carpetas `migrations/` (Prisma, Django, Alembic, Flyway, Rails). Señales de alarma: `RENAME COLUMN` o `DROP COLUMN` en el mismo despliegue que el código que deja de usarla; `CREATE INDEX` sin `CONCURRENTLY` en tablas grandes; migraciones de datos de millones de filas en una sola transacción. Herramientas como `strong_migrations` detectan estos casos.

**Lo que te preguntan.**
- *"Hay que renombrar `name` a `full_name` en una tabla de 50 millones de filas sin parar el servicio."* Añadir `full_name`; desplegar código que escribe en ambas; rellenar por lotes; cambiar las lecturas a `full_name`; dejar de escribir `name`; borrarla en un despliegue posterior.
- *"¿Las migraciones van antes o después del despliegue del código?"* Las de expansión, antes; las de contracción, después y en otro despliegue. Cada paso tiene que ser compatible con la versión anterior y la siguiente del código.

**Dónde estudiarlo.**
- [Martin Fowler: Parallel Change](https://martinfowler.com/bliki/ParallelChange.html): la técnica expand/migrate/contract en una página.
- [Martin Fowler y Pramod Sadalage: Evolutionary Database Design](https://martinfowler.com/articles/evodb.html): cómo trabajar con esquemas que cambian continuamente.
- [Stripe: Online migrations at scale](https://stripe.com/blog/online-migrations): caso real de migración de datos sin parada en cuatro fases.
- [strong_migrations](https://github.com/ankane/strong_migrations): gema de Rails que detecta migraciones peligrosas; su README es un catálogo de qué bloquea y cómo hacerlo seguro, útil aunque no uses Rails.

---

### Connection pooling `Mid`

**Qué es.** Abrir una conexión a la base de datos es caro (TCP, TLS, autenticación, y en Postgres un proceso nuevo por conexión). Un *pool* mantiene un conjunto de conexiones abiertas que las peticiones toman y devuelven. Puede estar en la aplicación (el *pool* del driver o del ORM) o en un proceso aparte (PgBouncer, RDS Proxy, el *pooler* de Supabase o Neon).

**Por qué importa.** La base de datos acepta un número limitado de conexiones. Con 20 réplicas de la app y un *pool* de 20 cada una, son 400 conexiones: puede que Postgres no las admita. En *serverless* es peor: cada invocación puede abrir la suya. Síntomas de *pool* agotado: peticiones que se quedan esperando hasta el *timeout* (y el proxy devuelve 504) aunque la base de datos esté ociosa. Causas típicas: transacciones que no se cierran, consultas lentas o llamadas externas dentro de una transacción.

**Cómo reconocerlo en el código.** `max`/`pool_size` en la configuración del cliente, `connection_limit` en la URL de Prisma, un servicio PgBouncer en `docker-compose`, errores tipo *"timeout acquiring connection"* o *"too many clients"*.

**Lo que te preguntan.**
- *"Las peticiones se cuelgan pero la base de datos está al 5 % de CPU. ¿Qué miras?"* El *pool*: conexiones ocupadas por transacciones abiertas o fugas (conexiones que no se devuelven), y el número total de conexiones frente al límite del servidor.

**Dónde estudiarlo.**
- [PgBouncer](https://www.pgbouncer.org/): documentación oficial; explica los modos de *pooling* (sesión, transacción, sentencia) y sus limitaciones.

---

### Redis y sus usos `Mid`

**Qué es.** Un almacén clave-valor en memoria, muy rápido, con estructuras de datos (*strings*, *hashes*, listas, *sets*, *sorted sets*, *streams*), caducidad por clave (TTL) y operaciones atómicas. Desde Redis 8 (2025) vuelve a tener una licencia de código abierto (AGPLv3, junto a otras); Valkey es el *fork* con licencia BSD que respaldan la Linux Foundation y los grandes proveedores cloud. Para leer código, se usan igual.

**Por qué importa.** Aparece en casi todo backend para: **caché**, **sesiones**, ***rate limiting*** (contadores con `INCR` y caducidad), **colas** (BullMQ, Sidekiq), ***locks*** distribuidos, ***leaderboards*** (*sorted sets*), **pub/sub** y **estado efímero compartido** entre instancias. La decisión clave: Redis no es tu base de datos principal salvo que aceptes perder datos recientes (la persistencia es configurable pero no es su punto fuerte), y un *lock* en Redis no da garantías fuertes si hay fallos de red o pausas largas del proceso.

**Cómo reconocerlo en el código.** Clientes `ioredis`, `redis-py`; claves con prefijos (`session:abc`, `ratelimit:ip:1.2.3.4`); `SET key value EX 60 NX` (escribir solo si no existe, con caducidad: la base de un *lock* simple).

**Lo que te preguntan.**
- *"¿Para qué usarías Redis en esta arquitectura?"* Caché de lecturas caras, sesiones compartidas entre instancias, *rate limiting* y cola de trabajos. Y di qué pasa si Redis se cae: la app debería degradarse (ir a la base de datos) en vez de caerse.
- *"¿Por qué Redis es tan rápido?"* Todo en memoria, estructuras simples y un bucle principal de un hilo que evita bloqueos.

**Dónde estudiarlo.**
- [Redis: Understand data types](https://redis.io/docs/latest/develop/data-types/): las estructuras de datos y para qué sirve cada una.
- [Redis: Distributed locks](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/): el patrón de *lock* distribuido y sus límites.
- [Valkey](https://valkey.io/): web del *fork* abierto, compatible con Redis.

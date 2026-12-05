# 08 · Leer lo que no es código de aplicación

Muchos incidentes graves no vienen del código de negocio, sino de una migración que bloquea una tabla, un workflow de CI que expone secretos, un `terraform apply` que recrea una base de datos o una regex que se come la CPU. Estos archivos suelen revisarse con menos cuidado porque "son configuración". Un senior los lee con la misma atención que el código, porque su radio de impacto suele ser mayor.

---

### SQL y planes de ejecución (EXPLAIN) `Mid`

**Qué es.** `EXPLAIN` muestra el plan que el motor de base de datos elige para ejecutar una consulta: qué tablas recorre, con qué índices, en qué orden une y cuántas filas espera. `EXPLAIN ANALYZE` además la ejecuta y muestra tiempos y filas reales.

**Por qué importa.** Una consulta correcta puede tardar 3 ms con 1.000 filas y 30 segundos con 10 millones. El ORM esconde el SQL, y los agentes generan consultas que funcionan en el entorno de desarrollo. Leer un plan te permite decir en revisión "esto hará un recorrido completo de `orders` en cada petición" en vez de descubrirlo en producción.

**Cómo reconocerlo en el código.** Qué mirar en un plan de PostgreSQL:
- **Tipo de acceso:** `Seq Scan` (recorre toda la tabla; bien en tablas pequeñas, mal en grandes con filtros selectivos), `Index Scan`, `Index Only Scan`, `Bitmap Heap Scan`.
- **Joins:** `Nested Loop` (bien con pocas filas externas), `Hash Join`, `Merge Join`.
- **Estimado frente a real:** `rows=10` estimado y `actual rows=500000` indica estadísticas desactualizadas o una condición que el planificador no entiende.
- **Dónde se va el tiempo:** el nodo con mayor tiempo real; `Sort` o `Hash` que vuelcan a disco.
- Con `EXPLAIN (ANALYZE, BUFFERS)` ves lecturas de caché frente a disco.
- Cuidado: `EXPLAIN ANALYZE` ejecuta la consulta. Con `UPDATE` o `DELETE`, hazlo dentro de una transacción con `ROLLBACK`.

En el código: busca consultas N+1 (una consulta dentro de un bucle), `SELECT *` en tablas anchas, `LIKE '%texto'` (no usa índices B-tree), funciones sobre columnas indexadas en el `WHERE` (`WHERE lower(email) = ...` sin índice funcional) y paginación con `OFFSET` grande.

**Lo que te preguntan.**
- *"Este endpoint se ha vuelto lento. ¿Cómo lo investigas en la base de datos?"* → Identificar la consulta (logs lentos, `pg_stat_statements`), `EXPLAIN ANALYZE` con datos realistas, comparar filas estimadas y reales, buscar el nodo caro y decidir: índice, reescritura, o cambio de diseño.

**Dónde estudiarlo.**
- [PostgreSQL: Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html): la explicación oficial de cada nodo y de las estimaciones de coste (gratis).
- [PostgreSQL: EXPLAIN](https://www.postgresql.org/docs/current/sql-explain.html): referencia de opciones como `ANALYZE`, `BUFFERS` y formatos (gratis).
- [Use The Index, Luke](https://use-the-index-luke.com/): cómo funcionan los índices y cómo leer planes en varios motores (gratis).
- [explain.dalibo.com](https://explain.dalibo.com/): visualizador de planes de PostgreSQL; pega el plan y lo ves como árbol (gratis).
- [SQLite: EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html): lo mismo en SQLite, útil para practicar en local (gratis).

---

### Migraciones de base de datos `Senior`

**Qué es.** Archivos versionados que cambian el esquema o los datos de una base de datos en producción: crear tablas, añadir columnas, índices, restricciones, renombrar, rellenar datos. Se ejecutan una vez, en orden, normalmente durante el despliegue.

**Por qué importa.** Una migración mal escrita puede bloquear una tabla crítica durante minutos (la aplicación entera se queda esperando), romper la versión anterior del código que sigue desplegada durante el *rollout*, o perder datos sin vuelta atrás. Es uno de los diffs más pequeños con mayor radio de impacto, y los agentes los generan sin pensar en el tamaño de la tabla ni en el orden de despliegue.

**Cómo reconocerlo en el código.** Lo que revisas en PostgreSQL (otros motores tienen equivalentes):
- `CREATE INDEX` sin `CONCURRENTLY` en tablas grandes: bloquea escrituras mientras se construye.
- `ALTER TABLE` que toma un bloqueo exclusivo: cambiar el tipo de una columna puede reescribir la tabla entera. Pon `lock_timeout` para no dejar la cola de peticiones esperando.
- Añadir `NOT NULL` o una clave foránea sobre datos existentes: valida toda la tabla. Patrón seguro: añadir la restricción como `NOT VALID` y validarla después.
- **Renombrar o borrar columnas** que el código desplegado todavía usa. El patrón seguro es *expand/contract*: añadir lo nuevo, desplegar código que escribe en ambos, migrar datos, desplegar código que solo usa lo nuevo, y al final borrar lo viejo.
- Migraciones de datos grandes dentro de la misma transacción que el cambio de esquema; mejor por lotes y aparte.
- ¿Hay `down`/reversión? ¿Es realmente reversible o pierde datos?

**Lo que te preguntan.**
- *"¿Cómo renombras una columna en una tabla con 200 millones de filas sin parar el servicio?"* → Expand/contract: columna nueva, escritura doble, relleno por lotes, cambiar lecturas, dejar de escribir en la vieja, borrarla en un despliegue posterior.

**Dónde estudiarlo.**
- [PostgreSQL: Explicit Locking](https://www.postgresql.org/docs/current/explicit-locking.html): qué bloqueo toma cada operación y con qué entra en conflicto (gratis).
- [Parallel Change (Martin Fowler)](https://martinfowler.com/bliki/ParallelChange.html): el patrón expand/contract explicado de forma general (gratis).
- [strong_migrations](https://github.com/ankane/strong_migrations): gema de Rails cuyo README es una lista excelente de operaciones peligrosas y su alternativa segura, útil en cualquier stack (gratis).
- [Squawk](https://squawkhq.com/): linter de migraciones SQL para PostgreSQL que detecta operaciones que bloquean (gratis).

---

### Dockerfile `Mid`

**Qué es.** El archivo que describe cómo construir la imagen de contenedor de una aplicación: imagen base, dependencias del sistema, copia del código, compilación, usuario, puerto y comando de arranque. Cada instrucción crea una capa que se cachea.

**Por qué importa.** El Dockerfile decide el tamaño de la imagen, la velocidad del build, la superficie de ataque y qué secretos pueden acabar dentro. Un `COPY . .` antes de instalar dependencias invalida la caché en cada cambio; un secreto en un `ARG` queda en el historial de la imagen; ejecutar como `root` amplía el daño de cualquier vulnerabilidad.

**Cómo reconocerlo en el código.**

```dockerfile
FROM node:22-slim AS build            # ¿versión fijada? ¿imagen mínima?
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci                            # dependencias antes que el código: caché
COPY . .                              # ¿hay .dockerignore? (node_modules, .env, .git)
RUN npm run build

FROM node:22-slim                     # multi-stage: sin herramientas de build
WORKDIR /app
COPY --from=build /app/dist ./dist
COPY --from=build /app/node_modules ./node_modules
USER node                             # no root
CMD ["node", "dist/server.js"]        # forma exec: recibe señales de parada
```

Otras señales: `latest` como etiqueta (builds no reproducibles; fijar por *digest* es lo más estricto), `ENV` o `ARG` con contraseñas o tokens (usa *build secrets*), `apt-get install` sin limpiar caché, `curl | sh` de URLs externas, `CMD` en forma *shell* (`CMD node server.js`) que no reenvía señales.

**Lo que te preguntan.**
- *"¿Cómo reduces el tamaño y el tiempo de build de esta imagen?"* → Multi-stage, imagen base mínima, orden de capas de menos a más cambiante, `.dockerignore`, instalar solo dependencias de producción en la imagen final.

**Dónde estudiarlo.**
- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/): cada instrucción con su semántica exacta (gratis).
- [Docker: Building best practices](https://docs.docker.com/build/building/best-practices/): caché, imágenes base, usuarios y secretos (gratis).
- [Docker: Multi-stage builds](https://docs.docker.com/build/building/multi-stage/): cómo separar build y runtime (gratis).
- [hadolint](https://github.com/hadolint/hadolint): linter de Dockerfiles que detecta la mayoría de los problemas de arriba (gratis).

---

### YAML de CI (GitHub Actions) `Mid`

**Qué es.** Los workflows de CI/CD describen qué se ejecuta, cuándo (eventos como `push` o `pull_request`), con qué permisos y con qué secretos. En GitHub Actions viven en `.github/workflows/` y combinan pasos propios con *actions* de terceros.

**Por qué importa.** El CI tiene acceso a secretos de despliegue y permisos de escritura sobre el repositorio: es un objetivo de ataque. En marzo de 2025 la action `tj-actions/changed-files`, usada por miles de repos, fue comprometida y expuso secretos en los logs de los workflows (CVE-2025-30066). Además, el YAML es la fuente de verdad sobre cómo se prueba el proyecto: si un paso tiene `continue-on-error: true`, los tests pueden fallar sin que nadie se entere.

**Cómo reconocerlo en el código.**
- **Permisos:** ¿hay un bloque `permissions:` mínimo? Sin él, el `GITHUB_TOKEN` puede tener más permisos de los necesarios.
- **Actions de terceros fijadas por SHA completo** (`uses: org/action@<sha>`), no por etiqueta (`@v4`), que puede moverse.
- **`pull_request_target`** con checkout del código del PR: ejecuta código de un fork con acceso a secretos. Patrón peligroso conocido.
- **Inyección de expresiones:** `run: echo "${{ github.event.pull_request.title }}"` permite inyectar comandos con un título de PR. Pasa el valor por una variable de entorno.
- **Credenciales de nube:** mejor OIDC con credenciales temporales que claves de larga duración en secretos.
- Pasos que ocultan fallos: `continue-on-error`, `|| true`, tests filtrados por patrón que no incluye los nuevos.
- Trampas de YAML: valores como `no`, `on` o `08` interpretados de forma inesperada según el parser; indentación que cambia el significado.

**Lo que te preguntan.**
- *"¿Qué revisas en un PR que modifica un workflow de CI?"* → Permisos, eventos que lo disparan, actions nuevas y cómo se fijan, uso de secretos, interpolación de datos controlados por el usuario y pasos que puedan ocultar fallos.

**Dónde estudiarlo.**
- [GitHub Actions: workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax): referencia oficial de cada clave del YAML (gratis).
- [GitHub Actions: secure use reference](https://docs.github.com/en/actions/reference/security/secure-use): fijar actions por SHA, inyección de scripts, permisos del token (gratis).
- [GitHub: OIDC con proveedores de nube](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-cloud-providers): sustituir claves de larga duración por credenciales temporales (gratis).
- [Aviso CVE-2025-30066 (tj-actions/changed-files)](https://github.com/advisories/GHSA-mrrh-fwg8-r2c3): el caso real de una action comprometida (gratis).
- [actionlint](https://github.com/rhysd/actionlint) y [zizmor](https://github.com/zizmorcore/zizmor): linters de workflows; el segundo, centrado en seguridad (gratis).

---

### Terraform e infraestructura como código: leer un plan `Senior`

**Qué es.** Terraform (y su fork abierto OpenTofu) describe infraestructura en archivos `.tf`. `terraform plan` compara lo descrito con lo que existe y muestra qué va a crear, cambiar o destruir. Revisar infraestructura es, sobre todo, revisar ese plan.

**Por qué importa.** El diff de los `.tf` puede ser una línea y el plan, destruir y recrear una base de datos de producción porque cambió un atributo que fuerza reemplazo. Leer el plan antes de aplicar es la última barrera. Los agentes escriben HCL con soltura, pero no saben qué recursos de tu cuenta son críticos.

**Cómo reconocerlo en el código.** Símbolos del plan:
- `+` crear, `-` destruir, `~` modificar en sitio, `-/+` destruir y recrear (reemplazo), `<=` leer una fuente de datos.
- La frase "forces replacement" junto a un atributo: ese cambio recrea el recurso. En bases de datos, colas o buckets, eso puede significar pérdida de datos.
- El resumen final ("Plan: 2 to add, 1 to change, 1 to destroy"): cualquier `destroy` inesperado detiene la revisión.
- En el código: `lifecycle { prevent_destroy = true }` en recursos críticos, versiones de proveedores fijadas, estado remoto con bloqueo, secretos en variables sin marcar `sensitive`, recursos abiertos a `0.0.0.0/0`.

**Lo que te preguntan.**
- *"Un PR de Terraform cambia el nombre de un recurso. ¿Qué puede pasar?"* → Terraform lo interpreta como destruir el viejo y crear uno nuevo; hay que usar un bloque `moved` (o mover el estado) para que solo cambie la dirección.

**Dónde estudiarlo.**
- [Terraform: terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan): cómo se genera y qué significa cada parte del plan (gratis).
- [Terraform: Configuration Language](https://developer.hashicorp.com/terraform/language): recursos, `lifecycle`, `moved` y módulos (gratis).
- [OpenTofu: documentación](https://opentofu.org/docs/): el fork abierto de Terraform, con la misma forma de leer planes (gratis).

---

### Configuración de Nginx `Mid`

**Qué es.** Nginx es el servidor web y proxy inverso más común delante de aplicaciones. Su configuración define qué peticiones atiende (`server`), cómo las enruta (`location`), a dónde las reenvía (`proxy_pass`) y con qué cabeceras, límites y tiempos de espera.

**Por qué importa.** Errores pequeños en Nginx exponen archivos internos, rompen rutas o eliminan cabeceras de seguridad. Las reglas de prioridad de `location` no son intuitivas y explican muchos bugs del tipo "esta ruta no llega a la aplicación".

**Cómo reconocerlo en el código.**
- **Prioridad de `location`:** primero coincidencia exacta (`=`); luego el prefijo más largo; si ese prefijo lleva `^~`, se usa sin mirar regex; si no, se prueban las regex (`~`, `~*`) en el orden en que aparecen y gana la primera; si ninguna coincide, se usa el prefijo más largo.
- **`proxy_pass` con o sin barra final:** `proxy_pass http://app;` reenvía la ruta completa; `proxy_pass http://app/;` sustituye la parte que coincidió con el `location`. Una barra cambia las URLs que recibe la aplicación.
- `alias` frente a `root`, y `location /static` sin barra final: combinación conocida que permite leer archivos fuera de la carpeta prevista.
- Cabeceras: `proxy_set_header Host`, `X-Forwarded-For`, `X-Forwarded-Proto` (la aplicación las necesita para construir URLs y registrar IPs reales). `add_header` en un bloque interior anula los heredados del exterior.
- Límites y tiempos: `client_max_body_size`, `proxy_read_timeout`.

**Lo que te preguntan.**
- *"Las peticiones a `/api/users` llegan a la aplicación como `/users`. ¿Por qué?"* → Probablemente `location /api/ { proxy_pass http://app/; }`: la barra final en `proxy_pass` sustituye el prefijo que coincidió.

**Dónde estudiarlo.**
- [Nginx: Beginner's Guide](https://nginx.org/en/docs/beginners_guide.html): estructura de la configuración, `server` y `location` (gratis).
- [Nginx: módulo core, directiva location](https://nginx.org/en/docs/http/ngx_http_core_module.html): las reglas exactas de prioridad entre locations (gratis).

---

### Expresiones regulares `Junior`

**Qué es.** Un lenguaje compacto para describir patrones de texto, usado en validaciones, búsquedas, rutas, parsers y configuraciones (Nginx, CI, linters). Se leen pieza a pieza: clases de caracteres, cuantificadores, anclas, grupos y alternativas.

**Por qué importa.** Las regex son código denso que casi nadie revisa con cuidado. Un error de anclaje (`/admin/` frente a `^/admin$`) cambia una regla de seguridad; un cuantificador anidado puede provocar *backtracking* catastrófico (ReDoS) y bloquear la CPU con una entrada maliciosa. En julio de 2019, una regex con *backtracking* excesivo en una regla del WAF de Cloudflare disparó el uso de CPU y tumbó gran parte de su tráfico durante unos 27 minutos.

**Cómo reconocerlo en el código.**
- Léela en voz alta pieza a pieza o pégala en regex101 con el motor correcto (JS, Python, Go y PCRE difieren).
- **Anclas:** ¿tiene `^` y `$`? Sin ellas, `\d+` valida "abc123xyz".
- **Cuantificadores anidados** (`(a+)+`, `(.*)*`, `(\w+\s?)*$`): riesgo de ReDoS si la entrada viene del usuario. Go y RE2 no tienen este problema por diseño; JS, Python y Java sí.
- `.` no incluye saltos de línea por defecto; `.*` es voraz.
- Validar emails, URLs o HTML con regex caseras: casi siempre mejor una librería.

**Lo que te preguntan.**
- *"¿Qué riesgo tiene esta regex de validación en un endpoint público?"* → Revisar anclas (qué deja pasar) y cuantificadores anidados (ReDoS); proponer límite de longitud de entrada, una regex lineal o un motor sin backtracking.

**Dónde estudiarlo.**
- [MDN: Regular expressions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions): guía completa de la sintaxis en JavaScript (gratis).
- [regex101](https://regex101.com/): explica cada parte de una regex y la prueba contra ejemplos en varios motores (gratis).
- [OWASP: ReDoS](https://owasp.org/www-community/attacks/Regular_expression_Denial_of_Service_-_ReDoS): cómo funciona el ataque y qué patrones son vulnerables (gratis).
- [Cloudflare: detalles de la caída del 2 de julio de 2019](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/): el post-mortem de una regex que tumbó un servicio global (gratis).
- [crontab.guru](https://crontab.guru/): el equivalente para leer expresiones cron, otro mini-lenguaje que aparece en CI y jobs (gratis).

# 03 · Estrategias de despliegue

La mayoría de las caídas en producción vienen de un cambio: un despliegue, una configuración, una migración. Escribir el cambio ya es barato; lo que tiene valor es saber sacarlo sin romper nada y volver atrás en minutos si algo sale mal.

---

### Rolling, blue-green y canary `Mid`

**Qué es.**
- **Rolling update**: reemplazas las instancias de la versión vieja por la nueva poco a poco (de una en una o por lotes). Es lo que hace un Deployment de Kubernetes por defecto.
- **Blue-green**: mantienes dos entornos idénticos; *blue* sirve tráfico, despliegas en *green*, lo pruebas y cambias el router de golpe. Volver atrás es cambiar el router otra vez.
- **Canary**: mandas un porcentaje pequeño del tráfico real (1%, 5%) a la versión nueva, comparas sus métricas con las de la vieja y vas subiendo si todo va bien.

**Por qué importa.** Cada estrategia compra seguridad con dinero o complejidad. Rolling es barato pero durante un rato conviven dos versiones y el rollback también es gradual. Blue-green da un rollback instantáneo pero duplica la infraestructura y no detecta problemas que solo aparecen con carga real. Canary limita el daño a una fracción de usuarios y detecta regresiones con tráfico real, pero necesita buenas métricas por versión y, para hacerlo bien, análisis automático. En las tres, **dos versiones conviven en algún momento**, así que el código y el esquema de datos tienen que ser compatibles hacia atrás y hacia delante.

**Cómo reconocerlo en el código.** `strategy: RollingUpdate` con `maxSurge`/`maxUnavailable` en un Deployment; dos Deployments `app-blue`/`app-green` y un Service cuyo selector cambia; recursos de Argo Rollouts o Flagger con pasos `setWeight: 5`; reglas de peso en el balanceador o en una `HTTPRoute` de Gateway API.

**Lo que te preguntan.**
- *¿Canary o blue-green para un servicio de pagos?* Canary, con análisis automático de errores y latencia por versión y rollback automático; el blue-green no te avisa de un bug que solo aparece con el 1% de las tarjetas.
- *¿Qué tiene que cumplir el código para un rolling update?* Compatibilidad entre versiones: la vieja y la nueva leen y escriben los mismos datos y mensajes sin romperse.

**Dónde estudiarlo.**
- [Blue Green Deployment (Martin Fowler)](https://martinfowler.com/bliki/BlueGreenDeployment.html) y [Canary Release (Martin Fowler)](https://martinfowler.com/bliki/CanaryRelease.html): definiciones claras y trade-offs.
- [Canarying Releases (Google SRE Workbook)](https://sre.google/workbook/canarying-releases/): cómo elegir métricas, tamaño y duración de un canary (gratis).
- [Automated Canary Analysis at Netflix with Kayenta (Netflix Tech Blog)](https://netflixtechblog.com/automated-canary-analysis-at-netflix-with-kayenta-3260bc7acc69): análisis estadístico automático de canaries en producción.
- [Deployments (Kubernetes)](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/): cómo funciona el rolling update y el rollback en Kubernetes.

---

### Feature flags y dark launches `Mid`

**Qué es.** Un **feature flag** (o *toggle*) es una condición en el código que activa o desactiva una funcionalidad sin desplegar de nuevo, a menudo por usuario, porcentaje o región. Un **dark launch** despliega código nuevo a producción y lo ejecuta con tráfico real sin que el usuario vea el resultado (por ejemplo, llamando al servicio nuevo en paralelo y descartando su respuesta) para medir rendimiento y errores.

**Por qué importa.** Los flags separan **desplegar** (el código está en producción) de **lanzar** (los usuarios lo ven). Eso permite integrar en `main` código a medio terminar, hacer lanzamientos progresivos, tests A/B y tener un "interruptor de emergencia" (*kill switch*). El coste es deuda: cada flag duplica caminos de código que hay que probar, y los flags que nunca se borran se acumulan hasta que nadie sabe qué combinación está activa. Un flag mal configurado también puede tirar producción: trátalos como cambios de configuración, con revisión y auditoría.

**Cómo reconocerlo en el código.** `if (flags.isEnabled("new-checkout", user))`, SDKs de LaunchDarkly, Unleash, Flagsmith, GrowthBook o el estándar OpenFeature; ficheros de flags en el repositorio. Señal de deuda: flags con fechas de hace dos años y sin dueño.

**Lo que te preguntan.**
- *¿Qué tipos de feature flags hay?* Fowler distingue de *release* (temporales), de experimento (A/B), operacionales (*kill switches*, de larga vida) y de permisos (por plan o cliente). Cada tipo tiene una vida y una gestión distintas.

**Dónde estudiarlo.**
- [Feature Toggles (Pete Hodgson, martinfowler.com)](https://martinfowler.com/articles/feature-toggles.html): la guía de referencia sobre tipos de flags, cómo implementarlos y cómo no ahogarse en ellos.
- [Dark Launching (Martin Fowler)](https://martinfowler.com/bliki/DarkLaunching.html): el concepto en una página.
- [OpenFeature](https://openfeature.dev/): estándar abierto (CNCF) de API para feature flags, independiente del proveedor.

---

### Rollback y roll-forward `Mid`

**Qué es.** **Rollback** es volver a la versión anterior conocida como buena. **Roll-forward** es arreglar el problema desplegando una versión nueva. Mitigar primero (rollback, apagar un flag, desviar tráfico) y diagnosticar después es la regla general durante un incidente.

**Por qué importa.** El rollback es la herramienta más potente para reducir el tiempo de recuperación, pero solo funciona si es rápido, está ensayado y el cambio es reversible. Lo que lo rompe: migraciones destructivas de base de datos, mensajes en un formato nuevo que la versión vieja no entiende, cambios de configuración desplegados por otra vía. Un equipo maduro puede volver atrás en minutos y sin reunión.

**Cómo reconocerlo en el código.** `kubectl rollout undo`, `helm rollback`, despliegues que referencian versiones inmutables (es fácil apuntar a la anterior), *runbooks* con el comando exacto de rollback. Señal de alarma: un PR que mezcla código y una migración que borra una columna.

**Lo que te preguntan.**
- *Después de desplegar, la tasa de errores sube un 3%. ¿Qué haces?* Rollback (o apagar el flag) primero, investigar después. Solo hago roll-forward si el rollback es imposible o más arriesgado.

**Dónde estudiarlo.**
- [Release Engineering (Google SRE Book)](https://sre.google/sre-book/release-engineering/): builds herméticos, despliegues reproducibles y por qué el rollback debe ser trivial (gratis).
- [Release It! 2nd ed. (Michael Nygard, Pragmatic Bookshelf)](https://pragprog.com/titles/mnee2/release-it-second-edition/): el libro de referencia sobre cómo diseñar software que sobrevive a producción, incluido el despliegue (de pago).

---

### Migraciones compatibles (expand / contract) `Senior`

**Qué es.** Un patrón para cambiar esquemas de base de datos o contratos de API sin parar el servicio y sin romper a la versión que aún está corriendo. Se hace en fases: **expand** (añadir lo nuevo sin quitar lo viejo: columna nueva *nullable*, escritura doble), **migrar** (rellenar datos en segundo plano, mover lecturas a lo nuevo) y **contract** (borrar lo viejo cuando ningún código lo usa). Fowler lo llama *Parallel Change*.

**Por qué importa.** Renombrar una columna en un solo despliegue rompe la versión vieja que sigue sirviendo tráfico durante el rolling update y hace imposible el rollback. El patrón expand/contract cuesta varios despliegues, pero cada paso es reversible. También hay trampas físicas: un `ALTER TABLE` que bloquea una tabla grande durante minutos, un índice creado sin `CONCURRENTLY` en Postgres, un *backfill* que satura la base de datos. Un agente genera la migración en segundos; tú tienes que detectar si es segura.

**Cómo reconocerlo en el código.** Migraciones (`migrations/`, Alembic, Prisma, Flyway, Rails) que hacen `DROP COLUMN` o `RENAME` en el mismo PR que cambia el código; `NOT NULL` sin valor por defecto sobre una tabla con millones de filas; índices sin `CONCURRENTLY`. Lo sano: PRs separados para cada fase y un *backfill* por lotes con límite de ritmo.

```sql
-- Fase 1 (expand): convive con el código viejo
ALTER TABLE users ADD COLUMN email_normalized text NULL;
-- Fase 2: el código escribe en las dos; un job rellena por lotes
-- Fase 3: el código lee solo de la nueva
-- Fase 4 (contract), semanas después:
ALTER TABLE users DROP COLUMN email_legacy;
```

**Lo que te preguntan.**
- *¿Cómo renombras una columna sin downtime?* Expand/contract: columna nueva, escritura doble, *backfill*, cambiar lecturas, dejar de escribir en la vieja, borrarla. Cada paso es un despliegue reversible.

**Dónde estudiarlo.**
- [Parallel Change (Martin Fowler)](https://martinfowler.com/bliki/ParallelChange.html): el patrón expand/migrate/contract en abstracto.
- [Online migrations at scale (Stripe)](https://stripe.com/blog/online-migrations): cómo Stripe migró cientos de millones de objetos en producción con escritura doble en cuatro fases.

# 02 · CI/CD

Si la IA produce cambios más rápido de lo que una persona puede revisarlos, el pipeline es la red de seguridad que no se cansa. Tienes que saber leer un workflow, entender qué bloquea un merge y qué llega a producción sin que nadie lo toque.

---

### Integración continua y pipelines `Junior`

**Qué es.** La **integración continua (CI)** consiste en integrar los cambios en la rama principal a menudo (al menos a diario) y que cada integración dispare un proceso automático: compilar, pasar linters y tests, construir artefactos. Un **pipeline** es esa secuencia de pasos (*stages*/*jobs*) definida como código en el repositorio.

**Por qué importa.** CI convierte "funciona en mi máquina" en "funciona en un entorno limpio y reproducible". Ramas que viven semanas generan conflictos enormes y bugs de integración; ramas cortas más CI rápida los evitan. Un pipeline lento (30 minutos o más) empuja a la gente a saltárselo o a acumular cambios, así que su velocidad es un problema de ingeniería real: caché de dependencias, paralelismo, tests divididos por *shards*.

**Cómo reconocerlo en el código.** `.github/workflows/*.yml`, `.gitlab-ci.yml`, `Jenkinsfile`, `.circleci/config.yml`. Mira qué se ejecuta en `pull_request` y qué en `push` a `main`, y si los pasos usan las mismas versiones que producción.

**Lo que te preguntan.**
- *¿Qué es CI de verdad, más allá de tener GitHub Actions?* Integrar a menudo en `main`, con build automático y una suite que da confianza, y arreglar el build roto antes que cualquier otra cosa.

**Dónde estudiarlo.**
- [Continuous Integration (Martin Fowler)](https://martinfowler.com/articles/continuousIntegration.html): el artículo de referencia, revisado en 2024, con las prácticas y el porqué de cada una.
- [Software Engineering at Google, cap. 23: Continuous Integration](https://abseil.io/resources/swe-book/html/ch23.html): CI a escala, presubmit vs. postsubmit y cómo decidir qué tests correr (gratis).

---

### GitHub Actions: leer un workflow `Junior`

**Qué es.** GitHub Actions ejecuta *workflows* definidos en YAML. Un workflow se dispara por eventos (`push`, `pull_request`, `schedule`, `workflow_dispatch`), contiene *jobs* que corren en *runners* (máquinas), y cada job tiene *steps* que ejecutan comandos o *actions* reutilizables (`uses: actions/checkout@...`).

**Por qué importa.** Es el CI más común en proyectos nuevos y el que un agente te va a generar por defecto. También es superficie de ataque: un workflow con permisos amplios, que ejecuta código de forks o que usa actions de terceros sin fijar, es una puerta de entrada a tus secretos. Varios de los incidentes de supply chain de 2025-2026 empezaron comprometiendo pipelines de CI (ver [09-seguridad.md](09-seguridad.md)).

**Cómo reconocerlo en el código.**

```yaml
on: pull_request
permissions:
  contents: read          # mínimo privilegio: el token no puede escribir
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@<sha-completo>   # fijado a commit, no a tag
      - uses: actions/setup-node@<sha-completo>
        with: { node-version: 22, cache: npm }
      - run: npm ci                             # instala exacto desde el lockfile
      - run: npm test
```

Señales de alarma: `pull_request_target` combinado con checkout del código del PR, `permissions: write-all`, secretos en `run:` impresos en logs, `uses: alguien/action@main`.

**Lo que te preguntan.**
- *¿Por qué fijar las actions a un SHA y no a `v4`?* Porque un tag se puede mover; si comprometen la action, tu pipeline ejecuta el código nuevo sin que cambies nada.

**Dónde estudiarlo.**
- [GitHub Actions documentation](https://docs.github.com/en/actions): conceptos de workflows, jobs, runners y eventos.
- [Secure use reference (GitHub Docs)](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions): permisos del `GITHUB_TOKEN`, actions de terceros, inyección de scripts. Obligatorio.
- [OpenID Connect en GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/about-security-hardening-with-openid-connect): desplegar a la nube con credenciales temporales en lugar de claves guardadas como secretos.

---

### Checks obligatorios y protección de ramas `Mid`

**Qué es.** Reglas en el repositorio que impiden hacer merge a `main` si no se cumplen condiciones: checks de CI en verde, una o más aprobaciones de revisión, conversaciones resueltas, rama actualizada, commits firmados. En GitHub se configuran con *rulesets* (o la protección de ramas clásica) y pueden incluir CODEOWNERS para exigir la revisión de ciertos equipos en ciertas rutas.

**Por qué importa.** Es lo que convierte las buenas prácticas en obligatorias. Sin checks obligatorios, un PR generado por un agente puede llegar a `main` con los tests rojos. Las decisiones con trade-off: cuántas aprobaciones, si los administradores pueden saltarse las reglas, y si se usa *merge queue* para que cada PR se pruebe contra el `main` real antes de entrar.

**Cómo reconocerlo en el código.** `CODEOWNERS`, workflows con nombres estables (los checks obligatorios se referencian por nombre), `merge_group` como evento en los workflows (merge queue). Lo demás vive en la configuración del repositorio, no en el código: pregúntalo.

**Lo que te preguntan.**
- *¿Qué checks harías obligatorios en un repo de backend?* Build, tests, lint y tipos, escaneo de secretos y dependencias, y una aprobación humana. Más allá de eso, depende del riesgo del repositorio.

**Dónde estudiarlo.**
- [About rulesets (GitHub Docs)](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets): qué reglas existen y cómo se combinan.

---

### Artefactos `Mid`

**Qué es.** Un artefacto es el resultado inmutable de un build: una imagen de contenedor, un binario, un paquete, un bundle de frontend. La regla de oro es **construir una vez y promover el mismo artefacto** por los entornos (staging, producción), identificado por versión o digest, en lugar de recompilar en cada entorno.

**Por qué importa.** Si recompilas para producción, lo que despliegas no es exactamente lo que probaste: otra versión de una dependencia, otra caché. Con un artefacto inmutable puedes saber qué está corriendo, volver atrás desplegando el anterior y demostrar de dónde salió (procedencia, firmas, SBOM). Las *artifact attestations* de GitHub o Sigstore firman qué workflow produjo qué artefacto.

**Cómo reconocerlo en el código.** Imágenes etiquetadas con el SHA del commit o referenciadas por digest (`@sha256:...`); `actions/upload-artifact` entre jobs; manifiestos de despliegue que solo cambian la etiqueta de la imagen. Señal de alarma: `image: miapp:latest` en producción.

**Lo que te preguntan.**
- *¿Por qué no usar `latest` en producción?* No sabes qué versión corre, no puedes volver atrás de forma fiable y dos nodos pueden ejecutar versiones distintas.

**Dónde estudiarlo.**
- [Store and share data with workflow artifacts (GitHub Docs)](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-what-your-workflow-does/storing-and-sharing-data-from-a-workflow): cómo pasar artefactos entre jobs.
- [Artifact attestations (GitHub Docs)](https://docs.github.com/en/actions/concepts/security/artifact-attestations): procedencia firmada de lo que construye tu pipeline.

---

### Entrega continua vs. despliegue continuo `Mid`

**Qué es.** **Entrega continua (continuous delivery)**: cada cambio que pasa el pipeline queda listo para producción, y desplegar es una decisión de negocio que se toma con un botón. **Despliegue continuo (continuous deployment)**: cada cambio que pasa el pipeline se despliega a producción automáticamente, sin intervención humana.

**Por qué importa.** El despliegue continuo exige más madurez: tests en los que confías, despliegues progresivos, feature flags para separar "desplegar" de "lanzar", monitorización y rollback automáticos. A cambio, cada despliegue es pequeño y fácil de diagnosticar. Los informes DORA llevan una década mostrando que los equipos que despliegan a menudo y en pequeño también fallan menos y se recuperan antes. En entornos regulados o con apps móviles (revisión de la tienda) la entrega continua suele ser el techo práctico.

**Cómo reconocerlo en el código.** Un job `deploy` que corre en cada push a `main` sin `environment` con aprobación manual = despliegue continuo. Un `workflow_dispatch` o un `environment: production` con revisores requeridos = entrega continua.

**Lo que te preguntan.**
- *¿Qué son las métricas DORA?* Hoy son cinco. De velocidad (*throughput*): frecuencia de despliegue, *change lead time* y tiempo de recuperación tras un despliegue fallido. De inestabilidad: *change fail rate* y *deployment rework rate* (despliegues no planificados para arreglar algo). La idea clave es que velocidad y estabilidad no compiten: los mejores equipos tienen las dos.

**Dónde estudiarlo.**
- [Continuous Delivery (Martin Fowler)](https://martinfowler.com/bliki/ContinuousDelivery.html): la distinción entre entrega y despliegue continuo en una página.
- [continuousdelivery.com (Jez Humble)](https://continuousdelivery.com/): principios y patrones del autor del libro canónico.
- [DORA's software delivery performance metrics](https://dora.dev/guides/dora-metrics-four-keys/): definición oficial y actual de las métricas.
- [Software Engineering at Google, cap. 24: Continuous Delivery](https://abseil.io/resources/swe-book/html/ch24.html): cómo lo aplica Google (gratis).

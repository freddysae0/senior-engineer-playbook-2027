# 09 · Calidad, operaciones y seguridad

Cuando la IA escribe casi todo el código, lo que distingue a un ingeniero senior es lo que pasa antes y después de escribirlo: saber si los tests protegen algo, sacar un cambio a producción sin romper nada, ver qué está pasando cuando algo falla, arreglarlo de forma que no vuelva y no dejar entrar una vulnerabilidad o una dependencia comprometida. Este capítulo cubre esa parte del oficio: testing, CI/CD, despliegues, contenedores, infraestructura como código, observabilidad, SRE, depuración en producción, seguridad y rendimiento. No hace falta saber teclear un manifiesto de Kubernetes de memoria, pero sí leerlo y ver lo que le falta.

## Índice

| Archivo | Temas |
|---|---|
| [01-testing.md](01-testing.md) | Tipos de test, pirámide / trofeo / honeycomb, test doubles, tests deterministas, flaky, property-based testing, fuzzing, cobertura y mutation testing, herramientas, cómo leer una suite |
| [02-ci-cd.md](02-ci-cd.md) | Integración continua, GitHub Actions, checks obligatorios, artefactos, entrega vs. despliegue continuo |
| [03-estrategias-de-despliegue.md](03-estrategias-de-despliegue.md) | Rolling, blue-green, canary, feature flags, dark launches, rollback, migraciones expand/contract |
| [04-contenedores-y-kubernetes.md](04-contenedores-y-kubernetes.md) | Docker (imágenes, capas, multi-stage), Kubernetes para leer manifiestos, cuándo no hace falta |
| [05-infraestructura-como-codigo-y-cloud.md](05-infraestructura-como-codigo-y-cloud.md) | Terraform / OpenTofu / Pulumi, estado y plan, vocabulario cloud en AWS, GCP y Azure |
| [06-observabilidad.md](06-observabilidad.md) | Logs, métricas y trazas, OpenTelemetry, RED / USE / golden signals, alertas y cardinalidad |
| [07-sre-e-incidentes.md](07-sre-e-incidentes.md) | SLI / SLO / SLA, error budgets, guardias, gestión de incidentes, postmortems y runbooks |
| [08-depurar-en-produccion.md](08-depurar-en-produccion.md) | El método paso a paso, técnicas para acotar, buscar la clase de bug |
| [09-seguridad.md](09-seguridad.md) | OWASP Top 10:2025, OWASP API Top 10, inyección, autenticación, secretos, mínimo privilegio, supply chain (SBOM, SLSA, incidentes npm 2025-2026), SAST/DAST, threat modeling |
| [10-rendimiento.md](10-rendimiento.md) | Profiling y flame graphs, benchmarks, pruebas de carga con k6, presupuestos de rendimiento |

## Si solo tienes una semana

1. **Día 1: tests.** Lee [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) y [Test Double](https://martinfowler.com/bliki/TestDouble.html). Coge un PR con tests generados por IA y aplica la lista de "Leer una suite de tests" de [01-testing.md](01-testing.md).
2. **Día 2: CI/CD y despliegues.** Lee un workflow de GitHub Actions real con la [guía de uso seguro](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) al lado. Después, [Feature Toggles](https://martinfowler.com/articles/feature-toggles.html) y [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html).
3. **Día 3: contenedores.** Haz un `Dockerfile` multi-stage y lee un Deployment de Kubernetes buscando `resources`, *probes* y `securityContext` ([04](04-contenedores-y-kubernetes.md)).
4. **Día 4: observabilidad.** Lee [Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) y el [método RED](https://grafana.com/blog/2018/08/02/the-red-method-how-to-instrument-your-services/). Entiende por qué `user_id` no va en una etiqueta de métrica.
5. **Día 5: SRE.** Lee [Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) y [Postmortem Culture](https://sre.google/sre-book/postmortem-culture/). Lee tres postmortems de [danluu/post-mortems](https://github.com/danluu/post-mortems).
6. **Día 6: seguridad.** Repasa el [OWASP Top 10:2025](https://top10.owasp.org/2025/0x00_2025-Introduction) y el [API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0x11-t10/), y lee la cronología de [ataques a npm de Unit 42](https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/).
7. **Día 7: depuración.** Lee [Effective Troubleshooting](https://sre.google/sre-book/effective-troubleshooting/) y prepara, con el método de [08-depurar-en-produccion.md](08-depurar-en-produccion.md), la historia de un bug real que hayas resuelto para contarla en una entrevista.

## Autoevaluación

Si puedes responder a estas preguntas en voz alta, con ejemplos y sin mirar, dominas el capítulo.

1. Te llega un PR con 30 tests generados por IA, todos en verde. ¿Cómo decides en diez minutos si protegen algo? Nombra al menos cuatro señales de que no lo hacen.
2. ¿Qué forma debería tener la suite de tests de un servicio CRUD con poca lógica de dominio, y por qué ahí la pirámide clásica se queda corta?
3. Explica la diferencia entre stub, mock, fake y spy, y qué riesgo concreto tiene mockear la base de datos.
4. ¿Cómo harías determinista un test de una función que depende de la hora actual y de un número aleatorio?
5. Tenemos un 92% de cobertura. ¿Qué te dice y qué no? ¿Qué herramienta usarías para saber si los tests detectarían un bug?
6. ¿Qué diferencia hay entre entrega continua y despliegue continuo? ¿Qué necesita un equipo para permitirse el segundo?
7. ¿Por qué fijar una GitHub Action a un SHA completo? ¿Qué permisos debería tener el `GITHUB_TOKEN` por defecto?
8. Compara rolling, blue-green y canary: coste, velocidad de rollback y qué tipo de fallo detecta cada uno.
9. ¿Cómo renombrarías una columna de una tabla de 200 millones de filas sin downtime y pudiendo volver atrás en cada paso?
10. Lee mentalmente un Deployment sin `resources`, sin `readinessProbe` y con `image: api:latest`. ¿Qué tres problemas causará en producción?
11. ¿Qué significa `forces replacement` en un plan de Terraform y por qué es lo primero que buscas? ¿Dónde debe vivir el estado?
12. Explica RED, USE y las cuatro golden signals. ¿Por qué percentiles y no medias? ¿Qué es un problema de cardinalidad?
13. Define SLI, SLO, SLA y error budget para una API de pagos. ¿Qué pasa cuando el error budget llega a cero?
14. Estás de guardia y la tasa de errores sube al 15% justo después de un despliegue. Cuenta los primeros 15 minutos y lo que haces después de mitigar.
15. Explica cómo funcionaron los gusanos de npm de 2025-2026 y qué cinco controles concretos aplicarías en tu repositorio y en tu CI para protegerte. ¿Qué es un SBOM y qué aporta SLSA?

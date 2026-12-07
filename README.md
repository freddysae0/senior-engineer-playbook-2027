# Playbook: Software Engineer Senior en 2027

Todo lo que necesitas saber para entrar a trabajar como ingeniero de software, y crecer hasta senior, cuando la mayor parte del código ya la escribe la IA.

> **La idea:** ya no necesitas escribir cada línea, pero sí necesitas **leerla, entenderla y responder por ella**. En una empresa grande tienes que tener el control de lo que haces y saber por qué lo haces. Este playbook reúne lo que tienes que conocer para eso: leer código, arquitecturas, metodologías (DDD, TDD, Spec-Driven Development, ODD...), backend, system design, design systems, trabajo con agentes de IA y cómo demostrarlo en una entrevista.

Actualizado a diciembre de 2026.

## Por dónde empezar

1. Lee [00 · Mentalidad](00-mentalidad/) (5 minutos): por qué el playbook está organizado así.
2. Elige tu ruta en la [ruta de estudio](00-mentalidad/01-ruta-de-estudio.md): de cero a primer trabajo, de mid a senior, entrevista en 4 semanas o recién llegado a una empresa.
3. Al final de cada capítulo hay una **autoevaluación**. Úsala para saber qué te falta.

## Diccionario

¿Te has encontrado una palabra que no entiendes? Búscala en el **[Diccionario](DICCIONARIO/)**: los 2.755 términos técnicos que aparecen en el playbook (siglas, conceptos, herramientas, patrones), ordenados de la A a la Z y explicados en pocas frases. Entra en la letra por la que empieza la palabra, búscala con Ctrl+F y vuelve a lo que estabas leyendo. Cada entrada te dice en qué capítulos se explica a fondo.

## Capítulos

| # | Capítulo | Qué aprendes |
| --- | --- | --- |
| 00 | [Mentalidad](00-mentalidad/) | La tesis del playbook, qué pierde y qué gana peso, y la [ruta de estudio](00-mentalidad/01-ruta-de-estudio.md) |
| 01 | [**Leer código**](01-leer-codigo/) | El capítulo central. Método para entrar en un repo desconocido, herramientas (LSP, ripgrep, debugger), arqueología con git, code review, leer código generado por IA, leer tipos, leer otros lenguajes e infraestructura, y las entrevistas de lectura de código (review contra design doc, Bug Squash) |
| 02 | [Fundamentos](02-fundamentos/) | Complejidad, estructuras de datos, algoritmos, cómo funciona un ordenador, concurrencia, redes, representación de datos, Git por dentro, paradigmas, y el estado de las entrevistas algorítmicas en 2026 |
| 03 | [Backend](03-backend/) | El viaje de una petición, HTTP, diseño de APIs, autenticación y autorización, datos sensibles y RGPD, webhooks y pagos, colas y cron, bases de datos (índices, transacciones, N+1, migraciones), caché, escalado y robustez |
| 04 | [Arquitectura](04-arquitectura/) | Principios (SOLID, acoplamiento, Ley de Conway), patrones de diseño, estilos (capas, hexagonal, clean, monolito modular, microservicios, event-driven, CQRS, event sourcing...), patrones distribuidos, anti-patrones, ADRs y C4, y cómo identificar la arquitectura de un repo en 15 minutos |
| 05 | [Metodologías](05-metodologias/) | DDD, TDD, BDD, Spec-Driven Development, Observability/Outcome-Driven Development, Eval-Driven Development, API-first, Agile, Scrum, Kanban, Shape Up, DORA, trunk-based development y prácticas de equipo |
| 06 | [System design](06-system-design/) | El framework de la entrevista, bloques de construcción, datos distribuidos (replicación, sharding, CAP), fiabilidad, sistemas en tiempo real con estado, diez problemas clásicos y diseño con LLMs |
| 07 | [Frontend y design systems](07-frontend-y-design-systems/) | Qué es un design system, design tokens a fondo (especificación DTCG, theming, pipeline Figma → código), componentes, accesibilidad, design-to-code con IA, y el frontend que necesitas para leer código: navegador, renderizado, frameworks, CSS y rendimiento |
| 08 | [Ingeniería con IA](08-ingenieria-con-ia/) | Niveles de uso y herramientas, context engineering, flujo de trabajo con agentes, verificar su trabajo, seguridad, qué dice la evidencia sobre productividad, construir productos con LLMs y cómo cambian las entrevistas |
| 09 | [Calidad, operaciones y seguridad](09-calidad-operaciones-seguridad/) | Testing, CI/CD, despliegues, contenedores y Kubernetes, IaC y cloud, observabilidad, SRE e incidentes, depurar en producción, seguridad (OWASP, supply chain) y rendimiento |
| 10 | [Carrera y entrevistas](10-carrera-y-entrevistas/) | El proceso de entrevista en 2026, qué significa mid, senior y staff, behavioral, comunicar en la entrevista técnica, CV, negociación, los primeros 90 días, el trabajo diario de un senior y el mercado laboral |

## Cómo está escrito cada tema

Todos los temas siguen el mismo formato, para que puedas leer en diagonal:

- **Qué es**: la definición en pocas frases.
- **Por qué importa**: cuándo aparece en el trabajo y qué decisión te permite tomar.
- **Cómo reconocerlo en el código**: las señales que ves al leer un repositorio.
- **Lo que te preguntan**: preguntas típicas de entrevista y la idea de la respuesta.
- **Dónde estudiarlo**: enlaces comprobados a documentación oficial, libros y cursos, marcados como gratis o de pago.

Cada tema lleva una etiqueta de nivel: `Junior` (lo mínimo para entrar), `Mid` (para trabajar solo) o `Senior` (para decidir y enseñar).

## Sobre las fuentes

- Los enlaces se comprobaron uno a uno en diciembre de 2026. Si encuentras uno roto, abre un issue.
- Los formatos de entrevista de empresas concretas vienen, salvo que se diga lo contrario, de relatos de candidatos y webs de preparación, no de anuncios oficiales. El texto lo indica en cada caso.
- Las cifras de estudios (productividad con IA, código vulnerable, mercado laboral) llevan su fuente y sus límites. Muchas cambian cada pocos meses.

## Ejercicios de lectura de código

100 preguntas de opción múltiple en JavaScript, TypeScript, Python, Java, C#, Go, Rust, SQL, Bash y PHP. Ninguna es de memorizar sintaxis: todas son de leer código y darte cuenta de qué hace, qué imprime o qué está mal (N+1, bugs, seguridad, concurrencia, tipos). Cada una trae su explicación y el enlace al tema que la cubre. Se hacen en la [web](https://freddysae0.github.io/senior-engineer-playbook-2027/ejercicios/), que guarda tu progreso en el navegador.

Las preguntas viven en `ejercicios/datos/*.json`; `python tools/ejercicios/validar.py` comprueba el formato antes de publicar.

## La web

Todo el playbook se puede leer también como web, con aspecto de cuaderno de apuntes. Se genera a partir de estos mismos archivos markdown, así que cualquier cambio aquí se publica solo.

Para verla en local:

```bash
pip install -r site/requirements.txt
python site/build.py          # genera la web en _site/
python -m http.server -d _site 8000
```

El diccionario se regenera con `python tools/diccionario/generar.py` a partir de las entradas de `tools/diccionario/entradas/`.

## Contribuir

Las reglas de estilo están en [CONTRIBUTING.md](CONTRIBUTING.md). Las correcciones y los enlaces nuevos son bienvenidos por pull request.

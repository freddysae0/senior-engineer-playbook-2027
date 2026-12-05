# 08 · El trabajo diario de un senior

En una empresa grande, un senior escribe menos código del que la gente imagina, y en 2026 todavía menos porque buena parte lo genera un agente. El grueso del trabajo es **decidir, escribir, revisar y coordinar**: documentos de diseño, revisiones de PRs, estimaciones, conversaciones con producto, guardias y mentoring. Este capítulo es también material de entrevista: casi todas las preguntas behavioral de senior salen de aquí.

---

### Design docs y RFCs `Senior`

**Qué es.** Un documento que propone una solución antes de construirla: contexto y problema, objetivos y no-objetivos, diseño propuesto, alternativas consideradas con sus trade-offs, riesgos, plan de despliegue y preguntas abiertas. "RFC" (*request for comments*) se usa en muchas empresas para el mismo tipo de documento cuando se circula a una audiencia amplia para recoger comentarios.

**Por qué importa.** Es la herramienta principal de un senior para influir sin autoridad: alinea a varios equipos, detecta problemas cuando cambiar es barato y deja constancia de por qué se decidió algo. Con agentes de IA, un buen design doc es también la mejor especificación que les puedes dar. Trade-off: escribir un documento para cada cambio pequeño frena al equipo; úsalo cuando hay varias opciones razonables, varios equipos implicados o un coste alto de equivocarse.

**Cómo reconocerlo en el código.** En repositorios sanos verás una carpeta `docs/design/` o `rfcs/`, enlaces a documentos desde los PRs grandes y comentarios del tipo "ver RFC-042". Si cada decisión importante solo existe en un hilo de chat, falta esta práctica.

**Lo que te preguntan.**
- "Cuéntame un design doc que escribiste." Problema, alternativas, la objeción más fuerte que recibiste y cómo cambió el diseño por ella.
- "¿Cuándo no escribirías un design doc?" Cuando el cambio es pequeño, reversible y con una opción obvia.

**Dónde estudiarlo.**
- [Design docs at Google (Malte Ubl)](https://www.industrialempathy.com/posts/design-docs-at-google/) (gratis): estructura, cuándo merece la pena y cuándo no.
- [Engineering Planning with RFCs, Design Documents and ADRs (The Pragmatic Engineer)](https://newsletter.pragmaticengineer.com/p/rfcs-and-design-docs) (de pago, inicio gratis): cómo evolucionó el proceso de RFCs en Uber y cómo lo usan otras empresas grandes.

---

### Documentar decisiones: ADRs `Senior`

**Qué es.** Un *Architecture Decision Record* es un documento muy corto (una página) que registra una decisión: contexto, decisión, estado (propuesta, aceptada, sustituida) y consecuencias. Se guarda en el repositorio junto al código.

**Por qué importa.** Dentro de dos años nadie recordará por qué se eligió una cola en vez de llamadas síncronas. Sin ADRs, alguien (o un agente) "arreglará" la decisión sin entender sus razones. Son más ligeros que un design doc y sirven para decisiones que no merecen uno.

**Cómo reconocerlo en el código.** Una carpeta `docs/adr/` con archivos numerados (`0007-usar-postgres-para-reservas.md`).

**Lo que te preguntan.**
- "¿Cómo documentáis las decisiones en tu equipo?" Una respuesta con ADRs o design docs, y un ejemplo de cuándo te salvaron, es una buena señal.

**Dónde estudiarlo.**
- [Documenting Architecture Decisions (Michael Nygard)](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) (gratis): el artículo original, breve.
- [adr.github.io](https://adr.github.io/) (gratis): plantillas y herramientas.

---

### Descripciones de PR `Mid`

**Qué es.** El texto que acompaña a un pull request: qué cambia, por qué, cómo se ha probado y qué debería mirar con más atención quien revisa.

**Por qué importa.** Un PR sin descripción obliga al revisor a reconstruir tu razonamiento a partir del diff. Cuando el código lo ha generado un agente, la descripción es donde demuestras que tú lo entiendes y respondes por él. Además queda en el historial: es documentación que se encuentra con `git blame`.

**Cómo reconocerlo en el código.** PRs titulados "fix", "cambios" o "wip" con diffs de 2.000 líneas son la señal de que falta esta práctica.

Estructura mínima:
```markdown
## Qué y por qué
Añade reintentos con backoff al cliente de pagos. El proveedor devuelve 503
en picos y hoy fallamos el pedido entero (incidente INC-1234).

## Cómo
- Reintento solo en 503/504 y timeouts, máximo 3, backoff exponencial con jitter.
- Clave de idempotencia por pedido para no cobrar dos veces.

## Cómo se ha probado
Tests unitarios del cliente + prueba en staging forzando 503.

## Dónde mirar
La generación de la clave de idempotencia (payments/client.py, línea 80).
```

**Lo que te preguntan.**
- "¿Qué pones en un buen PR?" Qué, por qué, cómo se ha probado, riesgos. Y que sea pequeño.

**Dónde estudiarlo.**
- [Google Engineering Practices: descripciones de cambios](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) (gratis): la guía más citada sobre el tema.

---

### Revisar código (incluido el generado por IA) `Mid`

**Qué es.** Leer el cambio de otra persona o de un agente para detectar errores, problemas de diseño y riesgos antes de que lleguen a producción, y hacerlo de forma que el autor aprenda.

**Por qué importa.** En 2026 es probablemente la habilidad más importante del oficio: el volumen de código crece mucho más rápido que la capacidad de revisarlo. En la encuesta de Stack Overflow de 2026, dos de cada tres desarrolladores usan agentes de código, y el 93 % dice que necesita ver las fuentes para fiarse de lo que produce la IA. El cuello de botella es la revisión. Un buen revisor prioriza: corrección y seguridad primero, diseño después, estilo al final (y el estilo, mejor que lo resuelva un linter).

**Cómo reconocerlo en el código.** Señales típicas de código generado sin revisar: abstracciones innecesarias, manejo de errores genérico que oculta fallos, tests que repiten la implementación en vez de comprobar el comportamiento, dependencias nuevas sin justificar, código que ignora las convenciones del repositorio.

**Lo que te preguntan.**
- "¿Cómo revisas un PR grande?" Pide que se divida; si no se puede, empieza por la descripción y los tests, luego las interfaces, luego la implementación.
- "¿Cómo das feedback a alguien más senior que tú?" Con preguntas concretas y argumentos, no con autoridad.

**Dónde estudiarlo.**
- [Google Engineering Practices: guía de revisión](https://google.github.io/eng-practices/review/) (gratis): qué buscar, cómo escribir comentarios y cómo resolver desacuerdos.
- Capítulo [01 Leer código](../01-leer-codigo/) y [08 Ingeniería con IA](../08-ingenieria-con-ia/) de este playbook.

---

### Estimar `Senior`

**Qué es.** Dar una previsión de cuánto costará un trabajo, con su incertidumbre. Técnicas útiles: dividir en piezas de uno o dos días, estimar en rangos (mejor caso, probable, peor caso), comparar con trabajos similares ya hechos e identificar las incógnitas que más pesan.

**Por qué importa.** Las estimaciones son compromisos para producto y negocio. Un senior no acierta siempre, pero comunica la incertidumbre ("entre 3 y 6 semanas; el rango depende de si la API del proveedor soporta X, lo sabremos el martes") y avisa pronto cuando cambia. Alternativa útil: fijar el tiempo disponible (*appetite*) y ajustar el alcance, en lugar de estimar el alcance y negociar el tiempo. La IA acelera la parte de escribir código, pero apenas acorta la de entender requisitos, coordinar y verificar: no estimes como si todo fuera teclear.

**Lo que te preguntan.**
- "Cuéntame un proyecto que se retrasó." Qué falló en la estimación, cuándo lo detectaste, cómo lo comunicaste y qué cambiaste.

**Dónde estudiarlo.**
- [Shape Up (Basecamp)](https://basecamp.com/shapeup) (gratis): libro online sobre fijar el tiempo y dar forma al alcance; el concepto de *appetite* cambia cómo piensas las estimaciones.

---

### Stakeholders, producto y diseño `Senior`

**Qué es.** Trabajar con las personas que no escriben código pero deciden qué se construye: product managers, diseñadores, otros equipos, dirección, soporte, legal.

**Por qué importa.** Los proyectos fallan más por desalineación que por problemas técnicos. Un senior traduce en ambas direcciones: explica restricciones técnicas en términos de negocio ("esto añade dos semanas porque hay que migrar datos de clientes; si lanzamos sin migrar, el 10 % de usuarios verá datos incompletos") y entiende el porqué de producto para proponer alternativas más baratas. Con diseño, hablar pronto ahorra rehacer pantallas que no se pueden construir o que rompen el design system.

**Lo que te preguntan.**
- "Cuéntame un desacuerdo con producto." Cómo entendiste su objetivo, qué alternativa propusiste y cómo se decidió.
- "¿Cómo explicas un problema técnico a alguien no técnico?" Impacto en usuarios y negocio, opciones y coste de cada una.

**Dónde estudiarlo.**
- [The Software Engineer's Guidebook](https://www.engguidebook.com/) (de pago, Gergely Orosz): capítulos sobre trabajar con producto y gestionar stakeholders siendo senior.

---

### Mentoring `Senior`

**Qué es.** Ayudar a otros ingenieros a crecer: emparejarte con ellos, revisar su código explicando el porqué, darles tareas un poco por encima de su nivel con red de seguridad, darles feedback concreto y hablar de su carrera.

**Por qué importa.** Es parte explícita del nivel senior en casi todos los ladders. En 2026 tiene una dimensión nueva: los juniors aprenden con IA y pueden producir mucho código sin entenderlo. El mentoring útil hoy incluye enseñar a leer, a verificar y a cuestionar lo que genera el agente.

**Lo que te preguntan.**
- "¿Cómo has ayudado a alguien a crecer?" Persona concreta, qué necesitaba, qué hiciste y cómo se notó.

**Dónde estudiarlo.**
- [Resilient Management (Lara Hogan)](https://resilient-management.com/) (de pago): mentoring, coaching y feedback explicados de forma muy práctica.

---

### On-call (guardias) `Mid`

**Qué es.** Turnos en los que eres responsable de responder a alertas y incidentes de los servicios de tu equipo, a menudo fuera de horario.

**Por qué importa.** Es donde aprendes de verdad cómo se comporta tu sistema. Un senior en guardia mitiga primero (revertir, desactivar una feature flag, escalar) y diagnostica después; comunica el estado con regularidad, y tras el incidente escribe o impulsa un postmortem sin culpables con acciones concretas. También mejora la guardia: elimina alertas que no requieren acción y documenta runbooks.

**Lo que te preguntan.**
- "Cuéntame el peor incidente en el que participaste." Detección, mitigación, causa raíz, comunicación y qué cambió después.
- "¿Cómo reduces las alertas ruidosas?" Alertar sobre síntomas que afectan al usuario (SLOs), no sobre cada causa posible.

**Dónde estudiarlo.**
- [Google SRE Book: estar de guardia](https://sre.google/sre-book/being-on-call/) (gratis): cómo organiza Google las guardias y cómo evita que quemen al equipo.
- Capítulo [09 Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/) de este playbook.

---

### Decir que no `Senior`

**Qué es.** Rechazar o posponer peticiones (de producto, de otros equipos, de tu manager) que no encajan con las prioridades, explicando por qué y ofreciendo alternativas.

**Por qué importa.** Un senior que dice que sí a todo diluye su impacto y el de su equipo, y acaba incumpliendo. Decir que no bien no es negarse: es hacer visible el coste ("si hacemos esto, retrasamos X dos semanas; ¿cuál es más importante?"), proponer una versión más pequeña o redirigir a quien corresponde. Y dejarlo por escrito.

**Lo que te preguntan.**
- "Cuéntame una vez que dijiste que no a algo." La petición, por qué no encajaba, cómo lo comunicaste, qué alternativa diste y cómo terminó la relación con quien lo pedía.

**Dónde estudiarlo.**
- [Work on what matters (Will Larson)](https://lethain.com/work-on-what-matters/) (gratis): cómo elegir en qué trabajar, que es la otra cara de saber decir que no.

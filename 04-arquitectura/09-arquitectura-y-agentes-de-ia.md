# 09 · Arquitectura en la era de los agentes de IA

A finales de 2026, buena parte del código de muchos equipos lo escriben agentes. Eso no hace la arquitectura menos importante, sino más: un agente trabaja tan bien como el contexto que puede leer y las restricciones que puede comprobar. Este archivo resume lo que dicen las fuentes serias y lo que puedes aplicar ya. Aviso honesto: casi todo lo publicado son experiencias de equipos y opiniones fundamentadas de practicantes reconocidos, no estudios controlados que aíslen el efecto de la modularidad en el rendimiento de los agentes.

---

### Por qué los límites claros ayudan a los agentes `Mid`

**Qué es.** La idea de que las mismas propiedades que hacen un código fácil de entender para personas (nombres expresivos, módulos cohesionados, interfaces pequeñas, poca duplicación) también hacen que los agentes de código acierten más. El motivo técnico: un agente no "entiende" todo el repositorio; lee archivos y busca, y su contexto es un recurso limitado que se degrada cuando se llena de información irrelevante.

**Por qué importa.**
- **Contexto acotado.** Anthropic describe el contexto de un modelo como un presupuesto de atención finito: más *tokens* no significa más comprensión, y la precisión cae cuando el contexto crece con material poco relevante. Un módulo con API pública pequeña permite que el agente cargue solo lo necesario.
- **El código es contexto.** En martinfowler.com, Birgitta Böckeler (Thoughtworks) señala que leer y buscar archivos es la interfaz de contexto más básica de un agente, y que conviene preguntarse si el propio código está diseñado para servir como contexto.
- **Nombres y estructura.** En el *Fragments* de Fowler del 29 de abril de 2026, Adam Tornhill recoge que los modelos dependen mucho de rasgos literales (nombres, estructura, contexto local) y que su rendimiento cae cuando se sustituyen identificadores con significado por nombres arbitrarios. La respuesta es mejor estructura, no reglas arbitrarias como un máximo de líneas.
- **Buenas prácticas de siempre.** El Thoughtworks Technology Radar (abril de 2025, técnica *AI-friendly code design*) concluyó que los mejores patrones "amigables para IA" coinciden con las buenas prácticas establecidas: nombres expresivos, modularidad y abstracción para limitar el contexto que un cambio necesita, y DRY para mantener el comportamiento consistente.
- **La modularidad no se mantiene sola.** Un artículo de Thoughtworks de julio de 2026 argumenta que los modelos no preservan por sí mismos las abstracciones limpias, así que con agentes pueden hacer falta límites más duros que los que los equipos humanos han tolerado.

**Cómo reconocerlo en el código.** Un repo donde un agente trabaja bien suele tener: módulos con un punto de entrada claro, nombres de dominio en vez de `Manager2` o `handleData`, tests rápidos por módulo que el agente puede ejecutar, y un archivo de contexto (`AGENTS.md`, `CLAUDE.md`) breve que explica la arquitectura y sus reglas. Uno donde trabaja mal: *god classes*, `utils/` gigantes, dependencias circulares y convenciones que solo existen en la cabeza del equipo.

**Lo que te preguntan.**
- *¿Cambia la arquitectura cuando el código lo escribe la IA?* Los principios no cambian; sube el coste de ignorarlos. Los límites claros reducen el contexto que el agente necesita y hacen sus cambios más locales y revisables.
- *¿Qué harías para que un agente sea más fiable en tu repo?* Módulos con API pública pequeña, buenos nombres, tests rápidos por módulo, reglas de arquitectura automatizadas y un archivo de contexto con las decisiones clave (enlazando a los ADRs).

**Dónde estudiarlo.**
- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents): por qué el contexto es un recurso finito y cómo los agentes recuperan información bajo demanda. (gratis)
- [Context Engineering for Coding Agents (Birgitta Böckeler, en martinfowler.com)](https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html): tipos de contexto de un agente de código, incluido el propio código como contexto (febrero de 2026). (gratis)
- [Fragments: April 29 (Martin Fowler)](https://martinfowler.com/fragments/2026-04-29.html): incluye la reflexión de Adam Tornhill sobre estructura, nombres y modelos de IA. (gratis)
- [AI-friendly code design (Thoughtworks Technology Radar)](https://www.thoughtworks.com/radar/techniques/ai-friendly-code-design): la técnica tal como la describió el Radar en 2025 (ya no aparece en la edición vigente, pero su argumento sigue citándose). (gratis)
- [Modularity, mortality, and the importance of skin in the game (Thoughtworks)](https://www.thoughtworks.com/insights/blog/architecture/modularity-mortality-importance-skin-game): por qué la modularidad se degrada y por qué los agentes pueden exigir límites más estrictos (julio de 2026). (gratis)

---

### Límites que se hacen cumplir: arquitectura como parte del arnés del agente `Senior`

**Qué es.** El "arnés" (*harness*) es todo lo que rodea a un agente de código para guiarlo y comprobar su trabajo: instrucciones, contexto, herramientas, tests, linters, revisiones. En la arquitectura, significa convertir las reglas de diseño en comprobaciones automáticas (fitness functions) que el agente ejecuta y cuyo fallo puede leer y corregir.

**Por qué importa.** Un humano no puede revisar con detalle cada línea que produce un agente. Lo que sí puede hacer es decidir los límites y automatizar su verificación. Dos fuentes de 2026 lo concretan:
- OpenAI describió en febrero de 2026 cómo un equipo construyó un producto sin código escrito a mano: todo lo escribieron agentes Codex. Cada dominio de negocio tenía capas fijas con dependencias en una sola dirección, comprobadas por linters personalizados y tests estructurales; los mensajes de error de esos linters incluían instrucciones de cómo arreglar la violación, para que el agente las recibiera en su contexto. Su conclusión: imponer invariantes y límites, no implementaciones concretas, permite a los agentes ir rápido sin que la arquitectura se desvíe.
- Böckeler, en martinfowler.com (abril de 2026), describe un "arnés de *fitness* de arquitectura": guías que dicen al agente cómo es la arquitectura y sensores que lo comprueban, desde tests estructurales tipo ArchUnit en un *hook* hasta revisiones con otro agente (más lentas y menos deterministas). Subraya que las reglas solo se pueden escribir si los límites de los módulos están claramente definidos.

La consecuencia para un senior: los límites de módulo dejan de ser una preferencia estética y pasan a ser la infraestructura que permite delegar en agentes con seguridad. Las decisiones siguen siendo tuyas; su vigilancia se automatiza.

**Cómo reconocerlo en el código.** Tests de arquitectura en CI y en *hooks* que se ejecutan antes de aceptar un cambio del agente; reglas de lint personalizadas con mensajes que explican la regla y cómo cumplirla; un `AGENTS.md` o equivalente que enlaza a los ADRs y lista los límites que no se pueden cruzar; PRs de agentes que se rechazan automáticamente si añaden una dependencia prohibida.

```ts
// .dependency-cruiser.js (fragmento)
forbidden: [{
  name: 'domain-no-infra',
  comment: 'El dominio no importa infraestructura. Define un puerto en domain/ports ' +
           'e impleméntalo en infrastructure/. Ver docs/adr/0004-hexagonal.md',
  from: { path: '^src/domain' },
  to:   { path: '^src/(infrastructure|adapters)' },
}]
```

**Lo que te preguntan.**
- *¿Cómo evitarías que los agentes erosionen la arquitectura?* Límites explícitos, comprobados en CI con mensajes de error que expliquen la regla, ADRs enlazados desde el archivo de contexto del agente y revisión humana centrada en las decisiones, no en cada línea.
- *¿Qué revisas tú si el agente escribe el código?* Que el cambio respeta los límites y las decisiones (o propone cambiarlas explícitamente), que los trade-offs son aceptables y que los tests comprueban el comportamiento correcto.

**Dónde estudiarlo.**
- [Harness engineering for coding agent users (Birgitta Böckeler, en martinfowler.com)](https://martinfowler.com/articles/harness-engineering.html): guías y sensores alrededor de un agente, incluido el arnés de arquitectura y sus fitness functions. (gratis)
- [Harness engineering: leveraging Codex in an agent-first world (OpenAI)](https://openai.com/index/harness-engineering/): caso real de capas fijas, linters personalizados y tests estructurales para que los agentes no desvíen la arquitectura. (gratis)
- [AGENTS.md](https://agents.md/): formato abierto de archivo de contexto para agentes de código; el lugar natural para resumir la arquitectura y sus reglas. (gratis)

---

### Qué decide el humano y qué delega `Senior`

**Qué es.** Un reparto de trabajo que se está asentando en los equipos que trabajan con agentes: el humano define el problema, los límites, los atributos de calidad y los trade-offs, y responde por ellos; el agente implementa dentro de esos límites, propone alternativas y ejecuta las comprobaciones.

**Por qué importa.** Es la tesis de este playbook aplicada a la arquitectura. Lo que un agente hace mal con más frecuencia no es la sintaxis, sino las decisiones que requieren contexto que no está en el código: por qué existe un límite, qué cliente depende de un comportamiento (Ley de Hyrum), qué coste operativo tiene un servicio nuevo, qué trade-off aceptó el negocio. También tiende a sobrediseñar (capas y configurabilidad "por si acaso") o a resolver localmente algo que debería resolverse en el diseño. Tu trabajo: escribir el design doc o el ADR, fijar los límites, automatizar su verificación y revisar el resultado frente a esas decisiones.

**Cómo reconocerlo en el código.** Equipos que trabajan bien con agentes tienen las decisiones por escrito (ADRs, design docs), los límites automatizados y PRs pequeños y locales. Equipos que no: PRs enormes que tocan todo, decisiones implícitas y revisiones que solo miran si "funciona".

**Lo que te preguntan.**
- *Si la IA escribe el código, ¿para qué sirve un arquitecto o un senior?* Para decidir qué construir y con qué límites, elegir trade-offs con contexto de negocio, detectar lo que el agente no ve (dependencias implícitas, costes operativos, riesgos) y responder por el resultado.
- *Un agente propone partir un módulo en tres microservicios. ¿Cómo lo evalúas?* Con los criterios de este capítulo: qué problema resuelve, qué atributos de calidad mejora y cuáles empeora, si hay equipos para operarlos, cómo se resolverían datos, consistencia (sagas, outbox) y observabilidad, y si un límite dentro del monolito basta.

**Dónde estudiarlo.**
- [Thoughtworks Technology Radar (edición vigente)](https://www.thoughtworks.com/radar): seguimiento semestral de técnicas y herramientas; las últimas ediciones dedican mucho espacio a cómo estructurar el trabajo con agentes. (gratis)
- [Design Docs at Google (Malte Ubl)](https://www.industrialempathy.com/posts/design-docs-at-google/): cómo escribir el documento que fija las decisiones antes de delegar la implementación. (gratis)

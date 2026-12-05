# 06 · Documentar y comunicar la arquitectura

Una arquitectura que solo está en la cabeza de alguien no existe para el equipo, ni para los agentes. Cuando la IA escribe el código, el valor de un senior se desplaza hacia las decisiones y su justificación: qué se eligió, por qué y qué se descartó. Estos son los formatos estándar para dejarlo por escrito, versionado junto al código.

---

### ADR (Architecture Decision Record) `Mid`

**Qué es.** Un documento corto (una o dos páginas) que registra **una** decisión de arquitectura importante: el contexto, la decisión, sus consecuencias y su estado (propuesta, aceptada, reemplazada). Michael Nygard propuso el formato en 2011. Se guardan numerados en el repositorio (`docs/adr/0007-usar-postgres.md`) y nunca se reescriben: si cambia la decisión, se crea un ADR nuevo que reemplaza al anterior.

**Por qué importa.** Responde a la pregunta que todo recién llegado (humano o agente) se hace: "¿por qué está hecho así?". Evita repetir debates ya cerrados y deja ver qué supuestos tenían las decisiones, para saber cuándo revisarlas. Son el contexto más valioso que puedes dar a un agente de IA: le dicen qué no debe cambiar y por qué. Formatos habituales: el de Nygard y MADR (*Markdown Any Decision Records*).

**Cómo reconocerlo en el código.** Carpetas `docs/adr/`, `docs/decisions/`, `architecture/decisions/` o `.adr/` con archivos numerados; herramientas como `adr-tools`. Su ausencia en un sistema grande es una señal de que el conocimiento está en personas concretas.

```markdown
# 7. Usar PostgreSQL como base de datos principal
Estado: Aceptada (2026-03-12). Reemplaza a 3.
## Contexto
Necesitamos transacciones, JSON y búsqueda de texto; el equipo ya opera Postgres.
## Decisión
PostgreSQL 18 gestionado. Nada de bases de datos documentales por ahora.
## Consecuencias
+ Un solo motor que operar. − Escalado de escritura vertical; revisar a 5k escrituras/s.
```

**Lo que te preguntan.**
- *¿Cómo documentas decisiones de arquitectura?* ADRs en el repo, revisados por PR como el código, con alternativas consideradas y consecuencias.
- *¿Qué merece un ADR?* Decisiones difíciles de revertir o que afectan a varios equipos: base de datos, estilo de comunicación, límites de servicios, autenticación.

**Dónde estudiarlo.**
- [Architectural Decision Records (adr.github.io)](https://adr.github.io/): punto de entrada de la comunidad con plantillas, herramientas y ejemplos. (gratis)
- [Documenting Architecture Decisions (Michael Nygard)](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions): el artículo original que definió el formato. (gratis)
- [Architecture Decision Record (Martin Fowler)](https://martinfowler.com/bliki/ArchitectureDecisionRecord.html): resumen breve de buenas prácticas. (gratis)

---

### Modelo C4 `Mid`

**Qué es.** Creado por Simon Brown: una forma de dibujar la arquitectura de software en cuatro niveles de zoom, como un mapa. **Contexto** (el sistema, sus usuarios y los sistemas externos), **Contenedores** (aplicaciones y almacenes de datos que se despliegan: API, web, base de datos, cola), **Componentes** (las piezas principales dentro de un contenedor) y **Código** (clases, casi nunca se dibuja a mano). Añade diagramas complementarios de despliegue y dinámicos.

**Por qué importa.** Resuelve el problema de las "cajas y flechas" sin significado: cada nivel tiene un público y un vocabulario claro, y cada elemento lleva nombre, tecnología y responsabilidad. En una entrevista de diseño, empezar por un diagrama de contexto y luego de contenedores ordena la conversación. Aclaración: en C4, "contenedor" no significa contenedor Docker, sino cualquier cosa que se ejecuta o almacena datos por separado.

**Cómo reconocerlo en el código.** Archivos `.dsl` de Structurizr, `.c4` de LikeC4, diagramas Mermaid con `C4Context` o `C4Container`, o PlantUML con C4-PlantUML, en `docs/architecture/`.

**Lo que te preguntan.**
- *Explícame la arquitectura de tu último proyecto.* Contexto primero (quién lo usa, con qué sistemas habla), luego contenedores y tecnologías, y solo si te lo piden, componentes.

**Dónde estudiarlo.**
- [The C4 model (c4model.com)](https://c4model.com/): la web oficial con los cuatro niveles, notación, ejemplos y preguntas frecuentes. (gratis)
- [C4 diagrams (Mermaid)](https://mermaid.js.org/syntax/c4.html): sintaxis de Mermaid para diagramas C4; algunas funciones de la notación aún no están soportadas. (gratis)

---

### Diagramas como código (Mermaid, Structurizr) `Mid`

**Qué es.** Describir los diagramas en texto dentro del repositorio y generarlos automáticamente, en lugar de dibujarlos en una herramienta gráfica. **Mermaid** se renderiza directamente en GitHub, GitLab y muchas wikis. **Structurizr** define un **modelo** C4 único del que salen varias vistas coherentes. Otras opciones: PlantUML, LikeC4, D2.

**Por qué importa.** Los diagramas versionados se revisan en PR, se mantienen junto al código y no se quedan obsoletos tan rápido. Los agentes de IA pueden leerlos y actualizarlos, cosa que no pueden hacer con una imagen exportada. Diferencia clave: Mermaid dibuja diagramas sueltos; Structurizr y LikeC4 mantienen un modelo del que derivan diagramas, así que renombrar algo lo cambia en todas las vistas.

**Cómo reconocerlo en el código.** Bloques ```` ```mermaid ```` en archivos Markdown; `workspace.dsl`; archivos `.puml`, `.c4`, `.d2`.

```mermaid
flowchart LR
  web[Web app] -->|HTTPS/JSON| api[Orders API]
  api -->|SQL| db[(PostgreSQL)]
  api -->|publica OrderPlaced| bus[[Kafka]]
  bus --> mail[Notifications worker]
```

**Lo que te preguntan.**
- *¿Cómo mantienes la documentación de arquitectura al día?* Diagramas como código en el repo, revisados en PR, y si es posible comprobaciones que detecten cuándo el código se aleja del modelo.

**Dónde estudiarlo.**
- [Mermaid (documentación oficial)](https://mermaid.js.org/): sintaxis de diagramas de flujo, secuencia, clases, estados y C4. (gratis)
- [Structurizr (documentación oficial)](https://docs.structurizr.com/): el lenguaje DSL para modelos C4 y sus herramientas. (gratis)
- [LikeC4](https://likec4.dev/): alternativa moderna de arquitectura como código inspirada en C4. (gratis, código abierto)

---

### Design docs y RFCs `Senior`

**Qué es.** Documentos que se escriben **antes** de construir algo significativo para describir el problema, el contexto, los objetivos y no objetivos, el diseño propuesto, las alternativas consideradas y sus trade-offs, y los riesgos (seguridad, privacidad, coste, operaciones). Se revisan de forma asíncrona y a veces en una reunión. Google los llama *design docs*; otras empresas, RFCs (*Request for Comments*).

**Por qué importa.** Detectan problemas de diseño cuando cambiar es barato, generan consenso entre equipos y dejan registro del razonamiento. Escribir uno bueno es una habilidad clave de un senior: obliga a pensar con claridad y a defender trade-offs. Con agentes de IA, un design doc revisado es también la mejor especificación para que el agente implemente: el humano decide en el documento y el agente ejecuta. Diferencia con el ADR: el design doc explora y propone un diseño completo; el ADR registra una decisión concreta (a menudo, la que sale de un design doc).

**Cómo reconocerlo en el código.** Carpetas `rfcs/` o `docs/design/` con documentos numerados y estado; repos públicos de RFCs (Rust, React, Python con sus PEPs) son buenos modelos de cómo se discute en abierto.

**Lo que te preguntan.**
- *¿Cuándo escribirías un design doc?* Cuando el cambio afecta a varios equipos, es difícil de revertir, tiene incertidumbre técnica o un coste relevante. No para cambios pequeños y reversibles.
- *¿Qué no puede faltar?* Problema y objetivos, no objetivos, alternativas descartadas con su razón y riesgos.

**Dónde estudiarlo.**
- [Design Docs at Google (Malte Ubl)](https://www.industrialempathy.com/posts/design-docs-at-google/): estructura, ciclo de vida y cuándo no merece la pena escribir uno. (gratis)
- [Companies Using RFCs or Design Docs and Examples of These (The Pragmatic Engineer)](https://blog.pragmaticengineer.com/rfcs-and-design-docs/): plantillas y prácticas de muchas empresas tecnológicas. (gratis)
- [Scaling the Practice of Architecture, Conversationally (Andrew Harmel-Law, en martinfowler.com)](https://martinfowler.com/articles/scaling-architecture-conversationally.html): el "proceso de asesoramiento" donde cualquiera puede tomar decisiones de arquitectura si consulta y deja un ADR. (gratis)

# 07 · Procesos de equipo

Las metodologías de los archivos anteriores deciden **cómo se construye** una pieza. Las de este archivo deciden **cómo se organiza un equipo** para decidir qué construir, en qué orden y cómo saber si va bien. En una empresa grande vas a vivir dentro de uno de estos procesos (casi siempre una mezcla), y en entrevistas senior te preguntarán qué cambiarías de él.

Una idea para todo el archivo: con agentes de IA, **escribir código ha dejado de ser el cuello de botella**. Los cuellos de botella se mueven a decidir qué construir, revisar, integrar y desplegar con seguridad. Los procesos que optimizan eso (lotes pequeños, flujo, feedback rápido) ganan valor; los que solo miden cuánto se produce, lo pierden.

---

### El Manifiesto Ágil `Junior`

**Qué es.** Un documento de 2001 firmado por 17 profesionales (entre ellos Kent Beck, Martin Fowler, Ward Cunningham, Ken Schwaber y Jeff Sutherland). Cuatro valores: **individuos e interacciones** sobre procesos y herramientas, **software funcionando** sobre documentación exhaustiva, **colaboración con el cliente** sobre negociación contractual, **responder al cambio** sobre seguir un plan. Lo de la izquierda se valora más, sin despreciar lo de la derecha. Lo acompañan doce principios (entrega frecuente, ritmo sostenible, excelencia técnica, equipos autoorganizados, simplicidad...).

**Por qué importa.** Es el origen común de Scrum, XP, Kanban aplicado al software y casi todo lo que se llama "ágil". Te sirve para juzgar cualquier proceso: si un proceso "ágil" exige más reuniones, más documentos de estado y menos software funcionando, se ha alejado del manifiesto aunque use su vocabulario.

**Lo que te preguntan.**
- *¿Qué significa ser ágil para ti?* Ciclos cortos de feedback con usuarios reales, software funcionando como medida de progreso, y capacidad de cambiar de rumbo con poco coste. No "hacer Scrum".

**Dónde estudiarlo.**
- [Manifiesto por el Desarrollo Ágil de Software](https://agilemanifesto.org/iso/es/manifesto.html): el texto oficial en español. (gratis)
- [Principios del Manifiesto Ágil](https://agilemanifesto.org/iso/es/principles.html): los doce principios, en español. (gratis)

---

### Scrum `Junior`

**Qué es.** El marco ágil más usado. Según la Scrum Guide (la versión oficial vigente es la de noviembre de 2020), tiene tres responsabilidades: **Product Owner** (maximiza el valor y ordena el Product Backlog), **Scrum Master** (ayuda al equipo y a la organización a usar Scrum con eficacia) y **Developers** (construyen el incremento). Cinco eventos: el **Sprint** (un mes o menos), **Sprint Planning**, **Daily Scrum**, **Sprint Review** y **Sprint Retrospective**. Tres artefactos con su compromiso: Product Backlog (Product Goal), Sprint Backlog (Sprint Goal) e Incremento (Definition of Done).

**Por qué importa.** Vas a trabajar con Scrum o con algo que se llama así. Funciona bien para equipos que necesitan ritmo y un punto regular de inspección con stakeholders. Falla cuando se convierte en un ritual: dailies de estado para el jefe, sprints que son mini cascadas, velocidad usada como objetivo.

**Cuándo sí y cuándo no.** Sí: equipos de producto con trabajo planificable en ciclos de 1-4 semanas. Peor encaje: equipos de operaciones o plataforma con mucho trabajo interrumpible (Kanban encaja mejor), o investigación muy incierta.

**Con agentes de IA.** Si un desarrollador con agentes termina en dos días lo que antes llevaba un sprint, la planificación por capacidad pierde sentido y el cuello de botella pasa a la revisión y a la claridad de los requisitos. Un Sprint Goal claro y una buena Definition of Done importan más que nunca. Existen propuestas comunitarias para actualizar Scrum (como el *Scrum Guide Expansion Pack*), pero no son una nueva versión oficial.

**Cómo reconocerlo en un equipo.** Tablero con columnas por sprint, ceremonias fijas en el calendario, métricas de velocidad. Señales de mal uso: el Sprint Goal no existe o es "terminar los tickets"; la retrospectiva no produce cambios; el Product Owner es un intermediario que pasa tickets.

**Lo que te preguntan.**
- *¿Para qué sirve la retrospectiva?* Para que el equipo inspeccione cómo trabaja y acuerde mejoras concretas. Si nunca cambia nada, no está funcionando.
- *¿Qué harías si el equipo nunca termina lo que planifica?* Revisar tamaño de las historias, trabajo no planificado, dependencias y la Definition of Done; planificar menos y hacer visible el trabajo inesperado.

**Dónde estudiarlo.**
- [The Scrum Guide](https://scrumguides.org/scrum-guide.html): la definición oficial, unas 13 páginas. Léela entera antes de opinar sobre Scrum. (gratis)
- [What is Scrum? (Scrum.org)](https://www.scrum.org/resources/what-is-scrum): introducción de la organización de Ken Schwaber. (gratis)

---

### Kanban `Mid`

**Qué es.** Un método para gestionar y mejorar el **flujo** de trabajo. Sus prácticas: visualizar el flujo en un tablero (*Definition of Workflow*), **limitar el trabajo en curso** (WIP), gestionar activamente los elementos que fluyen y mejorar el flujo con datos. Sus métricas: **WIP**, **throughput** (elementos terminados por unidad de tiempo), **cycle time** (cuánto tarda un elemento de empezar a terminar) y **work item age** (cuánto lleva abierto lo que aún no ha terminado). No tiene sprints ni roles obligatorios.

**Por qué importa.** La idea más potente es contraintuitiva: **empezar menos cosas hace que se terminen antes**. Limitar el WIP destapa los cuellos de botella (normalmente revisión, QA o despliegue) en vez de esconderlos. Kanban encaja muy bien con trabajo continuo e interrumpible y con equipos que despliegan muchas veces al día.

**Con agentes de IA.** Los agentes disparan la cantidad de trabajo "empezado" (muchos PRs abiertos a la vez). Sin límites de WIP, la cola de revisión crece y el *cycle time* empeora aunque se escriba más código que nunca. Kanban hace visible ese problema.

**Cómo reconocerlo en un equipo.** Tablero con límites de WIP por columna, discusiones sobre elementos atascados ("¿qué lleva más días en revisión?"), predicciones basadas en datos históricos (por ejemplo, "el 85 % de los elementos termina en 6 días o menos").

**Lo que te preguntan.**
- *¿Scrum o Kanban?* Scrum si necesitas cadencia y compromisos por ciclo; Kanban si el trabajo llega de forma continua o interrumpible. Muchos equipos usan Scrum con métricas de flujo de Kanban.
- *¿Por qué limitar el WIP?* Porque, por la Ley de Little, a igual throughput, más trabajo en curso significa más tiempo de ciclo; y porque obliga a terminar antes de empezar.

**Dónde estudiarlo.**
- [The Kanban Guide](https://kanbanguides.org/english/): la definición breve, con prácticas y métricas de flujo. (gratis)
- [Kanban University](https://kanban.university/): el Kanban Method de David Anderson, más orientado a cambio organizativo. (gratis la información; formación de pago)
- [WIP limits (Atlassian)](https://www.atlassian.com/agile/kanban/wip-limits): explicación práctica de cómo fijar y usar límites de WIP. (gratis)

---

### Extreme Programming (XP) `Mid`

**Qué es.** La metodología de Kent Beck (finales de los 90) que lleva las buenas prácticas de ingeniería "al extremo". Valores: comunicación, simplicidad, feedback, coraje y respeto. Prácticas: **TDD**, **integración continua**, **pair programming**, **refactoring** continuo, **diseño simple**, **entregas pequeñas y frecuentes**, propiedad colectiva del código, ritmo sostenible y un cliente implicado en el día a día.

**Por qué importa.** Scrum dice cómo organizar el trabajo pero no cómo programar; XP llena ese hueco. Casi todo lo que hoy se considera ingeniería moderna (CI, TDD, refactoring, despliegues pequeños) se popularizó con XP. El informe DORA lleva años mostrando que estas prácticas técnicas predicen el rendimiento de entrega.

**Con agentes de IA.** Las prácticas de XP son exactamente las que hacen seguro trabajar con agentes: tests como red, integración continua para detectar roturas en minutos, cambios pequeños fáciles de revisar y refactoring para contener la complejidad que el agente añade. Kent Beck, el creador de XP, es hoy una de las voces de referencia sobre programar con agentes.

**Cómo reconocerlo en un equipo.** Integración a la rama principal varias veces al día, tests que corren en minutos, parejas o *ensembles* rotando, refactors pequeños dentro del trabajo normal.

**Lo que te preguntan.**
- *¿Qué es la integración continua de verdad?* Todos integran en la rama principal al menos una vez al día, con build y tests automáticos en cada integración, y arreglar un build roto es la prioridad. Tener un servidor de CI con ramas que viven semanas no es integración continua.

**Dónde estudiarlo.**
- [Extreme Programming Explained, Kent Beck](https://www.informit.com/store/extreme-programming-explained-embrace-change-9780321278654): el libro original, segunda edición. (de pago)
- [Extreme Programming, Martin Fowler](https://martinfowler.com/bliki/ExtremeProgramming.html): visión breve y enlaces a las prácticas.
- [Continuous Integration, Martin Fowler](https://martinfowler.com/articles/continuousIntegration.html): el artículo de referencia sobre CI, actualizado en 2024. (gratis)

---

### Pair programming y mob/ensemble programming `Mid`

**Qué es.** **Pair programming**: dos personas en un mismo problema y un mismo teclado (o pantalla compartida); una conduce (*driver*) y otra navega (piensa en la dirección, revisa), rotando con frecuencia. **Mob o ensemble programming** (popularizado por Woody Zuill; hoy también llamado *software teaming*): todo el equipo trabaja en lo mismo, en el mismo momento, con un solo teclado que rota cada pocos minutos.

**Por qué importa.** Revisión continua en lugar de revisión al final, conocimiento repartido (menos "solo Ana entiende esto"), menos bloqueos y mejor incorporación de gente nueva. El coste aparente es "dos personas para una tarea"; el real depende de cuánto retrabajo y cuánta espera de revisión elimina. Es agotador si se hace todo el día.

**Con agentes de IA.** Trabajar con un agente se parece a hacer pair programming donde tú eres el navegante permanente: decides la dirección, revisas cada paso y corriges. Las habilidades de un buen navegante (dar instrucciones claras, revisar en tiempo real, detectar desvíos) son las que hacen productivo a alguien con agentes. El pairing entre humanos sigue siendo valioso para decisiones de diseño y para enseñar.

**Lo que te preguntan.**
- *¿Cuándo usarías pair o mob programming?* Problemas difíciles o críticos, incorporar a alguien, compartir conocimiento de una parte del sistema, o cuando las revisiones asíncronas se eternizan.

**Dónde estudiarlo.**
- [On Pair Programming, Birgitta Böckeler y Nina Siessegger (martinfowler.com)](https://martinfowler.com/articles/on-pair-programming.html): guía completa de estilos, beneficios y problemas. (gratis)
- [Mob Programming (mobprogramming.org)](https://mobprogramming.org/): recursos de la comunidad que creó la práctica. (gratis)
- [Remote Mob Programming](https://www.remotemobprogramming.org/): cómo hacerlo en remoto, con la herramienta `mob` para rotar. (gratis)

---

### Shape Up (Basecamp) `Mid`

**Qué es.** El método de trabajo de Basecamp, descrito por Ryan Singer en un libro gratuito. Ciclos de **seis semanas** seguidos de dos semanas de **cool-down** (para bugs, limpieza y explorar). Antes del ciclo, personas senior **dan forma** (*shaping*) al trabajo: definen el problema, el **appetite** (cuánto tiempo estamos dispuestos a invertir, no cuánto se estima que tardará) y una solución a grandes rasgos, con los riesgos ya resueltos. En la **betting table** se apuesta por qué propuestas (*pitches*) entran en el siguiente ciclo. **No hay backlog** central. El equipo tiene autonomía total dentro del ciclo y, si no termina, por defecto el proyecto no se extiende (*circuit breaker*). El progreso se sigue con *hill charts* (fase de descubrir frente a fase de ejecutar).

**Por qué importa.** Ataca dos problemas de Scrum mal aplicado: backlogs infinitos que nadie revisa y estimaciones que se convierten en compromisos. El concepto de **tiempo fijo, alcance variable** es útil aunque no uses Shape Up. El trade-off: requiere personas senior con tiempo para dar forma al trabajo, y encaja mejor en empresas de producto que en entornos con plazos externos.

**Con agentes de IA.** El *shaping* (decidir el problema, el límite de inversión y los riesgos) es precisamente el trabajo que no se delega al agente. Un pitch bien hecho se parece mucho a una buena spec ([04](04-spec-driven-development.md)).

**Lo que te preguntan.**
- *¿Qué es el appetite y en qué se diferencia de una estimación?* La estimación pregunta cuánto costará algo; el appetite decide cuánto vale la pena invertir, y el alcance se ajusta a ese límite.

**Dónde estudiarlo.**
- [Shape Up, Ryan Singer (Basecamp)](https://basecamp.com/shapeup): el libro completo online. (gratis)

---

### Lean software development `Mid`

**Qué es.** La adaptación al software de las ideas de producción de Toyota, popularizada por Mary y Tom Poppendieck. Siete principios: eliminar desperdicio, construir con calidad desde dentro, crear conocimiento, aplazar compromisos hasta el último momento responsable, entregar rápido, respetar a las personas y optimizar el conjunto. En software, "desperdicio" es trabajo parcialmente hecho, funcionalidades que nadie usa, esperas, cambios de contexto, traspasos entre equipos y defectos.

**Por qué importa.** Lean da el marco mental detrás de Kanban, DevOps y DORA: mirar el **flujo de valor de punta a punta** (desde la idea hasta producción) y atacar las esperas, no solo acelerar a cada persona. Un clásico: el código pasa horas escribiéndose y días esperando revisión, QA o despliegue.

**Con agentes de IA.** Si el agente reduce el tiempo de escribir código casi a cero y el resto del flujo no cambia, el tiempo total apenas mejora. Optimizar el conjunto (revisión, CI, despliegue) es lo que de verdad acelera.

**Lo que te preguntan.**
- *¿Qué es un value stream map?* Un mapa de todos los pasos de una idea hasta producción, con el tiempo de trabajo y el de espera de cada uno, para encontrar dónde se pierde el tiempo.

**Dónde estudiarlo.**
- [Lean Software Development, Mary y Tom Poppendieck](https://www.informit.com/store/lean-software-development-an-agile-toolkit-9780321150783): el libro que trajo Lean al software. (de pago)
- [What is Lean? (Lean Enterprise Institute)](https://www.lean.org/explore-lean/what-is-lean/): los principios originales de Lean, fuera del software. (gratis)

---

### DevOps `Mid`

**Qué es.** Un movimiento cultural y técnico que une desarrollo y operaciones: el equipo que construye un servicio también lo despliega y lo opera (*you build it, you run it*), apoyado en automatización (CI/CD, infraestructura como código), medición y responsabilidad compartida. No es un puesto ni una herramienta, aunque en muchas empresas "equipo DevOps" signifique "equipo de plataforma".

**Por qué importa.** Elimina el traspaso "lo tiro por encima del muro a operaciones", que alarga los despliegues, diluye la responsabilidad y esconde los problemas de producción a quien los causa. Es la base sobre la que se miden las métricas DORA.

**Con agentes de IA.** Más código generado significa más cambios llegando a producción. Sin pipelines automáticos, despliegues progresivos y *rollback* fácil, ese volumen se convierte en incidentes. DevOps es lo que permite absorber la velocidad de los agentes sin perder estabilidad.

**Cómo reconocerlo en un equipo.** Desarrolladores con acceso a producción y guardias, pipelines que despliegan solos, infraestructura en el repo (Terraform, Kubernetes), *postmortems* sin culpables.

**Lo que te preguntan.**
- *¿Qué significa "you build it, you run it"?* El equipo que desarrolla el servicio es responsable de su operación, incluidas las guardias. Alinea incentivos: quien sufre los incidentes es quien puede evitarlos.

**Dónde estudiarlo.**
- [DevOps Culture, Rouan Wilsenach (martinfowler.com)](https://martinfowler.com/bliki/DevOpsCulture.html): qué es la cultura DevOps más allá de las herramientas. (gratis)
- [The DevOps Handbook (IT Revolution)](https://itrevolution.com/product/the-devops-handbook-second-edition/): la guía práctica de referencia. (de pago)

---

### Métricas DORA y el informe más reciente `Senior`

**Qué es.** DORA (*DevOps Research and Assessment*, hoy parte de Google Cloud) es el programa de investigación que, desde 2014, estudia qué separa a los equipos de alto rendimiento. Sus métricas de entrega de software son, desde 2025, **cinco**, en dos grupos:
- **Throughput**: *change lead time* (de commit a producción), *deployment frequency* (frecuencia de despliegue) y *failed deployment recovery time* (tiempo para recuperarse de un despliegue fallido).
- **Instability**: *change fail rate* (porcentaje de despliegues que requieren intervención inmediata) y *deployment rework rate* (porcentaje de despliegues no planificados provocados por un incidente).

La conclusión de diez años de datos: **velocidad y estabilidad no se oponen**; los mejores equipos tienen ambas, gracias a lotes pequeños, automatización y buenas prácticas técnicas.

**El informe más reciente (a diciembre de 2026).** Es el *2025 State of AI-assisted Software Development* (septiembre de 2025, casi 5.000 profesionales encuestados). Sus ideas clave:
- El uso de IA es casi universal (alrededor del 90 % la usa en el trabajo).
- La IA ya se asocia a **más throughput**, pero sigue asociándose a **más inestabilidad**.
- La tesis central: **la IA es un amplificador**. Magnifica las fortalezas de las organizaciones que ya funcionan bien y las disfunciones de las que no.
- Presentó siete perfiles de equipo y el **DORA AI Capabilities Model** (detallado en diciembre de 2025): siete capacidades que amplifican el beneficio de la IA: una postura clara y comunicada sobre la IA, ecosistemas de datos sanos, datos internos accesibles para la IA, prácticas sólidas de control de versiones, trabajar en lotes pequeños, foco en el usuario y plataformas internas de calidad.

Según publicó LeadDev, en septiembre de 2026 DORA anunció que no haría la encuesta anual ni publicaría un informe en 2026, y que seguirá con investigación de otro tipo. Así que el de 2025 sigue siendo el más reciente.

**Por qué importa.** Son las métricas estándar para hablar de rendimiento de entrega con dirección. Un senior sabe usarlas para **mejorar el sistema** y sabe que convertirlas en objetivo individual las corrompe (ley de Goodhart): si premias la frecuencia de despliegue, aparecerán despliegues vacíos.

**Con agentes de IA.** El informe de 2025 confirma lo que se ve en los equipos: la IA acelera la escritura, pero sin lotes pequeños, buenos tests y plataformas sólidas, la estabilidad empeora. Mide la tasa de fallos y de retrabajo, no solo la velocidad.

**Cómo reconocerlo en un equipo.** Dashboards con las métricas calculadas desde el pipeline y el sistema de incidentes, revisadas por el equipo para decidir mejoras, no para comparar personas.

**Lo que te preguntan.**
- *¿Cuáles son las métricas DORA?* Las cinco, en sus dos grupos. Bonus si explicas que antes eran cuatro y que *rework rate* se añadió en 2024-2025.
- *¿Cómo afecta la IA a la entrega de software según DORA?* Mejora el throughput, pero amplifica lo que ya hay: sin buenas bases técnicas, aumenta la inestabilidad.
- *¿Usarías DORA para evaluar a ingenieros?* No. Son métricas de sistema y de equipo; usarlas individualmente provoca que se manipulen.

**Dónde estudiarlo.**
- [DORA's software delivery performance metrics (dora.dev)](https://dora.dev/guides/dora-metrics/): la guía oficial de las cinco métricas. (gratis)
- [2025 DORA Report (dora.dev)](https://dora.dev/dora-report-2025/): página oficial del informe más reciente. (gratis, con registro)
- [Introducing the DORA AI Capabilities Model (Google Cloud Blog)](https://cloud.google.com/blog/products/ai-machine-learning/introducing-doras-inaugural-ai-capabilities-model): las siete capacidades explicadas. (gratis)
- [DORA capabilities (dora.dev)](https://dora.dev/capabilities/): catálogo de prácticas técnicas, de proceso y culturales que predicen rendimiento, cada una con guía. (gratis)
- [What's next for DORA (LeadDev)](https://leaddev.com/reporting/whats-next-for-dora): la noticia sobre el fin de la encuesta anual. (gratis)
- [Accelerate, Forsgren, Humble y Kim (IT Revolution)](https://itrevolution.com/product/accelerate/): el libro que explica la investigación de DORA. (de pago)

---

### SPACE: medir productividad sin engañarte `Senior`

**Qué es.** Un marco publicado en 2021 por Nicole Forsgren, Margaret-Anne Storey y otros investigadores de GitHub y Microsoft. Dice que la productividad de desarrollo no cabe en una sola métrica y propone cinco dimensiones: **S**atisfaction and well-being (satisfacción y bienestar), **P**erformance (resultados), **A**ctivity (actividad), **C**ommunication and collaboration (comunicación y colaboración) y **E**fficiency and flow (eficiencia y flujo). Recomienda combinar métricas de varias dimensiones, mezclando datos de sistema y encuestas.

**Por qué importa.** Es tu defensa cuando alguien quiere medir a ingenieros por commits, líneas o PRs. La actividad es solo una dimensión, la más fácil de medir y la más fácil de manipular. DORA mide la entrega del sistema; SPACE amplía la mirada a las personas y al equipo.

**Con agentes de IA.** Con agentes, las métricas de actividad (líneas, PRs, commits) se disparan sin que eso signifique más valor. SPACE ayuda a evaluar el impacto real de la IA: ¿mejora el flujo y la satisfacción?, ¿empeora la carga de revisión o la colaboración?

**Lo que te preguntan.**
- *Tu director quiere medir la productividad del equipo por PRs por persona. ¿Qué le dices?* Que mide solo actividad, que es fácil de manipular y que con agentes aún menos significa. Propondría métricas de varias dimensiones de SPACE, más DORA para la entrega, y siempre a nivel de equipo.

**Dónde estudiarlo.**
- [The SPACE of Developer Productivity (Microsoft Research)](https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/): ficha del artículo original publicado en ACM Queue, con acceso al texto. (gratis)

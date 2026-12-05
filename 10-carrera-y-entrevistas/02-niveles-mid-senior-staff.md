# 02 · Qué significa ser Mid, Senior o Staff

"Senior" no es un número de años. Es un conjunto de expectativas sobre **alcance** (cuánto sistema y cuánta gente afecta tu trabajo), **ambigüedad** (cuánto te tienen que definir el problema), **impacto** (qué cambia en el negocio), **autonomía** (cuánta supervisión necesitas) e **influencia** (cuánto mejoras a los demás). Con la IA escribiendo código, estas dimensiones pesan todavía más: teclear rápido ya no distingue niveles; decidir bien sí.

---

### Qué es un *career ladder* y cómo leerlo `Mid`

**Qué es.** Un documento interno, a veces público, que describe qué se espera en cada nivel de ingeniería (por ejemplo, IC1 a IC7 en Dropbox o E1 a E6 en CircleCI). Suele combinar expectativas por nivel con competencias por eje: técnica, ejecución, colaboración, liderazgo.

**Por qué importa.** Es la vara con la que te miden en las entrevistas, en las evaluaciones de desempeño y en las promociones. Si no lo has leído, no sabes qué te piden. Los títulos no se traducen entre empresas: el "Senior" de una startup puede equivaler a un nivel por debajo en una empresa grande, y viceversa. Usa levels.fyi para comparar niveles entre empresas (ver [06 Negociación](06-negociacion-de-oferta.md)).

**Cómo reconocerlo en el código.** No está en el código, pero se nota en él: un mid entrega PRs correctos en un área; un senior deja diseños, tests y documentación que otros pueden extender; un staff deja decisiones y estándares que cambian cómo trabajan varios equipos.

**Lo que te preguntan.**
- "¿Qué diferencia hay entre tu nivel actual y el siguiente?" Responde con las dimensiones (alcance, ambigüedad, impacto) y un ejemplo tuyo de cada una, no con años.

**Dónde estudiarlo.**
- [Dropbox Engineering Career Framework](https://dropbox.github.io/dbx-career-framework/) (gratis): uno de los frameworks públicos más claros, con expectativas por nivel y por especialidad (SWE, SRE, ML, seguridad...).
- [CircleCI: por qué rediseñamos nuestras carreras de ingeniería](https://circleci.com/blog/why-we-re-designed-our-engineering-career-paths-at-circleci/) (gratis): explica su matriz de competencias de E1 a E6 y enlaza a ella.
- [GitLab: matriz de carrera de ingeniería](https://handbook.gitlab.com/handbook/engineering/careers/matrix/) (gratis): un ladder completamente público, mantenido en su handbook.
- [Every Public Engineering Career Ladder (swyx)](https://swyx.io/career-ladders) (gratis) y [awesome-engineering-ladders](https://github.com/posquit0/awesome-engineering-ladders) (gratis): recopilaciones de ladders públicos de decenas de empresas. Nota: progression.fyi, la recopilación clásica, ya no está activa con ese contenido.

---

### Mid, Senior y Staff en cinco dimensiones `Senior`

**Qué es.** La comparación práctica entre niveles. Resumen basado en el framework de Dropbox (IC3 a IC5) y en StaffEng:

| Dimensión | Mid | Senior | Staff |
| --- | --- | --- | --- |
| **Alcance** | Una funcionalidad o un componente | Los objetivos del equipo a medio plazo; proyectos con dependencias entre equipos | Objetivos de varios equipos y varios años; la estrategia técnica de un área |
| **Ambigüedad** | Problemas definidos; pregunta cuando se atasca | Problemas abiertos con poca dirección; decide prioridades difíciles | Define el *qué* además del *cómo*; encuentra problemas que nadie ha planteado |
| **Impacto** | Entrega con calidad lo que se le asigna | Entrega la mayoría de objetivos del equipo y redirige el esfuerzo cuando algo no mueve la aguja | Cambia la dirección de un grupo; crea nuevas formas de medir el impacto |
| **Autonomía** | Necesita revisión del diseño | Planifica y entrega solo proyectos grandes; detecta riesgos antes que nadie | Trabaja con objetivos, no con tareas; toma decisiones impopulares cuando toca |
| **Multiplicar a otros** | Ayuda a compañeros en su área | Mentoriza, revisa con criterio, sube el nivel del equipo | Modelo de referencia para la organización; forma a futuros seniors y staff |

**Por qué importa.** En la entrevista te nivelan con estas señales. Si cuentas tus historias en términos de "hice esta tarea", te sitúas en Mid aunque tengas diez años de experiencia. En el día a día, la promoción llega cuando *ya* trabajas al nivel siguiente de forma sostenida, no antes. Con IA, el trabajo de un mid se acelera mucho; el de senior y staff, que depende de decidir qué construir y convencer a otros, mucho menos.

**Lo que te preguntan.**
- "Cuéntame el proyecto más complejo que has liderado." Para senior: muestra que definiste el alcance, tomaste decisiones con trade-offs, coordinaste con otros equipos y mediste el resultado.
- "¿Cómo decides en qué trabajar?" Senior/Staff: conectas el trabajo con objetivos de negocio y dices que no a lo que no los mueve.

**Dónde estudiarlo.**
- [Dropbox IC4](https://dropbox.github.io/dbx-career-framework/ic4_software_engineer.html) y [Dropbox IC5 Staff](https://dropbox.github.io/dbx-career-framework/ic5_staff_software_engineer.html) (gratis): compara las dos páginas línea por línea; la diferencia entre niveles se ve sola.
- [The Software Engineer's Guidebook](https://www.engguidebook.com/) (de pago, Gergely Orosz): recorrido por cada etapa de la carrera, de ingeniero a staff, con la visión de empresas grandes.

---

### Arquetipos de Staff `Senior`

**Qué es.** Will Larson describe en StaffEng cuatro formas de ser Staff: **Tech Lead** (dirige la ejecución técnica de un equipo), **Arquitecto** (responsable de la dirección técnica de un área crítica), **Solver** (va a los problemas más difíciles de la organización) y **Right Hand** (amplía el alcance de un directivo). Tanya Reilly añade en *The Staff Engineer's Path* tres pilares del rol: visión de conjunto, ejecución de proyectos y subir el nivel de los demás.

**Por qué importa.** Staff no es "senior con más años". Si apuntas a Staff, tienes que saber qué arquetipo encaja contigo y con lo que necesita la empresa, y preparar historias que lo demuestren. También te ayuda como senior a saber hacia dónde crecer.

**Lo que te preguntan.**
- "¿Cómo influyes en decisiones de equipos que no dependen de ti?" Idea: escribes, construyes consenso con datos, haces el trabajo de "pegamento" (documentos, alineación) y aceptas no llevarte el mérito.
- "Cuéntame una decisión técnica que tomaste para varios equipos." Contexto, alternativas, cómo recogiste opiniones, cómo se comunicó y qué pasó.

**Dónde estudiarlo.**
- [StaffEng: arquetipos](https://staffeng.com/guides/staff-archetypes/) (gratis): los cuatro arquetipos explicados con ejemplos.
- [StaffEng](https://staffeng.com/) (gratis): decenas de entrevistas a ingenieros staff y principal, y guías sobre cómo llegar.
- [Staff Engineer (libro de Will Larson)](https://staffeng.com/book) (de pago): la versión ampliada de las guías.
- [The Staff Engineer's Path](https://noidea.dog/staff) (de pago, Tanya Reilly, O'Reilly): el libro de referencia sobre el día a día del rol; existe edición en español.

---

### Multiplicar a otros `Senior`

**Qué es.** Hacer que el equipo rinda más gracias a ti, no solo producir tú más. Incluye mentoring, revisiones de código que enseñan, documentación, mejorar herramientas y procesos, y el trabajo de "pegamento" que nadie asigna pero que hace que los proyectos salgan.

**Por qué importa.** Es la dimensión que más separa a un mid muy productivo de un senior. En 2026, además, incluye ayudar al equipo a usar la IA con criterio: guías de revisión de código generado, plantillas de especificación para agentes, tests que atrapan los errores típicos de los modelos.

**Lo que te preguntan.**
- "¿Cómo has ayudado a crecer a alguien de tu equipo?" Persona concreta (sin nombre), qué necesitaba, qué hiciste, cómo cambió.
- "¿Qué has mejorado en tu equipo que no fuera tu tarea?" Un proceso o herramienta y su efecto medible.

**Dónde estudiarlo.**
- [StaffEng: trabaja en lo que importa](https://staffeng.com/guides/work-on-what-matters/) (gratis): cómo elegir el trabajo de mayor impacto, incluido el que no se ve.
- [Resilient Management](https://resilient-management.com/) (de pago, Lara Hogan): mentoring, coaching y feedback, útil aunque no seas manager.

---

### Cómo se decide tu nivel en un proceso (*leveling*) `Senior`

**Qué es.** En empresas grandes, el nivel se fija después del loop, comparando tus señales con el ladder. Puedes aprobar y recibir una oferta de un nivel inferior al que pediste (*down-level*).

**Por qué importa.** Un nivel arriba o abajo cambia la compensación mucho más que cualquier negociación posterior, y también el tipo de trabajo que te darán. Las rondas de system design y behavioral son las que más pesan para el nivel; las de código, para el aprobado.

**Lo que te preguntan.**
- El recruiter te pregunta a qué nivel aspiras. Responde con el nivel equivalente de la empresa (búscalo en levels.fyi) y argumenta con alcance e impacto.
- Si te ofrecen un nivel menos: pregunta qué señales faltaron y si hay revisión a los 6-12 meses. A veces se puede pedir una ronda adicional.

**Dónde estudiarlo.**
- [StaffEng: conseguir el título donde estás](https://staffeng.com/guides/getting-the-title-where-you-are/) (gratis): cómo funcionan las promociones y los paquetes de promoción.
- [StaffEng: promo packets](https://staffeng.com/guides/promo-packets/) (gratis): qué evidencia se presenta para justificar un nivel.

---

### IC o manager `Senior`

**Qué es.** A partir de senior, la carrera se bifurca: seguir como *individual contributor* (Staff, Principal) o pasar a gestión (Engineering Manager). En la mayoría de empresas grandes son caminos paralelos con compensación comparable.

**Por qué importa.** Mucha gente pasa a manager porque cree que es la única forma de crecer. No lo es, y son trabajos distintos: un manager mide su éxito por el de su equipo y pasa la mayor parte del día con personas, no con sistemas. Es una decisión reversible, pero con coste.

**Lo que te preguntan.**
- "¿Dónde te ves en cinco años?" Una respuesta honesta sobre qué tipo de trabajo te motiva (sistemas o personas) es mejor que una genérica.

**Dónde estudiarlo.**
- [The Manager's Path](https://www.oreilly.com/library/view/the-managers-path/9781491973882/) (de pago, Camille Fournier, O'Reilly): recorre cada escalón, desde mentor y tech lead hasta CTO; los primeros capítulos son útiles para cualquier senior.
- [StaffEng: introducción](https://staffeng.com/guides/overview-overview/) (gratis): por qué el camino técnico sin gestión está mal definido en muchas empresas y qué cubre cada parte de la guía.

# 05 · CV, LinkedIn, GitHub y portfolio en 2026

En 2026 un puesto publicado puede recibir cientos o miles de solicitudes, muchas escritas con IA y algunas directamente falsas. Eso tiene dos efectos: los filtros son más agresivos y las señales que no se pueden generar (referencias, impacto verificable, criterio demostrado) valen más. Tu CV no tiene que contar todo lo que sabes; tiene que conseguir la primera llamada.

---

### Un CV orientado a impacto `Junior`

**Qué es.** Un documento de una página (dos como máximo con mucha experiencia) donde cada línea de experiencia describe un resultado, no una tarea. Fórmula habitual: **verbo de acción + qué hiciste + resultado medible + cómo** ("Reduje un 40 % la latencia p99 del checkout migrando las consultas de inventario a una caché con invalidación por eventos").

**Por qué importa.** Un estudio de interviewing.io con 76 recruiters encontró que dedican unos 30 segundos a cada CV y que miran sobre todo empresas y universidades conocidas. No puedes cambiar tu historial, pero sí que lo importante se vea en esos segundos: títulos claros, fechas, empresas y las dos o tres líneas con más impacto arriba. Para senior, las líneas tienen que hablar de alcance: equipos, sistemas, decisiones, personas.

**Cómo reconocerlo.** Señales de un CV débil: listas de tecnologías sin contexto, "responsable de...", "participé en...", párrafos largos, foto y datos personales innecesarios, el mismo CV para todos los puestos. Señales de uno fuerte: números, verbos de decisión (diseñé, lideré, decidí, migré, reduje), adaptación a cada oferta.

**Lo que te preguntan.**
- "Cuéntame más de esta línea." Cada línea de tu CV es una posible pregunta. Si no puedes hablar cinco minutos de ella, quítala.
- "¿Cuál fue exactamente tu papel?" Si escribiste "lideré", prepárate para demostrarlo.

**Dónde estudiarlo.**
- [Tech Interview Handbook: CV](https://www.techinterviewhandbook.org/resume/) (gratis): guía práctica con plantilla y ejemplos de líneas buenas y malas.
- [The Tech Resume Inside Out](https://thetechresume.com/) (de pago, Gergely Orosz): libro corto escrito con recruiters y hiring managers de empresas tecnológicas.
- [interviewing.io: los recruiters y los CV](https://interviewing.io/blog/are-recruiters-better-than-a-coin-flip-at-judging-resumes) (gratis): experimento que muestra que los recruiters aciertan poco más que al azar al decidir a quién entrevistar y que discrepan mucho entre sí.

---

### Filtros ATS: qué hacen y qué no `Junior`

**Qué es.** Un ATS (*Applicant Tracking System*: Greenhouse, Lever, Workday, Ashby...) es el software donde las empresas reciben y gestionan las candidaturas. Extrae el texto del CV, permite al recruiter buscar por palabras clave y filtrar por preguntas obligatorias (ubicación, permiso de trabajo, años de experiencia). Cada vez más incluyen funciones de IA para resumir o clasificar candidatos.

**Por qué importa.** El mito de que "un robot rechaza el 75 % de los CV" no tiene una fuente sólida; en la práctica, la mayoría de descartes los hace una persona mirando muy rápido, o una pregunta eliminatoria del formulario. Lo que sí debes cuidar: que el ATS pueda leer tu CV y que las palabras clave del puesto aparezcan si las dominas.

**Cómo hacerlo.**
- PDF generado desde texto (no una imagen escaneada), una sola columna, sin tablas complejas ni texto en cabeceras.
- Nombres estándar de secciones: Experiencia, Educación, Habilidades.
- Usa los términos del anuncio si son verdad ("PostgreSQL", no solo "SQL").
- Responde con cuidado a las preguntas del formulario: ahí están los filtros automáticos de verdad.
- No escondas texto ni copies el anuncio en blanco: los recruiters lo detectan y descartan la candidatura.

**Lo que te preguntan.**
- No te preguntan por el ATS, pero sí "¿por qué te interesa este puesto?" en el formulario. Una respuesta específica de dos frases escrita por ti vale más que un párrafo generado.

**Dónde estudiarlo.**
- [Tech Interview Handbook: CV](https://www.techinterviewhandbook.org/resume/) (gratis): incluye la parte de formato compatible con ATS.

---

### LinkedIn y los recruiters `Junior`

**Qué es.** Tu perfil público profesional y el principal canal por el que los recruiters buscan candidatos. Lo importante: titular, sección "Acerca de", experiencia con logros y la opción de indicar que estás abierto a ofertas (visible solo para recruiters si lo prefieres).

**Por qué importa.** Las ofertas que llegan por un recruiter (*outbound*) tienen más tasa de éxito que las solicitudes en frío, porque alguien ya ha decidido que encajas. El titular es lo que aparece en las búsquedas: "Senior Backend Engineer · Sistemas de pagos · Go, PostgreSQL, AWS" funciona mejor que "Apasionado por la tecnología".

**Lo que te preguntan.**
- Un recruiter te escribe: "¿Te interesa hablar?" Si no te interesa, responde igual con una línea; las relaciones con recruiters duran años.

**Dónde estudiarlo.**
- [Tech Interview Handbook](https://www.techinterviewhandbook.org/) (gratis): la sección de CV aplica casi igual al perfil.

---

### GitHub y portfolio que demuestran criterio `Mid`

**Qué es.** Repositorios y proyectos públicos que enseñan cómo piensas. En 2026 un repositorio con mucho código ya no demuestra nada: cualquiera genera una aplicación completa con un agente en una tarde. Lo que demuestra criterio es lo que la IA no aporta sola: decisiones documentadas, tests que cubren lo que importa, un diseño que se puede explicar.

**Por qué importa.** Para muchos seniors con experiencia en empresas grandes el GitHub personal no importa: su código es privado. Para quien cambia de sector, viene de una empresa pequeña o busca su primer trabajo, un buen proyecto puede abrir puertas. Lo que buscan quienes lo revisan: ¿hay un README que explique el problema y las decisiones?, ¿hay tests?, ¿el historial de commits cuenta una historia?

**Cómo reconocerlo.** Un proyecto que demuestra criterio tiene:
- Un README con el problema, la arquitectura en un diagrama, cómo ejecutarlo y una sección de **decisiones y trade-offs**.
- Registros de decisión (ADRs) cortos para las elecciones importantes.
- Tests útiles y CI que los ejecuta.
- Si usaste IA, una nota honesta de cómo: qué delegaste, qué revisaste, qué corregiste. Bien contado, es una ventaja.
- Algo medido: un benchmark, una prueba de carga, un antes y después.

Contribuciones a proyectos open source (aunque sean pequeñas: documentación, un bug, un test) pesan más que diez proyectos personales: demuestran que sabes leer código ajeno, seguir convenciones y aceptar revisión.

**Lo que te preguntan.**
- "Explícame este proyecto de tu GitHub." Igual que con el take-home: si no lo entiendes a fondo, mejor no enseñarlo.
- "¿Qué cambiarías si tuviera diez veces más usuarios?" Ten pensada la respuesta.

**Dónde estudiarlo.**
- [Documenting Architecture Decisions (Michael Nygard)](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) (gratis): el artículo original de los ADR; añadir tres o cuatro a un proyecto personal lo distingue de inmediato.
- [adr.github.io](https://adr.github.io/) (gratis): plantillas y herramientas para ADRs.

---

### El *brag document* `Mid`

**Qué es.** Un documento privado donde apuntas, cada semana o cada mes, lo que has hecho: proyectos, decisiones, incidentes resueltos, personas a las que ayudaste, cifras de impacto, feedback recibido.

**Por qué importa.** Nadie recuerda lo que hizo hace un año. Este documento es la materia prima de tu CV, de tu banco de historias behavioral (ver [03](03-behavioral-y-historias.md)), de tus evaluaciones de desempeño y de tu paquete de promoción. También ayuda a tu manager a defenderte.

**Lo que te preguntan.**
- "¿Cuál fue tu mayor impacto el año pasado?" Con un brag document, respondes con datos y en segundos.

**Dónde estudiarlo.**
- [Get your work recognized: write a brag document (Julia Evans)](https://jvns.ca/blog/brag-documents/) (gratis): el artículo que popularizó la idea, con plantilla.

---

### Referidos y red profesional `Junior`

**Qué es.** Que alguien de dentro de la empresa te recomiende. La mayoría de empresas grandes tienen un programa de referidos que hace que tu CV llegue directamente a un recruiter.

**Por qué importa.** Con miles de solicitudes por puesto y criba de CV poco fiable, un referido es la forma más eficaz de saltarte el primer filtro. No hace falta conocer a alguien íntimamente: excompañeros, gente de comunidades técnicas, autores de proyectos en los que has contribuido. Pide el referido con contexto: el puesto concreto, tu CV y dos líneas sobre por qué encajas.

**Lo que te preguntan.**
- "¿Cómo conociste a la persona que te recomendó?" Responde con naturalidad.

**Dónde estudiarlo.**
- [interviewing.io: por qué escribir CV es en gran parte humo](https://interviewing.io/blog/why-resume-writing-is-snake-oil) (gratis): argumento con datos de que pulir el CV aporta poco y de que escribir directamente al hiring manager suele dar más resultado.

# 06 · Qué dice la evidencia sobre productividad

Entre "la IA multiplica por diez" y "la IA no sirve para nada" hay datos. Ninguno es definitivo, y saber leerlos (qué midieron, a quién, con qué herramientas y qué no pueden afirmar) es parte del criterio que se espera de un senior.

---

### El estudio de METR (2025) y su seguimiento (2026) `Mid`

**Qué es.** Un ensayo controlado aleatorizado de METR publicado en julio de 2025: 16 desarrolladores con experiencia en grandes proyectos de código abierto resolvieron 246 issues reales de sus propios repositorios; cada issue se asignó al azar a "IA permitida" o "IA prohibida" (sobre todo Cursor con modelos Claude 3.5/3.7 Sonnet). Con IA tardaron **un 19 % más**. Antes esperaban ir un 24 % más rápido y, después de terminar, seguían creyendo que habían ido un 20 % más rápido.

En febrero de 2026, METR publicó una actualización con un estudio nuevo (desde agosto de 2025, 57 desarrolladores, más de 800 tareas, 143 repositorios). Las estimaciones pasaron a una **reducción** de tiempo con IA (−18 % para los que repetían, −4 % para los nuevos), con intervalos de confianza que incluyen el cero. METR advierte que el diseño se rompió por efectos de selección: muchos desarrolladores ya no querían trabajar sin IA y entre el 30 % y el 50 % reconoció no haber enviado tareas que no querían hacer sin ella. Su conclusión: probablemente la aceleración en 2026 es mayor que en 2025, pero estos datos son una evidencia muy débil de cuánto.

**Por qué importa.** La lección duradera no es el −19 %, sino la **brecha entre percepción y medida**: la gente se siente más rápida aunque no lo sea. Por eso "el equipo dice que va más rápido" no basta como métrica. Límites: muestra pequeña, perfil muy concreto (expertos en repos que conocen a fondo, donde la IA aporta menos) y herramientas que en meses quedan anticuadas; METR mismo califica el resultado de 2025 como histórico.

**Lo que te preguntan.**
- *"¿La IA te hace más productivo?"* Responde con matices: depende del tipo de tarea y de tu familiaridad con el código; cita la brecha percepción-medida y explica qué medirías tú (tiempo hasta merge, defectos, retrabajo) en vez de confiar en la sensación.

**Dónde estudiarlo.**
- [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity, METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) (gratis): resumen del estudio y lista de salvedades.
- [El paper en arXiv](https://arxiv.org/abs/2507.09089) (gratis): metodología completa.
- [Actualización de febrero de 2026, METR](https://metr.org/blog/2026-02-24-uplift-update/) (gratis): el nuevo estudio y por qué sus números no son fiables.

---

### Lo que pueden hacer los modelos solos: horizonte temporal de tareas `Senior`

**Qué es.** Otra línea de METR: medir la duración (en tiempo humano) de las tareas que un agente completa con un 50 % de éxito. En su actualización de noviembre de 2026 estima que ese horizonte se duplica aproximadamente cada 3,6 meses (con un intervalo de confianza amplio), más rápido que los ~7 meses que estimaba en 2025.

**Por qué importa.** Explica por qué el tamaño de tarea que puedes delegar crece cada pocos meses y por qué las conclusiones sobre "lo que la IA no puede hacer" caducan rápido. Límites: son tareas de benchmark bien definidas y verificables, no el trabajo ambiguo del día a día; un 50 % de éxito no es fiabilidad de producción; y el propio METR señala que la selección de tareas influye en la tendencia.

**Lo que te preguntan.**
- *"¿Qué significa que los agentes completen tareas de varias horas?"* Que puedo delegar trozos más grandes, pero la verificación crece con ellos; y que esa medida es con una tasa de éxito que no aceptaría en producción sin revisión.

**Dónde estudiarlo.**
- [Measuring AI Ability to Complete Long Tasks, METR](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) (gratis): la metodología del horizonte temporal.
- [Q4 2026 capability update, METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) (gratis): la estimación más reciente y sus salvedades.

---

### Informe DORA 2025 sobre desarrollo asistido por IA `Mid`

**Qué es.** El informe anual de DORA (Google Cloud), dedicado en 2025 a la IA, con casi 5.000 profesionales encuestados. Datos principales: el 90 % usa IA en el trabajo (mediana de dos horas al día); más del 80 % percibe más productividad y el 59 %, mejor calidad de código; pero solo el 24 % confía "mucho" en la IA y el 30 % confía poco o nada. A nivel de entrega, la adopción de IA ya se asocia con más *throughput*, pero sigue asociándose con más inestabilidad. Su tesis central: la IA es un **amplificador** de las fortalezas y debilidades que ya tiene la organización. Propone un modelo de siete capacidades (entre ellas, plataformas internas de calidad, flujos de trabajo en lotes pequeños y una postura clara sobre el uso de IA).

**Por qué importa.** Es el argumento para invertir en prácticas (tests, CI, lotes pequeños, plataforma interna) antes que en licencias. Límites: es una encuesta (datos autodeclarados y percepción), con relaciones estadísticas que no prueban causalidad, y está patrocinada por un proveedor de IA.

**Lo que te preguntan.**
- *"Tu empresa quiere medir el impacto de la IA. ¿Qué propones?"* Métricas de entrega antes y después (frecuencia de despliegue, *lead time*, tasa de fallos de cambio, tiempo de recuperación), más tiempo de revisión y retrabajo, no solo encuestas de satisfacción.

**Dónde estudiarlo.**
- [DORA 2025: State of AI-assisted Software Development](https://dora.dev/research/2025/dora-report/) (gratis): página oficial del informe y del modelo de capacidades.
- [How are developers using AI? Inside our 2025 DORA report, Google](https://blog.google/technology/developers/dora-report-2025/) (gratis): resumen con las cifras principales.

---

### Encuestas de Stack Overflow 2025 y 2026 `Junior`

**Qué es.** La mayor encuesta anual a desarrolladores.
- **2025:** el 84 % usa o planea usar IA; el 46 % desconfía de la precisión de sus resultados frente al 33 % que confía; el 66 % cita como mayor frustración las soluciones "casi correctas"; el 31 % usaba agentes en el trabajo y el 77 % decía que el *vibe coding* no forma parte de su trabajo profesional.
- **2026** (más de 30.000 respuestas): el 73 % de quienes usan asistentes o agentes de código los usa a diario; un tercio de los usuarios diarios pasa cuatro o más horas al día con IA; el 66 % trabaja con agentes de código, con Claude Code (66 %) y GitHub Copilot (59 %) como los más citados; solo el 20 % usa IA para desplegar u operar sistemas en producción; y la atribución de fuentes aparece como requisito clave para confiar en una respuesta.

**Por qué importa.** Muestran una adopción casi total con confianza condicionada: la gente usa la IA a diario y a la vez verifica. Ese es exactamente el perfil profesional que buscan las empresas. Límites: muestra autoseleccionada (comunidad de Stack Overflow), datos de percepción, y las preguntas cambian de un año a otro, lo que dificulta comparar.

**Lo que te preguntan.**
- *"¿Confías en el código que genera la IA?"* Confío en lo que verifico. Explica tu proceso, no tu sensación.

**Dónde estudiarlo.**
- [Stack Overflow Developer Survey 2025, sección IA](https://survey.stackoverflow.co/2025/ai) (gratis): cifras de uso, confianza y agentes.
- [Stack Overflow Developer Survey 2026](https://survey.stackoverflow.co/2026/) (gratis): resultados completos de 2026.
- [The results of the 2026 Developer Survey are here](https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/) (gratis): resumen oficial de los hallazgos sobre IA.

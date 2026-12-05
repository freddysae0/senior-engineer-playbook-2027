# 03 · Behavioral: historias que demuestran nivel

La entrevista behavioral parte de una idea simple: lo que hiciste en el pasado predice lo que harás. No se aprueba con respuestas "correctas", sino con **evidencia concreta** contada con estructura. La buena noticia: es la ronda que más mejora con preparación, porque las preguntas se repiten y tus historias son siempre las mismas.

---

### El método STAR y sus variantes `Junior`

**Qué es.** STAR ordena una respuesta en cuatro partes: **Situación** (contexto mínimo), **Tarea** (qué te tocaba a ti), **Acción** (qué hiciste tú, paso a paso) y **Resultado** (qué cambió, con números si puede ser). Variantes comunes:
- **STAR-L** o **STARR**: añade **Learning/Reflection**, qué aprendiste o qué harías distinto. Para senior casi es obligatorio.
- **CARL**: Contexto, Acción, Resultado, Aprendizaje; igual que STAR-L pero junta situación y tarea.
- **SAO**: Situación, Acción, Resultado (*Outcome*); versión corta para preguntas rápidas.

**Por qué importa.** Sin estructura, las historias se pierden en el contexto y nunca llegan a lo que hiciste. Proporción orientativa: 15 % situación y tarea, 60 % acción, 25 % resultado y aprendizaje. Duración: dos a tres minutos; el entrevistador repreguntará lo que le interese. Amazon recomienda explícitamente STAR y pide hablar en primera persona del singular ("yo hice"), no en plural.

**Lo que te preguntan.**
- Cualquier "cuéntame una vez que...". La estructura es la misma; cambia la historia.
- "¿Y qué hiciste tú exactamente?" Es la repregunta más común. Si tu historia está llena de "nosotros", te la harán.

**Dónde estudiarlo.**
- [Amazon: guía de entrevistas](https://www.aboutamazon.com/news/workplace/amazon-interview-guide) (gratis): STAR explicado por la empresa que más lo usa.
- [Tech Interview Handbook: behavioral](https://www.techinterviewhandbook.org/behavioral-interview/) (gratis): preparación paso a paso, con el método STAR y errores típicos.

---

### Las preguntas más comunes `Mid`

**Qué es.** Casi todas las preguntas behavioral caen en una docena de familias. Las que más se repiten en ingeniería:

1. Un conflicto o desacuerdo con un compañero, manager o producto.
2. Un fracaso o error tuyo (un bug en producción, un proyecto que salió mal).
3. Liderar sin autoridad: convencer a otro equipo o a gente que no depende de ti.
4. Una decisión técnica difícil con información incompleta.
5. Entregar bajo presión: plazo imposible, recortar alcance.
6. Recibir feedback duro y qué hiciste con él.
7. Ayudar a crecer a alguien (mentoring).
8. Un proyecto del que estás orgulloso y por qué.
9. Algo que mejoraste sin que te lo pidieran (ownership).
10. Trabajar con ambigüedad: requisitos vagos o cambiantes.
11. Decir que no a una petición (de un stakeholder, de tu manager).
12. Por qué esta empresa y por qué ahora.

**Por qué importa.** Si preparas una historia sólida para cada familia, puedes adaptar la misma historia a varias preguntas. Las empresas con valores escritos (como los Leadership Principles de Amazon) formulan sus preguntas a partir de ellos: léelos antes y mapea tus historias.

**Lo que te preguntan.**
- En 2026 ha aparecido una familia nueva: "Cuéntame una vez que la IA te dio una respuesta incorrecta y cómo lo detectaste" o "¿Cómo decides qué delegar en un agente?". Prepara una historia: buscan criterio, no entusiasmo.

**Dónde estudiarlo.**
- [Tech Interview Handbook: preguntas behavioral más comunes](https://www.techinterviewhandbook.org/behavioral-interview-questions/) (gratis): lista amplia, incluidas las que usan empresas concretas.
- [Amazon Leadership Principles](https://www.amazon.jobs/content/en/our-workplace/leadership-principles) (gratis): los 16 principios de los que salen sus preguntas; útiles para entender qué evalúan otras empresas también.

---

### Tu banco de 6-8 historias `Mid`

**Qué es.** Un documento propio con seis a ocho historias reales, cada una escrita en STAR-L, y una tabla que indica qué preguntas cubre cada una. Una buena historia cubre dos o tres familias.

**Por qué importa.** Improvisar historias en la entrevista produce respuestas vagas. Con un banco preparado respondes rápido, con detalle y con números. Para senior, al menos la mitad de las historias deben tener alcance de equipo o de varios equipos.

Ejemplo de matriz (marca con X qué familias cubre cada historia):

| Historia | Conflicto | Fracaso | Liderar sin autoridad | Decisión difícil | Presión | Mentoring |
| --- | --- | --- | --- | --- | --- | --- |
| Migración de la base de datos de pagos | | | X | X | X | |
| Incidente que causé con un cambio de configuración | | X | | | X | |
| Desacuerdo con producto sobre recortar el MVP | X | | | X | | |
| Onboarding de dos juniors en un sistema legacy | | | | | | X |
| Convencer a otro equipo de cambiar su API | X | | X | | | |
| Revertir una arquitectura que había propuesto yo | | X | | X | | |

**Cómo prepararlo.**
1. Repasa tus evaluaciones de desempeño, tu brag document (ver [05 CV](05-cv-linkedin-github.md)) y tus PRs y documentos de diseño del último par de años.
2. Elige las historias con más alcance, más tensión y resultados medibles.
3. Escribe cada una en STAR-L en 150-250 palabras. Busca el número: latencia, coste, incidentes, tiempo ahorrado, usuarios afectados.
4. Ensáyalas en voz alta, con cronómetro, hasta que duren dos o tres minutos sin leer.
5. Prepara las repreguntas: "¿qué harías distinto?", "¿qué opinaba la otra persona?", "¿cómo lo mediste?".

**Lo que te preguntan.**
- "Cuéntame otra." Por eso necesitas varias: muchas entrevistas piden dos ejemplos de la misma familia.

**Dónde estudiarlo.**
- [Tech Interview Handbook: rúbricas behavioral](https://www.techinterviewhandbook.org/behavioral-interview-rubrics/) (gratis): cómo se puntúan las respuestas según el nivel.

---

### Respuesta débil frente a respuesta fuerte `Senior`

**Qué es.** La diferencia entre una respuesta que no da señal y una que demuestra nivel senior, con la misma pregunta.

**Pregunta:** "Cuéntame un desacuerdo técnico con un compañero."

**Respuesta débil.**
> "Una vez un compañero quería usar MongoDB y yo PostgreSQL. Discutimos un poco, pero al final le convencí porque Postgres es mejor para datos relacionales. El proyecto salió bien."

Problemas: no hay contexto de negocio, no se ve cómo se decidió (parece una cuestión de opinión), "le convencí" sin argumentos, no hay resultado medible ni aprendizaje, y la frase "Postgres es mejor" suena a dogma.

**Respuesta fuerte (resumida).**
> "**S:** Íbamos a lanzar un sistema de reservas para 200 restaurantes en tres meses. **T:** Yo era el responsable técnico del backend. Un compañero senior proponía MongoDB por la flexibilidad del esquema; yo tenía dudas porque las reservas necesitaban transacciones entre mesas y pagos. **A:** En lugar de discutir en abstracto, escribí un documento de una página con los tres requisitos que más pesaban: consistencia en pagos, consultas de disponibilidad por franja y velocidad de desarrollo. Le pedí que añadiera los suyos. Hicimos una prueba de dos días con el caso más difícil, la reserva simultánea de la misma mesa, en ambas opciones. Con Postgres y bloqueo a nivel de fila era sencillo; en Mongo requería más código propio. Reconocí que su punto de flexibilidad era válido y acordamos usar columnas JSONB para los datos variables de cada restaurante. **R:** Lanzamos a tiempo y en el primer año no tuvimos ninguna doble reserva. El documento se convirtió en la plantilla de decisiones del equipo. **L:** Aprendí que un desacuerdo se resuelve antes con un experimento pequeño que con una reunión larga, y que conviene incorporar la parte buena de la otra propuesta."

Por qué funciona: contexto de negocio, responsabilidad clara, método objetivo (criterios escritos, prueba), respeto a la otra persona, solución que integra ambas posturas, resultado medible y efecto más allá del proyecto.

**Pregunta:** "Cuéntame un fracaso."

- **Débil:** "Soy muy perfeccionista y a veces me cuesta delegar." No es un fracaso; es una evasiva y los entrevistadores la reconocen.
- **Fuerte:** un error real con consecuencias (un despliegue que tiró un servicio 40 minutos), tu responsabilidad sin excusas, cómo lo mitigaste, qué cambiaste para que no se repita (un test, una alerta, un proceso de revisión) y cómo compartiste el aprendizaje (un postmortem sin culpables).

**Por qué importa.** Los entrevistadores puntúan señales, no anécdotas. La versión fuerte da señales de criterio técnico, colaboración, ownership y aprendizaje en tres minutos.

**Lo que te preguntan.**
- "¿Qué opinaba la otra persona del resultado?" Si no lo sabes, la historia pierde fuerza. Piensa en ello antes.

**Dónde estudiarlo.**
- [Amazon: los principios de liderazgo en la entrevista](https://www.aboutamazon.com/news/workplace/amazon-leadership-principles-interview) (gratis): ejemplos de cómo conectar historias con valores concretos.

---

### Errores típicos en behavioral `Mid`

**Qué es.** Los fallos que más hunden una buena experiencia en esta ronda.

- **"Nosotros" todo el rato.** No se sabe qué hiciste tú.
- **Sin resultado.** La historia termina en "y lo implementamos".
- **Culpar a otros.** El compañero incompetente, el manager que no entendía. Aunque sea verdad, da mala señal.
- **Historias hipotéticas.** "Lo que yo haría es..." cuando la pregunta es "cuéntame una vez que...".
- **Historias demasiado pequeñas para el nivel.** Para senior, "arreglé un bug difícil" no basta si no hay alcance de equipo.
- **Fracasos falsos o sin consecuencias.**
- **Respuestas de diez minutos.** Se pierde el hilo y no da tiempo a más preguntas.
- **Mentir o adornar.** Las repreguntas lo destapan.

**Por qué importa.** Un solo "red flag" (culpar, falta de ownership, falta de honestidad) puede vetar una candidatura aunque las rondas técnicas sean excelentes.

**Lo que te preguntan.**
- "¿Qué harías distinto?" Si respondes "nada", pierdes la oportunidad de mostrar reflexión.

**Dónde estudiarlo.**
- [Tech Interview Handbook: behavioral](https://www.techinterviewhandbook.org/behavioral-interview/) (gratis): incluye qué evitar y cómo practicar.
- [Mock interviews (Tech Interview Handbook)](https://www.techinterviewhandbook.org/mock-interviews/) (gratis): opciones para practicar con otras personas, gratis y de pago.

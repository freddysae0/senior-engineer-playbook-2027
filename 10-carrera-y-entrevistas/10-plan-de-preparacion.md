# 10 · Plan de preparación: 4 u 8 semanas

Dos planes para preparar un proceso de nivel senior en una empresa grande, pensados para alguien que trabaja a tiempo completo: unas 8-10 horas por semana en el de 4 semanas (más intenso) y 5-7 en el de 8. Ajusta el reparto a tu punto débil: si llevas años sin hacer algoritmos, dale más peso al código; si nunca has diseñado sistemas a escala, a system design. La regla que no cambia: **practica en voz alta y con otra persona**, no solo leyendo.

---

### Plan de 4 semanas `Mid`

**Qué es.** Un plan comprimido para cuando ya tienes un proceso en marcha o una base sólida. Prioriza lo que más pesa en el nivel: system design, behavioral y lectura de código.

| Semana | Código y lectura | System design | Behavioral y carrera |
| --- | --- | --- | --- |
| **1** | Patrones básicos: arrays, hash maps, dos punteros, ventana deslizante. 8-10 problemas de [Grind 75](https://www.techinterviewhandbook.org/grind75). Un ejercicio de revisión de un PR real | Repasa el marco de respuesta (requisitos, estimaciones, API, datos, diseño, profundizar, fallos). Un diseño sencillo por escrito | Escribe tu pitch de 90 segundos. Elige 6-8 historias y rellena la matriz del [capítulo 03](03-behavioral-y-historias.md) |
| **2** | Árboles, grafos (BFS/DFS), heaps. 8-10 problemas. Un "bug squash": clona un repositorio open source, rompe algo y arréglalo cronometrado | Dos diseños clásicos (acortador de URLs, feed o chat). Lee sobre cachés, colas y particionado en el [capítulo 06](../06-system-design/) | Escribe las historias en STAR-L. Ensaya tres en voz alta con cronómetro |
| **3** | Problemas de varias partes y extensiones. Una sesión de código con IA permitida: implementa algo en un repositorio real narrando cada decisión | Dos diseños más, uno con requisitos de consistencia fuerte (pagos, reservas). Primer simulacro con otra persona | Ensaya el resto de historias. Prepara preguntas para cada tipo de entrevistador. Investiga la empresa: producto, negocio, valores |
| **4** | Dos simulacros completos de código (uno clásico, uno con IA). Repasa errores de las semanas anteriores | Segundo simulacro. Repasa trade-offs típicos en voz alta | Simulacro behavioral. Revisa niveles y compensación en levels.fyi; prepara tu respuesta a "¿cuánto quieres?" |

**Por qué importa.** Cuatro semanas no bastan para aprender todo desde cero, pero sí para ordenar lo que sabes y practicar cómo lo cuentas, que es donde suspende la mayoría de seniors.

**Lo que te preguntan.**
- No es una pregunta de entrevista, pero sí de tu recruiter: "¿Cuándo estarás listo para el loop?" Pedir dos o tres semanas para prepararte es normal y casi siempre se acepta.

**Dónde estudiarlo.**
- [Tech Interview Handbook: plan de estudio](https://www.techinterviewhandbook.org/coding-interview-study-plan/) (gratis): planes de código por número de semanas.
- [Grind 75](https://www.techinterviewhandbook.org/grind75) (gratis): genera la lista de problemas según las horas y semanas que tengas.

---

### Plan de 8 semanas `Senior`

**Qué es.** Un plan completo para preparar un proceso de senior o staff desde una base razonable, con tiempo para consolidar y para hacer varios simulacros.

| Semana | Foco principal | Tareas |
| --- | --- | --- |
| **1** | Diagnóstico y material | Haz un simulacro de cada tipo (código, design, behavioral) para ver dónde estás. Actualiza tu brag document y tu CV ([capítulo 05](05-cv-linkedin-github.md)). Lee el ladder de tu empresa objetivo o uno público ([capítulo 02](02-niveles-mid-senior-staff.md)) |
| **2** | Código: patrones I | Arrays, strings, hash maps, dos punteros, ventana deslizante, búsqueda binaria. 12-15 problemas. Practica narrar en voz alta desde el primer día |
| **3** | Código: patrones II y lectura | Árboles, grafos, heaps, backtracking sencillo. 12-15 problemas. Dos ejercicios de lectura: revisar un PR real de un proyecto open source y un "bug squash" ([capítulo 01](../01-leer-codigo/)) |
| **4** | System design: fundamentos | Repasa el [capítulo 06](../06-system-design/): escalado, cachés, colas, bases de datos, consistencia. Dos diseños por escrito con trade-offs explícitos |
| **5** | System design: práctica | Cuatro diseños, dos de ellos con otra persona. Uno a nivel staff: incluye migración desde un sistema existente y coordinación entre equipos |
| **6** | Behavioral y comunicación | Escribe las 6-8 historias en STAR-L; ensáyalas todas. Haz un simulacro behavioral con alguien que te repregunte. Repasa la rúbrica del [capítulo 04](04-comunicar-en-la-entrevista-tecnica.md) |
| **7** | Formatos 2026 y empresa | Dos sesiones de código con IA permitida, narrando y rechazando sugerencias con argumentos. Un take-home simulado de 3 horas con su defensa. Investiga la empresa, su producto y sus valores; prepara preguntas por entrevistador |
| **8** | Simulacros y negociación | Un loop simulado completo (código, design, behavioral, hiring manager) en uno o dos días. Repasa errores. Prepara la negociación con datos de levels.fyi ([capítulo 06](06-negociacion-de-oferta.md)). Descansa la víspera |

**Por qué importa.** Ocho semanas permiten espaciar la práctica, que fija mucho mejor que concentrarla, y hacer suficientes simulacros como para que los nervios no te quiten la mitad de tu nivel. Si buscas Staff, dedica más tiempo a system design con contexto organizativo y a historias de influencia entre equipos.

**Lo que te preguntan.**
- En la ronda final: "¿Por qué deberíamos contratarte?" Tras ocho semanas tienes la respuesta: tus tres historias más fuertes resumidas en una frase cada una, conectadas con lo que necesita el equipo.

**Dónde estudiarlo.**
- [Tech Interview Handbook: mock interviews](https://www.techinterviewhandbook.org/mock-interviews/) (gratis): dónde encontrar compañeros o entrevistadores para simulacros.
- [interviewing.io](https://interviewing.io/guides/hiring-process) (gratis las guías; simulacros con ingenieros de empresas grandes, de pago).
- [Hello Interview: system design en poco tiempo](https://www.hellointerview.com/learn/system-design/in-a-hurry/introduction) (gratis, con partes de pago): un recorrido rápido por el marco de respuesta y los conceptos clave.

---

## Autoevaluación del capítulo 10

Si no puedes responder en voz alta a una pregunta en dos minutos, vuelve al tema indicado.

1. Enumera las fases de un proceso típico en una empresa grande y qué pregunta responde cada una. ([01](01-proceso-de-entrevista.md))
2. ¿Qué evalúa una ronda de código con IA permitida y qué hace un candidato fuerte que no hace uno débil? ([01](01-proceso-de-entrevista.md))
3. ¿Por qué han vuelto algunas empresas a las rondas presenciales? Cita al menos dos datos con su fuente. ([01](01-proceso-de-entrevista.md))
4. Explica la diferencia entre Mid, Senior y Staff en alcance, ambigüedad e impacto, con un ejemplo tuyo de cada dimensión. ([02](02-niveles-mid-senior-staff.md))
5. Nombra los cuatro arquetipos de Staff de StaffEng y di cuál encaja contigo y por qué. ([02](02-niveles-mid-senior-staff.md))
6. Cuenta en STAR-L, en menos de tres minutos, un desacuerdo técnico. ¿Qué repregunta esperarías? ([03](03-behavioral-y-historias.md))
7. Plantea un trade-off con la fórmula "A o B; A es mejor en X pero peor en Y; dado Z elijo A; si cambia W, B". ([04](04-comunicar-en-la-entrevista-tecnica.md))
8. Según la rúbrica, ¿qué señales distinguen a un senior de un mid en una entrevista de código? ([04](04-comunicar-en-la-entrevista-tecnica.md))
9. Reescribe una línea de tu CV con la fórmula verbo + qué + resultado medible + cómo. ([05](05-cv-linkedin-github.md))
10. ¿Qué debe tener un proyecto de GitHub para demostrar criterio y no solo código generado? ([05](05-cv-linkedin-github.md))
11. Desglosa los componentes de una compensación total y explica la diferencia entre RSUs y opciones. ([06](06-negociacion-de-oferta.md))
12. Un recruiter insiste en que des una cifra en la primera llamada. ¿Qué respondes, palabra por palabra? ([06](06-negociacion-de-oferta.md))
13. Describe tu plan para los primeros 30, 60 y 90 días en una empresa grande. ¿Qué errores evitarías? ([07](07-primeros-90-dias.md))
14. ¿Qué secciones tiene un buen design doc y cuándo no merece la pena escribirlo? ¿En qué se diferencia de un ADR? ([08](08-trabajo-diario-del-senior.md))
15. ¿Qué dicen los datos de 2026 sobre la contratación de juniors y seniors, y qué limitaciones reconocen sus autores? ([09](09-mercado-laboral-2026.md))

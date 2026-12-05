# Ruta de estudio

El playbook tiene más de 570 temas. No hace falta leerlos todos ni en orden. Elige la ruta que encaje con tu punto de partida y tu objetivo.

## ¿Desde dónde empiezas?

| Si eres... | Empieza por | Ruta |
| --- | --- | --- |
| Junior o vienes de un bootcamp | Fundamentos y leer código | [Ruta A](#ruta-a-de-cero-a-tu-primer-trabajo-16-semanas) |
| Mid con 2-5 años que quiere dar el salto | Arquitectura, metodologías y system design | [Ruta B](#ruta-b-de-mid-a-senior-12-semanas) |
| Tienes una entrevista en pocas semanas | Entrevistas y lo que más se pregunta | [Ruta C](#ruta-c-entrevista-en-4-semanas) |
| Acabas de entrar en una empresa grande | Leer código y primeros 90 días | [Ruta D](#ruta-d-acabas-de-entrar-en-una-empresa) |

Cada semana supone unas 8-10 horas. La regla de las rutas: **la mitad del tiempo, teoría; la otra mitad, leer un repositorio real** con lo que acabas de estudiar en la cabeza. La lista de repositorios está en [01-leer-codigo/11-plan-de-practica.md](../01-leer-codigo/11-plan-de-practica.md).

---

## Ruta A: de cero a tu primer trabajo (16 semanas)

| Semanas | Qué | Dónde |
| --- | --- | --- |
| 1-2 | Complejidad, estructuras de datos, algoritmos básicos. Escribe los ejercicios a mano | [02 · 01](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · 02](../02-fundamentos/02-algoritmos-y-patrones.md) |
| 3 | Terminal, Linux y Git; redes y HTTP | [02 · 08](../02-fundamentos/08-terminal-linux-y-git.md), [02 · 06](../02-fundamentos/06-redes.md) |
| 4-5 | Leer código: el método de 90 minutos, herramientas y arqueología con git | [01 · 01-03](../01-leer-codigo/) |
| 6-8 | Backend: el viaje de una petición, HTTP, APIs, autenticación, bases de datos | [03 · 01-04, 08](../03-backend/) |
| 9 | Concurrencia y async; caché y trabajo asíncrono | [02 · 05](../02-fundamentos/05-concurrencia.md), [03 · 07, 09](../03-backend/) |
| 10 | Testing y CI | [09 · 01-02](../09-calidad-operaciones-seguridad/) |
| 11 | Code review y leer código de IA | [01 · 04-05](../01-leer-codigo/) |
| 12 | Trabajar con agentes de IA | [08 · 01-04](../08-ingenieria-con-ia/) |
| 13 | Frontend básico y design systems (aunque vayas a backend) | [07 · 01-02, 08-09](../07-frontend-y-design-systems/) |
| 14 | Principios y patrones de arquitectura | [04 · 01-03](../04-arquitectura/) |
| 15-16 | Preparar entrevistas | [10](../10-carrera-y-entrevistas/) y [Ruta C](#ruta-c-entrevista-en-4-semanas) |

## Ruta B: de mid a senior (12 semanas)

Asume que ya trabajas a diario con código. El salto a senior no es saber más sintaxis: es **decidir, justificar y hacer que otros trabajen mejor**.

| Semanas | Qué | Dónde |
| --- | --- | --- |
| 1 | Qué se espera de un senior y de un staff | [10 · 02](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · 08](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md) |
| 2-3 | Arquitectura: principios, estilos, patrones distribuidos, anti-patrones. Identifica la arquitectura de tres repos | [04](../04-arquitectura/), sobre todo [04 · 08](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md) |
| 4-5 | DDD, TDD, Spec-Driven Development, ODD y prácticas de equipo | [05](../05-metodologias/) |
| 6-7 | System design: framework, datos distribuidos, fiabilidad, problemas clásicos | [06](../06-system-design/) |
| 8 | Observabilidad, SRE, incidentes y depurar en producción | [09 · 06-08](../09-calidad-operaciones-seguridad/) |
| 9 | Seguridad (OWASP, supply chain, seguridad con agentes) | [09 · 09](../09-calidad-operaciones-seguridad/09-seguridad.md), [08 · 05](../08-ingenieria-con-ia/05-seguridad.md) |
| 10 | Ingeniería con IA a fondo: context engineering, flujo, verificación, productos con LLMs | [08](../08-ingenieria-con-ia/) |
| 11 | Design systems y tokens, para poder discutir con frontend y diseño | [07 · 01-06](../07-frontend-y-design-systems/) |
| 12 | Documentar y comunicar: ADRs, C4, design docs | [04 · 06](../04-arquitectura/06-documentar-y-comunicar.md), [05 · 08](../05-metodologias/08-practicas-de-ingenieria.md) |

**Ejercicio de cierre:** escribe un design doc de un sistema que conozcas, con dos alternativas descartadas y por qué, y un ADR por cada decisión importante. Pide a alguien senior que lo revise.

## Ruta C: entrevista en 4 semanas

| Semana | Qué | Dónde |
| --- | --- | --- |
| 1 | Formato del proceso, historias de behavioral (prepara 6-8), cómo comunicar | [10 · 01, 03, 04](../10-carrera-y-entrevistas/) |
| 2 | Rondas de leer código: review contra design doc, Bug Squash, PRs con IA. Haz dos simulacros cronometrados | [01 · 10](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · 04-06](../01-leer-codigo/) |
| 3 | Backend y system design: repasa las autoevaluaciones y practica tres problemas clásicos en voz alta | [03](../03-backend/), [06 · 01, 06](../06-system-design/) |
| 4 | Algoritmos si tu empresa los pide, rondas con IA permitida, negociación | [02 · 03](../02-fundamentos/03-entrevistas-algoritmicas-2026.md), [08 · 08](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md), [10 · 06](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md) |

El plan detallado de 4 y 8 semanas está en [10 · 10](../10-carrera-y-entrevistas/10-plan-de-preparacion.md).

## Ruta D: acabas de entrar en una empresa

1. **Semana 1:** [primeros 90 días](../10-carrera-y-entrevistas/07-primeros-90-dias.md) y el [método para entrar en un repo](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md). Aplícalo al servicio principal de tu equipo.
2. **Semana 2:** [cómo identificar la arquitectura](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md) y [arqueología con git](../01-leer-codigo/03-arqueologia-con-git.md): por qué el sistema es como es.
3. **Semana 3:** [observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md) y [depurar en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md): aprende a mirar los dashboards y los logs de tu equipo antes de tu primera guardia.
4. **Semana 4:** [code review](../01-leer-codigo/04-code-review.md) y [flujo de trabajo con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md), adaptado a las normas del equipo.

## Cómo saber que vas bien

- Al final de cada capítulo, responde la autoevaluación **en voz alta y sin mirar**. Si tardas más de dos minutos en una pregunta, vuelve a ese tema.
- Una vez por semana, abre un PR de un proyecto open source que no conozcas e intenta explicar qué hace y qué riesgo tiene antes de leer los comentarios de los revisores.
- Cuando un agente te entregue código, pregúntate: ¿podría defender este cambio ante el equipo sin decir "lo hizo la IA"? Si no, todavía no lo has leído.

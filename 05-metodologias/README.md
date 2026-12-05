# 05 · Modos de desarrollo y metodologías

Las metodologías son el **cómo decidimos y cómo construimos**. En 2026 un agente de IA puede escribir casi cualquier pieza de código, pero no sabe por sí solo dónde va la frontera entre dos partes del negocio, qué comportamiento hay que comprobar antes de implementar, qué tiene que decir la especificación ni cuándo un proceso se ha convertido en ritual. Este capítulo cubre los modos de desarrollo que guían el código (DDD, TDD, BDD, Spec-Driven, Observability y Eval-Driven, contract-first...), los procesos de equipo (Agile, Scrum, Kanban, XP, Shape Up, Lean, DevOps, DORA, SPACE) y las prácticas del día a día en una empresa grande (ramas, flags, commits, versiones, revisión, design docs, estimación). Para cada uno verás qué es, cómo se trabaja con él, cuándo **no** usarlo y cómo encaja con agentes de IA.

## Índice

| Archivo | Qué cubre |
|---|---|
| [01 · Domain-Driven Design](01-ddd.md) | DDD estratégico (subdominios, lenguaje ubicuo, bounded contexts, context mapping, Event Storming) y táctico (entidades, value objects, agregados, eventos, repositorios, servicios). Cuándo es excesivo. |
| [02 · Test-Driven Development](02-tdd.md) | Red-green-refactor, escuelas de Chicago y Londres, el debate "Is TDD dead?" y TDD con agentes de IA. |
| [03 · Behavior-Driven Development](03-bdd.md) | Given/When/Then, Gherkin y Cucumber, el ejemplo como especificación. |
| [04 · Spec-Driven Development](04-spec-driven-development.md) | SDD en 2025-2026: niveles, GitHub Spec Kit, AWS Kiro, Tessl y OpenSpec, críticas. |
| [05 · "ODD" y Eval-Driven Development](05-odd-y-eval-driven.md) | La ambigüedad de "ODD", Observability-Driven, Outcome-Driven y Eval-Driven para sistemas con LLMs. |
| [06 · Otras "-DD"](06-otras-dd.md) | API-first/contract-first, consumer-driven contracts con Pact, Type-Driven, Data-Driven, Feature-Driven, README-Driven. |
| [07 · Procesos de equipo](07-procesos-de-equipo.md) | Manifiesto Ágil, Scrum, Kanban, XP, pair y mob programming, Shape Up, Lean, DevOps, métricas DORA (informe 2025) y SPACE. |
| [08 · Prácticas de ingeniería](08-practicas-de-ingenieria.md) | Trunk-based vs GitFlow, feature flags, Conventional Commits, SemVer, code review, design docs y RFCs, ADRs, Definition of Done, estimación. |
| [09 · Tabla resumen](09-tabla-resumen.md) | Metodología → problema que resuelve → coste → señal de que la usas mal. |

Relacionado: las decisiones de arquitectura (incluidos los ADRs en detalle) están en [04-arquitectura](../04-arquitectura/).

## Si solo tienes una semana, estudia esto

1. **Día 1. DDD estratégico.** Subdominios, lenguaje ubicuo, bounded contexts y context mapping en [01](01-ddd.md). Lee la *DDD Reference* de Evans en diagonal.
2. **Día 2. DDD táctico y cuándo no usarlo.** Value objects, agregados e invariantes, y el último tema de [01](01-ddd.md).
3. **Día 3. TDD y TDD con agentes.** [02](02-tdd.md) entero, con "Canon TDD" de Kent Beck. Practica: pide a un agente solo los tests de una función, revísalos y luego pide la implementación sin tocarlos.
4. **Día 4. Spec-Driven Development.** [04](04-spec-driven-development.md) y el artículo de Böckeler en martinfowler.com. Prueba Spec Kit en un proyecto pequeño y anota qué te sobró.
5. **Día 5. Evals y observabilidad.** Eval-Driven y Observability-Driven en [05](05-odd-y-eval-driven.md).
6. **Día 6. Cómo se mide un equipo.** Métricas DORA, el informe 2025 y SPACE en [07](07-procesos-de-equipo.md).
7. **Día 7. Prácticas de empresa grande.** Trunk-based, feature flags, code review y design docs en [08](08-practicas-de-ingenieria.md). Repasa la [tabla resumen](09-tabla-resumen.md).

## Autoevaluación

Si puedes responder a estas preguntas sin mirar, dominas el capítulo.

1. ¿Qué diferencia hay entre un subdominio core, uno supporting y uno generic, y qué decisión de inversión te ayuda a tomar esa clasificación?
2. ¿Por qué un bounded context no es lo mismo que un microservicio? Pon un ejemplo de la misma palabra con significados distintos en dos contextos.
3. ¿Cómo decides el tamaño de un agregado? ¿Por qué se referencia a otros agregados solo por id?
4. ¿Cuándo dirías que DDD táctico es excesivo para un proyecto?
5. Explica la diferencia entre la escuela de Chicago y la de Londres en TDD y por qué los tests mockist se rompen al refactorizar.
6. Describe paso a paso cómo usarías TDD para delegar una funcionalidad a un agente de IA. ¿Qué tres señales te dirían que el agente se está desviando?
7. ¿Qué aporta BDD que no aporte TDD? ¿Por qué los escenarios deben ser declarativos?
8. Explica los niveles spec-first, spec-anchored y spec-as-source. ¿En cuál está la mayoría de herramientas a finales de 2026?
9. Describe el flujo de GitHub Spec Kit y el de Kiro. ¿Qué es la notación EARS? Da dos críticas serias a Spec-Driven Development.
10. Alguien te dice "aquí hacemos ODD". ¿Qué preguntas y por qué?
11. ¿Cómo testearías una funcionalidad basada en un LLM? Diferencia evals de capacidad y de regresión, y pass@k de pass^k.
12. Nombra las cinco métricas DORA actuales y resume la conclusión principal del informe DORA 2025 sobre la IA.
13. Tu empresa quiere medir a cada ingeniero por PRs al mes, ahora que todos usan agentes. Argumenta en contra con SPACE y DORA y propone una alternativa.
14. ¿Qué incluirías en un design doc y qué dos cosas necesita un proceso de RFC para no eternizarse?
15. ¿Qué cambia en la cultura de code review cuando gran parte del código lo escribe un agente?

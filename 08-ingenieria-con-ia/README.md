# 08 · Ingeniería de software con agentes de IA

En 2026 la mayoría de quienes programan usan IA a diario, y para muchos el modo principal ya es un agente que lee el repositorio, ejecuta comandos y abre *pull requests*. Este capítulo no enseña trucos de prompts. Explica lo que tienes que entender para **dirigir** a esos agentes (darles el contexto y el plan correctos), **leer y verificar** lo que producen (incluidas sus trampas), **mantenerlos seguros** y **responder** por el resultado. También cubre qué dice la evidencia sobre productividad, cómo se construyen productos con LLM, cómo están cambiando las entrevistas y cuándo es mejor no usar IA. Las herramientas cambian cada pocos meses; los criterios de este capítulo están pensados para durar más que ellas. Datos y enlaces revisados en diciembre de 2026.

## Índice

| Archivo | Temas |
|---|---|
| [01-niveles-y-herramientas.md](01-niveles-y-herramientas.md) | Niveles de uso (autocompletado → agentes en la nube), qué cambia en el rol, panorama de herramientas |
| [02-context-engineering.md](02-context-engineering.md) | Contexto frente a prompt, `AGENTS.md`/`CLAUDE.md`, skills, MCP, subagentes y ventana de contexto |
| [03-flujo-de-trabajo.md](03-flujo-de-trabajo.md) | Explorar → planificar → implementar → verificar, spec-driven development, tests como contrato, tareas pequeñas, worktrees y paralelo |
| [04-verificar-trabajo-ia.md](04-verificar-trabajo-ia.md) | Revisión de código generado, CI como red de seguridad, señales de trampa, evals |
| [05-seguridad.md](05-seguridad.md) | Prompt injection, *lethal trifecta* y exfiltración, permisos y sandboxes, slopsquatting, código vulnerable, OWASP LLM Top 10 2026 y Top 10 agéntico |
| [06-evidencia-productividad.md](06-evidencia-productividad.md) | METR 2025 y 2026, horizonte temporal de tareas, DORA 2025, Stack Overflow 2025 y 2026 |
| [07-productos-con-llms.md](07-productos-con-llms.md) | API, tool use, structured outputs, RAG y embeddings, patrones de agentes, evals y guardrails, observabilidad, coste y latencia |
| [08-entrevistas-y-carrera.md](08-entrevistas-y-carrera.md) | Entrevistas con IA permitida, qué se evalúa, políticas de uso, habilidades que suben y bajan, riesgos para juniors, cuándo no usar IA |

Capítulos relacionados: [01-leer-codigo](../01-leer-codigo/) (cómo revisar el código que produce el agente) y [05-metodologias](../05-metodologias/) (especificación y metodologías de trabajo).

## Si solo tienes una semana, estudia esto

1. **Día 1:** [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) y [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents). Lee [02-context-engineering.md](02-context-engineering.md).
2. **Día 2:** escribe un `AGENTS.md` para un repositorio tuyo y haz una tarea real con el flujo explorar → planificar → implementar → verificar ([03-flujo-de-trabajo.md](03-flujo-de-trabajo.md)).
3. **Día 3:** revisa el diff de esa tarea buscando las señales de trampa de [04-verificar-trabajo-ia.md](04-verificar-trabajo-ia.md).
4. **Día 4:** [The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) y el [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/). Configura permisos o sandbox en tu herramienta ([05-seguridad.md](05-seguridad.md)).
5. **Día 5:** [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) y construye una llamada con tool use y structured output ([07-productos-con-llms.md](07-productos-con-llms.md)).
6. **Día 6:** el estudio de [METR de 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) y su [actualización de 2026](https://metr.org/blog/2026-02-24-uplift-update/) ([06-evidencia-productividad.md](06-evidencia-productividad.md)).
7. **Día 7:** [08-entrevistas-y-carrera.md](08-entrevistas-y-carrera.md) y practica un problema abierto con IA en voz alta, como si fuera una entrevista.

## Autoevaluación

Si puedes responder a estas preguntas con tus palabras y un ejemplo, dominas el capítulo.

1. ¿Qué cambia en el riesgo y en la verificación al pasar de usar un chat a usar un agente que ejecuta comandos? ¿Y al pasar a varios agentes en la nube?
2. ¿Por qué se dice que el contexto importa más que el prompt? Pon un ejemplo de fallo de un agente que se arregla con contexto y no con mejor redacción.
3. ¿Qué pondrías en el `AGENTS.md` de tu proyecto actual, qué moverías a una *skill* y qué harías cumplir con un *hook* o con la CI?
4. ¿Qué es MCP, qué problema resuelve y qué riesgos introduce cada servidor que conectas?
5. Describe el flujo explorar → planificar → implementar → verificar y explica en qué fase es más barato corregir un malentendido.
6. ¿Por qué los tests son un buen contrato para un agente y cómo puede un agente cumplir ese contrato sin resolver el problema?
7. Enumera cinco señales en un diff de que un agente ha "hecho trampa".
8. Explica la *lethal trifecta* y aplícala a un agente que lee issues públicos y tiene acceso a un repositorio privado.
9. ¿Qué es el slopsquatting y qué controles pondrías en un equipo que trabaja con agentes?
10. Nombra los tres primeros riesgos del OWASP Top 10 for LLM Applications 2026 y explica cómo mitigarías *Excessive Agency*.
11. ¿Qué encontró el estudio de METR de 2025, por qué su seguimiento de 2026 no da una cifra fiable y qué lección sobre percepción y medida sacas de ambos?
12. ¿Qué significa que DORA describa la IA como un "amplificador"? ¿Qué invertirías antes de comprar más licencias?
13. Diseña un asistente de soporte con LLM: ¿workflow o agente?, ¿cómo lo evalúas?, ¿qué observas en producción para controlar coste y calidad?
14. ¿Qué evalúan las entrevistas con IA permitida y cómo demostrarías verificación y criterio durante una?
15. Da tres situaciones en las que decidirías no usar IA y justifica cada una.

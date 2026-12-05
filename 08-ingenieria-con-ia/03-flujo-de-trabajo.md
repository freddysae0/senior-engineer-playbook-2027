# 03 · Flujo de trabajo serio con agentes

La diferencia entre "el agente me hizo perder la tarde" y "el agente me ahorró dos días" casi nunca está en el modelo. Está en cómo se planteó la tarea: si se entendió antes de tocar nada, si había un plan revisable, si el agente tenía forma de comprobar su trabajo y si el resultado era lo bastante pequeño para revisarlo.

---

### Explorar → planificar → implementar → verificar `Junior`

**Qué es.** Un bucle de cuatro fases que separa entender de hacer:

1. **Explorar.** El agente lee el código relevante y te explica cómo funciona hoy, sin editar nada.
2. **Planificar.** Propone un plan (archivos a tocar, enfoque, riesgos, cómo se va a comprobar). Tú lo corriges. Muchas herramientas tienen un modo plan que impide editar hasta que lo apruebas.
3. **Implementar.** Ejecuta el plan aprobado, en pasos pequeños.
4. **Verificar.** Corre tests, linters y la comprobación acordada; tú revisas el diff y pruebas el comportamiento.

**Por qué importa.** Saltar directo a "implementa X" funciona en tareas triviales. En el resto, el agente resuelve el problema que *cree* que tienes, y descubres el malentendido después de 600 líneas. Corregir un plan cuesta un minuto; corregir una implementación, una hora. El plan es también el mejor momento para aportar lo que el agente no puede ver (restricciones de negocio, decisiones previas del equipo).

**Lo que te preguntan.**
- *"Describe cómo abordarías esta feature con un agente."* Explicar las cuatro fases, qué revisarías en el plan y cuál sería la señal objetiva de "terminado".

**Dónde estudiarlo.**
- [Claude Code: common workflows](https://code.claude.com/docs/en/common-workflows) (gratis): recetas para explorar código, el modo plan y delegar investigación.
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) (gratis): "Brainstorm with Claude first" y "Give Claude a check to run".

---

### Spec-driven development con agentes `Mid`

**Qué es.** Escribir una especificación (requisitos, diseño, lista de tareas) **antes** de generar código, y usarla como fuente de verdad compartida entre tú y el agente. Hay grados: la spec se escribe primero y luego se olvida (*spec-first*), se mantiene junto al código (*spec-anchored*) o es el artefacto principal del que se regenera el código (*spec-as-source*). Herramientas como Kiro (AWS) o Spec Kit (GitHub) estructuran ese flujo.

**Por qué importa.** Con agentes, la spec deja de ser burocracia: es el contexto que más reduce malentendidos y la base para revisar ("¿cumple la spec?"). El riesgo es el contrario: specs larguísimas que nadie lee y que el agente sigue al pie de la letra aunque estén mal. Usa el grado de formalidad que pida la tarea. La metodología general está en [05-metodologias](../05-metodologias/).

**Cómo reconocerlo en el código.** Carpetas `specs/`, `.kiro/` o similares con archivos de requisitos, diseño y tareas enlazados desde los PR.

**Lo que te preguntan.**
- *"¿Merece la pena escribir una spec si el agente programa tan rápido?"* Precisamente por eso: el coste de implementar baja y el de implementar lo incorrecto sigue igual. La spec mueve el esfuerzo a la parte que el agente no puede hacer por ti.

**Dónde estudiarlo.**
- [Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl, Birgitta Böckeler](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) (gratis): análisis crítico de qué significa SDD y de tres herramientas.
- [GitHub Spec Kit](https://github.com/github/spec-kit) (gratis): el toolkit de código abierto de GitHub.

---

### Tests como contrato `Mid`

**Qué es.** Usar los tests (y otras comprobaciones automáticas: tipos, linters, builds) como la definición objetiva de "terminado" que el agente puede ejecutar por sí mismo. Una variante eficaz es TDD con agente: le pides primero los tests a partir de la spec, los revisas tú, confirmas que fallan y solo entonces le pides la implementación sin tocar los tests.

**Por qué importa.** Sin una comprobación ejecutable, el agente declara la tarea terminada cuando *parece* terminada. Con ella, itera hasta que pasa. Pero el contrato solo vale si es bueno: un agente puede satisfacer tests débiles con una implementación incorrecta, o tocar los tests para que pasen (ver [04-verificar-trabajo-ia.md](04-verificar-trabajo-ia.md)). Por eso los tests que definen el contrato los revisas tú, y se protegen (por ejemplo, prohibiendo editarlos en esa tarea o revisando su diff aparte).

**Lo que te preguntan.**
- *"¿Dejarías que el agente escriba los tests y el código de la misma feature?"* Sí, pero no en el mismo paso sin revisión: si escribe ambos, puede codificar el mismo malentendido en los dos. Reviso los tests primero, como especificación.

**Dónde estudiarlo.**
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) (gratis): "Give Claude a check to run" y cómo forzar la comprobación con un *hook*.
- [Vibe engineering, Simon Willison](https://simonwillison.net/2025/Oct/7/vibe-engineering/) (gratis): por qué una buena suite de tests es lo que más multiplica a un agente.

---

### Tareas pequeñas y revisables `Junior`

**Qué es.** Partir el trabajo en cambios que una persona pueda revisar con atención de una sentada: un objetivo por tarea, un PR por objetivo, diff acotado.

**Por qué importa.** El agente puede escribir 2.000 líneas en minutos; tú no puedes revisarlas en minutos. Si el tamaño del PR supera tu capacidad de revisión, la revisión se vuelve un trámite y aprobarás errores. Las tareas pequeñas también se revierten fácil y dan al agente un objetivo claro. Si un agente devuelve un cambio enorme, lo correcto suele ser pedir que lo parta, no revisarlo en diagonal.

**Cómo reconocerlo en el código.** Historial con commits atómicos y PR con una sola intención. Señal de alarma: PR de agente que "de paso" reformatea, renombra y actualiza dependencias además de lo pedido.

**Lo que te preguntan.**
- *"Un agente te entrega un PR de 3.000 líneas que pasa CI. ¿Qué haces?"* No lo apruebo por pasar CI. Pido dividirlo por intención, empiezo por los cambios de interfaces y datos, y exijo que cada parte tenga su comprobación.

**Dónde estudiarlo.**
- [Here's how I use LLMs to help me write code, Simon Willison](https://simonwillison.net/2025/Mar/11/using-llms-for-code/) (gratis): trabajo iterativo y en pasos pequeños con el modelo.

---

### Worktrees y agentes en paralelo `Senior`

**Qué es.** Ejecutar varios agentes a la vez sin que se pisen. Localmente se usa `git worktree`: varias copias de trabajo del mismo repositorio, cada una en su rama. En la nube, cada agente recibe su máquina o contenedor (Cursor Cloud Agents, Copilot coding agent, Codex cloud, Claude Code en la web) y entrega un PR.

**Por qué importa.** El paralelismo convierte tu día en el de un *tech lead* de agentes: lanzar, revisar, devolver con comentarios, integrar. Funciona bien con tareas independientes y bien especificadas (migraciones mecánicas, tests de módulos distintos, bugs aislados). Funciona mal cuando las tareas tocan los mismos archivos (conflictos) o cuando tu capacidad de revisión es el límite: cinco agentes que producen cinco PR que no puedes revisar no son productividad, son deuda. El estudio de METR de 2026 menciona justamente que medir el tiempo se complica cuando el desarrollador hace otra cosa mientras los agentes trabajan.

**Lo que te preguntan.**
- *"¿Cuántos agentes en paralelo usas y cómo decides qué tareas lanzar?"* Los que puedo revisar con calidad. Lanzo en paralelo tareas sin dependencias entre sí y con verificación automática fuerte; lo ambiguo lo hago en primer plano.

**Dónde estudiarlo.**
- [git worktree (documentación oficial de Git)](https://git-scm.com/docs/git-worktree) (gratis): el mecanismo base.
- [Claude Code: common workflows, sesiones paralelas con worktrees](https://code.claude.com/docs/en/common-workflows) (gratis): cómo lanzar sesiones aisladas.
- [Cursor: Cloud Agents](https://cursor.com/docs/cloud-agent) (gratis): agentes en VM propias que abren PR.

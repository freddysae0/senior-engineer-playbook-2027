# 01 · Aprender a leer código

Este es el capítulo central del playbook. A finales de 2026, un agente de IA escribe en minutos lo que antes llevaba días, así que el cuello de botella ya no es teclear código sino entenderlo: saber qué hace un repo que nunca has visto, por qué cada pieza está ahí, si el PR que te entrega el agente hace lo que dice, y qué se va a romper cuando lo despliegues. Leer código es una habilidad que se entrena con método y herramientas, igual que escribirlo. Aquí tienes el método para entrar en un repo desconocido, las herramientas (LSP, ripgrep, ast-grep, debugger, git), cómo revisar código humano y generado por IA, cómo leer tipos, otros lenguajes y archivos de infraestructura, el vocabulario para describir lo que ves, las entrevistas que evalúan todo esto y un plan para practicarlo.

## Índice

| Archivo | Qué cubre |
|---|---|
| [01-entrar-en-un-repo-desconocido.md](01-entrar-en-un-repo-desconocido.md) | El método de 90 minutos: orientación, entrypoints, modelo de datos, seguir una petición, tests como especificación, mapa de dependencias, preguntas y uso de la IA para leer |
| [02-herramientas-de-lectura.md](02-herramientas-de-lectura.md) | LSP (definición, referencias, jerarquía de llamadas), ripgrep, ast-grep y Semgrep, debugger, logs y trazas, stack traces |
| [03-arqueologia-con-git.md](03-arqueologia-con-git.md) | `git blame -w -C`, `git log -S/-G/-L`, `git bisect`, del commit al PR, hotspots |
| [04-code-review.md](04-code-review.md) | Estándar de revisión, orden de lectura, checklist de corrección, tests vacíos, diseño, Conventional Comments, PRs grandes, revisores de IA |
| [05-leer-codigo-generado-por-ia.md](05-leer-codigo-generado-por-ia.md) | APIs alucinadas, slopsquatting, tests tautológicos, errores silenciados, sobreingeniería, cambios fuera del alcance, verificar lo que dice el agente |
| [06-leer-tipos-typescript.md](06-leer-tipos-typescript.md) | Uniones, narrowing, uniones discriminadas y `never`, `as` vs `satisfies` vs type guards, `any` y `!`, validación en el borde con zod, `tsconfig` y TypeScript 7 |
| [07-leer-lenguajes-que-no-dominas.md](07-leer-lenguajes-que-no-dominas.md) | Los patrones comunes, chuleta TS/Python/Go/Java-Kotlin/SQL, trampas por lenguaje, aprender a leer un lenguaje en un fin de semana |
| [08-leer-lo-que-no-es-codigo-de-aplicacion.md](08-leer-lo-que-no-es-codigo-de-aplicacion.md) | SQL y EXPLAIN, migraciones, Dockerfile, YAML de CI, Terraform, Nginx, regex |
| [09-code-smells-y-refactoring.md](09-code-smells-y-refactoring.md) | Smells y refactorings de Fowler como vocabulario, código legacy, cuándo no tocar |
| [10-entrevistas-de-lectura-de-codigo.md](10-entrevistas-de-lectura-de-codigo.md) | Review contra design doc, PRs con IA, Bug Squash, reverse review, rondas con IA, cómo practicarlas |
| [11-plan-de-practica.md](11-plan-de-practica.md) | Repos por tamaño, plan de 8 semanas, libros |
| [12-autoevaluacion.md](12-autoevaluacion.md) | 15 preguntas para comprobar que dominas el capítulo |

## Si solo tienes una semana, estudia esto

1. **Día 1:** [01](01-entrar-en-un-repo-desconocido.md) completo y aplica el método de 90 minutos a un repo pequeño de la [lista de práctica](11-plan-de-practica.md).
2. **Día 2:** de [02](02-herramientas-de-lectura.md), LSP, ripgrep y stack traces; de [03](03-arqueologia-con-git.md), `blame -w -C` y `log -S`. Practícalos en el mismo repo.
3. **Día 3:** [04](04-code-review.md): orden de lectura, checklist de corrección y Conventional Comments. Revisa tres PRs fusionados de un proyecto open source y compara con los comentarios reales.
4. **Día 4:** [05](05-leer-codigo-generado-por-ia.md) entero. Pide a un agente un cambio pequeño y revísalo con la tabla de señales rápidas.
5. **Día 5:** de [06](06-leer-tipos-typescript.md), `as` vs `satisfies` vs type guards y validación en el borde; de [08](08-leer-lo-que-no-es-codigo-de-aplicacion.md), migraciones y CI.
6. **Día 6:** [10](10-entrevistas-de-lectura-de-codigo.md) y un simulacro de Bug Squash de 45 minutos en voz alta.
7. **Día 7:** responde la [autoevaluación](12-autoevaluacion.md) y repasa lo que fallaste.

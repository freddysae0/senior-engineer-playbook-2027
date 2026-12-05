# 12 · Autoevaluación

Responde sin mirar el resto del capítulo. Si una respuesta te cuesta más de dos minutos, vuelve al archivo indicado entre paréntesis.

1. Te dan acceso a un repo desconocido y una hora. Describe, en orden, qué haces y qué esperas tener al final. ([01](01-entrar-en-un-repo-desconocido.md))
2. ¿Por qué conviene leer el modelo de datos antes que la lógica? Da dos señales del esquema que te harían sospechar de un problema. ([01](01-entrar-en-un-repo-desconocido.md))
3. ¿Qué preguntas responde *find references* que `rg` no responde bien, y al revés? Pon un ejemplo de cada una. ([02](02-herramientas-de-lectura.md))
4. Escribe un patrón de ast-grep que encuentre `catch` vacíos en TypeScript y explica por qué una regex no basta. ([02](02-herramientas-de-lectura.md))
5. Te pegan un stack trace de Python y otro de Java. ¿Dónde está el marco más reciente en cada uno y cómo localizas la causa raíz en una cadena de excepciones? ([02](02-herramientas-de-lectura.md))
6. Una validación que existía ya no está en el código. ¿Con qué comando encuentras el commit que la quitó, y cómo llegas desde ahí al porqué? ([03](03-arqueologia-con-git.md))
7. ¿Qué hacen `-w` y `-C` en `git blame`, y para qué sirve `.git-blame-ignore-revs`? ([03](03-arqueologia-con-git.md))
8. Te llega un PR de 1.500 líneas, generado con un agente, que mezcla refactor y funcionalidad. ¿Qué haces y en qué orden lo lees? ([04](04-code-review.md))
9. Redacta con Conventional Comments un comentario bloqueante sobre un cobro que puede quedar hecho sin pedido, y uno no bloqueante sobre un nombre. ([04](04-code-review.md))
10. Da cuatro señales de que unos tests no prueban nada y una técnica para demostrarlo. ([04](04-code-review.md), [05](05-leer-codigo-generado-por-ia.md))
11. ¿Qué es el *slopsquatting*, por qué funciona y qué controles pondrías en un equipo que usa agentes? ([05](05-leer-codigo-generado-por-ia.md))
12. Un agente dice "he arreglado el bug, añadido tests y verificado que todo pasa". Enumera los pasos con los que compruebas cada afirmación. ([05](05-leer-codigo-generado-por-ia.md))
13. Explica la diferencia entre `as`, `satisfies` y un type guard, y por qué `await res.json() as User` es un hallazgo de revisión. ¿Cómo lo arreglarías? ([06](06-leer-tipos-typescript.md))
14. Una migración añade un índice y renombra una columna en una tabla de 100 millones de filas. ¿Qué riesgos ves y cómo la reescribirías? ([08](08-leer-lo-que-no-es-codigo-de-aplicacion.md))
15. En una entrevista tipo Bug Squash llevas 20 minutos y tu primera hipótesis ha fallado. ¿Qué dices en voz alta y qué haces a continuación? ([10](10-entrevistas-de-lectura-de-codigo.md))

**Cómo saber si dominas el capítulo:** puedes responder las 15 con ejemplos concretos de código que hayas leído tú, no solo con la teoría. Si te faltan ejemplos, vuelve al [plan de práctica](11-plan-de-practica.md).

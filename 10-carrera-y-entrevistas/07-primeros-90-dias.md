# 07 · Los primeros 90 días en una empresa grande

Llegar a una empresa grande como senior tiene una trampa: te contratan por tu experiencia, pero durante semanas sabes menos que el último junior del equipo sobre los sistemas, las personas y la historia de cada decisión. Los primeros 90 días sirven para **ganarte el contexto** y la confianza que te permitirán decidir después. Con agentes de IA puedes leer código mucho más rápido; lo que no puedes delegar es entender el negocio y a las personas.

Plan orientativo:

| Periodo | Objetivo | Entregable |
| --- | --- | --- |
| Días 1-30 | Aprender: negocio, sistemas, personas | Un mapa propio del sistema y de las personas; primeros PRs pequeños; una lista de preguntas abiertas |
| Días 31-60 | Contribuir: trabajo real con ayuda decreciente | Una funcionalidad o mejora de tamaño medio entregada; primera guardia acompañada; primeras revisiones de código con criterio |
| Días 61-90 | Liderar algo pequeño | Un proyecto propio o una propuesta escrita (design doc o RFC) sobre un problema que has detectado; acuerdo con tu manager sobre expectativas a 6 meses |

---

### Entender el negocio `Mid`

**Qué es.** Saber cómo gana dinero la empresa, quiénes son los clientes, qué métricas miran la dirección y tu área, y qué papel juega tu equipo en eso.

**Por qué importa.** Sin este contexto no puedes priorizar ni decir que no con argumentos, y tus propuestas técnicas sonarán desconectadas. Un senior que explica una migración en términos de "reduce el abandono en el checkout" consigue recursos; uno que la explica como "el código está feo", no.

**Lo que te preguntan.**
- Tu manager, en la revisión de los 90 días: "¿Qué crees que debería hacer el equipo distinto?" Ten una respuesta que conecte técnica y negocio.

**Dónde estudiarlo.**
- [The First 90 Days (Michael Watkins)](https://www.imd.org/research-knowledge/leadership/books/first-90-days/) (de pago): el libro de referencia sobre transiciones de puesto; está pensado para managers, pero su marco (diagnosticar la situación, conseguir victorias tempranas, alinear expectativas) sirve para cualquier senior.

---

### Leer el código y los sistemas `Mid`

**Qué es.** Construir un mapa mental de los servicios de tu equipo y de sus dependencias: qué hace cada uno, cómo se despliega, dónde están los datos, cómo se observa (logs, métricas, alertas) y qué partes son frágiles.

**Por qué importa.** En una empresa grande no puedes entenderlo todo; tienes que saber qué ignorar. Es la aplicación directa del capítulo [01 Leer código](../01-leer-codigo/). Los agentes de IA ayudan mucho aquí (resumir un repositorio, rastrear dónde se usa una función, explicar un módulo), pero comprueba lo que te dicen: un resumen plausible y erróneo es peor que ninguno.

**Cómo hacerlo.**
- Sigue una petición real de principio a fin: desde la interfaz o la API hasta la base de datos y vuelta.
- Lee los últimos postmortems de incidentes del equipo: te dicen qué se rompe y por qué.
- Lee los design docs y ADRs existentes: te dicen por qué el sistema es como es.
- Lee el runbook de guardia y los paneles de métricas.
- Dibuja el diagrama tú mismo y pide a alguien del equipo que lo corrija.

**Lo que te preguntan.**
- "¿Ya entiendes cómo funciona X?" Responde con tu diagrama y tus dudas concretas, no con un "más o menos".

**Dónde estudiarlo.**
- [The Missing README](https://nostarch.com/missing-readme) (de pago, No Starch Press): guía para ingenieros que empiezan en una empresa, con capítulos sobre código heredado, operaciones y trabajo con el manager.
- Capítulo [01 Leer código](../01-leer-codigo/) de este playbook.

---

### Mapear a las personas `Senior`

**Qué es.** Saber quién decide qué, quién sabe qué y quién depende de tu equipo. Incluye tu manager, tu equipo, los equipos vecinos, producto, diseño, los ingenieros senior y staff del área y los "historiadores" que llevan años y saben por qué todo es como es.

**Por qué importa.** En una empresa grande, casi nada importante se hace sin otros equipos. Si no sabes a quién preguntar o a quién convencer, tus propuestas se atascan. Las relaciones se construyen antes de necesitarlas.

**Cómo hacerlo.**
- Pide a tu manager una lista de 10-15 personas con las que hablar y agenda 30 minutos con cada una en el primer mes.
- En cada conversación: ¿qué hace tu equipo?, ¿cómo trabajáis con el mío?, ¿qué os gustaría que hiciéramos distinto?, ¿con quién más debería hablar?
- Apunta lo que oyes: los problemas que se repiten en varias conversaciones son buenas oportunidades para tu primer proyecto.

**Lo que te preguntan.**
- "¿Con quién has hablado?" Tu manager querrá saberlo: demuestra iniciativa.

**Dónde estudiarlo.**
- [StaffEng: trabaja en lo que importa](https://staffeng.com/guides/work-on-what-matters/) (gratis): cómo detectar el trabajo de mayor impacto una vez tienes contexto.

---

### Primeras contribuciones `Mid`

**Qué es.** Los primeros cambios que mandas a producción: pequeños, útiles y con poco riesgo. Arreglar un bug, mejorar un test, actualizar documentación que encontraste desactualizada al hacer tu onboarding.

**Por qué importa.** Te obligan a recorrer todo el ciclo (entorno local, CI, revisión, despliegue, monitorización) y te dan credibilidad pronto. Un primer PR enorme es un error típico: tarda en revisarse, genera fricción y si rompe algo, la primera impresión queda marcada.

**Lo que te preguntan.**
- "¿Qué fricciones encontraste en el onboarding?" Responde con una lista concreta y, mejor aún, con un PR que arregle una.

**Dónde estudiarlo.**
- [Google Engineering Practices: escribir buenas descripciones de cambios](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) (gratis): tus primeros PRs son tu carta de presentación.

---

### Preguntas que hacer `Mid`

**Qué es.** Las preguntas que te dan más contexto en menos tiempo durante las primeras semanas.

- A tu manager: ¿cómo será un buen trabajo a los 3, 6 y 12 meses? ¿Cómo prefieres recibir información (escrito, en la 1:1)? ¿Qué no debería tocar todavía? ¿Cuáles son las prioridades del equipo este trimestre y por qué?
- Al equipo: ¿qué parte del sistema da más miedo? ¿Cuál fue el último incidente grave? ¿Qué decisión técnica cambiaríais? ¿Qué se espera en una revisión de código?
- A producto: ¿qué métricas mira el equipo? ¿Qué quejas de clientes se repiten?
- A equipos vecinos: ¿qué os cuesta de trabajar con nosotros?

**Por qué importa.** Durante el primer mes, preguntar "obviedades" está bien visto; a los seis meses, no tanto. Aprovecha la ventana.

**Lo que te preguntan.**
- "¿Tienes todo lo que necesitas?" Responde con algo concreto que te falte.

**Dónde estudiarlo.**
- [reverse-interview](https://github.com/viraptor/reverse-interview) (gratis): muchas de sus preguntas sirven igual en las primeras semanas.

---

### Errores típicos `Senior`

**Qué es.** Lo que más daña la reputación de un senior recién llegado.

- **"En mi anterior empresa lo hacíamos mejor."** Aunque sea verdad, entiende primero por qué aquí se hace así.
- **Proponer rehacer algo grande antes de entenderlo.** Ese sistema "mal hecho" suele tener razones (restricciones, incidentes pasados, requisitos legales) que nadie te ha contado aún.
- **Aislarte para demostrar que vales.** En una empresa grande, el valor de un senior pasa por otros.
- **Aceptar todo.** Llenarte de compromisos el primer mes para caer bien y luego no cumplir.
- **No alinear expectativas con tu manager.** Llegar a la revisión de los seis meses sin saber qué esperaban de ti.
- **Delegar en la IA lo que deberías entender tú.** Si un agente te escribe el cambio en un sistema que no conoces, no sabrás qué romperá.

**Por qué importa.** La primera impresión en una empresa grande dura mucho, y la confianza es lo que te permitirá decidir después.

**Lo que te preguntan.**
- En tu primera revisión: "¿Qué harías distinto en tus primeros meses?" Ten una respuesta sincera.

**Dónde estudiarlo.**
- [The Missing README](https://nostarch.com/missing-readme) (de pago): incluye cómo gestionar la relación con tu manager y qué evitar al empezar.

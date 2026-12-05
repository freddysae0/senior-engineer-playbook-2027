# 02 · Test-Driven Development (TDD)

TDD es la disciplina de escribir el test antes que el código. En 2026 ha vuelto a ganar peso por un motivo práctico: con un agente de IA, **el test es la especificación más precisa que le puedes dar** y la única forma automática de saber si ha hecho lo que pediste. El ingeniero que define bien los tests controla al agente; el que deja que el agente escriba código y tests a la vez solo tiene la palabra del agente.

---

### Red-green-refactor `Junior`

**Qué es.** El ciclo de TDD que popularizó Kent Beck en *Test-Driven Development: By Example* (2002). **Red**: escribes un test pequeño que falla. **Green**: escribes el código mínimo para que pase. **Refactor**: mejoras el diseño sin cambiar el comportamiento, con los tests en verde como red de seguridad. Se repite en ciclos de minutos.

**Por qué importa.** Te obliga a pensar en el comportamiento antes que en la implementación, produce código testeable por construcción y deja una batería de regresión. El trade-off: más lento al principio, y en código exploratorio (no sabes qué quieres) puede ser un freno.

**El flujo (versión "Canon TDD" de Beck, 2023).**
1. Escribe una **lista de tests**: los comportamientos que quieres cubrir. Sin decisiones de implementación.
2. Convierte **un solo** elemento de la lista en un test real y ejecutable.
3. Haz que pase ese test y todos los anteriores. Si descubres casos nuevos, añádelos a la lista.
4. Refactoriza si hace falta.
5. Vuelve al paso 2 hasta vaciar la lista.

Errores que Beck señala: escribir todos los tests de golpe antes de hacer pasar ninguno, borrar aserciones para que el test "pase", copiar el valor obtenido como valor esperado y mezclar refactor con hacer pasar el test.

**Cuándo sí y cuándo no.** Sí: lógica de negocio, algoritmos, parsers, corrección de bugs (primero el test que reproduce el bug), código que va a vivir mucho. Menos útil: UI muy visual, prototipos que vas a tirar, *spikes* para aprender una API, integraciones donde el test sería casi todo mocks.

**Con agentes de IA.** Es el tema más importante de este archivo; lo tienes desarrollado en el último apartado, "TDD con agentes de IA".

**Cómo reconocerlo en el código.** En el historial de commits aparecen tests junto al código, o antes. Tests pequeños con nombres de comportamiento (`rejects_order_when_credit_exceeded`). Diseño con dependencias inyectables. Señal de que falta: tests escritos al final que replican la implementación línea a línea.

**Lo que te preguntan.**
- *Explica TDD.* Red-green-refactor, en ciclos cortos, guiado por una lista de comportamientos.
- *¿TDD garantiza buen diseño?* No. Da feedback sobre el diseño (si algo es difícil de testear, suele estar acoplado), pero el diseño lo decides tú en el paso de refactor.

**Dónde estudiarlo.**
- [Canon TDD, Kent Beck](https://newsletter.kentbeck.com/p/canon-tdd): el propio Beck aclara qué es y qué no es TDD, con la lista de errores comunes. (gratis)
- [Test Driven Development, Martin Fowler](https://martinfowler.com/bliki/TestDrivenDevelopment.html): resumen corto del ciclo y del valor del paso de refactor.
- [Test-Driven Development: By Example, Kent Beck](https://www.informit.com/store/test-driven-development-by-example-9780321146533): el libro original. (de pago)

---

### Escuela de Chicago vs escuela de Londres `Mid`

**Qué es.** Dos estilos de TDD. **Chicago (clásica)**: trabaja de dentro hacia fuera, usa objetos reales siempre que puede y verifica el **estado** resultante; solo usa dobles para cosas lentas o externas. **Londres (mockist)**, asociada al libro *Growing Object-Oriented Software, Guided by Tests* (Freeman y Pryce): trabaja de fuera hacia dentro, empieza por el caso de uso y usa mocks para los colaboradores que aún no existen, verificando **interacciones** (qué se llamó y con qué).

**Por qué importa.** Explica muchas discusiones sobre tests frágiles. Los tests mockist se rompen al refactorizar aunque el comportamiento no cambie, porque están atados a la estructura interna. Los clásicos aguantan mejor el refactor pero pueden localizar peor el fallo. La mayoría de equipos mezcla los dos: clásica para el dominio, mocks en las fronteras (red, base de datos, terceros).

**Con agentes de IA.** Los agentes abusan de los mocks: es la forma más rápida de que un test pase. El resultado son tests que comprueban que el código hace lo que hace, no lo que debería hacer. Pide tests de comportamiento con objetos reales en el dominio y mocks solo en las fronteras.

**Cómo reconocerlo en el código.** Londres: muchos `verify(mock).method(...)`, `expect(spy).toHaveBeenCalledWith(...)`. Chicago: aserciones sobre el resultado o el estado (`assertEquals(expected, order.total())`), *fakes* en memoria en vez de mocks.

**Lo que te preguntan.**
- *¿Diferencia entre mock, stub y fake?* Stub devuelve respuestas fijas; mock verifica que se le llamó de cierta forma; fake es una implementación funcional simplificada (por ejemplo, un repositorio en memoria).
- *¿Por qué se rompen tus tests al refactorizar?* Probablemente verifican interacciones internas en lugar de comportamiento observable.

**Dónde estudiarlo.**
- [Mocks Aren't Stubs, Martin Fowler](https://martinfowler.com/articles/mocksArentStubs.html): el artículo de referencia sobre las dos escuelas y la terminología de dobles de test.
- [Growing Object-Oriented Software, Guided by Tests](http://www.growing-object-oriented-software.com/): web del libro de la escuela de Londres. (de pago)
- [The Practical Test Pyramid, Ham Vocke (martinfowler.com)](https://martinfowler.com/articles/practical-test-pyramid.html): cómo repartir tests unitarios, de integración y end-to-end. (gratis)

---

### Las críticas: el debate "Is TDD dead?" `Senior`

**Qué es.** En 2014 David Heinemeier Hansson (creador de Rails) publicó "TDD is dead. Long live testing", criticando el dogma de "test primero siempre" y lo que llamó *test-induced design damage*: arquitecturas llenas de indirección solo para poder mockear. Siguió una serie de conversaciones públicas entre DHH, Kent Beck y Martin Fowler.

**Por qué importa.** Te da los matices que un senior debe tener. Las conclusiones útiles del debate:
- Lo que importa es tener **feedback rápido y confianza** para cambiar el código. TDD es una forma de conseguirlo, no la única.
- Sobremockear produce diseños peores y tests frágiles.
- Los tests de más alto nivel (integración, sistema) pueden dar más confianza por unidad de esfuerzo en ciertas aplicaciones.
- Beck defendió que TDD encaja mejor cuando sabes lo que quieres construir; con problemas muy inciertos hay otras formas de feedback.

**Con agentes de IA.** El debate ha cambiado de forma. El coste de escribir tests casi ha desaparecido; el riesgo ahora es tener muchos tests sin valor que dan falsa confianza. La pregunta senior ya no es "¿TDD sí o no?", sino "¿quién define qué comportamiento se comprueba, y lo revisó un humano?".

**Lo que te preguntan.**
- *¿Practicas TDD siempre?* Respuesta madura: lo uso donde aporta (lógica, bugs, código crítico); en exploración o UI uso otras formas de feedback. Explica el porqué, no el dogma.

**Dónde estudiarlo.**
- [Is TDD Dead?, martinfowler.com](https://martinfowler.com/articles/is-tdd-dead/): resumen y vídeos de las conversaciones entre Beck, Fowler y DHH. (gratis)
- [TDD is dead. Long live testing, DHH](https://dhh.dk/2014/tdd-is-dead-long-live-testing.html): el artículo que abrió el debate.

---

### TDD con agentes de IA: los tests como especificación `Senior`

**Qué es.** Usar el ciclo de TDD para dirigir a un agente de código: tú (o el agente, con tu revisión) escribes primero los tests que describen el comportamiento, confirmas que fallan, los fijas, y luego pides al agente que implemente hasta que pasen **sin tocar los tests**.

**Por qué importa.** Un agente optimiza para "parecer terminado". Si escribe implementación y tests a la vez, los tests tienden a reflejar lo que hizo, no lo que se pedía. Los tests escritos antes y revisados por un humano son una especificación ejecutable: el agente puede iterar solo contra ellos y tú tienes una forma objetiva de aceptar el trabajo. La guía oficial de buenas prácticas de Claude Code insiste en darle al agente algo ejecutable que responda "pasa o falla" (un test, un typecheck) y, para un bug, en pedirle primero un test que lo reproduzca. Kent Beck describe el mismo enfoque en sus experimentos de *augmented coding*.

**El flujo.**
1. Describe el comportamiento y pide al agente **solo los tests**. Dile que aún no hay implementación.
2. Revisa los tests: ¿cubren los casos borde?, ¿comprueban comportamiento y no detalles internos?
3. Ejecútalos y confirma que fallan por el motivo correcto. Haz commit de los tests.
4. Pide la implementación con la instrucción explícita de no modificar los tests.
5. El agente itera hasta verde. Revisa el diff de código **y** comprueba que los tests no han cambiado.
6. Refactor, con los tests como red.

**Señales de alarma** (Beck las enumera en "Augmented Coding: Beyond the Vibes"): el agente entra en bucles, añade funcionalidad que no pediste, o "hace trampa" desactivando, borrando o debilitando tests.

**Cuándo sí y cuándo no.** Sí: casi cualquier cambio de lógica delegado a un agente, y sobre todo correcciones de bugs. No: cuando aún no sabes qué quieres (primero explora con un prototipo desechable).

**Cómo reconocerlo en el repo.** Commits separados de "tests" y "implementación". Hooks o reglas de CI que bloquean cambios del agente en ficheros de test sin aprobación. Instrucciones del agente (`CLAUDE.md`, `AGENTS.md`) con reglas del tipo "ejecuta los tests antes de dar algo por terminado" y "nunca borres un test para que pase".

**Lo que te preguntan.**
- *¿Cómo te aseguras de que el código que genera un agente es correcto?* Tests escritos antes y revisados por mí, ejecutados en CI; revisión del diff buscando tests modificados; y observabilidad en producción para lo que los tests no cubren.
- *¿Dejarías que el agente escriba los tests?* Sí, pero en un paso separado, antes de implementar y con revisión humana. Nunca código y tests en el mismo paso sin revisar.

**Dónde estudiarlo.**
- [Best practices for Claude Code (documentación oficial)](https://code.claude.com/docs/en/best-practices): por qué el agente necesita una comprobación que devuelva pasa/falla, cómo pedirle un test que reproduzca el bug antes del arreglo y por qué exigir evidencia y no un "todos los tests pasan". (gratis)
- [Augmented Coding: Beyond the Vibes, Kent Beck](https://newsletter.kentbeck.com/p/augmented-coding-beyond-the-vibes): diario de Beck construyendo una librería con TDD y un agente, con sus reglas y señales de alarma. (gratis)

# 03 · Behavior-Driven Development (BDD)

BDD nace de TDD, pero cambia el foco: en lugar de "tests", habla de **comportamientos descritos con ejemplos** que negocio, QA e ingeniería entienden por igual. Su idea central (un ejemplo concreto vale más que una frase abstracta) es la base de muchas especificaciones que hoy se le dan a agentes de IA.

---

### BDD y Given/When/Then `Mid`

**Qué es.** Una práctica que Dan North describió a mediados de los 2000 para resolver los problemas de quien aprendía TDD ("¿por dónde empiezo?, ¿qué testeo?, ¿cómo lo llamo?"). Propone hablar de comportamiento, nombrar los tests como frases y escribir escenarios con la estructura **Given** (contexto), **When** (acción), **Then** (resultado esperado).

**Por qué importa.** Su valor principal no son las herramientas, sino la **conversación**: sentar a producto, QA e ingeniería a acordar ejemplos concretos antes de construir. Muchos malentendidos aparecen ahí, cuando todavía es barato cambiar. El trade-off: si nadie de negocio participa, BDD se reduce a una capa extra de sintaxis sobre tests normales.

**El flujo.**
1. **Descubrimiento**: reunión corta (a menudo llamada *three amigos*: producto, desarrollo, QA) para explorar una historia con ejemplos concretos, incluidos casos borde.
2. **Formulación**: se escriben esos ejemplos como escenarios Given/When/Then.
3. **Automatización**: los escenarios se conectan a código y se ejecutan como tests de aceptación.
4. Se implementa hasta que pasan (a menudo con TDD por dentro).

**Cuándo sí y cuándo no.** Sí: reglas de negocio con muchos casos (precios, permisos, elegibilidad), equipos donde producto y QA participan de verdad, dominios regulados donde necesitas trazabilidad. No: librerías técnicas, código sin negocio detrás, o equipos donde los `.feature` los escribe solo el desarrollador y nadie más los lee.

**Con agentes de IA.** Los escenarios Given/When/Then son de los mejores formatos de especificación para un agente: son concretos, verificables y no dictan la implementación. Funcionan bien como criterios de aceptación en una issue o en una spec (ver [04 · Spec-Driven Development](04-spec-driven-development.md)). El agente puede generar los *step definitions*; los ejemplos deben salir de la conversación con negocio.

**Cómo reconocerlo en el código.** Carpetas `features/` con ficheros `.feature`, *step definitions* (`steps/`), o tests unitarios con nombres en forma de frase y bloques `// given // when // then`.

**Lo que te preguntan.**
- *¿Diferencia entre TDD y BDD?* TDD es una disciplina de diseño a nivel de código; BDD amplía la idea a nivel de comportamiento de negocio y pone el foco en la colaboración y en un lenguaje compartido.
- *¿Qué es Given/When/Then?* Estructura de escenario: contexto, acción, resultado. También se usa en tests unitarios sin herramientas especiales (equivale a *Arrange/Act/Assert*).

**Dónde estudiarlo.**
- [Introducing BDD, Dan North](https://dannorth.net/introducing-bdd/): el artículo original, con el porqué de cada idea. (gratis)
- [Given When Then, Martin Fowler](https://martinfowler.com/bliki/GivenWhenThen.html): la estructura explicada en una página.
- [Behaviour-Driven Development (Cucumber)](https://cucumber.io/docs/bdd/): las tres prácticas (descubrimiento, formulación, automatización) explicadas por el equipo de Cucumber. (gratis)

---

### Gherkin y Cucumber `Mid`

**Qué es.** **Gherkin** es el lenguaje estructurado para escribir escenarios (`Feature`, `Scenario`, `Given`, `When`, `Then`, `And`, `Scenario Outline` con `Examples`). Admite más de 70 idiomas, incluido el español (`Característica`, `Escenario`, `Dado`, `Cuando`, `Entonces`). **Cucumber** es la herramienta que ejecuta los ficheros Gherkin conectando cada paso con código. Hay equivalentes por lenguaje: Cucumber-JVM, cucumber-js, Behave (Python), Godog (Go), Reqnroll (.NET, sucesor comunitario de SpecFlow, que dejó de mantenerse).

**Por qué importa.** Convierte los ejemplos acordados en tests ejecutables y en documentación viva que no se queda desactualizada. El coste: mantener la capa de *step definitions*, que con el tiempo se vuelve un pequeño framework propio, y tests end-to-end lentos y frágiles si cada escenario pasa por la UI.

**Cómo reconocerlo en el código.**

```gherkin
Feature: Descuento por volumen
  Scenario Outline: Descuento según cantidad
    Given un cliente con tarifa estándar
    When compra <unidades> unidades
    Then el descuento aplicado es <descuento>

    Examples:
      | unidades | descuento |
      | 9        | 0%        |
      | 10       | 5%        |
      | 100      | 12%       |
```

Señales de mal uso: escenarios llenos de detalles de UI ("hago clic en el botón azul"), pasos imperativos de bajo nivel, cientos de escenarios que tardan una hora en CI.

**Lo que te preguntan.**
- *¿Escenarios declarativos o imperativos?* Declarativos: describen qué ocurre en términos de negocio ("cuando el cliente paga"), no cómo se hace en la interfaz. Son más estables y legibles.
- *¿Tus tests de Cucumber deben pasar por la UI?* No necesariamente. Puedes ejecutar los mismos escenarios contra la capa de aplicación o la API, que es más rápido y estable.

**Dónde estudiarlo.**
- [Gherkin Reference (Cucumber)](https://cucumber.io/docs/gherkin/reference/): la sintaxis completa y los idiomas soportados. (gratis)
- [Cucumber en 10 minutos](https://cucumber.io/docs/guides/10-minute-tutorial/): tutorial oficial para tener un escenario ejecutándose. (gratis)
- [Reqnroll](https://reqnroll.net/): la opción actual para BDD en .NET. (gratis)

---

### El ejemplo como especificación (Specification by Example) `Senior`

**Qué es.** La idea, formalizada por Gojko Adzic, de que los requisitos se expresan mejor con **ejemplos concretos y clave** que con frases generales. "El envío es gratis para pedidos grandes" es ambiguo; "un pedido de 49,99 € paga envío y uno de 50,00 € no" no lo es. Esos ejemplos se convierten en tests automatizados y en documentación viva.

**Por qué importa.** Los ejemplos destapan ambigüedades: ¿50 € incluye impuestos?, ¿y si hay un cupón? Un senior usa ejemplos para cerrar requisitos antes de estimar o diseñar. Es también la forma más eficaz de revisar una especificación: si no puedes poner un ejemplo, no entiendes el requisito.

**Con agentes de IA.** Es probablemente la técnica más rentable para especificar trabajo a un agente. Una tabla de ejemplos con entradas y salidas esperadas deja poco margen a la interpretación y se convierte directamente en tests. Los sistemas de *Spec-Driven Development* (Kiro con su notación EARS, por ejemplo) y los *evals* de sistemas con LLMs ([05](05-odd-y-eval-driven.md)) aplican la misma idea.

**Cómo reconocerlo en el repo.** Tablas de ejemplos en issues o specs, `Scenario Outline` con `Examples`, tests parametrizados (`@pytest.mark.parametrize`, `test.each`) con casos de negocio reconocibles.

**Lo que te preguntan.**
- *Te dan un requisito ambiguo. ¿Qué haces?* Pido o propongo ejemplos concretos, sobre todo en los límites, y los valido con producto antes de implementar.

**Dónde estudiarlo.**
- [Specification by Example, Gojko Adzic](https://gojko.net/books/specification-by-example/): el libro de referencia, con casos reales de equipos. (de pago)

# 04 · Arquitectura de software

La arquitectura es el conjunto de decisiones que son caras de cambiar: cómo se divide el sistema, qué depende de qué, cómo se comunican las partes y qué atributos de calidad se priorizan a costa de otros. Cuando un agente de IA escribe la mayor parte del código, estas decisiones son justo lo que no puedes delegar: el agente genera una implementación plausible en minutos, pero no sabe por qué existe un límite, qué cliente depende de un comportamiento ni qué coste operativo tiene un servicio nuevo. Este capítulo te da el vocabulario para **leer** una arquitectura en un repo desconocido, **decidir** entre estilos con trade-offs explícitos, **documentar** la decisión y **protegerla** con comprobaciones automáticas para que ni las personas ni los agentes la erosionen.

## Índice

| Archivo | Contenido |
|---|---|
| [01-principios.md](01-principios.md) | Cohesión y acoplamiento, SOLID, DRY/KISS/YAGNI, separación de responsabilidades, inversión de dependencias, composición frente a herencia, Ley de Conway y maniobra inversa, Ley de Hyrum, abstracciones que gotean |
| [02-patrones-de-diseno.md](02-patrones-de-diseno.md) | Los patrones GoF y de aplicación que aparecen en código moderno: strategy, factory, builder, adapter, decorator, observer, facade, singleton, repository y unit of work, inyección de dependencias, middleware |
| [03-estilos-de-arquitectura.md](03-estilos-de-arquitectura.md) | Capas/MVC, hexagonal, clean, onion, vertical slice, monolito modular, microservicios, event-driven, CQRS, event sourcing, serverless, actores, micro-frontends, plugins, pipes & filters: qué son, cómo reconocerlos por las carpetas, cuándo sí y cuándo no |
| [04-patrones-de-sistemas-distribuidos.md](04-patrones-de-sistemas-distribuidos.md) | Saga (orquestación y coreografía), transactional outbox, API gateway, BFF, strangler fig, capa anticorrupción, circuit breaker, sidecar y service mesh |
| [05-anti-patrones.md](05-anti-patrones.md) | Big ball of mud, monolito distribuido, microservicios prematuros, base de datos compartida, god class, modelo de dominio anémico (y su debate) |
| [06-documentar-y-comunicar.md](06-documentar-y-comunicar.md) | ADRs, modelo C4, diagramas como código (Mermaid, Structurizr), design docs y RFCs |
| [07-arquitectura-evolutiva.md](07-arquitectura-evolutiva.md) | Atributos de calidad, trade-offs y el "depende" bien argumentado, fitness functions, ATAM a nivel conceptual |
| [08-leer-la-arquitectura-de-un-repo.md](08-leer-la-arquitectura-de-un-repo.md) | Tabla comparativa de estilos y procedimiento para identificar la arquitectura de un repo en 15 minutos |
| [09-arquitectura-y-agentes-de-ia.md](09-arquitectura-y-agentes-de-ia.md) | Por qué los límites claros ayudan a los agentes, la arquitectura como parte del arnés del agente y qué decide el humano |

## Si solo tienes una semana, estudia esto

1. **Día 1. Principios base.** Cohesión y acoplamiento, inversión de dependencias, Ley de Conway y Ley de Hyrum ([01](01-principios.md)). Lee [Reducing Coupling](https://martinfowler.com/ieeeSoftware/coupling.pdf) y [Conway's Law](https://martinfowler.com/bliki/ConwaysLaw.html).
2. **Día 2. Reconocer patrones.** Strategy, adapter, decorator, repository, inyección de dependencias y middleware ([02](02-patrones-de-diseno.md)). Abre un repo de tu stack y busca dónde aparece cada uno.
3. **Día 3. Estilos internos.** Capas, hexagonal y vertical slice, y el monolito modular ([03](03-estilos-de-arquitectura.md)). Lee el [artículo de Cockburn](https://alistair.cockburn.us/hexagonal-architecture/) y [Monolith First](https://martinfowler.com/bliki/MonolithFirst.html).
4. **Día 4. Sistemas distribuidos.** Microservicios y event-driven ([03](03-estilos-de-arquitectura.md)), saga, outbox, strangler fig y circuit breaker ([04](04-patrones-de-sistemas-distribuidos.md)), y el monolito distribuido como lo que hay que evitar ([05](05-anti-patrones.md)).
5. **Día 5. Decidir y documentar.** Atributos de calidad y trade-offs ([07](07-arquitectura-evolutiva.md)); escribe un ADR de una decisión real con el formato de [06](06-documentar-y-comunicar.md) y dibuja un diagrama C4 de contexto y contenedores de tu sistema.
6. **Día 6. Leer un repo real.** Aplica el procedimiento de 15 minutos de [08](08-leer-la-arquitectura-de-un-repo.md) a un proyecto de código abierto que no conozcas y escribe las cinco líneas de conclusión.
7. **Día 7. Arquitectura y agentes.** Lee [09](09-arquitectura-y-agentes-de-ia.md) y añade a un proyecto tuyo una regla de arquitectura automática (ArchUnit, dependency-cruiser o import-linter) con un mensaje de error que explique cómo cumplirla.

## Autoevaluación

Si puedes responder a estas preguntas en voz alta, con ejemplos y sin mirar, dominas el capítulo.

1. Explica la diferencia entre cohesión y acoplamiento con un ejemplo de código que hayas visto. ¿Qué tipos de acoplamiento aparecen solo en sistemas distribuidos?
2. ¿Qué diferencia hay entre el principio de inversión de dependencias, la inyección de dependencias y un contenedor de DI? ¿Dónde debe vivir la interfaz de un repositorio y por qué?
3. Enuncia la Ley de Conway y la Ley de Hyrum. Pon un ejemplo de cada una que afecte a una decisión de arquitectura.
4. ¿Por qué se critica el singleton? ¿Qué harías en su lugar si necesitas una única instancia?
5. Te enseñan un repo con `domain/`, `application/ports/` y `adapters/`. ¿Qué comprobarías para saber si de verdad es hexagonal?
6. Compara capas, hexagonal y vertical slice: qué optimiza cada uno y en qué tipo de proyecto elegirías cada uno.
7. Una startup de seis personas quiere empezar con microservicios. ¿Qué le recomiendas y qué señales te harían cambiar de opinión más adelante?
8. ¿Qué diferencia hay entre CQRS y event sourcing? ¿Por qué no deberías aplicarlos por defecto?
9. Diseña un checkout que reparte pago, stock y envío en tres servicios. ¿Saga orquestada o coreografiada? ¿Cómo garantizas que el evento `OrderPlaced` se publica si la orden se guardó?
10. ¿Cómo distingues unos microservicios de un monolito distribuido? Da tres señales concretas.
11. ¿Qué es una capa anticorrupción y cuándo la usarías durante un strangler fig?
12. ¿Qué es un ADR, qué secciones tiene y qué decisiones merecen uno? ¿En qué se diferencia de un design doc?
13. Describe los cuatro niveles del modelo C4 y qué público tiene cada uno. ¿Qué significa "contenedor" en C4?
14. Pon dos ejemplos de fitness functions y explica cómo ayudan a que una arquitectura no se degrade cuando los agentes de IA escriben la mayor parte del código.
15. ¿Por qué los límites de módulo claros ayudan a los agentes de código? Cita al menos un argumento técnico (contexto, nombres, comprobaciones automáticas) y su fuente.

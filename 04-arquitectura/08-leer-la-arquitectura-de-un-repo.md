# 08 · Comparativa de estilos y cómo leer la arquitectura de un repo

Este archivo junta todo lo anterior en dos herramientas prácticas: una tabla para comparar estilos de un vistazo y un procedimiento para identificar la arquitectura de un repositorio desconocido en 15 minutos. Es lo que harás en tu primer día en un equipo, al revisar un PR grande generado por un agente o en una entrevista donde te enseñan código.

---

### Tabla comparativa de estilos `Mid`

**Qué es.** Un resumen de los estilos del archivo [03](03-estilos-de-arquitectura.md) comparados con los mismos criterios. Las valoraciones son orientativas (alta, media, baja) y dependen mucho de la ejecución: un monolito modular bien hecho es más mantenible que unos microservicios mal partidos.

| Estilo | Eje | Se reconoce por | Fuerte en | Débil en | Cuándo sí | Cuándo no |
|---|---|---|---|---|---|---|
| Capas / MVC | Código | `controllers/ services/ repositories/ models/` | Simplicidad, rapidez inicial | Negocio acoplado a la BD; cambios que cruzan capas | CRUD, equipos pequeños | Dominio complejo |
| Hexagonal | Código | `domain/ application/ports/ adapters/in,out` | Testabilidad, cambiar infraestructura | Más interfaces y archivos | Dominio rico, varias entradas | CRUD, prototipos |
| Clean | Código | `entities/ usecases/ interface-adapters/ frameworks/` | Independencia de frameworks | Ceremonia, mapeos entre capas | Sistemas de vida larga | Servicios pequeños |
| Onion | Código | Proyectos `Domain`, `Application`, `Infrastructure` | Igual que clean | Igual que clean | Igual que clean (habitual en .NET) | Igual que clean |
| Vertical slice | Código | `features/<caso-de-uso>/` | Cohesión por funcionalidad, cambios locales | Duplicación entre slices | APIs con muchos casos de uso | Dominio muy compartido |
| Plugins | Código | `plugins/`, registro, manifiestos | Extensibilidad por terceros | Diseño y versionado de la API de extensión | Productos extensibles | Apps internas |
| Pipes & filters | Código / datos | `pipeline/ stages/`, DAGs | Composición, escalar por etapa | Estado compartido, latencia | Datos, ETL, compiladores | Flujos interactivos |
| Monolito modular | Despliegue | `modules/<dominio>/api, internal` + reglas en CI | Límites claros sin coste distribuido | Escalado y despliegue conjuntos | Punto de partida casi siempre | Necesidades muy dispares por parte |
| Microservicios | Despliegue | `services/*` con BD, Dockerfile y pipeline propios | Despliegue independiente por equipo | Coste operativo, consistencia | Muchos equipos, dominio estable | Equipos pequeños, dominio nuevo |
| Event-driven | Comunicación | `events/ consumers/`, *topics*, AsyncAPI | Desacoplamiento temporal, extensibilidad | Flujo invisible, consistencia eventual | Integración, asincronía | Respuesta inmediata y consistente |
| CQRS | Datos | `commands/ queries/`, *read models* | Lectura y escritura optimizadas por separado | Complejidad, retraso de lectura | Lectura masiva con dominio complejo | CRUD |
| Event sourcing | Datos | Tabla `events`, `apply(event)`, proyecciones | Auditoría, histórico completo | Versionado de eventos, curva de aprendizaje | Dominios donde el histórico es el negocio | Casi todo lo demás |
| Serverless | Despliegue | `serverless.yml`, SAM, `functions/` | Escala a cero, sin servidores | *Cold starts*, dependencia del proveedor, coste a gran escala | Cargas irregulares, eventos | Cargas altas constantes, procesos largos |
| Actores | Concurrencia | `GenServer`, `Actor`, `Grain` | Concurrencia masiva, tolerancia a fallos | Depuración asíncrona | Mucho estado por entidad (chat, juegos, IoT) | CRUD típico |
| Micro-frontends | Despliegue (UI) | *Shell* + *remotes*, Module Federation | Equipos de UI independientes | Consistencia, tamaño de descarga | Muchos equipos de frontend | Uno o pocos equipos |

**Por qué importa.** En una revisión de diseño o una entrevista necesitas comparar opciones con criterios explícitos y no por preferencia. La tabla es un punto de partida: la decisión real sale de los atributos de calidad que priorice tu caso (archivo [07](07-arquitectura-evolutiva.md)).

**Lo que te preguntan.**
- *Compara hexagonal y capas.* En capas el negocio depende de la persistencia; en hexagonal la persistencia depende del negocio a través de un puerto. Hexagonal da testabilidad y aislamiento a cambio de más piezas.
- *¿Qué estilos combinarías para un e-commerce mediano?* Monolito modular por dominio (catálogo, carrito, pedidos, pagos), hexagonal dentro de los módulos con lógica (pedidos, pagos), eventos internos entre módulos y un *outbox* para integraciones externas.

**Dónde estudiarlo.**
- [Architecture styles (Microsoft Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/): tabla de estilos con dependencias, dominios adecuados y retos. (gratis)
- [Fundamentals of Software Architecture, 2.ª ed. (Richards y Ford)](https://fundamentalsofsoftwarearchitecture.com/): tablas de puntuación por estilo y atributo de calidad, el origen de este tipo de comparativa. (de pago)

---

### Cómo identificar la arquitectura de un repo en 15 minutos `Senior`

**Qué es.** Un procedimiento en seis pasos para pasar de "no conozco este código" a "sé qué estilo sigue, dónde están los límites y dónde está el riesgo". Funciona igual si lo haces tú o si le pides a un agente que lo haga y luego compruebas sus conclusiones.

**Por qué importa.** Antes de aprobar un cambio, de pedir a un agente que implemente algo o de opinar sobre un rediseño, necesitas un modelo mental del sistema. Hacerlo rápido y de forma sistemática es lo que distingue a quien aporta en la primera semana. Y lo que encuentres (o no) te dice cuánto contexto tendrás que dar a los agentes.

**Cómo reconocerlo en el código.** El procedimiento:

**Minutos 0-2. Documentación y contexto.**
- `README`, `docs/`, `docs/adr/`, `ARCHITECTURE.md`, `AGENTS.md` o `CLAUDE.md`, diagramas (`*.dsl`, bloques Mermaid). Si hay ADRs, lee los títulos: son la historia de las decisiones.
- `CODEOWNERS`: los límites entre equipos suelen ser los límites de la arquitectura (Ley de Conway).

**Minutos 2-4. Unidades desplegables.**
- ¿Cuántos `Dockerfile`, `package.json`, `pom.xml`, `go.mod` o `*.csproj` hay? Uno: monolito (modular o no). Varios bajo `services/` o `apps/`: microservicios o monorepo con varias aplicaciones.
- Infraestructura: `docker-compose.yml`, Helm, Terraform, `serverless.yml`, `wrangler.toml`. Te dicen qué se ejecuta y con qué se conecta (bases de datos, colas, cachés).

**Minutos 4-7. Estructura de carpetas de primer y segundo nivel.**
- ¿Carpetas por tipo técnico (`controllers/`, `services/`)? Capas.
- ¿Por dominio (`orders/`, `billing/`)? Monolito modular o vertical slice; mira dentro de cada una.
- ¿`domain/`, `ports/`, `adapters/`, `usecases/`, `infrastructure/`? Hexagonal, clean u onion.
- ¿`events/`, `consumers/`, `handlers/`? Componente orientado a eventos. ¿`commands/` y `queries/`? CQRS.

**Minutos 7-10. Dirección real de las dependencias.**
- Abre dos o tres archivos del supuesto núcleo (`domain/`, entidades) y mira sus imports. Si importan el ORM, el framework web o un SDK de nube, la arquitectura declarada no es la real.
- Si puedes, genera un grafo de dependencias (dependency-cruiser, la vista de dependencias del IDE, `go mod graph`) y busca ciclos.
- Busca reglas de arquitectura que se hagan cumplir: tests de ArchUnit, configuración de dependency-cruiser o import-linter, Spring Modulith, Packwerk. Si existen, los límites son reales; si no, son una convención frágil.

**Minutos 10-13. Sigue una petición de punta a punta.**
- Elige un caso de uso importante (crear pedido) y síguelo: punto de entrada (ruta HTTP, consumidor, *handler* de función) → middleware → caso de uso o servicio → dominio → persistencia o llamadas externas → eventos emitidos.
- Anota dónde vive la lógica de negocio: ¿en controladores, en servicios, en entidades, repartida?

**Minutos 13-15. Datos, integración y puntos calientes.**
- Migraciones y esquema: ¿una base de datos o varias? ¿Algún servicio toca tablas de otro?
- Clientes externos (pagos, email, otros servicios): ¿pasan por adaptadores o están dispersos?
- `git log` rápido: qué archivos cambian más (*hotspots*) y cuáles son enormes. Ahí están los riesgos y las *god classes*.

Al terminar, escribe cinco líneas: estilo declarado, estilo real, límites que se hacen cumplir y cuáles no, dónde vive el negocio, y los dos mayores riesgos. Si vas a trabajar con agentes, esas cinco líneas son un buen comienzo para su archivo de contexto.

```bash
git log --since="6 months ago" --name-only --pretty=format: \
  | grep -v '^$' | sort | uniq -c | sort -rn | head -20   # hotspots
find . -name Dockerfile -not -path "*/node_modules/*"      # desplegables
ls docs/adr 2>/dev/null | head                              # decisiones
```

**Lo que te preguntan.**
- *Te damos acceso a un repo que no conoces. ¿Cómo lo entiendes rápido?* Este procedimiento: documentación, desplegables, carpetas, dependencias reales, una petición de punta a punta, datos y *hotspots*.
- *¿Cómo sabes si la arquitectura declarada es la real?* Mirando la dirección de los imports en el núcleo y si hay reglas automáticas que la hagan cumplir.

**Dónde estudiarlo.**
- [Under Deconstruction: The State of Shopify's Monolith (Shopify Engineering, 2020)](https://shopify.engineering/shopify-monolith): cómo un equipo midió y visualizó las dependencias de un monolito enorme para recuperar sus límites. (gratis)
- [dependency-cruiser](https://github.com/sverweij/dependency-cruiser): genera grafos de dependencias y detecta ciclos en proyectos JavaScript y TypeScript. (gratis)
- [The C4 model (c4model.com)](https://c4model.com/): úsalo para dibujar lo que encuentres (contexto y contenedores) y validarlo con alguien del equipo. (gratis)

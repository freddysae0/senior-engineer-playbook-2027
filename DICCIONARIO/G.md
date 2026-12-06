# Diccionario · G

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*gateway* → [API gateway](A.md#api-gateway)

### Gateway API

También: HTTPRoute

API de Kubernetes sucesora de Ingress para enrutar tráfico externo, más expresiva: permite, por ejemplo, repartir pesos entre versiones con un recurso HTTPRoute.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### Gateway de conexión

También: connection gateway, gateways

Servidor que solo mantiene las conexiones persistentes (WebSockets) de los clientes, sin lógica de negocio, y reenvía los mensajes a los servidores que tienen el estado.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*gateway de conexiones* → [API gateway](A.md#api-gateway)

*Gateway Timeout* → [HTTP 503 y 504](H.md#http-503-y-504)

### GC

*Garbage Collector* · También: recolector de basura, recolección de basura, garbage collection

Recolector de basura: parte del runtime que libera automáticamente la memoria de los objetos que ya nadie usa. Millones de objetos pequeños le obligan a trabajar más y pueden causar pausas.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

*GCP* → [Plataforma cloud](P.md#plataforma-cloud)

*GDPR* → [RGPD](R.md#rgpd)

### Gemini

Familia de modelos de IA de Google.

Aparece en: [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md)

### Gemini CLI

Agente de terminal de código abierto de Google. Usa GEMINI.md como archivo de instrucciones y admite MCP, sandbox y extensiones.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### GEMINI.md

Archivo de instrucciones del proyecto que lee Gemini CLI, equivalente a CLAUDE.md o AGENTS.md.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

*gen_random_uuid* → [UUID](U.md#uuid)

*GenAI* → [IA generativa](I.md#ia-generativa)

*generación aumentada por recuperación* → [RAG](R.md#rag)

*generación estática* → [SSG](S.md#ssg)

*generador aleatorio* → [RNG con semilla](R.md#rng-con-semilla)

*generalidad especulativa* → [Speculative Generality](S.md#speculative-generality)

*generated code* → [Código generado](C.md#código-generado)

*generateStaticParams* → [revalidate](R.md#revalidate)

### Generation clock

También: reloj de generación

Número que se incrementa con cada nuevo líder, para que los nodos ignoren órdenes de un líder anterior. Es la misma idea que los terms de Raft.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*generative AI* → [IA generativa](I.md#ia-generativa)

### Generic subdomain

También: subdominio generic, generic, subdominio genérico

Problema ya resuelto para todo el mundo, como autenticación, pagos o envío de emails. Lo normal es comprarlo o usar un SaaS (Auth0, Stripe) en vez de construirlo.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Genérico

También: genéricos, generics, `Result<T>`

Tipo o función con un parámetro de tipo, como `Array<T>` o `Result<T>`, que funciona igual para cualquier T sin perder la información del tipo.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### GenServer

Abstracción estándar de Erlang/Elixir para un proceso con estado que atiende mensajes uno a uno; es la forma típica de implementar un actor.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*GEOADD* → [Redis GEO](R.md#redis-geo)

### Geohash

Codificación que convierte coordenadas en una cadena; los puntos cercanos comparten prefijo, lo que permite buscar vecinos consultando por prefijo.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*GEOSEARCH* → [Redis GEO](R.md#redis-geo)

*geospatial index* → [Índice geoespacial](I.md#índice-geoespacial)

*gestión de secretos* → [Secreto](S.md#secreto)

*gestión de sesión* → [Sesión](S.md#sesión)

### Gestión del foco

También: focus management

Mover el foco del teclado de forma intencionada en interfaces dinámicas: al abrir un diálogo, al cerrar un menú, al cambiar de ruta. Si falla, quien navega con teclado se pierde.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*gestor de contexto* → [with](W.md#with)

*gestor de producto* → [Product manager](P.md#product-manager)

### Gestor de secretos

También: secrets manager, AWS Secrets Manager, GCP Secret Manager, HashiCorp Vault, Vault, Doppler, Secret Manager, Azure Key Vault

Servicio que guarda secretos cifrados, controla quién los lee, los rota y deja registro de accesos: HashiCorp Vault, AWS Secrets Manager, GCP Secret Manager, Azure Key Vault.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*GET* → [Método HTTP](M.md#método-http)

*@GetMapping* → [Spring Boot](S.md#spring-boot)

### Getters y setters

También: getter, setter, setters

Métodos que leen (get) o cambian (set) un campo de un objeto. Generarlos para todos los campos es encapsulación solo de nombre.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

### GFS

*Google File System*

Sistema de ficheros distribuido de Google (paper de 2003) para ficheros enormes, con un maestro único que guarda los metadatos. Inspiró HDFS.

Aparece en: [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

### Gherkin

Lenguaje estructurado para escribir escenarios de BDD con palabras clave como `Feature`, `Scenario`, `Given`, `When`, `Then`. Admite más de 70 idiomas, también el español.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### GIL

*Global Interpreter Lock*

Lock global del intérprete de Python (CPython) que impide que dos hilos ejecuten código Python a la vez. Desde Python 3.14 hay una versión free-threaded oficial sin GIL, aún opcional.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

### GIN

También: GiST, índice hash

Tipos de índice de Postgres: GIN para `JSONB`, arrays y texto completo; GiST para datos geométricos y rangos; hash solo para igualdad.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Git

Sistema de control de versiones distribuido: guarda el historial de un proyecto como una base de datos de objetos identificados por su hash.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md)

### git bisect

También: bisect, bisect run, bisección

Comando que hace una búsqueda binaria en el historial para encontrar el commit que introdujo un fallo: marcas uno bueno y uno malo y git va probando el punto medio. `git bisect run` lo automatiza con un script.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### git blame

También: blame

Comando que muestra, línea a línea, el último commit que cambió cada línea, su autor y su fecha. Con `-w` ignora cambios de espacios, con `-C` sigue líneas movidas o copiadas y con `-L` limita a un rango.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

*git diff* → [Diff](D.md#diff)

### git diff --stat

También: git diff

Comando que resume qué archivos cambian y cuántas líneas en cada uno; con `main...HEAD` compara tu rama con la principal. Es lo primero que mirar en un PR de un agente.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### git grep

Búsqueda de texto de git sobre los archivos versionados; puede buscar en otra rama o commit (`git grep "foo" v1.2.0`).

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### git log

También: -S, -G, -L, --follow, pickaxe

Comando que lista el historial de commits. Con `-S` (pickaxe) busca commits que añadieron o quitaron un texto, con `-G` por regex, con `-L` sigue una función o rango de líneas y con `--follow` sigue un archivo renombrado.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

*git log -S* → [Pickaxe](P.md#pickaxe)

*git merge* → [Merge](M.md#merge)

### git push

Comando que sube tus commits locales a un repositorio remoto. Para un agente es también un canal de salida de información.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### git push --force

También: force push, --force-with-lease

Sube tu rama sobrescribiendo la remota aunque se pierdan commits. --force-with-lease es la versión segura: falla si alguien ha subido algo que tú no tienes.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### git range-diff

También: range-diff

Comando que compara dos versiones de una misma serie de commits, por ejemplo antes y después de un rebase, para ver solo lo que cambió entre iteraciones de un PR.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

*git rebase* → [Rebase](R.md#rebase)

*git rebase --abort* → [Rebase](R.md#rebase)

### git reflog

También: reflog

Comando que muestra a qué commits ha apuntado HEAD recientemente. Sirve para recuperar trabajo commiteado que parecía perdido tras un reset o un rebase.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### git reset --hard

También: reset

Comando que mueve la rama actual a otro commit y descarta los cambios no commiteados. Lo commiteado se puede recuperar con git reflog; lo no commiteado, en general, no.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### git stash

También: stash

Comando que guarda temporalmente los cambios sin commitear y deja el directorio limpio; útil para ejecutar un test sin tu cambio y comprobar que falla.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### git worktree

También: worktree, worktrees

Comando de Git para tener varias copias de trabajo del mismo repositorio, cada una en su rama y su carpeta. Permite ejecutar varios agentes en paralelo sin que se pisen.

Aparece en: [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

### .git-blame-ignore-revs

También: blame.ignoreRevsFile, --ignore-revs-file

Archivo que lista commits de formateo masivo para que `git blame` los salte y muestre el commit que de verdad introdujo cada línea. GitHub lo respeta automáticamente.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md)

### GitFlow

También: Git Flow

Estrategia de ramas de Vincent Driessen (2010) con ramas largas `main` y `develop` más ramas de feature, release y hotfix. Tiene sentido si mantienes varias versiones publicadas a la vez.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### GitHub

Plataforma para alojar repositorios de git y colaborar con pull requests. Tu perfil público puede servir de portfolio.

Aparece en: [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### GitHub Actions

También: workflow, workflows, .github/workflows

Sistema de integración continua de GitHub: ejecuta workflows (build, tests, despliegues) en máquinas de GitHub cuando ocurre algo en el repositorio, como un push o un PR.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### GitHub Advisory Database

También: GitHub Advisory

Base de datos de vulnerabilidades de paquetes que mantiene GitHub y que usan Dependabot y npm audit.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### GitHub CLI

También: gh, gh pr view, gh pr list, gh pr checkout

Herramienta de terminal oficial de GitHub (comando `gh`) para trabajar con PRs, issues y repos: `gh pr view 1234 --comments`, `gh pr checkout 1234`.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

### GitHub Copilot

También: Copilot, Copilot code review, Copilot coding agent

Asistente de IA de GitHub: autocompletado, chat, modo agente en el IDE y un coding agent que trabaja solo en GitHub Actions y abre un PR por tarea.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### GitHub flow

Estrategia de ramas sencilla: ramas cortas que salen de `main`, PR, revisión y merge.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

### GitHub Spec Kit

También: Spec Kit, spec-kit

Toolkit open source de GitHub (2025) para SDD. Su CLI `specify` prepara el repo con plantillas y comandos para unos cuarenta agentes: constitución, specify, plan, tasks, implement y converge.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md)

### .github/copilot-instructions.md

También: copilot-instructions.md

Archivo con instrucciones del repositorio que GitHub Copilot tiene en cuenta al generar código o trabajar como agente.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

### GITHUB_TOKEN

También: permissions

Token temporal que GitHub crea en cada ejecución de un workflow para que pueda actuar sobre el repositorio. Sus permisos se limitan con la clave permissions; por defecto conviene solo lectura.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### .gitignore

Fichero que indica a Git qué ficheros no debe versionar, como `.env` o dependencias descargadas.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### GitLab CI

También: .gitlab-ci.yml

Sistema de CI/CD integrado en GitLab, configurado con el fichero .gitlab-ci.yml.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*Gitleaks* → [Escaneo de secretos](E.md#escaneo-de-secretos)

### Given/When/Then

También: Dado/Cuando/Entonces

Estructura para escribir escenarios: Given (contexto inicial), When (acción) y Then (resultado esperado). Se usa en BDD y también en tests normales.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

*GKE* → [Kubernetes gestionado](K.md#kubernetes-gestionado)

### Glob

También: globs, --glob

Patrón con comodines para seleccionar rutas de archivos, como `**/*.ts` (todos los .ts) o `!**/test/**` (excluir tests).

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

*Global Data* → [Mutable Data](M.md#mutable-data)

*global secondary index* → [Índice secundario global](I.md#índice-secundario-global)

*global state* → [Estado global](E.md#estado-global)

### Glue work

También: trabajo de pegamento, pegamento

Trabajo que nadie asigna pero que hace que los proyectos salgan: documentar, alinear equipos, resolver bloqueos, coordinar. Es poco visible y muy valioso en niveles senior y staff.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md)

### Go

También: Golang, net/http

Lenguaje compilado de Google, muy usado en backend. Muchos servicios usan solo su librería estándar `net/http`, que desde Go 1.22 admite rutas con método y comodines.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### go mod graph

También: go list -deps

Comandos de Go que muestran el grafo de dependencias de un módulo y los paquetes de los que depende.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### go test -bench

También: BenchmarkXxx

Herramienta integrada de Go para benchmarks: ejecuta las funciones BenchmarkXxx muchas veces y reporta el tiempo por operación.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Go to definition

También: ir a la definición, go to type definition, F12

Operación del editor que salta al sitio donde se define una función, variable o tipo. *Go to type definition* salta a la definición de su tipo.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### Go to implementation

También: implementaciones, Ctrl+F12

Operación del editor que salta de una interfaz o método abstracto a las clases que lo implementan de verdad. Clave con inyección de dependencias.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

*go-chi* → [chi](C.md#chi)

### go.mod

Manifiesto de un módulo de Go: nombre del módulo, versión de Go y dependencias. La versión de Go declarada cambia parte del comportamiento del lenguaje.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Gobernanza

También: governance

Reglas sobre quién decide qué entra en el design system, cómo se propone un cambio y cómo se retira algo. Sin ella los equipos acaban copiando y modificando componentes por su cuenta.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### God class

También: objeto dios, god object, god classes

Clase o módulo que sabe y hace demasiado: miles de líneas, decenas de dependencias y casi todo depende de ella. Viola SRP y atrae conflictos y bugs.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md)

### Godog

Herramienta de BDD para Go que ejecuta escenarios Gherkin.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md)

### GoF

*Gang of Four* · También: patrones GoF

Apodo de los cuatro autores (Gamma, Helm, Johnson y Vlissides) del libro de 1994 que catalogó 23 patrones de diseño orientado a objetos. «Patrón GoF» es uno de ese catálogo.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Golden signals

También: cuatro golden signals, señales doradas

Las cuatro métricas que Google SRE recomienda vigilar en cualquier sistema de cara al usuario: latencia, tráfico, errores y saturación.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Good First Issue

Etiqueta para issues sencillos de proyectos open source pensados para nuevos contribuidores; goodfirstissue.dev los reúne.

Aparece en: [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

*Goodhart's Law* → [Ley de Goodhart](L.md#ley-de-goodhart)

### Google AIP

*API Improvement Proposals* · También: AIP

Guías de diseño de APIs de Google: recursos, métodos estándar y personalizados, nombres, paginación con `page_token`.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

*Google Bigtable* → [Bigtable](B.md#bigtable)

*Google Cloud* → [Plataforma cloud](P.md#plataforma-cloud)

*Google Cloud Functions* → [Cloud Run functions](C.md#cloud-run-functions)

### Google Cloud Storage

También: GCS

Servicio de object storage de Google Cloud, equivalente a S3.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Google Pub/Sub

Servicio gestionado de mensajería pub/sub de Google Cloud.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

*Google Spanner* → [Spanner](S.md#spanner)

*gopls* → [Servidor de lenguaje](S.md#servidor-de-lenguaje)

### Goroutine

También: goroutines, go f(), go func()

Hilo ligero de Go, gestionado por su runtime. Se lanza con go func() y puedes tener cientos de miles a la vez.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

*goroutine leak* → [Fuga de goroutines](F.md#fuga-de-goroutines)

*gothinkster/realworld* → [RealWorld](R.md#realworld)

### GOV.UK Design System

También: govuk-frontend

Design system del Gobierno británico para sus servicios digitales: HTML, CSS y JavaScript con mejora progresiva, patrones validados con usuarios y accesibilidad muy exigente. Sus patrones de formularios son referencia en el sector.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### GPU

*Graphics Processing Unit* · También: tarjeta gráfica

Procesador con miles de núcleos en paralelo, imprescindible para entrenar y ejecutar modelos de IA. Es caro y escaso, por eso conviene aprovecharlo al máximo.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

*graceful degradation* → [Degradación elegante](D.md#degradación-elegante)

*graceful shutdown* → [Apagado limpio](A.md#apagado-limpio)

*gradient* → [Tipos compuestos](T.md#tipos-compuestos)

*Grafana* → [Backend de observabilidad](B.md#backend-de-observabilidad)

*Grafana k6* → [k6](K.md#k6)

*gráfico de llama* → [Flame graph](F.md#flame-graph)

### Grafo

También: graph, grafos, nodo, arista, vértice

Estructura formada por nodos conectados por aristas, como una red de ciudades y carreteras. Muchos problemas de entrevista se modelan como grafos.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

### Grafo de dependencias

También: grafo de imports, dependency graph

Mapa de qué módulos o paquetes importan a cuáles. Revela capas que se saltan y dependencias circulares.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Grafo de llamadas

También: call graph

Dibujo de qué funciones llaman a cuáles. Ayuda cuando el flujo de un programa no cabe en la cabeza.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

*grafos* → [Base de datos de grafos](B.md#base-de-datos-de-grafos)

### Grain

También: grains, actor virtual, actores virtuales

Actor de Orleans. Es "virtual": conceptualmente siempre existe, y el runtime lo activa en un nodo cuando hace falta.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*gran bola de barro* → [Big ball of mud](B.md#big-ball-of-mud)

### GRANT

Orden de SQL que da permisos sobre tablas u otros objetos a un usuario o rol.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*graph database* → [Base de datos de grafos](B.md#base-de-datos-de-grafos)

### Grapheme cluster

También: grafema, carácter visible

Lo que un usuario percibe como un solo carácter, aunque esté formado por varios code points: una letra con tilde combinada, un emoji con tono de piel o una bandera.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### GraphQL

También: SDL, schema.graphql

Lenguaje de consulta para APIs: un único endpoint donde el cliente pide exactamente los campos que quiere contra un esquema tipado. Pierde la caché HTTP y es propenso al problema N+1.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

*GraphQL Yoga* → [Apollo](A.md#apollo)

*greedy* → [Voraz](V.md#voraz)

*green threads* → [Hilos ligeros](H.md#hilos-ligeros)

*Greenhouse* → [ATS](A.md#ats)

### grep

También: rg, ripgrep

Comando que busca texto o patrones dentro de archivos. Los agentes lo usan mucho para explorar un repositorio, lo que puede llenar su ventana de contexto.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

### Grind 75

Lista gratuita y priorizada de problemas de algoritmos para preparar entrevistas, que se ajusta a las semanas y horas que tengas. Forma parte del Tech Interview Handbook.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

### GROUP BY

También: agrupar

Cláusula de SQL que agrupa filas por una o más columnas para calcular agregados (`COUNT`, `SUM`) por grupo.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*GrowthBook* → [LaunchDarkly](L.md#launchdarkly)

### gRPC

Framework de llamadas remotas: defines servicios y mensajes en Protocol Buffers, generas cliente y servidor en varios lenguajes y viaja en binario sobre HTTP/2. Habitual entre microservicios internos.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### gRPC-Web

También: Connect

gRPC-Web y Connect son variantes que permiten llamar a servicios gRPC desde un navegador, que no soporta gRPC directamente.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

*grupo comunitario* → [Community Group](C.md#community-group)

*grupo de consumidores* → [Consumer group](C.md#consumer-group)

*grupo de destino* → [Target group](T.md#target-group)

*grupo de plataforma* → [Equipo de plataforma](E.md#equipo-de-plataforma)

*grupo de seguridad* → [Security group](S.md#security-group)

### Grupo de tokens

También: group, grupos

En DTCG, un objeto sin `$value` que agrupa tokens bajo una ruta (`color.blue`). Si declara `$type`, sus tokens lo heredan.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

*grupos de datos* → [Data Clumps](D.md#data-clumps)

*GSI* → [Índice secundario global](I.md#índice-secundario-global)

### Guard

También: guards

En NestJS, componente que decide si una petición puede llegar a la ruta (autorización). Solo actúa si está registrado global o en ese controlador.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### Guardarraíles

También: guardrails

Controles automáticos que impiden o frenan errores peligrosos (confirmaciones, validaciones, permisos limitados), en lugar de confiar en que la gente tenga cuidado.

Aparece en: [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

### Guardia

También: on-call, estar de guardia, guardias

Turno en el que una persona es responsable de responder a las alertas de un servicio en un tiempo máximo. Para ser sostenible necesita pocas alertas, todas accionables, y runbooks.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### Guardrails

También: barreras de protección

Controles alrededor del modelo que filtran o validan entradas y salidas: detectar datos personales, bloquear temas, validar el esquema o comprobar que la respuesta se apoya en las fuentes. También pueden fallar.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

### Guía de contenido

También: content guidelines, guía de voz y tono, content style guide

Parte del design system que define cómo habla la interfaz: tono, terminología, mayúsculas, formato de fechas y números, mensajes de error y textos de botones. Permite rechazar textos inconsistentes con criterio.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### Guías y sensores

También: guides and sensors

Dos piezas del arnés de un agente: las guías le dicen cómo debe trabajar (documentación, reglas) y los sensores comprueban el resultado (tests, linters, revisiones).

Aparece en: [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md)

### Gunicorn

Servidor de aplicaciones web para Python que atiende peticiones repartiéndolas entre varios procesos worker.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Gusano

También: worm, gusanos

Malware que se propaga solo de un sistema a otro sin intervención humana. En npm, usando los tokens robados para publicar más paquetes infectados.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

# 08 · Terminal, Linux y Git por dentro

Los agentes de IA trabajan en la terminal: ejecutan comandos, editan ficheros, hacen commits y a veces reescriben historial. Si no entiendes lo que hace un comando o qué es exactamente un commit, no puedes supervisar a un agente ni deshacer lo que rompa. La terminal y Git son, en 2026, la interfaz entre tú y el agente.

---

### Terminal y shell `Junior`

**Qué es.** La shell (bash, zsh, fish, PowerShell) interpreta comandos: lanza programas, conecta su salida con la entrada de otros mediante tuberías (`|`), redirige a ficheros (`>`, `>>`, `2>&1`) y expande variables y comodines. Cada programa recibe argumentos, variables de entorno y tres flujos estándar (entrada, salida, error) y devuelve un código de salida (0 = éxito).

**Por qué importa.** Vas a leer scripts de CI, Dockerfiles, comandos que propone un agente y *one-liners* de documentación. Tienes que saber qué hace `rm -rf "$DIR"/` si `DIR` está vacío, por qué un script sigue tras un error (sin `set -e`), y cuándo un comando con `curl ... | sh` es una mala idea. Revisar los comandos que un agente quiere ejecutar es parte del trabajo.

**Cómo reconocerlo en el código.** Scripts sin `set -euo pipefail`; variables sin comillas (`$VAR` en lugar de `"$VAR"`) que se rompen con espacios; secretos pasados como argumentos (visibles en la lista de procesos) en vez de por entorno o fichero; `sudo` innecesario.

**Lo que te preguntan.**
- "¿Cómo encuentras qué proceso usa el puerto 8080?" → `lsof -i :8080` o `ss -ltnp`.
- "Busca todos los TODO en el repo y cuéntalos por fichero" → `grep -rc TODO .` o `rg -c TODO`; explica la tubería que montarías.

**Dónde estudiarlo.**
- [The Missing Semester of Your CS Education (MIT)](https://missing.csail.mit.edu/): el curso que enseña lo que la carrera da por supuesto: shell, scripts, editores, Git, depuración. (gratis)
- [The Linux Command Line (William Shotts)](https://linuxcommand.org/tlcl.php): libro completo y gradual sobre la línea de comandos. (gratis en PDF)
- [BashGuide (Greg's Wiki)](https://mywiki.wooledge.org/BashGuide): guía de bash centrada en hacerlo bien, con las trampas habituales. (gratis)

---

### Linux básico: permisos, procesos y servicios `Junior`

**Qué es.** Lo mínimo para moverte en un servidor o contenedor: la jerarquía de directorios (`/etc` configuración, `/var/log` logs, `/tmp`), usuarios y permisos (`rwx` para propietario, grupo y otros; `chmod`, `chown`), procesos (`ps`, `top`/`htop`, `kill` y señales como `SIGTERM` y `SIGKILL`), servicios (`systemctl`, `journalctl`), red (`ss`, `curl`, `dig`) y disco (`df`, `du`).

**Por qué importa.** Los contenedores son procesos Linux con aislamiento. Entender señales explica por qué tu app debe cerrar conexiones al recibir `SIGTERM` (Kubernetes la manda antes de matar el pod). Entender permisos explica por qué no debes ejecutar el contenedor como root. Y cuando un servidor va lento, lo primero es saber mirar CPU, memoria, disco y red desde la terminal.

**Cómo reconocerlo en el código.** Dockerfiles sin `USER` (corren como root); `chmod 777` como "arreglo"; aplicaciones que ignoran `SIGTERM` y pierden peticiones en cada despliegue; logs escritos a fichero dentro de un contenedor en vez de a la salida estándar.

**Lo que te preguntan.**
- "¿Diferencia entre `SIGTERM` y `SIGKILL`?" → `SIGTERM` pide al proceso que termine y se puede capturar para un cierre ordenado; `SIGKILL` lo mata el kernel sin aviso.
- "El disco está lleno. ¿Qué haces?" → `df -h` para ver qué partición, `du` para encontrar qué ocupa; ojo con ficheros borrados que un proceso mantiene abiertos (`lsof`).

**Dónde estudiarlo.**
- [roadmap.sh: Linux](https://roadmap.sh/linux): mapa de los temas de Linux en orden de aprendizaje. (gratis)
- [Brendan Gregg: Linux Performance](https://www.brendangregg.com/linuxperf.html): qué herramienta usar para cada recurso cuando algo va lento. (gratis)

---

### Git por dentro: objetos, commits y ramas `Mid`

**Qué es.** Git es una base de datos de objetos direccionados por su hash. Hay cuatro tipos: *blob* (contenido de un fichero), *tree* (un directorio: nombres que apuntan a blobs y otros trees), *commit* (un tree raíz más padres, autor y mensaje) y *tag* anotado. Un commit es una instantánea completa, no un diff. Una rama es solo un fichero con el hash de un commit; `HEAD` apunta a la rama actual. El *index* (o *staging area*) es el tree que estás preparando para el siguiente commit.

**Por qué importa.** Con este modelo, los comandos dejan de ser magia: crear una rama es instantáneo porque solo escribe un hash; un commit "perdido" tras un `reset` sigue ahí y lo recuperas con `git reflog`; cambiar un commit antiguo obliga a reescribir todos los posteriores porque el hash de cada uno depende de su padre. Es lo que necesitas para arreglar el historial cuando un agente hace algo inesperado.

**Cómo reconocerlo en el código.** `git push --force` en ramas compartidas (usa `--force-with-lease`); secretos commiteados y "borrados" en un commit posterior (siguen en el historial: hay que rotarlos); ficheros binarios grandes en el repositorio.

**Lo que te preguntan.**
- "¿Qué es un commit?" → Un objeto con un tree (la instantánea), sus padres y metadatos, identificado por el hash de su contenido.
- "Hice `git reset --hard` y perdí trabajo. ¿Se puede recuperar?" → Si estaba commiteado, sí: `git reflog` muestra a qué commits apuntó `HEAD` y vuelves a ellos. Lo no commiteado, en general, no.

**Dónde estudiarlo.**
- [Pro Git: Git Internals - Plumbing and Porcelain](https://git-scm.com/book/en/v2/Git-Internals-Plumbing-and-Porcelain): el capítulo oficial sobre objetos, referencias y cómo funciona Git por dentro. (gratis)
- [Julia Evans: Inside .git](https://jvns.ca/blog/2024/01/26/inside-git/): recorrido visual y breve por el directorio `.git`. (gratis)
- [Git from the Bottom Up (John Wiegley)](https://jwiegley.github.io/git-from-the-bottom-up/): explica Git construyendo desde los objetos hacia arriba. (gratis)
- [Missing Semester: Version Control (Git)](https://missing.csail.mit.edu/2020/version-control/): el modelo de datos de Git en una clase, con vídeo. (gratis)

---

### Rebase frente a merge `Mid`

**Qué es.** Ambos integran cambios de una rama en otra. `merge` crea un commit con dos padres y conserva la historia tal como ocurrió. `rebase` reaplica tus commits uno a uno sobre la otra rama, creando commits nuevos (con hashes nuevos): historia lineal, pero reescrita. El *squash merge* que ofrecen GitHub y GitLab condensa todo el pull request en un único commit.

**Por qué importa.** Es una decisión de equipo con trade-offs: historia lineal y legible (rebase, squash) frente a historia fiel con contexto (merge). La regla que no se negocia: no hagas rebase de commits que otros ya tienen, porque reescribes historia sobre la que han construido. Saber resolver conflictos durante un rebase, y abortarlo (`git rebase --abort`), es imprescindible cuando un agente deja una rama a medias.

**Cómo reconocerlo en el código.** Historiales con decenas de commits "fix", "wip", "fix 2" (candidatos a squash); merges de `main` repetidos dentro de una rama de feature (ruido que un rebase habría evitado); ramas compartidas reescritas con force push.

**Lo que te preguntan.**
- "¿Cuándo usas rebase y cuándo merge?" → Rebase para poner al día tu rama local o privada y limpiar commits antes de abrir el PR; merge (o squash) para integrar en la rama principal; nunca rebase sobre historia publicada que otros usan.
- "¿Qué es un *fast-forward*?" → Cuando la rama destino no ha avanzado, Git solo mueve el puntero, sin commit de merge.

**Dónde estudiarlo.**
- [Pro Git: Rebasing](https://git-scm.com/book/en/v2/Git-Branching-Rebasing): explicación oficial, con la sección "The Perils of Rebasing" sobre cuándo no hacerlo. (gratis)
- [Learn Git Branching](https://learngitbranching.js.org/): ejercicios interactivos que dibujan el grafo de commits mientras practicas. (gratis)
- [roadmap.sh: Git and GitHub](https://roadmap.sh/git-github): ruta de aprendizaje de Git y GitHub. (gratis)

# 04 · Contenedores y orquestación

No necesitas escribir manifiestos de Kubernetes de memoria: el agente lo hace. Necesitas leer un `Dockerfile` y un `deployment.yaml` y ver qué falta (límites de recursos, *probes*, usuario no root) y, sobre todo, saber cuándo Kubernetes sobra.

---

### Docker: imágenes, capas y caché `Junior`

**Qué es.** Un **contenedor** es un proceso aislado (con *namespaces* y *cgroups* del kernel de Linux) que ve su propio sistema de ficheros, red y procesos. Una **imagen** es la plantilla de solo lectura de la que nace: una pila de **capas**, una por cada instrucción del `Dockerfile` que cambia ficheros. Las capas se cachean y se comparten entre imágenes.

**Por qué importa.** El orden de las instrucciones decide la velocidad del build: si copias todo el código antes de instalar dependencias, cualquier cambio invalida la caché y reinstalas todo. Las capas también son inmutables: si copias un secreto en una capa y lo borras en la siguiente, sigue dentro de la imagen. Un contenedor no es una máquina virtual: comparte kernel con el host, arranca en milisegundos y aísla menos.

**Cómo reconocerlo en el código.** `Dockerfile`, `.dockerignore` (si falta, `node_modules` y `.git` acaban en la imagen), `compose.yaml` para desarrollo local. Orden sano: copiar `package.json` y el lockfile, instalar, y después copiar el código.

**Lo que te preguntan.**
- *¿Diferencia entre contenedor y máquina virtual?* La VM virtualiza hardware y lleva su propio kernel; el contenedor es un proceso aislado que comparte el kernel del host. Más ligero, menos aislamiento.
- *¿Por qué mi build tarda siempre lo mismo aunque cambie una línea?* Orden de capas: el `COPY . .` va antes de la instalación de dependencias e invalida la caché.

**Dónde estudiarlo.**
- [What is a container? (Docker Docs)](https://docs.docker.com/get-started/docker-overview/): introducción oficial.
- [How image layers and the build cache work (Docker Docs)](https://docs.docker.com/get-started/docker-concepts/building-images/understanding-image-layers/): capas y caché explicados con ejemplos.
- [Docker Roadmap (roadmap.sh)](https://roadmap.sh/docker): mapa de lo que conviene saber, con recursos gratuitos.

---

### Multi-stage builds e imágenes seguras `Mid`

**Qué es.** Un *multi-stage build* usa varias etapas `FROM` en un mismo `Dockerfile`: una con el compilador y las herramientas para construir, y otra final mínima que solo copia el resultado. La imagen final no lleva compiladores, código fuente ni dependencias de desarrollo.

**Por qué importa.** Imágenes más pequeñas se descargan y arrancan antes y tienen menos paquetes con vulnerabilidades. Junto con ejecutar como usuario no root, usar imágenes base mínimas (*slim*, *distroless*, Alpine con cuidado) y fijar la base por digest, es la higiene mínima que se espera en una revisión.

**Cómo reconocerlo en el código.**

```dockerfile
FROM node:22 AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM node:22-slim
WORKDIR /app
COPY --from=build /app/dist ./dist
COPY --from=build /app/node_modules ./node_modules
USER node                      # no root
CMD ["node", "dist/server.js"]
```

Señales de alarma: una sola etapa con `build-essential` en la imagen final, sin `USER`, `ENV API_KEY=...` en el `Dockerfile`, `FROM ubuntu:latest`.

**Lo que te preguntan.**
- *¿Cómo reduces una imagen de 1,2 GB?* Multi-stage, base mínima, `.dockerignore`, solo dependencias de producción, y agrupar comandos que limpian cachés de paquetes en la misma capa.

**Dónde estudiarlo.**
- [Multi-stage builds (Docker Docs)](https://docs.docker.com/build/building/multi-stage/): la referencia oficial.
- [Building best practices (Docker Docs)](https://docs.docker.com/build/building/best-practices/): imágenes base, caché, usuarios y fijado de versiones.
- [Docker Security Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html): lista práctica de controles de seguridad para contenedores.

---

### Kubernetes para leer manifiestos `Mid`

**Qué es.** Kubernetes es un orquestador: le declaras el estado deseado en YAML y sus controladores trabajan para que la realidad coincida. Lo mínimo para leer manifiestos:
- **Pod**: uno o varios contenedores que comparten red y volúmenes. Es efímero; nunca se crea a mano en producción.
- **Deployment**: mantiene N réplicas de un Pod y gestiona los rolling updates y rollbacks.
- **Service**: nombre DNS e IP estables delante de un conjunto de Pods (seleccionados por etiquetas), con balanceo de carga.
- **Ingress / Gateway API**: enrutan tráfico HTTP externo a Services. Gateway API es el sucesor de Ingress, y el controlador comunitario *ingress-nginx* quedó retirado en marzo de 2026: ya no recibe parches de seguridad.
- **HPA (Horizontal Pod Autoscaler)**: ajusta el número de réplicas según CPU, memoria u otras métricas.
- **ConfigMap / Secret**: configuración y datos sensibles inyectados en los Pods. Ojo: un Secret solo va codificado en base64, no cifrado, salvo que se configure cifrado en reposo.

**Por qué importa.** Al revisar un manifiesto generado tienes que ver lo que falta, porque Kubernetes acepta YAML incompleto sin quejarse: sin `resources.requests` el planificador no sabe dónde colocar el Pod y el HPA por CPU no funciona; sin `limits` de memoria, un Pod con una fuga puede tumbar el nodo; sin `readinessProbe`, el Service manda tráfico a Pods que aún no están listos y cada despliegue produce errores; una `livenessProbe` que comprueba la base de datos puede reiniciar todos los Pods en cascada cuando la base va lenta.

**Cómo reconocerlo en el código.**

```yaml
apiVersion: apps/v1
kind: Deployment
spec:
  replicas: 3
  template:
    spec:
      containers:
        - name: api
          image: registry.example.com/api@sha256:...   # versión inmutable
          resources:
            requests: { cpu: 250m, memory: 256Mi }
            limits:   { memory: 512Mi }
          readinessProbe: { httpGet: { path: /ready, port: 8080 } }
          livenessProbe:  { httpGet: { path: /healthz, port: 8080 } }
          securityContext: { runAsNonRoot: true, readOnlyRootFilesystem: true }
```

**Lo que te preguntan.**
- *¿Diferencia entre readiness y liveness probe?* Readiness decide si el Pod recibe tráfico; liveness decide si hay que reiniciarlo. Confundirlas causa caídas en cascada.
- *Un Pod está en `CrashLoopBackOff`. ¿Qué miras?* `kubectl describe pod` (eventos, `OOMKilled`, imagen no encontrada), `kubectl logs --previous`, la configuración y los secretos que espera.

**Dónde estudiarlo.**
- [Kubernetes Overview](https://kubernetes.io/docs/concepts/overview/) y [Learn Kubernetes Basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/): introducción y tutorial oficial.
- [Pods](https://kubernetes.io/docs/concepts/workloads/pods/), [Service](https://kubernetes.io/docs/concepts/services-networking/service/), [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), [Horizontal Pod Autoscaling](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/): las páginas de concepto oficiales de cada recurso.
- [Liveness, Readiness, and Startup Probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/): cuándo usar cada probe.
- [Ingress NGINX Retirement: What You Need to Know (Kubernetes Blog)](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/): el anuncio oficial y las alternativas recomendadas.
- [Kubernetes Security Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Kubernetes_Security_Cheat_Sheet.html): RBAC, *network policies*, secretos y contextos de seguridad.

---

### Cuándo no hace falta Kubernetes `Senior`

**Qué es.** Kubernetes resuelve problemas de flotas: muchos servicios, muchos equipos, necesidades de escalado y despliegue heterogéneas. Para muchos productos, una plataforma gestionada de contenedores (Google Cloud Run, AWS ECS/Fargate, Azure Container Apps, Fly.io), un PaaS o incluso unos pocos servidores con una herramienta como Kamal hacen lo mismo con una fracción del coste operativo.

**Por qué importa.** Kubernetes no es gratis aunque el plano de control lo sea: actualizaciones cada pocos meses, redes, *ingress*, certificados, RBAC, observabilidad del propio clúster y alguien que entienda todo eso de guardia. Elegir Kubernetes para un monolito con tres instancias es una decisión de arquitectura que hay que justificar. Las preguntas útiles: ¿cuántos servicios y equipos hay? ¿Necesitamos portabilidad entre nubes o *on-premise*? ¿Hay un equipo de plataforma? Si la respuesta es "pocos, no, no", probablemente no lo necesitas todavía.

**Cómo reconocerlo en el código.** Un repositorio con un solo servicio y 40 ficheros YAML de Helm, un *service mesh* y un operador para la base de datos es una señal de sobreingeniería. Al revés, docenas de servicios desplegados con scripts SSH artesanales son la señal de que una plataforma (con o sin Kubernetes) ya hace falta.

**Lo que te preguntan.**
- *Una startup de 5 ingenieros te pregunta si montar Kubernetes. ¿Qué respondes?* Que empiece con una plataforma gestionada de contenedores; el día que haya muchos servicios, varios equipos y un grupo de plataforma, migrar contenedores a Kubernetes es razonable.

**Dónde estudiarlo.**
- [What is Cloud Run (Google Cloud)](https://cloud.google.com/run/docs/overview/what-is-cloud-run): ejemplo de contenedores sin gestionar clúster.
- [What is Amazon ECS? (AWS)](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/Welcome.html): el orquestador gestionado de AWS, alternativa habitual a EKS.
- [Kamal](https://kamal-deploy.org/): despliegue de contenedores en servidores propios sin orquestador, creado por 37signals.
- [Kubernetes Roadmap (roadmap.sh)](https://roadmap.sh/kubernetes): para cuando sí lo necesites.

# 05 · Infraestructura como código y cloud básico

Un agente puede generar 500 líneas de Terraform que crean una red, una base de datos y un bucket. Lo que no puede hacer por ti es leer el `plan` y darse cuenta de que va a destruir la base de datos de producción o a dejar el bucket público.

---

### Infraestructura como código: Terraform, OpenTofu y Pulumi `Mid`

**Qué es.** La infraestructura como código (IaC) describe servidores, redes, bases de datos y permisos en ficheros versionados, y una herramienta se encarga de crearlos y modificarlos. **Terraform** (HashiCorp) usa un lenguaje declarativo propio, HCL, y "proveedores" para cada nube o servicio. **OpenTofu** es el *fork* open source (licencia MPL) que nació en 2023 cuando HashiCorp cambió Terraform a una licencia no open source (BSL); es casi intercambiable a nivel de código. **Pulumi** describe la misma infraestructura con lenguajes de programación generales (TypeScript, Python, Go, C#).

**Por qué importa.** Sin IaC, la infraestructura vive en clics de consola que nadie recuerda: imposible de revisar, de reproducir en otro entorno o de recuperar tras un desastre. Con IaC, un cambio de infraestructura pasa por un PR y una revisión como cualquier código. La elección HCL vs. lenguaje general es un trade-off: HCL limita lo que puedes hacer (y por eso es más fácil de leer y revisar); Pulumi da toda la potencia de un lenguaje (bucles, abstracciones, tests) y también todos sus riesgos de complejidad.

**Cómo reconocerlo en el código.** Ficheros `*.tf` y `.terraform.lock.hcl` (Terraform/OpenTofu), `Pulumi.yaml` y `Pulumi.<stack>.yaml`, carpetas `modules/` y `envs/prod`, `envs/staging`. Otras herramientas cercanas: CloudFormation y CDK (AWS), Bicep (Azure), Crossplane (Kubernetes).

**Lo que te preguntan.**
- *¿Declarativo o imperativo?* Declarativo: describes el estado final y la herramienta calcula los pasos. Imperativo: escribes los pasos. Terraform es declarativo; Pulumi es declarativo también, aunque lo escribas en un lenguaje imperativo.
- *¿Terraform u OpenTofu?* Técnicamente muy parecidos; la decisión suele ser de licencia, de soporte comercial y de las funciones que cada uno ha añadido desde la separación.

**Dónde estudiarlo.**
- [What is Terraform (HashiCorp)](https://developer.hashicorp.com/terraform/intro): introducción oficial con el flujo escribir / planificar / aplicar.
- [OpenTofu Documentation](https://opentofu.org/docs/): documentación del fork open source.
- [Pulumi Concepts and Architecture](https://www.pulumi.com/docs/iac/concepts/): cómo funciona Pulumi y en qué se diferencia.
- [Infrastructure as Code Security Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html): errores de seguridad típicos en IaC y cómo detectarlos.

---

### Estado, plan y drift `Mid`

**Qué es.** El **estado** (*state*) es el fichero donde Terraform/OpenTofu guarda la relación entre lo que declaraste y los recursos reales que creó (sus IDs). El **plan** compara código, estado y realidad, y lista qué va a crear (`+`), modificar (`~`), destruir (`-`) o reemplazar (`-/+`). El **drift** es la diferencia que aparece cuando alguien cambia la infraestructura a mano, fuera de la herramienta.

**Por qué importa.** Leer el plan es la revisión de código más importante de la infraestructura. Un cambio inocente, como renombrar un recurso o cambiar un atributo que obliga a recrearlo, puede aparecer como "destroy and create" sobre una base de datos. El estado también es delicado: suele contener secretos en texto plano, tiene que vivir en un *backend* remoto con bloqueo (para que dos personas no apliquen a la vez) y cifrado, y si se corrompe o se pierde, la herramienta deja de saber qué es suyo.

**Cómo reconocerlo en el código.** Bloque `backend "s3"` o `backend "gcs"` con bloqueo; `terraform.tfstate` en el repositorio (señal de alarma: secretos expuestos); `prevent_destroy = true` en recursos críticos; CI que publica el plan como comentario en el PR y aplica solo tras aprobarse.

```text
  # aws_db_instance.main must be replaced
-/+ resource "aws_db_instance" "main" {
      ~ identifier = "prod-db" -> "prod-database" # forces replacement
```

Esa línea `forces replacement` sobre una base de datos de producción es exactamente lo que tienes que cazar.

**Lo que te preguntan.**
- *¿Dónde guardas el estado de Terraform?* En un backend remoto con bloqueo, cifrado y acceso restringido; nunca en git.
- *Alguien cambió un *security group* desde la consola. ¿Qué pasa en el próximo `apply`?* Terraform detecta el drift y lo revierte al estado declarado, salvo que se importe el cambio al código.

**Dónde estudiarlo.**
- [State (Terraform docs)](https://developer.hashicorp.com/terraform/language/state): para qué sirve el estado, backends remotos y bloqueo.

---

### Cloud básico: el vocabulario común en AWS, GCP y Azure `Junior`

**Qué es.** Las tres grandes nubes ofrecen las mismas piezas con nombres distintos:

| Concepto | AWS | Google Cloud | Azure |
|---|---|---|---|
| Máquinas virtuales | EC2 | Compute Engine | Virtual Machines |
| Contenedores gestionados / serverless | ECS, Fargate, Lambda | Cloud Run, Cloud Functions | Container Apps, Functions |
| Kubernetes gestionado | EKS | GKE | AKS |
| Almacenamiento de objetos | S3 | Cloud Storage | Blob Storage |
| Base de datos relacional gestionada | RDS, Aurora | Cloud SQL, AlloyDB | Azure SQL, Database for PostgreSQL |
| Red privada | VPC | VPC | Virtual Network (VNet) |
| Identidad y permisos | IAM | IAM | Entra ID + RBAC |

Conceptos transversales: **regiones** y **zonas de disponibilidad** (desplegar en varias zonas protege de la caída de un centro de datos), **subredes** públicas y privadas, **security groups** o reglas de firewall, **balanceadores de carga**, y el **modelo de responsabilidad compartida** (el proveedor asegura la infraestructura física; tú, tu configuración, tus datos y tus permisos).

**Por qué importa.** No hace falta ser arquitecto cloud, pero sí leer un diagrama o un fichero de Terraform y entender qué es público, qué es privado, quién puede acceder a qué y dónde se va el dinero. La mayoría de las brechas en la nube no son ataques sofisticados: son buckets públicos, claves de acceso de larga vida filtradas y roles con `*:*`.

**Cómo reconocerlo en el código.** Políticas IAM con `"Action": "*"` o `"Resource": "*"`; buckets con acceso público; bases de datos en subredes públicas; claves de acceso (`AKIA...`) en variables de entorno en lugar de roles con credenciales temporales.

**Lo que te preguntan.**
- *¿Qué es el principio de mínimo privilegio en IAM?* Cada identidad (persona, servicio, pipeline) tiene solo los permisos que necesita, sobre los recursos concretos, y preferiblemente con credenciales temporales.
- *¿Por qué desplegar en varias zonas de disponibilidad?* Para sobrevivir a la caída de un centro de datos sin perder el servicio.

**Dónde estudiarlo.**
- [Compare AWS and Azure services to Google Cloud](https://cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison): tabla oficial de equivalencias entre las tres nubes.
- [Azure for AWS Professionals (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/architecture/aws-professional/): la misma comparación desde Azure.
- [AWS Well-Architected](https://aws.amazon.com/architecture/well-architected/): los pilares de una arquitectura cloud (fiabilidad, seguridad, coste, rendimiento, operaciones, sostenibilidad).
- [Security best practices in IAM (AWS)](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html): credenciales temporales, mínimo privilegio y MFA, aplicable a cualquier nube.
- [DevOps Roadmap (roadmap.sh)](https://roadmap.sh/devops): mapa general de cloud, IaC y operaciones con recursos gratis.

# Memoria - Práctica de DevOps

**Repositorio:** [Pontia-Devops](https://github.com/Aist002/Pontia-Devops)

---

# Elias Bijloo Pardo
## Tareas
- Creación y organización del repositorio remoto en GitHub
- Creación de la aplicación API de tareas así como de los test unitarios
- Creación del dockerfile 
- Validación de que todo lo mencionado anteriormente funcione correctamente con el workflow de CI 

## Problemas
- Adaptar los tests al workflow de CI que en su primera version estaban diseñados para su ejecucion manual en local.

## Resultado
- La aplicacion API, sus test y la imagen de docker son ejecutados por el workflow sin problemas

# María Rodríguez Vázquez

## Tareas

- Desarrollo del pipeline de integración continua (CI) mediante GitHub Actions en el fichero `.github/workflows/pull-request.yml`.
- Configuración del workflow para su ejecución automática en las pull requests dirigidas a la rama `main`.
- Configuración del entorno Ubuntu con Python 3.12 e instalación de las dependencias del proyecto.
- Automatización de la ejecución de los tests con pytest y cálculo de la cobertura del código mediante pytest-cov.
- Publicación automática de los resultados de los tests y la cobertura como comentario en la pull request mediante GitHub Script, utilizando la condición `if: always()` para mostrar los resultados incluso cuando fallen los tests.
- Configuración de los permisos de lectura del repositorio y escritura en las pull requests.
- Validación de la construcción de la imagen Docker mediante Docker Buildx, sin publicarla en Docker Hub (`push: false`).

## Problemas

- Error 403 al realizar el primer push al repositorio remoto. Se solucionó aceptando la invitación pendiente como colaboradora del repositorio.

## Resultados

- Ejecución satisfactoria del pipeline en las pull requests #3, #4 y #5.
- 5 tests superados y un 93 % de cobertura de código en la PR #3.
- Publicación automática de los resultados en la pull request.
- Construcción satisfactoria de la imagen Docker.


# Xiaoting Yang

## Tareas

- Creación de la rama `feature/constr-pipeline` para desarrollar el pipeline de construcción.
- Desarrollo del workflow `.github/workflows/build.yml` mediante GitHub Actions.
- Configuración de la ejecución automática del pipeline con cada push o merge en la rama `main`.
- Configuración de Docker Buildx para la construcción de la imagen Docker.
- Autenticación en Docker Hub utilizando las variables `DOCKERHUB_USERNAME`, `DOCKERHUB_REPO` y el secreto `DOCKERHUB_TOKEN`.
- Automatización de la construcción y publicación de la imagen Docker con las etiquetas `latest` y SHA del commit, permitiendo identificar la versión del código.
- Configuración de la concurrencia para cancelar ejecuciones anteriores del mismo workflow que todavía estén en curso.
- Creación de la pull request y comprobación del funcionamiento del pipeline.

## Problemas

- Tiempo, tiempo para realizar tareas en estas fechas señaladas.

## Resultados

- Pull request #9 integrada correctamente en la rama `main`.
- Comprobaciones del pipeline de integración superadas en 38 segundos.
- Ejecución satisfactoria del pipeline de construcción y publicación en 49 segundos.
- Publicación correcta de la imagen en Docker Hub con las etiquetas `latest` y SHA del commit.
- Verificación de que ambas etiquetas apuntan a la misma imagen mediante la comprobación de su digest.
- Imagen disponible para su posterior despliegue en Azure.

# Jorge Fernandes Casas

## Tareas

- Desarrollo del pipeline de despliegue mediante GitHub Actions en el fichero `.github/workflows/deploy.yml`.
- Configuración del workflow para que solo se arranque manualmente (`workflow_dispatch`).
- Configuración de los secretos (credenciales de Azure y token de Docker Hub) y de las variables (usuario y repositorio de Docker Hub, grupo de recursos y nombre de la Container App) en GitHub.
- Creación del repositorio `pontia-devops` en Docker Hub.
- Inicio de sesión en Azure desde el workflow mediante un service principal (`azure/login`).

## Problemas

- El botón «Run workflow» solo aparece cuando el fichero está en `main`. Para probarlo antes, se añadió temporalmente un trigger `push` sobre la rama de desarrollo, que se eliminó antes de la pull request.
- Error `LinkedAuthorizationFailed` al ejecutar `az containerapp registry set`: el service principal no tenía el permiso `managedEnvironments/join/action`. Como la imagen de Docker Hub es pública, Azure puede descargarla sin credenciales, por lo que se eliminó ese paso.

## Resultados

- Inicio de sesión en Azure y actualización de la Container App completados correctamente con una imagen de prueba.
- Pull request #4 aceptada, con el pipeline de integración en verde.

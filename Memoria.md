# Memoria - Práctica de DevOps

**Repositorio:** [Pontia-Devops](https://github.com/Aist002/Pontia-Devops)

---

# Elias Bijloo Pardo
## Tareas
- Crear repo y organizar repo
- Crear app y Test
- Creado dockerfile
- Comprobar el test de PR

## Problemas
- Adaptar los tests al workflow de CI 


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
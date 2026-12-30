# Evaluacion DevOps

Actividad de evaluacion del módulo Devops del Máster en IA, Cloud Computing & DevOps de Pontia.

## Miembros

- Elías Bijloo (Elias.Bijloo.IA1026)
- Jorge Fernandes Casas (Jorge.FernandesCasas.IA1026)
- María Rodríguez Vázquez ( MARÍA.RodríguezVázquez.IA1026)
- Xiaoting Yang (Xiaoting.Yang.IA1026)

## Funcionamiento de la app

### Ejecutar con Docker

Construye la imagen y arranca la API en el puerto 8000:

```bash
docker build -t pontia-task-api .
docker run --rm -p 8000:8000 pontia-task-api
```

La documentacion interactiva de la API estara disponible en `http://localhost:8000/docs`.

La aplicación usa `sqlite:///./tasks.db` por defecto. Para configurar otra base de datos, define la variable de entorno `DATABASE_URL`; el workflow de despliegue la establece en Azure.

## Pipelines

### Pipeline de integración continua (CI)

**Fichero:** [pull-request.yml](.github/workflows/pull-request.yml)

Este pipeline se ejecuta automáticamente al abrir, reabrir o actualizar
una pull request dirigida a la rama `main`, con el objetivo de validar
los cambios antes de su integración.

El workflow realiza las siguientes acciones:

1. Descarga del código del repositorio.
2. Configuración de Python 3.12 sobre Ubuntu.
3. Instalación de las dependencias de `requirements.txt`.
4. Ejecución de los tests mediante pytest y cálculo de la cobertura
   del código con pytest-cov.
5. Publicación de los resultados como comentario en la pull request.
6. Comprobación de la construcción de la imagen Docker mediante Docker
   Buildx, sin publicación en Docker Hub.

Los resultados pueden consultarse desde la propia pull request o
desde la pestaña Actions del repositorio.

### Pipeline de construcción y publicación

**Fichero:** [build.yml](.github/workflows/build.yml)

Este pipeline se ejecuta automáticamente con cada push o merge en la rama `main`, con el objetivo de construir y publicar la imagen Docker de la aplicación.

El workflow realiza las siguientes acciones:

1. Descarga del código del repositorio.
2. Configuración de Docker Buildx sobre Ubuntu.
3. Autenticación en Docker Hub mediante las variables `DOCKERHUB_USERNAME`, `DOCKERHUB_REPO` y el secreto `DOCKERHUB_TOKEN` para la configuración de la publicación.
4. Construcción de la imagen Docker utilizando el Dockerfile del proyecto.
5. Publicación de la imagen en Docker Hub mediante `push: true`.
6. Etiquetado de la imagen con `latest` y el SHA del commit para identificar la versión del código utilizada.

El workflow también utiliza una configuración de concurrencia para cancelar ejecuciones anteriores del mismo pipeline que todavía estén en curso.

La etiqueta `latest` es utilizada por el pipeline de despliegue en Azure.

Los resultados pueden consultarse desde la pestaña Actions del repositorio y las imágenes publicadas están disponibles en [Docker Hub](https://hub.docker.com/r/jlf3rnandes/pontia-devops/tags).
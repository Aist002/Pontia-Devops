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


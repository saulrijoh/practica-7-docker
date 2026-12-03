# Práctica 7: aplicación web con Docker y MySQL

Aplicación «Hola mundo» en Python y Flask que comprueba su conexión a MySQL. Docker Compose ejecuta la aplicación y la base de datos en contenedores separados.

## Requisitos

- Docker con Docker Compose y el motor de Docker en ejecución.

## Ejecución

Desde la carpeta del proyecto, ejecuta:

```bash
docker compose up --build -d
```

Si tu instalación usa el comando independiente `docker-compose`, reemplaza `docker compose` por `docker-compose` en estos comandos.

Abre <http://localhost:18080>. La página debe mostrar «Hola mundo» y «Conexión a MySQL exitosa». La primera ejecución puede tardar mientras se descargan las imágenes y se inicializa la base de datos.

Para ver el estado y los registros:

```bash
docker compose ps
docker compose logs
```

Para detener los servicios sin eliminar los datos:

```bash
docker compose down
```

Los datos de MySQL se conservan en el volumen `mysql_data`. Para eliminarlos y comenzar de cero, usa `docker compose down -v` **solo si deseas borrar esos datos**.

## Funcionamiento

- `src/app.py` contiene la aplicación y ejecuta `SELECT 1` para comprobar la conexión en cada visita. Si MySQL no está disponible, responde con un mensaje de error y código HTTP 503.
- `Dockerfile` construye la imagen de la aplicación.
- `docker-compose.yml` configura los servicios `app` y `db`. La aplicación espera a que MySQL esté disponible antes de iniciar.

Las contraseñas incluidas son valores de ejemplo para esta práctica local; no deben utilizarse en producción. El servidor de Flask también es únicamente para desarrollo.

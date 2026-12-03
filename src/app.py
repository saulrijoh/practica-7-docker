import os

import pymysql
from flask import Flask

app = Flask(__name__)


@app.get("/")
def index():
    try:
        connection = pymysql.connect(
            host=os.environ.get("DB_HOST", "db"),
            user=os.environ.get("DB_USER", "practica"),
            password=os.environ.get("DB_PASSWORD", "practica"),
            database=os.environ.get("DB_NAME", "practica"),
            connect_timeout=5,
        )
        with connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()
    except pymysql.MySQLError:
        app.logger.exception("No se pudo conectar a MySQL")
        return "<h1>Hola mundo</h1><p>No se pudo conectar a MySQL.</p>", 503

    return "<h1>Hola mundo</h1><p>Conexión a MySQL exitosa.</p>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

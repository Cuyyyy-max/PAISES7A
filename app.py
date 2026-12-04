import os

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

from config import Config
from data.database import BaseDatosMySQL, ErrorConexionDatos
from presentation.routes import crear_rutas


def create_app(configuracion=None, base_datos=None):
    aplicacion = Flask(__name__)
    aplicacion.config.from_object(Config)
    if configuracion:
        aplicacion.config.update(configuracion)

    if base_datos is None:
        base_datos = BaseDatosMySQL(aplicacion.config["MYSQL_CONFIG"])

    aplicacion.extensions["base_datos"] = base_datos
    aplicacion.register_blueprint(crear_rutas(base_datos))

    @aplicacion.errorhandler(HTTPException)
    def error_http(error):
        if request.path.startswith("/api/"):
            return jsonify({"error": error.description}), error.code
        return error

    @aplicacion.errorhandler(ErrorConexionDatos)
    def error_base_datos(error):
        aplicacion.logger.error("Error de base de datos: %s", error)
        return jsonify({
            "error": "No se pudo conectar o consultar MySQL. Revise el servicio y la configuracion."
        }), 503

    @aplicacion.errorhandler(Exception)
    def error_no_controlado(error):
        aplicacion.logger.exception("Error no controlado")
        return jsonify({"error": "Ocurrio un error interno. Intente nuevamente."}), 500

    return aplicacion


if __name__ == "__main__":
    aplicacion = create_app()
    aplicacion.run(
        host="127.0.0.1",
        port=int(os.getenv("FLASK_PORT", "5000")),
        debug=aplicacion.config["DEBUG"],
    )

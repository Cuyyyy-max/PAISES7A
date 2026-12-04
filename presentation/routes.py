from flask import Blueprint, jsonify, render_template, request

from business.pais_service import ErrorRelacion, ErrorValidacion, ServicioPaises
from business.provincia_service import ServicioProvincias
from data.pais_repository import RepositorioPaises
from data.provincia_repository import RepositorioProvincias


def crear_rutas(base_datos):
    rutas = Blueprint(
        "presentacion",
        __name__,
        template_folder="templates",
        static_folder="static",
    )
    repositorio_paises = RepositorioPaises(base_datos)
    repositorio_provincias = RepositorioProvincias(base_datos)
    servicio_paises = ServicioPaises(repositorio_paises, repositorio_provincias)
    servicio_provincias = ServicioProvincias(repositorio_provincias, repositorio_paises)

    @rutas.get("/")
    def inicio():
        return render_template("index.html")

    @rutas.get("/api/paises")
    def listar_paises():
        return jsonify(servicio_paises.listar())

    @rutas.get("/api/paises/<int:pais_id>")
    def obtener_pais(pais_id):
        pais = servicio_paises.obtener(pais_id)
        if pais is None:
            return jsonify({"error": "Pais no encontrado."}), 404
        return jsonify(pais)

    @rutas.post("/api/paises")
    def crear_pais():
        try:
            pais = servicio_paises.crear(_campo_json("descripcion"))
            return jsonify(pais), 201
        except ErrorValidacion as error:
            return _error_validacion(error)

    @rutas.put("/api/paises/<int:pais_id>")
    def actualizar_pais(pais_id):
        try:
            pais = servicio_paises.actualizar(pais_id, _campo_json("descripcion"))
            if pais is None:
                return jsonify({"error": "Pais no encontrado."}), 404
            return jsonify(pais)
        except ErrorValidacion as error:
            return _error_validacion(error)

    @rutas.delete("/api/paises/<int:pais_id>")
    def eliminar_pais(pais_id):
        try:
            if not servicio_paises.eliminar(pais_id):
                return jsonify({"error": "Pais no encontrado."}), 404
            return "", 204
        except ErrorRelacion as error:
            return jsonify({"error": str(error)}), 409
        except ErrorValidacion as error:
            return _error_validacion(error)

    @rutas.get("/api/paises/<int:pais_id>/provincias")
    def listar_provincias_pais(pais_id):
        if servicio_paises.obtener(pais_id) is None:
            return jsonify({"error": "Pais no encontrado."}), 404
        return jsonify(servicio_provincias.listar(pais_id))

    @rutas.get("/api/provincias")
    def listar_provincias():
        pais_id = request.args.get("pais_id")
        try:
            return jsonify(servicio_provincias.listar(pais_id))
        except ErrorValidacion as error:
            return _error_validacion(error)

    @rutas.get("/api/provincias/<int:provincia_id>")
    def obtener_provincia(provincia_id):
        provincia = servicio_provincias.obtener(provincia_id)
        if provincia is None:
            return jsonify({"error": "Provincia no encontrada."}), 404
        return jsonify(provincia)

    @rutas.post("/api/provincias")
    def crear_provincia():
        try:
            provincia = servicio_provincias.crear(
                _campo_json("pais_id"), _campo_json("descripcion")
            )
            return jsonify(provincia), 201
        except ErrorValidacion as error:
            return _error_validacion(error)

    @rutas.put("/api/provincias/<int:provincia_id>")
    def actualizar_provincia(provincia_id):
        try:
            provincia = servicio_provincias.actualizar(
                provincia_id, _campo_json("pais_id"), _campo_json("descripcion")
            )
            if provincia is None:
                return jsonify({"error": "Provincia no encontrada."}), 404
            return jsonify(provincia)
        except ErrorValidacion as error:
            return _error_validacion(error)

    @rutas.delete("/api/provincias/<int:provincia_id>")
    def eliminar_provincia(provincia_id):
        try:
            if not servicio_provincias.eliminar(provincia_id):
                return jsonify({"error": "Provincia no encontrada."}), 404
            return "", 204
        except ErrorValidacion as error:
            return _error_validacion(error)

    return rutas


def _campo_json(nombre):
    datos = request.get_json(silent=True)
    if not isinstance(datos, dict) or nombre not in datos:
        raise ErrorValidacion(f"Falta el campo obligatorio: {nombre}.")
    return datos[nombre]


def _error_validacion(error):
    return jsonify({"error": str(error)}), 400

class RepositorioPaises:
    def __init__(self, base_datos):
        self.base_datos = base_datos

    def listar(self):
        return self.base_datos.consultar(
            "SELECT pais_id, pais_descripcion FROM paises ORDER BY pais_descripcion"
        )

    def obtener(self, pais_id):
        filas = self.base_datos.consultar(
            "SELECT pais_id, pais_descripcion FROM paises WHERE pais_id = %s",
            (pais_id,),
        )
        return filas[0] if filas else None

    def crear(self, descripcion):
        resultado = self.base_datos.ejecutar(
            "INSERT INTO paises (pais_descripcion) VALUES (%s)",
            (descripcion,),
        )
        return self.obtener(resultado["id"])

    def actualizar(self, pais_id, descripcion):
        resultado = self.base_datos.ejecutar(
            "UPDATE paises SET pais_descripcion = %s WHERE pais_id = %s",
            (descripcion, pais_id),
        )
        return resultado["filas_afectadas"] > 0 or self.obtener(pais_id) is not None

    def eliminar(self, pais_id):
        resultado = self.base_datos.ejecutar(
            "DELETE FROM paises WHERE pais_id = %s",
            (pais_id,),
        )
        return resultado["filas_afectadas"] > 0


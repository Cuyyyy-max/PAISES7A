class RepositorioProvincias:
    def __init__(self, base_datos):
        self.base_datos = base_datos

    def listar(self, pais_id=None):
        consulta = """
            SELECT pr.pro_id, pr.pais_id, pr.pro_descripcion,
                   pa.pais_descripcion
            FROM provincias AS pr
            INNER JOIN paises AS pa ON pa.pais_id = pr.pais_id
        """
        if pais_id is not None:
            consulta += " WHERE pr.pais_id = %s"
            parametros = (pais_id,)
        else:
            parametros = ()
        consulta += " ORDER BY pa.pais_descripcion, pr.pro_descripcion"
        return self.base_datos.consultar(consulta, parametros)

    def obtener(self, provincia_id):
        filas = self.base_datos.consultar(
            """
            SELECT pr.pro_id, pr.pais_id, pr.pro_descripcion,
                   pa.pais_descripcion
            FROM provincias AS pr
            INNER JOIN paises AS pa ON pa.pais_id = pr.pais_id
            WHERE pr.pro_id = %s
            """,
            (provincia_id,),
        )
        return filas[0] if filas else None

    def crear(self, pais_id, descripcion):
        resultado = self.base_datos.ejecutar(
            "INSERT INTO provincias (pais_id, pro_descripcion) VALUES (%s, %s)",
            (pais_id, descripcion),
        )
        return self.obtener(resultado["id"])

    def actualizar(self, provincia_id, pais_id, descripcion):
        resultado = self.base_datos.ejecutar(
            """
            UPDATE provincias
            SET pais_id = %s, pro_descripcion = %s
            WHERE pro_id = %s
            """,
            (pais_id, descripcion, provincia_id),
        )
        return resultado["filas_afectadas"] > 0 or self.obtener(provincia_id) is not None

    def eliminar(self, provincia_id):
        resultado = self.base_datos.ejecutar(
            "DELETE FROM provincias WHERE pro_id = %s",
            (provincia_id,),
        )
        return resultado["filas_afectadas"] > 0


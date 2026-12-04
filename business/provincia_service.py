from business.pais_service import ErrorValidacion


class ServicioProvincias:
    def __init__(self, repositorio_provincias, repositorio_paises):
        self.repositorio_provincias = repositorio_provincias
        self.repositorio_paises = repositorio_paises

    def listar(self, pais_id=None):
        if pais_id is None:
            return self.repositorio_provincias.listar()
        return self.repositorio_provincias.listar(self._id_valido(pais_id))

    def obtener(self, provincia_id):
        return self.repositorio_provincias.obtener(self._id_valido(provincia_id))

    def crear(self, pais_id, descripcion):
        pais_id = self._validar_pais(pais_id)
        return self.repositorio_provincias.crear(
            pais_id, self._descripcion_valida(descripcion)
        )

    def actualizar(self, provincia_id, pais_id, descripcion):
        provincia_id = self._id_valido(provincia_id)
        pais_id = self._validar_pais(pais_id)
        if not self.repositorio_provincias.actualizar(
            provincia_id, pais_id, self._descripcion_valida(descripcion)
        ):
            return None
        return self.repositorio_provincias.obtener(provincia_id)

    def eliminar(self, provincia_id):
        return self.repositorio_provincias.eliminar(self._id_valido(provincia_id))

    def _validar_pais(self, pais_id):
        pais_id = self._id_valido(pais_id)
        if self.repositorio_paises.obtener(pais_id) is None:
            raise ErrorValidacion("Debe seleccionar un pais existente.")
        return pais_id

    @staticmethod
    def _descripcion_valida(descripcion):
        if not isinstance(descripcion, str) or not descripcion.strip():
            raise ErrorValidacion("La descripcion es obligatoria.")
        descripcion = descripcion.strip()
        if len(descripcion) > 50:
            raise ErrorValidacion("La descripcion no puede superar 50 caracteres.")
        return descripcion

    @staticmethod
    def _id_valido(valor):
        try:
            identificador = int(valor)
        except (TypeError, ValueError) as error:
            raise ErrorValidacion("El identificador debe ser un numero entero.") from error
        if identificador <= 0:
            raise ErrorValidacion("El identificador debe ser positivo.")
        return identificador

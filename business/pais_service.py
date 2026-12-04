class ErrorValidacion(ValueError):
    pass


class ErrorRelacion(RuntimeError):
    pass


class ServicioPaises:
    def __init__(self, repositorio_paises, repositorio_provincias):
        self.repositorio_paises = repositorio_paises
        self.repositorio_provincias = repositorio_provincias

    def listar(self):
        return self.repositorio_paises.listar()

    def obtener(self, pais_id):
        return self.repositorio_paises.obtener(self._id_valido(pais_id))

    def crear(self, descripcion):
        return self.repositorio_paises.crear(self._descripcion_valida(descripcion))

    def actualizar(self, pais_id, descripcion):
        pais_id = self._id_valido(pais_id)
        if not self.repositorio_paises.actualizar(
            pais_id, self._descripcion_valida(descripcion)
        ):
            return None
        return self.repositorio_paises.obtener(pais_id)

    def eliminar(self, pais_id):
        pais_id = self._id_valido(pais_id)
        if self.repositorio_paises.obtener(pais_id) is None:
            return False
        if self.repositorio_provincias.listar(pais_id):
            raise ErrorRelacion(
                "No se puede eliminar el pais mientras tenga provincias asociadas."
            )
        return self.repositorio_paises.eliminar(pais_id)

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

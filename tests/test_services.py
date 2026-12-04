import pytest

from business.pais_service import ErrorRelacion, ErrorValidacion, ServicioPaises
from business.provincia_service import ServicioProvincias


class PaisesMemoria:
    def __init__(self):
        self.registros = {}
        self.siguiente_id = 1

    def listar(self):
        return list(self.registros.values())

    def obtener(self, pais_id):
        return self.registros.get(pais_id)

    def crear(self, descripcion):
        registro = {"pais_id": self.siguiente_id, "pais_descripcion": descripcion}
        self.registros[self.siguiente_id] = registro
        self.siguiente_id += 1
        return registro

    def actualizar(self, pais_id, descripcion):
        if pais_id not in self.registros:
            return False
        self.registros[pais_id]["pais_descripcion"] = descripcion
        return True

    def eliminar(self, pais_id):
        return self.registros.pop(pais_id, None) is not None


class ProvinciasMemoria:
    def __init__(self):
        self.registros = {}
        self.siguiente_id = 1
        self.paises = None

    def listar(self, pais_id=None):
        filas = list(self.registros.values())
        if pais_id is not None:
            filas = [fila for fila in filas if fila["pais_id"] == pais_id]
        for fila in filas:
            fila["pais_descripcion"] = self.paises[fila["pais_id"]]["pais_descripcion"]
        return filas

    def obtener(self, provincia_id):
        filas = [fila for fila in self.registros.values() if fila["pro_id"] == provincia_id]
        if not filas:
            return None
        fila = filas[0].copy()
        fila["pais_descripcion"] = self.paises[fila["pais_id"]]["pais_descripcion"]
        return fila

    def crear(self, pais_id, descripcion):
        fila = {
            "pro_id": self.siguiente_id,
            "pais_id": pais_id,
            "pro_descripcion": descripcion,
        }
        self.registros[self.siguiente_id] = fila
        self.siguiente_id += 1
        return self.obtener(fila["pro_id"])

    def actualizar(self, provincia_id, pais_id, descripcion):
        if provincia_id not in self.registros:
            return False
        self.registros[provincia_id].update(
            pais_id=pais_id, pro_descripcion=descripcion
        )
        return True

    def eliminar(self, provincia_id):
        return self.registros.pop(provincia_id, None) is not None


@pytest.fixture
def servicios():
    repo_paises = PaisesMemoria()
    repo_provincias = ProvinciasMemoria()
    repo_provincias.paises = repo_paises.registros
    paises = ServicioPaises(repo_paises, repo_provincias)
    provincias = ServicioProvincias(repo_provincias, repo_paises)
    argentina = paises.crear("Argentina")
    chile = paises.crear("Chile")
    return paises, provincias, argentina, chile


def test_crear_listar_consultar_y_actualizar_pais(servicios):
    paises, _, argentina, _ = servicios
    assert paises.listar()[0]["pais_descripcion"] == "Argentina"
    assert paises.obtener(argentina["pais_id"]) == argentina
    actualizado = paises.actualizar(argentina["pais_id"], " República Argentina ")
    assert actualizado["pais_descripcion"] == "República Argentina"


def test_rechazar_pais_vacio_o_mayor_a_50_caracteres(servicios):
    paises, _, _, _ = servicios
    with pytest.raises(ErrorValidacion):
        paises.crear("  ")
    with pytest.raises(ErrorValidacion):
        paises.crear("x" * 51)


def test_eliminar_pais_sin_provincias(servicios):
    paises, _, _, chile = servicios
    assert paises.eliminar(chile["pais_id"]) is True
    assert paises.obtener(chile["pais_id"]) is None


def test_no_eliminar_pais_con_provincias(servicios):
    paises, provincias, argentina, _ = servicios
    provincias.crear(argentina["pais_id"], "Buenos Aires")
    with pytest.raises(ErrorRelacion):
        paises.eliminar(argentina["pais_id"])


def test_crear_y_filtrar_provincias_por_pais(servicios):
    _, provincias, argentina, chile = servicios
    provincias.crear(argentina["pais_id"], "Córdoba")
    provincias.crear(argentina["pais_id"], "Mendoza")
    provincias.crear(chile["pais_id"], "Santiago")
    detalle = provincias.listar(argentina["pais_id"])
    assert [fila["pro_descripcion"] for fila in detalle] == ["Córdoba", "Mendoza"]


def test_validar_pais_existente_al_crear_provincia(servicios):
    _, provincias, _, _ = servicios
    with pytest.raises(ErrorValidacion):
        provincias.crear(999, "Provincia inválida")


def test_actualizar_y_reasociar_provincia(servicios):
    _, provincias, argentina, chile = servicios
    provincia = provincias.crear(argentina["pais_id"], "Santiago")
    actualizada = provincias.actualizar(
        provincia["pro_id"], chile["pais_id"], "Santiago de Chile"
    )
    assert actualizada["pais_id"] == chile["pais_id"]
    assert actualizada["pro_descripcion"] == "Santiago de Chile"
    assert provincias.listar(argentina["pais_id"]) == []


def test_eliminar_provincia(servicios):
    _, provincias, argentina, _ = servicios
    provincia = provincias.crear(argentina["pais_id"], "Chaco")
    assert provincias.eliminar(provincia["pro_id"]) is True
    assert provincias.obtener(provincia["pro_id"]) is None


def test_pais_inexistente_no_se_actualiza(servicios):
    paises, _, _, _ = servicios
    assert paises.actualizar(999, "No existe") is None

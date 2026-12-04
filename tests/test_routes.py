import pytest

from app import create_app
from presentation import routes as modulo_rutas
from tests.test_services import PaisesMemoria, ProvinciasMemoria


@pytest.fixture
def cliente(monkeypatch):
    repo_paises = PaisesMemoria()
    repo_provincias = ProvinciasMemoria()
    repo_provincias.paises = repo_paises.registros
    monkeypatch.setattr(
        modulo_rutas, "RepositorioPaises", lambda _base_datos: repo_paises
    )
    monkeypatch.setattr(
        modulo_rutas, "RepositorioProvincias", lambda _base_datos: repo_provincias
    )
    aplicacion = create_app({"TESTING": True}, base_datos=object())
    return aplicacion.test_client()


def test_pais_crud_por_api(cliente):
    creado = cliente.post("/api/paises", json={"descripcion": "Argentina"})
    assert creado.status_code == 201
    pais_id = creado.json["pais_id"]

    assert cliente.get("/api/paises").json[0]["pais_descripcion"] == "Argentina"
    assert cliente.get(f"/api/paises/{pais_id}").status_code == 200
    actualizado = cliente.put(
        f"/api/paises/{pais_id}", json={"descripcion": "Argentina editada"}
    )
    assert actualizado.json["pais_descripcion"] == "Argentina editada"
    assert cliente.delete(f"/api/paises/{pais_id}").status_code == 204
    assert cliente.get(f"/api/paises/{pais_id}").status_code == 404


def test_detalle_provincias_se_filtra_y_se_conserva_al_cambiar_pais(cliente):
    argentina = cliente.post("/api/paises", json={"descripcion": "Argentina"}).json
    chile = cliente.post("/api/paises", json={"descripcion": "Chile"}).json
    provincia = cliente.post(
        "/api/provincias",
        json={"pais_id": argentina["pais_id"], "descripcion": "Córdoba"},
    ).json

    detalle_argentina = cliente.get(
        f"/api/paises/{argentina['pais_id']}/provincias"
    )
    assert len(detalle_argentina.json) == 1
    assert detalle_argentina.json[0]["pro_descripcion"] == "Córdoba"
    assert cliente.get(f"/api/paises/{chile['pais_id']}/provincias").json == []

    actualizada = cliente.put(
        f"/api/provincias/{provincia['pro_id']}",
        json={"pais_id": chile["pais_id"], "descripcion": "Santiago"},
    )
    assert actualizada.json["pais_id"] == chile["pais_id"]
    assert cliente.get(f"/api/paises/{argentina['pais_id']}/provincias").json == []
    assert len(cliente.get(f"/api/paises/{chile['pais_id']}/provincias").json) == 1


def test_crud_y_validaciones_de_provincias(cliente):
    pais = cliente.post("/api/paises", json={"descripcion": "Perú"}).json
    respuesta = cliente.post(
        "/api/provincias",
        json={"pais_id": pais["pais_id"], "descripcion": "Lima"},
    )
    assert respuesta.status_code == 201
    provincia_id = respuesta.json["pro_id"]

    assert cliente.get(f"/api/provincias/{provincia_id}").status_code == 200
    assert cliente.put(
        f"/api/provincias/{provincia_id}",
        json={"pais_id": pais["pais_id"], "descripcion": "Lima actualizada"},
    ).json["pro_descripcion"] == "Lima actualizada"
    assert cliente.delete(f"/api/provincias/{provincia_id}").status_code == 204
    assert cliente.get(f"/api/provincias/{provincia_id}").status_code == 404

    invalida = cliente.post(
        "/api/provincias", json={"pais_id": 999, "descripcion": "Sin pais"}
    )
    assert invalida.status_code == 400


def test_api_impide_eliminar_pais_con_provincias(cliente):
    pais = cliente.post("/api/paises", json={"descripcion": "Uruguay"}).json
    cliente.post(
        "/api/provincias",
        json={"pais_id": pais["pais_id"], "descripcion": "Montevideo"},
    )
    respuesta = cliente.delete(f"/api/paises/{pais['pais_id']}")
    assert respuesta.status_code == 409
    assert "provincias asociadas" in respuesta.json["error"]


def test_api_rechaza_pais_sin_descripcion(cliente):
    assert cliente.post("/api/paises", json={"descripcion": "  "}).status_code == 400

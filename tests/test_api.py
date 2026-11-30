from fastapi.testclient import TestClient


def test_get_root(client: TestClient) -> None:
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.json()["proyecto"] == "Dramelly Pets"


def test_get_ventas_inicialmente_vacio(client: TestClient) -> None:
    resp = client.get("/ventas")
    assert resp.status_code == 200
    assert resp.json() == []


def test_post_venta_valida(client: TestClient) -> None:
    resp = client.post(
        "/ventas",
        json={"id_cliente": 1, "metodo_pago": "Pago Movil", "total": 42.5},
    )
    assert resp.status_code == 201
    assert resp.json()["total"] == 42.5


def test_post_venta_total_negativo_422(client: TestClient) -> None:
    resp = client.post(
        "/ventas",
        json={"id_cliente": 1, "metodo_pago": "Efectivo", "total": -100.0},
    )
    assert resp.status_code == 422

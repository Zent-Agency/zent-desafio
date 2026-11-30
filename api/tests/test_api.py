from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

CODIGO_C001 = "Q49VSSU2FUU9"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_vincular_codigo_invalido():
    response = client.post("/vinculaciones", json={"codigo": "AAAAAAAAAAAA"})
    assert response.status_code == 404


def test_pedido_con_sesion_inexistente():
    response = client.get("/pedidos/12340", headers={"X-Session-Id": "no-existe"})
    assert response.status_code == 403


def test_vincular_y_consultar_pedido():
    response = client.post("/vinculaciones", json={"codigo": CODIGO_C001.lower()})
    assert response.status_code == 200
    body = response.json()
    assert body["cliente"] == "Laura Fernández"
    assert len(body["session_id"]) >= 32

    response = client.get("/pedidos/12340", headers={"X-Session-Id": body["session_id"]})
    assert response.status_code == 200
    assert response.json() == {
        "nro": "12340",
        "fecha": "2025-02-03",
        "estado": "Entregado",
    }

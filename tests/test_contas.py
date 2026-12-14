from decimal import Decimal


def test_criar_conta(client):
    resp = client.post("/contas/", json={"titular": "Carlos Oliveira", "saldo": "250.00"})
    assert resp.status_code == 201
    data = resp.json()
    assert data["titular"] == "Carlos Oliveira"
    assert Decimal(data["saldo"]) == Decimal("250.00")
    assert data["ativa"] is True
    assert data["numero"].startswith("CC-")


def test_criar_conta_sem_saldo_inicial(client):
    resp = client.post("/contas/", json={"titular": "Diana Lima"})
    assert resp.status_code == 201
    data = resp.json()
    assert Decimal(data["saldo"]) == Decimal("0.00")


def test_listar_contas_vazio(client):
    resp = client.get("/contas/")
    assert resp.status_code == 200
    assert resp.json() == []


def test_listar_contas(client, conta_alice, conta_bob):
    resp = client.get("/contas/")
    assert resp.status_code == 200
    assert len(resp.json()) == 2


def test_obter_conta(client, conta_alice):
    resp = client.get(f"/contas/{conta_alice['id']}")
    assert resp.status_code == 200
    assert resp.json()["titular"] == "Alice Silva"


def test_obter_conta_inexistente(client):
    resp = client.get("/contas/9999")
    assert resp.status_code == 404


def test_criar_conta_titular_curto(client):
    resp = client.post("/contas/", json={"titular": "AB"})
    assert resp.status_code == 422

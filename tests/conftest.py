import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.services import conta_service, transferencia_service


@pytest.fixture(autouse=True)
def resetar_estado():
    """Reseta o estado em memória antes de cada teste."""
    conta_service.resetar()
    transferencia_service.resetar()
    yield


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def conta_alice(client):
    resp = client.post("/contas/", json={"titular": "Alice Silva", "saldo": "1000.00"})
    assert resp.status_code == 201
    return resp.json()


@pytest.fixture
def conta_bob(client):
    resp = client.post("/contas/", json={"titular": "Bob Santos", "saldo": "500.00"})
    assert resp.status_code == 201
    return resp.json()

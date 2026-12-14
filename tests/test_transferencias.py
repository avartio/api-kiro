from decimal import Decimal


def test_transferencia_bem_sucedida(client, conta_alice, conta_bob):
    resp = client.post("/transferencias/", json={
        "conta_origem_id": conta_alice["id"],
        "conta_destino_id": conta_bob["id"],
        "valor": "200.00",
        "descricao": "Pagamento de serviço",
    })
    assert resp.status_code == 201
    data = resp.json()
    assert data["status"] == "CONCLUIDA"
    assert Decimal(data["valor"]) == Decimal("200.00")


def test_transferencia_saldo_insuficiente(client, conta_alice, conta_bob):
    resp = client.post("/transferencias/", json={
        "conta_origem_id": conta_alice["id"],
        "conta_destino_id": conta_bob["id"],
        "valor": "9999.00",
    })
    assert resp.status_code == 422


def test_transferencia_conta_origem_inexistente(client, conta_bob):
    resp = client.post("/transferencias/", json={
        "conta_origem_id": 9999,
        "conta_destino_id": conta_bob["id"],
        "valor": "100.00",
    })
    assert resp.status_code == 404


def test_transferencia_conta_destino_inexistente(client, conta_alice):
    resp = client.post("/transferencias/", json={
        "conta_origem_id": conta_alice["id"],
        "conta_destino_id": 9999,
        "valor": "100.00",
    })
    assert resp.status_code == 404


def test_transferencia_mesma_conta(client, conta_alice):
    resp = client.post("/transferencias/", json={
        "conta_origem_id": conta_alice["id"],
        "conta_destino_id": conta_alice["id"],
        "valor": "50.00",
    })
    assert resp.status_code == 400


def test_transferencia_valor_zero(client, conta_alice, conta_bob):
    resp = client.post("/transferencias/", json={
        "conta_origem_id": conta_alice["id"],
        "conta_destino_id": conta_bob["id"],
        "valor": "0.00",
    })
    assert resp.status_code == 422


def test_saldo_atualizado_apos_transferencia(client, conta_alice, conta_bob):
    client.post("/transferencias/", json={
        "conta_origem_id": conta_alice["id"],
        "conta_destino_id": conta_bob["id"],
        "valor": "300.00",
    })
    alice = client.get(f"/contas/{conta_alice['id']}").json()
    bob = client.get(f"/contas/{conta_bob['id']}").json()
    assert Decimal(alice["saldo"]) == Decimal("700.00")
    assert Decimal(bob["saldo"]) == Decimal("800.00")


def test_listar_transferencias(client, conta_alice, conta_bob):
    client.post("/transferencias/", json={
        "conta_origem_id": conta_alice["id"],
        "conta_destino_id": conta_bob["id"],
        "valor": "100.00",
    })
    resp = client.get("/transferencias/")
    assert resp.status_code == 200
    assert len(resp.json()) == 1


def test_obter_transferencia(client, conta_alice, conta_bob):
    t_resp = client.post("/transferencias/", json={
        "conta_origem_id": conta_alice["id"],
        "conta_destino_id": conta_bob["id"],
        "valor": "50.00",
    })
    t_id = t_resp.json()["id"]
    resp = client.get(f"/transferencias/{t_id}")
    assert resp.status_code == 200
    assert resp.json()["id"] == t_id

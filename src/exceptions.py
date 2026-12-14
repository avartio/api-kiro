from decimal import Decimal


class ContaNaoEncontradaError(Exception):
    def __init__(self, conta_id: int):
        self.conta_id = conta_id
        super().__init__(f"Conta {conta_id} não encontrada")


class SaldoInsuficienteError(Exception):
    def __init__(self, conta_id: int, saldo_atual: Decimal, valor_solicitado: Decimal):
        self.conta_id = conta_id
        self.saldo_atual = saldo_atual
        self.valor_solicitado = valor_solicitado
        super().__init__(
            f"Saldo insuficiente na conta {conta_id}: "
            f"saldo={saldo_atual}, solicitado={valor_solicitado}"
        )


class ContaInativaError(Exception):
    def __init__(self, conta_id: int):
        self.conta_id = conta_id
        super().__init__(f"Conta {conta_id} está inativa")

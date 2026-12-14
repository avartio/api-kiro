from decimal import Decimal
from typing import Dict, Optional
from src.models.conta import Conta, ContaCriar, ContaResposta
from src.exceptions import ContaNaoEncontradaError, SaldoInsuficienteError, ContaInativaError


# Simulação de banco de dados em memória
_contas: Dict[int, Conta] = {}
_proximo_id = 1
_proximo_numero = 1000


def criar_conta(dados: ContaCriar) -> ContaResposta:
    global _proximo_id, _proximo_numero
    conta = Conta(
        id=_proximo_id,
        numero=f"CC-{_proximo_numero:06d}",
        titular=dados.titular,
        saldo=dados.saldo,
        ativa=True,
    )
    _contas[_proximo_id] = conta
    _proximo_id += 1
    _proximo_numero += 1
    return ContaResposta(**conta.model_dump())


def obter_conta(conta_id: int) -> ContaResposta:
    conta = _contas.get(conta_id)
    if not conta:
        raise ContaNaoEncontradaError(conta_id)
    return ContaResposta(**conta.model_dump())


def listar_contas() -> list[ContaResposta]:
    return [ContaResposta(**c.model_dump()) for c in _contas.values()]


def debitar(conta_id: int, valor: Decimal) -> Conta:
    conta = _contas.get(conta_id)
    if not conta:
        raise ContaNaoEncontradaError(conta_id)
    if not conta.ativa:
        raise ContaInativaError(conta_id)
    if conta.saldo < valor:
        raise SaldoInsuficienteError(conta_id, conta.saldo, valor)
    conta.saldo -= valor
    return conta


def creditar(conta_id: int, valor: Decimal) -> Conta:
    conta = _contas.get(conta_id)
    if not conta:
        raise ContaNaoEncontradaError(conta_id)
    if not conta.ativa:
        raise ContaInativaError(conta_id)
    conta.saldo += valor
    return conta


def resetar() -> None:
    """Reseta o estado (usado em testes)."""
    global _contas, _proximo_id, _proximo_numero
    _contas = {}
    _proximo_id = 1
    _proximo_numero = 1000

from decimal import Decimal
from typing import Dict, List
from datetime import datetime
from src.models.transferencia import Transferencia, TransferenciaCriar, StatusTransferencia
from src.services import conta_service
from src.exceptions import ContaNaoEncontradaError, SaldoInsuficienteError, ContaInativaError


_transferencias: Dict[int, Transferencia] = {}
_proximo_id = 1


def realizar_transferencia(dados: TransferenciaCriar) -> Transferencia:
    global _proximo_id

    if dados.conta_origem_id == dados.conta_destino_id:
        raise ValueError("Conta de origem e destino não podem ser iguais")

    transferencia = Transferencia(
        id=_proximo_id,
        conta_origem_id=dados.conta_origem_id,
        conta_destino_id=dados.conta_destino_id,
        valor=dados.valor,
        descricao=dados.descricao,
        status=StatusTransferencia.PENDENTE,
    )
    _proximo_id += 1

    try:
        conta_service.debitar(dados.conta_origem_id, dados.valor)
        conta_service.creditar(dados.conta_destino_id, dados.valor)
        transferencia.status = StatusTransferencia.CONCLUIDA
        transferencia.concluida_em = datetime.utcnow()
    except (ContaNaoEncontradaError, SaldoInsuficienteError, ContaInativaError):
        transferencia.status = StatusTransferencia.FALHOU
        _transferencias[transferencia.id] = transferencia
        raise

    _transferencias[transferencia.id] = transferencia
    return transferencia


def obter_transferencia(transferencia_id: int) -> Transferencia:
    t = _transferencias.get(transferencia_id)
    if not t:
        raise ValueError(f"Transferência {transferencia_id} não encontrada")
    return t


def listar_transferencias() -> List[Transferencia]:
    return list(_transferencias.values())


def resetar() -> None:
    global _transferencias, _proximo_id
    _transferencias = {}
    _proximo_id = 1

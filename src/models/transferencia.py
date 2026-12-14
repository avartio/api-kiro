from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


class StatusTransferencia(str, Enum):
    PENDENTE = "PENDENTE"
    CONCLUIDA = "CONCLUIDA"
    FALHOU = "FALHOU"


class TransferenciaBase(BaseModel):
    conta_origem_id: int = Field(..., description="ID da conta de origem")
    conta_destino_id: int = Field(..., description="ID da conta de destino")
    valor: Decimal = Field(..., gt=0, description="Valor da transferência em reais")
    descricao: Optional[str] = Field(None, max_length=255, description="Descrição opcional")


class TransferenciaCriar(TransferenciaBase):
    pass


class Transferencia(TransferenciaBase):
    id: int
    status: StatusTransferencia = StatusTransferencia.PENDENTE
    criada_em: datetime = Field(default_factory=datetime.utcnow)
    concluida_em: Optional[datetime] = None

    class Config:
        from_attributes = True

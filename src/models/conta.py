from decimal import Decimal
from pydantic import BaseModel, Field
from typing import Optional


class ContaBase(BaseModel):
    titular: str = Field(..., min_length=3, max_length=100, description="Nome do titular da conta")
    saldo: Decimal = Field(default=Decimal("0.00"), ge=0, description="Saldo da conta em reais")


class ContaCriar(ContaBase):
    pass


class Conta(ContaBase):
    id: int
    numero: str = Field(..., description="Número único da conta")
    ativa: bool = Field(default=True, description="Indica se a conta está ativa")

    class Config:
        from_attributes = True


class ContaResposta(BaseModel):
    id: int
    numero: str
    titular: str
    saldo: Decimal
    ativa: bool

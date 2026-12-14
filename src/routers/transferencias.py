from fastapi import APIRouter, HTTPException, status
from src.models.transferencia import TransferenciaCriar, Transferencia
from src.services import transferencia_service
from src.exceptions import ContaNaoEncontradaError, SaldoInsuficienteError, ContaInativaError

router = APIRouter()


@router.post("/", response_model=Transferencia, status_code=status.HTTP_201_CREATED)
def realizar_transferencia(dados: TransferenciaCriar):
    """Realiza uma transferência entre duas contas."""
    try:
        return transferencia_service.realizar_transferencia(dados)
    except ContaNaoEncontradaError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except SaldoInsuficienteError as e:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e))
    except ContaInativaError as e:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/", response_model=list[Transferencia])
def listar_transferencias():
    """Lista todas as transferências realizadas."""
    return transferencia_service.listar_transferencias()


@router.get("/{transferencia_id}", response_model=Transferencia)
def obter_transferencia(transferencia_id: int):
    """Obtém os detalhes de uma transferência pelo ID."""
    try:
        return transferencia_service.obter_transferencia(transferencia_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

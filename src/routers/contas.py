from fastapi import APIRouter, HTTPException, status
from src.models.conta import ContaCriar, ContaResposta
from src.services import conta_service
from src.exceptions import ContaNaoEncontradaError

router = APIRouter()


@router.post("/", response_model=ContaResposta, status_code=status.HTTP_201_CREATED)
def criar_conta(dados: ContaCriar):
    """Cria uma nova conta bancária."""
    return conta_service.criar_conta(dados)


@router.get("/", response_model=list[ContaResposta])
def listar_contas():
    """Lista todas as contas cadastradas."""
    return conta_service.listar_contas()


@router.get("/{conta_id}", response_model=ContaResposta)
def obter_conta(conta_id: int):
    """Obtém os detalhes de uma conta pelo ID."""
    try:
        return conta_service.obter_conta(conta_id)
    except ContaNaoEncontradaError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Conta {conta_id} não encontrada",
        )

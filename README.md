# API de Transferência Bancária

API RESTful para transferência entre contas bancárias, construída com FastAPI (Python).

Projeto desenvolvido como parte do exercício AI-DLC no MBA, utilizando o fluxo do [AI-DLC](https://github.com/awslabs/aidlc-workflows) com o Kiro IDE.

## Stack

- **Python 3.11+**
- **FastAPI** — framework web com tipagem e OpenAPI automático
- **Pydantic v2** — validação de dados
- **pytest** — testes automatizados

## Como rodar

### Pré-requisitos

- Python 3.11 ou superior
- pip

### Instalação

```bash
# Clonar o repositório
git clone <URL-do-repositório>
cd api-kiro

# Criar ambiente virtual
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# ou .venv\Scripts\activate  # Windows

# Instalar dependências
pip install -e ".[dev]"
```

### Executar a API

```bash
uvicorn src.main:app --reload
```

Acesse http://localhost:8000/docs para a documentação interativa (Swagger UI).

### Executar os testes

```bash
pytest
```

## Endpoints

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/` | Health check |
| POST | `/contas/` | Criar conta bancária |
| GET | `/contas/` | Listar contas |
| GET | `/contas/{id}` | Obter conta por ID |
| POST | `/transferencias/` | Realizar transferência |
| GET | `/transferencias/` | Listar transferências |
| GET | `/transferencias/{id}` | Obter transferência por ID |

## Exemplos de uso

### Criar uma conta

```bash
curl -X POST http://localhost:8000/contas/ \
  -H "Content-Type: application/json" \
  -d '{"titular": "Alice Silva", "saldo": "1000.00"}'
```

### Realizar transferência

```bash
curl -X POST http://localhost:8000/transferencias/ \
  -H "Content-Type: application/json" \
  -d '{
    "conta_origem_id": 1,
    "conta_destino_id": 2,
    "valor": "250.00",
    "descricao": "Pagamento de serviço"
  }'
```

## Estrutura do projeto

```
api-kiro/
├── src/
│   ├── main.py              # Aplicação FastAPI
│   ├── exceptions.py        # Exceções de domínio
│   ├── models/              # Entidades Pydantic
│   │   ├── conta.py
│   │   └── transferencia.py
│   ├── routers/             # Endpoints HTTP
│   │   ├── contas.py
│   │   └── transferencias.py
│   └── services/            # Lógica de negócio
│       ├── conta_service.py
│       └── transferencia_service.py
├── tests/
│   ├── conftest.py
│   ├── test_contas.py
│   └── test_transferencias.py
├── aidlc/                   # Artefatos do fluxo AI-DLC
├── .kiro/                   # Configuração Kiro + AI-DLC
├── pyproject.toml
└── README.md
```

## Fluxo AI-DLC

Este projeto foi construído seguindo o fluxo do AI-DLC:

1. **Ideation** — Definição do problema e enquadramento da oportunidade
2. **Inception** — Requisitos, user stories, design de domínio e arquitetura
3. **Construction** — Geração de código e testes

Os artefatos gerados em cada fase estão em `aidlc/spaces/default/record/`.

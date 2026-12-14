![BankTransfer API](docs/banner.png)

# BankTransfer API

API RESTful para transferência entre contas bancárias, construída com FastAPI (Python).

Projeto desenvolvido como parte do exercício AI-DLC no MBA, utilizando o fluxo do [AI-DLC](https://github.com/awslabs/aidlc-workflows) com o [Kiro IDE](https://kiro.dev).

## Screenshots

| Dashboard | Contas | Transferência |
|:---------:|:------:|:-------------:|
| ![Dashboard](docs/screenshots/01-dashboard.png) | ![Contas](docs/screenshots/02-contas.png) | ![Transferência](docs/screenshots/03-transferencia.png) |

| Histórico | API Explorer |
|:---------:|:------------:|
| ![Histórico](docs/screenshots/04-historico.png) | ![Explorer](docs/screenshots/05-explorer.png) |

## Stack

| Tecnologia | Uso |
|------------|-----|
| **Python 3.11+** | Runtime |
| **FastAPI** | Framework web — tipagem forte e OpenAPI automático |
| **Pydantic v2** | Validação declarativa de dados |
| **pytest** | 16 testes automatizados |
| **AI-DLC + Kiro** | Fluxo de desenvolvimento com IA |

## Interface visual

A API inclui uma interface de testes acessível em **http://localhost:8000/ui/** após subir o servidor.

Funcionalidades da interface:
- **Dashboard** — estatísticas em tempo real (contas, transferências, volume)
- **Contas** — criar e listar contas bancárias
- **Nova Transferência** — formulário com preview e validação
- **Histórico** — todas as movimentações com status
- **API Explorer** — testar endpoints manualmente
- **Dados de Teste** — seed automático com dados fictícios

## Como rodar

### Pré-requisitos

- Python 3.11 ou superior

### Instalação

```bash
# Clonar o repositório
git clone https://github.com/avartio/api-kiro.git
cd api-kiro

# Criar ambiente virtual
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
# ou .venv\Scripts\activate  # Windows

# Instalar dependências
pip install -e ".[dev]"
```

### Executar a API

```bash
uvicorn src.main:app --reload
```

| URL | Descrição |
|-----|-----------|
| http://localhost:8000 | Health check (JSON) |
| http://localhost:8000/docs | Swagger UI (OpenAPI) |
| http://localhost:8000/ui/ | Interface visual de testes |

### Executar os testes

```bash
pytest
# 16 passed
```

## Endpoints

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/` | Health check |
| `POST` | `/contas/` | Criar conta bancária |
| `GET` | `/contas/` | Listar contas |
| `GET` | `/contas/{id}` | Obter conta por ID |
| `POST` | `/transferencias/` | Realizar transferência |
| `GET` | `/transferencias/` | Listar transferências |
| `GET` | `/transferencias/{id}` | Obter transferência por ID |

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

## Regras de negócio

- **Atomicidade** — débito e crédito ocorrem juntos ou nenhum ocorre
- **Saldo não negativo** — transferência rejeitada se saldo insuficiente (422)
- **Contas distintas** — origem e destino devem ser diferentes (400)
- **Valor mínimo** — valor deve ser maior que zero (422)

## Estrutura do projeto

```
api-kiro/
├── src/
│   ├── main.py              # App FastAPI + roteamento + static files
│   ├── exceptions.py        # Exceções de domínio tipadas
│   ├── models/              # Entidades Pydantic
│   │   ├── conta.py
│   │   └── transferencia.py
│   ├── routers/             # Handlers HTTP
│   │   ├── contas.py
│   │   └── transferencias.py
│   └── services/            # Lógica de negócio
│       ├── conta_service.py
│       └── transferencia_service.py
├── tests/
│   ├── conftest.py          # Fixtures e reset de estado
│   ├── test_contas.py       # 7 testes de CRUD de contas
│   └── test_transferencias.py  # 9 testes de transferências
├── frontend/
│   └── index.html           # Interface visual de testes
├── docs/
│   ├── banner.png           # Banner do repositório
│   └── screenshots/         # Capturas de tela da interface
├── aidlc/                   # Artefatos do fluxo AI-DLC
│   └── spaces/default/record/
│       ├── 01-problem-definition.md
│       ├── 02-opportunity-framing.md
│       ├── 03-requirements.md
│       ├── 04-user-stories.md
│       ├── 05-domain-design.md
│       └── 06-architecture.md
├── .kiro/                   # Configuração Kiro + hooks + agents
├── pyproject.toml
└── README.md
```

## Fluxo AI-DLC

Projeto construído seguindo o ciclo completo do AI-DLC:

| Fase | Estágio | Artefato |
|------|---------|----------|
| **Ideation** | Problem Definition | `01-problem-definition.md` |
| **Ideation** | Opportunity Framing | `02-opportunity-framing.md` |
| **Inception** | Requirements Analysis | `03-requirements.md` |
| **Inception** | User Stories | `04-user-stories.md` |
| **Inception** | Domain Design | `05-domain-design.md` |
| **Inception** | Architecture | `06-architecture.md` |
| **Construction** | Code Generation | `src/` + `tests/` |

Os artefatos completos estão em `aidlc/spaces/default/record/`.

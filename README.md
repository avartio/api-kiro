<div align="center">

<img src="docs/banner.png" alt="BankTransfer API Banner" width="100%" />

<br/>

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![pytest](https://img.shields.io/badge/pytest-16%20testes-brightgreen?style=flat-square&logo=pytest&logoColor=white)](https://pytest.org)
[![AI-DLC](https://img.shields.io/badge/AI--DLC-2.12.0-818cf8?style=flat-square)](https://github.com/awslabs/aidlc-workflows)
[![Kiro](https://img.shields.io/badge/Kiro-IDE-5b6af8?style=flat-square)](https://kiro.dev)

**API RESTful de transferência entre contas bancárias**  
Construída com FastAPI (Python) · Fluxo AI-DLC completo com Kiro IDE

[▶ Como rodar](#como-rodar) · [🔌 Endpoints](#endpoints) · [🤖 Fluxo AI-DLC](#fluxo-ai-dlc) · [📸 Screenshots](#screenshots)

</div>

---

## Sobre o projeto

Este projeto é parte do exercício de MBA que usa o **AI-DLC** (AI-Driven Development Life Cycle) dentro do **Kiro IDE** para construir uma API bancária seguindo um fluxo estruturado de desenvolvimento assistido por IA.

A API permite criar contas bancárias e realizar transferências entre elas com as seguintes garantias:

- **Atomicidade** — débito e crédito ocorrem juntos ou nenhum ocorre
- **Saldo não negativo** — transferência rejeitada se saldo insuficiente (HTTP 422)
- **Contas distintas** — origem e destino devem ser diferentes (HTTP 400)
- **Valor positivo** — valor deve ser maior que zero (HTTP 422)

---

## 🤖 Fluxo AI-DLC

O **AI-DLC** (AI-Driven Development Life Cycle) é um framework open-source da AWS Labs que estrutura o desenvolvimento de software com IA em fases ordenadas, com portões de aprovação humana entre cada estágio.

### O que é o AI-DLC?

O AI-DLC orquestra agentes de IA especializados (Produto, Arquitetura, Desenvolvedor, QA, etc.) para produzir artefatos de qualidade em cada fase, garantindo rastreabilidade e consistência entre requisitos, design e código.

### Como foi usado neste projeto

```
Ideation ──────────────────────────────────────────────────────────────
  └─ Problem Definition    →  aidlc/spaces/default/record/01-problem-definition.md
  └─ Opportunity Framing   →  aidlc/spaces/default/record/02-opportunity-framing.md

Inception ──────────────────────────────────────────────────────────────
  └─ Requirements Analysis →  aidlc/spaces/default/record/03-requirements.md
  └─ User Stories          →  aidlc/spaces/default/record/04-user-stories.md
  └─ Domain Design         →  aidlc/spaces/default/record/05-domain-design.md
  └─ Architecture          →  aidlc/spaces/default/record/06-architecture.md

Construction ───────────────────────────────────────────────────────────
  └─ Code Generation       →  src/ + tests/ + frontend/
```

### Artefatos gerados

| Fase | Estágio | Artefato | Conteúdo |
|------|---------|----------|----------|
| **Ideation** | Problem Definition | [`01-problem-definition.md`](aidlc/spaces/default/record/01-problem-definition.md) | Problema, impacto, métricas de sucesso |
| **Ideation** | Opportunity Framing | [`02-opportunity-framing.md`](aidlc/spaces/default/record/02-opportunity-framing.md) | Análise de alternativas, escolha do stack |
| **Inception** | Requirements | [`03-requirements.md`](aidlc/spaces/default/record/03-requirements.md) | FR, NFR, regras de negócio com critérios BDD |
| **Inception** | User Stories | [`04-user-stories.md`](aidlc/spaces/default/record/04-user-stories.md) | 5 histórias Given/When/Then |
| **Inception** | Domain Design | [`05-domain-design.md`](aidlc/spaces/default/record/05-domain-design.md) | Entidades, ADR de armazenamento |
| **Inception** | Architecture | [`06-architecture.md`](aidlc/spaces/default/record/06-architecture.md) | Stack, camadas, estratégia de erros |
| **Construction** | Code Generation | `src/` + `tests/` | API completa, 16 testes |

### Configuração do AI-DLC no Kiro

O diretório `.kiro/` contém a integração completa do AI-DLC com o Kiro IDE:

```
.kiro/
├── agents/        # 14 agentes especializados (Product, Architect, Developer, QA...)
├── hooks/         # Hooks automáticos para auditoria e controle de estado
├── skills/        # Skills por estágio do fluxo (/aidlc-code-generation, etc.)
├── sensors/       # Validadores automáticos (traceability, linter, type-check...)
├── knowledge/     # Base de conhecimento por agente
└── steering/      # Instruções de contexto sempre ativas
```

---

## Stack

| Tecnologia | Versão | Uso |
|------------|--------|-----|
| **Python** | 3.11+ | Runtime |
| **FastAPI** | 0.111 | Framework web — tipagem forte e OpenAPI automático |
| **Pydantic v2** | 2.7+ | Validação declarativa de dados de entrada e saída |
| **pytest** | 8.2+ | 16 testes automatizados (7 contas + 9 transferências) |
| **uvicorn** | 0.29+ | Servidor ASGI de alta performance |
| **AI-DLC** | 2.12 | Orquestração do fluxo de desenvolvimento com IA |
| **Kiro IDE** | 1.1.70+ | IDE com agentes integrados e hooks automáticos |

---

## Screenshots

### Dashboard
<img src="docs/screenshots/01-dashboard.png" alt="Dashboard" width="100%" />

> Visão geral em tempo real: 4 contas, 3 transferências, R$ 950,00 movimentados

### Contas Bancárias
<img src="docs/screenshots/02-contas.png" alt="Contas Bancárias" width="100%" />

> Lista de contas com avatares, números únicos (CC-001000...) e saldos atualizados

### Nova Transferência
<img src="docs/screenshots/03-transferencia.png" alt="Nova Transferência" width="100%" />

> Formulário com preview animado — Alice Silva → Bob Santos · R$ 250,00

### Histórico de Transferências
<img src="docs/screenshots/04-historico.png" alt="Histórico" width="100%" />

> Tabela com todas as movimentações, status (Concluída/Falhou) e timestamps

### API Explorer
<img src="docs/screenshots/05-explorer.png" alt="API Explorer" width="100%" />

> Teste qualquer endpoint diretamente na interface, com resposta JSON formatada

---

## Interface visual

A API inclui uma interface de testes acessível em **`http://localhost:8000/ui/`** após subir o servidor.

| Seção | Funcionalidade |
|-------|---------------|
| **Dashboard** | Stats em tempo real: contas, transferências, volume total |
| **Contas** | Criar contas com saldo inicial, listar com avatares coloridos |
| **Nova Transferência** | Selects populados com saldos, preview da operação antes de confirmar |
| **Histórico** | Todas as movimentações com status chip e timestamps |
| **API Explorer** | Testar qualquer endpoint com método, URL e body customizáveis |
| **Dados de Teste** | Seed automático: 4 contas + 3 transferências de exemplo |

---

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
| http://localhost:8000 | Health check JSON |
| http://localhost:8000/docs | Swagger UI (OpenAPI interativo) |
| http://localhost:8000/ui/ | Interface visual de testes |

### Executar os testes

```bash
pytest -v
# 16 passed
```

---

## Endpoints

| Método | Endpoint | Status de sucesso | Descrição |
|--------|----------|:-----------------:|-----------|
| `GET` | `/` | 200 | Health check |
| `POST` | `/contas/` | 201 | Criar conta bancária |
| `GET` | `/contas/` | 200 | Listar todas as contas |
| `GET` | `/contas/{id}` | 200 | Obter conta por ID |
| `POST` | `/transferencias/` | 201 | Realizar transferência |
| `GET` | `/transferencias/` | 200 | Listar transferências |
| `GET` | `/transferencias/{id}` | 200 | Obter transferência por ID |

### Exemplos

**Criar conta:**
```bash
curl -X POST http://localhost:8000/contas/ \
  -H "Content-Type: application/json" \
  -d '{"titular": "Alice Silva", "saldo": "1000.00"}'
```

**Transferir:**
```bash
curl -X POST http://localhost:8000/transferencias/ \
  -H "Content-Type: application/json" \
  -d '{"conta_origem_id": 1, "conta_destino_id": 2, "valor": "250.00", "descricao": "Pagamento"}'
```

---

## Estrutura do projeto

```
api-kiro/
├── src/
│   ├── main.py                      # App FastAPI + static files (/ui/)
│   ├── exceptions.py                # ContaNaoEncontradaError, SaldoInsuficienteError...
│   ├── models/conta.py              # Entidade Conta (Pydantic)
│   ├── models/transferencia.py      # Entidade Transferencia + StatusEnum
│   ├── routers/contas.py            # POST /contas/, GET /contas/, GET /contas/{id}
│   ├── routers/transferencias.py    # POST /transferencias/, GET /transferencias/...
│   ├── services/conta_service.py    # CRUD + debitar/creditar
│   └── services/transferencia_service.py  # Lógica atômica de transferência
├── tests/
│   ├── conftest.py                  # Fixtures: client, conta_alice, conta_bob
│   ├── test_contas.py               # 7 testes
│   └── test_transferencias.py       # 9 testes
├── frontend/
│   └── index.html                   # Interface visual (vanilla JS, sem build)
├── docs/
│   ├── banner.png                   # Banner 1280×640
│   └── screenshots/                 # 5 capturas @2x
├── aidlc/spaces/default/
│   ├── memory/                      # Memória do AI-DLC (org, team, project, phases)
│   └── record/                      # Artefatos gerados pelo fluxo
├── .kiro/                           # Integração Kiro IDE
│   ├── agents/                      # 14 agentes especializados
│   ├── hooks/                       # Hooks automáticos de auditoria
│   ├── skills/                      # Skills por estágio
│   └── steering/                    # Contexto sempre ativo
└── pyproject.toml
```

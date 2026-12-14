# Architecture

**Stage**: Architecture
**Phase**: Inception
**Completed**: 2025-06-14

## Architecture Decision Record

### Stack Tecnológico

| Camada | Tecnologia | Justificativa |
|--------|-----------|---------------|
| Framework web | FastAPI 0.111 | Performance, tipagem, OpenAPI automático |
| Validação | Pydantic v2 | Validação declarativa, serialização |
| Testes | pytest + httpx | Standard Python, TestClient integrado |
| Linting | Ruff + Black | Velocidade e consistência |
| Runtime | Python 3.11+ | Match de padrões, performance melhorada |

### Estrutura de Camadas

```
HTTP Request
     │
     ▼
┌─────────────┐
│   Routers   │  Validação HTTP, mapeamento de erros de domínio → HTTP status
│  (FastAPI)  │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Services   │  Lógica de negócio, regras de domínio, atomicidade
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Models    │  Entidades Pydantic, value objects
│  (Pydantic) │
└─────────────┘
       │
       ▼
┌─────────────┐
│   Storage   │  Dict[int, Entity] em memória (MVP)
└─────────────┘
```

### API Endpoints

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | / | Health check |
| POST | /contas/ | Criar conta |
| GET | /contas/ | Listar contas |
| GET | /contas/{id} | Obter conta |
| POST | /transferencias/ | Realizar transferência |
| GET | /transferencias/ | Listar transferências |
| GET | /transferencias/{id} | Obter transferência |

### Error Handling Strategy

| Exceção de domínio | HTTP Status | Descrição |
|-------------------|------------|-----------|
| ContaNaoEncontradaError | 404 | Conta não existe |
| SaldoInsuficienteError | 422 | Saldo menor que o valor solicitado |
| ContaInativaError | 422 | Conta desativada |
| ValueError (mesma conta) | 400 | Validação de regra de negócio |

### ADR-002: Separação Router/Service

**Contexto**: Como organizar a lógica de negócio?

**Decisão**: Separar routers (HTTP) de services (domínio).

**Consequências**:
- ✅ Services são testáveis sem HTTP
- ✅ Regras de negócio centralizadas
- ✅ Facilita migração para banco de dados real

## Deployment (MVP)

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

Documentação disponível em: http://localhost:8000/docs

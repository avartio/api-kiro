# Domain Design

**Stage**: Domain Design
**Phase**: Inception
**Completed**: 2025-06-14

## Domain Model

### Entities

#### Conta (Account)
- **id**: int — Identificador único
- **numero**: str — Número único da conta (e.g. "CC-001000")
- **titular**: str — Nome completo do titular
- **saldo**: Decimal — Saldo atual em reais (≥ 0)
- **ativa**: bool — Status da conta

#### Transferencia (Transfer)
- **id**: int — Identificador único
- **conta_origem_id**: int — FK para Conta de origem
- **conta_destino_id**: int — FK para Conta de destino
- **valor**: Decimal — Valor transferido (> 0)
- **descricao**: str? — Descrição opcional
- **status**: StatusTransferencia — PENDENTE | CONCLUIDA | FALHOU
- **criada_em**: datetime — Timestamp de criação
- **concluida_em**: datetime? — Timestamp de conclusão

### Value Objects

#### StatusTransferencia (Enum)
- `PENDENTE` — transferência iniciada, processando
- `CONCLUIDA` — débito e crédito realizados com sucesso
- `FALHOU` — operação não completada (saldo insuficiente, conta inativa, etc.)

## Domain Rules

1. **Atomicidade**: débito e crédito ocorrem juntos ou nenhum ocorre
2. **Saldo não negativo**: `conta.saldo >= 0` em todo momento
3. **Contas distintas**: `conta_origem_id ≠ conta_destino_id`
4. **Valor positivo**: `transferencia.valor > 0`

## Bounded Contexts

```
┌─────────────────────────────────┐
│         Banking Context         │
│                                 │
│  ┌──────────┐  ┌─────────────┐  │
│  │  Conta   │  │ Transferencia│  │
│  │          │◄─┤             │  │
│  │ saldo    │  │ origem_id   │  │
│  │ titular  │  │ destino_id  │  │
│  └──────────┘  └─────────────┘  │
└─────────────────────────────────┘
```

## ADR-001: Armazenamento em Memória para MVP

**Contexto**: Precisamos de persistência para o MVP.

**Decisão**: Usar dicionários Python em memória (`Dict[int, Entity]`).

**Consequências**:
- ✅ Zero dependências externas
- ✅ Simplicidade máxima para demonstração
- ❌ Dados perdidos ao reiniciar o servidor
- ❌ Não escala para múltiplos processos

**Alternativas rejeitadas**:
- PostgreSQL: overhead desnecessário para MVP
- SQLite: adiciona complexidade sem benefício imediato

**Caminho de evolução**: substituir por SQLAlchemy + PostgreSQL em produção.

# Requirements

**Stage**: Requirements
**Phase**: Inception
**Completed**: 2025-06-14

## Functional Requirements

### FR1 — Gestão de Contas
**Descrição**: O sistema deve permitir criar, listar e consultar contas bancárias.

**Critérios de aceitação**:
- Dado que envio POST /contas com titular e saldo inicial, quando a requisição é válida, então retorno 201 com os dados da conta criada
- Dado que envio GET /contas, então retorno 200 com a lista de todas as contas
- Dado que envio GET /contas/{id} com ID existente, então retorno 200 com os dados da conta
- Dado que envio GET /contas/{id} com ID inexistente, então retorno 404

### FR2 — Transferência entre Contas
**Descrição**: O sistema deve permitir realizar transferências entre duas contas distintas.

**Critérios de aceitação**:
- Dado que envio POST /transferencias com origem, destino e valor válidos, quando há saldo suficiente, então retorno 201 com status CONCLUIDA
- Dado que envio POST /transferencias com saldo insuficiente, então retorno 422
- Dado que a transferência é bem-sucedida, então o saldo da origem é debitado e o saldo do destino é creditado atomicamente
- Dado que envio POST /transferencias com conta de origem = conta de destino, então retorno 400

### FR3 — Consulta de Transferências
**Descrição**: O sistema deve permitir listar e consultar transferências realizadas.

**Critérios de aceitação**:
- Dado que envio GET /transferencias, então retorno 200 com histórico de transferências
- Dado que envio GET /transferencias/{id} com ID existente, então retorno 200 com os detalhes

## Non-Functional Requirements

### NFR1 — Validação de Dados
O sistema deve validar todos os campos de entrada e retornar erros claros (422 Unprocessable Entity).

### NFR2 — Documentação
A API deve expor documentação automática via /docs (Swagger UI).

### NFR3 — Testabilidade
Cobertura de testes ≥ 80% nos módulos de serviço e roteamento.

## Business Rules

### BR1 — Atomicidade
Uma transferência deve debitar a origem e creditar o destino na mesma operação. Se qualquer etapa falhar, nenhuma conta é alterada.

### BR2 — Valor mínimo
O valor de uma transferência deve ser maior que zero.

### BR3 — Contas distintas
Não é permitido transferir de uma conta para ela mesma.

### BR4 — Saldo não negativo
O saldo de uma conta nunca pode ficar negativo após uma transferência.

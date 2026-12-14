# User Stories

**Stage**: User Stories
**Phase**: Inception
**Completed**: 2025-06-14

## US-001 — Criar Conta Bancária

**Como** desenvolvedor integrando o sistema bancário,
**Quero** criar uma nova conta bancária via API,
**Para** que eu possa registrar titulares e gerenciar seus saldos.

### Critérios de Aceitação (BDD)

```gherkin
Dado que envio uma requisição POST /contas
  E o corpo contém {"titular": "Alice Silva", "saldo": "1000.00"}
Quando a requisição é processada
Então recebo status 201
  E o corpo contém o número único da conta
  E o campo "ativa" é verdadeiro
```

**Story points**: 2

---

## US-002 — Consultar Saldo

**Como** usuário do sistema,
**Quero** consultar o saldo e dados de uma conta,
**Para** verificar se há saldo disponível antes de uma transferência.

### Critérios de Aceitação (BDD)

```gherkin
Dado que a conta 1 existe
Quando envio GET /contas/1
Então recebo status 200
  E o corpo contém saldo, titular e número da conta
```

**Story points**: 1

---

## US-003 — Realizar Transferência

**Como** usuário do sistema,
**Quero** transferir um valor de uma conta para outra,
**Para** movimentar recursos entre titulares.

### Critérios de Aceitação (BDD)

```gherkin
Dado que a conta 1 tem saldo de R$ 1.000,00
  E a conta 2 existe
Quando envio POST /transferencias com valor 200.00
Então recebo status 201 com status "CONCLUIDA"
  E o saldo da conta 1 é R$ 800,00
  E o saldo da conta 2 é acrescido de R$ 200,00
```

**Story points**: 5

---

## US-004 — Rejeitar Transferência com Saldo Insuficiente

**Como** sistema bancário,
**Quero** recusar transferências sem saldo suficiente,
**Para** garantir integridade dos dados financeiros.

### Critérios de Aceitação (BDD)

```gherkin
Dado que a conta 1 tem saldo de R$ 100,00
Quando envio POST /transferencias com valor 500.00
Então recebo status 422
  E o saldo da conta 1 permanece R$ 100,00
```

**Story points**: 3

---

## US-005 — Consultar Histórico de Transferências

**Como** auditor do sistema,
**Quero** listar todas as transferências realizadas,
**Para** rastrear o histórico de movimentações.

### Critérios de Aceitação (BDD)

```gherkin
Dado que 3 transferências foram realizadas
Quando envio GET /transferencias
Então recebo status 200
  E o corpo contém uma lista com 3 transferências
  E cada transferência tem status, valor e timestamps
```

**Story points**: 2

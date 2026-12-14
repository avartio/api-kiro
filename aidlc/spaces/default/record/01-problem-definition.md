# Problem Definition

**Stage**: Problem Definition
**Phase**: Ideation
**Completed**: 2025-06-14

## Problem Statement

Instituições financeiras e aplicações de fintech precisam de uma forma confiável e segura de movimentar recursos entre contas bancárias. Hoje, muitos sistemas internos não possuem uma API REST padronizada para realizar essas operações, levando a integrações frágeis, inconsistências de saldo e dificuldade de auditoria.

## Problem Space

### Quem é afetado?
- Desenvolvedores que integram sistemas financeiros
- Equipes de produto que constroem aplicações de banking
- Usuários finais que realizam transferências

### Qual é o impacto?
- Saldos inconsistentes por falta de atomicidade nas transferências
- Dificuldade de rastrear o histórico de movimentações
- Ausência de validações claras (saldo insuficiente, conta inexistente)

## Success Metrics

- 100% das transferências são atômicas (ou debitam e creditam, ou nenhum dos dois)
- Tempo de resposta < 500ms para operações de transferência
- Cobertura de testes ≥ 80%

## Assumptions & Open Questions

- [assumption] O sistema usará armazenamento em memória para o MVP
- [assumption] Não há autenticação/autorização no MVP
- [Q1] Qual o volume esperado de transações por segundo?

## Sources

- [desc] Descrição inicial do projeto fornecida pelo usuário

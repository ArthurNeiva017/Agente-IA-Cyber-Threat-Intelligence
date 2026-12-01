
# ADR-003 — Agent Orchestration

## Status

Accepted.

## Decision

Utilizar LangGraph como framework de orquestração
do Agent Harness e Agent Loop.

## Rationale

- Gerenciamento explícito de estado.
- Fluxos condicionais.
- Controle de execução.
- Integração com modelos e ferramentas.
- Possibilidade de checkpoints.
- Suporte à implementação de Human in the Loop.

## Consequences

Os fluxos devem possuir condições explícitas
de encerramento e limites de execução.


# ADR-006 — Production Deployment

## Status

Proposed — pending infrastructure validation.

## Decision

Utilizar o Hetzner GEX45 como referência inicial
para hospedar a plataforma e o agente.

## Infrastructure

- Dedicated GPU server.
- Ubuntu Server.
- Docker Compose.
- Nginx.
- HTTPS.
- Private container networks.
- External backups.

## Rationale

- Previsibilidade de custos.
- Compartilhamento de infraestrutura.
- GPU dedicada para inferência.
- Menor complexidade operacional.

## Consequences

Uma falha no servidor poderá interromper
simultaneamente a plataforma e o agente.

A implantação requer testes de capacidade,
segurança e recuperação.

## Budget

Orçamento preliminar:
R$ 1.500 a R$ 2.500 por mês.

O valor não representa uma cotação confirmada.


# ADR-001 — Modular Monolith

## Status

Accepted for initial development.

## Context

O agente possui múltiplos módulos especializados,
mas será desenvolvido inicialmente por uma equipe
reduzida e implantado em um único servidor.

## Decision

Utilizar arquitetura de monólito modular com
serviços auxiliares independentes.

## Alternatives

- Traditional Monolith.
- Microservices.
- Modular Monolith.

## Rationale

- Menor complexidade operacional.
- Separação de responsabilidades.
- Facilidade de testes.
- Facilidade de implantação.
- Possibilidade de evolução futura.

## Consequences

Os módulos devem preservar limites claros e
evitar dependências circulares.

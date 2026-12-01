
# ADR-002 — Self-Hosted LLM

## Status

Accepted for initial development.

## Context

O projeto precisa evitar custos por tokens e
manter controle sobre a infraestrutura de IA.

## Decision

Utilizar Ollama com modelos abertos.

Modelo principal de referência: Qwen 3.5 9B.
Modelo alternativo: Qwen 3.5 4B.
Embeddings: BGE-M3.

## Rationale

- Independência de APIs proprietárias.
- Controle da infraestrutura.
- Previsibilidade de custos.
- Possibilidade de execução local.
- Abstração através de BaseLLMProvider.

## Consequences

A empresa será responsável pela infraestrutura
de inferência e sua operação.

A seleção definitiva dos modelos dependerá de
benchmarks e avaliações de qualidade.

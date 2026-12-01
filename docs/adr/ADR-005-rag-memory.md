
# ADR-005 — RAG and Memory

## Status

Accepted as reference architecture.

## Decision

- BGE-M3 for embeddings.
- Qdrant for vector retrieval.
- SQLite for development memory.
- PostgreSQL for production memory.
- Redis for cache when required.

## Rationale

- Separação entre conhecimento e conversação.
- Recuperação semântica de documentos.
- Persistência estruturada.
- Controle sobre os dados armazenados.

## Consequences

A memória não deverá ser confundida com RAG.

Os dados de clientes deverão possuir controle
de acesso e isolamento obrigatório.

Redis será introduzido quando houver necessidade
comprovada de cache ou coordenação.

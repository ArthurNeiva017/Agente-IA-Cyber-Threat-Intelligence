
# Architecture Overview

## Architecture Style

Modular Monolith with Independent Infrastructure Services.

## Application Interfaces

- Command Line Interface.
- Streamlit Test Interface.
- FastAPI REST Interface.
- SSE Streaming Interface.

## Agent Core

- LangGraph Agent Harness.
- Agent State.
- Agent Loop.
- Skill Router.
- Tool Registry.
- Tool Executor.
- Context Management.

## Intelligence Layer

- Data Normalization.
- Entity Extraction.
- Deduplication.
- Intelligence Correlation.
- Evidence Provenance.
- Confidence Assessment.

## Knowledge Layer

- Short-term Memory.
- Persistent Memory.
- Retrieval-Augmented Generation.
- Vector Database.
- Document Ingestion.

## Integration Layer

- Ollama Provider.
- CTI APIs.
- RSS Collectors.
- Public Intelligence Datasets.
- MCP Servers and Clients.

## Infrastructure

- Docker Compose.
- PostgreSQL.
- Redis.
- Qdrant.
- Nginx.
- Prometheus.
- Grafana.

## Deployment

Plataforma Threat Intel Hub e CTI AI Agent
executados em containers independentes no
mesmo servidor de referência Hetzner GEX45.


# CTI AI Agent

Self-hosted Cyber Threat Intelligence AI Agent.

## Overview

Agente especializado em coleta, análise,
enriquecimento e correlação de inteligência
sobre ameaças cibernéticas.

Desenvolvido para integração com a plataforma
Threat Intel Hub.

## Planned Features

- Agent Harness and Agent Loop.
- CTI Skills and Tools.
- Ransomware Intelligence.
- Vulnerability Intelligence.
- Threat Actor Intelligence.
- IOC Enrichment.
- MITRE ATT&CK and D3FEND.
- Cybersecurity RSS.
- Memory.
- RAG.
- MCP.
- Intelligence Reporting.

## Requirements

- Python 3.12+
- Git
- Ollama
- NVIDIA GPU recommended

## Models

- qwen3.5:9b
- qwen3.5:4b
- bge-m3

## Development Setup

    python -m venv .venv
    pip install -r requirements.txt

Configure the environment using .env.example.

## Run

    python main.py

## Tests

    python -m pytest

## Code Quality

    python -m ruff check app interfaces tests
    python -m ruff format --check app interfaces tests

## Documentation

- AGENTS.md
- CONTEXT.md
- SECURITY.md
- docs/architecture/
- docs/requirements/
- docs/adr/
- docs/integrations/
- docs/roadmap.md

## Production

- Hetzner GEX45 reference server.
- Ubuntu Server.
- Docker Compose.
- FastAPI.
- Nginx.
- HTTPS.
- 24/7 operation.

## Status

Under development.

Current stage: 04 of 43.

## License

To be defined by the project owner.

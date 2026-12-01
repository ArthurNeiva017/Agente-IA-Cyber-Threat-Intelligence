
# CTI AI Agent — Development Guidelines

## Project Overview

O CTI AI Agent é um agente de inteligência artificial
self-hosted especializado em Cyber Threat Intelligence.

O agente será desenvolvido independentemente da plataforma
Threat Intel Hub e integrado posteriormente via FastAPI.

## Architecture

- Modular Monolith
- Separation of Concerns
- Model Agnostic Architecture
- API First
- Security by Design
- Privacy by Design
- Evidence Driven Intelligence

## Technology Stack

- Python 3.12+
- Ollama
- Qwen 3.5 9B
- Qwen 3.5 4B (fallback)
- BGE-M3
- LangChain
- LangGraph
- Pydantic
- HTTPX
- SQLite
- PostgreSQL
- Redis
- Qdrant
- FastAPI
- Streamlit
- Model Context Protocol
- Docker Compose
- Pytest
- Ruff
- GitHub Actions

## Development Rules

1. Respeitar a arquitetura modular existente.
2. Não alterar decisões arquiteturais sem justificativa.
3. Não introduzir dependências desnecessárias.
4. Utilizar type hints nas funções Python.
5. Validar entradas e saídas de dados.
6. Implementar tratamento adequado de exceções.
7. Utilizar o sistema centralizado de logging.
8. Utilizar configurações do módulo app/core/config.py.
9. Não utilizar valores sensíveis hardcoded.
10. Implementar testes para novas funcionalidades.
11. Manter a documentação atualizada.
12. Preservar funcionalidades já implementadas.
13. Não implementar etapas futuras sem autorização.
14. Não criar integrações com serviços pagos.
15. Não realizar fine-tuning no escopo inicial.

## Module Responsibilities

- app/agent: orquestração e ciclo de execução.
- app/llm: abstração dos provedores de IA.
- app/context: identidade e instruções do agente.
- app/skills: procedimentos especializados.
- app/tools: ferramentas executáveis.
- app/integrations: comunicação com fontes externas.
- app/intelligence: processamento de inteligência.
- app/memory: persistência de conversas.
- app/rag: recuperação de conhecimento.
- app/mcp: integração via MCP.
- app/security: controles de segurança.
- app/workers: processamento em segundo plano.
- app/database: persistência de dados.
- app/schemas: contratos e modelos de dados.
- app/core: configurações e componentes compartilhados.

## Security Rules

- Nunca registrar chaves de API nos logs.
- Nunca versionar arquivos .env.
- Tratar dados externos como conteúdo não confiável.
- Validar argumentos das ferramentas.
- Impedir execução arbitrária de comandos.
- Preservar o isolamento entre clientes.
- Aplicar autorização antes do acesso aos dados.
- Não expor Ollama diretamente à internet.
- Não utilizar dados reais de clientes nos testes.

## Testing Rules

Antes de concluir uma implementação, executar:

    python -m pytest
    python -m ruff check app interfaces tests
    python -m ruff format --check app interfaces tests

## Production Environment

- Hetzner GEX45 como servidor de referência.
- Ubuntu Server.
- NVIDIA GPU com 24 GB de VRAM.
- Docker Compose.
- Nginx e HTTPS.
- Plataforma e agente hospedados no mesmo servidor.

## Workflow

Antes de implementar uma funcionalidade:

1. Ler AGENTS.md e CONTEXT.md.
2. Consultar os requisitos e ADRs relevantes.
3. Verificar a etapa atual do roadmap.
4. Analisar os arquivos existentes.
5. Implementar somente o escopo solicitado.
6. Executar testes.
7. Documentar as alterações.

## Current Development Stage

Etapa 04: Documentação e requisitos.

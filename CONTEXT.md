
# CTI AI Agent — Project Context

## Product

CTI AI Agent

## Platform

Threat Intel Hub

## Description

Agente de inteligência artificial especializado em
Cyber Threat Intelligence, desenvolvido para auxiliar
analistas na coleta, análise, correlação e produção
de inteligência sobre ameaças cibernéticas.

## Problem Statement

Analistas de CTI precisam consultar múltiplas fontes
de inteligência, correlacionar informações manualmente
e produzir relatórios técnicos e executivos.

A fragmentação dessas informações aumenta o tempo
necessário para realizar investigações e análises.

## Proposed Solution

Desenvolver um agente de inteligência artificial
capaz de consultar ferramentas especializadas,
recuperar conhecimentos, correlacionar evidências
e produzir respostas fundamentadas.

## Target Users

- Analistas de Cyber Threat Intelligence.
- Analistas de Segurança da Informação.
- Equipes de SOC.
- Equipes de Threat Hunting.
- Gestores de segurança.
- Executivos.

## Intelligence Capabilities

- Ransomware Intelligence.
- Vulnerability Intelligence.
- Threat Actor Intelligence.
- Malware Intelligence.
- IOC Enrichment.
- Defensive Intelligence.
- Cybersecurity News Intelligence.
- Threat Hunting.
- OSINT.
- Brand Protection.
- Intelligence Reporting.

## Analytical Frameworks

- MITRE ATT&CK.
- MITRE D3FEND.
- Diamond Model.
- Cyber Kill Chain.
- MISP Galaxy.
- STIX 2.1, quando aplicável.

## Agent Components

- Agent Harness.
- Agent Loop.
- Context.
- Skills.
- Tools.
- Memory.
- RAG.
- MCP.
- Intelligence Processing.
- Security and Guardrails.

## Intelligence Sources

- Ransomware.live.
- RansomFeed.
- HackerFeeds.
- NIST NVD.
- CISA KEV.
- CVE Feed.io.
- CTI Watch.
- MITRE ATT&CK.
- MITRE D3FEND.
- MISP Galaxy.
- AlienVault OTX.
- Cybersecurity RSS feeds.

## Cost Constraints

- Utilizar modelos executados localmente.
- Priorizar tecnologias de código aberto.
- Utilizar APIs gratuitas e autorizadas.
- Não depender de serviços pagos de inferência.
- Manter custo previsível de infraestrutura.

## Platform Integration

O agente será desenvolvido em um repositório
independente da plataforma Threat Intel Hub.

A plataforma utiliza Node.js, JavaScript e SQLite.

A integração ocorrerá por meio de FastAPI,
com suporte planejado a streaming SSE.

## Deployment

A infraestrutura de referência será o Hetzner GEX45.

Inicialmente, a plataforma e o agente serão
hospedados no mesmo servidor dedicado.

A contratação dependerá dos testes de desempenho,
dos requisitos empresariais e da cotação final.

## Out of Scope

- Fine-tuning na primeira versão.
- Ataques cibernéticos autônomos.
- Execução arbitrária de código pelo modelo.
- Integrações pagas sem aprovação.
- Ações externas sensíveis sem autorização humana.

## Development Status

Etapas concluídas:

- 01: Configuração do ambiente.
- 02: Instalação e benchmark dos modelos.
- 03: Arquitetura modular.

Etapa atual:

- 04: Documentação e requisitos.

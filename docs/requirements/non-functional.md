
# Non-Functional Requirements

| ID | Category | Requirement |
|---|---|---|
| RNF-001 | Performance | Utilizar aceleração GPU quando disponível. |
| RNF-002 | Performance | Medir latência e tokens por segundo. |
| RNF-003 | Performance | Utilizar streaming de respostas. |
| RNF-004 | Performance | Implementar cache de consultas. |
| RNF-005 | Performance | Limitar consumo de recursos. |
| RNF-006 | Availability | Permitir operação contínua 24/7. |
| RNF-007 | Availability | Reiniciar serviços após falhas. |
| RNF-008 | Reliability | Tratar indisponibilidade de APIs. |
| RNF-009 | Reliability | Aplicar timeouts e retries limitados. |
| RNF-010 | Reliability | Evitar ciclos infinitos de execução. |
| RNF-011 | Security | Proteger credenciais e segredos. |
| RNF-012 | Security | Aplicar autenticação e autorização. |
| RNF-013 | Security | Implementar isolamento entre clientes. |
| RNF-014 | Security | Proteger contra Prompt Injection. |
| RNF-015 | Security | Validar argumentos das ferramentas. |
| RNF-016 | Security | Utilizar comunicação protegida. |
| RNF-017 | Maintainability | Utilizar arquitetura modular. |
| RNF-018 | Maintainability | Utilizar documentação atualizada. |
| RNF-019 | Maintainability | Implementar testes automatizados. |
| RNF-020 | Maintainability | Utilizar configurações centralizadas. |
| RNF-021 | Portability | Executar em Windows e Linux. |
| RNF-022 | Portability | Utilizar Docker em produção. |
| RNF-023 | Portability | Permitir substituição do modelo. |
| RNF-024 | Scalability | Suportar múltiplas sessões isoladas. |
| RNF-025 | Scalability | Permitir expansão da infraestrutura. |
| RNF-026 | Observability | Implementar logs estruturados. |
| RNF-027 | Observability | Monitorar CPU, RAM e GPU. |
| RNF-028 | Observability | Monitorar falhas e latência. |
| RNF-029 | Privacy | Minimizar dados pessoais. |
| RNF-030 | Privacy | Aplicar políticas de retenção. |
| RNF-031 | Cost | Evitar dependências de APIs pagas. |
| RNF-032 | Cost | Priorizar componentes gratuitos. |
| RNF-033 | Quality | Fundamentar respostas em evidências. |
| RNF-034 | Quality | Informar incertezas e limitações. |
| RNF-035 | Quality | Avaliar precisão das respostas. |
| RNF-036 | Recovery | Implementar backups externos. |
| RNF-037 | Recovery | Validar procedimentos de restauração. |
| RNF-038 | Compatibility | Integrar com Node.js via HTTP. |
| RNF-039 | Compliance | Respeitar licenças e termos de uso. |
| RNF-040 | Auditability | Preservar rastreabilidade das análises. |

## Preliminary Performance Targets

Os seguintes valores são metas iniciais propostas,
sujeitas à revisão após benchmarks:

- Contexto inicial: 4096 tokens.
- Timeout inicial do LLM: 180 segundos.
- Limite inicial do Agent Loop: 5 iterações.
- Limite inicial de ferramentas: 10 chamadas por execução.
- Testes de concorrência: 1, 3, 5 e 10 usuários.
- Cobertura de testes unitários: meta inicial de 80%.

Metas de latência, disponibilidade e recuperação
deverão ser definidas antes da homologação.

Operação 24/7 não representa garantia de
disponibilidade ininterrupta ou alta disponibilidade.

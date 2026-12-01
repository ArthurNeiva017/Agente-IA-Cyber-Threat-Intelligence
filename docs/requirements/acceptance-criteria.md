
# Acceptance Criteria

## Agent Core

- AC-001: Inicializar sem erros.
- AC-002: Receber uma solicitação válida.
- AC-003: Gerenciar o estado da execução.
- AC-004: Encerrar o loop dentro dos limites.
- AC-005: Tratar falhas do modelo.

## Tools and Integrations

- AC-006: Selecionar a ferramenta apropriada.
- AC-007: Validar argumentos antes da execução.
- AC-008: Consultar fontes externas autorizadas.
- AC-009: Tratar falhas sem interromper todo o agente.
- AC-010: Preservar referências e procedência.

## Intelligence

- AC-011: Identificar registros duplicados.
- AC-012: Correlacionar entidades relacionadas.
- AC-013: Diferenciar fatos de hipóteses.
- AC-014: Informar dados indisponíveis.
- AC-015: Apresentar evidências verificáveis.

## Memory and RAG

- AC-016: Recuperar documentos relevantes.
- AC-017: Preservar a origem dos documentos.
- AC-018: Manter conversações autorizadas.
- AC-019: Isolar dados de clientes diferentes.
- AC-020: Respeitar políticas de retenção.

## Security

- AC-021: Rejeitar acessos não autorizados.
- AC-022: Impedir execução de ferramentas não permitidas.
- AC-023: Resistir aos cenários definidos de Prompt Injection.
- AC-024: Impedir acesso cruzado entre clientes nos testes.
- AC-025: Não expor segredos em logs ou respostas.

## Platform Integration

- AC-026: Disponibilizar endpoint de chat.
- AC-027: Transmitir respostas via SSE.
- AC-028: Integrar com o backend Node.js.
- AC-029: Preservar identificação da sessão.
- AC-030: Tratar erros de comunicação.

## Production

- AC-031: Executar através de Docker Compose.
- AC-032: Utilizar domínio e HTTPS.
- AC-033: Reiniciar serviços após falhas.
- AC-034: Disponibilizar métricas de monitoramento.
- AC-035: Restaurar dados a partir de backup.
- AC-036: Validar desempenho sob carga.
- AC-037: Operar dentro do orçamento aprovado.

## Validation Rules

Um critério somente poderá ser marcado como
validado após execução do teste correspondente.

Os resultados deverão registrar:

- Data da execução.
- Ambiente.
- Versão da aplicação.
- Versão do modelo.
- Resultado esperado.
- Resultado obtido.
- Evidências.
- Limitações identificadas.

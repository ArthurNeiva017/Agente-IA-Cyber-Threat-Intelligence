
# CTI AI Agent — Security Policy

## Security Principles

- Security by Design.
- Privacy by Design.
- Least Privilege.
- Defense in Depth.
- Zero Trust principles.
- Human in the Loop.
- Data Isolation.
- Auditability.

## Secrets Management

- Armazenar segredos em variáveis de ambiente.
- Não versionar arquivos .env.
- Não registrar segredos nos logs.
- Utilizar credenciais independentes por serviço.
- Rotacionar credenciais quando necessário.

## Data Protection

- Proteger informações de clientes.
- Restringir acesso conforme autorização.
- Isolar conversas e documentos por cliente.
- Utilizar criptografia em trânsito.
- Proteger backups e dados armazenados.
- Definir políticas de retenção e descarte.
- Minimizar a coleta de dados pessoais.

## LLM Security

- Tratar respostas do modelo como não confiáveis.
- Não utilizar o modelo como mecanismo de autorização.
- Separar instruções de conteúdos recuperados.
- Proteger contra Prompt Injection.
- Validar saídas estruturadas.
- Não permitir execução arbitrária de código.
- Limitar iterações e chamadas de ferramentas.

## External Sources

- Utilizar fontes autorizadas.
- Respeitar limites e termos de uso.
- Validar dados recebidos.
- Implementar timeouts e limites de tamanho.
- Preservar a procedência das evidências.
- Não transmitir dados de clientes sem autorização.

## Tool Security

- Utilizar registro explícito de ferramentas.
- Validar argumentos antes da execução.
- Aplicar autorização no backend.
- Restringir operações externas.
- Exigir aprovação para ações sensíveis.
- Impedir requisições a destinos não autorizados.
- Implementar proteção contra SSRF.

## RAG Security

- Validar documentos antes da indexação.
- Preservar identificação e origem dos documentos.
- Aplicar filtros obrigatórios de autorização.
- Isolar dados entre clientes.
- Tratar documentos recuperados como dados.
- Não executar instruções encontradas em documentos.

## Infrastructure Security

- Expor somente serviços necessários.
- Utilizar HTTPS.
- Configurar firewall.
- Restringir acesso administrativo via SSH.
- Não expor Ollama publicamente.
- Não expor bancos de dados publicamente.
- Utilizar redes Docker privadas.
- Executar serviços com privilégios mínimos.
- Manter backups externos protegidos.
- Aplicar atualizações de segurança.

## Logging and Audit

Registrar, quando apropriado:

- Identificador da requisição.
- Identificador do usuário.
- Identificador do cliente.
- Ferramentas executadas.
- Fontes consultadas.
- Falhas de execução.
- Violações de políticas.
- Tempo de processamento.

Não registrar:

- Senhas.
- Chaves de API.
- Tokens de autenticação.
- Dados sensíveis desnecessários.
- Conteúdo integral de conversas privadas.

## Vulnerability Reporting

Vulnerabilidades identificadas no projeto devem
ser comunicadas de forma privada à equipe
responsável pela segurança.

## Implementation Status

Este documento estabelece requisitos de segurança.

A existência desta política não significa que todos
os controles estejam implementados ou validados.

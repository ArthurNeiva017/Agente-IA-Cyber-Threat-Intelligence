
# Intelligence Sources Catalog

## Primary Sources

| ID | Source | Category | Integration Status |
|---|---|---|---|
| SRC-001 | Ransomware.live | Ransomware | Pending validation |
| SRC-002 | RansomFeed | Ransomware | Pending validation |
| SRC-003 | HackerFeeds | Threat Intelligence | Conditional |
| SRC-004 | NIST NVD | Vulnerabilities | Pending validation |
| SRC-005 | CISA KEV | Exploitation | Pending validation |
| SRC-006 | CVE Feed.io | Vulnerabilities | Pending validation |
| SRC-007 | CTI Watch | Threat Intelligence | Pending validation |
| SRC-008 | MITRE ATT&CK | Adversary Intelligence | Pending validation |
| SRC-009 | MITRE D3FEND | Defensive Intelligence | Pending validation |
| SRC-010 | MISP Galaxy | Threat Actors | Pending validation |
| SRC-011 | AlienVault OTX | IOC Intelligence | Pending validation |

## Candidate RSS Sources

- CybersecurityNews
- The Hacker News
- BleepingComputer
- SecurityWeek
- Dark Reading
- The Record
- KrebsOnSecurity
- Help Net Security
- Infosecurity Magazine
- HackRead
- Security Affairs
- SANS Internet Storm Center
- Microsoft Security Blog
- Google Threat Intelligence
- Cisco Talos
- Unit 42
- Securelist
- WeLiveSecurity
- Sophos X-Ops
- CISA Cybersecurity Advisories

## Integration Rules

- Priorizar acesso gratuito e autorizado.
- Respeitar os limites das requisições.
- Implementar cache quando permitido.
- Identificar a fonte original dos dados.
- Registrar timestamps de coleta.
- Preservar referências e URLs.
- Normalizar formatos de dados.
- Identificar duplicidades.
- Não considerar fontes agregadoras como
  evidências independentes automaticamente.
- Não contornar autenticação ou planos pagos.

## Validation Checklist Per Source

- Documentação oficial.
- Endpoint ou mecanismo de acesso.
- Autenticação.
- Limites de requisições.
- Licença dos dados.
- Permissão de uso empresarial.
- Permissão de armazenamento.
- Permissão de redistribuição.
- Cobertura dos dados.
- Frequência de atualização.
- Estratégia de tratamento de falhas.

## HackerFeeds

Somente recursos gratuitos e autorizados serão
utilizados.

Caso o acesso programático gratuito não esteja
disponível, a integração será desabilitada.

## Source Failure Policy

Uma fonte indisponível não deve interromper
todo o funcionamento do agente.

O agente deverá informar limitações de cobertura
e evitar apresentar ausência de dados como
ausência comprovada de uma ameaça.

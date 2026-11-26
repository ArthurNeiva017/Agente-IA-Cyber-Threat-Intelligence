class CTIAgentError(Exception):
    """Exceção base do CTI AI Agent."""


class ConfigurationError(CTIAgentError):
    """Erro de configuração."""


class LLMProviderError(CTIAgentError):
    """Erro no provedor do modelo."""


class ModelNotAvailableError(LLMProviderError):
    """Modelo indisponível."""


class IntegrationError(CTIAgentError):
    """Erro de integração externa."""


class ToolExecutionError(CTIAgentError):
    """Erro durante a execução de uma ferramenta."""


class SkillError(CTIAgentError):
    """Erro no sistema de Skills."""


class MemoryError(CTIAgentError):
    """Erro no sistema de memória."""


class RAGError(CTIAgentError):
    """Erro no sistema RAG."""


class AgentSecurityError(CTIAgentError):
    """Violação de uma política de segurança."""

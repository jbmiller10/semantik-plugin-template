"""Agent plugin template.

An agent provides LLM-powered capabilities.

Instructions:
1. Rename PLUGIN_ID to your agent name
2. Implement execute() to call your LLM and yield responses
3. Update get_capabilities() and supported_use_cases()
"""

from typing import ClassVar, Any, AsyncIterator
from datetime import datetime, timezone
import uuid


class MyAgent:
    """Agent using structural typing.

    No semantik imports required - uses protocol-based plugin system.
    """

    # Required class variables - CHANGE THESE
    PLUGIN_ID: ClassVar[str] = "my-agent"
    PLUGIN_TYPE: ClassVar[str] = "agent"
    PLUGIN_VERSION: ClassVar[str] = "1.0.0"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        """Initialize with optional configuration."""
        self._config = config or {}
        self._api_key = self._config.get("api_key")
        self._model = self._config.get("model", "default-model")

    async def execute(
        self,
        prompt: str,
        *,
        context: dict[str, Any] | None = None,
        system_prompt: str | None = None,
        tools: list[str] | None = None,
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        session_id: str | None = None,
        stream: bool = True,
    ) -> AsyncIterator[dict[str, Any]]:
        """Execute the agent and stream responses.

        Args:
            prompt: User prompt to process.
            context: Runtime context with request/user/collection info.
            system_prompt: Optional system prompt override.
            tools: Names of available tools.
            model: Model identifier.
            temperature: Sampling temperature.
            max_tokens: Maximum output tokens.
            session_id: Session ID for conversation continuity.
            stream: Whether to stream partial responses.

        Yields:
            AgentMessageDict dictionaries.
        """
        # TODO: Implement actual LLM call

        # Build context from retrieved chunks if available
        context_text = ""
        if context and context.get("retrieved_chunks"):
            chunks = context["retrieved_chunks"]
            context_text = "\n\n".join(c.get("content", "") for c in chunks)

        # Placeholder response
        response = f"Response to: {prompt}"
        if context_text:
            response = f"Based on context, {response}"

        # Yield response message
        yield {
            "id": str(uuid.uuid4()),
            "role": "assistant",  # user, assistant, system, tool_call, tool_result, error
            "type": "text",       # text, thinking, tool_use, tool_output, partial, final, error
            "content": response,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "is_partial": False,
            "sequence_number": 0,
        }

    @classmethod
    def get_capabilities(cls) -> dict[str, Any]:
        """Declare agent capabilities.

        Returns:
            AgentCapabilitiesDict.
        """
        return {
            "supports_streaming": True,
            "supports_tools": False,
            "supports_sessions": True,
            "supports_extended_thinking": False,
            "max_context_tokens": 100000,
            "max_output_tokens": 4096,
            "supported_models": ["default-model"],
            "default_model": "default-model",
        }

    @classmethod
    def supported_use_cases(cls) -> list[str]:
        """List supported use cases.

        Returns:
            List of use case strings.
        """
        # Valid: hyde, query_expansion, query_understanding, summarization,
        # reranking, answer_synthesis, tool_use, agentic_search, reasoning,
        # assistant, code_generation, data_analysis
        return ["assistant", "summarization"]

    @classmethod
    def get_manifest(cls) -> dict[str, Any]:
        """Return plugin metadata for discovery and UI.

        Returns:
            PluginManifestDict.
        """
        return {
            "id": cls.PLUGIN_ID,
            "type": cls.PLUGIN_TYPE,
            "version": cls.PLUGIN_VERSION,
            "display_name": "My Agent",
            "description": "Custom AI agent",
            "capabilities": cls.get_capabilities(),
        }

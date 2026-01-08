"""Contract tests for agent plugins.

Usage:
    class TestMyAgent(AgentContractMixin):
        @pytest.fixture
        def plugin_class(self):
            return MyAgent
"""

from __future__ import annotations

import inspect
from typing import Any

import pytest

from tests.contract.base import BaseContractMixin

# Valid message roles
VALID_ROLES = {"user", "assistant", "system", "tool_call", "tool_result", "error"}

# Valid message types
VALID_TYPES = {
    "text", "thinking", "tool_use", "tool_output",
    "partial", "final", "error", "metadata"
}

# Valid use cases
VALID_USE_CASES = {
    "hyde", "query_expansion", "query_understanding", "summarization",
    "reranking", "answer_synthesis", "tool_use", "agentic_search",
    "reasoning", "assistant", "code_generation", "data_analysis"
}


class AgentContractMixin(BaseContractMixin):
    """Contract tests for agent plugins.

    Agent plugins must implement:
    - execute(prompt, *, context=None, ...) -> AsyncIterator[dict]
    - get_capabilities() -> dict
    - supported_use_cases() -> list[str]
    """

    def test_plugin_type_is_agent(self, plugin_class: type) -> None:
        """PLUGIN_TYPE must be 'agent'."""
        assert plugin_class.PLUGIN_TYPE == "agent", (
            f"Expected PLUGIN_TYPE 'agent', got '{plugin_class.PLUGIN_TYPE}'"
        )

    # =========================================================================
    # execute() Tests
    # =========================================================================

    def test_has_execute_method(self, plugin_class: type) -> None:
        """Agent plugin must have execute method."""
        assert hasattr(plugin_class, "execute"), "Missing execute method"

    def test_execute_is_async_generator(self, plugin_class: type) -> None:
        """execute() must be an async generator."""
        method = getattr(plugin_class, "execute")
        assert inspect.isasyncgenfunction(method), "execute() must be an async generator"

    @pytest.mark.asyncio
    async def test_execute_yields_dicts(
        self, plugin_instance: Any, sample_query: str
    ) -> None:
        """execute() must yield dictionaries."""
        async for message in plugin_instance.execute(sample_query):
            assert isinstance(message, dict), "execute() must yield dictionaries"
            break  # Only check first message

    @pytest.mark.asyncio
    async def test_execute_message_has_id(
        self, plugin_instance: Any, sample_query: str
    ) -> None:
        """Each message must have 'id' key."""
        async for message in plugin_instance.execute(sample_query):
            assert "id" in message, "Message missing 'id' key"
            assert isinstance(message["id"], str), "Message id must be a string"
            break

    @pytest.mark.asyncio
    async def test_execute_message_has_role(
        self, plugin_instance: Any, sample_query: str
    ) -> None:
        """Each message must have valid 'role' key."""
        async for message in plugin_instance.execute(sample_query):
            assert "role" in message, "Message missing 'role' key"
            assert message["role"] in VALID_ROLES, (
                f"Invalid role '{message['role']}'. Must be one of: {VALID_ROLES}"
            )
            break

    @pytest.mark.asyncio
    async def test_execute_message_has_type(
        self, plugin_instance: Any, sample_query: str
    ) -> None:
        """Each message must have valid 'type' key."""
        async for message in plugin_instance.execute(sample_query):
            assert "type" in message, "Message missing 'type' key"
            assert message["type"] in VALID_TYPES, (
                f"Invalid type '{message['type']}'. Must be one of: {VALID_TYPES}"
            )
            break

    @pytest.mark.asyncio
    async def test_execute_message_has_content(
        self, plugin_instance: Any, sample_query: str
    ) -> None:
        """Each message must have 'content' key."""
        async for message in plugin_instance.execute(sample_query):
            assert "content" in message, "Message missing 'content' key"
            assert isinstance(message["content"], str), "Message content must be a string"
            break

    @pytest.mark.asyncio
    async def test_execute_message_has_timestamp(
        self, plugin_instance: Any, sample_query: str
    ) -> None:
        """Each message must have 'timestamp' key."""
        async for message in plugin_instance.execute(sample_query):
            assert "timestamp" in message, "Message missing 'timestamp' key"
            assert isinstance(message["timestamp"], str), "Timestamp must be a string"
            break

    @pytest.mark.asyncio
    async def test_execute_with_context(
        self, plugin_instance: Any, sample_query: str
    ) -> None:
        """execute() should accept context parameter."""
        context = {"retrieved_chunks": [{"content": "test context"}]}
        count = 0
        async for _ in plugin_instance.execute(sample_query, context=context):
            count += 1
            if count >= 1:
                break
        assert count >= 1, "execute() should yield at least one message"

    @pytest.mark.asyncio
    async def test_execute_with_kwargs(
        self, plugin_instance: Any, sample_query: str
    ) -> None:
        """execute() should accept various optional parameters."""
        count = 0
        async for _ in plugin_instance.execute(
            sample_query,
            system_prompt="You are a helpful assistant.",
            temperature=0.7,
            max_tokens=100,
        ):
            count += 1
            if count >= 1:
                break
        # Should not raise

    # =========================================================================
    # get_capabilities() Tests
    # =========================================================================

    def test_has_get_capabilities(self, plugin_class: type) -> None:
        """Agent plugin must have get_capabilities class method."""
        assert hasattr(plugin_class, "get_capabilities"), "Missing get_capabilities method"

    def test_get_capabilities_returns_dict(self, plugin_class: type) -> None:
        """get_capabilities() must return a dictionary."""
        capabilities = plugin_class.get_capabilities()
        assert isinstance(capabilities, dict), "get_capabilities() must return a dict"

    def test_capabilities_has_supports_streaming(self, plugin_class: type) -> None:
        """Capabilities should include supports_streaming."""
        capabilities = plugin_class.get_capabilities()
        assert "supports_streaming" in capabilities, "Missing supports_streaming capability"
        assert isinstance(capabilities["supports_streaming"], bool), (
            "supports_streaming must be a boolean"
        )

    def test_capabilities_has_supports_tools(self, plugin_class: type) -> None:
        """Capabilities should include supports_tools."""
        capabilities = plugin_class.get_capabilities()
        assert "supports_tools" in capabilities, "Missing supports_tools capability"
        assert isinstance(capabilities["supports_tools"], bool), (
            "supports_tools must be a boolean"
        )

    # =========================================================================
    # supported_use_cases() Tests
    # =========================================================================

    def test_has_supported_use_cases(self, plugin_class: type) -> None:
        """Agent plugin must have supported_use_cases class method."""
        assert hasattr(plugin_class, "supported_use_cases"), "Missing supported_use_cases method"

    def test_supported_use_cases_returns_list(self, plugin_class: type) -> None:
        """supported_use_cases() must return a list."""
        result = plugin_class.supported_use_cases()
        assert isinstance(result, list), "supported_use_cases() must return a list"

    def test_supported_use_cases_contains_strings(self, plugin_class: type) -> None:
        """supported_use_cases() must return a list of strings."""
        result = plugin_class.supported_use_cases()
        for i, item in enumerate(result):
            assert isinstance(item, str), f"Use case {i} must be a string"

    def test_supported_use_cases_are_valid(self, plugin_class: type) -> None:
        """supported_use_cases() should return known use cases."""
        result = plugin_class.supported_use_cases()
        for use_case in result:
            assert use_case in VALID_USE_CASES, (
                f"Unknown use case '{use_case}'. Valid: {VALID_USE_CASES}"
            )

    def test_supported_use_cases_not_empty(self, plugin_class: type) -> None:
        """Agent should support at least one use case."""
        result = plugin_class.supported_use_cases()
        assert len(result) > 0, "Agent should support at least one use case"

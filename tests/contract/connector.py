"""Contract tests for connector plugins.

Usage:
    class TestMyConnector(ConnectorContractMixin):
        @pytest.fixture
        def plugin_class(self):
            return MyConnector
"""

from __future__ import annotations

import inspect
from typing import Any

import pytest

from tests.contract.base import BaseContractMixin


class ConnectorContractMixin(BaseContractMixin):
    """Contract tests for connector plugins.

    Connectors must implement:
    - authenticate() -> bool
    - load_documents(source_id: int | None = None) -> AsyncIterator[dict]
    - get_config_fields() -> list[dict]
    - get_secret_fields() -> list[dict]
    """

    def test_plugin_type_is_connector(self, plugin_class: type) -> None:
        """PLUGIN_TYPE must be 'connector'."""
        assert plugin_class.PLUGIN_TYPE == "connector", (
            f"Expected PLUGIN_TYPE 'connector', got '{plugin_class.PLUGIN_TYPE}'"
        )

    # =========================================================================
    # authenticate() Tests
    # =========================================================================

    def test_has_authenticate_method(self, plugin_class: type) -> None:
        """Connector must have authenticate method."""
        assert hasattr(plugin_class, "authenticate"), "Missing authenticate method"

    def test_authenticate_is_async(self, plugin_class: type) -> None:
        """authenticate() must be an async method."""
        method = getattr(plugin_class, "authenticate")
        assert inspect.iscoroutinefunction(method), "authenticate() must be async"

    @pytest.mark.asyncio
    async def test_authenticate_returns_bool(self, plugin_instance: Any) -> None:
        """authenticate() must return a boolean."""
        result = await plugin_instance.authenticate()
        assert isinstance(result, bool), "authenticate() must return a boolean"

    # =========================================================================
    # load_documents() Tests
    # =========================================================================

    def test_has_load_documents_method(self, plugin_class: type) -> None:
        """Connector must have load_documents method."""
        assert hasattr(plugin_class, "load_documents"), "Missing load_documents method"

    def test_load_documents_is_async_generator(self, plugin_class: type) -> None:
        """load_documents() must be an async generator."""
        method = getattr(plugin_class, "load_documents")
        assert inspect.isasyncgenfunction(method), "load_documents() must be an async generator"

    @pytest.mark.asyncio
    async def test_load_documents_yields_dicts(self, plugin_instance: Any) -> None:
        """load_documents() must yield dictionaries."""
        async for doc in plugin_instance.load_documents():
            assert isinstance(doc, dict), "load_documents() must yield dictionaries"
            break  # Only check first document

    @pytest.mark.asyncio
    async def test_load_documents_dict_has_required_keys(self, plugin_instance: Any) -> None:
        """Yielded documents must have required keys."""
        required_keys = {"content", "unique_id", "source_type", "metadata", "content_hash"}
        async for doc in plugin_instance.load_documents():
            missing = required_keys - set(doc.keys())
            assert not missing, f"Document missing required keys: {missing}"
            break  # Only check first document

    @pytest.mark.asyncio
    async def test_load_documents_content_hash_format(self, plugin_instance: Any) -> None:
        """content_hash must be a 64-character hex string (SHA-256)."""
        async for doc in plugin_instance.load_documents():
            content_hash = doc.get("content_hash", "")
            assert len(content_hash) == 64, "content_hash must be 64 characters"
            assert all(c in "0123456789abcdef" for c in content_hash.lower()), (
                "content_hash must be lowercase hex"
            )
            break

    # =========================================================================
    # get_config_fields() Tests
    # =========================================================================

    def test_has_get_config_fields(self, plugin_class: type) -> None:
        """Connector must have get_config_fields class method."""
        assert hasattr(plugin_class, "get_config_fields"), "Missing get_config_fields method"

    def test_get_config_fields_returns_list(self, plugin_class: type) -> None:
        """get_config_fields() must return a list."""
        fields = plugin_class.get_config_fields()
        assert isinstance(fields, list), "get_config_fields() must return a list"

    def test_config_fields_are_dicts(self, plugin_class: type) -> None:
        """Each config field must be a dictionary."""
        fields = plugin_class.get_config_fields()
        for i, field in enumerate(fields):
            assert isinstance(field, dict), f"Config field {i} must be a dict"

    def test_config_fields_have_name(self, plugin_class: type) -> None:
        """Each config field must have a 'name' key."""
        fields = plugin_class.get_config_fields()
        for i, field in enumerate(fields):
            assert "name" in field, f"Config field {i} missing 'name' key"

    # =========================================================================
    # get_secret_fields() Tests
    # =========================================================================

    def test_has_get_secret_fields(self, plugin_class: type) -> None:
        """Connector must have get_secret_fields class method."""
        assert hasattr(plugin_class, "get_secret_fields"), "Missing get_secret_fields method"

    def test_get_secret_fields_returns_list(self, plugin_class: type) -> None:
        """get_secret_fields() must return a list."""
        fields = plugin_class.get_secret_fields()
        assert isinstance(fields, list), "get_secret_fields() must return a list"

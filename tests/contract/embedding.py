"""Contract tests for embedding plugins.

Usage:
    class TestMyEmbedding(EmbeddingContractMixin):
        @pytest.fixture
        def plugin_class(self):
            return MyEmbedding
"""

from __future__ import annotations

import inspect
from typing import Any

import pytest

from tests.contract.base import BaseContractMixin


class EmbeddingContractMixin(BaseContractMixin):
    """Contract tests for embedding plugins.

    Embedding plugins must implement:
    - embed_texts(texts: list[str], mode: str = "document") -> list[list[float]]
    - get_definition() -> dict
    - supports_model(model_name: str) -> bool

    Required class variables:
    - INTERNAL_NAME: str
    - API_ID: str
    - PROVIDER_TYPE: str ("local", "remote", or "hybrid")
    """

    def test_plugin_type_is_embedding(self, plugin_class: type) -> None:
        """PLUGIN_TYPE must be 'embedding'."""
        assert plugin_class.PLUGIN_TYPE == "embedding", (
            f"Expected PLUGIN_TYPE 'embedding', got '{plugin_class.PLUGIN_TYPE}'"
        )

    # =========================================================================
    # Additional Class Variables
    # =========================================================================

    def test_has_internal_name(self, plugin_class: type) -> None:
        """Embedding plugin must have INTERNAL_NAME class variable."""
        assert hasattr(plugin_class, "INTERNAL_NAME"), "Missing INTERNAL_NAME class variable"
        assert isinstance(plugin_class.INTERNAL_NAME, str), "INTERNAL_NAME must be a string"

    def test_has_api_id(self, plugin_class: type) -> None:
        """Embedding plugin must have API_ID class variable."""
        assert hasattr(plugin_class, "API_ID"), "Missing API_ID class variable"
        assert isinstance(plugin_class.API_ID, str), "API_ID must be a string"

    def test_has_provider_type(self, plugin_class: type) -> None:
        """Embedding plugin must have PROVIDER_TYPE class variable."""
        assert hasattr(plugin_class, "PROVIDER_TYPE"), "Missing PROVIDER_TYPE class variable"
        valid_types = {"local", "remote", "hybrid"}
        assert plugin_class.PROVIDER_TYPE in valid_types, (
            f"PROVIDER_TYPE must be one of {valid_types}"
        )

    # =========================================================================
    # embed_texts() Tests
    # =========================================================================

    def test_has_embed_texts_method(self, plugin_class: type) -> None:
        """Embedding plugin must have embed_texts method."""
        assert hasattr(plugin_class, "embed_texts"), "Missing embed_texts method"

    def test_embed_texts_is_async(self, plugin_class: type) -> None:
        """embed_texts() must be an async method."""
        method = getattr(plugin_class, "embed_texts")
        assert inspect.iscoroutinefunction(method), "embed_texts() must be async"

    @pytest.mark.asyncio
    async def test_embed_texts_returns_list(
        self, plugin_instance: Any, sample_documents: list[str]
    ) -> None:
        """embed_texts() must return a list."""
        result = await plugin_instance.embed_texts(sample_documents)
        assert isinstance(result, list), "embed_texts() must return a list"

    @pytest.mark.asyncio
    async def test_embed_texts_returns_list_of_lists(
        self, plugin_instance: Any, sample_documents: list[str]
    ) -> None:
        """embed_texts() must return a list of lists."""
        result = await plugin_instance.embed_texts(sample_documents)
        for i, embedding in enumerate(result):
            assert isinstance(embedding, list), f"Embedding {i} must be a list"

    @pytest.mark.asyncio
    async def test_embed_texts_returns_floats(
        self, plugin_instance: Any, sample_documents: list[str]
    ) -> None:
        """Embeddings must contain floats."""
        result = await plugin_instance.embed_texts(sample_documents)
        if result and result[0]:
            for i, value in enumerate(result[0][:10]):  # Check first 10 values
                assert isinstance(value, (int, float)), f"Embedding value {i} must be numeric"

    @pytest.mark.asyncio
    async def test_embed_texts_output_count_matches_input(
        self, plugin_instance: Any, sample_documents: list[str]
    ) -> None:
        """Number of embeddings must match number of input texts."""
        result = await plugin_instance.embed_texts(sample_documents)
        assert len(result) == len(sample_documents), (
            f"Expected {len(sample_documents)} embeddings, got {len(result)}"
        )

    @pytest.mark.asyncio
    async def test_embed_texts_accepts_mode_parameter(
        self, plugin_instance: Any, sample_documents: list[str]
    ) -> None:
        """embed_texts() must accept mode parameter."""
        # Should not raise for either mode
        await plugin_instance.embed_texts(sample_documents, mode="document")
        await plugin_instance.embed_texts(sample_documents[:1], mode="query")

    # =========================================================================
    # get_definition() Tests
    # =========================================================================

    def test_has_get_definition(self, plugin_class: type) -> None:
        """Embedding plugin must have get_definition class method."""
        assert hasattr(plugin_class, "get_definition"), "Missing get_definition method"

    def test_get_definition_returns_dict(self, plugin_class: type) -> None:
        """get_definition() must return a dictionary."""
        definition = plugin_class.get_definition()
        assert isinstance(definition, dict), "get_definition() must return a dict"

    def test_definition_has_required_fields(self, plugin_class: type) -> None:
        """Definition must have required fields."""
        definition = plugin_class.get_definition()
        required_fields = {"api_id", "internal_id", "display_name", "provider_type"}
        missing = required_fields - set(definition.keys())
        assert not missing, f"Definition missing required fields: {missing}"

    # =========================================================================
    # supports_model() Tests
    # =========================================================================

    def test_has_supports_model(self, plugin_class: type) -> None:
        """Embedding plugin must have supports_model class method."""
        assert hasattr(plugin_class, "supports_model"), "Missing supports_model method"

    def test_supports_model_returns_bool(self, plugin_class: type) -> None:
        """supports_model() must return a boolean."""
        result = plugin_class.supports_model("test-model")
        assert isinstance(result, bool), "supports_model() must return a boolean"

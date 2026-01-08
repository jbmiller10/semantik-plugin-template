"""Contract tests for reranker plugins.

Usage:
    class TestMyReranker(RerankerContractMixin):
        @pytest.fixture
        def plugin_class(self):
            return MyReranker
"""

from __future__ import annotations

import inspect
from typing import Any

import pytest

from tests.contract.base import BaseContractMixin


class RerankerContractMixin(BaseContractMixin):
    """Contract tests for reranker plugins.

    Reranker plugins must implement:
    - rerank(query, documents, top_k=None, metadata=None) -> list[dict]
    - get_capabilities() -> dict
    """

    def test_plugin_type_is_reranker(self, plugin_class: type) -> None:
        """PLUGIN_TYPE must be 'reranker'."""
        assert plugin_class.PLUGIN_TYPE == "reranker", (
            f"Expected PLUGIN_TYPE 'reranker', got '{plugin_class.PLUGIN_TYPE}'"
        )

    # =========================================================================
    # rerank() Tests
    # =========================================================================

    def test_has_rerank_method(self, plugin_class: type) -> None:
        """Reranker plugin must have rerank method."""
        assert hasattr(plugin_class, "rerank"), "Missing rerank method"

    def test_rerank_is_async(self, plugin_class: type) -> None:
        """rerank() must be an async method."""
        method = getattr(plugin_class, "rerank")
        assert inspect.iscoroutinefunction(method), "rerank() must be async"

    @pytest.mark.asyncio
    async def test_rerank_returns_list(
        self, plugin_instance: Any, sample_query: str, sample_documents: list[str]
    ) -> None:
        """rerank() must return a list."""
        result = await plugin_instance.rerank(sample_query, sample_documents)
        assert isinstance(result, list), "rerank() must return a list"

    @pytest.mark.asyncio
    async def test_rerank_returns_dicts(
        self, plugin_instance: Any, sample_query: str, sample_documents: list[str]
    ) -> None:
        """rerank() must return a list of dictionaries."""
        result = await plugin_instance.rerank(sample_query, sample_documents)
        for i, item in enumerate(result):
            assert isinstance(item, dict), f"Result {i} must be a dictionary"

    @pytest.mark.asyncio
    async def test_rerank_dicts_have_index(
        self, plugin_instance: Any, sample_query: str, sample_documents: list[str]
    ) -> None:
        """Each rerank result must have 'index' key."""
        result = await plugin_instance.rerank(sample_query, sample_documents)
        for i, item in enumerate(result):
            assert "index" in item, f"Result {i} missing 'index' key"
            assert isinstance(item["index"], int), f"Result {i} index must be an integer"

    @pytest.mark.asyncio
    async def test_rerank_dicts_have_score(
        self, plugin_instance: Any, sample_query: str, sample_documents: list[str]
    ) -> None:
        """Each rerank result must have 'score' key."""
        result = await plugin_instance.rerank(sample_query, sample_documents)
        for i, item in enumerate(result):
            assert "score" in item, f"Result {i} missing 'score' key"
            assert isinstance(item["score"], (int, float)), f"Result {i} score must be numeric"

    @pytest.mark.asyncio
    async def test_rerank_indices_valid(
        self, plugin_instance: Any, sample_query: str, sample_documents: list[str]
    ) -> None:
        """Indices must be valid for the input documents."""
        result = await plugin_instance.rerank(sample_query, sample_documents)
        for item in result:
            assert 0 <= item["index"] < len(sample_documents), (
                f"Index {item['index']} out of range for {len(sample_documents)} documents"
            )

    @pytest.mark.asyncio
    async def test_rerank_sorted_by_score(
        self, plugin_instance: Any, sample_query: str, sample_documents: list[str]
    ) -> None:
        """Results should be sorted by score descending."""
        result = await plugin_instance.rerank(sample_query, sample_documents)
        scores = [item["score"] for item in result]
        assert scores == sorted(scores, reverse=True), "Results should be sorted by score desc"

    @pytest.mark.asyncio
    async def test_rerank_respects_top_k(
        self, plugin_instance: Any, sample_query: str, sample_documents: list[str]
    ) -> None:
        """rerank() should respect top_k parameter."""
        top_k = 2
        result = await plugin_instance.rerank(sample_query, sample_documents, top_k=top_k)
        assert len(result) <= top_k, f"Expected at most {top_k} results, got {len(result)}"

    # =========================================================================
    # get_capabilities() Tests
    # =========================================================================

    def test_has_get_capabilities(self, plugin_class: type) -> None:
        """Reranker plugin must have get_capabilities class method."""
        assert hasattr(plugin_class, "get_capabilities"), "Missing get_capabilities method"

    def test_get_capabilities_returns_dict(self, plugin_class: type) -> None:
        """get_capabilities() must return a dictionary."""
        capabilities = plugin_class.get_capabilities()
        assert isinstance(capabilities, dict), "get_capabilities() must return a dict"

    def test_capabilities_has_max_documents(self, plugin_class: type) -> None:
        """Capabilities should include max_documents."""
        capabilities = plugin_class.get_capabilities()
        if "max_documents" in capabilities:
            assert isinstance(capabilities["max_documents"], int), (
                "max_documents must be an integer"
            )
            assert capabilities["max_documents"] > 0, "max_documents must be positive"

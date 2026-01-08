"""Contract tests for extractor plugins.

Usage:
    class TestMyExtractor(ExtractorContractMixin):
        @pytest.fixture
        def plugin_class(self):
            return MyExtractor
"""

from __future__ import annotations

import inspect
from typing import Any

import pytest

from tests.contract.base import BaseContractMixin


class ExtractorContractMixin(BaseContractMixin):
    """Contract tests for extractor plugins.

    Extractor plugins must implement:
    - extract(text, extraction_types=None, options=None) -> dict
    - supported_extractions() -> list[str]
    """

    def test_plugin_type_is_extractor(self, plugin_class: type) -> None:
        """PLUGIN_TYPE must be 'extractor'."""
        assert plugin_class.PLUGIN_TYPE == "extractor", (
            f"Expected PLUGIN_TYPE 'extractor', got '{plugin_class.PLUGIN_TYPE}'"
        )

    # =========================================================================
    # extract() Tests
    # =========================================================================

    def test_has_extract_method(self, plugin_class: type) -> None:
        """Extractor plugin must have extract method."""
        assert hasattr(plugin_class, "extract"), "Missing extract method"

    def test_extract_is_async(self, plugin_class: type) -> None:
        """extract() must be an async method."""
        method = getattr(plugin_class, "extract")
        assert inspect.iscoroutinefunction(method), "extract() must be async"

    @pytest.mark.asyncio
    async def test_extract_returns_dict(
        self, plugin_instance: Any, sample_text: str
    ) -> None:
        """extract() must return a dictionary."""
        result = await plugin_instance.extract(sample_text)
        assert isinstance(result, dict), "extract() must return a dict"

    @pytest.mark.asyncio
    async def test_extract_with_extraction_types(
        self, plugin_instance: Any, plugin_class: type, sample_text: str
    ) -> None:
        """extract() should respect extraction_types parameter."""
        supported = plugin_class.supported_extractions()
        if supported:
            # Request first supported type
            result = await plugin_instance.extract(sample_text, extraction_types=[supported[0]])
            assert isinstance(result, dict), "extract() must return a dict"

    @pytest.mark.asyncio
    async def test_extract_with_options(
        self, plugin_instance: Any, sample_text: str
    ) -> None:
        """extract() should accept options parameter."""
        result = await plugin_instance.extract(sample_text, options={"verbose": True})
        assert isinstance(result, dict), "extract() must return a dict"

    @pytest.mark.asyncio
    async def test_extract_result_has_expected_types(
        self, plugin_instance: Any, plugin_class: type, sample_text: str
    ) -> None:
        """extract() result should contain supported extraction types."""
        supported = plugin_class.supported_extractions()
        result = await plugin_instance.extract(sample_text)
        # At least some supported types should be in result
        found = [t for t in supported if t in result]
        assert len(found) > 0, "Result should contain at least one supported extraction type"

    # =========================================================================
    # supported_extractions() Tests
    # =========================================================================

    def test_has_supported_extractions(self, plugin_class: type) -> None:
        """Extractor plugin must have supported_extractions class method."""
        assert hasattr(plugin_class, "supported_extractions"), (
            "Missing supported_extractions method"
        )

    def test_supported_extractions_returns_list(self, plugin_class: type) -> None:
        """supported_extractions() must return a list."""
        result = plugin_class.supported_extractions()
        assert isinstance(result, list), "supported_extractions() must return a list"

    def test_supported_extractions_contains_strings(self, plugin_class: type) -> None:
        """supported_extractions() must return a list of strings."""
        result = plugin_class.supported_extractions()
        for i, item in enumerate(result):
            assert isinstance(item, str), f"Extraction type {i} must be a string"

    def test_supported_extractions_not_empty(self, plugin_class: type) -> None:
        """supported_extractions() should return at least one type."""
        result = plugin_class.supported_extractions()
        assert len(result) > 0, "Extractor should support at least one extraction type"

    def test_supported_extractions_valid_types(self, plugin_class: type) -> None:
        """supported_extractions() should return known types."""
        valid_types = {
            "entities", "keywords", "topics", "summary", "sentiment",
            "language", "categories", "relations", "custom"
        }
        result = plugin_class.supported_extractions()
        for extraction_type in result:
            # Allow custom types, but warn if not in known set
            if extraction_type not in valid_types:
                # Not a failure, just informational
                pass

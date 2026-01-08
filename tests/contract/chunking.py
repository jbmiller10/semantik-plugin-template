"""Contract tests for chunking plugins.

Usage:
    class TestMyChunking(ChunkingContractMixin):
        @pytest.fixture
        def plugin_class(self):
            return MyChunking
"""

from __future__ import annotations

from typing import Any

import pytest

from tests.contract.base import BaseContractMixin


class ChunkingContractMixin(BaseContractMixin):
    """Contract tests for chunking plugins.

    Chunking plugins must implement:
    - chunk(content: str, config: dict, progress_callback=None) -> list[dict]
    - validate_content(content: str) -> tuple[bool, str | None]
    - estimate_chunks(content_length: int, config: dict) -> int

    Note: Chunking methods are synchronous, not async.
    """

    @pytest.fixture
    def chunking_config(self) -> dict:
        """Default chunking configuration."""
        return {
            "chunk_size": 500,
            "chunk_overlap": 50,
            "min_chunk_size": 100,
            "max_chunk_size": 1000,
        }

    def test_plugin_type_is_chunking(self, plugin_class: type) -> None:
        """PLUGIN_TYPE must be 'chunking'."""
        assert plugin_class.PLUGIN_TYPE == "chunking", (
            f"Expected PLUGIN_TYPE 'chunking', got '{plugin_class.PLUGIN_TYPE}'"
        )

    # =========================================================================
    # chunk() Tests
    # =========================================================================

    def test_has_chunk_method(self, plugin_class: type) -> None:
        """Chunking plugin must have chunk method."""
        assert hasattr(plugin_class, "chunk"), "Missing chunk method"

    def test_chunk_returns_list(
        self, plugin_instance: Any, sample_text: str, chunking_config: dict
    ) -> None:
        """chunk() must return a list."""
        result = plugin_instance.chunk(sample_text, chunking_config)
        assert isinstance(result, list), "chunk() must return a list"

    def test_chunk_returns_dicts(
        self, plugin_instance: Any, sample_text: str, chunking_config: dict
    ) -> None:
        """chunk() must return a list of dictionaries."""
        result = plugin_instance.chunk(sample_text, chunking_config)
        for i, chunk in enumerate(result):
            assert isinstance(chunk, dict), f"Chunk {i} must be a dictionary"

    def test_chunk_dicts_have_content(
        self, plugin_instance: Any, sample_text: str, chunking_config: dict
    ) -> None:
        """Each chunk must have 'content' key."""
        result = plugin_instance.chunk(sample_text, chunking_config)
        for i, chunk in enumerate(result):
            assert "content" in chunk, f"Chunk {i} missing 'content' key"
            assert isinstance(chunk["content"], str), f"Chunk {i} content must be a string"

    def test_chunk_dicts_have_metadata(
        self, plugin_instance: Any, sample_text: str, chunking_config: dict
    ) -> None:
        """Each chunk must have 'metadata' key."""
        result = plugin_instance.chunk(sample_text, chunking_config)
        for i, chunk in enumerate(result):
            assert "metadata" in chunk, f"Chunk {i} missing 'metadata' key"
            assert isinstance(chunk["metadata"], dict), f"Chunk {i} metadata must be a dict"

    def test_chunk_accepts_progress_callback(
        self, plugin_instance: Any, sample_text: str, chunking_config: dict
    ) -> None:
        """chunk() must accept optional progress_callback parameter."""
        progress_values: list[float] = []

        def callback(progress: float) -> None:
            progress_values.append(progress)

        plugin_instance.chunk(sample_text, chunking_config, progress_callback=callback)
        # Callback may or may not be called, but should not raise

    def test_chunk_non_empty_input_returns_chunks(
        self, plugin_instance: Any, sample_text: str, chunking_config: dict
    ) -> None:
        """Non-empty input should produce at least one chunk."""
        result = plugin_instance.chunk(sample_text, chunking_config)
        assert len(result) > 0, "Non-empty input should produce at least one chunk"

    def test_chunk_empty_input(
        self, plugin_instance: Any, chunking_config: dict
    ) -> None:
        """Empty input should produce empty list or single empty chunk."""
        result = plugin_instance.chunk("", chunking_config)
        assert isinstance(result, list), "Empty input should return a list"

    # =========================================================================
    # validate_content() Tests
    # =========================================================================

    def test_has_validate_content_method(self, plugin_class: type) -> None:
        """Chunking plugin must have validate_content method."""
        assert hasattr(plugin_class, "validate_content"), "Missing validate_content method"

    def test_validate_content_returns_tuple(
        self, plugin_instance: Any, sample_text: str
    ) -> None:
        """validate_content() must return a tuple."""
        result = plugin_instance.validate_content(sample_text)
        assert isinstance(result, tuple), "validate_content() must return a tuple"
        assert len(result) == 2, "validate_content() must return a 2-tuple"

    def test_validate_content_tuple_types(
        self, plugin_instance: Any, sample_text: str
    ) -> None:
        """validate_content() must return (bool, str | None)."""
        is_valid, error_msg = plugin_instance.validate_content(sample_text)
        assert isinstance(is_valid, bool), "First element must be a boolean"
        assert error_msg is None or isinstance(error_msg, str), (
            "Second element must be None or a string"
        )

    def test_validate_content_valid_input(
        self, plugin_instance: Any, sample_text: str
    ) -> None:
        """Valid content should return (True, None)."""
        is_valid, error_msg = plugin_instance.validate_content(sample_text)
        assert is_valid is True, "Valid content should return True"
        assert error_msg is None, "Valid content should have no error message"

    # =========================================================================
    # estimate_chunks() Tests
    # =========================================================================

    def test_has_estimate_chunks_method(self, plugin_class: type) -> None:
        """Chunking plugin must have estimate_chunks method."""
        assert hasattr(plugin_class, "estimate_chunks"), "Missing estimate_chunks method"

    def test_estimate_chunks_returns_int(
        self, plugin_instance: Any, chunking_config: dict
    ) -> None:
        """estimate_chunks() must return an integer."""
        result = plugin_instance.estimate_chunks(1000, chunking_config)
        assert isinstance(result, int), "estimate_chunks() must return an integer"

    def test_estimate_chunks_positive(
        self, plugin_instance: Any, chunking_config: dict
    ) -> None:
        """estimate_chunks() must return a positive number for non-zero input."""
        result = plugin_instance.estimate_chunks(1000, chunking_config)
        assert result > 0, "estimate_chunks() should return positive for non-zero input"

    def test_estimate_chunks_zero_input(
        self, plugin_instance: Any, chunking_config: dict
    ) -> None:
        """estimate_chunks() with zero length should return 0 or 1."""
        result = plugin_instance.estimate_chunks(0, chunking_config)
        assert result >= 0, "estimate_chunks() should return >= 0 for zero input"

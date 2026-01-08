"""Shared pytest fixtures for plugin testing."""

from __future__ import annotations

import pytest


@pytest.fixture
def empty_config() -> dict:
    """Empty configuration dictionary."""
    return {}


@pytest.fixture
def sample_config() -> dict:
    """Sample configuration with common fields."""
    return {
        "api_key": "test-key",
        "model": "test-model",
    }


@pytest.fixture
def sample_text() -> str:
    """Sample text for chunking/embedding tests."""
    return """
    This is a sample document for testing purposes.
    It contains multiple sentences and paragraphs.

    This is the second paragraph. It has some more content
    that can be used to test chunking and embedding operations.

    The third paragraph concludes the sample document with
    additional text to ensure there's enough content for testing.
    """


@pytest.fixture
def sample_documents() -> list[str]:
    """Sample documents for batch operations."""
    return [
        "First document about artificial intelligence and machine learning.",
        "Second document discussing natural language processing.",
        "Third document covering search and retrieval systems.",
    ]


@pytest.fixture
def sample_query() -> str:
    """Sample search query."""
    return "What is machine learning?"

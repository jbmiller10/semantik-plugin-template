"""Example plugin tests using contract test mixins.

This file demonstrates how to use the contract test mixins to verify
your plugin meets the semantik protocol requirements.

To test your own plugin, create a similar file and:
1. Import the appropriate contract mixin for your plugin type
2. Create a test class that inherits from the mixin
3. Provide a plugin_class fixture that returns your plugin class
4. Optionally add plugin-specific tests

Example:
    from tests.contract import EmbeddingContractMixin
    from my_plugin import MyEmbeddingPlugin

    class TestMyEmbeddingPlugin(EmbeddingContractMixin):
        @pytest.fixture
        def plugin_class(self):
            return MyEmbeddingPlugin

        def test_my_custom_behavior(self, plugin_instance):
            # Plugin-specific tests here
            pass
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

# Add templates directory to path for testing
templates_dir = Path(__file__).parent.parent / "templates"
sys.path.insert(0, str(templates_dir))

# Import test mixins
from tests.contract.chunking import ChunkingContractMixin
from tests.contract.reranker import RerankerContractMixin
from tests.contract.extractor import ExtractorContractMixin
from tests.contract.agent import AgentContractMixin

# Import template plugins for testing
from chunking import MyChunking
from reranker import MyReranker
from extractor import MyExtractor
from agent import MyAgent


class TestChunkingTemplate(ChunkingContractMixin):
    """Test the chunking template against the contract."""

    @pytest.fixture
    def plugin_class(self):
        return MyChunking


class TestRerankerTemplate(RerankerContractMixin):
    """Test the reranker template against the contract."""

    @pytest.fixture
    def plugin_class(self):
        return MyReranker


class TestExtractorTemplate(ExtractorContractMixin):
    """Test the extractor template against the contract."""

    @pytest.fixture
    def plugin_class(self):
        return MyExtractor


class TestAgentTemplate(AgentContractMixin):
    """Test the agent template against the contract."""

    @pytest.fixture
    def plugin_class(self):
        return MyAgent


# Note: Connector and Embedding templates are not tested here because
# they require additional setup (async iteration, external APIs).
# You can add them by following the same pattern above.

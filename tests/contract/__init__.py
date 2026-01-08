# Contract test mixins for Semantik plugins
#
# Usage:
#   from tests.contract.embedding import EmbeddingContractMixin
#
#   class TestMyPlugin(EmbeddingContractMixin):
#       @pytest.fixture
#       def plugin_class(self):
#           return MyEmbeddingPlugin

from tests.contract.base import BaseContractMixin
from tests.contract.agent import AgentContractMixin
from tests.contract.chunking import ChunkingContractMixin
from tests.contract.connector import ConnectorContractMixin
from tests.contract.embedding import EmbeddingContractMixin
from tests.contract.extractor import ExtractorContractMixin
from tests.contract.reranker import RerankerContractMixin

__all__ = [
    "BaseContractMixin",
    "AgentContractMixin",
    "ChunkingContractMixin",
    "ConnectorContractMixin",
    "EmbeddingContractMixin",
    "ExtractorContractMixin",
    "RerankerContractMixin",
]

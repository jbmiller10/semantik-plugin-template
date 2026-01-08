"""Reranker plugin template.

A reranker reorders search results by relevance to the query.

Instructions:
1. Rename PLUGIN_ID to your reranker name
2. Implement rerank() with your scoring logic
3. Update get_capabilities() with your limits
"""

from typing import ClassVar, Any


class MyReranker:
    """Reranker using structural typing.

    No semantik imports required - uses protocol-based plugin system.
    """

    # Required class variables - CHANGE THESE
    PLUGIN_ID: ClassVar[str] = "my-reranker"
    PLUGIN_TYPE: ClassVar[str] = "reranker"
    PLUGIN_VERSION: ClassVar[str] = "1.0.0"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        """Initialize with optional configuration."""
        self._config = config or {}
        self._api_key = self._config.get("api_key")

    async def rerank(
        self,
        query: str,
        documents: list[str],
        top_k: int | None = None,
        metadata: list[dict[str, Any]] | None = None,
    ) -> list[dict[str, Any]]:
        """Rerank documents by relevance to query.

        Args:
            query: Search query string.
            documents: List of document texts to rerank.
            top_k: Optional limit on results.
            metadata: Optional metadata for each document.

        Returns:
            List of RerankResultDict sorted by score descending.
        """
        # TODO: Implement actual reranking logic
        # Example: score each document and sort

        results = []
        for i, doc in enumerate(documents):
            # Placeholder: decreasing scores
            score = 1.0 - (i * 0.1)
            results.append({
                "index": i,
                "score": score,
                "text": doc,
                "metadata": metadata[i] if metadata else None,
            })

        # Sort by score descending
        results.sort(key=lambda x: x["score"], reverse=True)

        # Apply top_k limit
        if top_k:
            results = results[:top_k]

        return results

    @classmethod
    def get_capabilities(cls) -> dict[str, Any]:
        """Declare reranker capabilities.

        Returns:
            RerankerCapabilitiesDict.
        """
        return {
            "max_documents": 100,
            "max_query_length": 512,
            "max_doc_length": 4096,
            "supports_batching": True,
        }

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
            "display_name": "My Reranker",
            "description": "Custom reranker plugin",
            "capabilities": cls.get_capabilities(),
        }

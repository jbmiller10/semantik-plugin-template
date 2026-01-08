"""Embedding plugin template.

An embedding plugin converts text into vector representations.

Instructions:
1. Rename PLUGIN_ID to your provider name
2. Update METADATA and SUPPORTED_MODELS
3. Implement embed_texts() to generate embeddings
4. Update get_definition() and supports_model()
"""

from typing import ClassVar, Any


class MyEmbedding:
    """Embedding provider using structural typing.

    No semantik imports required - uses protocol-based plugin system.
    """

    # Required class variables - CHANGE THESE
    PLUGIN_ID: ClassVar[str] = "my-embedding"
    PLUGIN_TYPE: ClassVar[str] = "embedding"
    PLUGIN_VERSION: ClassVar[str] = "1.0.0"
    INTERNAL_NAME: ClassVar[str] = "my_embedding"
    API_ID: ClassVar[str] = "my-embedding"
    PROVIDER_TYPE: ClassVar[str] = "remote"  # "local", "remote", or "hybrid"
    METADATA: ClassVar[dict[str, Any]] = {
        "display_name": "My Embedding",
        "description": "Custom embedding provider",
    }

    # TODO: Define your supported models with dimensions
    SUPPORTED_MODELS: ClassVar[dict[str, int]] = {
        "my-model-small": 384,
        "my-model-large": 768,
    }

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        """Initialize with optional configuration."""
        self._config = config or {}
        self._api_key = self._config.get("api_key")
        self._model = self._config.get("model", "my-model-small")
        self._initialized = False

    async def embed_texts(
        self,
        texts: list[str],
        mode: str = "document",
    ) -> list[list[float]]:
        """Generate embeddings for texts.

        Args:
            texts: List of text strings to embed.
            mode: "query" or "document" (affects asymmetric models).

        Returns:
            List of embedding vectors (list of floats).
        """
        # TODO: Implement actual embedding generation
        # Example for asymmetric models:
        # if mode == "query":
        #     texts = [f"query: {t}" for t in texts]
        # else:
        #     texts = [f"passage: {t}" for t in texts]

        dimension = self.get_dimension()
        # Placeholder: return mock embeddings
        return [[0.1] * dimension for _ in texts]

    def get_dimension(self) -> int:
        """Get embedding dimension for current model."""
        return self.SUPPORTED_MODELS.get(self._model, 768)

    @classmethod
    def get_definition(cls) -> dict[str, Any]:
        """Return provider definition for registration.

        Returns:
            EmbeddingProviderDefinitionDict.
        """
        return {
            "api_id": cls.API_ID,
            "internal_id": cls.INTERNAL_NAME,
            "display_name": cls.METADATA["display_name"],
            "description": cls.METADATA["description"],
            "provider_type": cls.PROVIDER_TYPE,
            "supports_asymmetric": True,
            "supported_models": list(cls.SUPPORTED_MODELS.keys()),
            "is_plugin": True,
        }

    @classmethod
    def supports_model(cls, model_name: str) -> bool:
        """Check if this provider supports a specific model.

        Args:
            model_name: Model identifier to check.

        Returns:
            True if the model is supported.
        """
        return model_name in cls.SUPPORTED_MODELS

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
            "display_name": cls.METADATA["display_name"],
            "description": cls.METADATA["description"],
            "capabilities": {
                "models": list(cls.SUPPORTED_MODELS.keys()),
            },
        }

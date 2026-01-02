"""Template plugin implementation.

This file contains a scaffold for a Semantik embedding plugin.
Replace the placeholder implementations with your actual logic.

For other plugin types (chunking, connector, reranker, extractor),
see the Semantik documentation for the appropriate base classes.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, ClassVar

import numpy as np
from numpy.typing import NDArray

# These imports work when Semantik is installed
# During development, you may need to install semantik or mock these
try:
    from shared.embedding.plugin_base import BaseEmbeddingPlugin, EmbeddingProviderDefinition
except ImportError:
    # Fallback for standalone development/testing
    from abc import ABC, abstractmethod

    class BaseEmbeddingPlugin(ABC):  # type: ignore[no-redef]
        """Minimal stub for development without Semantik installed."""

        INTERNAL_NAME: ClassVar[str] = ""
        API_ID: ClassVar[str] = ""
        PROVIDER_TYPE: ClassVar[str] = "local"
        PLUGIN_VERSION: ClassVar[str] = "0.0.0"
        METADATA: ClassVar[dict[str, Any]] = {}

        def __init__(self, config: Any = None) -> None:
            self.config = config

        @classmethod
        @abstractmethod
        def get_definition(cls) -> Any:
            ...

        @classmethod
        @abstractmethod
        def supports_model(cls, model_name: str) -> bool:
            ...

    class EmbeddingProviderDefinition:  # type: ignore[no-redef]
        """Minimal stub for development."""

        def __init__(self, **kwargs: Any) -> None:
            for k, v in kwargs.items():
                setattr(self, k, v)


if TYPE_CHECKING:
    from shared.embedding.types import EmbeddingMode


class TemplatePlugin(BaseEmbeddingPlugin):
    """Template embedding plugin.

    TODO: Rename this class and update all class attributes.
    """

    # Required class attributes - CHANGE THESE
    INTERNAL_NAME: ClassVar[str] = "template"
    API_ID: ClassVar[str] = "template"
    PROVIDER_TYPE: ClassVar[str] = "remote"  # "local", "remote", or "hybrid"
    PLUGIN_VERSION: ClassVar[str] = "0.1.0"

    # Optional metadata for UI display
    METADATA: ClassVar[dict[str, Any]] = {
        "display_name": "Template Plugin",
        "description": "A template Semantik embedding plugin",
        "author": "Your Name",
        "homepage": "https://github.com/yourusername/semantik-plugin-template",
    }

    # TODO: Define your supported models
    SUPPORTED_MODELS: ClassVar[dict[str, int]] = {
        "model-name": 768,  # model_name -> embedding_dimension
    }

    def __init__(self, config: Any = None) -> None:
        """Initialize the plugin."""
        super().__init__(config)
        self._model_name: str | None = None
        self._initialized: bool = False
        # TODO: Initialize your API client here if needed

    @classmethod
    def get_definition(cls) -> EmbeddingProviderDefinition:
        """Return the provider definition for API/UI exposure."""
        return EmbeddingProviderDefinition(
            api_id=cls.API_ID,
            internal_id=cls.INTERNAL_NAME,
            display_name=cls.METADATA.get("display_name", cls.API_ID),
            description=cls.METADATA.get("description", ""),
            provider_type=cls.PROVIDER_TYPE,
            supports_quantization=False,
            supports_instruction=False,
            supports_batch_processing=True,
            supports_asymmetric=False,
            supported_models=tuple(cls.SUPPORTED_MODELS.keys()),
            is_plugin=True,
        )

    @classmethod
    def supports_model(cls, model_name: str) -> bool:
        """Check if this plugin supports the given model."""
        return model_name in cls.SUPPORTED_MODELS

    async def initialize(self, model_name: str, **kwargs: Any) -> None:
        """Initialize the embedding model.

        Args:
            model_name: The model to use for embeddings
            **kwargs: Additional configuration options
        """
        if model_name not in self.SUPPORTED_MODELS:
            msg = f"Unsupported model: {model_name}"
            raise ValueError(msg)

        self._model_name = model_name
        self._initialized = True
        # TODO: Initialize your API client, load credentials, etc.

    async def embed_texts(
        self,
        texts: list[str],
        batch_size: int = 32,
        *,
        mode: "EmbeddingMode | None" = None,
        **kwargs: Any,
    ) -> NDArray[np.float32]:
        """Generate embeddings for multiple texts.

        Args:
            texts: List of texts to embed
            batch_size: Number of texts to process at once
            mode: QUERY or DOCUMENT mode (for asymmetric models)
            **kwargs: Additional options

        Returns:
            numpy array of shape (n_texts, embedding_dim)
        """
        if not self._initialized:
            msg = "Plugin not initialized. Call initialize() first."
            raise RuntimeError(msg)

        # TODO: Implement actual embedding generation
        # Example with batching:
        #
        # all_embeddings = []
        # for i in range(0, len(texts), batch_size):
        #     batch = texts[i:i + batch_size]
        #     response = await self.client.embeddings.create(
        #         model=self._model_name,
        #         input=batch,
        #     )
        #     all_embeddings.extend([item.embedding for item in response.data])
        # return np.array(all_embeddings, dtype=np.float32)

        # Placeholder: return random embeddings
        dim = self.get_dimension()
        return np.random.randn(len(texts), dim).astype(np.float32)

    async def embed_single(
        self,
        text: str,
        *,
        mode: "EmbeddingMode | None" = None,
        **kwargs: Any,
    ) -> NDArray[np.float32]:
        """Generate embedding for a single text.

        Args:
            text: Text to embed
            mode: QUERY or DOCUMENT mode
            **kwargs: Additional options

        Returns:
            numpy array of shape (embedding_dim,)
        """
        result = await self.embed_texts([text], mode=mode, **kwargs)
        return result[0]

    def get_dimension(self) -> int:
        """Get the embedding dimension for the current model."""
        if not self._model_name:
            # Return default dimension
            return next(iter(self.SUPPORTED_MODELS.values()))
        return self.SUPPORTED_MODELS.get(self._model_name, 768)

    def get_model_info(self) -> dict[str, Any]:
        """Get information about the current model."""
        return {
            "model_name": self._model_name or "not initialized",
            "dimension": self.get_dimension(),
            "device": "api",  # or "cuda", "cpu" for local models
            "max_sequence_length": 8192,  # TODO: Set your model's limit
        }

    async def cleanup(self) -> None:
        """Clean up resources."""
        self._initialized = False
        self._model_name = None
        # TODO: Close any API clients, release resources

    @property
    def is_initialized(self) -> bool:
        """Check if the plugin is initialized."""
        return self._initialized

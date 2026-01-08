"""Connector plugin template.

A connector ingests documents from external sources into Semantik.

Instructions:
1. Rename PLUGIN_ID to your connector name (lowercase, hyphens)
2. Update METADATA with your connector's info
3. Implement authenticate() to verify credentials
4. Implement load_documents() to yield documents
5. Update get_config_fields() and get_secret_fields() for your config
"""

from typing import ClassVar, Any, AsyncIterator
import hashlib


class MyConnector:
    """Document source connector using structural typing.

    No semantik imports required - uses protocol-based plugin system.
    """

    # Required class variables - CHANGE THESE
    PLUGIN_ID: ClassVar[str] = "my-connector"
    PLUGIN_TYPE: ClassVar[str] = "connector"
    PLUGIN_VERSION: ClassVar[str] = "1.0.0"
    METADATA: ClassVar[dict[str, Any]] = {
        "name": "My Connector",
        "description": "Connects to my data source",
        "icon": "database",
        "supports_sync": True,
    }

    def __init__(self, config: dict[str, Any]) -> None:
        """Initialize with configuration from Semantik UI."""
        self._config = config
        self._api_key = config.get("api_key")
        # TODO: Add your initialization

    async def authenticate(self) -> bool:
        """Verify credentials are valid.

        Returns:
            True if authentication succeeds.
        """
        # TODO: Implement authentication check
        if not self._api_key:
            return False
        return True

    async def load_documents(
        self, source_id: int | None = None
    ) -> AsyncIterator[dict[str, Any]]:
        """Yield documents from the source.

        Args:
            source_id: Optional source identifier for filtering.

        Yields:
            IngestedDocumentDict dictionaries.
        """
        # TODO: Implement document loading
        # Example:
        content = "Document content from source..."
        yield {
            "content": content,
            "unique_id": "doc-1",
            "source_type": self.PLUGIN_ID,
            "metadata": {
                "title": "Document Title",
                "url": "https://example.com/doc-1",
            },
            "content_hash": hashlib.sha256(content.encode()).hexdigest(),
        }

    @classmethod
    def get_config_fields(cls) -> list[dict[str, Any]]:
        """Define configuration fields for the Semantik UI.

        Returns:
            List of field definitions.
        """
        return [
            {
                "name": "base_url",
                "type": "text",
                "label": "Base URL",
                "description": "API endpoint URL",
                "required": True,
                "placeholder": "https://api.example.com",
            },
        ]

    @classmethod
    def get_secret_fields(cls) -> list[dict[str, Any]]:
        """Define which fields contain secrets (encrypted at rest).

        Returns:
            List of secret field definitions.
        """
        return [
            {
                "name": "api_key",
                "label": "API Key",
                "description": "API key for authentication",
                "required": True,
            },
        ]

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
            "display_name": cls.METADATA["name"],
            "description": cls.METADATA["description"],
        }

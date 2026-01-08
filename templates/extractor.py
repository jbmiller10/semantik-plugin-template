"""Extractor plugin template.

An extractor extracts structured information from text.

Instructions:
1. Rename PLUGIN_ID to your extractor name
2. Implement extract() with your extraction logic
3. Update supported_extractions() with your capabilities
"""

from typing import ClassVar, Any


class MyExtractor:
    """Extractor using structural typing.

    No semantik imports required - uses protocol-based plugin system.
    """

    # Required class variables - CHANGE THESE
    PLUGIN_ID: ClassVar[str] = "my-extractor"
    PLUGIN_TYPE: ClassVar[str] = "extractor"
    PLUGIN_VERSION: ClassVar[str] = "1.0.0"

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        """Initialize with optional configuration."""
        self._config = config or {}

    async def extract(
        self,
        text: str,
        extraction_types: list[str] | None = None,
        options: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Extract information from text.

        Args:
            text: Input text to extract from.
            extraction_types: Types to extract (see supported_extractions).
            options: Additional extraction options.

        Returns:
            ExtractionResultDict with requested extractions.
        """
        types = extraction_types or self.supported_extractions()
        result: dict[str, Any] = {}

        # TODO: Implement extraction logic for each type

        if "keywords" in types:
            # Placeholder: simple word extraction
            words = text.lower().split()[:10]
            result["keywords"] = list(set(words))

        if "entities" in types:
            # Placeholder: return empty list
            result["entities"] = []

        if "language" in types:
            result["language"] = "en"
            result["language_confidence"] = 0.9

        if "sentiment" in types:
            result["sentiment"] = 0.0  # Neutral

        if "summary" in types:
            result["summary"] = text[:200] + "..." if len(text) > 200 else text

        return result

    @classmethod
    def supported_extractions(cls) -> list[str]:
        """List supported extraction types.

        Returns:
            List of extraction type strings.
        """
        return ["keywords", "entities", "language", "sentiment", "summary"]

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
            "display_name": "My Extractor",
            "description": "Custom extractor plugin",
            "capabilities": {"extractions": cls.supported_extractions()},
        }

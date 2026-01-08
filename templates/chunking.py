"""Chunking plugin template.

A chunking plugin splits documents into smaller segments.

Instructions:
1. Rename PLUGIN_ID to your strategy name
2. Implement chunk() with your chunking logic
3. Implement validate_content() for input validation
4. Implement estimate_chunks() for progress estimation
"""

from typing import ClassVar, Any, Callable


class MyChunking:
    """Chunking strategy using structural typing.

    No semantik imports required - uses protocol-based plugin system.
    """

    # Required class variables - CHANGE THESE
    PLUGIN_ID: ClassVar[str] = "my-chunking"
    PLUGIN_TYPE: ClassVar[str] = "chunking"
    PLUGIN_VERSION: ClassVar[str] = "1.0.0"

    def chunk(
        self,
        content: str,
        config: dict[str, Any],
        progress_callback: Callable[[float], None] | None = None,
    ) -> list[dict[str, Any]]:
        """Split content into chunks.

        Args:
            content: Full text content to chunk.
            config: Chunking configuration with chunk_size, chunk_overlap, etc.
            progress_callback: Optional progress callback (0.0-1.0).

        Returns:
            List of ChunkDict dictionaries.
        """
        chunk_size = config.get("chunk_size", 500)
        overlap = config.get("chunk_overlap", 50)

        chunks = []
        start = 0
        idx = 0

        while start < len(content):
            end = start + chunk_size
            chunk_text = content[start:end]

            chunks.append({
                "content": chunk_text,
                "metadata": {
                    "chunk_index": idx,
                    "start_offset": start,
                    "end_offset": min(end, len(content)),
                },
            })

            if progress_callback:
                progress_callback(min(end / len(content), 1.0))

            start = end - overlap
            idx += 1

        return chunks

    def validate_content(self, content: str) -> tuple[bool, str | None]:
        """Validate content before chunking.

        Args:
            content: Text content to validate.

        Returns:
            Tuple of (is_valid, error_message). error_message is None if valid.
        """
        if not content or not content.strip():
            return False, "Content cannot be empty"
        if len(content) > 10_000_000:  # 10MB limit
            return False, "Content too large (max 10MB)"
        return True, None

    def estimate_chunks(self, content_length: int, config: dict[str, Any]) -> int:
        """Estimate the number of chunks for given content length.

        Args:
            content_length: Length of content in characters.
            config: Chunking configuration.

        Returns:
            Estimated number of chunks.
        """
        chunk_size = config.get("chunk_size", 500)
        overlap = config.get("chunk_overlap", 50)
        if chunk_size <= overlap:
            return 1
        return max(1, (content_length + chunk_size - overlap - 1) // (chunk_size - overlap))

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
            "display_name": "My Chunking",
            "description": "Custom chunking strategy",
        }

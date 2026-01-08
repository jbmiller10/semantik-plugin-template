"""Base contract tests that all plugins must pass.

Usage:
    class TestMyPlugin(BaseContractMixin):
        @pytest.fixture
        def plugin_class(self):
            return MyPlugin
"""

from __future__ import annotations

import re
from typing import Any

import pytest

# Valid plugin types
VALID_PLUGIN_TYPES = {"connector", "embedding", "chunking", "reranker", "extractor", "agent"}

# Semver regex pattern
SEMVER_REGEX = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)"
    r"(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?"
    r"(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
)

# Plugin ID regex - lowercase alphanumeric with hyphens/underscores
PLUGIN_ID_REGEX = re.compile(r"^[a-z0-9][a-z0-9_-]*[a-z0-9]$|^[a-z0-9]$")


class BaseContractMixin:
    """Mixin class providing base contract tests for all plugin types.

    Subclasses must provide a `plugin_class` fixture that returns the
    plugin class to test.
    """

    @pytest.fixture
    def plugin_class(self) -> type:
        """Override this fixture to return your plugin class."""
        raise NotImplementedError("Subclasses must provide plugin_class fixture")

    @pytest.fixture
    def plugin_instance(self, plugin_class: type, empty_config: dict) -> Any:
        """Create a plugin instance with empty config."""
        return plugin_class(empty_config)

    # =========================================================================
    # PLUGIN_ID Tests
    # =========================================================================

    def test_has_plugin_id(self, plugin_class: type) -> None:
        """Plugin class must have PLUGIN_ID class variable."""
        assert hasattr(plugin_class, "PLUGIN_ID"), "Missing PLUGIN_ID class variable"

    def test_plugin_id_is_string(self, plugin_class: type) -> None:
        """PLUGIN_ID must be a string."""
        assert isinstance(plugin_class.PLUGIN_ID, str), "PLUGIN_ID must be a string"

    def test_plugin_id_not_empty(self, plugin_class: type) -> None:
        """PLUGIN_ID must not be empty."""
        assert len(plugin_class.PLUGIN_ID) > 0, "PLUGIN_ID must not be empty"

    def test_plugin_id_format(self, plugin_class: type) -> None:
        """PLUGIN_ID must be lowercase alphanumeric with hyphens/underscores."""
        assert PLUGIN_ID_REGEX.match(plugin_class.PLUGIN_ID), (
            f"PLUGIN_ID '{plugin_class.PLUGIN_ID}' has invalid format. "
            "Must be lowercase alphanumeric with hyphens or underscores."
        )

    # =========================================================================
    # PLUGIN_TYPE Tests
    # =========================================================================

    def test_has_plugin_type(self, plugin_class: type) -> None:
        """Plugin class must have PLUGIN_TYPE class variable."""
        assert hasattr(plugin_class, "PLUGIN_TYPE"), "Missing PLUGIN_TYPE class variable"

    def test_plugin_type_is_string(self, plugin_class: type) -> None:
        """PLUGIN_TYPE must be a string."""
        assert isinstance(plugin_class.PLUGIN_TYPE, str), "PLUGIN_TYPE must be a string"

    def test_plugin_type_is_valid(self, plugin_class: type) -> None:
        """PLUGIN_TYPE must be one of the valid types."""
        assert plugin_class.PLUGIN_TYPE in VALID_PLUGIN_TYPES, (
            f"PLUGIN_TYPE '{plugin_class.PLUGIN_TYPE}' is not valid. "
            f"Must be one of: {', '.join(sorted(VALID_PLUGIN_TYPES))}"
        )

    # =========================================================================
    # PLUGIN_VERSION Tests
    # =========================================================================

    def test_has_plugin_version(self, plugin_class: type) -> None:
        """Plugin class must have PLUGIN_VERSION class variable."""
        assert hasattr(plugin_class, "PLUGIN_VERSION"), "Missing PLUGIN_VERSION class variable"

    def test_plugin_version_is_string(self, plugin_class: type) -> None:
        """PLUGIN_VERSION must be a string."""
        assert isinstance(plugin_class.PLUGIN_VERSION, str), "PLUGIN_VERSION must be a string"

    def test_plugin_version_is_semver(self, plugin_class: type) -> None:
        """PLUGIN_VERSION must follow semantic versioning."""
        assert SEMVER_REGEX.match(plugin_class.PLUGIN_VERSION), (
            f"PLUGIN_VERSION '{plugin_class.PLUGIN_VERSION}' is not valid semver. "
            "Expected format: X.Y.Z (e.g., '1.0.0', '2.1.0-beta')"
        )

    # =========================================================================
    # get_manifest() Tests
    # =========================================================================

    def test_has_get_manifest(self, plugin_class: type) -> None:
        """Plugin class must have get_manifest class method."""
        assert hasattr(plugin_class, "get_manifest"), "Missing get_manifest method"
        assert callable(plugin_class.get_manifest), "get_manifest must be callable"

    def test_get_manifest_returns_dict(self, plugin_class: type) -> None:
        """get_manifest() must return a dictionary."""
        manifest = plugin_class.get_manifest()
        assert isinstance(manifest, dict), "get_manifest() must return a dict"

    def test_manifest_has_required_fields(self, plugin_class: type) -> None:
        """Manifest must contain id, type, and version fields."""
        manifest = plugin_class.get_manifest()
        required_fields = {"id", "type", "version"}
        missing = required_fields - set(manifest.keys())
        assert not missing, f"Manifest missing required fields: {missing}"

    def test_manifest_id_matches_plugin_id(self, plugin_class: type) -> None:
        """Manifest id must match PLUGIN_ID."""
        manifest = plugin_class.get_manifest()
        assert manifest.get("id") == plugin_class.PLUGIN_ID, (
            f"Manifest id '{manifest.get('id')}' does not match "
            f"PLUGIN_ID '{plugin_class.PLUGIN_ID}'"
        )

    def test_manifest_type_matches_plugin_type(self, plugin_class: type) -> None:
        """Manifest type must match PLUGIN_TYPE."""
        manifest = plugin_class.get_manifest()
        assert manifest.get("type") == plugin_class.PLUGIN_TYPE, (
            f"Manifest type '{manifest.get('type')}' does not match "
            f"PLUGIN_TYPE '{plugin_class.PLUGIN_TYPE}'"
        )

    def test_manifest_version_matches_plugin_version(self, plugin_class: type) -> None:
        """Manifest version must match PLUGIN_VERSION."""
        manifest = plugin_class.get_manifest()
        assert manifest.get("version") == plugin_class.PLUGIN_VERSION, (
            f"Manifest version '{manifest.get('version')}' does not match "
            f"PLUGIN_VERSION '{plugin_class.PLUGIN_VERSION}'"
        )

    # =========================================================================
    # Instantiation Tests
    # =========================================================================

    def test_can_instantiate_with_empty_config(self, plugin_class: type) -> None:
        """Plugin must be instantiable with empty config."""
        instance = plugin_class({})
        assert instance is not None

    def test_can_instantiate_with_none_config(self, plugin_class: type) -> None:
        """Plugin must be instantiable with None config."""
        instance = plugin_class(None)
        assert instance is not None

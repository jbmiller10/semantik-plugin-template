# Semantik Plugin Template

A template repository for creating Semantik plugins.

## Quick Start

1. **Use this template**: Click "Use this template" on GitHub or clone manually
2. **Choose your plugin type**: Copy a template from `templates/`
3. **Rename everything**: Replace `CHANGEME` throughout the codebase
4. **Implement your plugin**: Edit `src/semantik_plugin_*/provider.py`
5. **Test locally**: Install in your Semantik container
6. **Publish**: Push to GitHub for git-based installation

## AI Assistant Skills

This repo includes skills for both **Claude Code** and **OpenAI Codex** for guided plugin development. When using either tool in this repo, it can help you:

- Create plugins for any of the 6 types
- Generate boilerplate from templates
- Explain protocol requirements
- Debug common issues

### Claude Code

```
Ask Claude: "Help me create a connector plugin for Notion"
```

Skills location: `.claude/skills/semantik-plugin-development/`

### OpenAI Codex

```
$semantik-plugin-development
Create a connector plugin for Notion
```

Skills location: `.codex/skills/semantik-plugin-development/`

## Templates

Ready-to-use templates in `templates/`:

| File | Description |
|------|-------------|
| `connector.py` | Document source connector |
| `embedding.py` | Embedding model provider |
| `chunking.py` | Text chunking strategy |
| `reranker.py` | Search result reranker |
| `extractor.py` | Entity/metadata extractor |
| `agent.py` | LLM-powered agent |
| `pyproject.toml` | Package configuration |

Copy a template to get started:

```bash
cp templates/connector.py src/my_plugin/connector.py
# Edit PLUGIN_ID, PLUGIN_VERSION, and implement methods
```

## Directory Structure

```
semantik-plugin-CHANGEME/
├── pyproject.toml           # Package metadata and entry points
├── Makefile                 # Development commands
├── README.md                # This file
├── LICENSE                  # MIT license
├── .gitignore
├── .github/
│   └── workflows/
│       └── ci.yml           # GitHub Actions CI
├── .claude/                 # Claude Code skill
│   └── skills/
│       └── semantik-plugin-development/
├── .codex/                  # OpenAI Codex skill
│   └── skills/
│       └── semantik-plugin-development/
├── templates/               # Plugin templates for all 6 types
├── tests/
│   ├── conftest.py          # Shared test fixtures
│   ├── contract/            # Protocol contract tests
│   │   ├── base.py          # Base contract (all plugins)
│   │   ├── connector.py
│   │   ├── embedding.py
│   │   ├── chunking.py
│   │   ├── reranker.py
│   │   ├── extractor.py
│   │   └── agent.py
│   └── test_plugin.py       # Example tests
└── src/
    └── semantik_plugin_CHANGEME/
        ├── __init__.py      # Re-exports your plugin class
        └── provider.py      # Your plugin implementation
```

## Renaming Checklist

Replace these placeholders throughout the project:

- [ ] `CHANGEME` - Your plugin ID (e.g., `openai-embeddings`)
- [ ] `semantik_plugin_CHANGEME` - Python package name (e.g., `semantik_plugin_openai`)
- [ ] `CHANGEMEPlugin` - Plugin class name (e.g., `OpenAIEmbeddingPlugin`)
- [ ] `Your Name` / `you@example.com` - Your contact info
- [ ] `yourusername` - Your GitHub username

## Plugin Types

Semantik supports these plugin types:

| Type | Base Class | Purpose |
|------|------------|---------|
| `connector` | Protocol-based | Load documents from sources |
| `embedding` | Protocol-based | Generate text embeddings |
| `chunking` | Protocol-based | Split documents into chunks |
| `reranker` | Protocol-based | Re-rank search results |
| `extractor` | Protocol-based | Extract metadata from text |
| `agent` | Protocol-based | LLM-powered capabilities |

**Note**: Plugins can be created with zero semantik imports using structural typing (protocols).

## Installation (Development)

```bash
# Install in editable mode for development
pip install -e .

# Or install from GitHub
pip install git+https://github.com/yourusername/semantik-plugin-CHANGEME.git
```

## Development

### Quick Commands

```bash
make help        # Show all available commands
make dev         # Install with dev dependencies
make lint        # Run ruff linter
make format      # Format code with ruff
make typecheck   # Run mypy type checker
make test        # Run pytest
make validate    # Run all checks (lint + typecheck + test)
```

### Testing Your Plugin

This template includes **contract tests** that verify your plugin meets the semantik protocol requirements.

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_plugin.py
```

### Using Contract Tests

Contract tests are pytest mixins that verify protocol compliance. Use them to test your plugin:

```python
# tests/test_my_plugin.py
import pytest
from tests.contract import EmbeddingContractMixin
from my_plugin import MyEmbeddingPlugin

class TestMyEmbeddingPlugin(EmbeddingContractMixin):
    @pytest.fixture
    def plugin_class(self):
        return MyEmbeddingPlugin

    # Add plugin-specific tests
    def test_my_custom_behavior(self, plugin_instance):
        # ...
```

Available mixins:
- `BaseContractMixin` - Base requirements (all plugins)
- `ConnectorContractMixin` - Connector plugins
- `EmbeddingContractMixin` - Embedding plugins
- `ChunkingContractMixin` - Chunking plugins
- `RerankerContractMixin` - Reranker plugins
- `ExtractorContractMixin` - Extractor plugins
- `AgentContractMixin` - Agent plugins

### What Contract Tests Verify

**Base requirements (all plugins):**
- `PLUGIN_ID` - valid lowercase identifier
- `PLUGIN_TYPE` - one of the 6 valid types
- `PLUGIN_VERSION` - valid semver format
- `get_manifest()` - returns dict with id, type, version

**Type-specific requirements:**
- Method signatures match protocol
- Return types are correct
- Required fields are present in returned dicts

## Continuous Integration

This template includes a GitHub Actions workflow (`.github/workflows/ci.yml`) that runs:

- **Lint**: ruff check and format verification
- **Type Check**: mypy strict mode
- **Test**: pytest on Python 3.11 and 3.12 (matching semantik's requirements)

CI runs automatically on push and pull requests to `main`.

## Publishing

1. Push your repository to GitHub
2. Create a release/tag for versioning
3. Users install with:

```bash
pip install git+https://github.com/yourusername/semantik-plugin-CHANGEME.git

# Or pin to a version:
pip install git+https://github.com/yourusername/semantik-plugin-CHANGEME.git@v1.0.0
```

## Resources

- [Semantik Plugin Documentation](https://github.com/jbmiller10/semantik/blob/main/docs/EMBEDDING_PLUGINS.md)
- [Example: OpenAI Plugin](https://github.com/jbmiller10/semantik-plugin-openai)

# Semantik Plugin Template

A template repository for creating Semantik plugins.

## Quick Start

1. **Use this template**: Click "Use this template" on GitHub or clone manually
2. **Rename everything**: Replace `CHANGEME` throughout the codebase
3. **Implement your plugin**: Edit `src/semantik_plugin_*/provider.py`
4. **Test locally**: Install in your Semantik container
5. **Publish**: Push to GitHub for git-based installation

## Directory Structure

```
semantik-plugin-CHANGEME/
├── pyproject.toml           # Package metadata and entry points
├── README.md                # This file
├── LICENSE                  # MIT license
├── .gitignore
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
| `embedding` | `BaseEmbeddingPlugin` | Generate text embeddings |
| `chunking` | `ChunkingStrategy` | Split documents into chunks |
| `connector` | `BaseConnector` | Load documents from sources |
| `reranker` | `SemanticPlugin` | Re-rank search results |
| `extractor` | `SemanticPlugin` | Extract metadata from text |

## Installation (Development)

```bash
# Install in editable mode for development
pip install -e .

# Or install from GitHub
pip install git+https://github.com/yourusername/semantik-plugin-CHANGEME.git
```

## Testing Your Plugin

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest
```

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

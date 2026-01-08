.PHONY: install dev lint format typecheck test validate clean help

# Default Python interpreter
PYTHON ?= python3

help:
	@echo "Semantik Plugin Development"
	@echo ""
	@echo "Available targets:"
	@echo "  install    - Install package in editable mode"
	@echo "  dev        - Install with dev dependencies"
	@echo "  lint       - Run ruff linter"
	@echo "  format     - Format code with ruff"
	@echo "  typecheck  - Run mypy type checker"
	@echo "  test       - Run pytest"
	@echo "  validate   - Run all checks (lint + typecheck + test)"
	@echo "  clean      - Remove build artifacts"

install:
	$(PYTHON) -m pip install -e .

dev:
	$(PYTHON) -m pip install -e ".[dev]"

lint:
	ruff check src/ tests/

format:
	ruff format src/ tests/
	ruff check --fix src/ tests/

typecheck:
	mypy src/

test:
	pytest tests/ -v

validate: lint typecheck test
	@echo ""
	@echo "All checks passed!"

clean:
	rm -rf build/ dist/ *.egg-info src/*.egg-info .mypy_cache/ .pytest_cache/ .ruff_cache/
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true

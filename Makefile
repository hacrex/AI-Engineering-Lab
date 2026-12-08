.PHONY: help install lint test run-project clean

PROJECT ?= 01-llm-applications/document-summarizer

help:
	@echo "install       - install dev dependencies for $(PROJECT)"
	@echo "lint          - run ruff over the repo"
	@echo "test          - run tests for $(PROJECT)"
	@echo "run-project   - start the $(PROJECT) API locally"

install:
	cd $(PROJECT) && python -m pip install -e ".[dev]"

lint:
	python -m ruff check .
	python -m ruff format --check .

test:
	cd $(PROJECT) && python -m pytest

run-project:
	cd $(PROJECT) && python -m uvicorn document_summarizer.api:app --host 127.0.0.1 --port 8000

# Development Guide

## Suggested local prerequisites
- Git
- Python 3.11+ (check the selected project's pinned version)
- Docker or Podman with Compose support
- Optional Node.js for projects with a web UI
- Optional local model runtime such as Ollama

## First run
1. Clone the repository.
2. Choose one project from `docs/PROJECT-INDEX.md`.
3. Follow that project's README. Project-specific dependencies are intentionally not installed globally.
4. Copy `.env.example` only if the project requires environment variables.
5. Run tests before starting services.

## Dependency policy
Each implementation should declare its own dependencies. Avoid a root-level mega-environment. Use lockfiles for reproducible applications and document optional GPU dependencies separately.

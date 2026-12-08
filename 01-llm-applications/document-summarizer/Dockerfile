FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml README.md ./
COPY src ./src

RUN pip install --no-cache-dir .

EXPOSE 8000

# Local-first: bind loopback inside the container; override for orchestrated
# deployments where the platform provides its own network policy.
CMD ["uvicorn", "document_summarizer.api:app", "--host", "0.0.0.0", "--port", "8000"]

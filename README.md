# AI RAG Knowledge Assistant

[![Python Check](https://github.com/rishitha-cloud201/ai-rag-knowledge-assistant/actions/workflows/python-check.yml/badge.svg)](https://github.com/rishitha-cloud201/ai-rag-knowledge-assistant/actions/workflows/python-check.yml)

A document question-answering API that demonstrates **retrieval-augmented generation (RAG)** using Python, FastAPI, Sentence Transformers, ChromaDB and an optional OpenAI model.

The application accepts TXT, Markdown and text-based PDF files, extracts text, indexes overlapping chunks and retrieves semantically relevant passages. If an OpenAI key is configured, the application sends those passages to a language model for a contextual answer. Without a key it returns an extractive context preview, **not an LLM-generated answer**.

## Try it locally

Requires Python 3.11.

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
uvicorn app.main:app --reload
```

Visit [http://localhost:8000/docs](http://localhost:8000/docs) for interactive Swagger API documentation. The embedding model is downloaded on first use, so network access may be needed.

### Example API workflow

```bash
curl -X POST http://localhost:8000/api/v1/documents/upload \
  -F "file=@notes.txt"

curl -X POST http://localhost:8000/api/v1/questions/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"What is described in my notes?"}'
```

**Routes:** `GET /`, `GET /api/v1/health`, `POST /api/v1/documents/upload`, `POST /api/v1/questions/ask`.

## Architecture

```text
Uploaded document (TXT / Markdown / text PDF)
    -> text extraction -> chunking -> sentence embeddings
    -> persistent ChromaDB collection
Question -> query embedding -> nearest passages
    -> optional OpenAI generation OR retrieved-context fallback
    -> answer + retrieved source metadata
```

For more detail, see [architecture notes](docs/architecture.md).

## Tests and verification

```bash
python -m pytest -q
```

GitHub Actions runs the Python test suite. The included API tests validate root/health and request validation. They are **not** a comprehensive evaluation of semantic retrieval quality, generated-answer faithfulness, security, or system throughput.

## Known limitations

- Source passages may be imperfect matches; retrieval relevance does not guarantee factual correctness.
- The project does not include a curated evaluation dataset or automated hallucination scoring.
- Upload limits, authentication, prompt-injection defenses, data retention and multi-tenant isolation need further work before any production use.
- Image-only PDFs need OCR, which is not implemented.
- External model calls require an API key and may incur costs. Never commit secrets or sensitive source documents.
- First-use embedding downloads and persistence require suitable local storage and network configuration.

This is a portfolio learning project, not a claim of production deployment.

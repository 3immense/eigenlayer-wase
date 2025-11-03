# EigenLayer WASE Manga Search MVP

This repository contains a lightweight FastAPI backend that mirrors the architecture of
the proposed manga search engine. The implementation focuses on providing the API surface
and service orchestration described in the system design while using in-memory mocks for
the heavy components (vector store, embedding models, and Qwen-VL reranking).

## Features

- `/api/upload/manga`: accept uploaded archives and register placeholder page metadata.
- `/api/search/text`: text-to-page search combining image and text embeddings.
- `/api/search/image`: screenshot-driven search with optional textual hint.
- `/health`: healthcheck endpoint for deployment probes.

## Running locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Project structure

```
app/
├── main.py              # FastAPI application entrypoint
├── routers/             # API routers grouped by domain
├── models/              # Pydantic schemas for request/response payloads
└── services/            # Mock services (embedding, vector store, reranker, ingestion)
```

Each service encapsulates the behaviour of the real system components and can be swapped
for production implementations without changing the API layer.

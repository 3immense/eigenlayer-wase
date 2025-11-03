"""FastAPI application exposing endpoints for the manga search engine MVP."""
from __future__ import annotations

from fastapi import FastAPI

from app.routers import ingestion, search

app = FastAPI(title="EigenLayer WASE Manga Search", version="0.1.0")

app.include_router(ingestion.router, prefix="/api")
app.include_router(search.router, prefix="/api")


@app.get("/health", tags=["system"])
def healthcheck() -> dict[str, str]:
    """Return a simple healthcheck payload."""
    return {"status": "ok"}

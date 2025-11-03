"""Endpoints responsible for ingesting manga assets into the vector store."""
from __future__ import annotations

from typing import Any

from fastapi import APIRouter, UploadFile

from app.services.ingestion import MangaIngestionService

router = APIRouter(prefix="/upload", tags=["ingestion"])

ingestion_service = MangaIngestionService()


@router.post("/manga")
async def upload_manga_archive(archive: UploadFile) -> dict[str, Any]:
    """Ingest an uploaded archive (zip/tar) and return metadata for the stored pages."""
    stored_items = await ingestion_service.process_archive(archive)
    return {"stored": stored_items}

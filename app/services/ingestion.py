"""Business logic for ingesting manga assets."""
from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

from fastapi import UploadFile

from app.services.vector_store import VectorStoreClient


class MangaIngestionService:
    """High level ingestion orchestration coordinating parsing and vectorization."""

    def __init__(self, storage_root: Path | None = None) -> None:
        self.storage_root = storage_root or Path("data/uploads")
        self.vector_store = VectorStoreClient()

    async def process_archive(self, archive: UploadFile) -> list[dict[str, Any]]:
        """
        Process an uploaded archive.

        This MVP implementation stores the file on disk and simulates vectorisation by
        dispatching async tasks. Actual image extraction and OCR are intentionally left as
        TODOs to keep the sample lightweight.
        """

        target_dir = self.storage_root / archive.filename.replace(".zip", "")
        target_dir.mkdir(parents=True, exist_ok=True)

        # Persist the uploaded file chunk-wise.
        destination = target_dir / archive.filename
        with destination.open("wb") as file_handle:
            while chunk := await archive.read(1024 * 1024):
                file_handle.write(chunk)

        # Simulate processing latency and return placeholder metadata.
        await asyncio.sleep(0.1)
        placeholder_item = {
            "series": "unknown",
            "volume": "unknown",
            "chapter": "unknown",
            "page": 1,
            "path": str(destination),
            "ocr_text": None,
        }

        await self.vector_store.upsert_documents([placeholder_item])
        return [placeholder_item]

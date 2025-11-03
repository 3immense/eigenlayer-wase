"""Lightweight in-memory vector store emulating Qdrant behaviour."""
from __future__ import annotations

import asyncio
from typing import Iterable


class VectorStoreClient:
    """Store documents in-memory and return deterministic mock search results."""

    def __init__(self) -> None:
        self._documents: list[dict] = []

    async def upsert_documents(self, documents: Iterable[dict]) -> None:
        await asyncio.sleep(0.01)
        self._documents.extend(documents)

    async def search(
        self,
        *,
        text_embedding: list[float] | None,
        image_embedding: list[float] | None,
        top_k: int,
    ) -> list[dict]:
        await asyncio.sleep(0.01)
        if not self._documents:
            return []

        # For the MVP we simply return the most recent documents with synthetic scores.
        results: list[dict] = []
        for index, document in enumerate(reversed(self._documents[:top_k]), start=1):
            score = 1.0 - index * 0.05
            results.append(
                {
                    "chapter": document.get("chapter", "unknown"),
                    "score": score,
                    "page": document.get("page", 0),
                    "path": document.get("path", ""),
                    "explanation": document.get("ocr_text"),
                }
            )
        return results

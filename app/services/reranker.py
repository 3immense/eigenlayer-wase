"""Mock Qwen-VL reranker used to annotate results with explanations."""
from __future__ import annotations

import asyncio

from app.models.search import SearchHit


class QwenReranker:
    """Stub that pretends to run a multimodal validation step."""

    async def rerank(self, query: str, hits: list[SearchHit]) -> list[SearchHit]:
        await asyncio.sleep(0.05)
        for position, hit in enumerate(hits, start=1):
            hit.explanation = (
                hit.explanation
                or f"Mock explanation #{position} verifying match for '{query or 'image'}'."
            )
            hit.score -= position * 0.01
        return hits

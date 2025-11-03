"""Embedding service wrapping access to underlying foundation models."""
from __future__ import annotations

import asyncio


class EmbeddingService:
    """Simulates access to SigLIP/CLIP for images and E5 for text."""

    async def embed_text(self, text: str) -> list[float]:
        await asyncio.sleep(0.01)
        return self._mock_vector(text, prefix="text")

    async def embed_text_for_image(self, text: str) -> list[float]:
        await asyncio.sleep(0.01)
        return self._mock_vector(text, prefix="image_text")

    async def embed_image(self, image_b64: str) -> list[float]:
        await asyncio.sleep(0.01)
        return self._mock_vector(image_b64, prefix="image")

    def _mock_vector(self, seed: str, prefix: str) -> list[float]:
        # Create a deterministic vector from a string seed to keep the MVP simple.
        base = sum(ord(char) for char in f"{prefix}:{seed}")
        return [(base % 100) / 100.0 for _ in range(10)]

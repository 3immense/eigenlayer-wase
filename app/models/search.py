"""Pydantic models for search requests and responses."""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class TextSearchRequest(BaseModel):
    """Schema for text-based search requests."""

    query: str = Field(..., description="Natural language description or dialogue snippet")
    top_k: int = Field(10, ge=1, le=50, description="Number of candidates to retrieve")
    rerank: bool = Field(True, description="Whether to run Qwen-VL re-ranking")


class ImageSearchRequest(BaseModel):
    """Schema for image-based search requests (image supplied as base64)."""

    image_b64: str = Field(..., description="Base64 encoded reference panel")
    query: str | None = Field(
        default=None,
        description="Optional textual hint to combine with the image embedding",
    )
    top_k: int = Field(10, ge=1, le=50)
    rerank: bool = Field(True)


class SearchHit(BaseModel):
    """Single retrieval hit spanning the vector and reranker outputs."""

    chapter: str
    score: float
    evidence_page: int = Field(..., alias="page")
    image_path: str = Field(..., alias="path")
    explanation: str | None = None

    class Config:
        populate_by_name = True


class SearchResult(BaseModel):
    """Top level search response container."""

    query: str
    modality: Literal["text", "image"]
    hits: list[SearchHit]

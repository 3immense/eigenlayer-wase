"""Search orchestration service."""
from __future__ import annotations

from app.models.search import ImageSearchRequest, SearchHit, SearchResult, TextSearchRequest
from app.services.embedding import EmbeddingService
from app.services.reranker import QwenReranker
from app.services.vector_store import VectorStoreClient


class MangaSearchService:
    """Coordinate retrieval across multimodal embeddings and reranking."""

    def __init__(self) -> None:
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStoreClient()
        self.reranker = QwenReranker()

    async def search_by_text(self, request: TextSearchRequest) -> SearchResult:
        text_embedding = await self.embedding_service.embed_text(request.query)
        image_embedding = await self.embedding_service.embed_text_for_image(request.query)

        candidates = await self.vector_store.search(
            text_embedding=text_embedding,
            image_embedding=image_embedding,
            top_k=request.top_k,
        )

        hits = [SearchHit(**candidate) for candidate in candidates]

        if request.rerank:
            hits = await self.reranker.rerank(request.query, hits)

        return SearchResult(query=request.query, modality="text", hits=hits)

    async def search_by_image(self, request: ImageSearchRequest) -> SearchResult:
        image_embedding = await self.embedding_service.embed_image(request.image_b64)
        text_embedding = None
        if request.query:
            text_embedding = await self.embedding_service.embed_text(request.query)

        candidates = await self.vector_store.search(
            text_embedding=text_embedding,
            image_embedding=image_embedding,
            top_k=request.top_k,
        )

        hits = [SearchHit(**candidate) for candidate in candidates]

        if request.rerank:
            hits = await self.reranker.rerank(request.query or "", hits)

        return SearchResult(query=request.query or "image_query", modality="image", hits=hits)

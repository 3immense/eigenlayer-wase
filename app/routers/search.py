"""Search endpoints for the manga retrieval system."""
from __future__ import annotations

from fastapi import APIRouter

from app.models.search import ImageSearchRequest, SearchResult, TextSearchRequest
from app.services.search import MangaSearchService

router = APIRouter(prefix="/search", tags=["search"])

search_service = MangaSearchService()


@router.post("/text", response_model=SearchResult)
async def text_search(request: TextSearchRequest) -> SearchResult:
    """Perform a cross-modal search given a natural language query."""
    return await search_service.search_by_text(request)


@router.post("/image", response_model=SearchResult)
async def image_search(request: ImageSearchRequest) -> SearchResult:
    """Search by supplying a reference image (e.g. a panel screenshot)."""
    return await search_service.search_by_image(request)

from fastapi import APIRouter

from backend.app.schemas.search import SearchRequest, SearchResponse
from backend.app.embeddings.embedding_service import EmbeddingService
from backend.app.vector_store.search_service import SearchService

router = APIRouter()

embedding_service = EmbeddingService()
search_service = SearchService()


@router.post("/search", response_model=list[SearchResponse])
def search(request: SearchRequest):
    query_vector = embedding_service.embed(request.query)

    results = search_service.search(
        query_vector=query_vector,
        limit=request.limit,
    )

    response = []

    for result in results:
        response.append(
            SearchResponse(
                content=result.payload["content"],
                score=result.score,
                metadata=result.payload["metadata"],
            )
        )

    return response
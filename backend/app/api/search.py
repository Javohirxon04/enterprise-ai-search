from fastapi import APIRouter, HTTPException

from backend.app.schemas.search import SearchRequest, SearchResponse
from backend.app.embeddings.embedding_service import EmbeddingService
from backend.app.vector_store.search_service import SearchService

router = APIRouter()

embedding_service = EmbeddingService()
search_service = SearchService()


@router.post("/search", response_model=list[SearchResponse])
def search(request: SearchRequest):

    if not request.query or not request.query.strip():
        raise HTTPException(status_code=400, detail="Qidiruv so'rovi bo'sh bo'lishi mumkin emas.")

    try:
        query_vector = embedding_service.embed(request.query)

        results = search_service.search(
            query_vector=query_vector,
            query_text=request.query,
            limit=20,   # ko'proq kandidat olib, hybrid tarzda qayta saralaymiz
            department=request.department,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Qidiruvda kutilmagan xatolik yuz berdi: {e}")

    results = results[:request.limit]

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
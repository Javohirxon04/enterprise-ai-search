from fastapi import APIRouter

from backend.app.vector_store.qdrant_service import QdrantService

router = APIRouter()

qdrant = QdrantService()


@router.get("/documents")
def get_documents():
    return qdrant.get_documents()


@router.delete("/documents")
def delete_documents():
    qdrant.delete_collection()
    qdrant.create_collection()

    return {
        "message": "Collection recreated successfully."
    }
import pytest

from backend.app.llm.llm_service import LLMService
from backend.app.vector_store.qdrant_service import QdrantService
from backend.app.vector_store.search_service import SearchService


def test_llm_service_requires_api_key(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    with pytest.raises(ValueError):
        LLMService()


def test_qdrant_service_wraps_connection_failure(monkeypatch):
    monkeypatch.setenv("QDRANT_HOST", "localhost")
    monkeypatch.setenv("QDRANT_PORT", "1")  # hech kim tinglamaydigan port

    service = QdrantService(collection_name="does_not_matter")

    with pytest.raises(ConnectionError):
        service.create_collection()


def test_search_service_wraps_connection_failure(monkeypatch):
    monkeypatch.setenv("QDRANT_HOST", "localhost")
    monkeypatch.setenv("QDRANT_PORT", "1")

    service = SearchService(collection_name="does_not_matter")

    with pytest.raises(ConnectionError):
        service.search(query_vector=[0.1] * 384, limit=1)

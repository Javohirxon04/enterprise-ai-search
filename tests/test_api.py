from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import backend.app.api.documents as documents_module
import backend.app.api.search as search_module
import backend.app.api.upload as upload_module
from backend.app.main import app
from backend.app.services.indexing_service import IndexingService
from backend.app.vector_store.qdrant_service import QdrantService
from backend.app.vector_store.search_service import SearchService

client = TestClient(app)


@pytest.fixture
def isolated_backend(monkeypatch, qdrant_collection):
    """upload/search/documents endpointlarini vaqtinchalik, alohida
    Qdrant kolleksiyasiga yo'naltiradi — real "documents" kolleksiyasidagi
    demo ma'lumotlarga (xodimlar va h.k.) tegmaslik uchun."""
    monkeypatch.setattr(
        upload_module, "indexing_service", IndexingService(collection_name=qdrant_collection)
    )
    monkeypatch.setattr(
        search_module, "search_service", SearchService(collection_name=qdrant_collection)
    )
    monkeypatch.setattr(
        documents_module, "qdrant", QdrantService(collection_name=qdrant_collection)
    )

    return qdrant_collection


def test_upload_rejects_unsupported_file_type():
    response = client.post(
        "/upload",
        files={"file": ("sample.exe", b"binary data", "application/octet-stream")},
    )

    assert response.status_code == 400


def test_upload_rejects_empty_file(isolated_backend):
    response = client.post(
        "/upload",
        files={"file": ("empty.txt", b"", "text/plain")},
    )

    assert response.status_code == 400


def test_upload_then_search_finds_uploaded_content(isolated_backend):
    upload_response = client.post(
        "/upload",
        files={
            "file": (
                "sample.txt",
                b"Bexruz Karimov Backend Developer lavozimida ishlaydi.",
                "text/plain",
            )
        },
        data={"department": "engineering"},
    )

    assert upload_response.status_code == 200
    assert upload_response.json()["department"] == "engineering"

    search_response = client.post("/search", json={"query": "Bexruz Karimov"})

    assert search_response.status_code == 200
    results = search_response.json()
    assert len(results) >= 1
    assert "Bexruz" in results[0]["content"]


def test_search_rejects_empty_query():
    response = client.post("/search", json={"query": "   "})

    assert response.status_code == 400


def test_documents_endpoint_lists_uploaded_documents(isolated_backend):
    client.post(
        "/upload",
        files={"file": ("sample.txt", b"Test hujjat matni.", "text/plain")},
    )

    response = client.get("/documents")

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_delete_document_removes_it_from_search_and_disk(isolated_backend):
    client.post(
        "/upload",
        files={
            "file": (
                "delete-me.txt",
                b"Vaqtinchalik o'chiriladigan hujjat.",
                "text/plain",
            )
        },
    )

    file_path = Path("uploads") / "delete-me.txt"
    assert file_path.exists()

    delete_response = client.delete("/documents/delete-me.txt")

    assert delete_response.status_code == 200
    assert delete_response.json()["chunks_removed"] >= 1
    assert not file_path.exists()

    search_response = client.post("/search", json={"query": "o'chiriladigan hujjat"})
    file_names = [r["metadata"]["file_name"] for r in search_response.json()]
    assert "delete-me.txt" not in file_names


def test_delete_document_missing_file_returns_404(isolated_backend):
    response = client.delete("/documents/does-not-exist.txt")

    assert response.status_code == 404


def test_chat_rejects_empty_question():
    response = client.post(
        "/chat",
        json={"conversation_id": "test-empty-question", "question": "  "},
    )

    assert response.status_code == 400

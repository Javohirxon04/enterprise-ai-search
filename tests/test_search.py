from backend.app.embeddings.embedding_service import EmbeddingService
from backend.app.vector_store.qdrant_service import QdrantService
from backend.app.vector_store.search_service import SearchService


def _seed(collection_name, embedding_service):
    qdrant = QdrantService(collection_name=collection_name)
    qdrant.create_collection()

    entries = [
        (
            "Surayyo Rahimov Android Developer lavozimida ishlaydi.",
            {"file_name": "sample.txt", "department": "mobile"},
        ),
        (
            "Ofis Toshkent shahrida joylashgan.",
            {"file_name": "sample.txt", "department": "mobile"},
        ),
        (
            "Alisher HR bo'limida ishlaydi.",
            {"file_name": "sample.txt", "department": "hr"},
        ),
    ]

    qdrant.upsert(
        [
            {
                "chunk_id": index,
                "content": content,
                "vector": embedding_service.embed(content),
                "metadata": metadata,
            }
            for index, (content, metadata) in enumerate(entries, start=1)
        ]
    )


def test_search_finds_relevant_chunk_by_name(qdrant_collection):
    embedding_service = EmbeddingService()
    _seed(qdrant_collection, embedding_service)

    search_service = SearchService(collection_name=qdrant_collection)

    results = search_service.search(
        query_vector=embedding_service.embed("Surayyo kim?"),
        query_text="Surayyo kim?",
        limit=5,
    )

    assert len(results) >= 1
    assert "Surayyo" in results[0].payload["content"]


def test_search_department_filter_excludes_other_departments(qdrant_collection):
    embedding_service = EmbeddingService()
    _seed(qdrant_collection, embedding_service)

    search_service = SearchService(collection_name=qdrant_collection)

    results = search_service.search(
        query_vector=embedding_service.embed("Alisher"),
        query_text="Alisher",
        limit=5,
        department="finance",
    )

    assert results == []


def test_search_without_query_text_falls_back_to_vector_only(qdrant_collection):
    embedding_service = EmbeddingService()
    _seed(qdrant_collection, embedding_service)

    search_service = SearchService(collection_name=qdrant_collection)

    results = search_service.search(
        query_vector=embedding_service.embed("Surayyo kim?"),
        limit=5,
    )

    assert len(results) >= 1

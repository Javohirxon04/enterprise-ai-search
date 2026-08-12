from backend.app.services.indexing_service import IndexingService


def test_index_document_returns_chunks_with_vectors(qdrant_collection):
    service = IndexingService(collection_name=qdrant_collection)

    results = service.index_document("documents/sample.txt")

    assert len(results) >= 1

    for item in results:
        assert item["content"].strip() != ""
        assert len(item["vector"]) == 384


def test_index_document_tags_department_metadata(qdrant_collection):
    service = IndexingService(collection_name=qdrant_collection)

    results = service.index_document("documents/sample.txt", department="Finance")

    assert all(item["metadata"]["department"] == "Finance" for item in results)


def test_index_document_defaults_department_to_general(qdrant_collection):
    service = IndexingService(collection_name=qdrant_collection)

    results = service.index_document("documents/sample.txt")

    assert all(item["metadata"]["department"] == "general" for item in results)

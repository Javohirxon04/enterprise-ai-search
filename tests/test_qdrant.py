from backend.app.vector_store.qdrant_service import QdrantService


def test_upsert_and_get_documents(qdrant_collection):
    service = QdrantService(collection_name=qdrant_collection)
    service.create_collection()

    service.upsert(
        [
            {
                "chunk_id": 1,
                "content": "Enterprise AI Search is awesome.",
                "vector": [0.1] * 384,
                "metadata": {
                    "file_name": "sample.txt",
                    "file_type": ".txt",
                },
            }
        ]
    )

    documents = service.get_documents()

    assert len(documents) == 1
    assert documents[0].payload["content"] == "Enterprise AI Search is awesome."


def test_get_documents_filters_by_department(qdrant_collection):
    service = QdrantService(collection_name=qdrant_collection)
    service.create_collection()

    service.upsert(
        [
            {
                "chunk_id": 1,
                "content": "HR xodimi.",
                "vector": [0.1] * 384,
                "metadata": {"file_name": "hr.txt", "department": "hr"},
            },
            {
                "chunk_id": 2,
                "content": "Moliya xodimi.",
                "vector": [0.2] * 384,
                "metadata": {"file_name": "finance.txt", "department": "finance"},
            },
        ]
    )

    hr_documents = service.get_documents(department="hr")

    assert len(hr_documents) == 1
    assert hr_documents[0].payload["metadata"]["department"] == "hr"


def test_create_collection_is_idempotent(qdrant_collection):
    service = QdrantService(collection_name=qdrant_collection)

    service.create_collection()
    service.create_collection()

    names = [c.name for c in service.client.get_collections().collections]

    assert qdrant_collection in names


def test_delete_by_file_name_removes_only_matching_chunks(qdrant_collection):
    service = QdrantService(collection_name=qdrant_collection)
    service.create_collection()

    service.upsert(
        [
            {
                "chunk_id": 1,
                "content": "Birinchi hujjat, 1-bo'lak.",
                "vector": [0.1] * 384,
                "metadata": {"file_name": "a.txt"},
            },
            {
                "chunk_id": 2,
                "content": "Birinchi hujjat, 2-bo'lak.",
                "vector": [0.1] * 384,
                "metadata": {"file_name": "a.txt"},
            },
            {
                "chunk_id": 1,
                "content": "Ikkinchi hujjat.",
                "vector": [0.2] * 384,
                "metadata": {"file_name": "b.txt"},
            },
        ]
    )

    assert service.count_by_file_name("a.txt") == 2
    assert service.count_by_file_name("nonexistent.txt") == 0

    service.delete_by_file_name("a.txt")

    assert service.count_by_file_name("a.txt") == 0
    assert service.count_by_file_name("b.txt") == 1

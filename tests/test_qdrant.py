from backend.app.vector_store.qdrant_service import QdrantService

chunks = [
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

service = QdrantService()

service.create_collection()
service.upsert(chunks)
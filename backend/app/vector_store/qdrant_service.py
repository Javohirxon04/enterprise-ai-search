import uuid

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct,
)


class QdrantService:
    def __init__(self):
        self.client = QdrantClient(
            host="localhost",
            port=6333,
        )

        self.collection_name = "documents"

    def create_collection(self):
        collections = self.client.get_collections().collections

        names = [collection.name for collection in collections]

        if self.collection_name not in names:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=384,
                    distance=Distance.COSINE,
                ),
            )

            print("Collection created.")

        else:
            print("Collection already exists.")

    def upsert(self, chunks):
        points = []

        for chunk in chunks:
            point = PointStruct(
                id=str(uuid.uuid4()),
                vector=chunk["vector"],
                payload={
                    "content": chunk["content"],
                    "metadata": chunk["metadata"],
                    "chunk_id": chunk["chunk_id"],
                },
            )

            points.append(point)

        self.client.upsert(
            collection_name=self.collection_name,
            points=points,
        )

        print(f"{len(points)} chunks inserted.")

    def get_documents(self):
        records, _ = self.client.scroll(
            collection_name=self.collection_name,
            limit=100,
            with_payload=True,
            with_vectors=False,
        )

        return records
    def delete_collection(self):
        self.client.delete_collection(self.collection_name)
        print("Collection deleted.")

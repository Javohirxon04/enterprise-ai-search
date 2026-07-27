from qdrant_client import QdrantClient


class SearchService:
    def __init__(self):
        self.client = QdrantClient(
            host="localhost",
            port=6333,
        )

        self.collection_name = "documents"

    def search(self, query_vector, limit=5):
        results = self.client.query_points(
            collection_name=self.collection_name,
            query=query_vector,
            limit=limit,
        )

        return results.points
from backend.app.embeddings.embedding_service import EmbeddingService
from backend.app.vector_store.search_service import SearchService

embedding_service = EmbeddingService()
search_service = SearchService()

query = "Enterprise AI Search"

query_vector = embedding_service.embed(query)

results = search_service.search(query_vector)

print(f"Found {len(results)} results")
print("=" * 50)

for result in results:
    print("Score:", result.score)
    print("Content:", result.payload["content"])
    print("Metadata:", result.payload["metadata"])
    print("-" * 50)
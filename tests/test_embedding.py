from backend.app.embeddings.embedding_service import EmbeddingService

service = EmbeddingService()

vector = service.embed("Enterprise AI Search")

print(f"Vector length: {len(vector)}")

print(vector[:10])
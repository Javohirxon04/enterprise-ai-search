from backend.app.services.indexing_service import IndexingService

service = IndexingService()

results = service.index_document("documents/sample.txt")

print(f"Total indexed chunks: {len(results)}")

for item in results:
    print("=" * 50)
    print(f"Chunk ID: {item['chunk_id']}")
    print(item["content"])
    print(f"Vector size: {len(item['vector'])}")
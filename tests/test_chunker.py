from backend.app.document_processor.service import DocumentProcessor
from backend.app.document_processor.chunker import Chunker

processor = DocumentProcessor()
chunker = Chunker(chunk_size=50, overlap=10)

document = processor.load("documents/sample.txt")

chunks = chunker.split(document)

print(f"Total chunks: {len(chunks)}")

for chunk in chunks:
    print("=" * 40)
    print(f"Chunk ID: {chunk.id}")
    print(chunk.content)
    print(chunk.metadata)   
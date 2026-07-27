from backend.app.document_processor.service import DocumentProcessor
from backend.app.document_processor.chunker import Chunker
from backend.app.embeddings.embedding_service import EmbeddingService
from backend.app.vector_store.qdrant_service import QdrantService


class IndexingService:
    """
    Complete indexing pipeline:
    File -> Document -> Chunks -> Embeddings -> Qdrant
    """

    def __init__(self):
        self.processor = DocumentProcessor()
        self.chunker = Chunker()
        self.embedding = EmbeddingService()
        self.qdrant = QdrantService()

        self.qdrant.create_collection()

    def index_document(self, file_path: str):
        document = self.processor.load(file_path)

        chunks = self.chunker.split(document)

        indexed_chunks = []

        for chunk in chunks:
            vector = self.embedding.embed(chunk.content)

            indexed_chunks.append({
                "chunk_id": chunk.id,
                "content": chunk.content,
                "metadata": chunk.metadata,
                "vector": vector,
            })

        self.qdrant.upsert(indexed_chunks)

        return indexed_chunks
from backend.app.document_processor.service import DocumentProcessor
from backend.app.document_processor.chunker import Chunker
from backend.app.embeddings.embedding_service import EmbeddingService
from backend.app.vector_store.qdrant_service import QdrantService


class IndexingService:
    """
    Complete indexing pipeline:
    File -> Documents -> Chunks -> Embeddings -> Qdrant
    """

    def __init__(self, collection_name="documents"):
        self.processor = DocumentProcessor()
        self.chunker = Chunker()
        self.embedding = EmbeddingService()
        self.qdrant = QdrantService(collection_name=collection_name)

        self.qdrant.create_collection()

    def index_document(self, file_path: str, department: str = "general"):

        documents = self.processor.load(file_path)

        # Agar bitta Document bo'lsa listga aylantiramiz
        if not isinstance(documents, list):
            documents = [documents]

        indexed_chunks = []

        for document in documents:

            document.metadata["department"] = department

            chunks = self.chunker.split(document)

            for chunk in chunks:

                vector = self.embedding.embed(chunk.content)

                indexed_chunks.append(
                    {
                        "chunk_id": chunk.id,
                        "content": chunk.content,
                        "metadata": chunk.metadata,
                        "vector": vector,
                    }
                )

        self.qdrant.upsert(indexed_chunks)

        return indexed_chunks
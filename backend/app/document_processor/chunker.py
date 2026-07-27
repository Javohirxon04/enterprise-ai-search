from backend.app.document_processor.models import Document, Chunk


class Chunker:
    """
    Splits a document into smaller chunks.
    """

    def __init__(self, chunk_size: int = 500, overlap: int = 100):
        self.chunk_size = chunk_size
        self.overlap = overlap

    def split(self, document: Document) -> list[Chunk]:

        text = document.content

        chunks = []

        start = 0
        chunk_id = 1

        while start < len(text):

            end = start + self.chunk_size

            chunk_text = text[start:end]

            chunks.append(
                Chunk(
                    id=chunk_id,
                    content=chunk_text,
                    metadata=document.metadata.copy()
                )
            )

            chunk_id += 1

            start += self.chunk_size - self.overlap

        return chunks
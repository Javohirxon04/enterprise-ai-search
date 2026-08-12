from langchain_text_splitters import RecursiveCharacterTextSplitter

from backend.app.document_processor.models import Document, Chunk


class Chunker:

    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            separators=[
                "\n\n",
                "\n",
                ". ",
                "! ",
                "? ",
                " ",
                ""
            ],
        )

    def split(self, document: Document):

        texts = self.splitter.split_text(document.content)

        chunks = []

        for index, text in enumerate(texts, start=1):
            chunks.append(
                Chunk(
                    id=index,
                    content=text,
                    metadata=document.metadata.copy(),
                )
            )

        return chunks
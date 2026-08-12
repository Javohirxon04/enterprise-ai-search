from pathlib import Path

from docx import Document as DocxDocument

from backend.app.document_processor.models import Document
from backend.app.document_processor.readers.base_reader import BaseReader


class WordReader(BaseReader):

    def read(self, file_path: str) -> Document:

        doc = DocxDocument(file_path)

        text = ""

        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

        return Document(
            content=text,
            metadata={
                "file_name": Path(file_path).name,
                "file_type": ".docx",
                "file_path": file_path,
            },
        )
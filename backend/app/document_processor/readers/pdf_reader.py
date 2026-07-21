from pathlib import Path

from pypdf import PdfReader

from backend.app.document_processor.models import Document
from backend.app.document_processor.readers.base_reader import BaseReader


class PDFReader(BaseReader):
    """
    Reads PDF documents and converts them into a Document object.
    """

    def read(self, file_path: str) -> Document:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        reader = PdfReader(str(path))

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        metadata = {
            "file_name": path.name,
            "file_type": path.suffix,
            "pages": len(reader.pages),
            "file_path": str(path)
        }

        return Document(
            content=text,
            metadata=metadata
        )
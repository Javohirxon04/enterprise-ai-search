from pathlib import Path

from backend.app.document_processor.readers.txt_reader import TxtReader
from backend.app.document_processor.readers.pdf_reader import PDFReader


class DocumentProcessor:
    """
    Selects the correct reader based on file extension.
    """

    def __init__(self):
        self.readers = {
            ".txt": TxtReader(),
            ".pdf": PDFReader(),
        }

    def load(self, file_path: str):

        extension = Path(file_path).suffix.lower()

        reader = self.readers.get(extension)

        if reader is None:
            raise ValueError(f"Unsupported file type: {extension}")

        return reader.read(file_path)
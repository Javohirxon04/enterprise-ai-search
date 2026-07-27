from pathlib import Path

from backend.app.document_processor.models import Document
from backend.app.document_processor.readers.base_reader import BaseReader


class TxtReader(BaseReader):
    """
    Reads plain text (.txt) files.
    """

    def read(self, file_path: str) -> Document:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        text = path.read_text(encoding="utf-8")

        metadata = {
            "file_name": path.name,
            "file_type": path.suffix,
            "file_path": str(path)
        }

        return Document(
            content=text,
            metadata=metadata
        )
from pathlib import Path

from backend.app.document_processor.readers.txt_reader import TxtReader
from backend.app.document_processor.readers.pdf_reader import PDFReader
from backend.app.document_processor.readers.excel_reader import ExcelReader
from backend.app.document_processor.readers.word_reader import WordReader


class DocumentProcessor:
    """
    Selects the correct reader based on file extension.
    """

    def __init__(self):
        self.readers = {
            ".txt": TxtReader(),
            ".pdf": PDFReader(),
            ".xlsx": ExcelReader(),
            ".docx": WordReader(),
        }

    def load(self, file_path: str):

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"Fayl topilmadi: {file_path}")

        extension = path.suffix.lower()

        reader = self.readers.get(extension)

        if reader is None:
            raise ValueError(f"Qo'llab-quvvatlanmaydigan fayl turi: {extension}")

        try:
            return reader.read(file_path)
        except Exception as e:
            raise RuntimeError(f"Faylni o'qishda xatolik yuz berdi ({path.name}): {e}")
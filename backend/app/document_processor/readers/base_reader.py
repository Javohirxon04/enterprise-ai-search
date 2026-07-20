from abc import ABC, abstractmethod

from backend.app.document_processor.models import Document


class BaseReader(ABC):
    """
    Base class for all document readers.
    """

    @abstractmethod
    def read(self, file_path: str) -> Document:
        """
        Reads a file and returns a Document object.
        """
        pass
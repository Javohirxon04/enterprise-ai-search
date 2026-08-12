from pathlib import Path

import pandas as pd

from backend.app.document_processor.models import Document
from backend.app.document_processor.readers.base_reader import BaseReader


class ExcelReader(BaseReader):
    """
    Professional Excel Reader.

    Har bir Excel qatori alohida Document bo'ladi.
    """

    def read(self, file_path: str) -> list[Document]:

        df = pd.read_excel(file_path)

        documents = []

        for _, row in df.iterrows():

            content = ""

            metadata = {
                "file_name": Path(file_path).name,
                "file_type": ".xlsx",
                "file_path": file_path,
            }

            for column in df.columns:

                value = row[column]

                if pd.isna(value):
                    continue

                value = str(value)

                content += f"{column}: {value}\n"

                metadata[column] = value

            documents.append(
                Document(
                    content=content.strip(),
                    metadata=metadata,
                )
            )

        return documents
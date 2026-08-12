import os
import uuid

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct,
    Filter,
    FieldCondition,
    MatchValue,
)


class QdrantService:
    def __init__(self, collection_name="documents"):
        self.client = QdrantClient(
            host=os.getenv("QDRANT_HOST", "localhost"),
            port=int(os.getenv("QDRANT_PORT", "6333")),
        )

        self.collection_name = collection_name

    def create_collection(self):
        try:
            collections = self.client.get_collections().collections

            names = [collection.name for collection in collections]

            if self.collection_name not in names:
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(
                        size=384,
                        distance=Distance.COSINE,
                    ),
                )

                print("Collection created.")

            else:
                print("Collection already exists.")
        except Exception as e:
            raise ConnectionError(f"Qdrant serveriga ulanib bo'lmadi: {e}")

    def upsert(self, chunks):
        points = []

        for chunk in chunks:
            point = PointStruct(
                id=str(uuid.uuid4()),
                vector=chunk["vector"],
                payload={
                    "content": chunk["content"],
                    "metadata": chunk["metadata"],
                    "chunk_id": chunk["chunk_id"],
                },
            )

            points.append(point)

        try:
            self.client.upsert(
                collection_name=self.collection_name,
                points=points,
            )
        except Exception as e:
            raise ConnectionError(f"Qdrant'ga ma'lumot yozishda xatolik yuz berdi: {e}")

        print(f"{len(points)} chunks inserted.")

    def get_documents(self, department=None):
        scroll_filter = None

        if department:
            scroll_filter = Filter(
                must=[
                    FieldCondition(
                        key="metadata.department",
                        match=MatchValue(value=department.strip().lower()),
                    )
                ]
            )

        # Butun kolleksiyani sahifalab o'qiymiz (faqat birinchi 100 tasi emas) —
        # aks holda katta kolleksiyalarda ba'zi hujjatlar ro'yxatda (va demak
        # o'chirish imkoniyatida) umuman ko'rinmay qolardi.
        all_records = []
        offset = None

        try:
            while True:
                records, offset = self.client.scroll(
                    collection_name=self.collection_name,
                    scroll_filter=scroll_filter,
                    limit=100,
                    offset=offset,
                    with_payload=True,
                    with_vectors=False,
                )

                all_records.extend(records)

                if offset is None:
                    break
        except Exception as e:
            raise ConnectionError(f"Hujjatlar ro'yxatini olishda xatolik yuz berdi: {e}")

        return all_records

    def delete_collection(self):
        try:
            self.client.delete_collection(self.collection_name)
        except Exception as e:
            raise ConnectionError(f"Kolleksiyani o'chirishda xatolik yuz berdi: {e}")

        print("Collection deleted.")

    def count_by_file_name(self, file_name):
        try:
            result = self.client.count(
                collection_name=self.collection_name,
                count_filter=Filter(
                    must=[
                        FieldCondition(
                            key="metadata.file_name",
                            match=MatchValue(value=file_name),
                        )
                    ]
                ),
            )
        except Exception as e:
            raise ConnectionError(f"Hujjatni tekshirishda xatolik yuz berdi: {e}")

        return result.count

    def delete_by_file_name(self, file_name):
        try:
            self.client.delete(
                collection_name=self.collection_name,
                points_selector=Filter(
                    must=[
                        FieldCondition(
                            key="metadata.file_name",
                            match=MatchValue(value=file_name),
                        )
                    ]
                ),
            )
        except Exception as e:
            raise ConnectionError(f"Hujjatni o'chirishda xatolik yuz berdi: {e}")

        print(f"'{file_name}' bilan bog'liq bo'laklar o'chirildi.")

import os

from qdrant_client import QdrantClient


def build_qdrant_client():
    """Qdrant'ga ulanish uchun mijoz (client) yaratadi.

    QDRANT_URL berilgan bo'lsa (masalan Qdrant Cloud'da joylashtirilganda),
    shu manzil va QDRANT_API_KEY orqali ulanadi. Aks holda lokal ishga
    tushirish uchun QDRANT_HOST/QDRANT_PORT ishlatiladi
    (standart: localhost:6333, kalitsiz).
    """
    url = os.getenv("QDRANT_URL")

    if url:
        return QdrantClient(
            url=url,
            api_key=os.getenv("QDRANT_API_KEY"),
        )

    return QdrantClient(
        host=os.getenv("QDRANT_HOST", "localhost"),
        port=int(os.getenv("QDRANT_PORT", "6333")),
    )

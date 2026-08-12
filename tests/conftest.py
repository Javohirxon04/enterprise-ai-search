import uuid

import pytest

from backend.app.vector_store.qdrant_service import QdrantService


@pytest.fixture
def qdrant_collection():
    """Har bir testga alohida, vaqtinchalik Qdrant kolleksiyasi beradi va
    test tugagach uni o'chirib tashlaydi — shunda testlar real "documents"
    kolleksiyasidagi ma'lumotlarga (demo xodimlar va h.k.) tegmaydi."""
    collection_name = f"test_{uuid.uuid4().hex[:8]}"

    yield collection_name

    try:
        QdrantService(collection_name=collection_name).delete_collection()
    except Exception:
        pass

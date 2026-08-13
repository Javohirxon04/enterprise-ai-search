from sentence_transformers import SentenceTransformer


class EmbeddingService:

    def __init__(self):
        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    def embed(self, text: str) -> list[float]:

        if not text or not text.strip():
            raise ValueError("Matn bo'sh bo'lgani uchun vektorlashtirib bo'lmadi.")

        try:
            embedding = self.model.encode(
                text,
                normalize_embeddings=True,
            )
        except Exception as e:
            raise RuntimeError(f"Matnni vektorlashtirishda xatolik yuz berdi: {e}")

        return embedding.tolist()


# Modul darajasidagi yagona nusxa (singleton). Model (SentenceTransformer)
# xotirada bir necha yuz MB joy egallaydi — agar har bir router o'zining
# EmbeddingService() nusxasini yaratsa, model bir necha marta xotiraga
# yuklanadi (masalan search.py, chat.py, upload.py alohida-alohida).
# Shu bitta nusxani import qilib ishlatish orqali model faqat bir marta
# yuklanadi va barcha joylarda baham ko'riladi.
embedding_service = EmbeddingService()
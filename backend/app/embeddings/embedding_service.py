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
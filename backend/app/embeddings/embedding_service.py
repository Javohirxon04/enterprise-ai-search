from sentence_transformers import SentenceTransformer


class EmbeddingService:
    """
    Creates vector embeddings from text.
    """

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def embed(self, text: str) -> list[float]:
        """
        Convert text into a vector embedding.
        """
        embedding = self.model.encode(text)

        return embedding.tolist()
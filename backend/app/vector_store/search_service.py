import os
from types import SimpleNamespace

from qdrant_client import QdrantClient
from qdrant_client.models import Filter, FieldCondition, MatchValue
from rank_bm25 import BM25Okapi

# Xodimlar kabi qisqa, bir-biriga juda o'xshash struktura yozuvlarida
# semantik (vektor) o'xshashlik farqi juda kichik bo'ladi (0.30-0.34 oralig'ida),
# shuning uchun aniq so'z/ism mosligi (BM25) ko'proq ishonch bilan ustuvor qilinadi.
VECTOR_WEIGHT = 0.3
BM25_WEIGHT = 0.7
CORPUS_SCROLL_BATCH = 256


class SearchService:
    def __init__(self, collection_name="documents"):
        self.client = QdrantClient(
            host=os.getenv("QDRANT_HOST", "localhost"),
            port=int(os.getenv("QDRANT_PORT", "6333")),
        )

        self.collection_name = collection_name

    def search(self, query_vector, query_text=None, limit=5, department=None):
        query_filter = self._build_filter(department)

        try:
            vector_results = self.client.query_points(
                collection_name=self.collection_name,
                query=query_vector,
                query_filter=query_filter,
                limit=limit,
            ).points
        except Exception as e:
            raise ConnectionError(f"Qdrant orqali qidirishda xatolik yuz berdi: {e}")

        if not query_text:
            return vector_results

        try:
            corpus = self._fetch_corpus(query_filter)
        except Exception as e:
            raise ConnectionError(f"BM25 uchun hujjatlarni olishda xatolik yuz berdi: {e}")

        if not corpus:
            return vector_results

        return self._hybrid_fuse(vector_results, corpus, query_text, limit)

    def _build_filter(self, department):
        if not department:
            return None

        return Filter(
            must=[
                FieldCondition(
                    key="metadata.department",
                    match=MatchValue(value=department.strip().lower()),
                )
            ]
        )

    def _fetch_corpus(self, query_filter):
        """Butun kolleksiyani (yoki department bo'yicha filtrlangan qismini)
        BM25 uchun o'qib oladi — vektor qidiruvi o'tkazib yuborishi mumkin bo'lgan
        aniq leksik moslikni (masalan ism) topish uchun mustaqil kanal sifatida ishlatiladi."""

        points = []
        offset = None

        while True:
            records, offset = self.client.scroll(
                collection_name=self.collection_name,
                scroll_filter=query_filter,
                limit=CORPUS_SCROLL_BATCH,
                offset=offset,
                with_payload=True,
                with_vectors=False,
            )

            points.extend(records)

            if offset is None:
                break

        return points

    def _hybrid_fuse(self, vector_results, corpus, query_text, limit):
        """Vektor (semantik) va BM25 (leksik, butun kolleksiya bo'yicha) natijalarini
        birlashtiradi. Bir-biriga juda o'xshash qisqa yozuvlar (masalan xodimlar
        ro'yxati) orasida aniq ism/so'z qidirilganda, vektor qidiruvning o'zi
        yetarli farqlay olmaydigan holatlarni BM25 to'ldiradi."""

        tokenized_corpus = [
            point.payload["content"].lower().split()
            for point in corpus
        ]

        bm25 = BM25Okapi(tokenized_corpus)
        bm25_scores = bm25.get_scores(query_text.lower().split())

        max_bm25 = max(bm25_scores) if len(bm25_scores) else 0
        max_bm25 = max_bm25 or 1

        bm25_by_id = {
            point.id: score / max_bm25
            for point, score in zip(corpus, bm25_scores)
        }

        vector_scores = [point.score for point in vector_results]
        max_vector = max(vector_scores) if vector_scores else 1
        max_vector = max_vector or 1

        fused_scores = {}

        for point in vector_results:
            normalized_vector = point.score / max_vector
            fused_scores[point.id] = (
                (VECTOR_WEIGHT * normalized_vector)
                + (BM25_WEIGHT * bm25_by_id.get(point.id, 0))
            )

        top_bm25_ids = sorted(bm25_by_id, key=bm25_by_id.get, reverse=True)[:limit]

        for point_id in top_bm25_ids:
            if point_id not in fused_scores:
                fused_scores[point_id] = BM25_WEIGHT * bm25_by_id[point_id]

        payload_by_id = {point.id: point.payload for point in corpus}
        payload_by_id.update({point.id: point.payload for point in vector_results})

        ranked_ids = sorted(fused_scores, key=fused_scores.get, reverse=True)[:limit]

        return [
            SimpleNamespace(
                id=point_id,
                score=fused_scores[point_id],
                payload=payload_by_id[point_id],
            )
            for point_id in ranked_ids
        ]

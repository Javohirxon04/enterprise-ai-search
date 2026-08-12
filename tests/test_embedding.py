import pytest

from backend.app.embeddings.embedding_service import EmbeddingService


def test_embed_returns_vector_of_expected_size():
    vector = EmbeddingService().embed("Enterprise AI Search")

    assert isinstance(vector, list)
    assert len(vector) == 384
    assert all(isinstance(value, float) for value in vector)


def test_embed_empty_text_raises_value_error():
    with pytest.raises(ValueError):
        EmbeddingService().embed("")


def test_embed_whitespace_only_raises_value_error():
    with pytest.raises(ValueError):
        EmbeddingService().embed("   ")

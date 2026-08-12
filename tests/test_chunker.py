from backend.app.document_processor.chunker import Chunker
from backend.app.document_processor.models import Document


def test_split_returns_chunks_with_sequential_ids():
    chunker = Chunker()

    document = Document(
        content="Bu birinchi gap. Bu ikkinchi gap. Bu uchinchi gap.",
        metadata={"file_name": "sample.txt"},
    )

    chunks = chunker.split(document)

    assert len(chunks) >= 1
    assert [chunk.id for chunk in chunks] == list(range(1, len(chunks) + 1))


def test_split_preserves_document_metadata_on_each_chunk():
    chunker = Chunker()

    document = Document(
        content="Xodim: Surayyo Rahimov. Lavozim: Android Developer.",
        metadata={"file_name": "sample.txt", "department": "mobile"},
    )

    chunks = chunker.split(document)

    for chunk in chunks:
        assert chunk.metadata == document.metadata


def test_split_long_text_produces_multiple_chunks():
    chunker = Chunker()

    document = Document(
        content=("Enterprise AI Search haqida gap. " * 100).strip(),
        metadata={},
    )

    chunks = chunker.split(document)

    assert len(chunks) > 1


def test_split_empty_content_returns_no_chunks():
    chunker = Chunker()

    document = Document(content="", metadata={})

    chunks = chunker.split(document)

    assert chunks == []

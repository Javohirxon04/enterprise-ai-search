import pytest

from backend.app.document_processor.readers.pdf_reader import PDFReader


def test_read_sample_pdf_returns_document_with_text_and_metadata():
    document = PDFReader().read("documents/sample.pdf")

    assert document.content.strip() != ""
    assert document.metadata["file_name"] == "sample.pdf"
    assert document.metadata["file_type"] == ".pdf"
    assert document.metadata["pages"] >= 1


def test_read_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        PDFReader().read("documents/does_not_exist.pdf")

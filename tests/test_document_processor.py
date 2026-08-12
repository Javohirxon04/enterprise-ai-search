import pytest

from backend.app.document_processor.service import DocumentProcessor


def test_load_txt_returns_document_with_content():
    document = DocumentProcessor().load("documents/sample.txt")

    assert document.content.strip() != ""
    assert document.metadata["file_type"] == ".txt"


def test_load_pdf_returns_document_with_content():
    document = DocumentProcessor().load("documents/sample.pdf")

    assert document.content.strip() != ""
    assert document.metadata["file_type"] == ".pdf"


def test_load_missing_file_raises_file_not_found():
    with pytest.raises(FileNotFoundError):
        DocumentProcessor().load("documents/does_not_exist.txt")


def test_load_unsupported_extension_raises_value_error(tmp_path):
    file_path = tmp_path / "sample.unsupported"
    file_path.write_text("data")

    with pytest.raises(ValueError):
        DocumentProcessor().load(str(file_path))

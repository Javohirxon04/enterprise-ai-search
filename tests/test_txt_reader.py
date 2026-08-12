import pytest

from backend.app.document_processor.readers.txt_reader import TxtReader


def test_read_returns_document_with_content_and_metadata(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("Salom, bu test faylidir.", encoding="utf-8")

    document = TxtReader().read(str(file_path))

    assert document.content == "Salom, bu test faylidir."
    assert document.metadata["file_name"] == "sample.txt"
    assert document.metadata["file_type"] == ".txt"


def test_read_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        TxtReader().read("documents/does_not_exist.txt")

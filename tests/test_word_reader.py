from docx import Document as DocxDocument

from backend.app.document_processor.readers.word_reader import WordReader


def _write_sample_docx(path):
    doc = DocxDocument()
    doc.add_paragraph("Surayyo Rahimov Android Developer lavozimida ishlaydi.")
    doc.add_paragraph("Mobile Development bo'limida faoliyat yuritadi.")
    doc.save(str(path))


def test_read_returns_document_with_paragraph_text(tmp_path):
    file_path = tmp_path / "sample.docx"
    _write_sample_docx(file_path)

    document = WordReader().read(str(file_path))

    assert "Surayyo Rahimov" in document.content
    assert "Mobile Development" in document.content
    assert document.metadata["file_type"] == ".docx"


def test_read_uses_only_basename_for_file_name(tmp_path):
    nested_dir = tmp_path / "uploads"
    nested_dir.mkdir()
    file_path = nested_dir / "sample.docx"
    _write_sample_docx(file_path)

    document = WordReader().read(str(file_path))

    assert document.metadata["file_name"] == "sample.docx"

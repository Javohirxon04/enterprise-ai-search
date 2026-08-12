import pandas as pd

from backend.app.document_processor.readers.excel_reader import ExcelReader


def _write_sample_xlsx(path):
    df = pd.DataFrame(
        [
            {"Ism": "Surayyo Rahimov", "Lavozim": "Android Developer", "Yosh": 27},
            {"Ism": "Dilnoza Mirzayev", "Lavozim": "Data Analyst", "Yosh": None},
        ]
    )
    df.to_excel(path, index=False)


def test_read_creates_one_document_per_row(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_sample_xlsx(file_path)

    documents = ExcelReader().read(str(file_path))

    assert len(documents) == 2
    assert "Surayyo Rahimov" in documents[0].content
    assert "Dilnoza Mirzayev" in documents[1].content


def test_read_skips_empty_cells(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_sample_xlsx(file_path)

    documents = ExcelReader().read(str(file_path))

    # Dilnoza qatorida "Yosh" bo'sh (NaN) — content'da umuman bo'lmasligi kk
    assert "Yosh" not in documents[1].content


def test_read_uses_only_basename_for_file_name(tmp_path):
    nested_dir = tmp_path / "uploads"
    nested_dir.mkdir()
    file_path = nested_dir / "sample.xlsx"
    _write_sample_xlsx(file_path)

    documents = ExcelReader().read(str(file_path))

    assert documents[0].metadata["file_name"] == "sample.xlsx"

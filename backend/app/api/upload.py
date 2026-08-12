from pathlib import Path

from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from backend.app.schemas.upload import UploadResponse
from backend.app.services.indexing_service import IndexingService

router = APIRouter()

indexing_service = IndexingService()

UPLOAD_DIR = "uploads"
Path(UPLOAD_DIR).mkdir(exist_ok=True)

SUPPORTED_TYPES = [
    ".pdf",
    ".txt",
    ".xlsx",
    ".docx",
]

DEFAULT_DEPARTMENT = "general"


@router.post("/upload", response_model=UploadResponse)
async def upload_document(
    file: UploadFile = File(...),
    department: str = Form(DEFAULT_DEPARTMENT),
):

    department = (department or DEFAULT_DEPARTMENT).strip().lower() or DEFAULT_DEPARTMENT

    if not file.filename:
        raise HTTPException(status_code=400, detail="Fayl nomi ko'rsatilmagan.")

    extension = Path(file.filename).suffix.lower()

    if extension not in SUPPORTED_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Qo'llab-quvvatlanmaydigan fayl turi: {extension}. "
                   f"Ruxsat etilgan turlar: {', '.join(SUPPORTED_TYPES)}",
        )

    file_path = Path(UPLOAD_DIR) / file.filename

    try:
        content = await file.read()

        if not content:
            raise HTTPException(status_code=400, detail="Yuklangan fayl bo'sh.")

        with open(file_path, "wb") as f:
            f.write(content)

    except HTTPException:
        raise
    except OSError as e:
        raise HTTPException(status_code=500, detail=f"Faylni saqlashda xatolik yuz berdi: {e}")

    try:
        indexed_chunks = indexing_service.index_document(str(file_path), department=department)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Hujjatni indekslashda kutilmagan xatolik yuz berdi: {e}")

    if not indexed_chunks:
        raise HTTPException(
            status_code=422,
            detail="Fayldan hech qanday matn ajratib bo'lmadi.",
        )

    return UploadResponse(
        filename=file.filename,
        chunks=len(indexed_chunks),
        department=department,
        message="Upload successful!",
    )

from pathlib import Path

from fastapi import APIRouter, UploadFile, File

from backend.app.schemas.upload import UploadResponse
from backend.app.services.indexing_service import IndexingService

router = APIRouter()

indexing_service = IndexingService()

UPLOAD_DIR = "uploads"
Path(UPLOAD_DIR).mkdir(exist_ok=True)


@router.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    # Faylni uploads papkasiga saqlash
    file_path = Path(UPLOAD_DIR) / file.filename

    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Faylni indekslash
    indexed_chunks = indexing_service.index_document(str(file_path))

    # Javob qaytarish
    return UploadResponse(
        filename=file.filename,
        chunks=len(indexed_chunks),
        message="Upload successful!"
    )


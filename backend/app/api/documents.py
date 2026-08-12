from pathlib import Path

from fastapi import APIRouter, HTTPException

from backend.app.vector_store.qdrant_service import QdrantService

router = APIRouter()

qdrant = QdrantService()

UPLOAD_DIR = "uploads"


@router.get("/documents")
def get_documents(department: str | None = None):
    try:
        return qdrant.get_documents(department=department)
    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Hujjatlar ro'yxatini olishda kutilmagan xatolik yuz berdi: {e}")


@router.delete("/documents/{file_name}")
def delete_document(file_name: str):
    try:
        existing_count = qdrant.count_by_file_name(file_name)
    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=str(e))

    if existing_count == 0:
        raise HTTPException(status_code=404, detail=f"'{file_name}' nomli hujjat topilmadi.")

    try:
        qdrant.delete_by_file_name(file_name)
    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Hujjatni o'chirishda kutilmagan xatolik yuz berdi: {e}")

    file_path = Path(UPLOAD_DIR) / file_name

    if file_path.exists():
        try:
            file_path.unlink()
        except OSError:
            pass  # Qdrant'dan o'chirildi — disk faylini o'chirib bo'lmasa ham davom etamiz

    return {
        "message": f"'{file_name}' hujjati o'chirildi.",
        "chunks_removed": existing_count,
    }


@router.delete("/documents")
def delete_documents():
    try:
        qdrant.delete_collection()
        qdrant.create_collection()
    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Kolleksiyani qayta yaratishda kutilmagan xatolik yuz berdi: {e}")

    return {
        "message": "Collection recreated successfully."
    }

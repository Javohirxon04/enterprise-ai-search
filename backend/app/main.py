import logging
import os

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from backend.app.api.chat import router as chat_router
from backend.app.api.search import router as search_router
from backend.app.api.upload import router as upload_router
from backend.app.api.documents import router as documents_router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("enterprise_ai_search")

app = FastAPI(
    title="Enterprise AI Search",
    version="1.0.0",
    description="AI-powered Enterprise Document Search System"
)

# Lokalda (docker-compose/venv) hech narsa sozlanmagan bo'lsa localhost:5173
# ishlatiladi. Production'da (masalan Render) frontend'ning haqiqiy manzili
# ALLOWED_ORIGINS orqali beriladi (vergul bilan ajratilgan, bir nechta bo'lishi mumkin).
allowed_origins = [
    origin.strip()
    for origin in os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(search_router)
app.include_router(upload_router)
app.include_router(documents_router)
app.include_router(chat_router)


@app.get("/")
def root():
    return {
        "message": "Enterprise AI Search API is running!"
    }


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.error(f"Kutilmagan xatolik: {request.method} {request.url.path} -> {exc}")

    return JSONResponse(
        status_code=500,
        content={"detail": "Serverda kutilmagan xatolik yuz berdi. Birozdan so'ng qayta urinib ko'ring."},
    )
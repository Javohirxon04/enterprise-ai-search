from fastapi import FastAPI
from backend.app.api.chat import router as chat_router
from backend.app.api.search import router as search_router
from backend.app.api.upload import router as upload_router
from backend.app.api.documents import router as documents_router

app = FastAPI(
    title="Enterprise AI Search",
    version="1.0.0",
    description="AI-powered Enterprise Document Search System"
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
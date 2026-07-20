from fastapi import FastAPI

app = FastAPI(
    title="Enterprise AI Search",
    version="1.0.0",
    description="AI-powered Enterprise Document Search System"
)

@app.get("/")
def root():
    return {
        "message": "Enterprise AI Search API is running!"
    }
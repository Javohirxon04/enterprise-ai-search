from pydantic import BaseModel


class UploadResponse(BaseModel):
    filename: str
    chunks: int
    department: str
    message: str
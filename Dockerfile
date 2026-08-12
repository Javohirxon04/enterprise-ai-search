FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend ./backend
COPY wait_for_qdrant.py .

EXPOSE 8000

CMD ["sh", "-c", "python wait_for_qdrant.py && uvicorn backend.app.main:app --host 0.0.0.0 --port 8000"]

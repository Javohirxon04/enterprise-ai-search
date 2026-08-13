FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .

# sentence-transformers PyTorch'ga bog'liq. PyPI'dan oddiy o'rnatilsa, pip
# odatda GPU (CUDA) uchun mo'ljallangan katta PyTorch nusxasini yuklaydi
# (700MB+), garchi bu serverda GPU bo'lmasa ham — bu kichik xotirali
# platformalarda (masalan Render Free) xotira yetishmovchiligiga olib keladi.
# Shuning uchun avval faqat CPU uchun mo'ljallangan, ancha kichik nusxasini
# alohida o'rnatamiz — shunda pastdagi qator uni qayta katta versiya bilan
# almashtirmaydi.
RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu
RUN pip install --no-cache-dir -r requirements.txt

COPY backend ./backend
COPY wait_for_qdrant.py .

EXPOSE 8000

# Render kabi ba'zi hosting xizmatlari PORT muhit o'zgaruvchisini o'zi beradi
# va shu portni tinglashni talab qiladi. Lokal docker-compose'da bu o'zgaruvchi
# berilmagani uchun standart 8000 ishlatiladi.
CMD ["sh", "-c", "python wait_for_qdrant.py && uvicorn backend.app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]

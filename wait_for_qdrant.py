import os
import socket
import sys
import time

# QDRANT_URL berilgan bo'lsa (masalan Qdrant Cloud) — bu boshqariladigan,
# doim ishlab turadigan xizmat, docker-compose'dagi kabi "hali ishga
# tushmoqda" holati yo'q. Shuning uchun kutish shart emas, darhol chiqamiz.
if os.getenv("QDRANT_URL"):
    print("QDRANT_URL berilgan — Qdrant Cloud kutishsiz ishlatiladi.")
    sys.exit(0)

HOST = os.getenv("QDRANT_HOST", "localhost")
PORT = int(os.getenv("QDRANT_PORT", "6333"))
TIMEOUT_SECONDS = 30

start = time.time()

while time.time() - start < TIMEOUT_SECONDS:
    try:
        with socket.create_connection((HOST, PORT), timeout=1):
            print(f"Qdrant ({HOST}:{PORT}) tayyor.")
            sys.exit(0)
    except OSError:
        time.sleep(1)

print(f"Qdrant ({HOST}:{PORT}) {TIMEOUT_SECONDS} soniyada javob bermadi.")
sys.exit(1)

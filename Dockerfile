# One command: docker compose up   (or: docker build -t bol-ke-bharo . && docker run -p 8000:8000 bol-ke-bharo)
# Runs with no secret keys (offline extractor). Optional: pass GEMINI_API_KEY or ANTHROPIC_API_KEY.
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend backend
COPY schemas schemas
COPY web web
COPY main.py .
EXPOSE 8000
CMD ["uvicorn", "backend.app:app", "--host", "0.0.0.0", "--port", "8000"]

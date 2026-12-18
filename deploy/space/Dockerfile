# CyberRAG backend for a Hugging Face Space (Docker, free CPU hardware)
FROM python:3.11-slim

RUN useradd -m -u 1000 user
WORKDIR /app

# PyTorch for CPU first (the same version as on the PC and the Mac), then the rest
COPY requirements.txt .
RUN pip install --no-cache-dir torch==2.14.1 --index-url https://download.pytorch.org/whl/cpu \
 && pip install --no-cache-dir -r requirements.txt

COPY --chown=user . .
USER user

# Online models only: a Space cannot run LM Studio. API keys come from the Space's secrets.
ENV PYTHONUNBUFFERED=1 \
    LLM_PROVIDER=groq \
    CYBER_RAG_LLMS="groq:openai/gpt-oss-20b,gemini:gemini-3.5-flash-lite" \
    CYBER_RAG_DAILY_LIMIT=100

EXPOSE 7860
CMD ["python", "-m", "uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "7860"]

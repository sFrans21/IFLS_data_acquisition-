# Image untuk Hugging Face Spaces (SDK: docker). Hanya folder backend/ yang ikut.
FROM python:3.12-slim

# HF Spaces menjalankan container sebagai user non-root dengan UID 1000
RUN useradd -m -u 1000 user
USER user
WORKDIR /home/user/app

COPY --chown=user backend/requirements.txt backend/requirements.txt
RUN pip install --no-cache-dir --user -r backend/requirements.txt

COPY --chown=user backend/ backend/

EXPOSE 7860
CMD ["python", "-m", "uvicorn", "backend.api_server:app", "--host", "0.0.0.0", "--port", "7860"]

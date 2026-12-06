# AlgoLens as one container: the built React app and the FastAPI backend on
# one port, with the fine-tuned retrieval model inside (decision 030).
# Built by the free Hugging Face Space; also works with a local `docker build`.

# Stage 1: build the frontend. VITE_API_BASE_URL stays empty, so the page
# calls /api on its own address.
FROM node:22-slim AS frontend
WORKDIR /src/frontend
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

# Stage 2: the backend, CPU only.
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1
# Hugging Face runs Space containers as user 1000.
RUN useradd --create-home --uid 1000 user
WORKDIR /home/user/app

# CPU PyTorch first, so pip does not pull the much larger CUDA build.
RUN pip install torch --index-url https://download.pytorch.org/whl/cpu
COPY backend/ backend/
RUN pip install -e "./backend[semantic]"

# Explicit, one-time model setup at build time: downloads the pinned release
# and refuses it unless its sha256 matches. The running app never downloads.
RUN cd backend && python -m app.retrieval.setup_model --download-trained

COPY --from=frontend /src/frontend/dist frontend/dist

# Runtime: offline model loading; safe defaults that Space settings may override
# (LLM_PROVIDER=groq with a GROQ_API_KEY secret turns on AI analysis).
ENV HF_HUB_OFFLINE=1 \
    TRANSFORMERS_OFFLINE=1 \
    USE_HUB_KERNELS=0 \
    HF_HOME=/tmp/hf \
    FRONTEND_DIST=frontend/dist \
    LLM_PROVIDER=fake \
    RETRIEVAL_METHOD=tfidf \
    GROQ_REQUESTS_PER_MINUTE=5
USER user
WORKDIR /home/user/app/backend
EXPOSE 7860
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "7860"]

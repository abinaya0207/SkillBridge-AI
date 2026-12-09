FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV FLASK_DEBUG=0
ENV HF_HOME=/home/user/.cache/huggingface
ENV TOKENIZERS_PARALLELISM=false

RUN useradd -m -u 1000 user

WORKDIR /app

RUN chown user:user /app

USER user

ENV PATH="/home/user/.local/bin:$PATH"

COPY --chown=user:user requirements.txt .

RUN pip install --no-cache-dir --upgrade pip

RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=user:user . .

EXPOSE 7860

CMD ["gunicorn", \
     "--bind", "0.0.0.0:7860", \
     "--workers", "1", \
     "--threads", "2", \
     "--timeout", "180", \
     "wsgi:app"]
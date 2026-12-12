FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN pip install --no-cache-dir boto3 python-dotenv psutil requests flask

RUN useradd --create-home --shell /usr/sbin/nologin app

COPY --chown=app:app main.py .
COPY --chown=app:app agent/ ./agent/
COPY --chown=app:app monitoring/ ./monitoring/
COPY --chown=app:app notifications/ ./notifications/

USER app

EXPOSE 88

CMD ["python", "main.py"]

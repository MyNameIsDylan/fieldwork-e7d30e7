FROM python:3.11-slim
WORKDIR /srv/fieldwork
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd --create-home fieldwork && chown fieldwork:fieldwork .
COPY --chown=fieldwork:fieldwork app app
COPY --chown=fieldwork:fieldwork scripts scripts
USER fieldwork
CMD ["sh","-c","exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]

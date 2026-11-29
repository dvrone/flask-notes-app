FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    APP_ENV=production

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

EXPOSE 8000
# SECRET_KEY (and DATABASE_URL etc.) must be provided as environment variables.
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "wsgi:app"]

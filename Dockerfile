FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DEBUG=False \
    DB_PATH=/app/data/db.sqlite3

WORKDIR /app

# Copied before the code so this layer stays cached until the requirements change
COPY requirements-docker.txt .
RUN pip install --no-cache-dir -r requirements-docker.txt

COPY . .

# The key here is a throwaway: settings need one, but collectstatic does not use it
RUN SECRET_KEY=build-only python manage.py collectstatic --noinput

# Run as a non-root user that can write only to the database folder
RUN useradd --create-home appuser \
    && mkdir -p /app/data \
    && chown appuser:appuser /app/data
USER appuser

EXPOSE 8000

CMD ["sh", "-c", "python manage.py migrate --noinput && exec gunicorn TMS.wsgi:application --bind 0.0.0.0:8000 --workers 2"]

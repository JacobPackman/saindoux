FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN pip install --no-cache-dir django gunicorn

COPY . .

RUN python manage.py collectstatic --noinput 2>/dev/null || true
RUN python manage.py migrate --noinput

EXPOSE 8000

CMD ["gunicorn", "saindoux_project.wsgi:application", "--bind", "0.0.0.0:8000"]

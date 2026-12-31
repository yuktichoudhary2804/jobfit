FROM python:3.14-slim

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1

WORKDIR /code

# Installed before the code is copied, so code changes don't reinstall packages.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# The app user owns /code so the default SQLite file can be created there.
RUN useradd --create-home app && chown app /code
COPY app ./app
USER app

EXPOSE 8000
# Hosts such as Render choose the port through $PORT.
CMD ["sh", "-c", "exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]

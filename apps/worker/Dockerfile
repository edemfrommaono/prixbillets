FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Install python dependencies
COPY apps/worker/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Environment for shared packages
ENV PYTHONPATH=/packages:/app

# Copy shared packages
COPY packages /packages

# Copy application code
COPY apps/worker /app

# Default command
CMD ["celery", "-A", "celery_app", "worker", "--loglevel=info"]

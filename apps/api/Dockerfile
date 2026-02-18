FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install python dependencies
# Note: Path is relative to build context (root)
COPY apps/api/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Environment for shared packages
ENV PYTHONPATH=/packages:/app

# Copy shared packages
COPY packages /packages

# Copy application code
COPY apps/api /app

# Command to run (overridden by docker-compose for dev, but good default)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

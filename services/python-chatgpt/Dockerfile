FROM python:3.11-slim

WORKDIR /app

# Install build deps for some Python packages that may need compilation
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential gcc libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy and install Python dependencies
COPY requirements.txt .
RUN pip install --upgrade pip setuptools wheel \
    && pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user
RUN useradd --create-home appuser && chown -R appuser /app
USER appuser

EXPOSE 8000
ENV PORT=8000

# Default run command; expects `app.py` at the service root and that it binds to 0.0.0.0
CMD ["python", "app.py"]

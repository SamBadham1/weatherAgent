FROM python:3.11-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create a non-root user for security
RUN adduser --disabled-password --gecos "" myuser && \
    chown -R myuser:myuser /app

# Copy the application code
COPY . .

# Switch to non-root user
USER myuser

# Cloud Run sets the PORT environment variable
ENV PORT=8080

# Run the FastAPI application
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port $PORT"]


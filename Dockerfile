# Multi-stage build for Flux Calculator CLI

# Stage 1: Builder
FROM python:3.11-slim as builder

WORKDIR /build

COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Stage 2: Runtime
FROM python:3.11-slim

LABEL maintainer="fluxCalccli contributors"
LABEL description="Real-time blockchain gas price analyzer with alerts"

WORKDIR /app

# Copy Python dependencies from builder
COPY --from=builder /root/.local /root/.local

# Set PATH to use local pip installations
ENV PATH=/root/.local/bin:$PATH \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Copy application files
COPY . .

# Create non-root user for security
RUN useradd -m -u 1000 fluxuser && chown -R fluxuser:fluxuser /app
USER fluxuser

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python3 -c "import requests; requests.get('http://localhost:8000/health', timeout=5)" || exit 1

ENTRYPOINT ["python3", "main.py"]
CMD ["monitor", "--all"]

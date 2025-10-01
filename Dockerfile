FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better layer caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY server.py .

# Expose port
EXPOSE 8000

# Set environment variables
ENV MCP_PORT=8000
ENV MCP_HOST=0.0.0.0
ENV MCP_SERVER_NAME="Dockerized MCP Server"

# No health check - keep it simple

# Run the server
CMD ["python", "server.py"]
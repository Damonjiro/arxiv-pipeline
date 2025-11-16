FROM python:latest

WORKDIR /workspace

# Install system dependencies for psycopg2, etc.
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install ipykernel for VSCode Jupyter integration
RUN python -m ipykernel install --user --name=docker-env --display-name "Python (Docker)"

# Keep container running
CMD ["sleep", "infinity"]

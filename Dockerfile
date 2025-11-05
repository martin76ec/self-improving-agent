# Use a specific version of Ubuntu for reproducibility
FROM ubuntu:22.04

# Set non-interactive frontend for apt-get
ENV DEBIAN_FRONTEND=noninteractive

# Install Python, pip, and curl
RUN apt-get update && apt-get install -y python3.11 python3-pip curl && \
    rm -rf /var/lib/apt/lists/*

# Install uv
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.cargo/bin:$PATH"

# Set the working directory in the container
WORKDIR /app

# Copy dependency definition files
COPY pyproject.toml uv.lock ./

# Install Python dependencies using uv
# Using uv sync to ensure the environment matches the lock file
RUN uv sync --system

# Copy the rest of the application code
COPY . .

# The container runs as root by default, which has permissions
# to modify pyproject.toml and uv.lock.



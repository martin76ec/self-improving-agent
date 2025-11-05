# Self Improving Agent

This project is a self-improving agent that uses `unsloth` to fine-tune language models.

## Getting Started

To get started, you need to have Docker and the NVIDIA Container Toolkit installed.

1.  **Build the Docker image**:
    ```bash
    docker build -t self-improving-agent .
    ```

2.  **Run the container**:
    ```bash
    docker run -it --gpus all self-improving-agent
    ```

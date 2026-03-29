FROM python:3.12-slim

RUN apt-get update && apt-get install -y \
    gcc \
    ssh \
    sshpass \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
    marimo \
    ansible \
    ansible-runner

WORKDIR /app

CMD ["marimo", "edit", "--host", "0.0.0.0", "dashboard.py"]

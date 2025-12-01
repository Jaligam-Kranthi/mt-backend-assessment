# worker/Dockerfile
FROM python:3.10-slim
WORKDIR /worker
COPY tasks.py ./
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python", "-m", "celery", "-A", "tasks", "worker", "--loglevel=info", "--concurrency=1", "-Q", "high,normal"]

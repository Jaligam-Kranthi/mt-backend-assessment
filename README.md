# MT Assessment — Runnable Demo (FastAPI + Celery + SQLite)
Working Video for the Assessment - https://drive.google.com/file/d/1eiJ8OBwaTMAWKn5iq-svNVh4IV6i2K_L/view?usp=sharing

## Start System
🚀 Features Implemented
✅ FastAPI REST API

Submit translation jobs

Check job status

View completed translation output

✅ Celery Worker (Async Processing)

Background job execution

Priority queues (high, normal)

Retry mechanism & task safety

✅ Redis (Message Broker)

Used by Celery for distributing translation tasks.

✅ SQLite (Local Metadata Store)

Stores:

job metadata

status

timestamps

source text

result path

✅ Results Storage

Processed translations stored under:

/results/<job_id>.json

✅ Fully Dockerized System

One command to build and run everything:

docker compose up --build

🧱 Project Structure
mt-assessment/
│ docker-compose.yml
│ README.md
│ test.db
│
├── api/
│   ├── Dockerfile
│   └── app/
│        ├── __init__.py
│        ├── main.py
│        └── models.py
│
├── worker/
│   ├── Dockerfile
│   ├── tasks.py
│   └── requirements.txt
│
└── results/

⚙️ How to Run the Project
✔ Prerequisites

Docker Desktop installed and running

Internet connection for initial image pulls

✔ Start the complete system

From project root:

docker compose up --build


This will automatically start:

Service	Purpose
FastAPI	Accepts API requests
Celery Worker	Processes translation jobs
Redis	Message broker
SQLite (file-based)	Job metadata
🌐 API Usage
▶ Open API Docs (Swagger)
http://localhost:8000/docs

📌 1. Submit Translation Job

POST /v1/translate

Request Body
{
  "source_lang": "en",
  "target_lang": "fr",
  "text": "hello world from Kranthi",
  "priority": "high"
}

Example Response
{
  "job_id": "b25eab59-22a1-4f8f-b2e0-090d8f6c4a7d",
  "status": "queued"
}

📌 2. Check Job Status

GET /v1/translate/{job_id}

Example Response (Completed)
{
  "job_id": "b25eab59-22a1-4f8f-b2e0-090d8f6c4a7d",
  "status": "completed",
  "translated_text": "Kranthi from world hello"
}


(The “translation" is simulated by reversing words.)

🧠 Architecture Overview
Components

FastAPI – handles requests, validation, DB operations

Celery Worker – performs background processing

Redis – lightweight message queue for tasks

SQLite – simple DB for local setup

Docker Compose – orchestration of API, worker, redis

Workflow

Client sends translation request

API stores metadata in SQLite

API enqueues job → Redis

Celery Worker dequeues job

Worker generates translation + writes JSON to /results/

Client polls /v1/translate/{job_id} until done

🛠 Development Commands
View logs:
docker compose logs -f api
docker compose logs -f worker

Stop all services:
docker compose down

💡 Notes

This project uses a fake translator to simulate latency and word processing.

This design can scale horizontally by adding more workers.

SQLite is used for demonstration; real deployment should use PostgreSQL or MySQL.

Priority queueing is implemented via Celery routing.

👨‍💻 Author

Jaligam Kranthi Kumar
Backend Engineer Candidate
📧 jaligamkranthi12@gmail.com
Working Video for the Assessment - https://drive.google.com/file/d/1eiJ8OBwaTMAWKn5iq-svNVh4IV6i2K_L/view?usp=sharing

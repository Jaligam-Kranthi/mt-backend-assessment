import sys, os

# ensure /app (where we mounted the API code) is on PYTHONPATH
sys.path.append("/app")
from celery import Celery
import os, json, time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base, TranslationJob, JobStatus
from datetime import datetime

DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)

CELERY_BROKER = "redis://redis:6379/0"
CELERY_BACKEND = "redis://redis:6379/1"
celery = Celery("worker", broker=CELERY_BROKER, backend=CELERY_BACKEND)

RESULTS_DIR = "/data/results"
os.makedirs(RESULTS_DIR, exist_ok=True)


def fake_translate(text):
    time.sleep(1)
    return " ".join(text.split()[::-1])


@celery.task(name="worker.translate_task")
def translate_task(payload):
    db = SessionLocal()
    job = (
        db.query(TranslationJob)
        .filter(TranslationJob.job_id == payload["job_id"])
        .first()
    )

    job.status = JobStatus.RUNNING
    job.started_at = datetime.utcnow()
    db.commit()

    translated = fake_translate(payload["text"])

    result = {
        "job_id": payload["job_id"],
        "status": "completed",
        "translated_text": translated,
    }

    with open(os.path.join(RESULTS_DIR, f"{payload['job_id']}.json"), "w") as f:
        json.dump(result, f)

    job.status = JobStatus.COMPLETED
    job.completed_at = datetime.utcnow()
    db.commit()

    return result

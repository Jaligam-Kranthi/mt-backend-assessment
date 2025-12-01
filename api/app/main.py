from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
import uuid, os, json
from celery import Celery
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# <- fixed import to reference package path
from app.models import Base, TranslationJob, JobStatus
from datetime import datetime

DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)

app = FastAPI()

CELERY_BROKER = "redis://redis:6379/0"
CELERY_BACKEND = "redis://redis:6379/1"
celery = Celery(__name__, broker=CELERY_BROKER, backend=CELERY_BACKEND)

RESULTS_DIR = "/data/results"
os.makedirs(RESULTS_DIR, exist_ok=True)


class TranslateRequest(BaseModel):
    source_lang: str
    target_lang: str
    text: str
    priority: str = "normal"


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/v1/translate", status_code=201)
def submit(req: TranslateRequest, db=Depends(get_db)):
    job_id = str(uuid.uuid4())
    job = TranslationJob(
        job_id=job_id,
        source_lang=req.source_lang,
        target_lang=req.target_lang,
        word_count=len(req.text.split()),
        priority=100 if req.priority == "high" else 50,
        status=JobStatus.QUEUED,
        document_text=req.text,
        created_at=datetime.utcnow(),
    )
    db.add(job)
    db.commit()

    celery.send_task(
        "worker.translate_task",
        args=[
            {
                "job_id": job_id,
                "source_lang": req.source_lang,
                "target_lang": req.target_lang,
                "text": req.text,
            }
        ],
        queue=req.priority,
    )

    return {"job_id": job_id, "status": "queued"}


@app.get("/v1/translate/{job_id}")
def check_status(job_id: str):
    result_path = os.path.join(RESULTS_DIR, f"{job_id}.json")
    if os.path.exists(result_path):
        with open(result_path) as f:
            return json.load(f)
    return {"job_id": job_id, "status": "processing"}

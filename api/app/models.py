from sqlalchemy import Column, Integer, String, DateTime, Text, Enum
from sqlalchemy.ext.declarative import declarative_base
import enum

Base = declarative_base()


class JobStatus(enum.Enum):
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class TranslationJob(Base):
    __tablename__ = "translation_jobs"
    job_id = Column(String, primary_key=True, index=True)
    source_lang = Column(String(8))
    target_lang = Column(String(8))
    word_count = Column(Integer)
    priority = Column(Integer)
    status = Column(Enum(JobStatus), default=JobStatus.QUEUED)
    document_text = Column(Text)
    result_url = Column(String, nullable=True)
    created_at = Column(DateTime)
    started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    last_error = Column(Text, nullable=True)

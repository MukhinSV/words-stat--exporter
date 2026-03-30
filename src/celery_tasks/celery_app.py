import os
from dotenv import load_dotenv
from celery import Celery

load_dotenv()

celery_instance = Celery(
    "celery_tasks",
    broker=os.getenv("REDIS_URL"),
    include=["src.celery_tasks.tasks"],
)

from fastapi import FastAPI
from app.db import models
from app.db.database import engine
from app.api.v1.tasks import router as task_router

app = FastAPI(title='Task Tracker')

models.Base.metadata.create_all(bind=engine)

app.include_router(task_router, prefix="/api/v1", tags=["Tasks"])
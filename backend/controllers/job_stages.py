from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.models import JobStage

router = APIRouter(prefix="/job_stages", tags=["JobStage"])

@router.get("/")
def get_orderworks(db: Session = Depends(get_db)):
    return db.query(JobStage).all()

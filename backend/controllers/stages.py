from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.models import Stage

router = APIRouter(prefix="/stages", tags=["Stage"])

@router.get("/")
def get_prodstage(db: Session = Depends(get_db)):
    return db.query(Stage).all()

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.models import AIOrderRequest

router = APIRouter(prefix="/ai_order_request", tags=["AIOrderRequest"])

@router.get("/")
def get_orderworks(db: Session = Depends(get_db)):
    return db.query(AIOrderRequest).all()

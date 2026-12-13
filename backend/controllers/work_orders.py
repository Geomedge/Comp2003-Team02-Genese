from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.models import WorkOrder

router = APIRouter(prefix="/work_order", tags=["WorkOrder"])

@router.get("/")
def get_orders(db: Session = Depends(get_db)):
    return db.query(WorkOrder).all()

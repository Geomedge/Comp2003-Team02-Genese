from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.models import StockMovement

router = APIRouter(prefix="/stock_movements", tags=["StockMovement"])

@router.get("/")
def get_stock(db: Session = Depends(get_db)):
    return db.query(StockMovement).all()

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.models import Customer

router = APIRouter(prefix="/customers", tags=["Customers"])

@router.get("/")
def get_customerdetails(db: Session = Depends(get_db)):
    return db.query(Customer).all()

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.models import CustomerDetails

router = APIRouter(prefix="/customer_details", tags=["CustomerDetails"])

@router.get("/")
def get_customerdetails(db: Session = Depends(get_db)):
    return db.query(CustomerDetails).all()

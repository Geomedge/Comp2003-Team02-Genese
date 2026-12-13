from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.models import ProductType

router = APIRouter(prefix="/product_types", tags=["ProductType"])

@router.get("/")
def get_productspecs(db: Session = Depends(get_db)):
    return db.query(ProductType).all()

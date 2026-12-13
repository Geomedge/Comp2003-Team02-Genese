from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.models import ProductSpecs

router = APIRouter(prefix="/prod_stages", tags=["ProductSpecs"])

@router.get("/")
def get_productspecs(db: Session = Depends(get_db)):
    return db.query(ProductSpecs).all()

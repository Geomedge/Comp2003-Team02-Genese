from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.models import Material

router = APIRouter(prefix="/materials", tags=["Materials"])

@router.get("/")
def get_materials(db: Session = Depends(get_db)):
    return db.query(Material).all()

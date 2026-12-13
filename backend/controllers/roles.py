from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.models import Role

router = APIRouter(prefix="/roles", tags=["Role"])

class RoleCreate(BaseModel):
    name: str

@router.get("/")
def get_orderworks(db: Session = Depends(get_db)):
    return db.query(Role).all()

@router.post("/")
def create_role(role: RoleCreate, db: Session = Depends(get_db)):
    new_role = Role(**role.model_dump())
    db.add(new_role)
    db.commit()
    db.refresh(new_role)
    return new_role

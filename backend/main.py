from fastapi import FastAPI
from database import Base, engine
from models import models
import importlib
import pkgutil
from controllers import roles, users

app = FastAPI()

app.include_router(roles.router)
app.include_router(users.router)


Base.metadata.create_all(bind=engine)




@app.get("/health")
def health_check():
    return {"status": "ok"}
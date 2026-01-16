from fastapi import FastAPI
from backend.database.db import engine, Base
from backend.routes.routes import router

Base.metadata.create_all(bind=engine)

api = FastAPI(title="Student Management Auth System")

api.include_router(router)

@api.get("/")
def root():
    return {"message": "FastAPI Auth System Running"}

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database.deps import get_db
from backend.models.tables_model import User , Task
from backend.auth.auth import  create_access_token 
from backend.models.pydantic_model import Signup, Login, TaskCreate, TaskUpdate
from backend.services.data import (signup_user,login_user,create_task,view_tasks,update_task,delete_task)
router = APIRouter()

@router.post("/signup")
def signup(data: Signup, db: Session = Depends(get_db)):
    return signup_user(data, db)

@router.post("/login")
def login(data: Login, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    token = create_access_token({"sub": user.email})
    return {"access_token": token, "token_type": "bearer"}

@router.post("/tasks")
def add_task(data: TaskCreate, db: Session = Depends(get_db)):
    return create_task(data, db)

@router.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    return view_tasks(db)

@router.put("/tasks/{task_id}")
def update(task_id: int, data: TaskUpdate, db: Session = Depends(get_db)):
    return update_task(task_id, data, db)

@router.delete("/tasks/{task_id}")
def delete(task_id: int, db: Session = Depends(get_db)):
    return delete_task(task_id, db)

from sqlalchemy.orm import Session 
# from fastapi import APIRouter , Depends 
# from backend.database.deps import get_db
from backend.models.pydantic_model import Signup , Login , TaskCreate , TaskUpdate
from backend.models.tables_model import User , Task  

def signup_user(data:Signup , db:Session ):
    if db.query(User).filter(User.email == data.email).first():
        return{"message":"not sigup"}
    new_user = User(**data.dict())
    db.add(new_user)
    db.commit()
    db.close()
    return {"message":"signup successfully"}

def login_user(data:Login , db:Session):
    user = db.query(User).filter(User.email == data.email).first()
    return{"message":"login success"}
       

def create_task(data:TaskCreate , db:Session ):

    # if db.query(User).filter(User.email ==data.email).first():
    new_task = Task( title=data.title,
        description=data.description,
        due_date=data.DueDate, 
        priority=data.priority,
        status="not finished")
    db.add(new_task)
    db.commit()
  
    return{"message":"new task created"}

def view_tasks(db:Session):
    return db.query (Task).all()

def update_task(task_id: int, data: TaskUpdate, db: Session):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        return {"message": "task not found"}

    task.title = data.title
    task.description = data.description
    task.due_date = data.DueDate  
    task.priority = data.priority
    task.status = data.status
    db.commit()
    return {"message": "updated task"}


def delete_task(task_id: int, db:Session ):
    task = db.query(Task).filter(Task.id == task_id).first()
    db.delete(task)
    db.commit()
    return{"message":"task deleted"}
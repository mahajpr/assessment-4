from pydantic import BaseModel

class Signup(BaseModel):
    name:str
    email:str
    password:str

class Login(BaseModel):
    email:str
    password:str

class TaskCreate(BaseModel):
    title:str
    description:str
    DueDate:str
    priority:str

class TaskUpdate(BaseModel):
    title:str
    description: str
    DueDate: str
    priority: str
    status: str

from backend.database.db import Base
from sqlalchemy import String , Column , Integer , ForeignKey

class  User(Base):
    __tablename__="users"

    id = Column(Integer , primary_key = True)
    name= Column(String , unique = True)
    email = Column(String , unique = True)
    password = Column(String)

class Task(Base):
    __tablename__="tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    due_date = Column(String)
    priority = Column(String)
    status = Column(String, default="Pending")
    owner_id = Column(Integer, ForeignKey("users.id"))

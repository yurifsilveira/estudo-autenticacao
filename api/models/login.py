from sqlmodel import SQLModel,Field
from typing import Optional
from pydantic import EmailStr
from uuid import uuid4

class User(SQLModel, table=True):
    id: Optional[str] = Field(default=None, primary_key=True)
    username: str 
    password: str
    name: str
    email: EmailStr
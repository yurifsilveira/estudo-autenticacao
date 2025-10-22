from sqlalchemy import create_engine,text
from sqlmodel import Session
from argon2 import PasswordHasher
from random import randint

URL_DB_TEST = "sqlite:///test.db"
ph = PasswordHasher()
engine = create_engine(URL_DB_TEST)

def get_session():
    

    with Session(engine) as session:
         
        yield session


from fastapi import FastAPI,Request
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel
from os import remove, listdir
from dotenv import load_dotenv


load_dotenv()

from config import core
from routers import auth, login

if "test.db" in listdir():
    remove("test.db")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SQLModel.metadata.create_all(core.engine)


app.include_router(auth.jwt.router)
app.include_router(login.router)
app.include_router(auth.oauth2.router)

from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.responses import RedirectResponse
from sqlmodel import Session, select
import hashlib

from models import login
from routers.auth import basic
from config import core

router = APIRouter(
    prefix="/test"
)

@router.get("/user")
async def read_user(request: Request,
              username: str=None,
              email: str=None,
              session: Session = Depends(core.get_session)
              ):
    
    basic.verify_auth(request)
    
    statement = select(login.User)
    statement = statement.where(login.User.username == username) if username else statement
    statement = statement.where(login.User.email == email) if email else statement

    result = session.exec(statement)

    if not result:

        return HTTPException(
            status.HTTP_404_NOT_FOUND,
            detail= "Item not found"
        )
    
    return result.all()

@router.post("/user")
def create_user(user: login.User,
                request: Request,
                session: Session = Depends(core.get_session)
                ):

    ids = f"{user.username.lower()}.{user.email.lower()}"
    ids =  hashlib.sha256(ids.encode("utf-8")).hexdigest()
    user.id = ids
    hashed_password = core.ph.hash(user.password)
    user.password = hashed_password

    session.add(user)
    session.commit()
    session.refresh(user)


@router.delete("/user")
def delete_user(
              request: Request,
              username: str=None,
              session: Session = Depends(core.get_session)
              ):
    if username:
        statement = select(login.User)
        statement = statement.where(login.User.username == username)

        result = session.exec(statement)
        session.delete(result.one())
        session.commit()
    
        
        return f"{username} successfully deleted"
    
    return HTTPException(
        status.HTTP_405_METHOD_NOT_ALLOWED
    )
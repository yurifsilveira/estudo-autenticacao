from fastapi import APIRouter, Response, Request, Form,Depends
from fastapi import HTTPException, status
from time import time
from base64 import b64decode, urlsafe_b64encode
import json
import hmac
from hashlib import sha256
from pydantic import BaseModel
from os import environ
from sqlmodel import select, Session
from typing import Annotated

from config import core
from models.login import User

secret_password = environ["SECRET_JWT"]

def not_authenticated():
    
    """
    Raises an HTTP 401 Unauthorized exception with a WWW-Authenticate header.
    Raises:
        HTTPException: {'status_code':401,'details': 'Invalid credentials'}
    """
  
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )


def base64url_encode(data: bytes) -> str:
    """
    Encodes data using base64 URL-safe encoding without padding.

    Parameters
    ------------
        data (bytes) : The data to encode.
    Returns
    ------------
        encoded (str) : The base64 URL-safe encoded string without padding.
    """
    return urlsafe_b64encode(data).decode().rstrip("=")

def generate_token_jwt(username: str, name: "str") -> str:
    """
    Generates a token for the given username.

    Parameters
    ------------
        username (str) : The username for which to generate the token.
        name (str) : The name of the user.
    Returns
    ------------
        token (str) : A generated token string.
    """
    
    header = {"alg": "HS256", "typ": "JWT"}
    payload = {"sub": username, "name": name, "exp": int(time() + 3600)}

    header_b64 = base64url_encode(json.dumps(header, separators=(",", ":")).encode())
    payload_b64 = base64url_encode(json.dumps(payload, separators=(",", ":")).encode())
    unsigned_token = f"{header_b64}.{payload_b64}"

    signature = hmac.new(
        secret_password.encode(),
        unsigned_token.encode(),
        sha256
    ).digest()

    signature_b64 = base64url_encode(signature)

    token = f"{unsigned_token}.{signature_b64}"
    return token


def verify_token(token: str) -> bool:
    """
    Verifies the provided token.

    Parameters
    ------------
        token (str) : The token to verify.
    Returns
    ------------
        is_valid (bool) : True if the token is valid, False otherwise.
    """

    ...
    header_b64, payload_b64, signature_b64 = token.split(".")
    unsigned_token = f"{header_b64}.{payload_b64}"

    expected_signature = hmac.new(
        secret_password.encode(),
        unsigned_token.encode(),
        sha256
    ).digest()

    expected_signature_b64 = base64url_encode(expected_signature)

    if not hmac.compare_digest(signature_b64, expected_signature_b64):
        
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token signature",
            headers={"WWW-Authenticate": "Bearer"})

    payload_json = b64decode(payload_b64 + "==").decode()
    payload = json.loads(payload_json)

    if payload.get("exp") and payload["exp"] < time():
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expired",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return True

router = APIRouter(
    prefix="/test/auth"
)

@router.post("/jwt")
def auth_test_jwt(
    username: Annotated[str, Form()],
    password: Annotated[str, Form()],
    response: Response,
    session: Session = Depends(core.get_session)    
    ):
    """
    Return JWT token if the user is authenticated.

    Parameters
    ------------
        username: str
            Usuário de autenticação.
        password: str
            Senha para autenticação.
        session: sqlmodel.Session
            Sessão do banco para conexão

    Returns
    ------------
        result: 
            token jwt.
    """
    statement = select(User)
    statement = statement.where(User.username == username)
    result = session.exec(statement).first()

    if result:

        try:
            core.ph.verify(result.password, password)

            token = generate_token_jwt(username, "nome_qualquer")

            response.headers["Authorization"] = f"Bearer {token}"

            return {"message": "Login successful", "token": token}
        
        except:
            return not_authenticated()
    
    else:

        return not_authenticated()
    




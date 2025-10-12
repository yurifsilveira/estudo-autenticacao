from fastapi import APIRouter, Request, HTTPException, status
from fastapi.responses import RedirectResponse
from base64 import b64decode
from binascii import Error as BinasciiError
from os import environ

user = environ["USERNAME_REGISTER"]
secret_password = environ["SECRET_REGISTER"]

router = APIRouter(
    prefix="/test/auth"
)

def not_authenticated():
    """
    Raises an HTTP 401 Unauthorized exception with a WWW-Authenticate header.
    Raises:
        HTTPException: {'status_code':401,'details': Not authenticated, 'WWW-Authenticate': 'Basic'}
    """

    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                        detail='Not authenticated', 
                        headers={'WWW-Authenticate': 'Basic'})

def verify_auth(request: Request):

    if not 'Authorization' in request.headers:
        not_authenticated()

    auth = request.headers['Authorization']

    try:
        decoded = b64decode(auth.split(" ")[1]).decode()
    except (BinasciiError, UnicodeDecodeError, IndexError, ValueError):
        not_authenticated()

    try:
        username, password = decoded.split(":", 1)
    except ValueError:
        not_authenticated()

    if username != user or password != secret_password or not auth.startswith('Basic '):
        not_authenticated()  


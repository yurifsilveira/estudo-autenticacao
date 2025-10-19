from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse
from os import environ
from secrets import token_urlsafe
from requests import post,get

from . import jwt

router = APIRouter(
    prefix="/test/auth"
)

client_id = environ["CLIENT_ID"]
redirect_uri = environ["REDIRECT_URI"]
token_uri = environ["GOOGLE_TOKEN_URL"]
client_secret = environ["CLIENT_SECRET"]
url_redirect_sucess= environ["URL_REDIRECT_SUCCESS"]
url_redirect_failure= environ["URL_REDIRECT_FAILURE"]

@router.get("/oauth2")
def auth_oauth2():
    """
    Inicia o fluxo de autenticação OAuth2, redirecionando o usuário para o provedor de autenticação - Google.
    
    Returns
    ------------
        response:
            RedirectResponse
    """

    state = token_urlsafe(16)
    print(f"Generated state: {state}")
    ENDPOINT_GOOGLE = f"https://accounts.google.com/o/oauth2/v2/auth?client_id={client_id}&redirect_uri={redirect_uri}&response_type=code&scope=email%20profile&access_type=offline&prompt=consent&state={state}"
    
    response = RedirectResponse(url=ENDPOINT_GOOGLE)

    response.set_cookie("oauth_state", state, httponly=True, secure=False)

    return response

@router.get("/oauth2callback")
def auth_oauth2_callback(code: str, state:str, request: Request):

    """
    Rota de callback para o fluxo de autenticação OAuth2. Troca o código de autorização por um token de acesso e obtém informações do usuário.
    
    Parameters
    ------------
        code (str) : Código de autorização retornado pelo provedor de autenticação.
        state (str) : Parâmetro de estado para prevenção de CSRF.

    Returns
    ------------
        response:
            RedirectResponse
    
    """
    
    try:
        expected_state = request.cookies.get("oauth_state")

        if state != expected_state:
            return {"error": "Invalid state parameter"}
        
        response = post(
            token_uri,
            {
                "code": code,
                "client_id": client_id,
                "client_secret": client_secret,
                "redirect_uri": redirect_uri,
                "grant_type": "authorization_code"
            }, 
            {
                "Content-Type": "application/x-www-form-urlencoded"
            }
        )
        values = response.json()
        token = response.json().get('access_token')
        scopes = values.get("scope", "").split(" ")
        scopes = [scope for scope in scopes if r"https://www.googleapis.com/auth" in scope] 
        
        if response.status_code != 200 or not all([scope.split(".")[-1] in ["email", "profile"] for scope in scopes]):
            print("Erro ao obter token ou escopos insuficientes")
            return RedirectResponse(url_redirect_failure)

        datas = get(
                environ["URL_INFO_USER_GOOGLE"],
                headers={"Authorization": f"Bearer {token}"}
            )
        
        return RedirectResponse("/test/auth/success?username={}&email={}".format(datas.json().get("name"), datas.json().get("email")))
    
    except Exception as e:
        

        return RedirectResponse("/test/auth/failure")

@router.get("/success")
def auth_oauth2_success(username: str, email: str): 
    

    redirect = RedirectResponse(f"{url_redirect_sucess}?username={username}&email={email}")
    

    return redirect

@router.get("/failure")
def auth_oauth2_failure():  
    return {"message": "Ocorreu uma falha no login!"}
# 🔐 Tela de Login — Implementação de Autenticação
## 🧭 Introdução

Este repositório implementa uma tela de login, com o intuito prático de ilustrar processos de autenticação e validar o conhecimento teórico adquirido em artigos sobre os modos mais populares de autenticação.

>⚠️ Observação: Não foram implementadas todas as verificações necessárias para assegurar uma aplicação completa. O foco está nas etapas básicas dos processos.

## ⚙️ Configurações e Instalações

Para instalar os pacotes necessários da aplicação, execute o comando abaixo no terminal:

```
pip install -r requirements.txt
```

Além disso, é necessário instalar o [OpenSSL](https://github.com/openssl/openssl?tab=readme-ov-file) para configuração do protocolo **HTTPS**.O link acima contém um guia completo sobre como instalar o software e gerar os tokens secretos. Após a instalação, gere os certificados executando:

```
openssl req -new -x509 -key chave_privada.key -out certificado.crt -days 365
```
>💡 **Dica:** Gere o token com OpenSSL dentro do diretório `backend` antes de executar os comandos de inicialização.

Outro passo essencial é registrar uma aplicação no Google Cloud para habilitar o uso do OAuth 2.0.Veja o passo a passo neste vídeo: 🎥 [Guia OAuth 2.0 no Google Cloud](https://www.youtube.com/shorts/WABhO9KsOpU)

Após o cadastro, defina as seguintes variáveis de ambiente:
```bash
CLIENT_SECRET="Chave gerada na ativação do recurso no Google Cloud"
TOKEN_URL="https://oauth2.googleapis.com/token"
GOOGLE_TOKEN_URL="https://accounts.google.com/o/oauth2/v2/auth"
CLIENT_ID="ID da aplicação encontrado no Google Cloud"

```
Outras variáveis necessárias:
```bash
REDIRECT_URI="https://localhost:8000/test/auth/oauth2callback"
URL_REDIRECT_SUCCESS="https://localhost:5000/success"
URL_REDIRECT_FAILURE="https://localhost:8000/test/auth/failure"
URL_INFO_USER_GOOGLE="https://www.googleapis.com/oauth2/v2/userinfo"
```
## ▶️ Executando

Para iniciar o backend, use o Uvicorn para subir a aplicação (porta padrão: 8000):

```python
uvicorn main:app --host 0.0.0.0 --port 8000 --loop asyncio --reload --ssl-keyfile=key.pem --ssl-certfile=cert.pem
```

Para o Frontend, executo apenas o modulo frontend:

```python
python frontend.py
```

> Não é abordado, mas é necessário a ativação do ambiente virtual criado para um bom funcionamento da ferramenta


## Linguagens e Tecnologias

![Python](https://img.shields.io/badge/Python-black?logo=python&logoColor=yellow) ![HTML](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white) ![CSS](https://img.shields.io/badge/CSS-yellow?logo=css&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-red?logo=flask&logoColor=white) ![Fastapi](https://img.shields.io/badge/FastApi-blue?logo=FASTAPI&logoColor=white) ![Google](https://img.shields.io/badge/GoogleCloud-oragen?logo=Google&logoColor=white)

### Resumo Breve dos Modos de Autenticação

* JWT (Autenticação baseado em token)
> Em breve.
* OAuth 2.0
> Em breve.
* Basic Autentication
> Em breve.

### Referências Bibliográficas

* [Developers Google](https://developers.google.com/identity/protocols/oauth2/web-server?hl=pt-br#httprest_1)
* [JWT](https://www.jwt.io/introduction#difference-validating-verifying-jwt)
* [DigitalOcean](https://www.digitalocean.com/community/tutorials/an-introduction-to-oauth-2)
* [ByteByteCode Auth2.0](https://www.youtube.com/watch?v=ZV5yTm4pT8g)
* [ByteByteCode JWT](https://www.youtube.com/watch?v=fyTxwIa-1U0&t=15s)








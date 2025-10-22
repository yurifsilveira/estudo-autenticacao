openssl req -new -x509 -key chave_privada.key -out certificado.crt -days 365
uvicorn main:app --host 0.0.0.0 --port 8000 --loop asyncio --reload --ssl-keyfile=key.pem --ssl-certfile=cert.pem
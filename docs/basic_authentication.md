## Autenticação Básica

- É um método que utiliza um usuário e uma senha para realizar a autenticação através de uma requisição HTTP.
- As credenciais são enviadas no cabeçalho da requisição, no campo **Authorization**, com a seguinte estrutura:
```
Authorization: Basic <Base64(username:password)>
```

### Funcionamento

1. O cliente tenta acessar uma URL protegida;
2. O servidor verifica a existência do cabeçalho *Authorization*.  
 - Caso não exista, responde com **401 Unauthorized** e o cabeçalho `WWW-Authenticate: Basic`;
3. O cliente é notificado. O browser, ao receber esse cabeçalho, abre um pop-up solicitando usuário e senha.  
 - O valor enviado é `username:password`, codificado em **Base64** (não é criptografia, apenas codificação);
4. O servidor decodifica o valor de *Authorization* e valida as credenciais.  
 - Se corretas, responde com sucesso; caso contrário, mantém o 401;
5. O ciclo de comunicação continua de forma autenticada.

> **Observação:** este tipo de autenticação deve ser utilizado somente sobre conexões seguras (**HTTPS/TLS**), pois as credenciais podem ser facilmente decodificadas se interceptadas.

### Ilustração

sequenceDiagram
participant C as Cliente (Browser)
participant S as Servidor

C->>S: 1. Requisição sem credenciais
S-->>C: 2. 401 Unauthorized<br/>WWW-Authenticate: Basic
C->>S: 3. Nova requisição<br/>Authorization: Basic Base64(username:password)
S-->>C: 4. Valida credenciais<br/>200 OK ou 401 Unauthorized


### Exemplo

O código de implementação pode ser encontrado em [src/basic_authentication.py](src/basic_authentication.py)

# pelo cmd: 
'''
uvicorn -> asgi server 
gerenciador do nosso servidor que permite gerenciar requisições 

sqlalchemy -> criação do banco e estruta dele 

passlib[bcrypt] -> criptografar senhas de forma segura

python-jose[cryptography] -> tokens jwt -> jason web token 

python-dotenv -> gerenciar arquivos de variaaveis de ambiente

python-multipart -> dependencia do python-jose
'''

## Quando for colocar a api no ar:
# uvicorn main:app --reload -> cria um servidor usando o uvicorn executa a main  e coloca a variavel app criada

from fastapi import FastAPI

app = FastAPI()

#importar os outros arquivos apenas depois da criação do app
from auth_routes import auth_router
from order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router)

# rotas do sistema: 
# dominio/rota  (path)
# (endpoint)

'''
Requisições: (famoso crud)
Rest APIs
Get -> leitura/pegar 
Post -> enviar/criar
Put/Patch -> edição 
Delete -> deletar
'''
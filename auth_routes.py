from fastapi import APIRouter

# define que todas as rotas criadas aqui serão: dominio/auth/
auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/")
async def autenticar():
    return {"mensagem": "Você acessou a rota padrao de autentificação", "autentificado": False}

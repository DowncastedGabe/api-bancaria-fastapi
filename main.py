from fastapi import FastAPI
from database import engine, Base
from routers import auth, transacoes

app = FastAPI(
    title="API Bancária Assíncrona Modular",
    description="API para gerenciamento de contas estruturada em módulos.",
    version="1.0.0"
)

# Inicializa as tabelas do banco de dados na inicialização
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Registra as rotas (routers)
app.include_router(auth.router)
app.include_router(transacoes.router)
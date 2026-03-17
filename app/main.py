from asyncio.sslproto import AppProtocolState

from fastapi import FastAPI
from app.database import Base, engine
from app.route.usuario import usuario
from app.route.passageiro import passageiro
from app.route.motorista import motorista
from app.route.veiculo import veiculo
from app.route.classe import classe
from app.route.combustivel import combustivel

# Criar todas as entidades no banco de dados
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(usuario, tags=["Usuários"])
app.include_router(passageiro, tags=["Passageiros"])
app.include_router(motorista, tags=["Motoristas"])
app.include_router(veiculo, tags=["Veículos"])
app.include_router(classe, tags=["Classes"])
app.include_router(combustivel, tags=["Combustíveis"])

@app.get("/")
async def health_check():
    return {"status": "API Online"}
from asyncio.sslproto import AppProtocolState

from fastapi import FastAPI
from app.database import Base, engine
from app.route.usuario import usuario
from app.route.passageiro import passageiro
from app.route.motorista import motorista
from app.route.veiculo import veiculo
from app.route.classe import classe
from app.route.combustivel import combustivel
from app.route.modelo_veiculo import modelo_veiculo
from app.route.metodo_pagamento import metodo_pagamento
from app.route.pagamento import pagamento
from app.route.motorista_veiculo import motorista_veiculo
from app.route.corrida import corrida
from app.route.servico import servico
from app.route.avaliacao import avaliacao


# Criar todas as entidades no banco de dados
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(usuario, tags=["Usuários"])
app.include_router(passageiro, tags=["Passageiros"])
app.include_router(motorista, tags=["Motoristas"])
app.include_router(veiculo, tags=["Veículos"])
app.include_router(classe, tags=["Classes"])
app.include_router(combustivel, tags=["Combustíveis"])
app.include_router(modelo_veiculo, tags=["Modelos de Veículos"])
app.include_router(metodo_pagamento, tags=["Métodos de Pagamento"])
app.include_router(pagamento, tags=["Pagamentos"])
app.include_router(motorista_veiculo, tags=["Motorista-Veículo"])
app.include_router(corrida, tags=["Corridas"])
app.include_router(servico, tags=["Serviços"])
app.include_router(avaliacao, tags=["Avaliações"])

@app.get("/")
async def health_check():
    return {"status": "API Online"}
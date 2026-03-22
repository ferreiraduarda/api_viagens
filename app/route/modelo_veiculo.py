from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.modelo_veiculo import ModeloVeiculoModel
from app.schema.modelo_veiculo import ModeloVeiculoSchema, ModeloVeiculoUpdateSchema

modelo_veiculo = APIRouter(tags=["Modelos de Veículos"])

@modelo_veiculo.post("/criar-modelo-veiculo")
async def criar_modelo(dados: ModeloVeiculoSchema, db: Session = Depends(get_db)):
    novo = ModeloVeiculoModel(**dados.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo

@modelo_veiculo.get("/modelos-veiculos")
async def listar_modelos(db: Session = Depends(get_db)):
    return db.query(ModeloVeiculoModel).all()
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.motorista_veiculo import MotoristaVeiculoModel
from app.schema.motorista_veiculo import MotoristaVeiculoSchema

motorista_veiculo = APIRouter(tags=["Motorista-Veículo"])

@motorista_veiculo.post("/vincular-motorista-veiculo")
async def vincular(dados: MotoristaVeiculoSchema, db: Session = Depends(get_db)):
    novo = MotoristaVeiculoModel(**dados.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo

@motorista_veiculo.get("/motorista-veiculo")
async def listar_vinculos(db: Session = Depends(get_db)):
    return db.query(MotoristaVeiculoModel).all()
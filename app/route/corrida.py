from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.corrida import CorridaModel
from app.schema.corrida import CorridaSchema, CorridaUpdateSchema

corrida = APIRouter(tags=["Corridas"])

@corrida.post("/criar-corrida")
async def criar_corrida(dados: CorridaSchema, db: Session = Depends(get_db)):
    nova_corrida = CorridaModel(**dados.model_dump())
    db.add(nova_corrida)
    db.commit()
    db.refresh(nova_corrida)
    return nova_corrida

@corrida.get("/corridas")
async def listar_corridas(db: Session = Depends(get_db)):
    return db.query(CorridaModel).all()

@corrida.put("/corridas/{id}")
async def atualizar_corrida(id: int, dados: CorridaUpdateSchema, db: Session = Depends(get_db)):
    item = db.query(CorridaModel).filter(CorridaModel.id == id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Corrida não encontrada")
    for chave, valor in dados.model_dump(exclude_unset=True).items():
        setattr(item, chave, valor)
    db.commit()
    db.refresh(item)
    return {"mensagem": "Corrida atualizada", "corrida": item}
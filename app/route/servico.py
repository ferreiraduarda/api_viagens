from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.servico import ServicoModel
from app.schema.servico import ServicoSchema, ServicoUpdateSchema

servico = APIRouter(tags=["Serviços"])

@servico.post("/criar-servico")
async def criar_servico(dados: ServicoSchema, db: Session = Depends(get_db)):
    novo_servico = ServicoModel(**dados.model_dump())
    db.add(novo_servico)
    db.commit()
    db.refresh(novo_servico)
    return novo_servico

@servico.get("/servicos")
async def listar_servicos(db: Session = Depends(get_db)):
    return db.query(ServicoModel).all()

@servico.put("/servicos/{id}")
async def atualizar_servico(id: int, dados: ServicoUpdateSchema, db: Session = Depends(get_db)):
    servico_api = db.query(ServicoModel).filter(ServicoModel.id == id).first()
    if not servico_api:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")
    for chave, valor in dados.model_dump(exclude_unset=True).items():
        setattr(servico_api, chave, valor)
    db.commit()
    db.refresh(servico_api)
    return {"mensagem": "Serviço atualizado", "servico": servico_api}

@servico.delete("/servicos/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_servico(id: int, db: Session = Depends(get_db)):
    item = db.query(ServicoModel).filter(ServicoModel.id == id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")
    db.delete(item)
    db.commit()
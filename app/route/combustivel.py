from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.combustivel import CombustivelModel
from app.schema.combustivel import CombustivelSchema

combustivel = APIRouter(tags=["Combustíveis"])

@combustivel.post("/criar-combustivel")
async def criar_combustivel(dados: CombustivelSchema, db: Session = Depends(get_db)):
    novo_combustivel = CombustivelModel(**dados.model_dump())
    db.add(novo_combustivel)
    db.commit()
    db.refresh(novo_combustivel)
    return novo_combustivel

@combustivel.get("/combustivel")
async def listar_combustiveis(db: Session = Depends(get_db)):
    return db.query(CombustivelModel).all()

@combustivel.put("/combustivel/{id}")
async def atualizar_combustivel(id: int, dados: CombustivelSchema, db: Session =
                                 Depends(get_db)):
    combustivel_api = db.query(CombustivelModel).filter(CombustivelModel.id ==
                                                         id).first()

    if not combustivel_api:
        raise HTTPException(status_code=404, detail="""Combustível 
                            não encontrado""")
    
    for chave, valor in dados.model_dump(exclude_unset=True).items():
        setattr(combustivel_api, chave, valor)
    
    db.commit()
    db.refresh(combustivel_api)
    return {
        "mensagem": "Combustível atualizado com sucesso", 
        "combustivel": combustivel_api
    }

@combustivel.delete("/combustivel/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_combustivel(id: int, db: Session = Depends(get_db)):
    combustivel_api = db.query(CombustivelModel).filter(CombustivelModel.id ==
                                                         id).first()

    if not combustivel_api:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Combustível não encontrado"
        )
    
    db.delete(combustivel_api)
    db.commit()
    return None
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.classe import ClasseModel
from app.schema.classe import ClasseSchema, ClasseUpdateSchema

classe = APIRouter(tags=["Classes"])

@classe.post("/criar-classe")
async def criar_classe(dados: ClasseSchema, db: Session = Depends(get_db)):
    nova_classe = ClasseModel(**dados.model_dump())
    db.add(nova_classe)
    db.commit()
    db.refresh(nova_classe)
    return nova_classe

@classe.get("/classes")
async def listar_classes(db: Session = Depends(get_db)):
    return db.query(ClasseModel).all()

@classe.put("/classes/{id}")
async def atualizar_classe(id: int, dados: ClasseUpdateSchema, db: Session =
                           Depends(get_db)):
    classe_api = db.query(ClasseModel).filter(ClasseModel.id == id).first()

    if not classe_api:
        raise HTTPException(status_code=404, detail="Classe não encontrada")
    
    for chave, valor in dados.model_dump(exclude_unset=True).items():
        setattr(classe_api, chave, valor)
    
    db.commit()
    db.refresh(classe_api)
    return {"mensagem": "Classe atualizada com sucesso", "classe":
             classe_api}

@classe.delete("/classes/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_classe(id: int, db: Session = Depends(get_db)):
    classe_api = db.query(ClasseModel).filter(ClasseModel.id == id).first()

    if not classe_api:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Classe não encontrada"
        )
    
    db.delete(classe_api)
    db.commit()
    return None
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.avaliacao import AvaliacaoModel
from app.schema.avaliacao import AvaliacaoSchema, AvaliacaoUpdateSchema

avaliacao = APIRouter(tags=["Avaliações"])

@avaliacao.post("/criar-avaliacao")
async def criar_avaliacao(dados: AvaliacaoSchema, db: Session = Depends(get_db)):
    nova = AvaliacaoModel(**dados.model_dump())
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return nova

@avaliacao.get("/avaliacoes")
async def listar_avaliacoes(db: Session = Depends(get_db)):
    return db.query(AvaliacaoModel).all()

@avaliacao.put("/avaliacoes/{id}")
async def atualizar_avaliacao(id: int, dados: AvaliacaoUpdateSchema, db: Session = Depends(get_db)):
    item = db.query(AvaliacaoModel).filter(AvaliacaoModel.id == id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Avaliação não encontrada")
    for chave, valor in dados.model_dump(exclude_unset=True).items():
        setattr(item, chave, valor)
    db.commit()
    db.refresh(item)
    return {"mensagem": "Nota atualizada", "avaliacao": item}
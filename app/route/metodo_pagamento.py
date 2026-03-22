from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.metodo_pagamento import MetodoPagamentoModel
from app.schema.metodo_pagamento import MetodoPagamentoSchema, MetodoPagamentoUpdateSchema

metodo_pagamento = APIRouter(tags=["Métodos de Pagamento"])

@metodo_pagamento.post("/criar-metodo-pagamento")
async def criar_metodo(dados: MetodoPagamentoSchema, db: Session = Depends(get_db)):
    novo = MetodoPagamentoModel(**dados.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo

@metodo_pagamento.get("/metodos-pagamento")
async def listar_metodos(db: Session = Depends(get_db)):
    return db.query(MetodoPagamentoModel).all()
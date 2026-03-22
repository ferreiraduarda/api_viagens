from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.pagamento import PagamentoModel
from app.schema.pagamento import PagamentoSchema, PagamentoUpdateSchema

pagamento = APIRouter(tags=["Pagamentos"])

@pagamento.post("/criar-pagamento")
async def criar_pagamento(dados: PagamentoSchema, db: Session = Depends(get_db)):
    novo_pagamento = PagamentoModel(**dados.model_dump())
    db.add(novo_pagamento)
    db.commit()
    db.refresh(novo_pagamento)
    return novo_pagamento

@pagamento.get("/pagamentos")
async def listar_pagamentos(db: Session = Depends(get_db)):
    return db.query(PagamentoModel).all()
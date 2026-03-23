from sqlalchemy import Column, Integer, String
from app.database import Base

class MetodoPagamentoModel(Base):
    __tablename__ = "metodo_pagamento"
    id = Column(Integer, primary_key=True, index=True)
    descricao = Column(String(50), nullable=False)
    nome_financeira = Column(String(100), nullable=True)
from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from app.database import Base
from datetime import datetime

class PagamentoModel(Base):
    __tablename__ = "pagamento"
    id = Column(Integer, primary_key=True, index=True)
    id_corrida = Column(Integer, ForeignKey("corrida.id"), nullable=False)
    id_metodo_pagamento = Column(Integer, ForeignKey("metodo_pagamento.id"), nullable=False)
    valor = Column(Float, nullable=False)
    datahora_transacao = Column(DateTime, default=datetime.now)
from sqlalchemy import Column, Integer, Datetime, Float
from sqlalchemy.orm import relationship
from app.database import Base

class AvaliacaoModel(Base):
    __tablename__ = "avaliacao"
    id = Column(Integer, primary_key=True, index=True)
    nota_passageiro = Column(Float, nullable=False)
    nota_motorista = Column(Float, nullable=False)
    datahora_limite = Column(DateTime, nullable=False)
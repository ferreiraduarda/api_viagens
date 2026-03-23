from sqlalchemy import Column, Integer, DateTime, Float
from app.database import Base
from sqlalchemy.orm import relationship

class AvaliacaoModel(Base):
    __tablename__ = "avaliacao"
    id = Column(Integer, primary_key=True, index=True)
    nota_passageiro = Column(Float, nullable=False)
    nota_motorista = Column(Float, nullable=False)
    datahora_limite = Column(DateTime, nullable=False)

    corrida = relationship("CorridaModel", back_populates="avaliacao")
from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class CombustivelModel(Base):
    __tablename__ = "combustivel"

    id = Column(Integer, primary_key=True, index=True)
    descricao = Column(String(50), nullable=False, unique=True)
    fator_carbono = Column(Float, nullable=False)
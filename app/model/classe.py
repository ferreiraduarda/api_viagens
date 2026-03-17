from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class ClasseModel(Base):
    __tablename__ = "classe"
    id = Column(Integer, primary_key=True, index=True)
    nome_classe = Column(String(100), nullable=False, index=True)
    fator_preco = Column(Float)
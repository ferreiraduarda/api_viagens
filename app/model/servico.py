from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship, mapped_column
from app.database import Base

class ServicoModel(Base):
    __tablename__ = "servico"
    id = Column(Integer, primary_key=True, index=True)
    nome_servico = Column(String(100), nullable=False, index=True)
    id_classe = mapped_column(ForeignKey("classe.id"), nullable=False)

    classe = relationship("ClasseModel", back_populates="servico")
    corrida = relationship("CorridaModel", back_populates="servico")
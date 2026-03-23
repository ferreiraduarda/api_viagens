from sqlalchemy import Column, Integer, String, Float
from app.database import Base
from sqlalchemy.orm import relationship

class ClasseModel(Base):
    __tablename__ = "classe"
    id = Column(Integer, primary_key=True, index=True)
    nome_classe = Column(String(100), nullable=False, index=True)
    fator_preco = Column(Float)

    veiculo = relationship("VeiculoModel", back_populates="classe")
    servico = relationship("ServicoModel", back_populates="classe")
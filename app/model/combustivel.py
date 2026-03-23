from sqlalchemy import Column, Integer, String, Float
from app.database import Base
from sqlalchemy.orm import relationship

class CombustivelModel(Base):
    __tablename__ = "combustivel"

    id = Column(Integer, primary_key=True, index=True)
    descricao = Column(String(50), nullable=False, unique=True)
    fator_carbono = Column(Float, nullable=False)

    modelo_veiculo = relationship("ModeloVeiculoModel",
                                   back_populates="combustivel")
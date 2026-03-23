from sqlalchemy import Column, ForeignKey, Integer, String, Boolean
from sqlalchemy.orm import relationship, mapped_column
from app.database import Base

class VeiculoModel(Base):
    __tablename__ = "veiculo"

    id = Column(Integer, primary_key=True, index=True)
    placa = Column(String(7), nullable=False, unique=True)
    id_modelo = mapped_column(ForeignKey("modelo_veiculo.id"), nullable=False)
    tem_seguro = Column(Boolean, nullable=False, default=False)
    id_classe = mapped_column(ForeignKey("classe.id"), nullable=False)

    modelo_veiculo = relationship("ModeloVeiculoModel", back_populates="veiculo")
    classe = relationship("ClasseModel", back_populates="veiculo")
    motorista_veiculo = relationship("MotoristaVeiculoModel",
                                    back_populates="veiculo")
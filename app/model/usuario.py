from sqlalchemy import Column, Integer, String
from app.database import Base
from sqlalchemy.orm import relationship

class UsuarioModel(Base):
    __tablename__ = "usuario"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    cpf = Column(String(14), unique=True, nullable=False)
    data_nascimento = Column(String(255), nullable=False)
    idade = Column(Integer)
    email = Column(String(100), unique=True, nullable=False)
    senha = Column(String(255), nullable=False)
    usuario = Column(String(50), unique=True, nullable=False)

    passageiro = relationship("PassageiroModel", back_populates="usuario")
    motorista = relationship("MotoristaModel", back_populates="usuario")
    corrida = relationship("CorridaModel", back_populates="usuario")
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class MotoristaModel(Base):
    __tablename__ = "motorista"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuario.id"), nullable=False)
    media_avaliacao = Column(Float, nullable=True)
    cnh = Column(String(11), unique=True, nullable=False, index=True)

    usuario = relationship("UsuarioModel")
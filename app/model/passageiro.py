from sqlalchemy import Column, Integer, Float
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship, mapped_column
from app.database import Base

class PassageiroModel(Base):
    __tablename__ = "passageiro"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = mapped_column(ForeignKey("usuario.id"), nullable=False)
    media_avaliacao = Column(Float, nullable=True)

    usuario = relationship("UsuarioModel", back_populates="passageiro")
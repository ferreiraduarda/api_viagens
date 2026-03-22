import enum
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum
from app.database import Base
from datetime import datetime

class StatusCorrida(enum.Enum):
    PENDENTE = "pendente"
    EM_ANDAMENTO = "em_andamento"
    CONCLUIDO = "concluido"
    CANCELADO = "cancelado"

class CorridaModel(Base):
    __tablename__ = "corrida"
    id = Column(Integer, primary_key=True, index=True)
    id_passageiro = Column(Integer, ForeignKey("usuario.id"), nullable=False)
    id_motorista = Column(Integer, ForeignKey("motorista.id"), nullable=True)
    id_servico = Column(Integer, ForeignKey("servico.id"), nullable=False)
    id_avaliacao = Column(Integer, ForeignKey("avaliacao.id"), nullable=True)
    datahora_inicio = Column(DateTime, default=datetime.now)
    datahora_fim = Column(DateTime, nullable=True)
    local_partida = Column(String(255), nullable=False)
    local_destino = Column(String(255), nullable=False)
    valor_estimado = Column(Float, nullable=False)
    
    status = Column(Enum(StatusCorrida), default=StatusCorrida.PENDENTE)
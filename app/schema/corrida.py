from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from enum import Enum

class StatusCorrida(str, Enum):
    PENDENTE = "pendente"
    EM_ANDAMENTO = "em_andamento"
    CONCLUIDO = "concluido"
    CANCELADO = "cancelado"

class CorridaSchema(BaseModel):
    id_passageiro: int
    id_servico: int
    local_partida: str
    local_destino: str
    valor_estimado: float

    class Config:
        from_attributes = True

class CorridaUpdateSchema(BaseModel):
    datahora_fim: Optional[datetime] = None
    status: Optional[StatusCorrida] = None
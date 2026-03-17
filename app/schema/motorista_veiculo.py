from datetime import datetime
from pydantic import BaseModel
from typing import Optional

class MotoristaVeiculoSchema(BaseModel):
    motorista_id: int
    veiculo_id: int
    datahora_inicio: datetime
    datahora_fim: datetime

    class Config:
        from_attributes = True

class MotoristaUpdateSchema(BaseModel):
    datahora_inicio: Optional[datetime]
    datahora_fim: Optional[datetime]

    class Config:
        from_attributes = True
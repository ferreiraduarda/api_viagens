from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class AvaliacaoSchema(BaseModel):
    nota_passageiro: Optional[float] = Field(None, ge=0, le=5)
    nota_motorista: Optional[float] = Field(None, ge=0, le=5)
    datahora_limite: datetime

    class Config:
        from_attributes = True

class AvaliacaoUpdateSchema(BaseModel):
    nota_passageiro: Optional[float] = Field(None, ge=0, le=5)
    nota_motorista: Optional[float] = Field(None, ge=0, le=5)
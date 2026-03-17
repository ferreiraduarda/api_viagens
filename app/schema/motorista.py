from pydantic import BaseModel
from typing import Optional

class MotoristaSchema(BaseModel):
    usuario_id: int
    media_avaliacao: float
    cnh: str

    class config:
        from_attributes = True

class MotoristaUpdateSchema(BaseModel):
    media_avaliacao: Optional[float]
    cnh: Optional[str]

    class Config:
        from_attributes = True
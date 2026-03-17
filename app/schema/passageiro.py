from pydantic import BaseModel
from typing import Optional

class PassageiroSchema(BaseModel):
    usuario_id: int
    media_avaliacao: float

    class config:
        from_attributes = True

class PassageiroUpdateSchema(BaseModel):
    media_avaliacao: Optional[float]

    class Config:
        from_attributes = True
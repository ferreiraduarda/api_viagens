from pydantic import BaseModel
from typing import Optional

class CombustivelSchema(BaseModel):
    descricao: str
    fator_carbono: float

    class Config:
        from_attributes = True

class CombustivelUpdateSchema(BaseModel):
    descricao: Optional[str] = None
    fator_carbono: Optional[float] = None

    class Config:
        from_attributes = True
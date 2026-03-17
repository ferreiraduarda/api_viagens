from pydantic import BaseModel
from typing import Optional

class ClasseSchema(BaseModel):
    nome_classe: str
    fator_preco: float

    class Config:
        from_attributes = True

class ClasseUpdateSchema(BaseModel):
    nome_classe: Optional[str]
    fator_preco: Optional[float]

    class Config:
        from_attributes = True
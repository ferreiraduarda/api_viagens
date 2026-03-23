from pydantic import BaseModel
from typing import Optional

class ServicoSchema(BaseModel):
    nome_servico: str
    id_classe: int

    class Config:
        from_attributes = True

class ServicoUpdateSchema(BaseModel):
    nome_servico: Optional[str] = None
    id_classe: Optional[int] = None
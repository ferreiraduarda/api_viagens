from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class PagamentoSchema(BaseModel):
    id_corrida: int
    id_metodo_pagamento: int
    valor: float
    datahora_transacao: Optional[datetime] = None 

    class Config:
        from_attributes = True

class PagamentoUpdateSchema(BaseModel):
    id_metodo_pagamento: Optional[int] = None
    valor: Optional[float] = None
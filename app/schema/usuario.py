from pydantic import BaseModel

class UsuarioSchema(BaseModel):
    nome: str
    cpf: str
    data_nascimento: str
    idade: int
    email: str
    senha: str
    usuario: str

    class Config:
        from_atibutes = True

class UsuarioUpdateSchema(BaseModel):
    nome: str
    cpf: str
    data_nascimento: str
    idade: int
    email: str
    senha: str
    usuario: str

    class Config:
        from_atibutes = True
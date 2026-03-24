from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.usuario import UsuarioModel
from app.schema.usuario import UsuarioSchema

usuario = APIRouter(tags=["Usuários"])

@usuario.post("/criar-usuario")
async def criar_usuario(dados: UsuarioSchema, db: Session = Depends(get_db)): 
# injeção de dependência, antes de rodar vai até o database e traz a conexão com o banco
    novo_usuario = UsuarioModel(**dados.model_dump()) # dicionário
    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)
    return novo_usuario

@usuario.get("/usuarios")
async def listar_usuarios(db: Session = Depends(get_db)):
    return db.query(UsuarioModel).all()

@usuario.put("/usuarios/{id}")
async def atualizar_usuario(id: int, dados: UsuarioSchema, db: Session =
                           Depends(get_db)):
    usuario_api = db.query(UsuarioModel).filter(UsuarioModel.id == id).first()

    if not usuario_api:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    
    for chave, valor in dados.model_dump(exclude_unset=True).items():
        setattr(usuario_api, chave, valor)
    
    db.commit()
    db.refresh(usuario_api)
    return {"mensagem": "Usuário atualizado com sucesso", "usuario":
             usuario_api}

@usuario.delete("/usuarios/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_usuario(id: int, db: Session = Depends(get_db)):
    usuario_api = db.query(UsuarioModel).filter(UsuarioModel.id == id).first()

    if not usuario_api:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Usuário não encontrado"
        )
    
    db.delete(usuario_api)
    db.commit()
    return None

# define como os dados serão armazenados no disco rígido, mysql
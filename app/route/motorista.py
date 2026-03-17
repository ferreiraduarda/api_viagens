from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.motorista import MotoristaModel
from app.schema.motorista import MotoristaSchema, MotoristaUpdateSchema
from app.model.usuario import UsuarioModel

motorista = APIRouter(tags=["Motoristas"])

@motorista.post("/criar-motorista")
async def criar_motorista(dados: MotoristaSchema, db: Session =
                           Depends(get_db)):
    usuario_existe = db.query(UsuarioModel).filter(
        UsuarioModel.id == dados.usuario_id).first()
    
    if not usuario_existe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"""Usuário com ID {dados.usuario_id} não encontrado.
            Não é possível criar o motorista."""
        )
    
    motorista_duplicado = db.query(MotoristaModel).filter(
        MotoristaModel.usuario_id == dados.usuario_id).first()
    if motorista_duplicado:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Este usuário já possui um perfil de motorista ativo."
        )

    novo_motorista = MotoristaModel(**dados.model_dump())
    db.add(novo_motorista)
    db.commit()
    db.refresh(novo_motorista)
    return novo_motorista

@motorista.get("/motoristas")
async def listar_motoristas(db: Session = Depends(get_db)):
    return db.query(MotoristaModel).all()

@motorista.put("/motoristas/{id}")
async def atualizar_motorista(id: int, dados: MotoristaUpdateSchema,
                                db: Session =Depends(get_db)):
    motorista_api = db.query(MotoristaModel).filter(
        MotoristaModel.id == id).first()

    if not motorista_api:
        raise HTTPException(status_code=404, detail="Motorista não encontrado")
    
    for chave, valor in dados.model_dump(exclude_unset=True).items():
        setattr(motorista_api, chave, valor)
    
    db.commit()
    db.refresh(motorista_api)
    return {"mensagem": "Motorista atualizado com sucesso", "motorista":
             motorista_api}

@motorista.delete("/motoristas/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_motorista(id: int, db: Session = Depends(get_db)):
    motorista_api = db.query(MotoristaModel).filter(
        MotoristaModel.id == id).first()
    if not motorista_api:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Motorista não encontrado"
        )
    
    db.delete(motorista_api)
    db.commit()
    return None
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.veiculo import VeiculoModel
from app.model.modelo_veiculo import ModeloVeiculoModel
from app.schema.veiculo import VeiculoSchema, VeiculoUpdateSchema

veiculo = APIRouter(tags=["Veículos"])

@veiculo.post("/criar-veiculos", status_code=status.HTTP_201_CREATED)
async def criar_veiculo(dados: VeiculoSchema, db: Session = Depends(get_db)):
    modelo = db.query(ModeloVeiculoModel).filter(ModeloVeiculoModel.id ==
                                                  dados.id_modelo).first()
    if not modelo:
        raise HTTPException(status_code=404, detail="""Modelo de veículo 
                            não encontrado.""")

    placa_existe = db.query(VeiculoModel).filter(VeiculoModel.placa ==
                                                  dados.placa).first()
    if placa_existe:
        raise HTTPException(status_code=400, detail="""Já existe um veículo 
                            com esta placa.""")

    novo_veiculo = VeiculoModel(**dados.model_dump())
    db.add(novo_veiculo)
    db.commit()
    db.refresh(novo_veiculo)
    return novo_veiculo

@veiculo.get("/veiculos")
async def listar_veiculos(db: Session = Depends(get_db)):
    return db.query(VeiculoModel).all()

@veiculo.put("/veiculos/{id}")
async def atualizar_veiculo(id: int, dados: VeiculoUpdateSchema, db: Session =
                             Depends(get_db)):
    veiculo_db = db.query(VeiculoModel).filter(VeiculoModel.id == id).first()
    
    if not veiculo_db:
        raise HTTPException(status_code=404, detail="Veículo não encontrado.")

    campos_para_atualizar = dados.model_dump(exclude_unset=True)
    for chave, valor in campos_para_atualizar.items():
        setattr(veiculo_db, chave, valor)

    db.commit()
    db.refresh(veiculo_db)
    return {"mensagem": "Veículo atualizado com sucesso", "veiculo": veiculo_db}

@veiculo.delete("/veiculos/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_veiculo(id: int, db: Session = Depends(get_db)):
    veiculo_db = db.query(VeiculoModel).filter(VeiculoModel.id == id).first()
    if not veiculo_db:
        raise HTTPException(status_code=404, detail="Veículo não encontrado.")
    
    db.delete(veiculo_db)
    db.commit()
    return None
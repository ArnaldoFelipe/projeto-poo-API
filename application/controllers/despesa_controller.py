from datetime import date, datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from application.core.database import get_db
from application.schemas.despesa import DespesaCreate
from application.service.despesa_service import DespesaService


router = APIRouter(
    prefix="/despesas",
    tags=["Despesas"],
)

def get_despesa_service(db: Session = Depends(get_db)) -> DespesaService:
    return DespesaService(db_session=db)


class DespesaController:

    @router.post("/criar")
    def criar_despesa(despesa_dados: DespesaCreate, service: DespesaService = Depends(get_despesa_service)):
        return service.criar_nova_despesa(despesa_dados)
    
    @router.get("/todas")
    def buscar_todas_as_despesas(service: DespesaService = Depends(get_despesa_service )):
        return service.buscar_todas_as_despesas()
    
    @router.get("/{id}")
    def buscar_despesa_por_id(id: int, service: DespesaService = Depends(get_despesa_service )):

        despesa = service.buscar_despesa_por_id(id)
        if not despesa:
            raise HTTPException(status_code=404, detail="Despesa não encontrada")
        
        return despesa
    
    
    @router.put("/atualizar/{id}")
    def atualizar_despesa(id: int, despesa_dados: DespesaCreate, service: DespesaService = Depends(get_despesa_service)):

        despesa = service.buscar_despesa_por_id(id)
        if not despesa:
            raise HTTPException(status_code=404, detail="Despesa não encontrada")
        
        despesa = service.atualizar_despesa(id, despesa_dados)

        return despesa

    @router.delete("/deletar/{id}")
    def deletar_despesa(id: int, service: DespesaService = Depends(get_despesa_service)):

        despesa = service.buscar_despesa_por_id(id)
        if not despesa:
            raise HTTPException(status_code=404, detail="Despesa não encontrada")
        
        service.deletar_despesa(id)

        return {"mensagem": "Despesa deletada com sucesso"}
    
    @router.get("/gerarRelatorio/{ano}/{mes}")
    def gerar_relatorio_mensal(ano: int, mes: int, service: DespesaService = Depends(get_despesa_service)):


        ano_atual = datetime.now().year

        if mes < 1 or mes > 12:
            raise HTTPException(status_code=400, detail="Mês inválido. Deve estar entre 1 e 12.")
        elif ano < 1900 or ano > ano_atual:
            raise HTTPException(status_code=400, detail="Ano inválido.")
        else:
            return service.gerar_relatorio_mensal(ano, mes)

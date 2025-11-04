from abc import ABC, abstractmethod
import calendar
from datetime import date
from typing import Optional
from pydantic import BaseModel
from sqlalchemy.orm import Session

from application.db.models import DespesaDB
from application.db.repository import DespesaRepository
from application.schemas.despesa import DespesaCreate

class Despesa(BaseModel, ABC):
    
    valor: float
    categoria: str
    data: date
    descricao: str
    tipo_despesa: str

    @abstractmethod
    def calcular_valor_mensal(self) -> float:
        pass
        
class DespesaFixa(Despesa):

    def calcular_valor_mensal(self) -> float:
        return self.valor
    
class DespesaVariavel(Despesa):

    def calcular_valor_mensal(self) -> float:
        return self.valor
    

class DespesaService:

    def __init__(self, db_session: Session):
        self.db = db_session
        self.repository = DespesaRepository(self.db)


    def criar_nova_despesa(self, despesa_dados: DespesaCreate) -> DespesaDB:
        despesa_para_banco = despesa_dados.model_dump()

        registro_salvo = self.repository.criar_despesa(despesa_para_banco)

        return registro_salvo
    
    def buscar_despesa_por_id(self, id: int) -> Optional[DespesaDB] :
        despesa = self.repository.buscar_por_id(id)

        return despesa
    
    def buscar_todas_as_despesas(self) -> list[DespesaDB]:
        return self.repository.buscar_todas_as_despesas()
        
    
    def atualizar_despesa(self, id: int, despesa_dados: DespesaCreate) -> Optional[DespesaDB]:

        novos_dados = despesa_dados.model_dump(exclude_unset=True)
        
        despesa_atualizada = self.repository.atualizar_despesa(id, novos_dados)

        return despesa_atualizada
    
    def deletar_despesa(self, id: int) -> None:
        despesa = self.repository.buscar_por_id(id)
        if despesa:
            self.repository.deletar_despesa(despesa)

    def gerar_relatorio_mensal(self, ano: int, mes: int) -> dict[str , any]:

        ultimo_dia = calendar.monthrange(ano, mes)[1]
        data_inicio = date(ano, mes, 1)
        data_fim = date(ano, mes, ultimo_dia)

        despesas = self.repository.buscar_despesas_por_periodo(data_inicio, data_fim)

        total_geral = sum(d.valor for d in despesas)

        total_por_categoria = {}

        for despesa in despesas:
            categoria = despesa.categoria or "sem categoria"
            total_por_categoria[categoria] = total_por_categoria.get(categoria, 0) + despesa.valor

        relatorio = {
            "ano": ano,
            "mes": mes,
            "total_geral": round(total_geral, 2),
            "total_por_categoria": total_por_categoria,
            "quantidade_despesas": len(despesas),
        }

        return relatorio
        
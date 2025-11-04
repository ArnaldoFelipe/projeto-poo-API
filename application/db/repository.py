from datetime import date
from typing import List, Optional
from sqlalchemy import Date
from sqlalchemy.orm import Session
from .models import DespesaDB

class DespesaRepository:

    def __init__(self, db: Session):
        self.db = db

    def criar_despesa(self, despesa_dados: dict) -> DespesaDB:

        novo_registro = DespesaDB(**despesa_dados)

        self.db.add(novo_registro)
        self.db.commit()
        self.db.refresh(novo_registro)
        
        return novo_registro

    def buscar_por_id(self, id: int) -> Optional[DespesaDB]:
        return self.db.query(DespesaDB).filter(DespesaDB.id == id).first()
    
    def buscar_todas_as_despesas(self) -> List[DespesaDB]:
        return self.db.query(DespesaDB).all()
    
    def atualizar_despesa(self, id: int, novos_dados: dict) -> Optional[DespesaDB]:

        registro_antigo = self.buscar_por_id(id)

        if registro_antigo is None:
            return None
        
        for chave, valor in novos_dados.items():
            setattr(registro_antigo, chave, valor)

        self.db.commit()
        self.db.refresh(registro_antigo)

        return registro_antigo
    
    def deletar_despesa(self, despesa: Optional[DespesaDB]) -> None:
        if despesa:
            self.db.delete(despesa)
            self.db.commit()

    def buscar_despesas_por_periodo(self, data_inicio: date, data_fim: date) -> List[DespesaDB]:
        return self.db.query(DespesaDB).filter(DespesaDB.data >= data_inicio, DespesaDB.data <= data_fim).all()
from datetime import date
from typing import ClassVar
from pydantic import BaseModel, field_validator

class DespesaCreate(BaseModel):

    valor: float
    categoria: str
    data: date
    descricao: str
    tipo_depesa: str
    

    TIPOS_VALIDOS: ClassVar[list] = ["Fixa", "Variavel"]

    @field_validator('valor')
    @classmethod
    def validar_valor_positivo(cls, valor: float):
        if valor < 0:
            raise ValueError ("O valor da despesa deve ser estritamente positivo.")

        return valor 

    @field_validator('valor')
    @classmethod
    def validar_tipo_despesa(cls, tipo: str):
        tipo_ajustado = tipo.capitalize()
        if tipo_ajustado not in cls.TIPOS_VALIDOS:
            raise ValueError (f"Tipo de despesa inválido. Deve ser um de: {', '.join(cls.TIPOS_VALIDOS)}.")
        
        return tipo_ajustado
        
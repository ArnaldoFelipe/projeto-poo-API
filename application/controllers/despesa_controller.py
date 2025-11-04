from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from application.core.database import get_db
from application.service.despesa_service import DespesaService


router = APIRouter(
    prefix="/despesas",
    tags=["Despesas"],
)

def get_despesa_service(db: Session = Depends(get_db)) -> DespesaService:
    return DespesaService(db_session=db)


class DespesaController:

    ...
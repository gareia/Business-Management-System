from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.cliente_service import(listar_clientes, crear_cliente)

from app.schemas.cliente_response import ClienteResponse
from app.schemas.cliente_request import ClienteRequest

router = APIRouter(prefix="/clientes", tags=["Clientes"])

@router.get("/")
def listar(db: Session=Depends(get_db)):
    return listar_clientes(db)

@router.post("/", response_model=ClienteResponse, status_code=201)
def crear(cliente: ClienteRequest, db: Session=Depends(get_db)):
    return crear_cliente(cliente, db)
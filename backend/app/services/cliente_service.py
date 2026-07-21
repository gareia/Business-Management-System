from sqlalchemy.orm import Session

from app.repositories.cliente_repository import obtener_clientes, guardar_cliente

from app.schemas.cliente_response import ClienteResponse
from app.schemas.cliente_request import ClienteRequest

from app.models.cliente import Cliente

def crear_cliente(request: ClienteRequest, db: Session) -> ClienteResponse:

    cliente = Cliente(
        nombre=request.nombre,
        correo=request.correo,
        telefono=request.telefono,
        estado="ACTIVO"
    )

    cliente = guardar_cliente(cliente, db)
    return ClienteResponse.model_validate(cliente)

def listar_clientes(db: Session):

    clientes = obtener_clientes(db)

    #filtrar activos y ordenar x fecha_Registro

    return [
        ClienteResponse(
            id=cliente.id,
            nombre=cliente.nombre,
            correo=cliente.correo,
            telefono=cliente.telefono,
            estado=cliente.estado
        ) for cliente in clientes
    ]
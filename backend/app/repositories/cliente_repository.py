from sqlalchemy.orm import Session

from app.models.cliente import Cliente

def guardar_cliente(cliente: Cliente, db: Session) -> Cliente:
    db.add(cliente)
    db.commit()
    db.refresh(cliente) #para leer el id
    return cliente

def obtener_clientes(db: Session):
    return db.query(Cliente).all()
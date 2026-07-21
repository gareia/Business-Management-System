from pydantic import BaseModel

class ClienteRequest(BaseModel):

    nombre: str
    correo: str
    telefono: str
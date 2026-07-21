from pydantic import BaseModel, ConfigDict

class ClienteResponse(BaseModel):
    
    id: int
    nombre: str
    correo: str
    telefono: str
    estado: str

    model_config = ConfigDict(
        from_attributes=True
    )
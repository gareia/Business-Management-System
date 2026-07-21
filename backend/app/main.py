from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import clientes
from app.config import FRONTEND_URL

app = FastAPI(title="Clientes API",
              version="1.0.0",
              description="API para la gestión de clientes")
app.add_middleware(
    CORSMiddleware, 
    allow_origins=[FRONTEND_URL],
    allow_credentials=True, 
    allow_methods=["*"],
    allow_headers=["*"]
)
app.include_router(clientes.router)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"mensaje": "Holas, API"}
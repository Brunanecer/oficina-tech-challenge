from fastapi import FastAPI
from app.api.routers import auth, customers, vehicles, services, parts
from app.config import settings

app = FastAPI(
    title="Oficina API",
    description="MVP do sistema de gestão de ordens de serviço - Tech Challenge FIAP",
    version="1.0.0"
)

# Inclui todas as rotas principais
app.include_router(auth.router)
app.include_router(customers.router)
app.include_router(vehicles.router)
app.include_router(services.router)
app.include_router(parts.router)

@app.get("/health")
def health_check():
    """Endpoint de verificação básica da API"""
    return {"status": "ok"}

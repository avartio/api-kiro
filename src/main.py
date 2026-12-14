from fastapi import FastAPI
from src.routers import contas, transferencias

app = FastAPI(
    title="API de Transferência Bancária",
    description="API RESTful para transferência entre contas bancárias",
    version="0.1.0",
)

app.include_router(contas.router, prefix="/contas", tags=["Contas"])
app.include_router(transferencias.router, prefix="/transferencias", tags=["Transferências"])


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "service": "API de Transferência Bancária"}

import pathlib
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from src.routers import contas, transferencias

app = FastAPI(
    title="API de Transferência Bancária",
    description="API RESTful para transferência entre contas bancárias",
    version="0.1.0",
)

app.include_router(contas.router, prefix="/contas", tags=["Contas"])
app.include_router(transferencias.router, prefix="/transferencias", tags=["Transferências"])

_FRONTEND = pathlib.Path(__file__).parent.parent / "frontend"
if _FRONTEND.exists():
    app.mount("/ui", StaticFiles(directory=_FRONTEND, html=True), name="frontend")


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "service": "API de Transferência Bancária"}

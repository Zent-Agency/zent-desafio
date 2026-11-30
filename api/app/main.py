from fastapi import FastAPI

from app import pedidos, vinculaciones

app = FastAPI(title="API de Zent")

app.include_router(vinculaciones.router)
app.include_router(pedidos.router)


@app.get("/health")
def health():
    return {"status": "ok"}

from datetime import datetime

from fastapi import APIRouter, Header, HTTPException
from sqlalchemy import text

from app.db import legacy_engine
from app.vinculaciones import cliente_vinculado

router = APIRouter()

MENSAJE_NO_VINCULADO = (
    "Esta sesión no está vinculada a ningún cliente. "
    "Pedile al usuario su código de vinculación."
)

ESTADOS = {
    "P": "Pendiente",
    "E": "Entregado",
    "X": "Cancelado",
}


def traducir_estado(codigo: str) -> str:
    return ESTADOS[codigo]


def normalizar_nro(nro: str) -> str:
    return nro.strip().zfill(10)


def parsear_fecha(fecha: str) -> str:
    return datetime.strptime(fecha, "%d/%m/%Y").date().isoformat()


def buscar_pedido(nro: str):
    with legacy_engine.connect() as conn:
        return conn.execute(
            text(
                """
                SELECT PED_NRO AS nro, PED_FEC AS fecha, PED_EST AS estado
                FROM PEDCAB
                WHERE PED_NRO = :nro
                """
            ),
            {"nro": nro},
        ).first()


@router.get("/pedidos/{nro}")
def get_pedido(nro: str, x_session_id: str = Header(...)):
    cliente = cliente_vinculado(x_session_id)
    if cliente is None:
        raise HTTPException(status_code=403, detail=MENSAJE_NO_VINCULADO)

    pedido = buscar_pedido(normalizar_nro(nro))
    if pedido is None:
        raise HTTPException(status_code=404, detail="Pedido no encontrado.")

    return {
        "nro": pedido.nro.lstrip("0"),
        "fecha": parsear_fecha(pedido.fecha),
        "estado": traducir_estado(pedido.estado),
    }

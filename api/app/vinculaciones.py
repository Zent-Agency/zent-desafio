import hashlib
import secrets

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from sqlalchemy import text

from app.db import legacy_engine, zent_engine

router = APIRouter()


class VinculacionRequest(BaseModel):
    codigo: str


def sha256(valor: str) -> str:
    return hashlib.sha256(valor.encode()).hexdigest()


def cliente_vinculado(session_id: str) -> str | None:
    with zent_engine.connect() as conn:
        return conn.execute(
            text("SELECT cli_cod FROM vinculaciones WHERE session_hash = :session_hash"),
            {"session_hash": sha256(session_id)},
        ).scalar()


def nombre_cliente(cli_cod: str) -> str | None:
    with legacy_engine.connect() as conn:
        return conn.execute(
            text("SELECT CLI_NOM FROM CLIENTES WHERE CLI_COD = :cli_cod"),
            {"cli_cod": cli_cod},
        ).scalar()


@router.post("/vinculaciones")
def vincular(body: VinculacionRequest):
    session_id = secrets.token_urlsafe(32)

    with zent_engine.begin() as conn:
        cli_cod = conn.execute(
            text("SELECT cli_cod FROM codigos_vinculacion WHERE codigo_hash = :hash"),
            {"hash": sha256(body.codigo.strip().upper())},
        ).scalar()

        if cli_cod is None:
            raise HTTPException(status_code=404, detail="Código de vinculación inválido.")

        conn.execute(
            text(
                """
                INSERT INTO vinculaciones (session_hash, cli_cod)
                VALUES (:session_hash, :cli_cod)
                """
            ),
            {"session_hash": sha256(session_id), "cli_cod": cli_cod},
        )

    return {"cliente": nombre_cliente(cli_cod), "session_id": session_id}

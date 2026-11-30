from typing import Annotated, Literal

from fastapi import Depends, FastAPI, status
from pydantic import BaseModel, Field

from app.config import settings
from app.modelo import Modelo

api_app = FastAPI(title="Dramelly Pets API", version="0.1.0")


class VentaIn(BaseModel):
    id_cliente: int | None = None
    metodo_pago: Literal["Efectivo", "Tarjeta", "Transferencia", "Pago Movil"] = "Efectivo"
    total: float = Field(..., ge=0)


class VentaOut(BaseModel):
    id_venta: int
    id_cliente: int | None
    metodo_pago: str
    total: float


def get_modelo() -> Modelo:
    return Modelo(sqlite_path=settings.sqlite_test_db)


ModeloDep = Annotated[Modelo, Depends(get_modelo)]


@api_app.get("/")
def root() -> dict[str, str]:
    return {"proyecto": "Dramelly Pets", "status": "ok"}


@api_app.get("/ventas", response_model=list[VentaOut])
def listar_ventas(db: ModeloDep) -> list[VentaOut]:
    registros = db.consultar_todos("ventas")
    return [
        VentaOut(
            id_venta=int(r["id_venta"]),
            id_cliente=int(r["id_cliente"]) if r["id_cliente"] is not None else None,
            metodo_pago=str(r["metodo_pago"]),
            total=float(r["total"]),
        )
        for r in registros
    ]


@api_app.post("/ventas", response_model=VentaOut, status_code=status.HTTP_201_CREATED)
def crear_venta(venta: VentaIn, db: ModeloDep) -> VentaOut:
    creada = db.registrar_venta_simple(venta.id_cliente, venta.metodo_pago, venta.total)
    return VentaOut(
        id_venta=int(creada["id_venta"]),
        id_cliente=creada["id_cliente"],
        metodo_pago=str(creada["metodo_pago"]),
        total=float(creada["total"]),
    )

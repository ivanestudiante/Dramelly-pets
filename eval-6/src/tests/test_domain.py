from pathlib import Path

import pytest

from app.modelo import Modelo


def test_calculo_venta_con_multiples_productos(db_temporal: Path) -> None:
    db = Modelo(sqlite_path=db_temporal)
    p1 = db.insertar_producto("7501", "Perrarina 15kg", None, "Alimento", 25.0, 35.0, 50, None)
    p2 = db.insertar_producto("7502", "Pelota Goma", None, "Juguetes", 2.0, 4.5, 100, None)

    id_venta, total = db.registrar_venta(
        None,
        "Efectivo",
        [
            {"id_producto": p1, "cantidad": 1, "precio_unitario": 35.0},
            {"id_producto": p2, "cantidad": 2, "precio_unitario": 4.5},
        ],
    )
    assert id_venta == 1
    assert total == 44.0


@pytest.mark.parametrize("precio_invalido", [0.0, -10.0, -0.5])
def test_producto_precio_invalido_rechazado(db_temporal: Path, precio_invalido: float) -> None:
    db = Modelo(sqlite_path=db_temporal)
    with pytest.raises(ValueError, match="mayor a 0"):
        db.insertar_producto("7503", "Arena Gatos", None, "Higiene", 4.0, precio_invalido, 20, None)


def test_producto_stock_negativo_rechazado(db_temporal: Path) -> None:
    db = Modelo(sqlite_path=db_temporal)
    with pytest.raises(ValueError, match="negativo"):
        db.insertar_producto("7504", "Champú", None, "Higiene", 3.5, 6.0, -5, None)

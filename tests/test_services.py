from pathlib import Path

from app.modelo import Modelo


def test_crud_clientes_completo(db_temporal: Path) -> None:
    db = Modelo(sqlite_path=db_temporal)
    id_c = db.insertar_cliente("Juan", "Pérez", "0414-1002030", "juan@gmail.com", "Caracas")
    assert id_c == 1

    db.actualizar_cliente(id_c, "Juan Carlos", "Pérez", "0414-1002030", "juan@gmail.com", "Chacao")
    cliente = db.consultar_por_id("clientes", "id_cliente", id_c)
    assert cliente is not None
    assert cliente["nombre"] == "Juan Carlos"

    assert db.eliminar_registro("clientes", "id_cliente", id_c) is True
    assert db.consultar_por_id("clientes", "id_cliente", id_c) is None


def test_venta_descuenta_stock_y_guarda_detalle(db_temporal: Path) -> None:
    db = Modelo(sqlite_path=db_temporal)
    id_p = db.insertar_producto("7501", "Perrarina", None, "Alimento", 25.0, 35.0, 10, None)
    id_v, _ = db.registrar_venta(
        None, "Tarjeta", [{"id_producto": id_p, "cantidad": 3, "precio_unitario": 35.0}]
    )

    prod = db.consultar_por_id("productos", "id_producto", id_p)
    assert prod is not None
    assert prod["stock"] == 7

    detalles = db.consultar_detalle_venta(id_v)
    assert len(detalles) == 1
    assert detalles[0]["cantidad"] == 3

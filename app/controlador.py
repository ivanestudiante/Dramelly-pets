from typing import Any

import pymysql

from app.modelo import Modelo
from app.vista import Tui


def gestionar_clientes(db: Modelo) -> None:
    opciones = (
        "1. Registrar cliente",
        "2. Consultar clientes",
        "3. Actualizar cliente",
        "4. Eliminar cliente",
        "q. Volver",
    )
    while True:
        opcion = Tui("CLIENTES", opciones).mostrar_menu()
        try:
            if opcion == "q":
                break
            elif opcion == "1":
                datos = Tui.form_cliente()
                if not datos[0] or not datos[1]:
                    Tui.pausa("Error: Nombre y apellido son obligatorios.")
                    continue
                db.insertar_cliente(*datos)
                Tui.pausa("Cliente registrado correctamente.")
            elif opcion == "2":
                Tui.mostrar_tabla("Registros de Clientes", db.consultar_todos("clientes"))
                Tui.pausa()
            elif opcion == "3":
                Tui.mostrar_tabla("Clientes", db.consultar_todos("clientes"))
                id_c = Tui.pedir_id("actualizar", "cliente")
                actual = db.consultar_por_id("clientes", "id_cliente", id_c)
                if not actual:
                    Tui.pausa("Cliente no encontrado.")
                    continue
                datos = Tui.form_cliente(actual)
                db.actualizar_cliente(id_c, *datos)
                Tui.pausa("Cliente actualizado correctamente.")
            elif opcion == "4":
                Tui.mostrar_tabla("Clientes", db.consultar_todos("clientes"))
                id_c = Tui.pedir_id("eliminar", "cliente")
                if not db.consultar_por_id("clientes", "id_cliente", id_c):
                    Tui.pausa("Cliente no encontrado.")
                    continue
                if Tui.confirmar_eliminacion("el cliente", id_c):
                    db.eliminar_registro("clientes", "id_cliente", id_c)
                    Tui.pausa("Cliente eliminado correctamente.")
            else:
                Tui.pausa("Opción inválida.")
        except ValueError:
            Tui.pausa("Error: Ingresa un número válido.")
        except pymysql.MySQLError as e:
            Tui.pausa(f"Error de base de datos: {e}")


def gestionar_productos(db: Modelo) -> None:
    opciones = (
        "1. Registrar producto",
        "2. Consultar productos",
        "3. Actualizar producto",
        "4. Eliminar producto",
        "q. Volver",
    )
    while True:
        opcion = Tui("PRODUCTOS", opciones).mostrar_menu()
        try:
            if opcion == "q":
                break
            elif opcion == "1":
                datos = Tui.form_producto()
                if not datos[1]:
                    Tui.pausa("Error: El nombre del producto es obligatorio.")
                    continue
                db.insertar_producto(*datos)
                Tui.pausa("Producto registrado correctamente.")
            elif opcion == "2":
                Tui.mostrar_tabla("Registros de Productos", db.consultar_todos("productos"))
                Tui.pausa()
            elif opcion == "3":
                Tui.mostrar_tabla("Productos", db.consultar_todos("productos"))
                id_p = Tui.pedir_id("actualizar", "producto")
                actual = db.consultar_por_id("productos", "id_producto", id_p)
                if not actual:
                    Tui.pausa("Producto no encontrado.")
                    continue
                datos = Tui.form_producto(actual)
                db.actualizar_producto(id_p, *datos)
                Tui.pausa("Producto actualizado correctamente.")
            elif opcion == "4":
                Tui.mostrar_tabla("Productos", db.consultar_todos("productos"))
                id_p = Tui.pedir_id("eliminar", "producto")
                if not db.consultar_por_id("productos", "id_producto", id_p):
                    Tui.pausa("Producto no encontrado.")
                    continue
                if Tui.confirmar_eliminacion("el producto", id_p):
                    db.eliminar_registro("productos", "id_producto", id_p)
                    Tui.pausa("Producto eliminado correctamente.")
            else:
                Tui.pausa("Opción inválida.")
        except ValueError:
            Tui.pausa("Error: Verifica que precios, stock e IDs sean numéricos.")
        except pymysql.MySQLError as e:
            Tui.pausa(f"Error de base de datos: {e}")


def gestionar_proveedores(db: Modelo) -> None:
    opciones = (
        "1. Registrar proveedor",
        "2. Consultar proveedores",
        "3. Actualizar proveedor",
        "4. Eliminar proveedor",
        "q. Volver",
    )
    while True:
        opcion = Tui("PROVEEDORES", opciones).mostrar_menu()
        try:
            if opcion == "q":
                break
            elif opcion == "1":
                datos = Tui.form_proveedor()
                if not datos[0]:
                    Tui.pausa("Error: El nombre de la empresa es obligatorio.")
                    continue
                db.insertar_proveedor(*datos)
                Tui.pausa("Proveedor registrado correctamente.")
            elif opcion == "2":
                Tui.mostrar_tabla("Registros de Proveedores", db.consultar_todos("proveedores"))
                Tui.pausa()
            elif opcion == "3":
                Tui.mostrar_tabla("Proveedores", db.consultar_todos("proveedores"))
                id_pr = Tui.pedir_id("actualizar", "proveedor")
                actual = db.consultar_por_id("proveedores", "id_proveedor", id_pr)
                if not actual:
                    Tui.pausa("Proveedor no encontrado.")
                    continue
                datos = Tui.form_proveedor(actual)
                db.actualizar_proveedor(id_pr, *datos)
                Tui.pausa("Proveedor actualizado correctamente.")
            elif opcion == "4":
                Tui.mostrar_tabla("Proveedores", db.consultar_todos("proveedores"))
                id_pr = Tui.pedir_id("eliminar", "proveedor")
                if not db.consultar_por_id("proveedores", "id_proveedor", id_pr):
                    Tui.pausa("Proveedor no encontrado.")
                    continue
                if Tui.confirmar_eliminacion("el proveedor", id_pr):
                    db.eliminar_registro("proveedores", "id_proveedor", id_pr)
                    Tui.pausa("Proveedor eliminado correctamente.")
            else:
                Tui.pausa("Opción inválida.")
        except ValueError:
            Tui.pausa("Error: Ingresa un número válido.")
        except pymysql.MySQLError as e:
            Tui.pausa(f"Error de base de datos: {e}")


def gestionar_ventas(db: Modelo) -> None:
    opciones = (
        "1. Registrar nueva venta",
        "2. Consultar ventas (y ver detalle)",
        "3. Actualizar venta (cliente / método pago)",
        "4. Eliminar venta",
        "q. Volver",
    )
    while True:
        opcion = Tui("VENTAS", opciones).mostrar_menu()
        try:
            if opcion == "q":
                break
            elif opcion == "1":
                Tui.mostrar_tabla("Clientes disponibles", db.consultar_todos("clientes"))
                id_cliente, metodo_pago = Tui.form_venta_cabecera()
                items: list[dict[str, Any]] = []
                while True:
                    Tui.mostrar_tabla("Productos disponibles", db.consultar_todos("productos"))
                    id_prod, cantidad = Tui.pedir_item_venta()
                    prod = db.consultar_por_id("productos", "id_producto", id_prod)
                    if not prod:
                        print("Producto no encontrado.")
                    elif cantidad <= 0 or cantidad > int(prod["stock"]):
                        print(f"Cantidad inválida. Stock disponible: {prod['stock']}")
                    else:
                        items.append(
                            {
                                "id_producto": id_prod,
                                "cantidad": cantidad,
                                "precio_unitario": float(prod["precio_venta"]),
                            }
                        )
                        print(f"Agregado: {prod['nombre']} x{cantidad}")

                    if not Tui.preguntar_otro_producto():
                        break

                if not items:
                    Tui.pausa("Venta cancelada: no se agregaron productos.")
                    continue

                id_venta, total = db.registrar_venta(id_cliente, metodo_pago, items)
                Tui.pausa(f"Venta #{id_venta} registrada con éxito. Total: ${total:.2f}")

            elif opcion == "2":
                Tui.mostrar_tabla("Registros de Ventas", db.consultar_todos("ventas"))
                ver_det = input(
                    "\n¿Deseas ver los productos de una venta? Ingresa ID (o ENTER para salir): "
                ).strip()
                if ver_det:
                    detalles = db.consultar_detalle_venta(int(ver_det))
                    Tui.mostrar_tabla(f"Detalle de Venta #{ver_det}", detalles)
                    Tui.pausa()

            elif opcion == "3":
                Tui.mostrar_tabla("Ventas", db.consultar_todos("ventas"))
                id_v = Tui.pedir_id("actualizar", "venta")
                actual = db.consultar_por_id("ventas", "id_venta", id_v)
                if not actual:
                    Tui.pausa("Venta no encontrada.")
                    continue
                id_cliente, metodo_pago = Tui.form_venta_cabecera(actual)
                db.actualizar_venta(id_v, id_cliente, metodo_pago)
                Tui.pausa("Venta actualizada correctamente.")

            elif opcion == "4":
                Tui.mostrar_tabla("Ventas", db.consultar_todos("ventas"))
                id_v = Tui.pedir_id("eliminar", "venta")
                if not db.consultar_por_id("ventas", "id_venta", id_v):
                    Tui.pausa("Venta no encontrada.")
                    continue
                if Tui.confirmar_eliminacion("la venta", id_v):
                    db.eliminar_registro("ventas", "id_venta", id_v)
                    Tui.pausa("Venta y su detalle eliminados correctamente.")
            else:
                Tui.pausa("Opción inválida.")
        except ValueError:
            Tui.pausa("Error: Ingresa valores numéricos válidos.")
        except pymysql.MySQLError as e:
            Tui.pausa(f"Error de base de datos: {e}")


def app() -> None:
    db = Modelo()
    while True:
        menu = (
            "1. Clientes",
            "2. Productos",
            "3. Proveedores",
            "4. Ventas",
            "q. Salir",
        )
        opcion = Tui("DRAMELLY", menu).mostrar_menu()

        if opcion == "q":
            print("\n¡Hasta luego!")
            break
        elif opcion == "1":
            gestionar_clientes(db)
        elif opcion == "2":
            gestionar_productos(db)
        elif opcion == "3":
            gestionar_proveedores(db)
        elif opcion == "4":
            gestionar_ventas(db)
        else:
            Tui.pausa("Opción inválida.")

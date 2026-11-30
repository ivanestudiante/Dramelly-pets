import os
from collections.abc import Sequence
from typing import Any

from tabulate import tabulate


class Tui:
    def __init__(self, titulo: str, menu: Sequence[str]) -> None:
        self.titulo = titulo
        self.menu = menu

    def limpiar_pantalla(self) -> None:
        os.system("clear")

    def mostrar_menu(self) -> str:
        self.limpiar_pantalla()
        print(f"=== {self.titulo} ===\n")
        for item in self.menu:
            print(item)
        print("")
        return input("Escribe una opción: ").strip()

    @staticmethod
    def mostrar_tabla(titulo: str, datos: list[dict[str, Any]]) -> None:
        print(f"\n--- {titulo.upper()} ---")
        if not datos:
            print("No hay registros disponibles.")
        else:
            print(tabulate(datos, headers="keys", tablefmt="psql", maxcolwidths=25))

    @staticmethod
    def pedir_id(accion: str, entidad: str) -> int:
        valor = input(f"\nIngresa el ID de {entidad} a {accion}: ").strip()
        return int(valor)

    @staticmethod
    def confirmar_eliminacion(entidad: str, id_reg: int) -> bool:
        resp = input(f"¿Seguro que deseas eliminar {entidad} con ID {id_reg}? (s/n): ").strip()
        return resp.lower() == "s"

    @staticmethod
    def _input_opcional(etiqueta: str, valor_actual: Any = None) -> str:
        if valor_actual is not None:
            entrada = input(f"{etiqueta} [{valor_actual}]: ").strip()
            return entrada if entrada != "" else str(valor_actual)
        return input(f"{etiqueta}: ").strip()

    @classmethod
    def form_cliente(
        cls, actual: dict[str, Any] | None = None
    ) -> tuple[str, str, str | None, str | None, str | None]:
        print("\n--- DATOS DEL CLIENTE ---" + (" (Enter para mantener actual)" if actual else ""))
        nombre = cls._input_opcional("Nombre", actual["nombre"] if actual else None)
        apellido = cls._input_opcional("Apellido", actual["apellido"] if actual else None)
        telefono = cls._input_opcional("Teléfono", actual["telefono"] if actual else None)
        email = cls._input_opcional("Email", actual["email"] if actual else None)
        direccion = cls._input_opcional("Dirección", actual["direccion"] if actual else None)
        return nombre, apellido, telefono or None, email or None, direccion or None

    @classmethod
    def form_proveedor(
        cls, actual: dict[str, Any] | None = None
    ) -> tuple[str, str | None, str | None, str | None, str | None]:
        print("\n--- DATOS DEL PROVEEDOR ---" + (" (Enter para mantener actual)" if actual else ""))
        empresa = cls._input_opcional(
            "Nombre de empresa", actual["nombre_empresa"] if actual else None
        )
        contacto = cls._input_opcional(
            "Nombre de contacto", actual["contacto_nombre"] if actual else None
        )
        telefono = cls._input_opcional("Teléfono", actual["telefono"] if actual else None)
        email = cls._input_opcional("Email", actual["email"] if actual else None)
        direccion = cls._input_opcional("Dirección", actual["direccion"] if actual else None)
        return empresa, contacto or None, telefono or None, email or None, direccion or None

    @classmethod
    def form_producto(
        cls, actual: dict[str, Any] | None = None
    ) -> tuple[str | None, str, str | None, str, float, float, int, int | None]:
        categorias = ("Alimento", "Juguetes", "Accesorios", "Higiene", "Medicamentos", "Otros")
        print("\n--- DATOS DEL PRODUCTO ---" + (" (Enter para mantener actual)" if actual else ""))
        codigo = cls._input_opcional("Código de barra", actual["codigo_barra"] if actual else None)
        nombre = cls._input_opcional("Nombre", actual["nombre"] if actual else None)
        descripcion = cls._input_opcional("Descripción", actual["descripcion"] if actual else None)
        print(f"Categorías válidas: {', '.join(categorias)}")
        categoria = cls._input_opcional("Categoría", actual["categoria"] if actual else "Otros")
        p_compra = float(
            cls._input_opcional("Precio compra", actual["precio_compra"] if actual else None)
        )
        p_venta = float(
            cls._input_opcional("Precio venta", actual["precio_venta"] if actual else None)
        )
        stock = int(cls._input_opcional("Stock", actual["stock"] if actual else 0))
        id_prov_str = cls._input_opcional(
            "ID Proveedor (vacío si no aplica)", actual["id_proveedor"] if actual else ""
        )
        id_prov = int(id_prov_str) if id_prov_str.strip() != "" else None
        return (
            codigo or None,
            nombre,
            descripcion or None,
            categoria,
            p_compra,
            p_venta,
            stock,
            id_prov,
        )

    @classmethod
    def form_venta_cabecera(cls, actual: dict[str, Any] | None = None) -> tuple[int | None, str]:
        metodos = ("Efectivo", "Tarjeta", "Transferencia", "Pago Movil")
        print("\n--- DATOS DE LA VENTA ---" + (" (Enter para mantener actual)" if actual else ""))
        id_cli_str = cls._input_opcional(
            "ID Cliente (vacío para cliente general)", actual["id_cliente"] if actual else ""
        )
        id_cliente = int(id_cli_str) if id_cli_str.strip() != "" else None
        print(f"Métodos válidos: {', '.join(metodos)}")
        metodo = cls._input_opcional(
            "Método de pago", actual["metodo_pago"] if actual else "Efectivo"
        )
        return id_cliente, metodo

    @staticmethod
    def pedir_item_venta() -> tuple[int, int]:
        id_prod = int(input("\nID del Producto a agregar: ").strip())
        cantidad = int(input("Cantidad: ").strip())
        return id_prod, cantidad

    @staticmethod
    def preguntar_otro_producto() -> bool:
        return input("¿Agregar otro producto a esta venta? (s/n): ").strip().lower() == "s"

    @staticmethod
    def pausa(mensaje: str = "") -> None:
        if mensaje:
            print(f"\n{mensaje}")
        input("\nPresiona ENTER para continuar...")

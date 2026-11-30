import sqlite3
from pathlib import Path
from typing import Any

import pymysql
import pymysql.cursors

from app.config import settings


class Modelo:
    def __init__(self, sqlite_path: str | Path | None = None) -> None:
        self.host = settings.db_host
        self.user = settings.db_user
        self.password = settings.db_password
        self.database = settings.db_name
        self.sqlite_path = sqlite_path
        if self.sqlite_path is not None:
            self._init_sqlite()

    def _init_sqlite(self) -> None:
        with sqlite3.connect(str(self.sqlite_path)) as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS clientes (
                    id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    apellido TEXT NOT NULL,
                    telefono TEXT,
                    email TEXT UNIQUE,
                    direccion TEXT
                );
                CREATE TABLE IF NOT EXISTS productos (
                    id_producto INTEGER PRIMARY KEY AUTOINCREMENT,
                    codigo_barra TEXT UNIQUE,
                    nombre TEXT NOT NULL,
                    descripcion TEXT,
                    categoria TEXT DEFAULT 'Otros',
                    precio_compra REAL NOT NULL,
                    precio_venta REAL NOT NULL CHECK (precio_venta > 0),
                    stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0),
                    id_proveedor INTEGER
                );
                CREATE TABLE IF NOT EXISTS proveedores (
                    id_proveedor INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre_empresa TEXT NOT NULL,
                    contacto_nombre TEXT,
                    telefono TEXT,
                    email TEXT UNIQUE,
                    direccion TEXT
                );
                CREATE TABLE IF NOT EXISTS ventas (
                    id_venta INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_cliente INTEGER,
                    metodo_pago TEXT NOT NULL,
                    total REAL NOT NULL DEFAULT 0.0 CHECK (total >= 0)
                );
                CREATE TABLE IF NOT EXISTS detalle_ventas (
                    id_detalle INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_venta INTEGER NOT NULL,
                    id_producto INTEGER NOT NULL,
                    cantidad INTEGER NOT NULL CHECK (cantidad > 0),
                    precio_unitario REAL NOT NULL
                );
                """
            )
            conn.commit()

    def conectar(self) -> Any:
        if self.sqlite_path is not None:
            conn = sqlite3.connect(str(self.sqlite_path))
            conn.row_factory = sqlite3.Row
            return conn
        return pymysql.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database,
            charset="utf8mb4",
            cursorclass=pymysql.cursors.DictCursor,
        )

    def _ph(self) -> str:
        return "?" if self.sqlite_path is not None else "%s"

    # --- OPERACIONES GENERALES ---
    def consultar_todos(self, tabla: str) -> list[dict[str, Any]]:
        conn = self.conectar()
        try:
            cur = conn.cursor()
            cur.execute(f"SELECT * FROM {tabla}")
            rows = cur.fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()

    def consultar_por_id(self, tabla: str, columna_id: str, valor_id: int) -> dict[str, Any] | None:
        conn = self.conectar()
        try:
            cur = conn.cursor()
            cur.execute(f"SELECT * FROM {tabla} WHERE {columna_id} = {self._ph()}", (valor_id,))
            row = cur.fetchone()
            return dict(row) if row else None
        finally:
            conn.close()

    def eliminar_registro(self, tabla: str, columna_id: str, valor_id: int) -> bool:
        conn = self.conectar()
        try:
            cur = conn.cursor()
            cur.execute(f"DELETE FROM {tabla} WHERE {columna_id} = {self._ph()}", (valor_id,))
            conn.commit()
            return bool(cur.rowcount and cur.rowcount > 0)
        finally:
            conn.close()

    # --- CRUD CLIENTES ---
    def insertar_cliente(
        self,
        nombre: str,
        apellido: str,
        telefono: str | None = None,
        email: str | None = None,
        direccion: str | None = None,
    ) -> int:
        sql = """
            INSERT INTO clientes (nombre, apellido, telefono, email, direccion)
            VALUES (%s, %s, %s, %s, %s)
        """
        if self.sqlite_path:
            sql = sql.replace("%s", "?")

        with self.conectar() as conn:
            cur = conn.cursor()
            try:
                cur.execute(sql, (nombre, apellido, telefono, email, direccion))
                conn.commit()
                return int(cur.lastrowid or 0)
            finally:
                cur.close()

    def actualizar_cliente(
        self,
        id_cliente: int,
        nombre: str,
        apellido: str,
        telefono: str | None,
        email: str | None,
        direccion: str | None,
    ) -> None:
        p = self._ph()
        conn = self.conectar()
        try:
            cur = conn.cursor()
            sql = f"""UPDATE clientes
                      SET nombre={p}, apellido={p}, telefono={p}, email={p}, direccion={p}
                      WHERE id_cliente={p}"""
            cur.execute(sql, (nombre, apellido, telefono, email, direccion, id_cliente))
            conn.commit()
        finally:
            conn.close()

    # --- CRUD PROVEEDORES ---
    def insertar_proveedor(
        self,
        nombre_empresa: str,
        contacto_nombre: str | None,
        telefono: str | None,
        email: str | None,
        direccion: str | None,
    ) -> int:
        p = self._ph()
        conn = self.conectar()
        try:
            cur = conn.cursor()
            sql = f"""INSERT INTO proveedores
                      (nombre_empresa, contacto_nombre, telefono, email, direccion)
                      VALUES ({p}, {p}, {p}, {p}, {p})"""
            cur.execute(sql, (nombre_empresa, contacto_nombre, telefono, email, direccion))
            conn.commit()
            return int(cur.lastrowid or 0)
        finally:
            conn.close()

    def actualizar_proveedor(
        self,
        id_proveedor: int,
        nombre_empresa: str,
        contacto_nombre: str | None,
        telefono: str | None,
        email: str | None,
        direccion: str | None,
    ) -> None:
        p = self._ph()
        conn = self.conectar()
        try:
            cur = conn.cursor()
            sql = f"""UPDATE proveedores
                      SET nombre_empresa={p}, contacto_nombre={p},
                          telefono={p}, email={p}, direccion={p}
                      WHERE id_proveedor={p}"""
            cur.execute(
                sql, (nombre_empresa, contacto_nombre, telefono, email, direccion, id_proveedor)
            )
            conn.commit()
        finally:
            conn.close()

    # --- CRUD PRODUCTOS ---
    def insertar_producto(
        self,
        codigo_barra: str | None,
        nombre: str,
        descripcion: str | None,
        categoria: str,
        precio_compra: float,
        precio_venta: float,
        stock: int,
        id_proveedor: int | None,
    ) -> int:
        if precio_venta <= 0:
            raise ValueError("El precio de venta debe ser mayor a 0")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo")
        p = self._ph()
        conn = self.conectar()
        try:
            cur = conn.cursor()
            sql = f"""INSERT INTO productos
                      (codigo_barra, nombre, descripcion, categoria,
                       precio_compra, precio_venta, stock, id_proveedor)
                      VALUES ({p}, {p}, {p}, {p}, {p}, {p}, {p}, {p})"""
            cur.execute(
                sql,
                (
                    codigo_barra,
                    nombre,
                    descripcion,
                    categoria,
                    precio_compra,
                    precio_venta,
                    stock,
                    id_proveedor,
                ),
            )
            conn.commit()
            return int(cur.lastrowid or 0)
        finally:
            conn.close()

    def actualizar_producto(
        self,
        id_producto: int,
        codigo_barra: str | None,
        nombre: str,
        descripcion: str | None,
        categoria: str,
        precio_compra: float,
        precio_venta: float,
        stock: int,
        id_proveedor: int | None,
    ) -> None:
        p = self._ph()
        conn = self.conectar()
        try:
            cur = conn.cursor()
            sql = f"""UPDATE productos
                      SET codigo_barra={p}, nombre={p}, descripcion={p}, categoria={p},
                          precio_compra={p}, precio_venta={p}, stock={p}, id_proveedor={p}
                      WHERE id_producto={p}"""
            cur.execute(
                sql,
                (
                    codigo_barra,
                    nombre,
                    descripcion,
                    categoria,
                    precio_compra,
                    precio_venta,
                    stock,
                    id_proveedor,
                    id_producto,
                ),
            )
            conn.commit()
        finally:
            conn.close()

    # --- CRUD VENTAS ---
    def registrar_venta(
        self, id_cliente: int | None, metodo_pago: str, items: list[dict[str, Any]]
    ) -> tuple[int, float]:
        p = self._ph()
        conn = self.conectar()
        try:
            cur = conn.cursor()
            total = round(sum(int(i["cantidad"]) * float(i["precio_unitario"]) for i in items), 2)
            cur.execute(
                f"INSERT INTO ventas (id_cliente, metodo_pago, total) VALUES ({p}, {p}, {p})",
                (id_cliente, metodo_pago, total),
            )
            id_venta = int(cur.lastrowid or 0)

            for item in items:
                cur.execute(
                    f"""INSERT INTO detalle_ventas
                        (id_venta, id_producto, cantidad, precio_unitario)
                        VALUES ({p}, {p}, {p}, {p})""",
                    (id_venta, item["id_producto"], item["cantidad"], item["precio_unitario"]),
                )
                cur.execute(
                    f"UPDATE productos SET stock = stock - {p} WHERE id_producto = {p}",
                    (item["cantidad"], item["id_producto"]),
                )
            conn.commit()
            return id_venta, total
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def registrar_venta_simple(
        self, id_cliente: int | None, metodo_pago: str, total: float
    ) -> dict[str, Any]:
        if total < 0:
            raise ValueError("El total no puede ser negativo")
        p = self._ph()
        conn = self.conectar()
        try:
            cur = conn.cursor()
            cur.execute(
                f"INSERT INTO ventas (id_cliente, metodo_pago, total) VALUES ({p}, {p}, {p})",
                (id_cliente, metodo_pago, total),
            )
            conn.commit()
            id_venta = int(cur.lastrowid or 0)
            return {
                "id_venta": id_venta,
                "id_cliente": id_cliente,
                "metodo_pago": metodo_pago,
                "total": total,
            }
        finally:
            conn.close()

    def consultar_detalle_venta(self, id_venta: int) -> list[dict[str, Any]]:
        p = self._ph()
        conn = self.conectar()
        try:
            cur = conn.cursor()
            sql = f"""SELECT dv.id_detalle, p.nombre AS producto, dv.cantidad, dv.precio_unitario
                      FROM detalle_ventas dv
                      JOIN productos p ON dv.id_producto = p.id_producto
                      WHERE dv.id_venta = {p}"""
            cur.execute(sql, (id_venta,))
            return [dict(r) for r in cur.fetchall()]
        finally:
            conn.close()

    def actualizar_venta(self, id_venta: int, id_cliente: int | None, metodo_pago: str) -> None:
        p = self._ph()
        conn = self.conectar()
        try:
            cur = conn.cursor()
            cur.execute(
                f"UPDATE ventas SET id_cliente={p}, metodo_pago={p} WHERE id_venta={p}",
                (id_cliente, metodo_pago, id_venta),
            )
            conn.commit()
        finally:
            conn.close()

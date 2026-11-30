from typing import Annotated

import typer
import uvicorn

from app.config import settings
from app.controlador import app as iniciar_tui
from app.modelo import Modelo

app = typer.Typer(help="CLI de administración de Dramelly Pets.")


@app.command()
def version() -> None:
    """Muestra la versión del proyecto Dramelly Pets."""
    typer.echo("dramelly-pets v0.1.0")


@app.command()
def tui() -> None:
    """Inicia la interfaz de terminal interactiva (MVC)."""
    iniciar_tui()


@app.command()
def api(
    host: Annotated[str, typer.Option(help="Host del servidor API")] = "127.0.0.1",
    port: Annotated[int, typer.Option(help="Puerto del servidor API")] = 8000,
) -> None:
    """Levanta el servidor REST con FastAPI y Uvicorn."""
    uvicorn.run("app.api:api_app", host=host, port=port, reload=False)


@app.command()
def seed(
    db_path: Annotated[
        str, typer.Option(help="Base de datos SQLite para datos de prueba")
    ] = settings.sqlite_test_db,
) -> None:
    """Inserta 3 ventas iniciales de prueba de Dramelly Pets."""
    modelo = Modelo(sqlite_path=db_path)
    modelo.registrar_venta_simple(1, "Efectivo", 39.50)
    modelo.registrar_venta_simple(2, "Tarjeta", 28.00)
    modelo.registrar_venta_simple(3, "Transferencia", 9.50)
    typer.echo(f"3 ventas de prueba insertadas en {db_path}.")

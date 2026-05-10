import typer
from pathlib import Path

from organizer import organize_directory
from utils import print_header, print_error, print_success

# Instancia de la aplicación Typer
app = typer.Typer(help="DataOrganizer: Herramienta CLI para organizar archivos masivamente.")

@app.command()
def organize(
    directorio: str = typer.Argument(
        ..., 
        help="La ruta (absoluta o relativa) de la carpeta que quieres organizar."
    ),
    yes: bool = typer.Option(
        False, 
        "--yes", "-y", 
        help="Omitir la confirmación antes de iniciar la organización."
    )
):
    """
    Escanea un DIRECTORIO y mueve todos los archivos sueltos a subcarpetas categorizadas según su extensión.
    """
    print_header()
    
    ruta = Path(directorio).resolve()
    
    # Confirmación de seguridad
    if not yes:
        confirmacion = typer.confirm(f"¿Estás seguro de que quieres clasificar y mover TODOS los archivos dentro de '{ruta}'?")
        if not confirmacion:
            print_error("Operación cancelada por el usuario.")
            raise typer.Abort()

    # Ejecutar la lógica de organización
    try:
        exito = organize_directory(str(ruta))
        if not exito:
            raise typer.Exit(code=1)
    except Exception as e:
        print_error(f"Ocurrió un error crítico inesperado: {str(e)}")
        raise typer.Exit(code=1)

@app.command()
def version():
    """Muestra la versión actual de DataOrganizer."""
    print_success("DataOrganizer CLI v1.0.0")

if __name__ == "__main__":
    app()

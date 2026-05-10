from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn, TimeRemainingColumn

# Instancia global de la consola para imprimir con colores
console = Console()

def print_header():
    console.print("\n[bold blue]🚀 DataOrganizer CLI[/bold blue] [dim]by NexLogix[/dim]", justify="center")
    console.print("[dim]Herramienta para clasificar archivos masivamente[/dim]\n", justify="center")

def print_success(message: str):
    console.print(f"[bold green]✔ ÉXITO:[/bold green] {message}")

def print_error(message: str):
    console.print(f"[bold red]✖ ERROR:[/bold red] {message}")

def print_warning(message: str):
    console.print(f"[bold yellow]⚠ ADVERTENCIA:[/bold yellow] {message}")

def get_progress_bar():
    """Configura y retorna una barra de progreso visualmente atractiva"""
    return Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(bar_width=40),
        TaskProgressColumn(),
        TimeRemainingColumn(),
        console=console
    )

def print_summary_table(stats: dict):
    """Muestra una tabla con el resumen de los archivos movidos"""
    table = Table(title="Resumen de Organización", show_header=True, header_style="bold magenta")
    table.add_column("Categoría", style="cyan")
    table.add_column("Archivos Movidos", justify="right", style="green")

    total = 0
    for category, count in stats.items():
        if count > 0:
            table.add_row(category, str(count))
            total += count
            
    table.add_row("[bold]Total[/bold]", f"[bold]{total}[/bold]", style="bold")
    
    console.print("\n")
    console.print(table)

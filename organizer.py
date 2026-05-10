from pathlib import Path
from collections import defaultdict
import shutil
import time

from utils import print_warning, print_error, print_success, get_progress_bar, print_summary_table

# Mapeo por defecto de extensiones a categorías
CATEGORIAS = {
    "Imágenes": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documentos": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".csv", ".md"],
    "Comprimidos": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Video": [".mp4", ".avi", ".mkv", ".mov", ".wmv"],
    "Scripts": [".py", ".js", ".html", ".css", ".sh", ".bat", ".json", ".xml"],
    "Ejecutables": [".exe", ".msi", ".apk", ".dmg"]
}

def get_categoria(extension: str) -> str:
    """Busca a qué categoría pertenece una extensión. Retorna 'Otros' si no la encuentra."""
    ext_lower = extension.lower()
    for cat, exts in CATEGORIAS.items():
        if ext_lower in exts:
            return cat
    return "Otros"

def organize_directory(directory_path: str) -> bool:
    """
    Escanea y mueve los archivos a sus carpetas correspondientes usando pathlib.
    Retorna True si fue exitoso, False si ocurrió un error.
    """
    base_dir = Path(directory_path)
    
    if not base_dir.exists():
        print_error(f"El directorio '{base_dir}' no existe.")
        return False
        
    if not base_dir.is_dir():
        print_error(f"La ruta '{base_dir}' no es un directorio válido.")
        return False
        
    # Obtener solo archivos (ignoramos carpetas para no dañar estructuras existentes) en el nivel raíz
    archivos = [f for f in base_dir.iterdir() if f.is_file()]
    
    if not archivos:
        print_warning(f"No se encontraron archivos sueltos para organizar en '{base_dir}'.")
        return True

    # Diccionario para guardar estadísticas (cuántos archivos se movieron por categoría)
    stats = defaultdict(int)

    # Iniciar la barra de progreso de Rich
    with get_progress_bar() as progress:
        task = progress.add_task("[cyan]Clasificando y moviendo archivos...", total=len(archivos))
        
        for archivo in archivos:
            extension = archivo.suffix
            categoria = get_categoria(extension)
            
            # Crear la carpeta de destino si no existe
            carpeta_destino = base_dir / categoria
            carpeta_destino.mkdir(exist_ok=True)
            
            # Ruta final del archivo
            destino_archivo = carpeta_destino / archivo.name
            
            # Evitar sobrescribir si ya existe un archivo con el mismo nombre en la carpeta
            if destino_archivo.exists():
                timestamp = int(time.time())
                nuevo_nombre = f"{archivo.stem}_{timestamp}{archivo.suffix}"
                destino_archivo = carpeta_destino / nuevo_nombre
                
            # Mover archivo de forma segura
            try:
                shutil.move(str(archivo), str(destino_archivo))
                stats[categoria] += 1
            except Exception as e:
                print_error(f"No se pudo mover '{archivo.name}': {e}")
                
            # Avanzar la barra de progreso
            progress.advance(task)
            
            # Breve pausa para efecto visual (útil para carpetas con pocos archivos)
            time.sleep(0.05)

    print_success("¡Organización completada con éxito!")
    print_summary_table(stats)
    return True

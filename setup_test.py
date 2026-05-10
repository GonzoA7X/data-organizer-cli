from pathlib import Path

# Crear carpeta de prueba
test_dir = Path("test_folder")
test_dir.mkdir(exist_ok=True)

# Crear archivos de prueba vacíos
archivos = [
    "vacaciones.jpg", "logo.png",
    "reporte.pdf", "tareas.docx",
    "backup.zip",
    "script_backup.py", "estilos.css",
    "cancion.mp3",
    "video.mp4",
    "archivo_raro.xyz"
]

for archivo in archivos:
    (test_dir / archivo).touch()
    
print(f"Se crearon {len(archivos)} archivos de prueba en 'test_folder'.")

# DataOrganizer CLI 🚀

DataOrganizer es una herramienta de interfaz de línea de comandos (CLI) que desarrollé en Python para solucionar un problema personal: mi carpeta de descargas siempre era un completo caos. 

Decidí construir esta herramienta para automatizar la clasificación masiva de archivos sueltos, agrupándolos en subcarpetas lógicas (Imágenes, Documentos, Audio, Scripts, etc.) según sus extensiones, todo con una experiencia visual atractiva en la terminal.

## Tecnologías Utilizadas

Para este proyecto decidí salir de la zona de confort de las librerías estándar y utilizar herramientas modernas de la industria:

- **Typer**: Para la construcción y enrutamiento de los comandos CLI. Elegí Typer sobre `argparse` por su integración nativa con *Type Hints* de Python, lo que hace el código mucho más robusto.
- **Rich**: Para renderizar la interfaz en la consola. Implementé barras de progreso dinámicas, mensajes a color y tablas de resumen estadístico para mejorar la Experiencia de Usuario (UX) en la terminal.
- **Pathlib**: Utilizado para la manipulación y navegación de rutas de archivos de forma orientada a objetos (reemplazando el anticuado `os.path`).

## Instalación

1. Clona el repositorio:
   ```bash
   git clone <TU_URL_DE_GITHUB>
   cd data_organizer
   ```

2. Se recomienda crear un entorno virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   ```

3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso de la Herramienta

Para organizar una carpeta, simplemente ejecuta el comando principal pasando la ruta del directorio como argumento:

```bash
python main.py organize C:\Ruta\A\Tu\Carpeta
```

La herramienta te pedirá una confirmación de seguridad antes de mover los archivos. Si deseas automatizar el script (por ejemplo, en un *Cron Job* o *Task Scheduler*), puedes usar la bandera `--yes` o `-y` para omitir la confirmación:

```bash
python main.py organize C:\Ruta\A\Tu\Carpeta -y
```

## Retos Técnicos Superados

**Manejo de Colisiones de Archivos**
Uno de los problemas más interesantes al que me enfrenté fue: *¿Qué pasa si en el directorio origen hay un archivo llamado `reporte.pdf` y en la carpeta destino ya existe otro archivo viejo con exactamente el mismo nombre?*

Si utilizaba `shutil.move()` a ciegas, el archivo viejo sería sobrescrito y habría pérdida de datos. Para solucionarlo, implementé una validación previa usando `pathlib.Path.exists()`. Si el archivo destino ya existe, mi algoritmo inyecta un *timestamp de Unix* (obtenido con `time.time()`) en el nombre del archivo original justo antes de la extensión. Esto garantiza un nombre de archivo 100% único y evita la sobreescritura, preservando la información del usuario en todo momento.

## Licencia
Este proyecto está bajo la Licencia MIT. Siéntete libre de usarlo o mejorarlo.

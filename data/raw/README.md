# `data/raw`

Carpeta de datos crudos, sin procesar. Aquí se guardan:

- `datosv1.xlsx`: fuente original exportada desde el sistema operativo.
- `datosv1.csv`: conversión del Excel a CSV en UTF-8 con BOM, generada por el notebook.

Contienen información personal identificable (NIT, direcciones, placas), por lo que **los archivos no se versionan**. Para reproducir el experimento, coloca `datosv1.xlsx` en esta carpeta y ejecuta el notebook desde `notebooks/`.

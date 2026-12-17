# `data/processed`

Carpeta de datos procesados. Aquí se guardan los datasets resultantes de la etapa de ingeniería de variables:

- `datos_preparados.csv`: dataset modelado con 40 columnas (variables derivadas, objetivo `target` y grupo `PLANILLA`), usado como entrada de la fase de modelado.
- `remesas_promesa_vencida_marcadas_cumplidas.csv`: apoyo al análisis de promesas vencidas y su cumplimiento.

Tampoco se versionan por derivar de información sensible. Se generan al ejecutar la fase de preparación de `notebooks/modelo_clasificacion.ipynb`.

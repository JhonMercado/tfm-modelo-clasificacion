# `data/raw`

Carpeta de datos crudos, sin procesar. Aquí se guardan:

- `datosv1.xlsx`: fuente original exportada desde el sistema operativo.
- `datosv1.csv`: conversión del Excel a CSV en UTF-8 con BOM, generada por el notebook.

Contienen información personal identificable (NIT, direcciones, placas), por lo que **los archivos no se versionan**. Para reproducir el experimento, coloca `datosv1.xlsx` en esta carpeta y ejecuta el notebook desde `notebooks/`.

### Campos de `datosv1.xlsx`

El archivo tiene 27 columnas. Algunos nombres llegan con espacios iniciales o finales y se normalizan en la fase de EDA.

| Campo | Descripción |
|---|---|
| `PLANILLA` | Identificador de la planilla de despacho; agrupa varias remesas. |
| `FECHA` | Fecha de generación de la planilla. |
| `HORA` | Hora de generación de la planilla. |
| `PLACA` | Placa del vehículo asignado a la ruta. |
| `CONDUCTOR` | Nombre del conductor responsable. |
| `CAJAS PLANILLA` | Número de cajas declaradas en la planilla. |
| `KILOS PLANILLA` | Peso total declarado en la planilla. |
| `ORIGEN` | Ciudad o sede desde la que sale la remesa. |
| `DESTINO` | Ciudad de destino de la entrega. |
| `DESTINATARIO` | Entidad o persona que recibe la remesa. |
| `DIRECCION` | Dirección física de entrega. |
| `UNIDADES` | Unidades o paquetes que componen la remesa. |
| `KILO NETO` | Peso neto de la remesa. |
| `VALOR` | Valor declarado de la remesa. |
| `DIVISION` | División comercial a la que pertenece la operación. |
| `NIT` | Número de identificación tributaria. |
| `CLIENTE` | Cliente al que se factura la operación. |
| `REMESA O RED` | Identificador de la remesa o de la red comercial. |
| `COD` | Código interno de la remesa o del destino. |
| `ZONA` | Zona de entrega dentro de la operación. |
| `TIPO VEHICULO` | Tipo de vehículo utilizado en la ruta. |
| `PROMESA DE ENTREGA` | Fecha límite prometida para la entrega. |
| `FECHA CITA` | Fecha de la cita acordada con el destinatario. |
| `TIENE CITA` | Indicador de si la remesa tiene cita programada. |
| `Cajas Carga Seca` | Cantidad de cajas de carga seca. |
| `Cajas carga Fria` | Cantidad de cajas de carga fría. |
| `INDICA_CUMPLIMIENTO` | Variable objetivo (`SI`/`NO`); en el modelado se convierte en `target` (`1`/`0`). |

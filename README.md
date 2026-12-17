# Modelo de clasificación de incumplimiento de entregas — TFM

Proyecto de Trabajo de Fin de Máster (Master en Inteligencia Artificial) que predice el **incumplimiento de entregas** en la operación de última milla en Barranquilla. El ciclo de desarrollo sigue la metodología **CRISP-DM** y termina con un modelo **LightGBM** serializado, explicado con **SHAP** y preparado para integrarse en el flujo agéntico determinista del proyecto [Sara](https://github.com/JhonMercado/Sara).

- **Clase objetivo:** `target` = `0` → incumplido (`NO`); `target` = `1` → cumplido (`SI`).
- **Clase de interés para el negocio:** incumplido (`0`), por ello precisión, recall y F1 se calculan con `pos_label=0`.
- **Datos:** 223.863 remesas, 21.311 planillas, distribución 169.171 cumplidas / 54.692 incumplidas (~76 % / 24 %).

## Estructura del repositorio

```
.
├── notebooks/
│   ├── modelo_clasificacion.ipynb        # Ciclo completo: EDA → modelado → SHAP → inferencia
│   ├── correlacion_variables_objetivo.png
│   ├── distribucion_variable_objetivo.png
│   └── matriz_correlacion.png
├── models/lightgbm_final/
│   ├── variables_modelo.json             # Variables numéricas, categóricas y objetivo
│   ├── metricas_test_lightgbm.json       # Métricas finales en prueba
│   └── plantilla_inferencia.csv          # Cabecera con las 38 columnas de entrada
├── data/                                 # No versionado: contiene datos sensibles
│   ├── raw/datosv1.xlsx
│   ├── raw/datosv1.csv
│   └── processed/datos_preparados.csv
└── requirements.txt
```

Los casos reales de validación (`casos_validacion_inferencia.csv` y `resultados_validacion_inferencia.csv`) y los artefactos (`pipeline_lightgbm_final.pkl`, `frequency_maps.pkl`, `feature_names_shap.pkl`) se conservan **solo en local**; están excluidos por `.gitignore` para proteger los datos sensibles y evitar la copia del modelo. Para inferencia se usa `plantilla_inferencia.csv`, que define únicamente la estructura de entrada.

## Datos

La fuente original es `data/raw/datosv1.xlsx` (27 columnas: planilla, fecha, conductor, origen, destino, unidades, peso, valor, cliente, zona, promesa de entrega, fecha de cita, indicador de cumplimiento, etc.), convertida a CSV en UTF-8 con BOM.

El directorio `data/` está excluido mediante `.gitignore` porque los datos contienen información personal identificable (NIT, direcciones, placas). Para reproducir el experimento, coloca el archivo `datosv1.xlsx` en `data/raw/`.

## Metodología

1. **EDA:** estructura, nulos, distribuciones, outliers, correlaciones, balance de clases y análisis de valores extremos de `VALOR` y carga fría.
2. **Ingeniería de variables:** corrección de inconsistencias en `CAJAS PLANILLA`, `VALOR_LOG`, flags de valor bajo/extremo, indicadores de carga fría/mixta, variables temporales (mes, día, hora, franja), días hasta la promesa final, promesa vencida, intentos previos por remesa, ratios peso/valor y remesas por planilla. Resultado: `data/processed/datos_preparados.csv` (40 columnas).
3. **Partición:** `GroupShuffleSplit` agrupado por `PLANILLA` en **70 % entrenamiento / 15 % validación / 15 % prueba**, con `random_state=42`. Se verifica que no haya planillas compartidas entre conjuntos.
4. **Codificación:** *Frequency Encoding* para `DESTINATARIO` y `DIVISION` (mapas calculados **solo con entrenamiento**); *One-Hot Encoding* para las seis categóricas restantes. Los modelos de árbol reciben numéricas sin escalar; la regresión logística, con `StandardScaler`.
5. **Comparación de modelos:** Regresión Logística (baseline), XGBoost (búsqueda estándar y regularizada) y LightGBM (128 combinaciones). Se usan pesos de clase balanceados y se selecciona por un *score* que premia el F1 de validación y penaliza la brecha train–validación.
6. **Explicabilidad:** SHAP global (importancia y *beeswarm*) y local (*waterfall*) para casos de incumplimiento.
7. **Serialización e inferencia:** el pipeline completo se guarda con `joblib` y se valida cargándolo desde disco sobre 100 casos del conjunto de prueba.

## Resultados

Métricas finales en el conjunto de prueba (`models/lightgbm_final/metricas_test_lightgbm.json`):

| Métrica | Valor |
|---|---:|
| Accuracy | 0,9192 |
| Precision (incumplido) | 0,9052 |
| Recall (incumplido) | 0,7630 |
| F1 (incumplido) | 0,8281 |
| ROC-AUC | 0,9285 |
| PR-AUC | 0,8976 |

En validación, LightGBM (F1 0,8368) supera a XGBoost regularizado (0,8355) y a la Regresión Logística (0,7851).

## Integración con el TFM: flujo agéntico `Sara`

Los artefactos generados en este proyecto —pipeline LightGBM, mapas de codificación y definición de variables— son consumidos por el repositorio [Sara](https://github.com/JhonMercado/Sara), segunda parte de la implementación práctica del Trabajo de Fin de Máster presentado en UNIR.

Sara implementa un flujo agéntico determinista con cuatro pasos: predicción del riesgo de incumplimiento con el modelo aquí entrenado; explicación local de cada predicción mediante SHAP; conversión de esas explicaciones a lenguaje natural operativo con el modelo Gemini; y envío de un correo de alerta cuando el riesgo supera el umbral definido. Ambos repositorios conforman la parte práctica del TFM.

## Uso

El proyecto se ejecuta de forma secuencial desde `notebooks/modelo_clasificacion.ipynb`; las rutas son relativas a esa carpeta (`../data`, `../models`).

```bash
pip install -r requirements.txt
jupyter notebook notebooks/modelo_clasificacion.ipynb
```

Para inferir sin reentrenar, las celdas finales cargan desde local `pipeline_lightgbm_final.pkl` y `frequency_maps.pkl` (no versionados), ordenan las columnas según `variables_modelo.json` y generan predicciones, probabilidad de incumplimiento y explicaciones SHAP locales.

## Reproducibilidad y limitaciones

- Semillas fijas (`random_state=42`) en la partición y en los modelos.
- Las probabilidades se obtienen de un modelo entrenado con pesos de clase, por lo que **no están calibradas**; si se usan como probabilidad de negocio conviene calibrarlas o ajustar el umbral de decisión.
- Algunas variables derivadas (intentos previos, remesas por planilla) se calculan sobre el dataset completo antes de la partición; en producción deben poder computarse sin información futura.
- Los datos crudos y los artefactos no se publican para proteger la información sensible de la operación.

## Autoría

© 2026 Jhon Mercado. Proyecto académico de TFM. Todos los derechos reservados; se prohíbe la copia, modificación o uso comercial sin autorización escrita del autor.

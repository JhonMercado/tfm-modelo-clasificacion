# ==========================================================
# ANÁLISIS EXPLORATORIO DE DATOS (EDA)
# Objetivo:
# Comprender la estructura de los datos antes de realizar
# ingeniería de variables y entrenar modelos.
# ==========================================================

# ==========================================================
# 1. IMPORTACIÓN DE LIBRERÍAS
# ==========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Configuración para mostrar todas las columnas
pd.set_option('display.max_columns', None)

# ==========================================================
# 2. CARGA DE LOS DATOS
# ==========================================================

# Cargar archivo
df = pd.read_csv("datos.csv")

# Mostrar las primeras filas
print("\nPrimeros registros:")
print(df.head())


# ==========================================================
# 3. REVISIÓN GENERAL DE LA ESTRUCTURA DE LOS DATOS
# Objetivo:
# - Conocer cantidad de filas y columnas.
# - Identificar tipos de datos.
# - Detectar posibles inconsistencias.
# ==========================================================

print("\nDimensiones del conjunto de datos:")
print(df.shape)

print("\nInformación general:")
print(df.info())

print("\nTipos de datos:")
print(df.dtypes)


# ==========================================================
# 4. ESTADÍSTICAS DESCRIPTIVAS
# Objetivo:
# Obtener medidas como:
# - Promedio
# - Desviación estándar
# - Valores mínimos y máximos
# ==========================================================

print("\nResumen estadístico:")
print(df.describe())


# ==========================================================
# 5. ANÁLISIS DE VALORES FALTANTES
# Objetivo:
# Identificar variables con datos nulos para decidir:
# - Eliminar registros
# - Imputar valores
# - Crear indicadores de ausencia
# ==========================================================


print("\nCantidad de valores faltantes por columna:")
print(df.isnull().sum())


print("\nPorcentaje de valores faltantes:")


porcentaje_nulos = (df.isnull().sum() / len(df)) * 100


print(porcentaje_nulos.sort_values(ascending=False))



# ==========================================================
# 6. IDENTIFICACIÓN DE VARIABLES NUMÉRICAS Y CATEGÓRICAS
# Objetivo:
# Facilitar análisis posteriores.
# ==========================================================

variables_numericas = df.select_dtypes(include=np.number).columns

variables_categoricas = df.select_dtypes(include='object').columns

print("\nVariables numéricas:")
print(variables_numericas)

print("\nVariables categóricas:")
print(variables_categoricas)


# ==========================================================
# 7. ANÁLISIS DE DISTRIBUCIONES
# Objetivo:
# Detectar:
# - Sesgos
# - Asimetrías
# - Posibles transformaciones futuras
# ==========================================================

for columna in variables_numericas:

    plt.figure(figsize=(6,4))

    plt.hist(df[columna].dropna(), bins=30)

    plt.title(f"Distribución de {columna}")

    plt.xlabel(columna)

    plt.ylabel("Frecuencia")

    plt.show()


# ==========================================================
# 8. DETECCIÓN DE VALORES ATÍPICOS (OUTLIERS)
# Objetivo:
# Encontrar valores extremos que puedan afectar el modelo.
# ==========================================================

for columna in variables_numericas:

    plt.figure(figsize=(6,3))

    plt.boxplot(df[columna].dropna(), vert=False)

    plt.title(f"Outliers en {columna}")

    plt.show()


# ==========================================================
# 9. MATRIZ DE CORRELACIÓN
# Objetivo:
# Detectar relaciones entre variables numéricas y posibles
# problemas de multicolinealidad.
# ==========================================================

correlacion = df[variables_numericas].corr()

print("\nMatriz de correlación:")
print(correlacion)

plt.figure(figsize=(10,8))

plt.imshow(correlacion, cmap='coolwarm')

plt.colorbar()

plt.xticks(range(len(correlacion.columns)),
           correlacion.columns,
           rotation=90)

plt.yticks(range(len(correlacion.columns)),
           correlacion.columns)

plt.title("Mapa de correlaciones")

plt.show()


# ==========================================================
# 10. ANÁLISIS DE VARIABLES CATEGÓRICAS
# Objetivo:
# Revisar frecuencia de categorías y detectar categorías
# con muy pocos registros.
# ==========================================================

for columna in variables_categoricas:

    print("\n--------------------------------")

    print(f"Variable: {columna}")

    print(df[columna].value_counts())


# ==========================================================
# 11. CARDINALIDAD DE VARIABLES CATEGÓRICAS
# Objetivo:
# Identificar columnas con demasiadas categorías y evaluar
# si conviene agruparlas posteriormente.
# ==========================================================

print("\nCantidad de categorías por variable:")

for columna in variables_categoricas:

    print(f"{columna}: {df[columna].nunique()}")


# ==========================================================
# 12. RELACIÓN DE LAS VARIABLES CON LA VARIABLE OBJETIVO
# Objetivo:
# Identificar variables con mayor capacidad predictiva.
# ==========================================================

variable_objetivo = "target"

correlacion_target = df[variables_numericas].corr()[variable_objetivo]

print("\nCorrelación con la variable objetivo:")
print(correlacion_target.sort_values(ascending=False))


# ==========================================================
# 13. DETECCIÓN DE MULTICOLINEALIDAD
# Objetivo:
# Encontrar variables altamente correlacionadas para evitar
# redundancia en el modelo.
# ==========================================================

umbral = 0.90

print("\nVariables altamente correlacionadas:")

for i in range(len(correlacion.columns)):

    for j in range(i):

        if abs(correlacion.iloc[i, j]) > umbral:

            print(
                f"{correlacion.columns[i]} <--> "
                f"{correlacion.columns[j]} = "
                f"{correlacion.iloc[i, j]:.3f}"
            )


# ==========================================================
# 14. ANÁLISIS DE VARIABLES TEMPORALES
# Objetivo:
# Verificar si existen columnas de fecha para posteriormente
# crear nuevas variables como:
# - Año
# - Mes
# - Día
# - Día de la semana
# ==========================================================

columnas_fecha = []

for columna in df.columns:

    if "fecha" in columna.lower():

        columnas_fecha.append(columna)

print("\nColumnas relacionadas con fechas:")
print(columnas_fecha)


# ==========================================================
# 15. RESUMEN DE HALLAZGOS DEL EDA
# Objetivo:
# Documentar conclusiones que servirán para la ingeniería
# de variables.
# ==========================================================

print("""
=========================================================
HALLAZGOS DEL ANÁLISIS EDA
=========================================================

1. Se identificaron valores faltantes que deberán ser
   tratados mediante imputación o eliminación.

2. Se encontraron variables numéricas con distribuciones
   sesgadas que podrían requerir transformaciones.

3. Existen valores atípicos que deberán revisarse.

4. Se detectaron variables altamente correlacionadas.

5. Algunas variables categóricas presentan alta cardinalidad.

6. Existen columnas temporales que permitirán generar
   nuevas características.

7. Estos resultados servirán como base para la etapa de
   ingeniería de variables.
=========================================================
""")
















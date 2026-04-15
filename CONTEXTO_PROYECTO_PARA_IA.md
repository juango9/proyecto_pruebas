# Contexto del proyecto para consultar a un agente de IA

## 1. Objetivo de este documento
Este archivo resume el estado actual del repositorio para que un agente de IA entienda rapido:
- que hace el proyecto,
- como esta organizado,
- que flujo de procesamiento existe ahora,
- y que puntos tecnicos conviene tener en cuenta antes de responder una pregunta.

## 2. Resumen rapido del proyecto
Proyecto de aprendizaje con PySpark para limpiar y analizar datos de calidad de agua de la Albufera.

Tecnologia principal:
- Python + PySpark

Entrada principal de datos:
- archivo Excel en `data/calidad.xlsx`

Salida intermedia actual:
- CSV generado en `data/calidad.csv`

## 3. Estructura actual de carpetas y archivos

```text
Datos_albufera/
|-- .gitignore
|-- CONTEXTO_PROYECTO_PARA_IA.md
|-- GUIA_FUNCIONES_PYSPARK.md
|-- README.md
|-- data/
|   |-- calidad.csv
|   |-- calidad.xlsx
|   |-- datos_pablo.xlsx
|   |-- info_indices.xlsx
|-- notebooks/
|   |-- .gitkeep
|   `-- prueba.ipynb
`-- src/
    |-- .gitkeep
    |-- config/
    |   `-- limpieza_config.py
    |-- funciones/
    |   `-- limpieza.py
    `-- pipeline/
        `-- Limpiador.py
```

## 4. Rol de cada modulo clave

### `src/config/limpieza_config.py`
Define la configuracion de limpieza:
- `COLUMNAS_CON_CEROS`: columnas donde se eliminan filas con valor 0 (manteniendo nulos).
- `MINIMOS_POR_COLUMNA`: valores minimos instrumentales a normalizar (se sustituyen por valor/3).
- `DICCIONARIO_RANGOS`: limites y etiquetas para categorizar calidad por variable.

### `src/funciones/limpieza.py`
Contiene la clase `limpiador` con metodos de transformacion sobre DataFrames Spark:
- `eliminar_ceros(columnas)`
- `norm_minimos(col, minimo=None)` o por diccionario
- `categorizar_personalizado(configuracion)`

Nota tecnica actual:
- `categorizar_personalizado` devuelve `self` (objeto limpiador), mientras que los otros metodos devuelven DataFrame. Esto puede afectar el tipo final esperado en pipeline.

### `src/pipeline/Limpiador.py`
Script principal del flujo:
1. Inicializa Spark y entorno Java/Python.
2. Convierte `calidad.xlsx` a `calidad.csv`.
3. Carga CSV con Spark.
4. Elimina la ultima columna (muy nula).
5. Filtra observaciones con `id` que empieza por `F` (lago Albufera).
6. Aplica limpieza de ceros, normalizacion de minimos y categorizacion en rangos.

## 5. Notebooks

### `notebooks/prueba.ipynb`
Notebook de pruebas/ejecucion manual.

## 6. Entorno y ejecucion (estado actual)
- Hay un entorno virtual Python (`.venv`).
- El proyecto usa JDK local en `.local-jdk` cuando no hay `JAVA_HOME` global.
- El pipeline ajusta `PYSPARK_PYTHON` y `PYSPARK_DRIVER_PYTHON` al interprete activo.

## 7. Datos disponibles ahora
En `data/` existen actualmente:
- `calidad.xlsx`
- `calidad.csv`
- `datos_pablo.xlsx`
- `info_indices.xlsx`

## 8. Como usar este contexto con otro agente de IA
Puedes pegar este bloque como prompt base:

```text
Te paso el contexto de mi repo (estructura + flujo actual). Quiero que respondas sin inventar archivos ni funciones que no existan.
Si propones cambios, indica exactamente en que archivo y por que.
Prioriza soluciones compatibles con PySpark y con la estructura actual del proyecto.
```

Despues de pegar este archivo, anade tu pregunta concreta.

## 9. Estado actual en una frase
Ahora mismo el proyecto tiene un pipeline funcional de limpieza en PySpark con configuracion separada por archivo, datos en `data/` y un notebook de prueba para ejecucion manual.

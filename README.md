# Proyecto Albufera

## Descripción

Este es un proyecto de aprendizaje para practicar el uso de Apache Spark con la librería de Python PySpark. El objetivo es trabajar con datos de la Albufera para entender cómo procesar, transformar y analizar información de forma distribuida.

## ¿Qué es Apache Spark?

Apache Spark es un motor de procesamiento distribuido pensado para trabajar con grandes volúmenes de datos de manera rápida y eficiente.

Características principales:

- Procesamiento en memoria para mejorar el rendimiento.
- Escalable, desde una máquina local hasta clústeres grandes.
- Soporta distintos tipos de tareas: procesamiento por lotes, SQL, streaming, machine learning y análisis de grafos.
- Compatible con múltiples lenguajes, como Python, Scala, Java y R.

## Conceptos básicos de Apache Spark (nivel conceptual)

Estos son los conceptos más importantes para empezar a entender Spark:

- Computación distribuida: Spark divide el trabajo en partes pequeñas y las reparte entre varios nodos para procesar datos en paralelo.
- Driver y ejecutores: el driver coordina el trabajo y los ejecutores ejecutan las tareas sobre los datos.
- Clúster: conjunto de máquinas que colaboran para procesar grandes volúmenes de datos.
- Particiones: Spark divide los datos en bloques llamados particiones; más particiones bien gestionadas suelen mejorar el paralelismo.
- Transformaciones y acciones: las transformaciones preparan el plan de procesamiento y las acciones lanzan la ejecución real.
- Evaluación perezosa (lazy evaluation): Spark no ejecuta inmediatamente cada transformación, sino que construye un plan y lo optimiza antes de correrlo.
- DAG (grafo acíclico dirigido): representación interna del flujo de operaciones que Spark usa para optimizar la ejecución.
- Tolerancia a fallos: si una parte del procesamiento falla, Spark puede recomputar datos a partir del historial de operaciones.
- Cache y persistencia: permite guardar datos intermedios en memoria o disco para acelerar pasos repetidos.
- Shuffle: intercambio de datos entre nodos durante operaciones como joins o groupBy; suele ser la parte más costosa si no se optimiza.

## ¿Qué es PySpark?

PySpark es la API de Apache Spark para Python. Permite usar toda la potencia de Spark con una sintaxis más accesible para quienes trabajan en el ecosistema Python.

Con PySpark puedes:

- Cargar y transformar datos con DataFrames.
- Ejecutar consultas SQL sobre datos distribuidos.
- Procesar grandes conjuntos de datos de forma paralela.
- Integrar flujos de análisis y preparación de datos en proyectos de ciencia de datos.

## Objetivo de este repositorio

Aplicar conceptos de Spark y PySpark sobre datos reales para reforzar conocimientos de ingeniería y análisis de datos en un entorno práctico.

## Funciones que se pueden realizar con PySpark

Algunas funciones y tareas comunes que puedes realizar con PySpark son:

- Lectura de datos desde formatos como CSV, JSON, Parquet y tablas externas.
- Limpieza de datos: eliminar nulos, convertir tipos y normalizar columnas.
- Transformaciones con DataFrames: `select`, `filter`, `withColumn`, `drop`, `join` y `groupBy`.
- Agregaciones y métricas: sumas, medias, conteos y estadísticas por grupos.
- Consultas SQL sobre datos distribuidos usando vistas temporales.
- Procesamiento distribuido para trabajar con grandes volúmenes de datos.
- Entrenamiento de modelos de machine learning con `pyspark.ml`.
- Procesamiento en streaming con `Structured Streaming` para datos en tiempo real.
- Escritura de resultados en distintos formatos para su posterior análisis o consumo.

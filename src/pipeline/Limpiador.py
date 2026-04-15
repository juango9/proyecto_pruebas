import os
import sys
from pathlib import Path
import shutil
from pyspark.sql import SparkSession, functions as F
import pandas as pd
import logging

# Garantiza imports desde src aunque el script se ejecute fuera de la raiz.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.funciones.limpieza import limpiador as Limpiador
from src.config.limpieza_config import (
    COLUMNAS_CON_CEROS,
    MINIMOS_POR_COLUMNA,
    DICCIONARIO_RANGOS,
)


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger(__name__)

def iniciar_spark(app_name="Proyecto_Albufera"):

            project_root = Path.cwd().resolve()
            if project_root.name.lower() == "notebooks":
                project_root = project_root.parent

            local_jdk_dirs = sorted((project_root / ".local-jdk").glob("jdk-*"), reverse=True)
            if not os.environ.get("JAVA_HOME") and local_jdk_dirs:
                os.environ["JAVA_HOME"] = str(local_jdk_dirs[0])

            java_home = os.environ.get("JAVA_HOME")
            if java_home:
                java_bin = str(Path(java_home) / "bin")
                if java_bin not in os.environ.get("PATH", ""):
                    os.environ["PATH"] = java_bin + os.pathsep + os.environ.get("PATH", "")

            if shutil.which("java") is None:
                raise RuntimeError(
                    "Java no esta disponible. Instala JDK 17 o coloca uno en .local-jdk/ y reinicia el kernel."
                )

            python_exec = sys.executable
            os.environ["PYSPARK_PYTHON"] = python_exec
            os.environ["PYSPARK_DRIVER_PYTHON"] = python_exec

            active_session = SparkSession.getActiveSession()
            if active_session is not None:
                active_session.stop()

            spark = (
                SparkSession.builder
                .appName("DatosAlbufera")
                .master("local[*]")
                .config("spark.pyspark.python", python_exec)
                .config("spark.pyspark.driver.python", python_exec)
                .config("spark.executorEnv.PYSPARK_PYTHON", python_exec)
                .getOrCreate()
            )

            return spark

def cargar_datos(spark, ruta_xlsx, ruta_csv):
    ruta_xlsx = Path(ruta_xlsx)
    ruta_csv = Path(ruta_csv)
    ruta_csv.parent.mkdir(parents=True, exist_ok=True)

    pdf = pd.read_excel(ruta_xlsx, engine="openpyxl")
    pdf.to_csv(ruta_csv, index=False)

    df = (
        spark.read.option("header", "true")
        .option("inferSchema", "true")
        .csv(str(ruta_csv))
    )
    return df

def limpiar_ceros(limpiador_df, lista):

    df_limpio = limpiador_df.eliminar_ceros(lista)

    return df_limpio

def modificar_minimos(limpiador_df, minimos_por_columna):

    df_limpio = limpiador_df.norm_minimos(minimos_por_columna)

    return df_limpio

def creacion_rangos(limpiador_df, configuracion):

    df_limpio = limpiador_df.categorizar_personalizado(configuracion)

    return df_limpio



spark = iniciar_spark()
BASE_DIR = PROJECT_ROOT
df = cargar_datos(
    spark,
    BASE_DIR / "data" / "calidad.xlsx",
    BASE_DIR / "data" / "calidad.csv",
)
#Eliminamos columna con casi el 100% de valores nulos
df = df.drop(df.columns[-1])
logger.info("Columnas detectadas (%d): %s", len(df.columns), ", ".join(df.columns))


metricas = df.agg(
    F.count("*").alias("n_total"),
    F.sum(F.when(F.col("id").startswith("F"), F.lit(1)).otherwise(F.lit(0))).alias("n_albufera")
).first()
logger.info("Número total de observaciones: %d", metricas["n_total"])
logger.info("Observaciones del lago de la albufera: %d", metricas["n_albufera"])

#Reducimos el dataframe a uno nuevo pero solo con observaciones del lago de la albufera.
df_albufera = df.filter(F.col("id").startswith("F"))

#Instanciamos el limpiador y aplicamos las funciones de limpieza y creacion de rango.
limpiador_df = Limpiador(df_albufera)
df_limpio = limpiar_ceros(limpiador_df, COLUMNAS_CON_CEROS)
df_limpio = modificar_minimos(limpiador_df, MINIMOS_POR_COLUMNA)
df_limpio = creacion_rangos(limpiador_df, DICCIONARIO_RANGOS)


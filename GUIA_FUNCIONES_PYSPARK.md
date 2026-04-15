# Guia rapida: funciones comunes de `pyspark.sql.functions`

Esta guia resume las funciones mas usadas de `pyspark.sql.functions` (normalmente importadas como `F`).

```python
from pyspark.sql import functions as F
```

## 1) Referencia de columnas y valores

- `F.col("columna")`: referencia una columna para usarla en expresiones.
- `F.lit(valor)`: crea un valor constante (literal) dentro de una expresion.

```python
df.select(F.col("AMONIO"), F.lit("ok").alias("estado"))
```

## 2) Condicionales

- `F.when(condicion, valor)`: if para columnas.
- `.otherwise(valor)`: valor por defecto si no se cumple la condicion.
- `F.coalesce(c1, c2, ...)`: devuelve el primer valor no nulo.

```python
df = df.withColumn(
    "AMONIO_AJUSTADO",
    F.when(F.col("AMONIO") == 0.1, F.lit(0.05))
     .when(F.col("AMONIO") == 0.35, F.lit(0.35/3))
     .otherwise(F.col("AMONIO"))
)
```

## 3) Agregaciones

- `F.count("*")`: cuenta filas.
- `F.sum("col")`: suma.
- `F.avg("col")`: media.
- `F.min("col")`, `F.max("col")`: minimo y maximo.
- `F.countDistinct("col")`: distintos unicos.

```python
df.groupBy("id").agg(
    F.count("*").alias("n"),
    F.avg("AMONIO").alias("amonio_medio")
)
```

## 4) Texto

- `F.lower(col)`, `F.upper(col)`: minusculas/mayusculas.
- `F.trim(col)`: quita espacios al principio y final.
- `F.concat(c1, c2, ...)`: concatena columnas.
- `F.concat_ws("-", c1, c2)`: concatena con separador.
- `F.regexp_replace(col, patron, reemplazo)`: reemplazo con regex.
- `F.split(col, patron)`: divide texto en array.

```python
df = df.withColumn("id_limpio", F.upper(F.trim(F.col("id"))))
```

## 5) Fechas y tiempo

- `F.to_date(col, formato)`: convierte a fecha.
- `F.to_timestamp(col, formato)`: convierte a timestamp.
- `F.year(col)`, `F.month(col)`, `F.dayofmonth(col)`: extrae partes.
- `F.datediff(f1, f2)`: diferencia en dias.
- `F.date_add(col, dias)`, `F.date_sub(col, dias)`: suma/resta dias.

```python
df = df.withColumn("anio", F.year(F.col("FECHA")))
```

## 6) Nulos

- `F.col("c").isNull()`: condicion de nulo.
- `F.col("c").isNotNull()`: no nulo.
- `F.isnan("c")`: NaN en columnas numericas.
- `F.coalesce(...)`: util para rellenar desde otra columna.

```python
df_filtrado = df.filter(F.col("AMONIO").isNotNull())
```

## 7) Matematicas

- `F.abs(col)`: valor absoluto.
- `F.round(col, n)`: redondeo.
- `F.sqrt(col)`: raiz cuadrada.
- `F.pow(c1, c2)`: potencia.
- `F.greatest(c1, c2, ...)`, `F.least(...)`: mayor/menor entre columnas.

```python
df = df.withColumn("AMONIO_RED", F.round(F.col("AMONIO"), 2))
```

## 8) Arrays y estructuras

- `F.array(c1, c2, ...)`: crea array.
- `F.size(array_col)`: tamano del array.
- `F.explode(array_col)`: convierte cada elemento en fila.
- `F.struct(c1, c2, ...)`: agrupa columnas en struct.

## 9) JSON

- `F.from_json(col, schema)`: parsea JSON string a struct.
- `F.to_json(col_struct)`: struct a JSON string.
- `F.get_json_object(col, "$.ruta")`: extrae una ruta JSON.

## 10) Funciones de ventana (muy usadas en analitica)

Se usan junto con `Window` para rankings, acumulados, etc.

- `F.row_number()`
- `F.rank()`
- `F.dense_rank()`
- `F.lag(col, n)`, `F.lead(col, n)`

```python
from pyspark.sql.window import Window

w = Window.partitionBy("id").orderBy(F.col("FECHA"))
df = df.withColumn("rn", F.row_number().over(w))
```

## Recomendaciones practicas

- Usa `F.col(...)` y `F.lit(...)` para escribir expresiones claras.
- Evita `inferSchema` en produccion: mejor define schema explicito.
- Encadena transformaciones con `withColumn`, `select`, `filter`.
- Valida resultados con `printSchema()`, `show()`, `count()`.

## Mini chuleta de combinaciones utiles

```python
# Filtrar y seleccionar
out = df.filter(F.col("AMONIO") > 0).select("id", "FECHA", "AMONIO")

# Reemplazar nulos con 0
out = out.fillna({"AMONIO": 0})

# Agregar por estacion
res = out.groupBy("id").agg(F.avg("AMONIO").alias("amonio_medio"))
```

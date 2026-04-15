from pyspark.sql import functions as F
from functools import reduce

class limpiador:

    def __init__(self, df):
        self.df = df

    def eliminar_ceros(self, columnas: list):
        #Hay que poner la condcion de mantener la fila si es nulo porque al intentar el filter hacer la logica de si null==0 da null no True entonces el filter lo elimina.
        condiciones = [
            (F.col(columna) != 0) | F.col(columna).isNull()
            for columna in columnas
        ]
        condicion = reduce(lambda x, y: x & y, condiciones)
        self.df = self.df.filter(condicion)
        return self.df

    def norm_minimos(self, col, minimo=None):
        # Admite una sola columna (col, minimo) o un diccionario {columna: minimo_o_lista}.
        if isinstance(col, dict):
            minimos_por_columna = col
        else:
            if minimo is None:
                raise ValueError("Si no pasas un diccionario, debes indicar un minimo.")
            minimos_por_columna = {col: minimo}

        columnas_no_encontradas = [
            columna for columna in minimos_por_columna
            if columna not in self.df.columns
        ]
        if columnas_no_encontradas:
            raise ValueError(
                f"Columnas no encontradas en el DataFrame: {', '.join(columnas_no_encontradas)}"
            )

        for columna, minimo_columna in minimos_por_columna.items():
            if isinstance(minimo_columna, (list, tuple, set)):
                minimos_columna = list(minimo_columna)
                if not minimos_columna:
                    raise ValueError(f"La columna {columna} tiene una lista de minimos vacia.")
            else:
                minimos_columna = [minimo_columna]

            expr_columna = F.col(columna)
            for valor_minimo in minimos_columna:
                expr_columna = F.when(
                    F.col(columna) == valor_minimo,
                    F.lit(valor_minimo / 3)
                ).otherwise(expr_columna)

            self.df = self.df.withColumn(
                columna,
                expr_columna
            )

        return self.df
    
    
    def categorizar_personalizado(self, configuracion: dict):
    
        for col_name, info in configuracion.items():
            limites = info["limites"]
            etiquetas = info["etiquetas"]
            if not limites:
                raise ValueError(f"La columna {col_name} debe tener al menos un limite.")
            if len(etiquetas) != len(limites) + 1:
                raise ValueError(
                    f"La columna {col_name} requiere len(etiquetas) = len(limites) + 1."
                )

            # Si el valor es nulo, mantener nulo en la columna de rangos.
            expr = F.when(F.col(col_name).isNull(), F.lit(None))

            # Primer rango: valores menores que el primer limite.
            expr = expr.when(F.col(col_name) < F.lit(limites[0]), F.lit(etiquetas[0]))
            
            # Rangos intermedios entre limites consecutivos.
            for i in range(1, len(limites)):
                expr = expr.when(
                    (F.col(col_name) >= F.lit(limites[i - 1])) & (F.col(col_name) < F.lit(limites[i])),
                    F.lit(etiquetas[i])
                )

            # Ultimo rango: mayor o igual que el ultimo limite.
            expr = expr.otherwise(F.lit(etiquetas[-1]))

            self.df = self.df.withColumn(f"RANGOS_{col_name}", expr)

        return self
    
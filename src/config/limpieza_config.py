COLUMNAS_CON_CEROS = [
    "AMONIO",
    "CLOROFILA_A",
    "DISCO_SECCHI",
    "FÓSFORO_TOTAL",
    "NITRATOS",
    "NITRITOS",
    "CLORUROS",
    "PH",
    "SULFATOS",
    "TEMPERATURA",
    "CONDUCTIVIDAD",
]

MINIMOS_POR_COLUMNA = {
    "AMONIO": [0.1, 0.35],
    "FÓSFORO_TOTAL": 0.1,
}

DICCIONARIO_RANGOS = {
    "AMONIO": {
        "limites": [0.1, 0.5, 1.0],
        "etiquetas": ["Bueno", "Moderado", "Malo", "Muy contaminado"],
    },
    "CLOROFILA_A": {
        "limites": [5, 25, 75],
        "etiquetas": ["Oligotrofico", "mesotrofico", "eutrofico", "Hipereutrofico"],
    },
    "DISCO_SECCHI": {
        "limites": [50, 200, 400],
        "etiquetas": ["Hiperutrofico", "eutrofico", "mesotrofico", "Oligotrofico"],
    },
    "FÓSFORO_TOTAL": {
        "limites": [0.012, 0.024, 0.096],
        "etiquetas": ["Oligotrofico", "mesotrofico", "eutrofico", "Hipereutrofico"],
    },
    "NITRATOS": {
        "limites": [1, 25, 50],
        "etiquetas": ["Excelente", "Moderado", "r.eutrofizacion", "lim.consumo"],
    },
    "CONDUCTIVIDAD": {
        "limites": [50, 150, 400, 800, 2000],
        "etiquetas": [
            "ultra-diluida",
            "baja mineralizacion",
            "mineralizacion moderada",
            "mineralizacion alta",
            "salina",
            "hipersalina",
        ],
    },
    "CLORUROS": {
        "limites": [50, 100, 250, 1000],
        "etiquetas": ["nivel natural", "nivel elevado", "nivel muy elevado", "poco salinas", "salinas"],
    },
    "MICROCISTINA": {
        "limites": [1, 4],
        "etiquetas": ["seguro", "riesgo moderado", "riesgo agudo"],
    },
    "OXÍGENO_DISUELTO": {
        "limites": [2, 5, 6.5, 9],
        "etiquetas": ["letales", "alto riesgo", "aceptable", "condiciones optimas", "sobresaturacion"],
    },
}

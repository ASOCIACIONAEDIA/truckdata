import pandas as pd
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression
import numpy as np
import sqlite3
import os

DB_PATH = os.getenv("ZONIFY_DB_PATH", "zonify.db")

def obtener_datos_propiedades():
    """
    Extrae datos relevantes de la base para entrenar los modelos ML.
    """
    conn = sqlite3.connect(DB_PATH)
    query = """
    SELECT id, zona, ciudad, m2, precio
    FROM propiedades
    WHERE m2 IS NOT NULL AND precio IS NOT NULL
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df

def entrenar_modelo_cluster(data: pd.DataFrame, n_clusters: int = 5):
    """
    Entrena un modelo KMeans para clasificar zonas por relación m2/precio.
    """
    data = data.copy()
    data["precio_m2"] = data["precio"] / data["m2"]
    X = data[["precio_m2", "m2"]]
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    data["cluster"] = kmeans.fit_predict(X)
    return kmeans, data

def entrenar_modelo_regresion(data: pd.DataFrame):
    """
    Entrena un modelo de regresión para estimar precios.
    """
    data = data.copy()
    X = data[["m2"]]
    y = data["precio"]
    model = LinearRegression()
    model.fit(X, y)
    return model

def predecir_cluster(kmeans_model, m2: float, precio: float):
    """
    Predice el cluster al que pertenece una propiedad.
    """
    precio_m2 = precio / m2
    cluster = kmeans_model.predict([[precio_m2, m2]])
    return int(cluster[0])

def predecir_precio(modelo_regresion, m2: float):
    """
    Predice el precio estimado de una propiedad dado su tamaño.
    """
    return float(modelo_regresion.predict([[m2]])[0])

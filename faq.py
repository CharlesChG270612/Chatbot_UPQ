"""Etapa 2 del sistema: preguntas frecuentes de la UPQ con un KNN supervisado (1 vecino, similitud coseno).

El modelo se entrena en entrenar.py con datos/faq_upq.csv (cada pregunta es un ejemplo y su tema es la etiqueta)
y se guarda en modelos/faq_modelo.pkl + modelos/faq_vectorizador.pkl.
"""
from pathlib import Path

import joblib
import pandas as pd

import utils  # noqa: F401  (necesario para deserializar el vectorizador)

RAIZ = Path(__file__).parent


class BuscadorFAQ:
    def __init__(self):
        self.modelo = joblib.load(RAIZ / "modelos" / "faq_modelo.pkl")
        self.vectorizador = joblib.load(RAIZ / "modelos" / "faq_vectorizador.pkl")
        df = pd.read_csv(RAIZ / "datos" / "faq_upq.csv").set_index("tema")
        self.quien = df["quien"].to_dict()
        self.respuestas = df["respuesta"].to_dict()

    def buscar(self, texto: str):
        """Devuelve (tema, quien, respuesta, similitud) del vecino más cercano."""
        x = self.vectorizador.transform([texto])
        tema = self.modelo.predict(x)[0]
        distancia, _ = self.modelo.kneighbors(x, n_neighbors=1)
        return tema, self.quien[tema], self.respuestas[tema], float(1 - distancia[0][0])

"""Fondos de la app: los dibujos de la UPQ (de día para el tema Claro, de noche para el Oscuro).

Las imágenes salen de assets/ (las crea preparar_imagenes.py) y se entregan como data-URI para CSS.
"""
import base64
from functools import lru_cache
from pathlib import Path

ASSETS = Path(__file__).parent / "assets"
ARCHIVOS = {"Claro": "fondo_claro.jpg", "Oscuro": "fondo_oscuro.jpg"}


@lru_cache(maxsize=None)
def data_uri(tema: str) -> str:
    ruta = ASSETS / ARCHIVOS[tema]
    return "data:image/jpeg;base64," + base64.b64encode(ruta.read_bytes()).decode()

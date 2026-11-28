"""Preprocesamiento de texto compartido por el entrenamiento y la app."""
import re
import unicodedata


def limpiar_texto(texto: str) -> str:
    """Minúsculas, sin acentos, sin signos de puntuación y sin espacios extra."""
    texto = str(texto).lower()
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = re.sub(r"[^a-z0-9\s]", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()

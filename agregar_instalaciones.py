"""Agrega la pregunta frecuente «instalaciones» (la respuesta muestra el plano del campus).

Uso:
    python agregar_instalaciones.py
    python entrenar.py
Se puede ejecutar varias veces: no duplica nada.
"""
import pandas as pd

RUTA = "datos/faq_upq.csv"
faq = pd.read_csv(RUTA)
faq = faq[faq.tema != "instalaciones"]

PREGUNTAS = [
    "¿Cuáles son las instalaciones de la UPQ?", "¿Qué instalaciones tiene la universidad?", "¿Qué edificios tiene la UPQ?",
    "Muéstrame el mapa de la universidad", "Mapa de las instalaciones", "Plano del campus", "¿Dónde está cada edificio?",
    "¿Cómo se distribuye el campus?", "¿Qué hay dentro de la UPQ?", "Instalaciones de la universidad",
]
RESPUESTA = (
    "Estas son las instalaciones del campus de la UPQ:\n"
    "- Edificio A (Rectoría)\n- Edificio B\n- Edificio C\n- LT1\n- CAPTA\n- CIDEA\n- Biblioteca\n"
    "- Cafetería «KFE» y Cafetería\n- Talleres co-curriculares\n- Canchas de usos múltiples\n- Canchas de fútbol\n"
    "Abajo te dejo el mapa para ubicarlas. Cuando estés inscrito, revisa tu Sistema Integral para ubicar tu grupo.")
nueva = pd.DataFrame([{"tema": "instalaciones", "quien": "poli", "preguntas": " | ".join(PREGUNTAS), "respuesta": RESPUESTA}])
pd.concat([faq, nueva], ignore_index=True).to_csv(RUTA, index=False, encoding="utf-8")
print("FAQ «instalaciones» agregada;", len(faq) + 1, "preguntas frecuentes en total")

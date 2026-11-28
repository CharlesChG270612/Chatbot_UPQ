"""Chatbot UPQ (Streamlit). Carga modelo, recibe input, aplica fallback y responde.

Uso:  streamlit run app.py
"""
import joblib
import pandas as pd
import streamlit as st

import utils  # noqa: F401  (necesario para deserializar el vectorizador)

UMBRAL_DEFECTO = 0.40
FALLBACK = (
    "Lo siento, no estoy seguro de haber entendido tu pregunta. Puedo ayudarte con: ubicación, "
    "contacto, oferta educativa, admisión, costos, becas, calendario, estadía, servicio social, "
    "titulación, inglés, trámites escolares y servicios del campus. "
    "¿Podrías reformularla? También puedes consultar https://www.upq.mx"
)

st.set_page_config(page_title="Asistente UPQ", page_icon="🎓")


@st.cache_resource
def cargar():
    modelo = joblib.load("modelos/modelo.pkl")
    vectorizador = joblib.load("modelos/vectorizador.pkl")
    respuestas = pd.read_csv("datos/corpus_upq.csv").drop_duplicates("intencion").set_index("intencion")["respuesta"].to_dict()
    return modelo, vectorizador, respuestas


modelo, vectorizador, respuestas = cargar()

st.title("🎓 Asistente virtual UPQ")
st.caption("Universidad Politécnica de Querétaro · Clasificador de intenciones (TF-IDF + ML supervisado, ejecución local)")
umbral = st.sidebar.slider("Umbral de confianza", 0.10, 0.90, UMBRAL_DEFECTO, 0.05)
if st.sidebar.button("Limpiar chat"):
    st.session_state.mensajes = []

if "mensajes" not in st.session_state:
    st.session_state.mensajes = [{"rol": "assistant", "texto": respuestas["saludo"], "info": None}]

for m in st.session_state.mensajes:
    with st.chat_message(m["rol"]):
        st.write(m["texto"])
        if m["info"]:
            st.caption(m["info"])

if entrada := st.chat_input("Escribe tu pregunta sobre la UPQ..."):
    st.session_state.mensajes.append({"rol": "user", "texto": entrada, "info": None})
    probas = modelo.predict_proba(vectorizador.transform([entrada]))[0]
    i = probas.argmax()
    intencion, confianza = modelo.classes_[i], float(probas[i])
    if confianza >= umbral:
        texto, info = respuestas[intencion], f"Intención: {intencion} · confianza: {confianza:.0%}"
    else:
        texto, info = FALLBACK, f"Fallback · mejor candidata: {intencion} ({confianza:.0%} < {umbral:.0%})"
    st.session_state.mensajes.append({"rol": "assistant", "texto": texto, "info": info})
    st.rerun()

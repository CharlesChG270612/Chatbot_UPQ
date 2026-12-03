"""Asistente virtual UPQ con Polo y Poli (Streamlit).

El modelo (TF-IDF + Regresión Logística) clasifica la intención; Polo o Poli
dan la respuesta según el tema. Todo corre en local.

Uso:  streamlit run app.py
"""
import html
import json
import re
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

import utils  # noqa: F401  (necesario para deserializar el vectorizador)
import personajes as pj
import alcance
import fondos
import mapa
from faq import BuscadorFAQ

UMBRAL_DEFECTO = 0.40
USAR_FAQ = True  # False = solo el clasificador del corpus principal (sin la etapa de preguntas frecuentes)
RAIZ = Path(__file__).parent
SUGERIDAS = [
    "¿Cuál es la historia de la UPQ?",
    "¿Qué carreras hay?",
    "¿Qué se estudia en mecatrónica?",
    "¿Cuánto dura la carrera?",
    "¿Quiénes son los fundadores?",
    "¿Cómo me inscribo?",
]

# Paletas: claro y oscuro (azul marino)
TEMAS = {
    "Claro": {
        "scheme": "light", "fondo": "#BFE6FF", "tarjeta": "#FFFFFF", "linea": "#E3D8F2", "borde": "#CDBDE6",
        "tinta": "#1E1538", "suave": "#6D5F8C", "usuario": "#2A1458", "chip": "#EFE7FA",
        "polo": "#2152E8", "poli": "#E03A5B", "magenta": "#D6277F",
        "b1": "#17358A", "b2": "#2D63C9", "b3": "#1FA6C8", "b4": "#FFA24A", "vel": "rgba(191,230,255,.8)",
    },
    "Oscuro": {
        "scheme": "dark", "fondo": "#0B1A33", "tarjeta": "#12294D", "linea": "#25406E", "borde": "#34568F",
        "tinta": "#E8EEFA", "suave": "#9DB0D3", "usuario": "#2F5BD8", "chip": "#1C3763",
        "polo": "#7FA3FF", "poli": "#FF8DA3", "magenta": "#FF5CA8",
        "b1": "#0A1A3D", "b2": "#12408A", "b3": "#137F9E", "b4": "#E58A3A", "vel": "rgba(6,18,42,.82)",
    },
}
ESCALAS = {"Normal": 1.0, "Grande": 1.18}

st.set_page_config(page_title="Polo y Poli · Asistentes UPQ", page_icon="🐦", initial_sidebar_state="collapsed")


@st.cache_resource
def cargar(version: float = 0.0):  # «version» cambia cuando se editan los CSV y así se recarga solo
    modelo = joblib.load(RAIZ / "modelos" / "modelo.pkl")
    vectorizador = joblib.load(RAIZ / "modelos" / "vectorizador.pkl")
    respuestas = (
        pd.read_csv(RAIZ / "datos" / "corpus_upq.csv")
        .drop_duplicates("intencion")
        .set_index("intencion")["respuesta"]
        .to_dict()
    )
    return modelo, vectorizador, respuestas, BuscadorFAQ()


def estilos(tema: str, tamano: str) -> str:
    t = TEMAS[tema]
    variables = ":root{color-scheme:%s;%s--escala:%s;--fondo-img:url(\"%s\");}" % (
        t["scheme"], "".join(f"--{k}:{v};" for k, v in t.items() if k != "scheme"), ESCALAS[tamano], fondos.data_uri(tema)
    )
    css = (RAIZ / "estilos.css").read_text(encoding="utf-8")
    css = css.replace("__POLO__", pj.PERSONAJES["polo"]["avatar"]).replace("__POLI__", pj.PERSONAJES["poli"]["avatar"])
    css = css.replace("__POLOC__", pj.PERSONAJES["polo"]["cuerpo"]).replace("__POLIC__", pj.PERSONAJES["poli"]["cuerpo"])
    return f"<style>{variables}{css}</style>"


def texto_html(texto: str) -> str:
    """Escapa el texto, convierte las URL en enlaces y las líneas «- » / «1) » en listas."""
    seguro = html.escape(texto)
    seguro = re.sub(
        r"(https?://[^\s<]*[^\s<.,;:)])",
        r'<a href="\1" target="_blank" rel="noopener">\1</a>',
        seguro,
    )
    bloques, items, tipo = [], [], None

    def cerrar():
        nonlocal items, tipo
        if items:
            bloques.append(f"<{tipo}>" + "".join(f"<li>{x}</li>" for x in items) + f"</{tipo}>")
        items, tipo = [], None

    for linea in seguro.split("\n"):
        m = re.match(r"^\s*(?:([-•])|(\d+)[.)])\s+(.*)$", linea)
        if m:
            nuevo_tipo = "ul" if m.group(1) else "ol"
            if tipo and tipo != nuevo_tipo:
                cerrar()
            tipo = nuevo_tipo
            items.append(m.group(3))
        else:
            cerrar()
            if linea.strip():
                bloques.append(f'<div class="par">{linea}</div>')
    cerrar()
    return "".join(bloques)


def para_voz(texto: str) -> str:
    """Quita lo que suena mal al leerlo en voz alta (enlaces y correos)."""
    texto = re.sub(r"(?m)^\s*(?:[-•]|\d+[.)])\s+", "", texto)
    texto = re.sub(r"\S+@\S+", "el correo indicado en pantalla", texto)
    texto = re.sub(r"https?://\S+", "el sitio de la UPQ", texto)
    return texto.replace("«", "").replace("»", "")


def mensaje_html(m: dict) -> str:
    if m["quien"] == "usuario":
        return f'<div class="fila usuario"><div class="burbuja">{texto_html(m["texto"])}</div></div>'
    p = pj.PERSONAJES[m["quien"]]
    meta = f'<div class="meta">{html.escape(m["info"])}</div>' if m.get("info") and st.session_state.detalles else ""
    return (
        f'<div class="fila {m["quien"]}"><div class="av {m["quien"]}" role="img" aria-label="{p["nombre"]}"></div>'
        f'<div class="col"><div class="quien"><b>{p["nombre"]}</b>{p["rol"]}</div>'
        f'<div class="burbuja">{texto_html(m["texto"])}</div>{mapa.html() if m.get("mapa") else ""}{mapa.plano_html() if m.get("plano") else ""}{meta}</div></div>'
    )


def saludo_inicial() -> list[dict]:
    return [
        {"quien": "polo", "texto": pj.SALUDO_POLO, "info": None},
        {"quien": "poli", "texto": pj.SALUDO_POLI, "info": None},
    ]


def responder(texto: str, umbral: float) -> list[dict]:
    probas = modelo.predict_proba(vectorizador.transform([texto]))[0]
    i = probas.argmax()
    intencion, confianza = modelo.classes_[i], float(probas[i])

    # Preguntas frecuentes (datos/faq_upq.csv): gana si se parece mucho a una pregunta guardada
    fuerte, debil = alcance.vocabulario(texto)
    tema, quien_faq, resp_faq, sim = buscador.buscar(texto)
    usar_faq = USAR_FAQ and (
        sim >= 0.92
        or ((fuerte or debil) and (
            (sim >= 0.50 and sim >= confianza + 0.05)
            or (intencion == "fuera_de_tema" and fuerte and confianza < 0.80 and sim >= 0.50)
            or (confianza < umbral and sim >= 0.38)
        ))
    )
    if usar_faq:
        info = f"Pregunta frecuente: {tema} · similitud: {sim:.0%}"
        return [{"quien": quien_faq, "texto": pj.con_entrada(quien_faq, resp_faq), "info": info, "mapa": tema in mapa.TEMAS_CON_MAPA, "plano": tema in mapa.TEMAS_CON_PLANO}]

    # Filtro de alcance: solo se contestan preguntas relacionadas con la UPQ
    if not alcance.en_alcance(texto, intencion, confianza):
        info = f"Fuera de alcance · mejor candidata: {intencion} ({confianza:.0%})"
        return [{"quien": pj.QUIEN_NO_ENTIENDE, "texto": pj.FUERA_DE_TEMA, "info": info}]

    if confianza < umbral:
        info = f"No reconocida · mejor candidata: {intencion} ({confianza:.0%} < {umbral:.0%})"
        return [{"quien": pj.QUIEN_NO_ENTIENDE, "texto": pj.FALLBACK, "info": info}]

    info = f"Intención: {intencion} · confianza: {confianza:.0%}"
    if intencion == "saludo":
        msgs = saludo_inicial()
        msgs[-1]["info"] = info
        return msgs
    if intencion == "despedida":
        return [{"quien": "poli", "texto": pj.DESPEDIDA, "info": info}]
    quien = pj.RESPONDE.get(intencion, pj.QUIEN_NO_ENTIENDE)
    return [{"quien": quien, "texto": pj.con_entrada(quien, respuestas[intencion]), "info": info, "mapa": intencion == "ubicacion", "plano": intencion in mapa.INTENCIONES_CON_PLANO}]


def preguntar(texto: str):
    st.session_state.pendiente = texto


modelo, vectorizador, respuestas, buscador = cargar((RAIZ / "datos" / "corpus_upq.csv").stat().st_mtime + (RAIZ / "datos" / "faq_upq.csv").stat().st_mtime)

# ---------- Estado ----------
if "mensajes" not in st.session_state:
    st.session_state.mensajes = saludo_inicial()

# El tema y el tamaño se leen antes de dibujar los controles (valen lo del rerun anterior)
st.markdown(estilos(st.session_state.get("tema", "Claro"), st.session_state.get("tamano", "Normal")), unsafe_allow_html=True)
st.markdown(f"<style>{mapa.css()}</style>", unsafe_allow_html=True)

# ---------- Configuración ----------
with st.popover("Configuración", icon=":material/settings:"):
    st.markdown("### Configuración")
    st.radio("Tema", list(TEMAS), key="tema", horizontal=True)
    st.radio("Tamaño del texto", list(ESCALAS), key="tamano", horizontal=True)
    st.toggle("Leer las respuestas en voz alta", value=False, key="voz_salida")
    st.toggle("Mostrar intención y confianza", value=True, key="detalles")
    st.slider("Umbral de confianza", 0.10, 0.90, value=UMBRAL_DEFECTO, step=0.05, key="umbral",
              help="Si el modelo está menos seguro que este valor, Polo pide que reformules la pregunta.")
    if st.button("Limpiar chat"):
        st.session_state.mensajes = saludo_inicial()
        st.rerun()
    st.caption("Para preguntar con la voz usa el micrófono junto a la caja de texto (Chrome o Edge).")

# ---------- Entrada ----------
entrada = st.chat_input("Escribe o dicta tu pregunta sobre la UPQ")
if not entrada:
    entrada = st.session_state.pop("pendiente", None)
hablar = []
if entrada:
    st.session_state.mensajes.append({"quien": "usuario", "texto": entrada, "info": None})
    nuevos = responder(entrada, st.session_state.umbral)
    st.session_state.mensajes.extend(nuevos)
    if st.session_state.voz_salida:
        hablar = [{"texto": para_voz(m["texto"]), "quien": m["quien"]} for m in nuevos]

# ---------- Encabezado ----------
st.markdown(
    '<div class="banner"><div class="sol"></div>'
    '<div class="texto"><h1>Pregúntale a Polo y Poli</h1>'
    "<p>Resuelven tus dudas sobre la Universidad Politécnica de Querétaro: historia, admisión, calendario, reglamento, becas y más.</p></div>"
    '<div class="duo"><div class="av polo"></div><div class="av poli"></div></div></div>',
    unsafe_allow_html=True,
)

# ---------- Personajes de cuerpo completo (el que acaba de contestar queda resaltado) ----------
ultimo = next((m["quien"] for m in reversed(st.session_state.mensajes) if m["quien"] != "usuario"), None)
lados = ""
for clave in ("polo", "poli"):
    estado = "activo" if (len(st.session_state.mensajes) <= 2 or ultimo == clave) else "inactivo"
    lados += (f'<div class="lado {clave} {estado}" aria-hidden="true">'
              f'<div class="etiqueta">{pj.PERSONAJES[clave]["nombre"]}</div><div class="fig"></div>'
              '<div class="onda"><i></i><i></i><i></i><i></i></div></div>')
st.markdown(lados, unsafe_allow_html=True)

# ---------- Conversación ----------
st.markdown(
    '<div class="chat">' + "".join(mensaje_html(m) for m in st.session_state.mensajes) + "</div>",
    unsafe_allow_html=True,
)

if len(st.session_state.mensajes) <= 2:
    st.markdown('<div class="sugeridas">Empieza con una de estas</div>', unsafe_allow_html=True)
    columnas = st.columns(3)
    for n, q in enumerate(SUGERIDAS):
        columnas[n % 3].button(q, key=f"sug{n}", on_click=preguntar, args=(q,))

# ---------- Voz y desplazamiento (se ejecuta en el navegador) ----------
voz_js = (RAIZ / "voz.js").read_text(encoding="utf-8")
SCRIPT = f"""<script>
const p = window.parent;
if (!p.__upq) {{
  const s = p.document.createElement('script');
  s.textContent = {json.dumps(voz_js)};
  p.document.head.appendChild(s);
}}
p.__upqLang = 'es-MX';
{"p.__upq.hablar(" + json.dumps(hablar) + ");" if hablar else ("" if st.session_state.voz_salida else "p.__upq.detener();")}
p.__upq.bajar();
</script><!-- n={len(st.session_state.mensajes)} -->"""
if hasattr(st, "iframe"):
    st.iframe(SCRIPT, height=1)
else:  # versiones anteriores de Streamlit
    components.html(SCRIPT, height=0)
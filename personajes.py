"""Personajes del asistente: Polo y Poli, las mascotas de la UPQ.

El clasificador de intenciones no cambia: aquí solo se decide QUIÉN responde cada intención
y con qué frase de entrada. El contenido de la respuesta sigue saliendo de datos/corpus_upq.csv.
"""
import base64
import random
from pathlib import Path

RAIZ = Path(__file__).parent / "assets"


def _b64(nombre: str) -> str:
    ruta = RAIZ / nombre
    if not ruta.exists() and ruta.suffix == ".jpg":  # sin la foto, usa el avatar dibujado
        ruta = ruta.with_suffix(".svg")
    mime = "image/svg+xml" if ruta.suffix == ".svg" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(ruta.read_bytes()).decode()


PERSONAJES = {
    "polo": {
        "nombre": "Polo",
        "rol": "Trámites y vida académica",
        "avatar": _b64("polo_avatar.jpg"),
        "cuerpo": _b64("polo_cuerpo.jpg"),
        "entradas": ["¡Va! ", "Claro, te explico. ", "Mira, así funciona: ", "De volada: ", ""],
    },
    "poli": {
        "nombre": "Poli",
        "rol": "Apoyos y vida en el campus",
        "avatar": _b64("poli_avatar.jpg"),
        "cuerpo": _b64("poli_cuerpo.jpg"),
        "entradas": ["¡Con gusto! ", "Te cuento: ", "Esto te sirve: ", "¡Claro que sí! ", ""],
    },
}

# Quién contesta cada intención del modelo.
RESPONDE = {
    "admision": "polo",
    "costos": "polo",
    "oferta_educativa": "polo",
    "calendario": "polo",
    "tramites_escolares": "polo",
    "titulacion": "polo",
    "ingles": "polo",
    "becas": "poli",
    "servicio_social": "poli",
    "estadia": "poli",
    "servicios_campus": "poli",
    "contacto": "poli",
    "ubicacion": "poli",
    "despedida": "poli",
    "historia": "polo",
    "reglamento": "polo",
    "posgrado": "polo",
    "vinculacion_industria": "poli",
    "saludo": "polo",
    "carrera_mecatronica": "polo",
    "carrera_automotriz": "polo",
    "carrera_manufactura": "polo",
    "carrera_ti": "polo",
    "carrera_datos_ia": "polo",
    "carrera_administracion": "polo",
    "carrera_comercio": "polo",
    "duracion_carreras": "polo",
    "modalidades": "polo",
    "horarios": "poli",
    "fundadores": "poli",
    "formacion_dual": "poli",
    "fuera_de_tema": "polo",
}
QUIEN_NO_ENTIENDE = "polo"

SALUDO_POLO = "¡Qué onda! Soy Polo."
SALUDO_POLI = (
    "Y yo soy Poli. Somos los asistentes de la Universidad Politécnica de Querétaro. "
    "Pregúntanos por admisión, costos, becas, estadía, titulación y más."
)
DESPEDIDA = "¡Hasta pronto! Aquí estaremos Polo y yo cuando nos necesites. ¡Éxito en la UPQ!"
FUERA_DE_TEMA = (
    "No puedo contestar esa pregunta porque no es sobre la Universidad Politécnica de Querétaro. Solo respondo dudas de la UPQ: "
    "carreras, admisión, costos, becas, calendario, estadías, servicio social, titulación, trámites e instalaciones. "
    "Si tu pregunta sí es de la UPQ, intenta decirla mencionando el tema (por ejemplo: admisión, becas o carreras)."
)
FALLBACK = (
    "Esa no me la sé todavía. Puedo ayudarte con ubicación, contacto, oferta educativa, admisión, "
    "costos, becas, calendario, estadía, servicio social, titulación, inglés, trámites escolares "
    "y servicios del campus. ¿La puedes decir de otra forma? También puedes revisar https://www.upq.mx"
)


def con_entrada(clave: str, texto: str) -> str:
    return random.choice(PERSONAJES[clave]["entradas"]) + texto
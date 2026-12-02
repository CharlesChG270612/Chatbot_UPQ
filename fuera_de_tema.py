"""Agrega la intención «fuera_de_tema»: preguntas que NO son de la UPQ, para que el chat las rechace con amabilidad.

Uso:
    python fuera_de_tema.py
    python entrenar.py
Se puede ejecutar varias veces: no duplica nada.
"""
import pandas as pd

RUTA = "datos/corpus_upq.csv"
df = pd.read_csv(RUTA)
df = df[df.intencion != "fuera_de_tema"]

RESPUESTA = ("Esa pregunta no es sobre la UPQ, y yo solo puedo ayudarte con la Universidad Politécnica de Querétaro: carreras, admisión, costos, becas, "
             "calendario, estadías, servicio social, titulación, trámites, instalaciones y más. ¿Quieres preguntarme algo de eso?")

TEXTOS = [
    # clima, tiempo, tráfico
    "qué tal el clima hoy", "va a llover mañana", "cuál es la temperatura ahora", "cómo está el tráfico en la autopista", "qué hora es en tokio",
    # deportes y entretenimiento
    "quién ganó el partido de anoche", "resultado del clásico de fútbol", "cuándo juega la selección mexicana", "quién es el mejor jugador del mundo",
    "recomiéndame una película", "cuál es la mejor serie de netflix", "letra de una canción de bad bunny", "quién ganó el mundial", "cuándo sale el nuevo videojuego de zelda",
    # cocina y hogar
    "receta de pizza", "cómo se hace un pastel de chocolate", "cuánto tiempo se cuece el arroz", "cómo preparo tacos al pastor", "ideas para la cena de hoy",
    # compras y dinero
    "cuánto cuesta un iphone", "dónde compro una laptop barata", "precio del dólar hoy", "cómo invertir en bitcoin", "cuál es el mejor celular de 2026",
    # cultura general y geografía
    "capital de francia", "quién inventó la bombilla", "cuántos habitantes tiene china", "cuál es el río más largo del mundo", "quién escribió don quijote",
    # tareas y cálculo
    "cuánto es 15 por 3", "resuelve esta ecuación x al cuadrado menos 4", "explícame la fotosíntesis", "ayúdame con mi tarea de historia universal", "traduce esta frase al inglés",
    "cuál es la raíz cuadrada de 144", "dame un resumen de la revolución francesa",
    # operaciones y cálculos
    "cuánto es 1+1", "cuánto es 2+2", "cuánto es 10 entre 2", "cuánto es 7 por 8", "cuánto es 100 menos 35", "cuánto es la mitad de 50", "cuánto es el 20 por ciento de 300", "suma 15 más 27",
    "cuánto da 9 por 9", "resuelve 3x+2=11", "cuánto es la raíz de 81", "cuánto es 5 al cuadrado", "calcula 45 entre 3", "cuántos son 12 por 12",
    # programación general
    "cómo hago un ciclo for en python", "arréglame este código de javascript", "qué es una base de datos relacional", "cómo instalo windows 11",
    # salud, relaciones, consejos
    "tengo dolor de cabeza qué tomo", "cómo bajo de peso rápido", "consejos para conquistar a alguien", "cómo duermo mejor", "qué hago si me duele la espalda",
    # política y noticias
    "quién es el presidente de méxico", "cuándo son las próximas elecciones", "qué noticias hay hoy", "quién es el gobernador de jalisco",
    # otras instituciones
    "cómo entro a la unam", "carreras del tec de monterrey", "becas de la uaq", "horario del ipn", "cómo me inscribo a la universidad de guadalajara",
    # charla sin sentido, humor, otros
    "cuéntame un chiste", "cuál es el sentido de la vida", "eres inteligente", "qué opinas de la inteligencia artificial", "dime tu color favorito",
    "qué signo zodiacal soy", "hazme un poema de amor", "cuánto mide la torre eiffel", "dónde queda la playa más cercana", "recomiéndame un restaurante",
    "cómo llego al aeropuerto de la ciudad de méxico", "cuál es el mejor banco", "cómo saco mi licencia de conducir", "cómo pago el predial",
]
assert len(set(TEXTOS)) >= 60, len(set(TEXTOS))
nuevo = pd.DataFrame({"texto": list(dict.fromkeys(TEXTOS)), "intencion": "fuera_de_tema", "respuesta": RESPUESTA})
df = pd.concat([df, nuevo], ignore_index=True)
df.to_csv(RUTA, index=False, encoding="utf-8")
print(len(nuevo), "preguntas fuera de tema agregadas;", df.intencion.nunique(), "intenciones en total")

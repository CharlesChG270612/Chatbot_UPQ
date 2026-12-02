"""Amplía el corpus con preguntas sobre cada carrera, duración, horarios, fundación, modalidades y formación dual.

Uso (en este orden):
    python ampliar_corpus.py
    python entrenar.py
Se puede ejecutar varias veces: no duplica nada.
"""
import pandas as pd

RUTA = "datos/corpus_upq.csv"
df = pd.read_csv(RUTA)

NUEVAS = [
    "carrera_mecatronica", "carrera_automotriz", "carrera_manufactura", "carrera_ti", "carrera_datos_ia",
    "carrera_administracion", "carrera_comercio", "duracion_carreras", "horarios", "fundadores",
    "modalidades", "formacion_dual",
]

# ---------- Variantes que pasan a otra intención (para que no se contradigan) ----------
MOVIDAS = {
    "historia": ["quién fundó la upq", "quién creó la upq", "quien es el rector de la upq"],
    "vinculacion_industria": ["modelo de formación dual", "qué es la formación dual", "dual upq"],
}
for intencion, textos in MOVIDAS.items():
    df = df[~((df.intencion == intencion) & df.texto.isin(textos))]
df = df[~df.intencion.isin(NUEVAS)]


def agrega(intencion, respuesta, textos):
    textos = list(dict.fromkeys(textos))  # sin repetidos
    assert len(textos) >= 25, (intencion, len(textos))
    return pd.DataFrame({"texto": textos, "intencion": intencion, "respuesta": respuesta})


# ---------- Preguntas sobre cada carrera (plantillas x nombres con que la gente la llama) ----------
PLANTILLAS = [
    "qué es {c}", "de qué trata {c}", "qué se estudia en {c}", "cuál es el campo laboral de {c}",
    "perfil de egreso de {c}", "qué materias llevan en {c}", "plan de estudios de {c}", "háblame de {c}",
    "quiero información sobre {c}", "en qué trabaja un egresado de {c}", "qué hace un egresado de {c}",
    "me interesa {c}, cuéntame más", "qué aprendo en {c}", "vale la pena estudiar {c}",
    "qué perfil necesito para {c}", "qué salidas laborales tiene {c}", "qué puedo hacer al terminar {c}",
]


def carrera(intencion, respuesta, alias, extra=()):
    textos = [p.format(c=a) for a in alias for p in PLANTILLAS] + list(extra)
    return agrega(intencion, respuesta, textos)


R_MECA = (
    "La Ingeniería Mecatrónica combina mecánica, electrónica y programación para diseñar, controlar y automatizar máquinas y sistemas. "
    "Se aprende programación, control de sistemas y robótica. Campo laboral: diseño y mantenimiento de sistemas de manufactura automatizados, "
    "desarrollo de robots industriales y consultoría en automatización de procesos. Dura 3 años 4 meses (cuatrimestres), con estancias y estadías, "
    "y tiene modalidad presencial y mixta (sabatina). Consulta el plan de estudios en https://www.upq.mx.")
R_AUTO = (
    "La Ingeniería en Tecnología Automotriz forma profesionistas capaces de diseñar, analizar e impulsar el desarrollo tecnológico de productos, sistemas "
    "y componentes de la industria automotriz, y de desarrollar, implementar y validar nuevos sistemas a partir de las tendencias del mercado. "
    "Conviene tener bases de aritmética, física, química y álgebra. Dura 3 años 4 meses, con estancias, estadías y titulación inmediata. "
    "La UPQ cuenta con un Laboratorio de Vehículos Eléctricos. Plan de estudios en https://www.upq.mx.")
R_MANU = (
    "La Ingeniería en Manufactura Avanzada está orientada al diseño, la optimización y el control de procesos de manufactura. "
    "Sus egresados pueden trabajar en la industria automotriz, farmacéutica, alimenticia, agroindustrial y aeronáutica, o en consultoría, "
    "en puestos como supervisión, jefaturas, gerencias o direcciones. Tiene modalidad presencial y mixta (sabatina). "
    "Consulta el plan de estudios y la duración en https://www.upq.mx.")
R_TI = (
    "La Ingeniería en Tecnologías de la Información e Innovación Digital se enfoca en crear soluciones digitales: desarrollo de software y aplicaciones, "
    "bases de datos, redes y sistemas informáticos. Tiene modalidad presencial y mixta (sabatina), con estancias, estadías y vinculación con el Vórtice IT Clúster. "
    "Consulta el plan de estudios, el perfil de ingreso y el campo laboral en https://www.upq.mx.")
R_DATOS = (
    "La Ingeniería de Datos e Inteligencia Artificial forma profesionistas que recopilan datos de forma masiva, los almacenan y procesan en tiempo real, "
    "los organizan para crear valor en la toma de decisiones, construyen modelos predictivos, de clasificación o segmentación, y diseñan herramientas "
    "de visualización de la información. Dura 3 años 4 meses (cuatrimestres) y es una carrera muy relevante para Querétaro por la industria de data centers. "
    "Plan de estudios en https://www.upq.mx.")
R_ADMIN = (
    "La Licenciatura en Administración prepara para planear, organizar y dirigir los recursos de una empresa u organización: finanzas, personas, procesos y proyectos. "
    "Tiene modalidad presencial y mixta (sabatina), con estadías en empresas y Formación Dual. "
    "Consulta el plan de estudios, el perfil y el campo laboral en https://www.upq.mx.")
R_COM = (
    "La Licenciatura en Comercio Internacional y Aduanas prepara para operar el comercio exterior: logística, trámites aduanales y negocios internacionales. "
    "Como salida intermedia otorga el título de TSU en Procesos Logísticos. Tiene modalidad presencial y mixta (sabatina). "
    "Consulta el plan de estudios y el campo laboral en https://www.upq.mx.")

partes = [
    carrera("carrera_mecatronica", R_MECA, ["mecatrónica", "ingeniería mecatrónica", "la ingeniería en mecatrónica"],
            ["qué es la mecatrónica", "se programan robots en mecatrónica", "mecatronica upq", "ingenieria mecatronica que ven"]),
    carrera("carrera_automotriz", R_AUTO, ["tecnología automotriz", "ingeniería en tecnología automotriz", "la carrera automotriz"],
            ["estudiar autos en la upq", "hay carrera de carros eléctricos", "ingenieria automotriz upq", "laboratorio de vehículos eléctricos"]),
    carrera("carrera_manufactura", R_MANU, ["manufactura avanzada", "ingeniería en manufactura avanzada", "tecnologías de manufactura"],
            ["ingenieria en manufactura que ven", "manufactura upq", "carrera de procesos de manufactura"]),
    carrera("carrera_ti", R_TI, ["tecnologías de la información", "ingeniería en tecnologías de la información e innovación digital", "ingeniería en ti"],
            ["carrera de programación", "se programa en la upq", "hay carrera de sistemas computacionales", "carrera de software y redes"]),
    carrera("carrera_datos_ia", R_DATOS, ["ingeniería de datos", "datos e inteligencia artificial", "ingeniería en datos e inteligencia artificial", "inteligencia artificial"],
            ["hay carrera de inteligencia artificial", "carrera de ciencia de datos", "ingenieria en datos upq", "carrera de big data"]),
    carrera("carrera_administracion", R_ADMIN, ["administración", "la licenciatura en administración", "licenciatura en administración"],
            ["carrera de negocios y empresas", "licenciatura en administracion upq", "administracion de empresas en la upq"]),
    carrera("carrera_comercio", R_COM, ["comercio internacional", "comercio internacional y aduanas", "licenciatura en comercio internacional y aduanas", "aduanas"],
            ["carrera de comercio exterior", "tsu en procesos logísticos", "carrera de logística", "comercio internacional upq"]),
]

# ---------- Duración ----------
R_DUR = (
    "Las ingenierías de la UPQ en modalidad presencial duran 3 años 4 meses, en periodos cuatrimestrales, con estancias, estadías y titulación inmediata "
    "(así lo indica la UPQ para carreras como Tecnología Automotriz). Cada programa incluye un TSU como salida intermedia. "
    "Si estudias en modalidad mixta (clases sabatinas), confirma la duración de tu programa en la sección «Oferta académica» de https://www.upq.mx.")
ALIAS_DUR = ["mecatrónica", "tecnología automotriz", "manufactura avanzada", "tecnologías de la información", "ingeniería de datos",
             "administración", "comercio internacional"]
dur = [
    "cuánto dura la carrera", "cuántos años dura la ingeniería", "cuántos cuatrimestres son", "en cuánto tiempo termino la carrera",
    "duración de las carreras", "cuánto tiempo se estudia en la upq", "cuántos años dura una licenciatura en la upq", "cuánto dura el tsu",
    "duración de la ingeniería", "cuántos años de carrera son", "cuánto tardo en egresar", "cuántos cuatrimestres tiene la carrera",
    "cuanto dura la carrera en la upq", "tiempo para terminar la carrera", "cuántos años es la carrera", "cuánto dura la carrera sabatina",
] + [f"cuánto dura {a}" for a in ALIAS_DUR] + [f"cuántos años dura {a}" for a in ALIAS_DUR[:4]]
partes.append(agrega("duracion_carreras", R_DUR, dur))

# ---------- Horarios ----------
R_HOR = (
    "Los horarios de clases dependen de tu carrera, de la modalidad (presencial o mixta con clases sabatinas) y del cuatrimestre; se te asignan al inscribirte "
    "y los consultas en el sistema de la universidad con tu usuario y contraseña. Los horarios de admisión se avisan por correo. "
    "Para horarios de oficinas y servicios (Servicios Escolares, biblioteca, etc.) llama al 442 101 9000, escribe a recepcion@upq.mx o revisa https://www.upq.mx.")
hor = [
    "cuál es el horario de clases", "a qué hora entran a clases", "a qué hora salen de clases", "horarios de la upq", "horario de la universidad",
    "qué horario tienen las carreras", "las clases son en la mañana o en la tarde", "hay turno vespertino", "hay turno matutino",
    "horario de servicios escolares", "horario de la biblioteca", "a qué hora abre la universidad", "a qué hora cierra la upq", "cuántas horas de clase son al día",
    "horario de atención de la universidad", "puedo escoger mi horario", "cómo consulto mi horario", "dónde veo mi horario de clases",
    "horario de oficinas", "horario de recepción", "cuál es el horario de las clases sabatinas", "horarios de ingeniería",
    "cuándo son las clases", "horario escolar", "a que hora empieza la escuela",
]
partes.append(agrega("horarios", R_HOR, hor))

# ---------- Fundadores / creación ----------
R_FUN = (
    "La UPQ no tiene un fundador individual: es un organismo público descentralizado creado por el Gobierno del Estado de Querétaro. "
    "Su creación se autorizó en octubre de 2005 mediante un decreto publicado en el Periódico Oficial «La Sombra de Arteaga», durante la administración del "
    "gobernador Francisco Garrido Patrón, e inició actividades en 2006. En agosto de 2006 el Estado le donó un terreno de 200,000 m² (20 hectáreas) para sus instalaciones. "
    "Quiénes dirigen hoy la universidad (Rectoría y Junta Directiva) lo encuentras en https://www.upq.mx.")
fun = [
    "quiénes son los fundadores de la upq", "quién fundó la universidad politécnica", "quién creó la universidad", "quiénes fundaron la upq",
    "fundadores de la universidad", "quién es el fundador de la upq", "quién fue el primer rector", "quién es el rector", "quién es el rector de la upq",
    "quién dirige la universidad", "quién es el director de la upq", "quién es el rector actual", "quién hizo la upq", "por quién fue creada la upq",
    "quién inauguró la upq", "cuándo y quién creó la universidad", "qué gobernador creó la upq", "quién donó el terreno de la upq",
    "decreto de creación de la upq", "quién está al frente de la upq", "quiénes son las autoridades de la universidad", "quién manda en la upq",
    "creadores de la upq", "quién inició la universidad politécnica de querétaro", "quienes fundaron la universidad automotriz",
]
partes.append(agrega("fundadores", R_FUN, fun))

# ---------- Modalidades ----------
R_MOD = (
    "La UPQ ofrece modalidad presencial (escolarizada) en sus siete programas: Comercio Internacional y Aduanas, Administración, Mecatrónica, Tecnología Automotriz, "
    "Manufactura Avanzada, Tecnologías de la Información e Innovación Digital e Ingeniería de Datos e Inteligencia Artificial. "
    "En modalidad mixta (clases sabatinas) hay cinco: Comercio Internacional y Aduanas, Administración, Mecatrónica, Manufactura Avanzada y Tecnologías de la Información. "
    "Detalles en https://www.upq.mx.")
mod = [
    "hay clases los sábados", "carrera sabatina", "modalidad mixta", "qué es la modalidad mixta", "hay modalidad en línea", "carreras en modalidad sabatina",
    "puedo estudiar y trabajar a la vez", "qué carreras son sabatinas", "hay carrera los fines de semana", "modalidad presencial o mixta", "las clases son presenciales",
    "hay clases en línea", "qué modalidades tiene la upq", "estudiar los sábados", "modalidad escolarizada", "hay carreras para gente que trabaja",
    "la carrera de mecatrónica es sabatina", "hay ingeniería sabatina", "clases sabatinas en la upq", "es posible estudiar solo sábados",
    "la upq tiene sistema abierto", "carrera presencial", "se puede estudiar a distancia", "cuáles carreras tienen modalidad mixta", "modalidades de estudio",
]
partes.append(agrega("modalidades", R_MOD, mod))

# ---------- Formación Dual ----------
R_DUAL = (
    "La Formación Dual es un pilar del modelo educativo de la UPQ: combina el aprendizaje en el aula con prácticas en empresas, desde el segundo año según la información publicada. "
    "Se apoya en la vinculación con los clústeres industriales del estado (automotriz, aeroespacial y de tecnologías de la información). "
    "Pregunta por requisitos y empresas participantes en https://www.upq.mx.")
dual = [
    "qué es la formación dual", "modelo de formación dual", "cómo funciona la formación dual", "formación dual upq", "dual upq", "qué es el modelo dual",
    "puedo trabajar en una empresa mientras estudio", "cuándo empiezo las prácticas en empresas", "desde qué año hay prácticas", "estudiar y trabajar en empresa upq",
    "en qué consiste la dual", "la formación dual tiene pago", "me pagan en la formación dual", "requisitos para la formación dual", "qué empresas participan en la dual",
    "qué ventajas tiene la formación dual", "formación dual en ingeniería", "prácticas en empresas desde segundo año", "aprender en el aula y en la empresa",
    "educación dual en la upq", "sistema dual de estudios", "cómo entro a la formación dual", "dual en mecatrónica", "la dual es obligatoria", "qué es la dual",
]
partes.append(agrega("formacion_dual", R_DUAL, dual))

df = pd.concat([df] + partes, ignore_index=True)
df.to_csv(RUTA, index=False, encoding="utf-8")
print(df.intencion.value_counts().to_string())

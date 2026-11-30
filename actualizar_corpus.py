"""Agrega intenciones nuevas y actualiza respuestas en datos/corpus_upq.csv.

Uso:
    python actualizar_corpus.py
    python entrenar.py
"""
import pandas as pd

RUTA = "datos/corpus_upq.csv"
df = pd.read_csv(RUTA)

# ---------- 1. Respuestas actualizadas ----------
nuevas = {
    "oferta_educativa": (
        "Según la convocatoria de admisión 2026, la UPQ ofrece en modalidad presencial: Licenciatura en Comercio Internacional y Aduanas, "
        "Licenciatura en Administración, Ingeniería Mecatrónica, Ingeniería en Tecnología Automotriz, Ingeniería en Manufactura Avanzada, "
        "Ingeniería en Tecnologías de la Información e Innovación Digital e Ingeniería de Datos e Inteligencia Artificial. "
        "En modalidad mixta (clases sabatinas) hay cinco de ellos: Comercio Internacional y Aduanas, Administración, Mecatrónica, "
        "Manufactura Avanzada y Tecnologías de la Información. Cada programa incluye un Técnico Superior Universitario (TSU) como salida intermedia. "
        "Consulta la oferta vigente en https://www.upq.mx."),
    "admision": (
        "El proceso de admisión de la UPQ tiene estos pasos: 1) pre-registro en línea, 2) pago del proceso (15.93 UMA en la convocatoria 2026), "
        "3) envío de documentos escaneados en PDF a proceso.admision@upq.edu.mx (comprobante de pago, certificado o constancia de bachillerato, "
        "acta de nacimiento e identificación oficial) y 4) tres etapas obligatorias: curso introductorio, examen de habilidades del pensamiento y examen de conocimientos. "
        "Debes haber concluido el bachillerato antes de iniciar y no hay reembolsos. Las fechas cambian en cada convocatoria; consúltalas en https://www.upq.mx."),
    "costos": (
        "El proceso de admisión costó 15.93 UMA en la convocatoria 2026 (se paga con tarjeta desde el sistema de la universidad o con referencia bancaria; no hay reembolsos). "
        "La UPQ es una universidad pública, por lo que sus cuotas son accesibles. Los montos de inscripción, reinscripción y demás pagos se publican y actualizan "
        "en https://www.upq.mx o con el área de Servicios Escolares."),
    "calendario": (
        "Los periodos escolares de la UPQ son cuatrimestrales (el de nuevo ingreso 2026 fue septiembre-diciembre, con inicio de clases el 7 de septiembre de 2026). "
        "El calendario escolar completo, con inicio y fin de cuatrimestre, evaluaciones, vacaciones y días inhábiles, se descarga en https://www.upq.mx "
        "en la sección «Calendario Escolar» (Sitios de interés)."),
    "contacto": (
        "Teléfono: 442 101 9000. Correo de recepción: recepcion@upq.mx. Para dudas del proceso de admisión: proceso.admision@upq.edu.mx. "
        "Domicilio: Carretera Estatal 420 S/N, El Marqués, Querétaro, C.P. 76240. También hay directorio por área y redes sociales oficiales en https://www.upq.mx."),
    "ubicacion": (
        "La UPQ se ubica en Carretera Estatal 420 S/N, El Rosario, municipio de El Marqués, Querétaro, C.P. 76240. "
        "Puedes consultar el mapa y las indicaciones de llegada en https://www.upq.mx."),
    "ingles": (
        "Todos los programas de la UPQ incluyen la materia de inglés en su mapa curricular, desde Inglés I hasta Inglés IX. "
        "Puede requerirse un nivel mínimo para egresar o titularte; consulta el nivel exigido para tu programa y las opciones de certificación en https://www.upq.mx."),
}
for k, v in nuevas.items():
    df.loc[df.intencion == k, "respuesta"] = v


# ---------- 2. Intenciones nuevas ----------
def agrega(intencion, respuesta, textos):
    assert len(set(textos)) >= 25, (intencion, len(set(textos)))
    return pd.DataFrame({"texto": textos, "intencion": intencion, "respuesta": respuesta})


historia_r = (
    "La Universidad Politécnica de Querétaro (UPQ) es un organismo público descentralizado del Gobierno del Estado de Querétaro, creado por decreto "
    "publicado en el Periódico Oficial «La Sombra de Arteaga». En febrero de 2022 celebró 16 años de formar profesionales, por lo que inició "
    "actividades en 2006, y es la institución pública de nivel superior de más reciente creación en el estado. Es conocida como «la universidad automotriz»: "
    "se vincula con el Clúster Automotriz, el Aeroclúster y el Vórtice IT Clúster de Querétaro, y con empresas como Brose, Autoliv, ZF y Huawei. "
    "Para 2022 contaba con unos 4,700 egresados. Más información en https://www.upq.mx.")
historia = [
    "cuál es la historia de la upq", "historia de la universidad", "cuándo se fundó la upq", "en qué año se creó la universidad", "quién fundó la upq",
    "háblame de la historia de la universidad politécnica", "desde cuándo existe la upq", "cuántos años tiene la universidad", "cuándo abrió la upq",
    "antecedentes de la upq", "cómo surgió la universidad", "qué es la upq", "quiénes son la upq", "de qué trata la universidad politécnica de querétaro",
    "por qué la llaman universidad automotriz", "por que la upq es la universidad automotriz", "cuántos egresados tiene la upq", "aniversario de la upq",
    "historia upq", "cuando se creo la upq", "año de fundacion de la universidad", "origen de la universidad politecnica de queretaro",
    "es publica la upq", "la upq es una universidad publica o privada", "quién creó la upq", "que me puedes contar de la upq", "reseña histórica de la universidad",
    "cuéntame sobre la universidad", "sobre la upq", "acerca de la universidad", "quien es el rector de la upq",
]

reglamento_r = (
    "El marco jurídico de la UPQ incluye el Reglamento de Estudios de Profesional Asociado y Licenciaturas (que regula, entre otros temas, el ingreso), "
    "el Reglamento Interior del Organismo Descentralizado, el Código de Ética, el Código de Conducta y el Manual de Organización. "
    "Puedes consultar y descargar los documentos completos en https://www.upq.mx/marco-juridico/. Para dudas sobre faltas, calificaciones o bajas, "
    "revisa el reglamento de estudios o pregunta en Servicios Escolares.")
reglamento = [
    "dónde está el reglamento", "reglamento de la universidad", "reglamento escolar", "cuál es el reglamento de la upq", "reglamento de estudios",
    "reglamento para alumnos", "quiero leer el reglamento", "normas de la universidad", "reglas de la upq", "código de ética de la upq", "código de conducta",
    "marco jurídico de la universidad", "reglamento interior", "qué reglas tiene la universidad", "reglamento de estudiantes", "normatividad de la upq",
    "descargar el reglamento", "reglamento upq", "reglamento de profesional asociado y licenciatura", "dónde consulto la normatividad", "que dice el reglamento",
    "reglamento de faltas y asistencias", "reglamento de calificaciones", "reglas para los alumnos", "lineamientos de la universidad", "manual de organización de la upq",
    "reglamento academico", "en qué reglamento viene eso", "reglamento de la universidad politecnica", "donde encuentro el reglamento", "derechos y obligaciones de los alumnos",
]

vinc_r = (
    "La UPQ trabaja de cerca con la industria: tiene alianzas con el Clúster Automotriz de Querétaro, el Aeroclúster de Querétaro y el Vórtice IT Clúster, "
    "y con empresas como Brose, Autoliv, ZF y Huawei para transferencia de tecnología, pasantías y proyectos con alumnos. Con Brose se creó el Centro de "
    "Innovación y Desarrollo Automotriz, y la universidad impulsa el Modelo de Formación Dual y oficinas de representación de clústeres industriales. "
    "Consulta más en https://www.upq.mx.")
vinc = [
    "qué empresas tienen convenio con la upq", "vinculación con empresas", "la upq tiene alianzas con la industria", "modelo de formación dual", "qué es la formación dual",
    "convenios con la industria", "clúster automotriz y la upq", "trabajan con empresas", "empresas aliadas de la universidad", "centro de innovación automotriz",
    "hay bolsa de trabajo", "los egresados consiguen trabajo", "qué porcentaje de egresados tiene empleo", "empleabilidad de la upq", "con qué empresas colaboran",
    "alianzas de la upq con empresas", "upq y brose", "oficinas de los clusters", "pasantías en empresas", "convenio con huawei",
    "vinculacion con la industria", "como se relaciona la upq con las empresas", "salida laboral de los egresados", "tienen contacto con empresas automotrices", "dual upq",
    "que es el centro de innovacion y desarrollo automotriz", "los alumnos hacen practicas en empresas", "industria 4.0 en la upq", "empresas donde trabajan los egresados", "aeroclúster y la universidad",
]

posgrado_r = (
    "Según información publicada, la UPQ ofrece posgrados: Maestría en Sistemas Productivos e Industria 4.0 y Maestría en Ingeniería Administrativa. "
    "Revisa si hay convocatoria abierta, requisitos y fechas en https://www.upq.mx.")
posgrado = [
    "tienen maestría", "qué maestrías hay en la upq", "posgrados en la universidad", "maestría en industria 4.0", "maestría en ingeniería administrativa",
    "quiero estudiar una maestría", "hay posgrado", "cómo entro a la maestría", "requisitos para la maestría", "oferta de posgrado",
    "maestrias upq", "la upq tiene maestrias", "posgrado upq", "convocatoria de maestría", "estudiar maestria en la upq",
    "maestría en sistemas productivos", "hay doctorado", "cuánto cuesta la maestría", "cuándo abre la convocatoria de maestría", "después de la ingeniería puedo hacer maestría",
    "programas de posgrado", "especialidad o maestria en la upq", "que posgrados ofrece la universidad", "quiero hacer una maestria", "admision a maestria",
    "horarios de la maestría", "maestría para ingenieros", "hay maestrias en la universidad politecnica", "maestria industria 4.0 requisitos", "posgrados disponibles",
]

df = df[~df.intencion.isin(["historia", "reglamento", "vinculacion_industria", "posgrado"])]
df = pd.concat([
    df,
    agrega("historia", historia_r, historia),
    agrega("reglamento", reglamento_r, reglamento),
    agrega("vinculacion_industria", vinc_r, vinc),
    agrega("posgrado", posgrado_r, posgrado),
], ignore_index=True)
df.to_csv(RUTA, index=False, encoding="utf-8")
print(df.intencion.value_counts().to_string())
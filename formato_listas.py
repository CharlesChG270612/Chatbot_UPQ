"""Pone en formato de lista las respuestas sobre carreras y proceso de admisión.

Uso:  python formato_listas.py     (se puede ejecutar varias veces; ejecútalo después de ampliar_corpus.py si lo vuelves a correr)
En el texto, cada línea que empieza con «- » es una viñeta y cada línea que empieza con «1) » es un paso numerado.
"""
import pandas as pd

U = "https://www.upq.mx"

CORPUS = {
    "oferta_educativa": (
        "Según la convocatoria de admisión 2026, la UPQ ofrece siete programas en modalidad presencial:\n"
        "- Licenciatura en Comercio Internacional y Aduanas\n- Licenciatura en Administración\n- Ingeniería Mecatrónica\n"
        "- Ingeniería en Tecnología Automotriz\n- Ingeniería en Manufactura Avanzada\n"
        "- Ingeniería en Tecnologías de la Información e Innovación Digital\n- Ingeniería de Datos e Inteligencia Artificial\n"
        "En modalidad mixta (clases sabatinas) hay cinco de ellos: Comercio Internacional y Aduanas, Administración, Mecatrónica, Manufactura Avanzada y Tecnologías de la Información. "
        "Cada programa incluye un Técnico Superior Universitario (TSU) como salida intermedia. Pregúntame por cualquiera para conocer su perfil. "
        f"Consulta la oferta vigente en {U}."),
    "admision": (
        "El proceso de admisión de la UPQ tiene estos pasos:\n"
        "1) Pre-registro en línea.\n"
        "2) Pago del proceso: 15.93 UMA en la convocatoria 2026.\n"
        "3) Envío de documentos escaneados en PDF a proceso.admision@upq.edu.mx: comprobante de pago, certificado o constancia de bachillerato, acta de nacimiento e identificación oficial.\n"
        "4) Tres etapas obligatorias: curso introductorio, examen de habilidades del pensamiento y examen de conocimientos.\n"
        f"Debes haber concluido el bachillerato antes de iniciar y no hay reembolsos. Las fechas cambian en cada convocatoria; consúltalas en {U}."),
    "modalidades": (
        "La UPQ ofrece dos modalidades:\n"
        "- Presencial (escolarizada): los siete programas.\n"
        "- Mixta (clases sabatinas): Comercio Internacional y Aduanas, Administración, Mecatrónica, Manufactura Avanzada y Tecnologías de la Información.\n"
        f"Detalles en {U}."),
    "carrera_mecatronica": (
        "Ingeniería Mecatrónica:\n"
        "- Qué es: combina mecánica, electrónica y programación para diseñar, controlar y automatizar máquinas y sistemas.\n"
        "- Qué aprendes: programación, control de sistemas y robótica.\n"
        "- Campo laboral: diseño y mantenimiento de sistemas de manufactura automatizados, desarrollo de robots industriales y consultoría en automatización de procesos.\n"
        "- Duración: 3 años 4 meses (cuatrimestres), con estancias y estadías.\n"
        "- Modalidad: presencial y mixta (sabatina).\n"
        f"- Plan de estudios: {U}"),
    "carrera_automotriz": (
        "Ingeniería en Tecnología Automotriz:\n"
        "- Qué es: forma profesionistas que diseñan, analizan e impulsan el desarrollo tecnológico de productos, sistemas y componentes de la industria automotriz.\n"
        "- Qué haces: desarrollar, implementar y validar nuevos sistemas a partir de las tendencias del mercado.\n"
        "- Perfil de ingreso: bases de aritmética, física, química y álgebra, y manejo de TIC.\n"
        "- Duración: 3 años 4 meses, con estancias, estadías y titulación inmediata.\n"
        "- Infraestructura: Laboratorio de Vehículos Eléctricos.\n"
        "- Modalidad: presencial.\n"
        f"- Plan de estudios: {U}"),
    "carrera_manufactura": (
        "Ingeniería en Manufactura Avanzada:\n"
        "- Qué es: carrera orientada al diseño, la optimización y el control de procesos de manufactura.\n"
        "- Campo laboral: industria automotriz, farmacéutica, alimenticia, agroindustrial y aeronáutica, o consultoría.\n"
        "- Puestos: supervisión, jefaturas, gerencias o direcciones.\n"
        "- Modalidad: presencial y mixta (sabatina).\n"
        f"- Plan de estudios y duración: {U}"),
    "carrera_ti": (
        "Ingeniería en Tecnologías de la Información e Innovación Digital:\n"
        "- Qué es: se enfoca en crear soluciones digitales.\n"
        "- Qué aprendes: desarrollo de software y aplicaciones, bases de datos, redes y sistemas informáticos.\n"
        "- Vinculación: Vórtice IT Clúster, con estancias y estadías.\n"
        "- Modalidad: presencial y mixta (sabatina).\n"
        f"- Plan de estudios, perfil de ingreso y campo laboral: {U}"),
    "carrera_datos_ia": (
        "Ingeniería de Datos e Inteligencia Artificial:\n"
        "- Qué haces: recopilas datos de forma masiva, los almacenas y procesas en tiempo real, y los organizas para la toma de decisiones.\n"
        "- Qué construyes: modelos predictivos, de clasificación o segmentación y herramientas de visualización de la información.\n"
        "- Perfil de ingreso: entendimiento de la ciencia, manejo básico de herramientas ofimáticas e inteligencia emocional.\n"
        "- Duración: 3 años 4 meses (cuatrimestres).\n"
        "- Por qué es relevante: la industria de data centers en Querétaro.\n"
        "- Modalidad: presencial.\n"
        f"- Plan de estudios: {U}"),
    "carrera_administracion": (
        "Licenciatura en Administración:\n"
        "- Qué es: prepara para planear, organizar y dirigir los recursos de una empresa u organización: finanzas, personas, procesos y proyectos.\n"
        "- Modalidad: presencial y mixta (sabatina).\n"
        "- Prácticas: estadías en empresas y Formación Dual.\n"
        f"- Plan de estudios, perfil y campo laboral: {U}"),
    "carrera_comercio": (
        "Licenciatura en Comercio Internacional y Aduanas:\n"
        "- Qué es: prepara para operar el comercio exterior: logística, trámites aduanales y negocios internacionales.\n"
        "- Salida intermedia: TSU en Procesos Logísticos.\n"
        "- Modalidad: presencial y mixta (sabatina).\n"
        f"- Plan de estudios y campo laboral: {U}"),
}

FAQ = {
    "cuantas_carreras": (
        "En la convocatoria 2026 la UPQ ofrece siete programas.\nIngenierías:\n- Datos e Inteligencia Artificial\n- Tecnología Automotriz\n- Mecatrónica\n"
        "- Manufactura Avanzada\n- Tecnologías de la Información e Innovación Digital\nLicenciaturas:\n- Administración\n- Comercio Internacional y Aduanas"),
    "lista_ingenierias": (
        "Las ingenierías de la UPQ son:\n- Datos e Inteligencia Artificial\n- Tecnología Automotriz\n- Mecatrónica\n- Manufactura Avanzada\n"
        "- Tecnologías de la Información e Innovación Digital\nPregunta por cada una para conocer su perfil."),
    "lista_licenciaturas": (
        "Las licenciaturas de la UPQ son:\n- Administración\n- Comercio Internacional y Aduanas\nPregunta por cada una para conocer su perfil."),
    "curso_introductorio": (
        "El proceso de admisión tiene tres etapas obligatorias:\n1) Curso introductorio.\n2) Examen de habilidades del pensamiento.\n3) Examen de conocimientos.\n"
        "Las fechas y horarios se avisan por correo electrónico."),
    "correo_documentos": (
        "Envía tus documentos escaneados en PDF a proceso.admision@upq.edu.mx:\n- Comprobante de pago\n- Certificado o constancia de bachillerato\n"
        "- Acta de nacimiento\n- Identificación oficial"),
    "procesos_admision": (
        "La UPQ abre varios procesos de admisión al año (por ejemplo, primero, segundo y tercero en 2025). En cada convocatoria se publican:\n"
        f"- Fechas de pre-registro\n- Fechas de los exámenes\n- Fecha de resultados\nConsúltalas en {U}."),
}

c = pd.read_csv("datos/corpus_upq.csv")
for intencion, texto in CORPUS.items():
    assert (c.intencion == intencion).any(), intencion
    c.loc[c.intencion == intencion, "respuesta"] = texto
c.to_csv("datos/corpus_upq.csv", index=False, encoding="utf-8")

f = pd.read_csv("datos/faq_upq.csv")
for tema, texto in FAQ.items():
    assert (f.tema == tema).any(), tema
    f.loc[f.tema == tema, "respuesta"] = texto
f.to_csv("datos/faq_upq.csv", index=False, encoding="utf-8")
print(len(CORPUS), "respuestas del corpus y", len(FAQ), "preguntas frecuentes en formato de lista")
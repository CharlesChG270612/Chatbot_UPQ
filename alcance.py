"""Filtro de alcance: el chat solo contesta preguntas relacionadas con la UPQ.

Combina dos señales:
  1) vocabulario de la universidad (palabras «fuertes»: UPQ, carrera, beca, inscripción...; y «débiles»: horario, costo, dónde está...).
  2) lo que predice el clasificador (la clase `fuera_de_tema` y su confianza).
"""
import re

from utils import limpiar_texto

FUERTE = re.compile(
    r"\b(upq|universidad\w*|politecnic\w*|polo|poli|rector\w*|campus|carrera\w*|ingenieri\w*|licenciatura\w*|cuatrimestre\w*|tsu|estadia\w*|estancia\w*|"
    r"servicio social|titul\w*|inscri\w*|reinscri\w*|admision|admitid\w*|aspirante\w*|beca\w*|alumn\w*|estudiante\w*|egres\w*|matricula|kardex|credencial|"
    r"reglamento\w*|tutor\w*|posgrado|maestria\w*|doctorado|calendario|materias|mecatronic\w*|automotriz|manufactura|inteligencia artificial|aduana\w*|"
    r"comercio internacional|administracion|formacion dual|fundador\w*|fundo|fundaron|convocatoria|colegiatura|constancia|bolsa de trabajo|"
    r"movilidad|competencias|tecnologias de la informacion|ciencia de datos)\b")

DEBIL = re.compile(
    r"\b(donde (esta|queda|se ubica)|ubicacion|direccion|telefono|correo|contacto|horario\w*|costo\w*|cuanto (cuesta|cobran|se paga|dura)|pago\w*|"
    r"cuotas?|duracion|requisito\w*|documento\w*|ficha|examen\w*|fechas?|vacaciones|ingles|idioma\w*|biblioteca|cafeteria|laboratorio\w*|dual|"
    r"sabado\w*|sabatin\w*|turno\w*|numero|informes?|ingreso|promedio|prepa|bachillerato|seleccion|propedeutic\w*|apoyo\w*|"
    r"descuento\w*|financier\w*|calificacion\w*|puente|residencia|practicas|carta|cedula|bilingue|frances|aleman|areas|historial|ahi|"
    r"baja|tramite\w*|certificado\w*|escolar\w*|libros|prestamo\w*|canchas|gimnasio|comedor|servicio medico|seguro|culturales|talleres|computo|estacionamiento|"
    r"conducta|normatividad|cluster\w*|pasantias|convenio\w*|huawei|posgrados|modalidad\w*|escuela|aula|"
    r"instalacion\w*|infraestructura|pagar|parcialidad\w*|wifi|internet|uniforme\w*|edificio\w*|salon\w*|maestros|profesores|docentes|titulado\w*|egresado\w*|clases?|semestre\w*|inician|inicia|inicio|regresamos|vacacional\w*|festivo|deportiv\w*|vinculacion|periodo\w*|programas)\b")

CONFIANZA_VOCABULARIO_DEBIL = 0.45


def vocabulario(texto: str) -> tuple[bool, bool]:
    t = limpiar_texto(texto)
    return bool(FUERTE.search(t)), bool(DEBIL.search(t))


def en_alcance(texto: str, intencion: str, confianza: float) -> bool:
    """True si la pregunta se puede contestar; False si hay que decir que no es sobre la UPQ."""
    if intencion in ("saludo", "despedida"):
        return True
    if intencion == "fuera_de_tema":
        return False
    fuerte, debil = vocabulario(texto)
    if fuerte:
        return True
    if debil:
        return confianza >= CONFIANZA_VOCABULARIO_DEBIL
    return False  # sin ninguna palabra de la UPQ no se contesta, aunque el modelo tenga confianza
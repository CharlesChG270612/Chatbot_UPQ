"""Mapa pequeño de la UPQ para el chat (teselas de OpenStreetMap, sin API ni llaves)."""
import base64
import math
from functools import lru_cache
from pathlib import Path

LAT, LON = 20.5468, -100.2750   # Universidad Politécnica de Querétaro, El Rosario, El Marqués
ZOOM = 16
ALTO = 230                       # alto del mapa en px
TEMAS_CON_MAPA = {"como_llegar", "campus_tamano"}   # preguntas frecuentes que muestran el mapa de ubicación
TEMAS_CON_PLANO = {"instalaciones", "talleres_labs", "biblioteca", "cafeteria", "deportes", "rectoria"}   # ... y las que muestran el plano del campus
INTENCIONES_CON_PLANO = {"servicios_campus"}
PLANO = Path(__file__).parent / "assets" / "mapa_instalaciones.jpg"


def _posicion():
    n = 2 ** ZOOM
    x = (LON + 180) / 360 * n
    y = (1 - math.asinh(math.tan(math.radians(LAT))) / math.pi) / 2 * n
    tx, ty = int(x), int(y)
    # píxel del marcador dentro de la rejilla de 5 x 3 teselas (columnas tx-2..tx+2, filas ty-1..ty+1)
    return tx, ty, (x - (tx - 2)) * 256, (y - (ty - 1)) * 256


def css() -> str:
    _, _, px, py = _posicion()
    return f".mapa{{height:{ALTO}px;}} .mapa .tiles{{transform:translate(-{px:.1f}px,-{py:.1f}px);}}"


def html() -> str:
    tx, ty, _, _ = _posicion()
    imgs = "".join(
        f'<img src="https://tile.openstreetmap.org/{ZOOM}/{tx + dx}/{ty + dy}.png" alt="" loading="lazy">'
        for dy in (-1, 0, 1) for dx in (-2, -1, 0, 1, 2)
    )
    osm = f"https://www.openstreetmap.org/?mlat={LAT}&mlon={LON}#map=17/{LAT}/{LON}"
    ruta = f"https://www.google.com/maps/dir/?api=1&destination={LAT},{LON}"
    return (
        f'<div class="mapa" role="img" aria-label="Mapa de la ubicación de la UPQ"><div class="tiles">{imgs}</div><div class="pin">📍</div>'
        f'<div class="barra"><a href="{ruta}" target="_blank" rel="noopener">Cómo llegar</a>'
        f'<a href="{osm}" target="_blank" rel="noopener">Ver mapa</a></div>'
        '<span class="credito">© OpenStreetMap</span></div>'
    )


@lru_cache(maxsize=1)
def _plano_uri() -> str:
    return "data:image/jpeg;base64," + base64.b64encode(PLANO.read_bytes()).decode()


def plano_html() -> str:
    """Plano de las instalaciones del campus (assets/mapa_instalaciones.jpg)."""
    if not PLANO.exists():
        return ""
    return (f'<figure class="plano"><img src="{_plano_uri()}" alt="Mapa de las instalaciones de la UPQ">'
            '<figcaption>Mapa de las instalaciones de la UPQ</figcaption></figure>')
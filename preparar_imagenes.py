"""Prepara las imágenes nuevas: fondos claro/oscuro y los personajes que hablan.

1. Guarda en esta carpeta (junto a app.py) las tres imágenes con estos nombres:
     fondo_claro.webp        (dibujo de día de la UPQ)
     fondo_oscuro.webp       (dibujo de noche de la UPQ)
     personajes_nuevos.webp  (Polo y Poli con audífonos, lado a lado)
2. Ejecuta:  python preparar_imagenes.py
Crea en assets/: fondo_claro.jpg, fondo_oscuro.jpg, polo_cuerpo.jpg, poli_cuerpo.jpg,
                 polo_avatar.jpg, poli_avatar.jpg
(Las coordenadas son para personajes_nuevos.webp de 1376 x 768 px.)
"""
from pathlib import Path
from PIL import Image

RAIZ = Path(__file__).parent
SALIDA = RAIZ / "assets"
SALIDA.mkdir(exist_ok=True)

# ---- Fondos: se reducen a 1600 px de ancho para que la página cargue rápido ----
for origen, destino in (("fondo_claro.webp", "fondo_claro.jpg"), ("fondo_oscuro.webp", "fondo_oscuro.jpg")):
    im = Image.open(RAIZ / origen).convert("RGB")
    im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.save(SALIDA / destino, quality=80, optimize=True, progressive=True)
    print("creado", SALIDA / destino, im.size)

# ---- Personajes: (izquierda, arriba, derecha, abajo, ancho_final) ----
im = Image.open(RAIZ / "personajes_nuevos.webp").convert("RGB")
RECORTES = {
    "polo_cuerpo.jpg": (60, 0, 630, 768, 420),      # Polo de cuerpo completo
    "poli_cuerpo.jpg": (700, 0, 1270, 768, 420),    # Poli de cuerpo completo (sin el sello)
    "polo_avatar.jpg": (155, 15, 525, 385, 256),    # cara de Polo
    "poli_avatar.jpg": (880, 25, 1250, 395, 256),   # cara de Poli
}
for nombre, (x0, y0, x1, y1, ancho) in RECORTES.items():
    c = im.crop((x0, y0, x1, y1))
    c = c.resize((ancho, round(c.height * ancho / c.width)), Image.LANCZOS)
    c.save(SALIDA / nombre, quality=88, optimize=True)
    print("creado", SALIDA / nombre, c.size)

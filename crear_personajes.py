"""Dibuja a Polo y Poli de cuerpo completo (estilo de la ilustración con audífonos y chamarra).

Uso:  python crear_personajes.py
Crea en assets/: polo_cuerpo.svg, poli_cuerpo.svg, polo_avatar.svg y poli_avatar.svg
"""
import math
import random
from pathlib import Path

A = Path(__file__).parent / "assets"
FUR, FUR_D, FUR_L = "#4A9ED8", "#2B6AAA", "#8AD0F5"
JAC, JAC_D = "#2F6DA8", "#1B3F6E"
CREMA, CREMA_D = "#EBD9B4", "#A89466"

DEFS = f'''<defs>
  <radialGradient id="pelo" cx=".4" cy=".32" r=".8"><stop offset="0" stop-color="#86CCF4"/><stop offset=".5" stop-color="{FUR}"/><stop offset="1" stop-color="#2C6DB0"/></radialGradient>
  <linearGradient id="pico" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD960"/><stop offset="1" stop-color="#E39A1B"/></linearGradient>
  <radialGradient id="iris" cx=".5" cy=".4" r=".6"><stop offset="0" stop-color="#6CC0F4"/><stop offset="1" stop-color="#1C4C85"/></radialGradient>
  <linearGradient id="chamarra" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3A7DBD"/><stop offset="1" stop-color="#25588F"/></linearGradient>
  <pattern id="textura" width="12" height="10" patternUnits="userSpaceOnUse"><path d="M0 8 Q6 0 12 8" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="1.6"/><path d="M-6 3 Q0 -4 6 3 M6 3 Q12 -4 18 3" fill="none" stroke="#123E73" stroke-opacity=".14" stroke-width="1.4"/></pattern>
  <pattern id="tejido" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6 L6 0" stroke="#fff" stroke-opacity=".07" stroke-width="1"/></pattern>
  <filter id="sombra" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#0A1B3A" flood-opacity=".35"/></filter>
</defs>'''


def plumas(cx, cy, rx, ry, n, largo, seed, a0=0, a1=360, color=FUR, borde=FUR_D):
    """Penachos de plumas alrededor de una elipse (da el aspecto esponjado)."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        t = math.radians(a0 + (a1 - a0) * i / n + rnd.uniform(-3, 3))
        x, y = cx + rx * math.cos(t), cy + ry * math.sin(t)
        dx, dy = math.cos(t) / rx, math.sin(t) / ry
        ang = math.degrees(math.atan2(dx, -dy))
        L = largo * rnd.uniform(.75, 1.2)
        w = L * .46
        out.append(f'<path transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})" d="M{-w:.1f} 2 Q{-w * 1.25:.1f} {-L * .6:.1f} 0 {-L:.1f} Q{w * 1.25:.1f} {-L * .6:.1f} {w:.1f} 2 Z" fill="{color}" stroke="{borde}" stroke-width=".9"/>')
    return "".join(out)


def pluma_larga(x, y, ang, L, ancho, color=FUR):
    return (f'<g transform="translate({x} {y}) rotate({ang})">'
            f'<path d="M0 0 Q{-ancho} {-L * .45:.1f} {ancho * .2:.1f} {-L} Q{ancho * 1.1:.1f} {-L * .5:.1f} 0 0 Z" fill="{color}" stroke="{FUR_D}" stroke-width="1.6"/>'
            f'<path d="M0 -2 Q{ancho * .15:.1f} {-L * .5:.1f} {ancho * .2:.1f} {-L * .92:.1f}" fill="none" stroke="{FUR_L}" stroke-width="2" stroke-linecap="round"/>'
            f'<path d="M{-ancho * .2:.1f} {-L * .3:.1f} l{-ancho * .5:.1f} {-L * .1:.1f} M{ancho * .1:.1f} {-L * .4:.1f} l{ancho * .5:.1f} {-L * .1:.1f} M{-ancho * .1:.1f} {-L * .6:.1f} l{-ancho * .4:.1f} {-L * .08:.1f}" stroke="{FUR_D}" stroke-width="1.2" opacity=".6"/></g>')


def mano_pelo(cx, cy, rx=24, ry=20, dedos=0, ang0=0, seed=1):
    g = f'<g filter="url(#sombra)">'
    if dedos:
        for k in range(dedos):
            a = ang0 + (k - (dedos - 1) / 2) * 24
            g += (f'<g transform="translate({cx} {cy}) rotate({a})"><ellipse cx="0" cy="{-ry - 18}" rx="11" ry="23" fill="url(#pelo)" stroke="{FUR_D}" stroke-width="2"/>'
                  f'<ellipse cx="0" cy="{-ry - 18}" rx="11" ry="23" fill="url(#textura)"/></g>')
    g += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#pelo)" stroke="{FUR_D}" stroke-width="2"/>'
    g += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#textura)"/>'
    g += plumas(cx, cy, rx, ry, 14, 6, seed, 20, 340) + '</g>'
    return g


def ojo(x, y, mira=3, pestanas=False, grande=1.0):
    r = grande
    s = (f'<g transform="translate({x} {y}) scale({r})">'
         f'<ellipse cx="0" cy="0" rx="17" ry="21" fill="#fff" stroke="#17365F" stroke-width="2.6"/>'
         f'<circle cx="{mira}" cy="2" r="14" fill="url(#iris)"/><circle cx="{mira}" cy="2" r="7" fill="#0A1630"/>'
         f'<circle cx="{mira + 4.5}" cy="-4" r="4.2" fill="#fff"/><circle cx="{mira - 3}" cy="6" r="2" fill="#fff" opacity=".9"/>'
         f'<path d="M-17 -5 Q0 -26 17 -5" fill="none" stroke="#17365F" stroke-width="4" stroke-linecap="round"/></g>')
    if pestanas:
        s += (f'<g transform="translate({x} {y}) scale({r})" stroke="#0A1630" stroke-width="2.6" stroke-linecap="round" fill="none">'
              '<path d="M-17 -6 L-26 -10 M-16 -11 L-23 -18 M-11 -17 L-15 -25"/><path d="M17 -6 L25 -9"/></g>')
    return s


def pico_abierto(escala=1.0):
    return (f'<g transform="translate(0 28) scale({escala})">'
            '<path d="M-26 30 Q4 74 36 28 Q34 62 6 68 Q-22 62 -26 30 Z" fill="url(#pico)" stroke="#B26C0E" stroke-width="2.5" stroke-linejoin="round"/>'
            '<path d="M-22 18 Q6 30 34 14 Q34 46 6 56 Q-18 48 -22 18 Z" fill="#7A1F2E"/>'
            '<ellipse cx="6" cy="46" rx="15" ry="8" fill="#E8697A"/>'
            '<path d="M-34 6 Q2 -16 44 4 Q46 28 20 40 Q-18 34 -34 6 Z" fill="url(#pico)" stroke="#B26C0E" stroke-width="2.5" stroke-linejoin="round"/>'
            '<ellipse cx="2" cy="4" rx="16" ry="4" fill="#FFF0A8" opacity=".8" transform="rotate(-8 2 4)"/>'
            '<ellipse cx="-16" cy="12" rx="3" ry="2" fill="#B26C0E"/></g>')


def audifonos(inclina=0):
    lado = lambda s: (f'<g transform="translate({s * 88} 14)"><ellipse rx="16" ry="28" fill="#4A4F58" stroke="#A0A6AE" stroke-width="3.2"/>'
                      f'<ellipse rx="8.5" ry="18" fill="#2B2F36"/><rect x="{-2.5 + (3 if s < 0 else -3)}" y="-11" width="5" height="22" rx="2.5" fill="#35E0F2"/></g>')
    return ('<g>'
            '<path d="M-88 4 Q-94 -96 0 -98 Q94 -96 88 4" fill="none" stroke="#5E646C" stroke-width="12" stroke-linecap="round"/>'
            '<path d="M-88 4 Q-94 -96 0 -98 Q94 -96 88 4" fill="none" stroke="#A8AEB6" stroke-width="7" stroke-linecap="round"/>'
            + lado(-1) + lado(1) +
            '<path d="M84 40 Q80 74 40 72" fill="none" stroke="#3A3F46" stroke-width="5" stroke-linecap="round"/>'
            '<ellipse cx="35" cy="72" rx="10" ry="6" fill="#2A2E34" stroke="#8E949C" stroke-width="1.5"/></g>')


def cabeza(poli=False, giro=0):
    cresta = ""
    if poli:
        for x, y, a, L, w in ((-26, -64, -38, 62, 20), (-4, -70, -8, 74, 22), (14, -66, 18, 56, 18)):
            cresta += pluma_larga(x, y, a, L, w)
    else:
        for x, y, a, L, w in ((-34, -60, -56, 82, 24), (-12, -68, -22, 100, 26), (14, -68, 14, 98, 26), (36, -60, 46, 80, 22)):
            cresta += pluma_larga(x, y, a, L, w)
    moño = ""
    if poli:
        moño = ('<g transform="translate(46 -70) rotate(8)" stroke="#8E1626" stroke-width="2.4" stroke-linejoin="round">'
                '<path d="M0 0 Q-34 -34 -44 -4 Q-36 26 0 0 Z" fill="#E03A32"/><path d="M0 0 Q34 -38 48 -6 Q38 28 0 0 Z" fill="#E8483C"/>'
                '<path d="M-30 -8 Q-24 -16 -14 -12 M20 -14 Q30 -20 38 -12" fill="none" stroke="#FF8F7C" stroke-width="2.4" stroke-linecap="round"/>'
                '<circle r="9" fill="#C92B2B"/></g>')
    ojos = (ojo(-32, -6, 3, True, 1.05) + ojo(30, -8, 3, True, 1.05)) if poli else (ojo(-31, -8, 3) + ojo(29, -10, 3))
    cejas = ('<path d="M-52 -34 Q-32 -46 -12 -36 M14 -38 Q34 -48 54 -36" fill="none" stroke="#1F4F86" stroke-width="4.5" stroke-linecap="round"/>')
    return (f'<g transform="translate(150 150) rotate({giro})">'
            + cresta + plumas(0, 0, 80, 72, 46, 13, 11, 0, 360) +
            '<ellipse cx="0" cy="0" rx="80" ry="72" fill="url(#pelo)" stroke="#2B6AAA" stroke-width="2.4"/>'
            '<ellipse cx="0" cy="0" rx="80" ry="72" fill="url(#textura)"/>'
            '<ellipse cx="-52" cy="30" rx="22" ry="16" fill="#8AD0F5" opacity=".35"/><ellipse cx="56" cy="30" rx="22" ry="16" fill="#8AD0F5" opacity=".35"/>'
            + cejas + ojos + pico_abierto(1.0) + audifonos() + moño + '</g>')


def chamarra_base():
    return (f'<path d="M92 268 Q150 248 208 268 L214 402 Q150 414 86 402 Z" fill="url(#chamarra)" stroke="{JAC_D}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<path d="M92 268 Q150 248 208 268 L214 402 Q150 414 86 402 Z" fill="url(#tejido)"/>'
            f'<path d="M132 262 L168 262 L172 406 L128 406 Z" fill="{CREMA}" stroke="{CREMA_D}" stroke-width="2"/>'
            f'<path d="M116 256 Q150 290 184 256 L184 270 Q150 304 116 270 Z" fill="{JAC}" stroke="{JAC_D}" stroke-width="2"/>'
            f'<path d="M120 266 Q150 296 180 266" fill="none" stroke="{CREMA}" stroke-width="3"/>'
            f'<rect x="84" y="392" width="132" height="22" rx="6" fill="#244F82" stroke="{JAC_D}" stroke-width="2.4"/>'
            f'<path d="M86 399 H214 M86 406 H214" stroke="{CREMA}" stroke-width="3"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="3.6" fill="#8793A3" stroke="#3C4756" stroke-width="1.2"/>' for x in (124, 176) for y in (300, 332, 364)))


def tenis(x, espejo=1):
    return (f'<g transform="translate({x} 542) scale({espejo} 1)" filter="url(#sombra)">'
            '<path d="M-22 0 L20 0 Q32 14 28 28 L-26 28 Q-30 10 -22 0 Z" fill="#fff" stroke="#233461" stroke-width="2.6" stroke-linejoin="round"/>'
            '<path d="M-26 28 Q-30 14 -20 10 L-4 12 Q-2 22 -6 28 Z" fill="#D8362E"/>'
            '<path d="M-6 6 L8 10 M-8 12 L6 16" stroke="#D8362E" stroke-width="2.2" stroke-linecap="round"/>'
            '<rect x="-28" y="26" width="58" height="8" rx="4" fill="#E9E4EE" stroke="#233461" stroke-width="2.2"/></g>')


def polo():
    brazo_sup = f'<path d="M204 276 L244 322" stroke="{CREMA_D}" stroke-width="40" stroke-linecap="round"/><path d="M204 276 L244 322" stroke="{CREMA}" stroke-width="35" stroke-linecap="round"/>'
    antebrazo = f'<path d="M244 322 L254 248" stroke="{CREMA_D}" stroke-width="40" stroke-linecap="round"/><path d="M244 322 L254 248" stroke="{CREMA}" stroke-width="35" stroke-linecap="round"/>'
    puño_der = (f'<g transform="translate(255 242) rotate(6)"><rect x="-21" y="-12" width="42" height="26" rx="6" fill="#244F82" stroke="{JAC_D}" stroke-width="2.4"/>'
                f'<path d="M-21 -4 H21 M-21 4 H21" stroke="{CREMA}" stroke-width="3"/></g>')
    brazo_izq = (f'<path d="M98 274 Q66 296 62 352 L60 374 L98 380 L102 352 Q106 312 110 284 Z" fill="{CREMA}" stroke="{CREMA_D}" stroke-width="2.4" stroke-linejoin="round"/>'
                 f'<g transform="translate(80 378) rotate(6)"><rect x="-22" y="-8" width="44" height="26" rx="6" fill="#244F82" stroke="{JAC_D}" stroke-width="2.4"/><path d="M-22 0 H22 M-22 8 H22" stroke="{CREMA}" stroke-width="3"/></g>')
    parche = (f'<g transform="translate(188 322)"><text text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="46" '
              f'fill="#D4342C" stroke="{CREMA}" stroke-width="5" paint-order="stroke" stroke-linejoin="round">P</text></g>')
    bolsillo = f'<path d="M102 366 L136 344" stroke="{CREMA}" stroke-width="6" stroke-linecap="round"/><path d="M102 366 L136 344" stroke="{CREMA_D}" stroke-width="1.5" stroke-linecap="round" transform="translate(0 4)"/>'
    pierna = lambda x: (f'<path d="M{x} 398 L{x + 52} 398 L{x + 50} 472 L{x + 44} 548 L{x + 8} 548 L{x + 4} 472 Z" fill="#9B7248" stroke="#5E4222" stroke-width="2.6" stroke-linejoin="round"/>'
                        f'<path d="M{x + 14} 420 Q{x + 22} 450 {x + 18} 480 M{x + 40} 430 Q{x + 36} 460 {x + 40} 490" stroke="#6E4E2B" stroke-width="2" fill="none" opacity=".55"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -44 300 644">{DEFS}
<ellipse cx="150" cy="588" rx="86" ry="9" fill="#06142E" opacity=".3"/>
{pierna(100)}{pierna(148)}
<ellipse cx="150" cy="404" rx="38" ry="18" fill="url(#pelo)" stroke="{FUR_D}" stroke-width="2"/>{plumas(150, 404, 38, 18, 14, 7, 4, 10, 170)}
{tenis(124)}{tenis(176, -1)}
{brazo_sup}{antebrazo}
{chamarra_base()}{parche}{bolsillo}
{brazo_izq}
{mano_pelo(80, 408, 25, 21, 0, 0, 3)}
{puño_der}{mano_pelo(256, 214, 23, 19, 4, 0, 5)}
<ellipse cx="150" cy="262" rx="40" ry="22" fill="url(#pelo)" stroke="{FUR_D}" stroke-width="2"/>
{cabeza(False, 2)}
</svg>'''


def poli():
    cola = "".join(pluma_larga(214, 440, a, L, 16, "#3F8FCB") for a, L in ((40, 70), (62, 60), (22, 78)))
    manga_i = f'<path d="M98 274 Q74 300 78 340 Q94 368 134 358 L134 336 Q112 332 108 306 Q108 290 112 280 Z" fill="{CREMA}" stroke="{CREMA_D}" stroke-width="2.4" stroke-linejoin="round"/>'
    manga_d = f'<path d="M202 274 Q226 300 222 340 Q206 368 166 358 L166 336 Q188 332 192 306 Q192 290 188 280 Z" fill="{CREMA}" stroke="{CREMA_D}" stroke-width="2.4" stroke-linejoin="round"/>'
    puños = (f'<g transform="translate(120 352) rotate(-18)"><rect x="-22" y="-12" width="44" height="26" rx="6" fill="#244F82" stroke="{JAC_D}" stroke-width="2.4"/><path d="M-22 -4 H22 M-22 4 H22" stroke="{CREMA}" stroke-width="3"/></g>'
             f'<g transform="translate(180 352) rotate(18)"><rect x="-22" y="-12" width="44" height="26" rx="6" fill="#244F82" stroke="{JAC_D}" stroke-width="2.4"/><path d="M-22 -4 H22 M-22 4 H22" stroke="{CREMA}" stroke-width="3"/></g>')
    corazon = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 14 C-22 -2 -14 -22 0 -10 C14 -22 22 -2 0 14 Z" fill="#E03A32" stroke="{CREMA}" stroke-width="3.4" paint-order="stroke" stroke-linejoin="round"/>'
                               '<path d="M-8 -6 Q-5 -11 0 -9" fill="none" stroke="#FF9B8A" stroke-width="2" stroke-linecap="round"/></g>')
    pierna = lambda x: (f'<path d="M{x} 398 L{x + 50} 398 L{x + 46} 470 L{x + 40} 548 L{x + 10} 548 L{x + 4} 470 Z" fill="url(#pelo)" stroke="{FUR_D}" stroke-width="2.4" stroke-linejoin="round"/>'
                        f'<path d="M{x} 398 L{x + 50} 398 L{x + 46} 470 L{x + 40} 548 L{x + 10} 548 L{x + 4} 470 Z" fill="url(#textura)"/>'
                        + plumas(x + 25, 470, 25, 74, 22, 8, x, 100, 260))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -44 300 644">{DEFS}
<ellipse cx="150" cy="588" rx="86" ry="9" fill="#06142E" opacity=".3"/>
{cola}
{pierna(102)}{pierna(148)}
<ellipse cx="150" cy="410" rx="42" ry="20" fill="url(#pelo)" stroke="{FUR_D}" stroke-width="2"/>{plumas(150, 410, 42, 20, 16, 8, 8, 0, 180)}
{tenis(126)}{tenis(174, -1)}
{chamarra_base()}{corazon(112, 326, 1.0)}{corazon(186, 304, .8)}
{manga_i}{manga_d}{puños}
{mano_pelo(144, 366, 24, 18, 0, 0, 6)}{mano_pelo(160, 372, 24, 18, 0, 0, 7)}
<ellipse cx="150" cy="262" rx="40" ry="22" fill="url(#pelo)" stroke="{FUR_D}" stroke-width="2"/>
{cabeza(True, -5)}
</svg>'''


def avatar(svg: str) -> str:
    """Recorta el SVG de cuerpo completo a la cara y le pone un fondo turquesa."""
    svg = svg.replace('viewBox="0 -44 300 644"', 'viewBox="52 36 196 196"')
    fondo = ('<linearGradient id="fondoav" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B7FB0"/><stop offset="1" stop-color="#35D3E6"/></linearGradient>'
             '</defs><rect x="40" y="20" width="230" height="230" fill="url(#fondoav)"/>')
    return svg.replace("</defs>", fondo, 1)


if __name__ == "__main__":
    A.mkdir(exist_ok=True)
    cuerpos = {"polo": polo(), "poli": poli()}
    for nombre, svg in cuerpos.items():
        (A / f"{nombre}_cuerpo.svg").write_text(svg, encoding="utf-8")
        (A / f"{nombre}_avatar.svg").write_text(avatar(svg), encoding="utf-8")
    print("Listo: polo_cuerpo.svg, poli_cuerpo.svg, polo_avatar.svg y poli_avatar.svg en assets/")
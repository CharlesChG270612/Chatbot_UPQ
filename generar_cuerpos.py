"""Genera assets/polo_cuerpo.svg y assets/poli_cuerpo.svg (cuerpo completo) a partir de los avatares.

Uso:  python generar_cuerpos.py
"""
import re
from pathlib import Path
A = Path(__file__).parent / "assets"

def partes(nombre):
    s = (A / f"{nombre}_avatar.svg").read_text(encoding="utf-8")
    defs = re.search(r"<defs>.*?</defs>", s, re.S).group(0)
    defs = re.sub(r'<linearGradient id="fondo".*?</linearGradient>\s*', "", defs, flags=re.S)
    cresta = re.search(r"<!-- plumas de la cresta -->.*?(?=<!-- cuerpo)", s, re.S).group(0)
    cabeza = re.search(r"<!-- cabeza -->.*?(?=</svg>)", s, re.S).group(0)
    return defs, cresta, cabeza

SOMBRA = '<ellipse cx="120" cy="410" rx="72" ry="7" fill="#000" opacity=".2"/>'
CABEZA_T = 'transform="translate(120 100) scale(1.12) translate(-100 -92)"'

def tenis(x, espejo=False):
    # zapatilla blanca con punta y detalle rojos
    return f'''<g transform="translate({x} 0)">
  <path d="M0 380 Q-4 402 10 406 L40 406 Q46 396 36 382 Z" fill="#fff" stroke="#2B2F63" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M0 392 Q-3 402 10 406 L22 406 Q20 396 12 392 Z" fill="#E8283C"/>
  <rect x="-2" y="404" width="44" height="6" rx="3" fill="#E9E4F2" stroke="#2B2F63" stroke-width="2"/>
  <path d="M12 384 L28 388 M10 390 L26 394" stroke="#E8283C" stroke-width="2" stroke-linecap="round"/>
</g>'''

def mano(cx, cy, giro):
    # mano azul abierta: tres dedos que salen de la palma (giro = 1 derecha, -1 izquierda)
    d = giro
    dedos = "".join(
        f'<ellipse cx="{cx + d*17}" cy="{cy + dy}" rx="9" ry="5" transform="rotate({d*ang} {cx + d*17} {cy + dy})"/>'
        for dy, ang in ((-9, -28), (0, 0), (9, 28))
    )
    return (f'<g stroke="#13318F" stroke-width="2.5" stroke-linejoin="round" fill="#2152E8">{dedos}'
            f'<ellipse cx="{cx}" cy="{cy}" rx="13" ry="13"/></g>')

def polo():
    defs, cresta, cabeza = partes("polo")
    cuerpo = f'''
  {SOMBRA}
  <!-- piernas -->
  <path d="M80 272 L119 272 L115 384 L87 384 Z" fill="#232E66" stroke="#151D45" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M121 272 L160 272 L153 384 L125 384 Z" fill="#232E66" stroke="#151D45" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M84 290 L90 380" stroke="#fff" stroke-width="3" opacity=".7"/><path d="M156 290 L150 380" stroke="#fff" stroke-width="3" opacity=".7"/>
  {tenis(77)}{tenis(123)}
  <!-- brazo relajado -->
  <path d="M72 164 Q52 176 50 218 L50 258 L74 258 L78 218 Q80 190 80 172 Z" fill="#F4E9E4" stroke="#1B2A5C" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="49" y="252" width="26" height="12" rx="3" fill="#1B2A5C"/>
  <ellipse cx="62" cy="276" rx="12" ry="12" fill="#2152E8" stroke="#13318F" stroke-width="2.5"/>
  <!-- torso: chamarra universitaria -->
  <path d="M68 160 Q120 138 172 160 L166 276 Q120 288 74 276 Z" fill="#1B2A5C" stroke="#111A3D" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M74 262 Q120 274 166 262 L166 276 Q120 288 74 276 Z" fill="#fff"/>
  <path d="M74 268 Q120 280 166 268" fill="none" stroke="#1B2A5C" stroke-width="3"/>
  <ellipse cx="120" cy="152" rx="26" ry="13" fill="#2152E8"/>
  <path d="M90 154 Q120 178 150 154 L150 164 Q120 188 90 164 Z" fill="#fff"/>
  <circle cx="146" cy="214" r="15" fill="#E8503A"/>
  <text x="146" y="220.5" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="19" text-anchor="middle" fill="#fff">P</text>
  <path d="M120 188 L120 262" stroke="#fff" stroke-width="2.5" opacity=".5"/>
  <!-- brazo que señala al chat -->
  <path d="M164 170 Q188 176 200 160" fill="none" stroke="#1B2A5C" stroke-width="30" stroke-linecap="round"/>
  <path d="M164 170 Q188 176 200 160" fill="none" stroke="#F4E9E4" stroke-width="24" stroke-linecap="round"/>
  <path d="M186 174 L194 165" stroke="#1B2A5C" stroke-width="7"/>
  {mano(208, 154, 1)}
'''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 420">{defs}{cuerpo}<g {CABEZA_T}>{cresta}{cabeza}</g></svg>'

def poli():
    defs, cresta, cabeza = partes("poli")
    cuerpo = f'''
  {SOMBRA}
  <!-- piernas anchas -->
  <path d="M76 272 L119 272 L117 384 L68 384 Z" fill="#3B2B33" stroke="#241A20" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M121 272 L164 272 L172 384 L123 384 Z" fill="#3B2B33" stroke="#241A20" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M80 280 L74 380" stroke="#E03A5B" stroke-width="3" opacity=".8"/><path d="M160 280 L166 380" stroke="#E03A5B" stroke-width="3" opacity=".8"/>
  {tenis(70)}{tenis(128)}
  <!-- brazo relajado (derecha) -->
  <path d="M168 164 Q188 176 190 218 L190 258 L166 258 L162 218 Q160 190 160 172 Z" fill="#F7F1EE" stroke="#C9BDB8" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M176 175 Q184 215 180 256" fill="none" stroke="#E03A5B" stroke-width="3"/>
  <rect x="165" y="252" width="26" height="12" rx="3" fill="#E03A5B"/>
  <ellipse cx="178" cy="276" rx="12" ry="12" fill="#2152E8" stroke="#13318F" stroke-width="2.5"/>
  <!-- torso: chamarra blanca con rayas -->
  <path d="M68 160 Q120 138 172 160 L166 276 Q120 288 74 276 Z" fill="#F7F1EE" stroke="#C9BDB8" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M74 262 Q120 274 166 262 L166 276 Q120 288 74 276 Z" fill="#E03A5B"/>
  <path d="M100 176 L120 276 L140 176 Z" fill="#1B2A5C"/>
  <path d="M68 160 Q120 138 172 160" fill="none" stroke="#E03A5B" stroke-width="6"/>
  <path d="M86 232 c-5-8-17-4-13 5 3 5 13 12 13 12 s10-7 13-12 c4-9-8-13-13-5z" fill="#E03A5B"/>
  <ellipse cx="120" cy="152" rx="26" ry="13" fill="#2152E8"/>
  <path d="M90 154 Q120 178 150 154 L150 164 Q120 188 90 164 Z" fill="#E03A5B"/>
  <!-- brazo que señala al chat (izquierda) -->
  <path d="M76 170 Q52 176 40 160" fill="none" stroke="#C9BDB8" stroke-width="30" stroke-linecap="round"/>
  <path d="M76 170 Q52 176 40 160" fill="none" stroke="#F7F1EE" stroke-width="24" stroke-linecap="round"/>
  <path d="M62 168 Q54 172 46 164" fill="none" stroke="#E03A5B" stroke-width="3"/>
  <path d="M54 174 L46 165" stroke="#E03A5B" stroke-width="7"/>
  {mano(32, 154, -1)}
'''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 420">{defs}{cuerpo}<g {CABEZA_T}>{cresta}{cabeza}</g></svg>'

(A / "polo_cuerpo.svg").write_text(polo(), encoding="utf-8")
(A / "poli_cuerpo.svg").write_text(poli(), encoding="utf-8")

print("Listo: assets/polo_cuerpo.svg y assets/poli_cuerpo.svg")
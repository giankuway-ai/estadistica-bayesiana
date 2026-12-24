"""Los indicadores de la repo, contados de los archivos: genera numeros*.svg (portada) y avance*.svg (más allá del sílabo). Uso: python3 scripts/graficos/numeros.py"""
import json, re
from pathlib import Path
from temas import CAPITULOS, TOTAL

RAIZ = Path(__file__).parents[2]
MAT = RAIZ / 'material'
TXT, GRIS, EJE, FONDO, CAJA = '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'


def lee(patron):
    return [p.read_text(encoding='utf-8') for p in sorted(MAT.glob(patron))]


def cuenta():
    retos = [json.loads(x) for x in lee('0?-*/trabajo/retos.json')]
    avance = []
    for i, cap in enumerate(CAPITULOS, 1):
        ts = [x for r in cap[3] for x in r[3]]
        avance.append((cap[1] if i < 7 else f'{i}. {cap[1]}', cap[0], sum(bool(x[4]) for x in ts), len(ts)))
    assert sum(a[3] for a in avance) == TOTAL
    return {
        'practica': sum(len(re.findall(r'(?m)^### ', x)) for x in lee('0?-*/practica-resuelta.md')),
        'pasos': sum(len(p) for r in retos for p in r.values()),
        'libros': sum(len(set(re.findall(r'\{([GL]\d+\.\d+)\}', x))) for x in lee('0?-*/trabajo/libros-fuente.md')),
        'casos': sum(len(re.findall(r'(?m)^## \d+\. ', (MAT / 'mas-alla' / f'{f}.md').read_text(encoding='utf-8')))
                     for f in ('diseno-de-experimentos', 'ab-cuando-algo-falla', 'machine-learning-bayesiano', 'series-de-tiempo-bayesianas')),
        'avance': avance}


def t(x, y, s, c=TXT, f=15, b=False, a='start'):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{f}" text-anchor="{a}"{" font-weight=\"700\"" if b else ""}>{s}</text>'


def barra(x, y, w, h, parte, col):
    lleno = max(w * parte, h) if parte else 0
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{EJE}"/><rect x="{x}" y="{y}" width="{lleno:.1f}" height="{h}" rx="{h/2}" fill="{col}"/>'


def guarda(archivo, w, h, titulo, cuerpo):
    (RAIZ / 'assets' / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n<title>{titulo}</title>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(cuerpo) + '\n</svg>\n', encoding='utf-8')


K = cuenta()
HECHOS = sum(a[2] for a in K['avance'])
PCT = round(100 * HECHOS / TOTAL)
TARJETAS = [(K['practica'], 'preguntas de práctica', 'resueltas paso a paso', '#4ade80'), (K['pasos'], 'pasos para practicar', 'en «Resolverla yo»', '#22d3ee'),
            (K['libros'], 'ejercicios de libros', 'resueltos y citados', '#c084fc'), (K['casos'], 'casos en R', 'con enfoque bayesiano', '#facc15')]
ALT = f"{K['practica']} preguntas de práctica resueltas, {K['pasos']} pasos para practicar, {K['libros']} ejercicios de libros, {K['casos']} casos en R, y {HECHOS} de {TOTAL} temas más allá del sílabo con material"


def numeros(archivo, w, cols, cw):
    s = []
    for i, (n, a, b, col) in enumerate(TARJETAS):
        x, y = 20 + (i % cols) * (cw + 16), 20 + (i // cols) * 126
        s.append(f'<rect x="{x}" y="{y}" width="{cw}" height="110" rx="12" fill="{CAJA}"/>' + t(x + 16, y + 48, n, col, 38, True) + t(x + 16, y + 74, a, TXT, 15, True) + t(x + 16, y + 95, b, GRIS, 14))
    y = 20 + -(-len(TARJETAS) // cols) * 126 + 14
    s.append(t(20, y, 'Más allá del sílabo', TXT, 15, True) + t(w - 20, y, f'{HECHOS} de {TOTAL} temas ({PCT} %)', TXT, 15, True, 'end') + barra(20, y + 14, w - 40, 14, HECHOS / TOTAL, '#58a6ff'))
    s.append(t(20, y + 52, 'temas que ya tienen algún material aquí', GRIS, 14))
    guarda(archivo, w, y + 72, ALT, s)


def avance(archivo, w, xb):
    s = [t(20, 38, 'Cuánto del mapa ya tiene material', TXT, 19, True), t(20, 62, f'{HECHOS} de {TOTAL} temas ({PCT} %)', GRIS, 15)]
    y = 98
    for nombre, col, h, n in K['avance']:
        if xb: s.append(t(20, y, nombre, TXT, 15) + barra(xb, y - 11, w - xb - 100, 13, h / n, col) + t(w - 20, y, f'{h} de {n}', TXT, 15, True, 'end')); y += 34
        else: s.append(t(20, y, nombre, TXT, 15) + t(w - 20, y, f'{h} de {n}', TXT, 15, True, 'end') + barra(20, y + 10, w - 40, 11, h / n, col)); y += 48
    guarda(archivo, w, y - 4, 'Temas con material en cada bloque: ' + ', '.join(f'{a[0]}, {a[2]} de {a[3]}' for a in K['avance']), s)


numeros('numeros.svg', 900, 4, 203); numeros('numeros-celular.svg', 440, 2, 192)
avance('avance.svg', 900, 250); avance('avance-celular.svg', 440, 0)

# la portada y la página del mapa llevan el texto alternativo con las cifras
for f, marca, img, alt, va in ((RAIZ / 'README.md', 'numeros', 'assets/numeros', ALT, 'material/mas-alla/README.md#cuánto-hay-hecho'), (MAT / 'mas-alla/README.md', 'avance', '../../assets/avance', f'{HECHOS} de {TOTAL} temas del mapa ya tienen material, por bloque', '')):
    doc, n = re.subn(rf'(<!-- {marca} -->\n).*?(<!-- /{marca} -->)', lambda m: m[1] + (f'<a href="{va}">\n' if va else '') + f'<picture>\n<source media="(max-width: 600px)" srcset="{img}-celular.svg">\n<img src="{img}.svg" width="100%" alt="{alt}">\n</picture>\n' + ('</a>\n' if va else '') + m[2], f.read_text(encoding='utf-8'), flags=re.S)
    assert n == 1, f
    f.write_text(doc, encoding='utf-8')
print(ALT); print([(a[0], a[2], a[3]) for a in K['avance']])

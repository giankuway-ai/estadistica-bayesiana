"""Cuánto hay para estudiar, contado de los archivos: temas del profesor, extra para leer aquí y extra solo enlazado, por capítulo.
Genera inventario*.svg y las secciones «Cuánto hay para estudiar». Uso: python3 scripts/graficos/inventario.py"""
import re
from pathlib import Path
from temas import CAPITULOS, TOTAL, TOTAL_VISTO, VISTO
from frontera import GRUPOS, fichas     # al importarlo, vuelve a dibujar los papers

RAIZ = Path(__file__).parents[2]
TXT, GRIS, FONDO, CAJA = '#e6edf3', '#a3acb7', '#0d1117', '#161b22'
PROFE, AQUI, FUERA, PAPER = '#4ade80', '#60a5fa', '#8b949e', '#c084fc'
PAGINAS = {'diseno-de-experimentos': 'diseño de experimentos', 'ab-cuando-algo-falla': 'pruebas A/B que fallan', 'machine-learning-bayesiano': 'machine learning', 'series-de-tiempo-bayesianas': 'series de tiempo',
           'bayes-experimentos-no-parametrica': 'prueba A/B y Mann-Whitney'}
REL = 'https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/'

FILAS = []      # (número, nombre, del profesor, para leer aquí, solo enlazado, material extra)
SOLO_EJ = LIBRE = 0
for i, cap in enumerate(CAPITULOS, 1):
    ts = [x for r in cap[3] for x in r[3]]
    aqui = [x[4] for x in ts if x[4]]
    SOLO_EJ += sum(isinstance(h, int) for h in aqui)
    LIBRE += sum(not x[4] and any(r[0] in 'GB' for r in x[3]) for x in ts)
    assert all(x[3] for x in ts), 'hay un tema sin fuente'
    mat = []
    if i <= 6:
        d = VISTO[i][0]
        n = len(set(re.findall(r'\{([GL]\d+\.\d+)\}', (RAIZ / f'material/{d}/trabajo/libros-fuente.md').read_text(encoding='utf-8'))))
        mat.append(f'[{n} ejercicios de libros]({REL}bayesiana-libros-{d}.html)')
    for h in dict.fromkeys(str(h).split('#')[0] for h in aqui if isinstance(h, str)):
        if h.startswith('http'): mat.append(f"[tema extra: {h.split('-')[-1][:-5].upper()}]({h})")
        else: mat.append(f'[casos en R: {PAGINAS[h[:-3]]}](material/mas-alla/{h})')
    FILAS.append((i, cap[1].split('. ')[-1], len(VISTO[i][1]) if i <= 6 else 0, len(aqui), len(ts) - len(aqui), ' · '.join(mat)))
LEER, ENLACE = sum(f[3] for f in FILAS), sum(f[4] for f in FILAS)
assert LEER + ENLACE == TOTAL and sum(f[2] for f in FILAS) == TOTAL_VISTO
TODO = TOTAL + TOTAL_VISTO
# papers distintos de la línea de tiempo: algunos salen en dos fichas, y una ficha junta dos («Blundell; Gal»)
PAPERS = {(p[0], q.strip(' ◆◇')) for _, _, lineas in GRUPOS for n in lineas for e in fichas(n) for p in e for q in p[1].split(';')}
ANIOS = f'de {min(PAPERS)[0]} a {max(PAPERS)[0]}'
ALT = f'{TODO} temas en {len(FILAS)} capítulos: {TOTAL_VISTO} del profesor, {LEER} extra para leer aquí y {ENLACE} extra con enlace a su fuente. ' + '; '.join(f'{f[1]}: {f[2]}, {f[3]} y {f[4]}' for f in FILAS) + f'. Aparte, {len(PAPERS)} papers {ANIOS}'


def t(x, y, s, c=TXT, f=15, b=False, a='start'):
    return f'<text x="{x:g}" y="{y}" fill="{c}" font-size="{f}" text-anchor="{a}"{" font-weight=\"700\"" if b else ""}>{s}</text>'


def tramo(x, y, w, h, n, col):
    hueco = col == FUERA
    return (f'<rect x="{x+1:.1f}" y="{y+1}" width="{w-2:.1f}" height="{h-2}" rx="4" fill="{CAJA if hueco else col}"' + (f' stroke="{col}" stroke-width="1.5" stroke-dasharray="4 3"' if hueco else '') + '/>'
            + t(x + w / 2, y + h / 2 + 5, n, TXT if hueco else FONDO, 14, True, 'middle'))


parte = lambda n: f'{100 * n / TODO:.0f} % del total'
KPIS = [(len(FILAS), 'capítulos', '6 del curso, 5 nuevos', TXT), (TODO, 'temas', 'para estudiar', TXT), (TOTAL_VISTO, 'del profesor', parte(TOTAL_VISTO), PROFE),
        (LEER, 'para leer aquí', parte(LEER), AQUI), (ENLACE, 'con enlace', parte(ENLACE), FUERA), (len(PAPERS), 'papers', ANIOS, PAPER)]


def dibuja(archivo, w, cel):
    s = []
    for i, (n, a, b, col) in enumerate(KPIS):
        if cel: cw = 195 if i < 2 else 126; x, y = (20 + i * 205, 20) if i < 2 else (20 + (i - 2) * 137, 132)
        else: cw = 160 if i == 0 else 132; x, y = 20 if i == 0 else 188 + (i - 1) * 140, 20
        if cel and i == 5:      # en el celular, los papers van en una franja propia
            s.append(f'<rect x="20" y="244" width="400" height="62" rx="12" fill="{CAJA}"/>' + t(34, 287, n, col, 36, True) + t(92, 271, a, TXT, 14, True) + t(92, 291, b, GRIS, 13)); continue
        s.append(f'<rect x="{x}" y="{y}" width="{cw}" height="102" rx="12" fill="{CAJA}"' + (f' stroke="{col}" stroke-width="1.5" stroke-dasharray="4 3"' if col == FUERA else '') + '/>'
                 + t(x + 14, y + 44, n, TXT if col == FUERA else col, 36, True) + t(x + 14, y + 69, a, TXT, 14, True) + t(x + 14, y + 89, b, GRIS, 13))
    y = 342 if cel else 156
    x0 = 20 if cel else 250
    esc = (w - x0 - (20 if cel else 70)) / max(sum(f[2:5]) for f in FILAS)
    for i, nom, *ns, _ in FILAS:
        if i in (1, 7):
            y += 0 if i == 1 else 16
            s.append(t(20, y, 'Capítulos del curso' if i == 1 else 'Capítulos nuevos, que el curso no tiene', GRIS, 14, True)); y += 14
        if cel: s.append(t(20, y + 14, f'{i}. {nom}') + t(w - 20, y + 14, f'{sum(ns)} temas', GRIS, 14, a='end')); y += 22
        else: s.append(t(20, y + 19, f'{i}. {nom}') + t(w - 20, y + 19, sum(ns), GRIS, 15, True, 'end'))
        x = x0
        for n, col in zip(ns, (PROFE, AQUI, FUERA)):
            if n: s.append(tramo(x, y, n * esc, 26, n, col)); x += n * esc
        y += 40 if cel else 34
    (RAIZ / 'assets' / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {y+8}" font-family="system-ui,sans-serif">\n<title>{ALT}</title>\n'
        f'<rect width="{w}" height="{y+8}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(s) + '\n</svg>\n', encoding='utf-8')


dibuja('inventario.svg', 900, False); dibuja('inventario-celular.svg', 440, True)


def figura(pre, va):
    return f'<a href="{va}">\n<picture>\n<source media="(max-width: 600px)" srcset="{pre}-celular.svg">\n<img src="{pre}.svg" width="100%" alt="{ALT}">\n</picture>\n</a>'


NOTA = f"""- **Del profesor ({TOTAL_VISTO}):** lo que enseña en sus seis capítulos. Es lo primero.
- **Extra, para leer aquí ({LEER}):** {LEER - SOLO_EJ} tienen explicación o casos en R; los otros {SOLO_EJ}, por ahora, solo ejercicios resueltos.
- **Extra, con enlace a su fuente ({ENLACE}):** aquí está la pregunta que responde y en qué libro o paper estudiarlo. En {LIBRE}, al menos un libro se lee gratis y completo; en los demás suele ser una vista previa.
- **[Papers](PAG_PAPERS) ({len(PAPERS)}):** los de la línea de tiempo, cada uno con su enlace. Van aparte: no se suman a los {TODO} temas.
"""
TABLA = '| Capítulo | Material extra para leer aquí |\n|---|---|\n' + '\n'.join(f'| {f[0]}. {f[1]} | {f[5] or "todavía nada"} |' for f in FILAS)
PORTADA = figura('assets/inventario', 'material/mas-alla/README.md#los-108-temas') + f"""

{NOTA.replace('PAG_PAPERS', '#papers')}
<details>
<summary><b>Qué material extra hay en cada capítulo</b></summary>

{TABLA}

</details>
"""
for f, txt in ((RAIZ / 'README.md', PORTADA), (RAIZ / 'material/mas-alla/README.md', figura('../../assets/inventario', '#los-108-temas') + '\n\n' + NOTA.replace('PAG_PAPERS', '../../README.md#papers'))):
    doc, n = re.subn(r'(<!-- inventario -->\n).*?(<!-- /inventario -->)', lambda m: m[1] + txt + m[2], f.read_text(encoding='utf-8'), flags=re.S)
    assert n == 1, f
    f.write_text(doc, encoding='utf-8')
print(ALT, NOTA, TABLA, sep='\n')

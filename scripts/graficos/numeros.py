"""Los indicadores de la repo, contados de los archivos: genera numeros*.svg y embudo*.svg (portada) y avance*.svg (más allá del sílabo). Uso: python3 scripts/graficos/numeros.py"""
import json, re
from pathlib import Path
from temas import CAPITULOS, TOTAL

RAIZ = Path(__file__).parents[2]
MAT = RAIZ / 'material'
TXT, GRIS, EJE, FONDO, CAJA = '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'


# preguntas de cada hoja del profesor (practica.pdf): la meta de la práctica resuelta
HOJAS = {'01': 17, '02': 33, '03': 16, '04': 26, '05': 4, '06': 11}
NIVELES = [('tema extra', '#facc15'), ('caso en R', '#c084fc'), ('solo ejercicios', '#5b8def')]


def nivel(hecho):
    """0 tema extra, 1 caso en R, 2 solo ejercicios de libro, None sin material."""
    return None if not hecho else 0 if str(hecho).startswith('http') else 1 if isinstance(hecho, str) else 2


def cuenta():
    abiertas = re.findall(r'(?m)^- \[ \] \*\*Capítulo (\d), (.+?)\.\*\*', (RAIZ / 'planes/dudas-para-el-profesor.md').read_text(encoding='utf-8'))
    caps = []
    for d in sorted(MAT.glob('0[1-6]-*')):
        c = d.name[:2]
        sol = re.findall(r'(?m)^### \d+\. Pregunta (\d+)([a-z]?)', (d / 'practica-resuelta.md').read_text(encoding='utf-8'))
        assert {int(n) for n, _ in sol} == set(range(1, HOJAS[c] + 1)), ('faltan preguntas', d.name)
        dudas = [re.match(r'(\d+)([a-z]?)', x.split('pregunta ')[1]).groups() for k, x in abiertas if int(k) == int(c) and 'práctica, pregunta' in x]
        # una duda sin letra toca toda la pregunta; con letra, solo esa parte (si la solución está partida)
        con = {(n, l) for n, l in sol for dn, dl in dudas if n == dn and (not dl or not l or l == dl)}
        caps.append({'n': int(c), 'dir': d.name, 'hoja': HOJAS[c], 'sol': len(sol), 'con': len(con),
                     'pasos': sum(map(len, json.loads((d / 'trabajo/retos.json').read_text(encoding='utf-8')).values())),
                     'libros': len(set(re.findall(r'\{([GL]\d+\.\d+)\}', (d / 'trabajo/libros-fuente.md').read_text(encoding='utf-8'))))})
    avance = []
    for i, cap in enumerate(CAPITULOS, 1):
        ns = [nivel(x[4]) for r in cap[3] for x in r[3]]
        avance.append((cap[1] if i < 7 else f'{i}. {cap[1]}', cap[0], [ns.count(k) for k in range(3)], len(ns)))
    assert sum(a[3] for a in avance) == TOTAL
    casos = sum(len(re.findall(r'(?m)^## \d+\. ', (MAT / 'mas-alla' / f'{f}.md').read_text(encoding='utf-8')))
                for f in ('diseno-de-experimentos', 'ab-cuando-algo-falla', 'machine-learning-bayesiano', 'series-de-tiempo-bayesianas'))
    citas = lambda patron: {c for p in MAT.glob(patron) for c in re.findall(r'\{([GLKYN]\d+\.\d+)\}', p.read_text(encoding='utf-8'))}
    en_temas = len(citas('mas-alla/trabajo/tema-*-fuente.md') - citas('0?-*/trabajo/libros-fuente.md'))
    return caps, avance, casos, len(abiertas), en_temas


def t(x, y, s, c=TXT, f=15, b=False, a='start'):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{f}" text-anchor="{a}"{" font-weight=\"700\"" if b else ""}>{s}</text>'


def barra(x, y, w, h, partes, total):
    """Barra con un tramo por nivel: (cantidad, color)."""
    s, x0 = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{EJE}"/>', x
    for n, col in partes:
        if n: s += f'<rect x="{x0:.1f}" y="{y}" width="{w*n/total:.1f}" height="{h}" rx="3" fill="{col}"/>'; x0 += w * n / total
    return s


def guarda(archivo, w, h, titulo, cuerpo):
    (RAIZ / 'assets' / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n<title>{titulo}</title>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(cuerpo) + '\n</svg>\n', encoding='utf-8')


CAPS, AVANCE, CASOS, DUDAS, EN_TEMAS = cuenta()
suma = lambda k: sum(c[k] for c in CAPS)
HOJA, SOL, FIRMES = suma('hoja'), suma('sol'), suma('sol') - suma('con')
NIV = [sum(a[2][k] for a in AVANCE) for k in range(3)]
HECHOS = sum(NIV)
pct = lambda a, b: f'{int(100 * a / b)} %'      # hacia abajo: 100 % solo si está todo
KPIS = [('Práctica del profesor', pct(HOJA, HOJA), [f'{HOJA} de {HOJA} preguntas', 'resueltas paso a paso'], [(HOJA, '#4ade80')], HOJA, '#4ade80'),
        ('Soluciones sin dudas', pct(FIRMES, SOL), [f'{FIRMES} de {SOL} soluciones', f'{SOL - FIRMES} esperan al profesor'], [(FIRMES, '#22d3ee')], SOL, '#22d3ee'),
        ('Más allá del sílabo', pct(HECHOS, TOTAL), [f'{HECHOS} de {TOTAL} temas empezados', f'{NIV[0]} con tema extra completo'], list(zip(NIV, [o for _, o in NIVELES])), TOTAL, '#c084fc')]
CIFRAS = [(suma('pasos'), 'pasos en «Resolverla yo»'), (suma('libros'), 'ejercicios de libros'), (CASOS, 'casos en R')]
ALT = '; '.join(f'{a}: {b}, {c[0]}, {c[1]}' for a, b, c, *_ in KPIS) + '. Además, ' + ', '.join(f'{n} {x}' for n, x in CIFRAS)


def numeros(archivo, w, cel):
    s, cw = [], w - 40 if cel else 276
    for i, (nom, p, (a, b), partes, total, col) in enumerate(KPIS):
        x, y = (20, 20 + i * 166) if cel else (20 + i * 292, 20)
        s.append(f'<rect x="{x}" y="{y}" width="{cw}" height="152" rx="12" fill="{CAJA}"/>' + t(x + 18, y + 30, nom, TXT, 16, True) + t(x + 18, y + 76, p, col, 40, True)
                 + barra(x + 18, y + 90, cw - 36, 10, partes, total) + t(x + 18, y + 122, a, TXT, 15) + t(x + 18, y + 142, b, GRIS, 14))
    y = 20 + (3 * 166 if cel else 166) + 14
    for i, (n, x) in enumerate(CIFRAS):
        xx, yy = (20, y + i * 26) if cel else (38 + i * 292, y)
        s.append(f'<text x="{xx}" y="{yy}" fill="{GRIS}" font-size="15"><tspan fill="{TXT}" font-weight="700">{n}</tspan> {x}</text>')
    guarda(archivo, w, y + (2 * 26 if cel else 0) + 20, ALT, s)


def avance(archivo, w, xb):
    s = [t(20, 38, 'Cuánto del mapa ya tiene material', TXT, 19, True), t(20, 62, f'{HECHOS} de {TOTAL} temas ({pct(HECHOS, TOTAL)}), según lo más completo que tienen', GRIS, 14)]
    for i, (nom, col) in enumerate(NIVELES):
        x, y = (20 + i * 190, 92) if xb else (20, 90 + i * 23)
        s.append(f'<rect x="{x}" y="{y-12}" width="14" height="14" rx="3" fill="{col}"/>' + t(x + 22, y, f'{nom}: {NIV[i]}', GRIS, 14))
    y = 130 if xb else 178
    for nombre, _, ns, n in AVANCE:
        partes = list(zip(ns, [o for _, o in NIVELES])); cuanto = t(w - 20, y, f'{sum(ns)} de {n}', TXT, 15, True, 'end')
        if xb: s.append(t(20, y, nombre, TXT, 15) + barra(xb, y - 11, w - xb - 100, 13, partes, n) + cuanto); y += 34
        else: s.append(t(20, y, nombre, TXT, 15) + cuanto + barra(20, y + 10, w - 40, 11, partes, n)); y += 48
    guarda(archivo, w, y - 4, 'Temas con material en cada bloque: ' + ', '.join(f'{a[0]}, {sum(a[2])} de {a[3]}' for a in AVANCE), s)


RESUELTOS = SOL + suma('libros') + EN_TEMAS + CASOS
PASOS = [('Práctica del profesor', SOL, '#4ade80'), ('Ejercicios de libros', suma('libros'), '#5b8def'), ('En MCMC y JAGS', EN_TEMAS, '#facc15'),
         ('Casos en R', CASOS, '#c084fc'), ('Esperan al profesor', FIRMES - SOL, '#f87171')]
EMBUDO = [('En el mapa', TOTAL, '#64748b'), ('Con algún material', HECHOS, '#5b8def'), ('Con caso en R o más', NIV[0] + NIV[1], '#c084fc'), ('Con tema extra completo', NIV[0], '#facc15')]
ALT2 = ('Cascada de problemas resueltos: ' + ', '.join(f'{n[0].lower() + n[1:]} {v:+d}' for n, v, _ in PASOS) + f'; quedan {RESUELTOS + FIRMES - SOL} sin dudas. '
        'Embudo del mapa: ' + ', '.join(f'{n[0].lower() + n[1:]} {v}' for n, v, _ in EMBUDO))


def cascada(x, y, w):
    """Horizontal: cada fila empieza donde terminó la anterior."""
    s = [t(x, y, 'Cascada: problemas resueltos', TXT, 17, True), t(x, y + 22, 'de dónde sale cada uno, y cuántos tienen dudas', GRIS, 14)]
    esc, van, y0 = (w - 50) / RESUELTOS, 0, y + 50
    for n, v, col in PASOS + [('Sin dudas', None, '#22d3ee')]:
        ini, fin = (0, van) if v is None else sorted((van, van + v))
        s.append(t(x, y0, n, TXT, 14, v is None) + f'<rect x="{x + ini*esc:.1f}" y="{y0+7}" width="{max((fin-ini)*esc, 3):.1f}" height="16" rx="3" fill="{col}"/>'
                 + t(round(x + fin * esc + 7, 1), y0 + 20, van if v is None else f'{v:+d}'.replace('-', '−'), TXT, 14, True))
        van += v or 0
        if v is not None: s.append(f'<line x1="{x + van*esc:.1f}" y1="{y0+23}" x2="{x + van*esc:.1f}" y2="{y0+49}" stroke="{GRIS}" stroke-width="1" stroke-dasharray="2 3"/>')
        y0 += 42
    return s


def embudo(x, y, w):
    """Centrado: el ancho de cada franja es proporcional a los temas que llegan a ese nivel."""
    s = [t(x, y, 'Embudo: temas más allá del sílabo', TXT, 17, True), t(x, y + 22, 'cuántos llegan a cada nivel', GRIS, 14)]
    c, y0 = x + w / 2, y + 62
    for i, (n, v, col) in enumerate(EMBUDO):
        a = w * v / TOTAL
        s.append(t(c, y0, f'<tspan font-weight="700">{v}</tspan> · {n}' + (f' ({pct(v, TOTAL)})' if i else ''), TXT, 14, a='middle') + f'<rect x="{c-a/2:.1f}" y="{y0+8}" width="{a:.1f}" height="26" rx="4" fill="{col}"/>')
        if i + 1 < len(EMBUDO):
            b = w * EMBUDO[i+1][1] / TOTAL
            s.insert(2, f'<polygon points="{c-a/2:.1f},{y0+34} {c+a/2:.1f},{y0+34} {c+b/2:.1f},{y0+70} {c-b/2:.1f},{y0+70}" fill="{CAJA}"/>')
        y0 += 62
    return s


guarda('embudo.svg', 900, 322, ALT2, cascada(24, 40, 420) + embudo(490, 40, 386))
guarda('embudo-celular.svg', 440, 640, ALT2, cascada(20, 40, 400) + embudo(20, 356, 400))
numeros('numeros.svg', 900, False); numeros('numeros-celular.svg', 440, True)
avance('avance.svg', 900, 250); avance('avance-celular.svg', 440, 0)


def figura(img, alt, va=''):
    p = f'<picture>\n<source media="(max-width: 600px)" srcset="{img}-celular.svg">\n<img src="{img}.svg" width="100%" alt="{alt}">\n</picture>'
    return f'<a href="{va}">\n{p}\n</a>' if va else p


tabla = '| Capítulo | Preguntas de la hoja | Soluciones con duda | Ejercicios de libros | Más allá del sílabo |\n|---|---|---|---|---|\n' + '\n'.join(
    f"| [{a[0]}](material/{c['dir']}/README.md) | {c['hoja']} de {c['hoja']} | {c['con'] or '-'} | {c['libros']} | {sum(a[2])} de {a[3]} temas |" for c, a in zip(CAPS, AVANCE))
PORTADA = figura('assets/numeros', ALT, 'material/mas-alla/README.md#cuánto-hay-hecho') + '\n\n' + figura('assets/embudo', ALT2, 'material/mas-alla/README.md#cuánto-hay-hecho') + f"""

<details>
<summary><b>Capítulo por capítulo</b>, y qué mide cada número</summary>

{tabla}

- **Práctica del profesor:** preguntas de sus seis hojas que ya están resueltas.
- **Soluciones sin dudas:** las que no dependen de [preguntarle algo al profesor](planes/dudas-para-el-profesor.md). Hay {DUDAS} dudas abiertas, contando un examen y una diapositiva. Son más soluciones que preguntas porque en los capítulos 5 y 6 cada parte va por separado.
- **Más allá del sílabo:** temas del mapa con algo para leer aquí, aunque sea un solo ejercicio.
- **Cascada:** se lee de arriba abajo; cada barra empieza donde terminó la anterior, y la roja resta. Cuenta las {SOL} soluciones de la práctica, no las {HOJA} preguntas.
- **Embudo:** cada nivel incluye a los de abajo. Donde más se angosta es donde más falta.

</details>
"""
for f, marca, txt in ((RAIZ / 'README.md', 'numeros', PORTADA), (MAT / 'mas-alla/README.md', 'avance', figura('../../assets/avance', f'{HECHOS} de {TOTAL} temas del mapa ya tienen material, por bloque') + '\n')):
    doc, n = re.subn(rf'(<!-- {marca} -->\n).*?(<!-- /{marca} -->)', lambda m: m[1] + txt + m[2], f.read_text(encoding='utf-8'), flags=re.S)
    assert n == 1, f
    f.write_text(doc, encoding='utf-8')
print(ALT, '\n' + tabla)

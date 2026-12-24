"""Árboles de situaciones: pruebas A/B que fallan (ab*.svg), diseño de experimentos (diseno*.svg) y machine learning (aprender*.svg). Uso: python3 scripts/graficos/ab.py"""
from pathlib import Path

TXT, GRIS, FONDO, CAJA = '#e6edf3', '#a3acb7', '#0d1117', '#161b22'
CASOS = [
    ('#f87171', ['El reparto no salió', 'como lo planeaste'], ['¿Es azar o un error?', 'Compara con el plan'], ['No analices: busca el', 'error y repite la prueba']),
    ('#fb923c', ['Un grupo afecta al otro', 'o no usan lo asignado'], ['¿Quién recibió qué?', '¿Quiénes se conocen?'], ['Repartir por grupos y', 'modelar lo que pasó']),
    ('#facc15', ['Pocos datos o un', 'resultado dudoso'], ['¿Cuánto cuesta', 'equivocarse?'], ['Priori con pruebas pasadas', 'y decidir por pérdida']),
    ('#4ade80', ['El efecto cambia', 'con los días'], ['¿Es novedad?', 'Mira el efecto por día'], ['Modelo donde el efecto', 'cambia en el tiempo']),
    ('#22d3ee', ['Lanzaste a todos,', 'sin grupo de control'], ['¿Hay una serie parecida', 'que no recibió el cambio?'], ['Estimar qué habría', 'pasado sin el cambio']),
    ('#c084fc', ['Solo tienes datos viejos'], ['¿Hubo azar en lo que', 'se mostró a cada uno?'], ['Sí: probar la regla nueva', 'No: solo da pistas']),
]
DISENO = [
    ('#facc15', ['No sabes cuántos', 'datos pedir'], ['¿Cuánto cuesta medir?', '¿Y equivocarse?'], ['El tamaño que más', 'gana en promedio']),
    ('#4ade80', ['Las parcelas no', 'son iguales'], ['¿Qué las hace distintas?', 'Suelo, riego, sombra'], ['Bloques, y azar dentro', 'de cada bloque']),
    ('#22d3ee', ['Quieres probar', 'varios factores'], ['¿El efecto de uno', 'depende del otro?'], ['Factorial: probar todas', 'las combinaciones']),
    ('#c084fc', ['Puedes medir', 'de a pocos'], ['¿Dónde queda', 'más duda?'], ['Medir donde esperas', 'aprender más']),
    ('#fb923c', ['Un factor solo cabe', 'en parcelas grandes'], ['¿Cuál es la unidad que', 'recibió cada factor?'], ['Parcelas divididas: un', 'error para cada tamaño']),
    ('#f87171', ['No pudiste repartir', 'al azar'], ['¿Qué decidió quién', 'recibió qué?'], ['Ponerlo en el modelo, y', 'decir qué se supone']),
]
APRENDER = [
    ('#38bdf8', ['Casos que alguien', 'ya clasificó'], ['Clasificar el', 'siguiente'], ['Naive Bayes: el teorema', 'del capítulo 1']),
    ('#22d3ee', ['Un modelo que da', 'probabilidades'], ['Saber si puedes', 'creerle'], ['Promediar en la posterior', 'y revisar la calibración']),
    ('#4ade80', ['Datos que nadie', 'clasificó'], ['Encontrar grupos'], ['Mezclas: cada caso, con su', 'probabilidad de grupo']),
    ('#facc15', ['Opciones que puedes', 'ir probando'], ['Ganar mientras', 'aprendes'], ['Muestreo de Thompson:', 'elegir según la posterior']),
    ('#fb923c', ['Un modelo caro', 'de ajustar'], ['Hallar su mejor', 'configuración'], ['Optimización bayesiana:', 'probar donde promete más']),
    ('#c084fc', ['Una relación', 'muy curva'], ['Predecir, y saber', 'cuánto dudar'], ['Red neuronal con priori', 'sobre sus pesos']),
]
SERIES = [
    ('#38bdf8', ['Una serie que crece', 'y se repite cada año'], ['Pronosticar'], ['Regresión con priori:', 'tendencia y meses']),
    ('#4ade80', ['Medidas con ruido', 'cada año'], ['Saber el nivel', 'de hoy'], ['Filtro de Kalman: la', 'posterior pasa a ser priori']),
    ('#facc15', ['Una serie que', 'parece otra'], ['Hallar cuándo', 'cambió'], ['Una probabilidad para', 'cada fecha posible']),
    ('#c084fc', ['Dos modelos que', 'pronostican'], ['Elegir el mejor'], ['Backtesting: comparar', 'sus predictivas']),
]
COLS = ['Qué pasó', 'Qué revisar', 'Qué hacer']


def t(x, y, s, c=TXT, f=15, b=False, a='start'):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{f}" text-anchor="{a}"{" font-weight=\"700\"" if b else ""}>{s}</text>'


def guarda(archivo, titulo, w, h, s):
    (Path(__file__).parents[2] / 'assets' / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n<title>{titulo}</title>\n'
        '<style>.f{stroke-dasharray:5 6}@media (prefers-reduced-motion:no-preference){.f{animation:c 1.2s linear infinite}}@keyframes c{to{stroke-dashoffset:-11}}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(s) + '\n</svg>\n', encoding='utf-8')


def escritorio(base, l1, l2, cols, casos):
    w, x0, cw, g, y = 1000, 28, 280, 52, 118
    s = [t(x0, 44, f'{l1} {l2}', TXT, 24, True)]
    s += [t(x0 + k * (cw + g) + cw / 2, 92, c, GRIS, 16, True, 'middle') for k, c in enumerate(cols)]
    for col, *celdas in casos:
        for k, ls in enumerate(celdas):
            x = x0 + k * (cw + g)
            s.append(f'<rect x="{x}" y="{y}" width="{cw}" height="66" rx="12" fill="{CAJA}" stroke="{col}" stroke-width="{2.4 if k == 2 else 1.4}"/>')
            s += [t(x + cw / 2, y + (38 if len(ls) == 1 else 29 + 21 * i), l, col if k == 0 else TXT, 16, k == 0, 'middle') for i, l in enumerate(ls)]
            if k < 2:
                a = x + cw
                s.append(f'<path class="f" d="M{a+4},{y+33}H{a+g-12}" stroke="{col}" stroke-width="2.2" fill="none"/><path d="M{a+g-13},{y+27}l9,6l-9,6z" fill="{col}"/>')
        y += 80
    guarda(f'{base}.svg', f'{l1} {l2}', w, y + 10, s)


def celular(base, l1, l2, cols, casos):
    w, x0, y = 440, 24, 92
    s = [t(x0, 40, l1, TXT, 22, True), t(x0, 68, l2, TXT, 22, True)]
    for col, *celdas in casos:
        s += [f'<rect x="12" y="{y}" width="{w-24}" height="178" rx="14" fill="{CAJA}" stroke="{col}" stroke-width="1.6"/>', t(x0 + 4, y + 30, ' '.join(celdas[0]), col, 16.5, True)]
        for k, yy in ((1, y + 56), (2, y + 116)):
            s += [t(x0 + 4, yy, cols[k], GRIS, 13.5, True)] + [t(x0 + 110, yy + 21 * i, l, TXT, 16) for i, l in enumerate(celdas[k])]
        y += 192
    guarda(f'{base}-celular.svg', f'{l1} {l2}', w, y, s)


for a in (('ab', 'Cuando la prueba A/B', 'no sale como esperabas', COLS, CASOS),
          ('diseno', 'Diseñar un experimento', 'antes de tener los datos', ['Tu situación', 'Pregunta', 'Qué hacer'], DISENO),
          ('aprender', 'Machine learning', 'con enfoque bayesiano', ['Qué tienes', 'Objetivo', 'Qué usar'], APRENDER),
          ('series', 'Series de tiempo', 'con enfoque bayesiano', ['Qué tienes', 'Objetivo', 'Qué usar'], SERIES)):
    escritorio(*a)
    celular(*a)

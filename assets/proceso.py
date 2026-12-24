"""Genera proceso.svg y proceso-celular.svg: las etapas en que se construyó el repositorio. Uso: python3 assets/proceso.py

Las fechas salen del historial de git.
"""
from pathlib import Path

TXT, GRIS, EJE, FONDO, CAJA = '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'
FUTURO = '#f472b6'
FUENTES = {     # lo que vino de fuera: (color, texto)
    'fot': ('#fb923c', 'Fotos de clase: 348'), 'dia': ('#facc15', 'Diapositivas: 84 páginas'), 'cod': ('#22d3ee', 'Código en R: 5 scripts'),
    'dis': ('#60a5fa', 'Distribuciones de Gelman'), 'pra': ('#4ade80', 'Prácticas: 6 hojas'), 'gel': ('#c084fc', 'Gelman y Lee: 2 libros'),
    'lib': ('#f87171', 'Otros 10 libros'), 'sil': ('#a3acb7', 'Sílabo: 6 unidades')}
# (etapa, nombre, fecha, color, entradas, proceso, qué se hizo en dos líneas, con qué, salida, detalle en dos líneas, ¿se publica?)
# una entrada que es número es la salida de esa etapa
ETAPAS = [
    (1, 'Leer', '11 al 13 dic', '#fb923c', ['fot'], 'Leer las fotos', 'Quitar repetidas, pasar a', 'texto y ordenar por capítulo', 'Gemini', 'Fotos en texto', '215, repartidas en', 'los 6 capítulos', False),
    (2, 'Revisar', '11 al 14 dic', '#facc15', [1, 'dia', 'cod', 'dis'], 'Revisar', 'Rehacer el álgebra y', 'recalcular las cifras', 'Claude y R', 'Apuntes revisados', 'Teoría, ejemplos y', 'exámenes resueltos', True),
    (3, 'Resolver', '13 y 14 dic', '#4ade80', ['pra', 'cod', 'dis'], 'Resolver', 'Seguir las etapas del', 'profesor, con pistas', 'Claude y R', 'Práctica resuelta', '135 preguntas,', 'paso a paso', True),
    (4, 'Armar', '13 y 14 dic', '#22d3ee', [2, 3], 'Armar y comprobar', 'Unir, dibujar diagramas y', 'probar en PC y celular', 'Python', '6 capítulos completos', 'Un HTML por capítulo,', 'con «Resolverla yo»', True),
    (5, 'Ampliar', '23 dic', '#c084fc', ['gel'], 'Adaptar', 'Reescribir en español,', 'recalcular y citar', 'Claude y R', 'Ejercicios de libros', '182 con página, en', '6 HTML aparte', True),
    (5, 'Ampliar', '23 dic', '#c084fc', ['dia'], 'Animar', 'Dibujar ejemplos con', 'las cifras del curso', 'Python', '7 animaciones', 'La portada y una', 'por capítulo', True),
    (6, 'Mapear', '23 y 24 dic', '#f87171', ['gel', 'lib', 'sil'], 'Mapear', 'Ubicar cada capítulo', 'de los 12 libros', 'Claude y Python', 'Mapa de lo que sigue', '71 temas en 11 rutas,', 'con página', True),
]
PROXIMOS = [('Videos', 'Cada capítulo,', 'en YouTube'), ('Clips cortos', 'Una idea por video,', 'para TikTok'),
            ('Sistema de estudio', 'Todo el material', 'para practicar'), ('Nuevas rutas', 'Del mapa a material', 'con ejercicios')]
NOTA = 'Las etapas 2 a 4 se repitieron capítulo por capítulo.'
CICLO, PASO = 16, 2.1       # segundos: la luz recorre una etapa tras otra


def t(x, y, s, c=TXT, f=14, b=False, medio=True):
    return f'<text x="{x:.1f}" y="{y}" fill="{c}" font-size="{f}"{" font-weight=\"700\"" if b else ""}{" text-anchor=\"middle\"" if medio else ""}>{s}</text>'


def entrada(e):
    if e in FUENTES:
        return (*FUENTES[e], False)
    x = next(x for x in ETAPAS if x[0] == e)
    return x[3], f'{x[9]} (etapa {e})', True


def ficha(x, y, w, e, f=14):
    """Entrada: contorno si vino de fuera, rellena si salió de otra etapa."""
    col, txt, propia = entrada(e)
    return (f'<rect class="ent" x="{x}" y="{y}" width="{w}" height="26" rx="13" fill="{col}" fill-opacity="{1 if propia else .14}" stroke="{col}" stroke-width="1.5"/>'
            + t(x + w / 2, y + 18, txt, FONDO if propia else TXT, f, propia))


def linea(d, col, s, fuerte=.65):
    return (f'<path class="une" d="{d}" fill="none" stroke="{col}" stroke-width="2.4" opacity="{fuerte}"/>'
            f'<path class="sav" style="animation-delay:{s:.2f}s" pathLength="100" d="{d}" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>')


def numero(x, y, n, col, s, r=17):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/><circle class="aro" style="animation-delay:{s:.2f}s" cx="{x}" cy="{y}" r="{r+5}" fill="none" stroke="{col}" stroke-width="2.5"/>'
            + t(x, y + 6, n, FONDO, 18, True))


def repo(x, y, w):
    return (f'<rect class="cj" x="{x}" y="{y}" width="{w}" height="62" rx="14" fill="{CAJA}" stroke="{TXT}" stroke-width="2.4"/>' + t(x + w / 2, y + 27, 'Este repositorio', TXT, 19, True)
            + t(x + w / 2, y + 49, 'todo junto, público y con descargas', GRIS, 15))


def guarda(archivo, w, h, cuerpo):
    a = 100 * 1.5 / CICLO
    css = (f'.sav{{stroke-dasharray:6 200;stroke-dashoffset:7;opacity:0}}.aro{{opacity:0}}'
           f'@keyframes sav{{0%{{stroke-dashoffset:7;opacity:0}}1%{{opacity:1}}{a-1:.1f}%{{opacity:1}}{a:.1f}%,100%{{stroke-dashoffset:-100;opacity:0}}}}'
           f'@keyframes aro{{0%,{a+6:.1f}%,100%{{opacity:0}}2%,{a+2:.1f}%{{opacity:1}}}}'
           f'@media (prefers-reduced-motion:no-preference){{.sav{{animation:sav {CICLO}s linear infinite}}.aro{{animation:aro {CICLO}s linear infinite}}}}')
    Path(__file__).with_name(archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n'
        f'<title>Seis etapas, del 11 al 24 de diciembre de 2026: qué entró, cómo se procesó y qué salió en cada una, y los próximos pasos</title>\n<style>{css}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(cuerpo) + '\n</svg>\n', encoding='utf-8')


def escritorio():
    w, xe, xi, wi, xp, wp, xs, ws, xt = 1100, 20, 196, 212, 480, 250, 800, 220, 1062
    H, G = 124, 30
    s, lin, y = [], [], 126
    s += [t(xe, 40, 'Seis etapas, de las fotos a este repositorio', TXT, 23, True, False), t(xe, 66, f'Diciembre de 2026. {NOTA}', GRIS, 15, False, False)]
    s += [t(x, 104, n, GRIS, 15, True) for x, n in ((xe + 72, 'Etapa'), (xi + wi / 2, 'Entra'), (xp + wp / 2, 'Proceso'), (xs + ws / 2, 'Sale'))]
    donde, tronco = {}, []
    for k, (n, nom, fecha, col, ent, pr, a, b, con, sal, c, d, pub) in enumerate(ETAPAS):
        t0, m = (n - 1) * PASO, y + H / 2
        doble = k and ETAPAS[k - 1][0] == n
        otra = k + 1 < len(ETAPAS) and ETAPAS[k + 1][0] == n
        if not doble:
            alto = H * 2 + 12 if otra else H
            s.insert(0, f'<rect x="{xe-8}" y="{y-6}" width="{w-2*(xe-8)}" height="{alto+12}" rx="14" fill="{col}" fill-opacity=".05"/>')
            ym = y + alto / 2
            s += [numero(xe + 72, ym - 26, n, col, t0), t(xe + 72, ym + 18, nom, TXT, 18, True), t(xe + 72, ym + 40, fecha, GRIS, 14.5)]
        y1 = m - (len(ent) * 30 - 4) / 2
        for i, e in enumerate(ent):
            yy = y1 + 30 * i
            s.append(ficha(xi, yy, wi, e))
            llega = m + (i - (len(ent) - 1) / 2) * 16
            lin.append(linea(f'M{xi+wi},{yy+13}C{xi+wi+40},{yy+13} {xp-40},{llega} {xp},{llega}', entrada(e)[0], t0))
            if e in donde:          # la salida de una etapa anterior vuelve como entrada
                x0, y0, ye = donde[e]
                bus = 180 if e != 2 else 170
                lin.append(linea(f'M{x0},{y0}V{ye-8}Q{x0},{ye} {x0-8},{ye}H{bus+8}Q{bus},{ye} {bus},{ye+8}V{yy+5}Q{bus},{yy+13} {bus+8},{yy+13}H{xi}', entrada(e)[0], t0 - .5))
        s += [f'<rect class="cj" x="{xp}" y="{m-50}" width="{wp}" height="100" rx="26" fill="{FONDO}" stroke="{col}" stroke-width="1.8"/>', t(xp + wp / 2, m - 25, pr, col, 16.5, True),
              t(xp + wp / 2, m - 4, a, TXT, 14.5), t(xp + wp / 2, m + 14, b, TXT, 14.5), t(xp + wp / 2, m + 36, f'con {con}', GRIS, 14),
              f'<rect class="cj" x="{xs}" y="{m-39}" width="{ws}" height="78" rx="10" fill="{col}"/>', t(xs + ws / 2, m - 14, sal, FONDO, 16.5, True),
              t(xs + ws / 2, m + 7, c, FONDO, 14.5), t(xs + ws / 2, m + 25, d, FONDO, 14.5)]
        lin.append(linea(f'M{xp+wp},{m}H{xs}', col, t0 + .5))
        donde.setdefault(n, (xs + ws / 2 - (30 if n == 2 else 0), m + 39, y + H + G / 2))
        if pub:
            tronco.append((m, col, t0 + 1))
        y += H + (12 if otra else G)
    yr = y + 4
    for m, col, t0 in tronco:
        lin.append(linea(f'M{xs+ws},{m}H{xt-10}Q{xt},{m} {xt},{m+10}V{yr}', col, t0, .8))
    s.append(repo(xe, yr, w - 2 * xe))
    yp, pw = yr + 122, 236
    for k, (n, a, b) in enumerate(PROXIMOS):
        x = xe + k * (w - 2 * xe - pw) / 3
        x1 = w / 2 + (k - 1.5) * 90
        lin.append(f'<path class="une" d="M{x1},{yr+62}C{x1},{yr+100} {x+pw/2},{yp-38} {x+pw/2},{yp}" fill="none" stroke="{FUTURO}" stroke-width="2.4" stroke-dasharray="7 6" opacity=".8"/>')
        s += [f'<rect class="cj" x="{x:.1f}" y="{yp}" width="{pw}" height="80" rx="12" fill="{FONDO}" stroke="{FUTURO}" stroke-width="1.8" stroke-dasharray="7 6"/>',
              t(x + pw / 2, yp + 26, n, TXT, 16.5, True), t(x + pw / 2, yp + 48, a, GRIS, 14.5), t(x + pw / 2, yp + 66, b, GRIS, 14.5)]
    s.append(t(xe, yp + 106, 'En punteado, lo que viene después: todavía no está hecho.', FUTURO, 15, False, False))
    fondo = [x for x in s if 'fill-opacity=".05"' in x]
    guarda('proceso.svg', w, yp + 126, fondo + lin + [x for x in s if x not in fondo])


def celular():
    w, tx, x0, cw = 440, 26, 56, 370
    s, lin, y = [t(16, 40, 'Seis etapas, de las fotos', TXT, 23, True, False), t(16, 68, 'a este repositorio', TXT, 23, True, False),
                 t(16, 94, 'Diciembre de 2026. Las etapas 2 a 4 se', GRIS, 15, False, False), t(16, 114, 'repitieron capítulo por capítulo.', GRIS, 15, False, False)], [], 146
    ini = y
    for k, (n, nom, fecha, col, ent, pr, a, b, con, sal, c, d, pub) in enumerate(ETAPAS):
        if not (k and ETAPAS[k - 1][0] == n):
            s += [numero(tx, y + 6, n, col, (n - 1) * PASO, 15), t(x0, y + 12, nom, TXT, 19, True, False),
                  t(x0 + cw, y + 12, fecha, GRIS, 15, False, False).replace('<text', '<text text-anchor="end"')]
            y += 30
        yp = y + 40 + 31 * len(ent)
        h = yp + 148 - y
        s += [f'<rect x="{x0}" y="{y}" width="{cw}" height="{h}" rx="14" fill="{CAJA}" stroke="{col}" stroke-width="1.8"/>', t(x0 + 14, y + 23, 'ENTRA', GRIS, 13, True, False)]
        s += [ficha(x0 + 12, y + 32 + 31 * i, 250, e, 14.5) for i, e in enumerate(ent)]
        s += [t(x0 + 14, yp + 14, 'PROCESO', GRIS, 13, True, False), t(x0 + 92, yp + 14, f'{pr}, con {con}' if len(pr + con) < 27 else pr, col, 15.5, True, False),
              t(x0 + 14, yp + 36, a, TXT, 15, False, False), t(x0 + 14, yp + 55, b, TXT, 15, False, False), t(x0 + 14, yp + 78, 'SALE', GRIS, 13, True, False),
              f'<rect x="{x0+12}" y="{yp+86}" width="{cw-24}" height="52" rx="9" fill="{col}"/>', t(x0 + 26, yp + 108, sal, FONDO, 16.5, True, False), t(x0 + 26, yp + 128, f'{c} {d}', FONDO, 14.5, False, False)]
        y += h + (12 if k + 1 < len(ETAPAS) and ETAPAS[k + 1][0] == n else 28)
    lin.append(f'<path d="M{tx},{ini}V{y}" stroke="{EJE}" stroke-width="5"/>')
    s.append(repo(12, y, w - 24))
    y += 62
    ini, y = y, y + 48
    s.append(t(x0, y - 14, 'Lo que viene después, sin hacer', FUTURO, 15.5, True, False))
    for n, a, b in PROXIMOS:
        s += [f'<rect x="{x0}" y="{y}" width="{cw}" height="62" rx="12" fill="{FONDO}" stroke="{FUTURO}" stroke-width="1.8" stroke-dasharray="7 6"/>', t(x0 + 14, y + 26, n, TXT, 17, True, False), t(x0 + 14, y + 48, f'{a} {b}', GRIS, 15, False, False)]
        lin.append(f'<path d="M{tx},{y+31}H{x0}" stroke="{FUTURO}" stroke-width="2.6" stroke-dasharray="7 6"/>')
        ult, y = y + 31, y + 74
    lin.append(f'<path d="M{tx},{ini}V{ult}" stroke="{FUTURO}" stroke-width="2.6" stroke-dasharray="7 6"/>')
    guarda('proceso-celular.svg', w, y + 4, lin + s)


escritorio()
celular()

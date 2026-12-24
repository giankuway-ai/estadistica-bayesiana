"""Genera proceso.svg y proceso-celular.svg: las etapas en que se construyó el repositorio. Uso: python3 scripts/graficos/proceso.py

Las fechas salen del historial de git.
"""
from pathlib import Path

TXT, GRIS, EJE, FONDO, CAJA = '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'
FUTURO = '#f472b6'
FUENTES = {     # lo que vino de fuera: (color, texto)
    'fot': ('#fb923c', 'Fotos de clase: 348'), 'dia': ('#facc15', 'Diapositivas: 84 páginas'), 'cod': ('#22d3ee', 'Código en R: 5 scripts'),
    'dis': ('#60a5fa', 'Distribuciones de Gelman'), 'pra': ('#4ade80', 'Prácticas: 6 hojas'), 'gel': ('#c084fc', 'Gelman y Lee: 2 libros'),
    'lib': ('#f87171', 'Otros 10 libros'), 'pap': ('#a3e635', 'Papers: 15 temas'), 'sil': ('#a3acb7', 'Sílabo: 6 unidades')}
# (etapa, nombre, fecha, color, entradas, proceso, qué se hizo en dos líneas, con qué, salida, detalle en dos líneas, ¿se publica?)
# una entrada que es número es la salida de esa etapa
ETAPAS = [
    (1, 'Leer', '11 al 13 dic', '#fb923c', ['fot'], 'Leer las fotos', 'Quitar repetidas, pasar a', 'texto y ordenar por capítulo', 'Gemini', 'Fotos en texto', '215, repartidas en', 'los 6 capítulos', False),
    (2, 'Revisar', '11 al 14 dic', '#facc15', [1, 'dia', 'cod', 'dis'], 'Revisar', 'Rehacer el álgebra y', 'recalcular las cifras', 'Claude y R', 'Apuntes revisados', 'Teoría, ejemplos y', 'exámenes resueltos', True),
    (3, 'Resolver', '13 y 14 dic', '#4ade80', ['pra', 'cod', 'dis'], 'Resolver', 'Seguir las etapas del', 'profesor, con pistas', 'Claude y R', 'Práctica resuelta', '135 preguntas,', 'paso a paso', True),
    (4, 'Armar', '13 y 14 dic', '#22d3ee', [2, 3], 'Armar y comprobar', 'Unir, dibujar diagramas y', 'probar en PC y celular', 'Python', '6 capítulos completos', 'Un HTML por capítulo,', 'con «Resolverla yo»', True),
    (5, 'Ampliar', '23 dic', '#c084fc', ['gel'], 'Adaptar', 'Reescribir en español,', 'recalcular y citar', 'Claude y R', 'Ejercicios de libros', '182 con página, en', '6 HTML aparte', True),
    (5, 'Ampliar', '23 dic', '#c084fc', ['dia'], 'Animar', 'Dibujar ejemplos con', 'las cifras del curso', 'Python', '7 animaciones', 'La portada y una', 'por capítulo', True),
    (6, 'Mapear', '23 y 24 dic', '#f87171', ['gel', 'lib', 'pap', 'sil'], 'Mapear', 'Ubicar libros y papers,', 'y resolver casos en R', 'Claude, R y Python', 'Mapa y casos en R', '108 temas, 4 casos', 'y una página de papers', True),
    (7, 'Profundizar', '24 dic', '#2dd4bf', [6, 'gel', 'lib', 'cod'], 'Escribir un tema', 'Partir del código del', 'profesor y de 5 libros', 'Claude, R y JAGS', 'Temas MCMC y JAGS', 'Teoría, código en R', 'y ejercicios resueltos', True),
]
PROXIMOS = [('Videos', 'Cada capítulo,', 'en YouTube'), ('Clips cortos', 'Una idea por video,', 'para TikTok'),
            ('Sistema de estudio', 'Todo el material', 'para practicar'), ('Más temas', 'Modelo jerárquico y', 'los demás del mapa')]
# lo que ya se puede abrir: (color, para qué, cantidad, qué es, detalle en dos líneas)
HOY = [('#c084fc', 'Para ver', '7', 'animaciones', 'En la portada y', 'en cada capítulo'),
       ('#facc15', 'Para leer aquí', '6', 'apuntes revisados', 'Teoría, ejemplos y', 'exámenes resueltos'),
       ('#22d3ee', 'Para descargar', '6', 'HTML de capítulo', '135 preguntas', 'y 23 diagramas'),
       ('#22d3ee', 'Para descargar', '6', 'HTML de libros', '182 resueltos,', 'con libro y página'),
       ('#2dd4bf', 'Para descargar', '2', 'temas extra', 'MCMC y JAGS, con', 'ejercicios resueltos'),
       ('#f87171', 'Para explorar', '5', 'casos y papers', '4 casos en R y una', 'página de papers'),
       ('#f87171', 'Para explorar', '1', 'mapa de temas', '108 temas, con', 'libro y página')]
NOTA = 'Las etapas 2 a 4 se repitieron capítulo por capítulo.'
CICLO, PASO = 18, 2.1       # segundos: la luz recorre una etapa tras otra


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


def guarda(archivo, w, h, cuerpo):
    a = 100 * 1.5 / CICLO
    css = (f'.sav{{stroke-dasharray:6 200;stroke-dashoffset:7;opacity:0}}.aro{{opacity:0}}'
           f'@keyframes sav{{0%{{stroke-dashoffset:7;opacity:0}}1%{{opacity:1}}{a-1:.1f}%{{opacity:1}}{a:.1f}%,100%{{stroke-dashoffset:-100;opacity:0}}}}'
           f'@keyframes aro{{0%,{a+6:.1f}%,100%{{opacity:0}}2%,{a+2:.1f}%{{opacity:1}}}}'
           f'@media (prefers-reduced-motion:no-preference){{.sav{{animation:sav {CICLO}s linear infinite}}.aro{{animation:aro {CICLO}s linear infinite}}}}')
    (Path(__file__).parents[2] / 'assets' / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n'
        f'<title>Siete etapas, del 11 al 24 de diciembre de 2026: qué entró, cómo se procesó y qué salió en cada una, y los próximos pasos</title>\n<style>{css}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(cuerpo) + '\n</svg>\n', encoding='utf-8')


# el árbol muestra cada fuente con más detalle: (nombre, dos líneas)
ARRIBA = {
    'dia': ('Diapositivas', '6 capítulos,', '84 páginas'), 'fot': ('Fotos de clase', '348 de pizarras', 'y exámenes'),
    'cod': ('Código en R', '5 scripts y', '4 bases de datos'), 'dis': ('Distribuciones', 'la tabla que se', 'usa en clase'),
    'pra': ('Prácticas', '6 hojas de', 'ejercicios'), 'gel': ('Gelman y Lee', '2 libros y 2', 'solucionarios'),
    'lib': ('Otros 10 libros', 'Kruschke,', 'Berger, Barber…'), 'pap': ('Papers', '15 temas que no', 'están en libros'), 'sil': ('Sílabo', '6 unidades y', 'sus temas')}


def escritorio():
    """Árbol de entradas, proceso y salidas; el número y la fecha de cada proceso dan el orden."""
    w, x0, g, P = 1120, 58, 8, 120
    fin = w - 20
    fw = (fin - x0 - 8 * g) / 9
    caj, lin, num, cx = [], [], [], {}
    Y = dict(ent=92, leer=218, pro=386, sal=548, arm=680, repo=858, prox=1142)
    E = dict(zip(('leer', 'apu', 'res', 'arm', 'eje', 'ani', 'map', 'tem'), ETAPAS))
    seg = lambda n, mas=0: (n - 1) * PASO + mas

    def franja(y1, y2, txt, col):
        caj.append(f'<rect x="12" y="{y1}" width="32" height="{y2-y1}" rx="8" fill="{col}" fill-opacity=".16" stroke="{col}" stroke-opacity=".6"/>'
                   f'<text transform="translate(33,{(y1+y2)/2}) rotate(-90)" text-anchor="middle" fill="{col}" font-size="15" font-weight="700">{txt}</text>')

    def une(x1, y1, x2, y2, col, s, recto=0):
        a = y1 + recto          # baja recto un tramo, para no pasar por detrás de otra caja
        lin.append(linea(f'M{x1:.1f},{y1}V{a}C{x1:.1f},{a+(y2-a)*.55:.0f} {x2:.1f},{y2-(y2-a)*.55:.0f} {x2:.1f},{y2}', col, s))

    def proceso(c, x, y, a, fecha=None, renglon=None):
        n, _, f, col, _, nom, l1, l2, con = E[c][:9]
        m = x + a / 2
        caj.extend([f'<rect class="cj" x="{x:.1f}" y="{y}" width="{a:.1f}" height="{P}" rx="26" fill="{FONDO}" stroke="{col}" stroke-width="1.8"/>', t(m, y + 27, nom, col, 16, True),
                    *([t(m, y + 48, l1), t(m, y + 65, l2)] if not renglon else [t(m, y + 48, renglon[0]), t(m, y + 65, renglon[1])]),
                    t(m, y + 85, f'con {con}', GRIS, 13.5), t(m, y + 106, fecha or f, col, 14, True)])
        num.append(numero(round(x + 8, 1), y + 8, n, col, seg(n)))

    def salida(x, y, a, col, nom, l1, l2):
        m = x + a / 2
        caj.extend([f'<rect class="cj" x="{x:.1f}" y="{y}" width="{a:.1f}" height="78" rx="10" fill="{col}"/>', t(m, y + 25, nom, FONDO, 16, True), t(m, y + 46, l1, FONDO), t(m, y + 64, l2, FONDO)])

    for k, (c, (nom, l1, l2)) in enumerate(ARRIBA.items()):
        x, m = x0 + k * (fw + g), x0 + k * (fw + g) + fw / 2
        cx[c] = m
        caj += [f'<rect class="cj" x="{x:.1f}" y="{Y["ent"]}" width="{fw:.1f}" height="80" rx="12" fill="{CAJA}" stroke="{FUENTES[c][0]}" stroke-width="1.8"/>',
                t(m, Y['ent'] + 26, nom, TXT, 13.5, True), t(m, Y['ent'] + 48, l1, GRIS, 12.5), t(m, Y['ent'] + 66, l2, GRIS, 12.5)]
    proceso('leer', cx['fot'] - 98, Y['leer'], 196)
    une(cx['fot'], Y['ent'] + 80, cx['fot'], Y['leer'], FUENTES['fot'][0], seg(1))
    xs = {'ani': (x0, 180), 'apu': (262, 194), 'res': (484, 194), 'eje': (704, 182), 'map': (914, 186)}
    de = {c: ['fot' if f == 1 else f for f in E[c][4]] for c in xs}
    de['apu'] = ['dia', 'fot', 'cod', 'dis']            # de izquierda a derecha, para que no se crucen
    de['res'] = ['cod', 'dis', 'pra']
    sale = {f: [c for c in xs if f in de[c]] for f in FUENTES}
    for c, (x, a) in xs.items():
        n, col = E[c][0], E[c][3]
        cx[c] = x + a / 2
        proceso(c, x, Y['pro'], a)
        salida(x, Y['sal'], a, col, *(E[c][9:12] if c != 'eje' else (E[c][9], '182, con libro', 'y página')))
        une(cx[c], Y['pro'] + P, cx[c], Y['sal'], col, seg(n, .6))
        for i, f in enumerate(de[c]):
            llega = x + a * (i + 1) / (len(de[c]) + 1)
            if f == 'fot':
                une(cx[f], Y['leer'] + P, llega, Y['pro'], E['leer'][3], seg(n))
            else:
                une(cx[f] + (sale[f].index(c) - (len(sale[f]) - 1) / 2) * 26, Y['ent'] + 80, llega, Y['pro'], FUENTES[f][0], seg(n), Y['leer'] + P - Y['ent'] - 80)
    ax, aw, cian = 430, 302, E['arm'][3]
    proceso('arm', ax, Y['arm'], aw, '13 y 14 dic; los libros, el 23', ('Unir todo, dibujar diagramas y probar', 'en computadora, celular y sin internet'))
    for i, (c, n) in enumerate((('apu', 4), ('res', 4), ('eje', 5))):
        une(cx[c], Y['sal'] + 78, ax + aw * (i + 1) / 4, Y['arm'], E[c][3], seg(n, 0 if n == 4 else 1))
    tx, ta = 762, 204
    proceso('tem', tx, Y['arm'], ta)
    une(cx['map'] - 50, Y['sal'] + 78, tx + ta * .86, Y['arm'], E['map'][3], seg(7))
    # sus otras fuentes bajan por los huecos entre los procesos
    for f, dx, hueco, llega in (('cod', 30, 685, 806), ('gel', 30, 892, 846), ('lib', 26, 899, 876)):
        a, b, c, d = cx[f] + dx, Y['ent'] + 80, Y['pro'], Y['sal'] + 78
        lin.append(linea(f'M{a:.1f},{b}C{a:.1f},{b+120} {hueco},{c-100} {hueco},{c}V{d}C{hueco},{d+30} {llega},{d+24} {llega},{Y["arm"]}', FUENTES[f][0], seg(7)))
    # el repositorio, por dentro: cada rama baja hasta lo que produjo
    alto, ancho = 218, (fin - x0 - 28 - 6 * 12) / 7
    caj.append(f'<rect class="panel" x="{x0}" y="{Y["repo"]}" width="{fin-x0}" height="{alto}" rx="16" fill="{CAJA}" stroke="{TXT}" stroke-width="2.4"/>')
    meta = []
    for k, (col, para, cant, que, l1, l2) in enumerate(HOY):
        x, y = x0 + 14 + k * (ancho + 12), Y['repo'] + 14
        m = x + ancho / 2
        meta.append(m)
        caj += [f'<rect class="cj" x="{x:.1f}" y="{y}" width="{ancho:.1f}" height="142" rx="10" fill="{FONDO}" stroke="{col}" stroke-width="1.8"/>', t(m, y + 22, para, col, 13.5, True),
                t(m, y + 60, cant, col, 34, True), t(m, y + 84, que, TXT, 14, True), t(m, y + 106, l1, GRIS, 13), t(m, y + 124, l2, GRIS, 13)]
    caj += [t((x0 + fin) / 2, Y['repo'] + 181, 'Este repositorio, hoy', TXT, 19, True),
            t((x0 + fin) / 2, Y['repo'] + 204, 'Introducción · Uniparamétricos · Multiparamétricos · Inferencia · Regresión · Métodos computacionales', GRIS, 14.5)]
    yh = Y['repo'] + 14
    une(cx['ani'], Y['sal'] + 78, meta[0], yh, E['ani'][3], seg(5, 1.2))
    une(cx['apu'] - 30, Y['sal'] + 78, meta[1] - 20, yh, E['apu'][3], seg(2, 1.2))
    une(ax + aw / 3, Y['arm'] + P, meta[2], yh, cian, seg(4, .6))
    une(ax + aw * 2 / 3, Y['arm'] + P, meta[3], yh, cian, seg(5, 1.4))
    une(tx + ta / 2, Y['arm'] + P, meta[4], yh, E['tem'][3], seg(7, .7))
    une(cx['map'] - 20, Y['sal'] + 78, meta[5] + 15, yh, E['map'][3], seg(6, 1.2), Y['arm'] + P - Y['sal'] - 78)
    une(cx['map'] + 30, Y['sal'] + 78, meta[6] + 15, yh, E['map'][3], seg(6, 1.2), Y['arm'] + P - Y['sal'] - 78)
    pw = 226
    for k, (n, a, b) in enumerate(PROXIMOS):
        x = x0 + k * (fin - x0 - pw) / 3
        x1, m, y1, y2 = (x0 + fin) / 2 + (k - 1.5) * 90, x + pw / 2, Y['repo'] + alto, Y['prox']
        lin.append(f'<path class="une" d="M{x1},{y1}C{x1},{y1+36} {m:.1f},{y2-36} {m:.1f},{y2}" fill="none" stroke="{FUTURO}" stroke-width="2.4" stroke-dasharray="7 6" opacity=".8"/>')
        caj += [f'<rect class="cj" x="{x:.1f}" y="{y2}" width="{pw}" height="80" rx="12" fill="{FONDO}" stroke="{FUTURO}" stroke-width="1.8" stroke-dasharray="7 6"/>',
                t(m, y2 + 26, n, TXT, 16, True), t(m, y2 + 48, a, GRIS), t(m, y2 + 66, b, GRIS)]
    franja(Y['ent'], Y['ent'] + 80, 'Entradas', '#fb923c')
    franja(Y['leer'], Y['pro'] + P, 'Proceso', TXT)
    franja(Y['sal'], Y['sal'] + 78, 'Salidas', '#4ade80')
    franja(Y['arm'], Y['arm'] + P, 'Proceso', TXT)
    franja(Y['repo'], Y['repo'] + alto, 'Salidas finales', '#4ade80')
    franja(Y['prox'], Y['prox'] + 80, 'Falta', FUTURO)
    guarda('proceso.svg', w, 1242, [t(x0, 38, 'Qué entró, cómo se procesó y qué salió', TXT, 23, True, False),
           t(x0, 66, f'Los números, del 1 al 7, dan el orden. {NOTA}', GRIS, 15, False, False)] + lin + caj + num)


def celular():
    w, tx, x0, cw = 440, 26, 56, 370
    s, lin, y = [t(16, 40, 'Siete etapas, de las fotos', TXT, 23, True, False), t(16, 68, 'a este repositorio', TXT, 23, True, False),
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
    alto = 44 + 70 * len(HOY)
    s += [f'<rect x="12" y="{y}" width="{w-24}" height="{alto}" rx="14" fill="{CAJA}" stroke="{TXT}" stroke-width="2.4"/>', t(w / 2, y + 28, 'Este repositorio, hoy', TXT, 19, True)]
    for k, (col, para, cant, que, l1, l2) in enumerate(HOY):
        yy = y + 42 + 70 * k
        s += [f'<rect x="22" y="{yy}" width="{w-44}" height="62" rx="10" fill="{FONDO}" stroke="{col}" stroke-width="1.8"/>', t(46, yy + 41, cant, col, 30, True), t(72, yy + 25, que, TXT, 16, True, False),
              t(w - 32, yy + 25, para, col, 13, True, False).replace('<text', '<text text-anchor="end"'), t(72, yy + 47, f'{l1} {l2}', GRIS, 13.5, False, False)]
    y += alto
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

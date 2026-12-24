"""Genera proceso.svg y proceso-celular.svg: el árbol de cómo se construyó el repositorio. Uso: python3 assets/proceso.py"""
from pathlib import Path

TXT, GRIS, EJE, FONDO, CAJA = '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'
REPO, FUTURO = '#e6edf3', '#f472b6'
# clave: (color, nombre, detalle en dos líneas)
FUENTES = {
    'dia': ('#facc15', 'Diapositivas', '6 capítulos,', '84 páginas'),
    'fot': ('#fb923c', 'Fotos de clase', '348 de pizarras', 'y exámenes'),
    'cod': ('#22d3ee', 'Código en R', '5 scripts y', '4 bases de datos'),
    'dis': ('#60a5fa', 'Distribuciones', 'la tabla que se', 'usa en clase'),
    'pra': ('#4ade80', 'Prácticas', '6 hojas de', 'ejercicios'),
    'gel': ('#c084fc', 'Gelman y Lee', '2 libros y 2', 'solucionarios'),
    'lib': ('#f87171', 'Otros 10 libros', 'Kruschke,', 'Berger, Barber…'),
    'sil': ('#a3acb7', 'Sílabo', '6 unidades y', 'sus temas'),
}
# rama: (color, proceso, qué se hizo en dos líneas, con qué, entradas, salida, detalle de la salida en dos líneas)
LEER = ('#fb923c', 'Leer las fotos', 'Filtrar, pasar a texto', 'y ordenar: quedan 215', 'Gemini')
RAMAS = {
    'ani': ('#facc15', 'Animar', 'Dibujar ejemplos con', 'las cifras del curso', 'Python', ['dia'], '7 animaciones', 'La portada y una', 'por capítulo'),
    'apu': ('#fb923c', 'Revisar', 'Rehacer el álgebra y', 'recalcular las cifras', 'Claude y R', ['dia', 'fot', 'cod', 'dis'], 'Apuntes revisados', 'Teoría, ejemplos y', 'exámenes resueltos'),
    'res': ('#4ade80', 'Resolver', 'Seguir las etapas del', 'profesor, con pistas', 'Claude y R', ['cod', 'dis', 'pra'], 'Práctica resuelta', '135 preguntas,', 'paso a paso'),
    'eje': ('#c084fc', 'Adaptar', 'Reescribir en español,', 'recalcular y citar', 'Claude y R', ['gel'], 'Ejercicios de libros', '182, con libro', 'y página'),
    'map': ('#f87171', 'Mapear', 'Ubicar cada capítulo', 'de los 12 libros', 'Claude y Python', ['gel', 'lib', 'sil'], 'Mapa de lo que sigue', '71 temas en 11 rutas,', 'con página'),
}
ARMAR = ('#22d3ee', 'Armar y comprobar', 'Unir todo, dibujar diagramas y probar', 'en computadora, celular y sin internet', 'Python')
HTML = [('6 capítulos completos', 'Teoría, apuntes, práctica', 'y «Resolverla yo»', ['apu', 'res']), ('6 HTML de libros', 'Los ejercicios extra', 'de cada capítulo', ['eje'])]
PROXIMOS = [('Videos', 'Cada capítulo,', 'en YouTube'), ('Clips cortos', 'Una idea por video,', 'para TikTok'),
            ('Sistema de estudio', 'Todo el material', 'para practicar'), ('Nuevas rutas', 'Del mapa a material', 'con ejercicios')]


def t(x, y, s, c=TXT, f=14, b=False, medio=True):
    return f'<text x="{x:.1f}" y="{y}" fill="{c}" font-size="{f}"{" font-weight=\"700\"" if b else ""}{" text-anchor=\"middle\"" if medio else ""}>{s}</text>'


def caja(x, y, w, h, col, nombre, a, b, f=16, punteada=False):
    m = x + w / 2
    p = ' stroke-dasharray="7 6"' if punteada else ''
    return (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="12" fill="{FONDO if punteada else CAJA}" stroke="{col}" stroke-width="1.8"{p}/>'
            + t(m, y + 26, nombre, TXT, f, True) + t(m, y + 48, a, GRIS, f - 2) + t(m, y + 66, b, GRIS, f - 2))


def proceso(x, y, w, col, nombre, a, b, con):
    """Proceso: contorno redondeado y, abajo, la herramienta."""
    m = x + w / 2
    return (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="100" rx="26" fill="{FONDO}" stroke="{col}" stroke-width="1.8"/>'
            + t(m, y + 25, nombre, col, 16, True) + t(m, y + 46, a, TXT, 14) + t(m, y + 63, b, TXT, 14) + t(m, y + 85, f'con {con}', GRIS, 13.5))


def salida(x, y, w, col, nombre, a, b):
    """Salida: caja rellena del color de su rama."""
    m = x + w / 2
    return (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="78" rx="10" fill="{col}"/>'
            + t(m, y + 25, nombre, FONDO, 16, True) + t(m, y + 46, a, FONDO, 14) + t(m, y + 64, b, FONDO, 14))


def curva(x1, y1, x2, y2, col, i=0, punteada=False, recto=0):
    ini, y1 = y1, y1 + recto      # baja recto un tramo, para no pasar por detrás de otra caja
    d = f'M{x1:.1f},{ini}V{y1}C{x1:.1f},{y1+(y2-y1)*.55:.0f} {x2:.1f},{y2-(y2-y1)*.55:.0f} {x2:.1f},{y2}'
    if punteada:
        return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.4" stroke-dasharray="7 6" opacity=".8"/>'
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.6" opacity=".6"/>'
            f'<path class="sav" style="animation-delay:-{i*.7%3:.1f}s" pathLength="100" d="{d}" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>')


def guarda(archivo, w, h, cuerpo):
    # una gota de luz baja por cada rama; sin movimiento, no se dibuja
    css = ('.sav{stroke-dasharray:4 200;stroke-dashoffset:5;opacity:0}@keyframes sav{0%{stroke-dashoffset:5;opacity:0}10%,85%{opacity:.9}100%{stroke-dashoffset:-100;opacity:0}}'
           '@media (prefers-reduced-motion:no-preference){.sav{animation:sav 3.4s linear infinite}}')
    Path(__file__).with_name(archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n'
        f'<title>Árbol de cómo se construyó este repositorio: entradas, proceso, salidas y próximos pasos</title>\n<style>{css}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(cuerpo) + '\n</svg>\n', encoding='utf-8')


def escritorio():
    w, x0, g = 1120, 58, 10
    fin = w - 20
    fw = (fin - x0 - 7 * g) / 8
    caj, lin, cx = [], [], {}
    Y = dict(ent=62, leer=186, pro=332, sal=474, arm=604, htm=746, repo=870, prox=996)

    def franja(y1, y2, txt, col):
        caj.insert(0, f'<rect x="12" y="{y1}" width="32" height="{y2-y1}" rx="8" fill="{col}" fill-opacity=".16" stroke="{col}" stroke-opacity=".6"/>'
                   f'<text transform="translate(33,{(y1+y2)/2}) rotate(-90)" text-anchor="middle" fill="{col}" font-size="15" font-weight="700">{txt}</text>')

    def une(x1, y1, x2, y2, col, recto=0):
        lin.append(curva(x1, y1, x2, y2, col, len(lin), recto=recto))

    for k, (c, (col, *txt)) in enumerate(FUENTES.items()):
        x = x0 + k * (fw + g)
        cx[c] = x + fw / 2
        caj.append(caja(x, Y['ent'], fw, 80, col, *txt, f=14.5))
    lx = cx['fot'] - 92
    caj.append(proceso(lx, Y['leer'], 184, *LEER))
    une(cx['fot'], Y['ent'] + 80, cx['fot'], Y['leer'], FUENTES['fot'][0])
    xs = {'ani': (x0, 180), 'apu': (262, 194), 'res': (484, 194), 'eje': (704, 182), 'map': (914, 186)}
    sale = {f: [c for c in RAMAS if f in RAMAS[c][5]] for f in FUENTES}
    for c, (x, a) in xs.items():
        col, n, d1, d2, con, de, s, s1, s2 = RAMAS[c]
        cx[c] = x + a / 2
        caj += [proceso(x, Y['pro'], a, col, n, d1, d2, con), salida(x, Y['sal'], a, col, s, s1, s2)]
        une(cx[c], Y['pro'] + 100, cx[c], Y['sal'], col)
        for i, f in enumerate(de):
            llega = x + a * (i + 1) / (len(de) + 1)
            if f == 'fot':
                une(cx['fot'], Y['leer'] + 100, llega, Y['pro'], FUENTES[f][0])
            else:
                une(cx[f] + (sale[f].index(c) - (len(sale[f]) - 1) / 2) * 26, Y['ent'] + 80, llega, Y['pro'], FUENTES[f][0], 146)
    ax, aw = 430, 302
    caj.append(proceso(ax, Y['arm'], aw, *ARMAR))
    for i, c in enumerate(('apu', 'res', 'eje')):
        une(cx[c], Y['sal'] + 78, ax + aw * (i + 1) / 4, Y['arm'], RAMAS[c][0])
    for k, (n, a, b, de) in enumerate(HTML):
        x = 358 + k * 236
        caj.append(salida(x, Y['htm'], 210, ARMAR[0], n, a, b))
        une(ax + aw * (k + 1) / 3, Y['arm'] + 100, x + 105, Y['htm'], ARMAR[0])
        une(x + 105, Y['htm'] + 78, x + 105, Y['repo'], ARMAR[0])
    for c in ('ani', 'map'):
        une(cx[c], Y['sal'] + 78, cx[c], Y['repo'], RAMAS[c][0])
    caj.append(f'<rect x="{x0}" y="{Y["repo"]}" width="{fin-x0}" height="62" rx="14" fill="{CAJA}" stroke="{REPO}" stroke-width="2.4"/>'
               + t((x0 + fin) / 2, Y['repo'] + 27, 'Este repositorio', REPO, 19, True) + t((x0 + fin) / 2, Y['repo'] + 49, 'todo junto, público y con descargas', GRIS, 14.5))
    pw = 226
    for k, p in enumerate(PROXIMOS):
        x = x0 + k * (fin - x0 - pw) / 3
        lin.append(curva((x0 + fin) / 2 + (k - 1.5) * 90, Y['repo'] + 62, x + pw / 2, Y['prox'], FUTURO, 0, True))
        caj.append(caja(x, Y['prox'], pw, 80, FUTURO, *p, punteada=True))
    franja(Y['ent'], Y['ent'] + 80, 'Entradas', '#fb923c')
    franja(Y['leer'], Y['pro'] + 100, 'Proceso', '#e6edf3')
    franja(Y['sal'], Y['sal'] + 78, 'Salidas', '#4ade80')
    franja(Y['arm'], Y['arm'] + 100, 'Proceso', '#e6edf3')
    franja(Y['htm'], Y['repo'] + 62, 'Salidas finales', '#4ade80')
    franja(Y['prox'], Y['prox'] + 80, 'Falta', FUTURO)
    guarda('proceso.svg', w, 1096, [t(x0, 38, 'Qué entró, cómo se procesó y qué salió', TXT, 23, True, False)] + lin + caj)


def celular():
    w, tx, x0, cw = 440, 22, 48, 376
    s, lin, y = [t(20, 40, 'Qué entró, cómo se', TXT, 23, True, False), t(20, 68, 'procesó y qué salió', TXT, 23, True, False)], [], 92
    ini = y

    def rama(y, h, col, punteada=False):
        p = ' stroke-dasharray="7 6"' if punteada else ''
        lin.append(f'<path d="M{tx},{y-14}C{tx},{y+h/2-6} {tx+6},{y+h/2} {x0-2},{y+h/2}" fill="none" stroke="{col}" stroke-width="2.6"{p}/>')

    def ficha(y, col, etiquetas, nombre, a, b, con, sal):
        """Una rama: etiquetas de entrada, proceso y salidas."""
        filas, xx = [[]], 0
        for n, c in etiquetas:
            a_ = len(n) * 7.6 + 20
            if xx + a_ > cw - 24:
                filas.append([]); xx = 0
            filas[-1].append((n, c, xx, a_)); xx += a_ + 8
        yp = y + 36 + 32 * len(filas)
        yo = yp + 76
        h = yo + 26 + 62 * len(sal) - y
        s.append(f'<rect x="{x0}" y="{y}" width="{cw}" height="{h}" rx="14" fill="{CAJA}" stroke="{col}" stroke-width="1.8"/>' + t(x0 + 14, y + 24, 'ENTRA', GRIS, 13, True, False))
        for i, fl in enumerate(filas):
            for n, c, xx, a_ in fl:
                yy = y + 33 + 32 * i
                s.append(f'<rect x="{x0+12+xx:.1f}" y="{yy}" width="{a_:.1f}" height="25" rx="12.5" fill="{c}" fill-opacity=".16" stroke="{c}"/>' + t(x0 + 12 + xx + a_ / 2, yy + 17.5, n, TXT, 13.5))
        s.extend([t(x0 + 14, yp + 16, 'PROCESO', GRIS, 13, True, False), t(x0 + 92, yp + 16, f'{nombre}, con {con}', col, 15.5, True, False),
                  t(x0 + 14, yp + 38, a, TXT, 15, False, False), t(x0 + 14, yp + 57, b, TXT, 15, False, False), t(x0 + 14, yo + 14, 'SALE', GRIS, 13, True, False)])
        for k, (n, d1, d2) in enumerate(sal):
            yy = yo + 22 + 62 * k
            s.append(f'<rect x="{x0+12}" y="{yy}" width="{cw-24}" height="54" rx="9" fill="{col}"/>' + t(x0 + 26, yy + 23, n, FONDO, 16.5, True, False) + t(x0 + 26, yy + 43, f'{d1} {d2}', FONDO, 14.5, False, False))
        rama(y, h, col)
        return y + h + 16

    for c, (col, n, d1, d2, con, de, sa, s1, s2) in RAMAS.items():
        if c == 'apu':
            d1, d2, con = 'Leer las fotos (quedan 215), rehacer', 'el álgebra y recalcular las cifras', 'Gemini, Claude y R'
        y = ficha(y, col, [(FUENTES[f][1], FUENTES[f][0]) for f in de], n, d1, d2, con, [(sa, s1, s2)])
        if c == 'eje':
            y = ficha(y, ARMAR[0], [(RAMAS[k][6], RAMAS[k][0]) for k in ('apu', 'res', 'eje')], *ARMAR[1:], [h[:3] for h in HTML])
    s.append(f'<rect x="12" y="{y}" width="{w-24}" height="62" rx="14" fill="{CAJA}" stroke="{REPO}" stroke-width="2.4"/>' + t(w / 2, y + 27, 'Este repositorio', REPO, 19, True)
             + t(w / 2, y + 49, 'todo junto, público y con descargas', GRIS, 15))
    d = f'M{tx},{ini-10}V{y}'
    lin.insert(0, f'<path d="{d}" stroke="{EJE}" stroke-width="5" stroke-linecap="round"/><path class="sav" pathLength="100" d="{d}" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')
    y += 62
    ini, y = y, y + 48
    s.append(t(x0, y - 14, 'Próximos pasos, todavía sin hacer', FUTURO, 15.5, True, False))
    for n, a, b in PROXIMOS:
        s.append(f'<rect x="{x0}" y="{y}" width="{cw}" height="62" rx="12" fill="{FONDO}" stroke="{FUTURO}" stroke-width="1.8" stroke-dasharray="7 6"/>'
                 + t(x0 + 14, y + 26, n, TXT, 17, True, False) + t(x0 + 14, y + 48, f'{a} {b}', GRIS, 15, False, False))
        rama(y, 62, FUTURO, True)
        ult, y = y, y + 74
    lin.append(f'<path d="M{tx},{ini}V{ult}" stroke="{FUTURO}" stroke-width="2.6" stroke-dasharray="7 6"/>')
    guarda('proceso-celular.svg', w, y + 4, lin + s)


escritorio()
celular()

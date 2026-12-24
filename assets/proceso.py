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
# clave: (nombre, detalle en dos líneas, de dónde viene)
RAMAS = {
    'leer': ('Leer las fotos', 'Filtrar, pasar a texto', 'y ordenar: quedan 215', ['fot']),
    'ani': ('Animaciones', 'Portada y un ejemplo', 'por capítulo', ['dia']),
    'apu': ('Apuntes revisados', 'Teoría, ejemplos y', 'exámenes, recalculados', ['dia', 'leer', 'cod', 'dis']),
    'res': ('Práctica resuelta', '135 preguntas, con las', 'etapas del profesor', ['cod', 'dis', 'pra']),
    'eje': ('Ejercicios de libros', '182, citados con', 'libro y página', ['gel']),
    'map': ('Mapa de lo que sigue', '71 temas en', '11 rutas', ['gel', 'lib', 'sil']),
    'pag': ('Páginas por capítulo', '12 archivos HTML, probados en', 'computadora, celular y sin internet', ['apu', 'res', 'eje']),
}
COLOR = {'leer': '#fb923c', 'ani': '#facc15', 'apu': '#fb923c', 'res': '#4ade80', 'eje': '#c084fc', 'map': '#f87171', 'pag': '#22d3ee'}
PROXIMOS = [('Videos', 'Cada capítulo,', 'en YouTube'), ('Clips cortos', 'Una idea por video,', 'para TikTok'),
            ('Sistema de estudio', 'Todo el material', 'para practicar'), ('Nuevas rutas', 'Del mapa a material', 'con ejercicios')]
PIE = ['Con ayuda de: Gemini (leer las fotos),', 'Claude (revisar y resolver) y R (calcular)']


def t(x, y, s, c=TXT, f=14, b=False, medio=True):
    return f'<text x="{x:.1f}" y="{y}" fill="{c}" font-size="{f}"{" font-weight=\"700\"" if b else ""}{" text-anchor=\"middle\"" if medio else ""}>{s}</text>'


def caja(x, y, w, h, col, nombre, a, b, f=16, punteada=False):
    m = x + w / 2
    p = ' stroke-dasharray="7 6"' if punteada else ''
    return (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="12" fill="{FONDO if punteada else CAJA}" stroke="{col}" stroke-width="1.8"{p}/>'
            + t(m, y + 26, nombre, TXT, f, True) + t(m, y + 48, a, GRIS, f - 2) + t(m, y + 66, b, GRIS, f - 2))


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
        f'<title>Árbol de cómo se construyó este repositorio: ocho fuentes, las ramas que salieron de ellas y los próximos pasos</title>\n<style>{css}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(cuerpo) + '\n</svg>\n', encoding='utf-8')


def escritorio():
    w, x0, g = 1080, 22, 10
    fw = (w - 2 * x0 - 7 * g) / 8
    H = 80
    caj, lin, pos = [], [], {}
    for k, (c, (col, *txt)) in enumerate(FUENTES.items()):
        x = x0 + k * (fw + g)
        pos[c] = (x, 84, fw)
        caj.append(caja(x, 84, fw, H, col, *txt, f=14.5))
    cen = lambda c: pos[c][0] + pos[c][2] / 2
    nodos = {'leer': (cen('fot') - 92, 222, 184), 'ani': (x0, 372, 168), 'apu': (226, 372, 192), 'res': (454, 372, 188), 'eje': (672, 372, 172), 'map': (870, 372, 188),
             'pag': (408, 522, 280)}
    pos.update(nodos)
    for c, (x, y, a) in nodos.items():
        n, d1, d2, de = RAMAS[c]
        caj.append(caja(x, y, a, H, COLOR[c], n, d1, d2))
        for i, f in enumerate(de):      # las llegadas se reparten a lo ancho de la caja, en orden
            col = FUENTES[f][0] if f in FUENTES else COLOR[f]
            sal = [k for k in RAMAS if f in RAMAS[k][3]]
            x1 = cen(f) + (sal.index(c) - (len(sal) - 1) / 2) * 26
            lin.append(curva(x1, pos[f][1] + H, x + a * (i + 1) / (len(de) + 1), y, col, len(lin), recto=126 if f in FUENTES and y > 300 else 0))
    ry = 672
    caj.append(f'<rect x="{x0}" y="{ry}" width="{w-2*x0}" height="62" rx="14" fill="{CAJA}" stroke="{REPO}" stroke-width="2.4"/>'
               + t(w / 2, ry + 27, 'Este repositorio', REPO, 19, True) + t(w / 2, ry + 49, 'todo junto, público y con descargas', GRIS, 14.5))
    for c in ('ani', 'pag', 'map'):
        lin.append(curva(cen(c), pos[c][1] + H, cen(c), ry, COLOR[c], len(lin)))
    pw = 226
    for k, p in enumerate(PROXIMOS):
        x = x0 + k * (w - 2 * x0 - pw) / 3
        lin.append(curva(w / 2 + (k - 1.5) * 90, ry + 62, x + pw / 2, 822, FUTURO, 0, True))
        caj.append(caja(x, 822, pw, H, FUTURO, *p, punteada=True))
    rot = [t(x0, 40, 'De ocho fuentes a este repositorio', TXT, 23, True, False), t(x0, 70, 'Fuentes', GRIS, 15, True, False),
           t(x0, 930, 'En punteado: próximos pasos, todavía sin hacer.', FUTURO, 15, False, False), t(x0, 954, ' '.join(PIE), GRIS, 15, False, False)]
    guarda('proceso.svg', w, 974, rot + lin + caj)


def celular():
    w, tx, x0, cw = 440, 26, 62, 358
    s, lin, y = [t(20, 40, 'De ocho fuentes a este', TXT, 23, True, False), t(20, 68, 'repositorio', TXT, 23, True, False)], [], 92
    pie = lambda c: sum(([f] if f in FUENTES else pie(f) for f in RAMAS[c][3]), [])      # fuentes de una rama, hasta la raíz

    def rama(y, h, col, punteada=False):
        p = ' stroke-dasharray="7 6"' if punteada else ''
        lin.append(f'<path d="M{tx},{y-14}C{tx},{y+h/2-6} {tx+8},{y+h/2} {x0-2},{y+h/2}" fill="none" stroke="{col}" stroke-width="2.6"{p}/>')

    ini = y
    for c in ('ani', 'apu', 'res', 'eje', 'pag', 'map'):
        n, d1, d2, de = RAMAS[c]
        fs = pie(c) if c != 'pag' else []
        filas, fila, xx = [[]], 0, 0
        for f in fs:                     # etiquetas de fuentes, en renglones
            a = len(FUENTES[f][1]) * 7.6 + 20
            if xx + a > cw - 24:
                filas.append([]); xx = 0
            filas[-1].append((f, xx, a)); xx += a + 8
        h = 82 + (32 * len(filas) if fs else 0)
        s.append(f'<rect x="{x0}" y="{y}" width="{cw}" height="{h}" rx="12" fill="{CAJA}" stroke="{COLOR[c]}" stroke-width="1.8"/>'
                 + t(x0 + 14, y + 27, n, TXT, 18, True, False) + t(x0 + 14, y + 50, d1, GRIS, 15, False, False) + t(x0 + 14, y + 69, d2, GRIS, 15, False, False))
        for i, fl in enumerate(filas if fs else []):
            for f, xx, a in fl:
                col, yy = FUENTES[f][0], y + 80 + 32 * i
                s.append(f'<rect x="{x0+12+xx:.1f}" y="{yy}" width="{a:.1f}" height="25" rx="12.5" fill="{col}" fill-opacity=".16" stroke="{col}"/>' + t(x0 + 12 + xx + a / 2, yy + 17.5, FUENTES[f][1], TXT, 13.5))
        rama(y, h, COLOR[c])
        if c == 'pag':
            s.append(t(x0 + cw - 14, y + 27, '← junta las tres', COLOR[c], 14, False, False).replace('<text', '<text text-anchor="end"'))
        y += h + 16
    s.append(f'<rect x="20" y="{y}" width="{w-40}" height="62" rx="14" fill="{CAJA}" stroke="{REPO}" stroke-width="2.4"/>' + t(w / 2, y + 27, 'Este repositorio', REPO, 19, True)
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
        fin = y
        y += 74
    lin.append(f'<path d="M{tx},{ini}V{fin}" stroke="{FUTURO}" stroke-width="2.6" stroke-dasharray="7 6"/>')
    s += [t(20, y + 14 + 20 * k, l, GRIS, 15, False, False) for k, l in enumerate(PIE)]
    guarda('proceso-celular.svg', w, y + 54, lin + s)


escritorio()
celular()

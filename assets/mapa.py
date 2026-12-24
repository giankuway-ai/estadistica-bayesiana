"""Genera mapa.svg y mapa-celular.svg: qué hay más allá del sílabo y con qué libro. Uso: python3 assets/mapa.py"""
from pathlib import Path

N, C, V, M = '#fb923c', '#22d3ee', '#4ade80', '#c084fc'     # curso, nivel 1, nivel 2, nivel 3
TXT, GRIS, EJE, FONDO, CAJA = '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'
DUR = 12
CAPS = ['1. Introducción', '2. Un parámetro', '3. Varios', '4. Inferencia', '5. Regresión', '6. Simulación']
# título, dos líneas, libro para empezar, de dónde viene, ¿empezado en el material extra?
NIVELES = [
    (C, 'Nivel 1 · Se abre desde el curso', [
        ('Decisión avanzada', '¿Cuántos datos necesito?', '¿Vale la pena medir más?', 'Gelman, cap. 9', 'cap. 4', 1),
        ('Revisar y comparar', '¿El modelo se parece a los', 'datos? ¿Cuál predice mejor?', 'Gelman, caps. 6 y 7', 'caps. 4 y 5', 0),
        ('MCMC', 'Simular de casi cualquier', 'posterior: Gibbs, Metropolis', 'Kruschke, cap. 7', 'cap. 6', 1),
        ('JAGS y Stan', 'Escribir el modelo y que el', 'programa haga la simulación', 'Kruschke, caps. 8 y 14', 'MCMC', 0)]),
    (V, 'Nivel 2 · Los modelos que más se usan', [
        ('Regresión avanzada', 'Datos atípicos y elegir', 'variables', 'Kruschke, caps. 17 y 18', 'cap. 5 y comparar modelos', 1),
        ('Logística y Poisson', 'Respuesta sí/no, conteos', 'o categorías', 'Kruschke, caps. 21 a 24', 'cap. 5 y MCMC', 1),
        ('Datos faltantes', 'Completar lo que falta sin', 'fingir que se conoce', 'Gelman, cap. 18', 'cap. 3 y MCMC', 0),
        ('Jerárquicos', 'Grupos que aprenden unos', 'de otros', 'Kruschke, cap. 9', 'cap. 3, MCMC y JAGS', 1)]),
    (M, 'Nivel 3 · Ramas: elige según tu interés', [
        ('Curvas flexibles', 'Procesos gaussianos,', 'splines y Dirichlet', 'Christensen, cap. 15', 'regresión avanzada', 0),
        ('Supervivencia', '¿Cuánto tarda en ocurrir', 'algo? Datos censurados', 'Christensen, caps. 12 y 13', 'logística y Poisson', 0),
        ('Mezclas', 'Grupos ocultos en los', 'datos', 'Gelman, cap. 22', 'MCMC', 0),
        ('En tiempo y espacio', 'Medidas repetidas y', 'mapas de enfermedades', 'Lesaffre, caps. 15 y 16', 'jerárquicos', 0),
        ('Redes bayesianas', 'Muchas variables conectadas;', 'aprendizaje automático', 'Barber, caps. 3 y 10', 'cap. 1; luego, regresión', 0),
        ('Pruebas diagnósticas', 'Sensibilidad, especificidad', 'y prevalencia', 'Christensen, cap. 14', 'caps. 1 y 2; luego, MCMC', 0),
        ('Series de tiempo', 'Estados que cambian y no', 'se observan', 'Barber, caps. 23 y 24', 'cap. 3; mezclas ayuda', 0),
        ('Modelos muy grandes', 'Aproximar cuando simular', 'es muy lento', 'Lee, cap. 10', 'cap. 6 y MCMC', 0)]),
]


def caja(x, y, w, h, col, t, celular):
    titulo, a, b, libro, viene, hecho = t
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="11" fill="{CAJA}" stroke="{col}" stroke-opacity=".55" stroke-width="1.5"/>'
         f'<text x="{x+13}" y="{y+26}" fill="{TXT}" font-size="{18 if celular else 16.5}" font-weight="700">{titulo}</text>')
    if hecho:
        s += f'<circle cx="{x+w-16}" cy="{y+20}" r="5.5" fill="{N}"/>'
    if celular:
        l = [(f'{a} {b}', GRIS, 14.5), (f'Libro: {libro}', col, 15), (f'Antes: {viene}', GRIS, 14)]
    else:
        l = [(a, GRIS, 13.5), (b, GRIS, 13.5), (libro, col, 14)]
    yy = y + 26
    for i, (txt, c, f) in enumerate(l):
        yy += 21 if celular or i < 2 else 25
        s += f'<text x="{x+13}" y="{yy}" fill="{c}" font-size="{f}"{" font-weight=\"600\"" if c == col else ""}>{txt}</text>'
    return s


def flecha(d, x, y, col, lado=0):
    punta = f'M{x-6},{y-5}L{x},{y}L{x-6},{y+5}' if lado else f'M{x-5},{y-6}L{x},{y}L{x+5},{y-6}'
    return f'<path d="{d}{punta}" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round"/>'


def guarda(archivo, w, h, x0, capas):
    """capas: una lista de SVG por nivel; se encienden en orden."""
    css = usos = ''
    for i in range(1, len(capas)):
        t = 4 + 17 * (i - 1)
        css += f'@keyframes n{i}{{0%,{t}%{{opacity:.22}}{t+7}%,95%{{opacity:1}}100%{{opacity:.22}}}}'
        usos += f'.n{i}{{animation:n{i} {DUR}s ease-in-out infinite}}'
    Path(__file__).with_name(archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n'
        f'<title>Del curso a los modelos avanzados: dieciséis temas en tres niveles y el libro para empezar cada uno</title>\n'
        f'<style>{css}@media (prefers-reduced-motion:no-preference){{{usos}}}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n'
        f'<text x="{x0}" y="40" fill="{TXT}" font-size="22" font-weight="700">¿Hasta dónde se puede llegar?</text>\n'
        + '\n'.join(f'<g class="n{i}">{"".join(c)}</g>' for i, c in enumerate(capas)) + '\n</svg>\n', encoding='utf-8')


def rotulo(x, y, txt, col):
    return f'<text x="{x}" y="{y}" fill="{col}" font-size="15.5" font-weight="700">{txt}</text>'


def leyenda(x, y):
    return f'<circle cx="{x+6}" cy="{y-5}" r="5.5" fill="{N}"/><text x="{x+18}" y="{y}" fill="{GRIS}" font-size="14">con ejercicios en el material extra</text>'


def escritorio():
    w, x0, cw, ch, g = 960, 28, 208, 104, 24
    col = lambda i: x0 + i * (cw + g)
    baja = lambda i: col(i) + (18 if i == 0 else cw - 40)      # la primera columna deja libre el rótulo
    capas = [[rotulo(x0, 72, 'El curso', N), leyenda(w - 280, 40)], [], [], []]
    k = (w - 2 * x0 - 5 * 10) / 6
    for i, c in enumerate(CAPS):
        x = x0 + i * (k + 10)
        capas[0].append(f'<rect x="{x:.1f}" y="82" width="{k:.1f}" height="38" rx="9" fill="{N}" fill-opacity=".12" stroke="{N}" stroke-width="1.5"/>'
                        f'<text x="{x+k/2:.1f}" y="106" fill="{TXT}" font-size="14.5" font-weight="600" text-anchor="middle">{c}</text>')
    y1, y2, y3 = 202, 382, 562
    for n, y in ((0, y1), (1, y2), (2, y3)):
        c, titulo, temas = NIVELES[n]
        capas[n + 1].append(rotulo(x0 + 34, y - 14, titulo, c))
        for i, t in enumerate(temas):
            capas[n + 1].append(caja(col(i % 4), y + (i // 4) * (ch + 16), cw, ch, c, t, False))
    # curso -> nivel 1
    for de, a in ((3, 0), (4, 1), (5, 2)):
        x = x0 + de * (k + 10) + k / 2
        fin = baja(a)
        capas[1].append(flecha(f'M{x:.1f},124C{x:.1f},160 {fin},150 {fin},{y1-5}', fin, y1 - 5, C))
    capas[1].append(flecha(f'M{col(2)+cw+4},{y1+ch/2}H{col(3)-5}', col(3) - 5, y1 + ch / 2, C, 1))
    # nivel 1 -> nivel 2
    b = y1 + ch
    for de, a in ((1, 0), (2, 1), (2, 2), (3, 3)):
        x, fin = col(de) + cw / 2 + (a - de) * 20 + 30, baja(a)
        capas[2].append(flecha(f'M{x},{b+4}C{x},{b+44} {fin},{b+30} {fin},{y2-5}', fin, y2 - 5, V))
    # nivel 2 -> nivel 3
    b = y2 + ch
    for i in range(4):
        x = baja(i)
        capas[3].append(flecha(f'M{x},{b+4}V{y3-5}', x, y3 - 5, M))
    guarda('mapa.svg', w, y3 + 2 * ch + 16 + 24, x0, capas)


def celular():
    w, x0, cw, ch = 440, 20, 400, 102
    capas = [[leyenda(x0, 66), rotulo(x0, 100, 'El curso', N)]]
    for i, c in enumerate(CAPS):
        x, y = x0 + (i % 2) * 204, 112 + (i // 2) * 44
        capas[0].append(f'<rect x="{x}" y="{y}" width="196" height="36" rx="9" fill="{N}" fill-opacity=".12" stroke="{N}" stroke-width="1.5"/>'
                        f'<text x="{x+98}" y="{y+23.5}" fill="{TXT}" font-size="15" font-weight="600" text-anchor="middle">{c}</text>')
    y = 250
    for c, titulo, temas in NIVELES:
        capa = [flecha(f'M{w/2},{y}V{y+24}', w / 2, y + 24, c), rotulo(x0, y + 50, titulo, c)]
        y += 64
        for t in temas:
            capa.append(caja(x0, y, cw, ch, c, t, True))
            y += ch + 12
        capas.append(capa)
    guarda('mapa-celular.svg', w, y + 12, x0, capas)


escritorio()
celular()

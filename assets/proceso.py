"""Genera proceso.svg y proceso-celular.svg: cómo se construyó el repositorio. Uso: python3 assets/proceso.py"""
from pathlib import Path

N, C, V, M, P = '#fb923c', '#22d3ee', '#4ade80', '#c084fc', '#f472b6'     # un color por fase
TXT, GRIS, EJE, FONDO, CAJA = '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'
DUR = 18
# letra, color, nombre, dos líneas
FUENTES = [
    ('A', '#fb923c', 'Fotos de clase', '348: pizarras,', 'cuadernos y exámenes'),
    ('B', '#facc15', 'Diapositivas', '6 capítulos,', '84 páginas'),
    ('C', '#4ade80', 'Prácticas dirigidas', '6 hojas de', 'ejercicios'),
    ('D', '#22d3ee', 'Código en R', '5 scripts del profesor', 'y 4 bases de datos'),
    ('E', '#60a5fa', 'Distribuciones', 'la tabla de Gelman', 'que se usa en clase'),
    ('F', '#c084fc', 'Gelman y Lee', '2 libros y sus', '2 solucionarios'),
    ('G', '#f472b6', 'Otros 10 libros', 'Kruschke, Berger,', 'Barber, Lesaffre…'),
    ('H', '#a3acb7', 'Sílabo', 'las 6 unidades', 'y sus temas'),
]
USA = ['ABCDEFGH', 'A', 'A', 'ABC', 'ABDE', 'CDE', 'F', 'ABCDEF', 'B', '', '', 'FGH', '', '', '']      # fuentes de cada paso
FASES = ['Leer', 'Explicar', 'Mostrar', 'Compartir y seguir', 'Próximos pasos']
HECHOS = 12      # de aquí en adelante, los pasos van punteados
PASOS = [
    (N, 'Reunir', 'Lo del curso y, después,', 'los 12 libros'),
    (N, 'Filtrar', 'Más contraste, sin repetidas:', 'quedan 215 fotos'),
    (N, 'Transcribir', 'Gemini pasa cada foto', 'a texto y LaTeX'),
    (C, 'Ordenar', 'Cada foto a su lugar', 'en los 6 capítulos'),
    (C, 'Revisar apuntes', 'Teoría, ejemplos y exámenes,', 'recalculados en R'),
    (C, 'Resolver', '135 preguntas de práctica,', 'con las etapas del profesor'),
    (V, 'Sumar libros', '182 ejercicios más, citados', 'con libro y página'),
    (V, 'Armar la página', 'Colores, diagramas y el', 'modo «Resolverla yo»'),
    (V, 'Animar', 'Un ejemplo en movimiento', 'por cada capítulo'),
    (M, 'Comprobar', 'Fórmulas, botones y vista', 'en celular, en el navegador'),
    (M, 'Publicar', 'GitHub y 12 archivos HTML', 'que abren sin internet'),
    (M, 'Trazar el mapa', '71 temas en 11 rutas,', 'sacados de 12 libros'),
    (P, 'Videos', 'Explicar cada capítulo', 'en YouTube'),
    (P, 'Clips cortos', 'Una idea por video,', 'para TikTok'),
    (P, 'Estudiar', 'Todo el material en un', 'sistema de estudio'),
]

# icono animado de cada paso, en 36 x 30; {c} es el color. Sin animación queda dibujado completo
ICONOS = [
    # fotos que se apilan
    '<rect class="cae a" x="0" y="8" width="22" height="16" rx="2"/><rect class="cae b" x="6" y="4" width="22" height="16" rx="2"/>'
    '<g class="cae d"><rect x="12" y="0" width="22" height="16" rx="2"/><path d="M14,13l5,-6l4,4l3,-3l6,5"/></g>',
    # embudo por el que caen gotas
    '<path d="M4,2H32L21,14V25L15,28V14Z"/><circle class="gota a" cx="13" cy="6" r="2" fill="{c}"/><circle class="gota b" cx="22" cy="6" r="2" fill="{c}"/>',
    # líneas que se escriben
    '<path class="raya a" pathLength="1" d="M2,5H34"/><path class="raya b" pathLength="1" d="M2,13H28"/><path class="raya d" pathLength="1" d="M2,21H32"/>',
    # fichas que entran en su carpeta
    '<path d="M2,12V28H34V12H19L16,8H2Z"/><rect class="entra a" x="6" y="15" width="6" height="8" fill="{c}"/>'
    '<rect class="entra b" x="15" y="15" width="6" height="8" fill="{c}"/><rect class="entra d" x="24" y="15" width="6" height="8" fill="{c}"/>',
    # curva que se recalcula
    '<path d="M2,27H34"/><path class="raya a" pathLength="1" d="M2,26C12,26 12,4 18,4S24,26 34,26"/>',
    # escalera, un paso a la vez
    '<path class="sube a" d="M2,28V22H11V28Z" fill="{c}"/><path class="sube b" d="M13,28V14H22V28Z" fill="{c}"/><path class="sube d" d="M24,28V5H33V28Z" fill="{c}"/>',
    # libros que entran al estante
    '<path d="M2,28H34"/><rect class="cae a" x="4" y="6" width="7" height="22" rx="1"/><rect class="cae b" x="13" y="2" width="7" height="26" rx="1"/>'
    '<path class="cae d" d="M23,8l7,-2l5,20l-7,2z"/>',
    # página que se llena
    '<rect x="2" y="1" width="32" height="27" rx="3"/><path d="M2,8H34"/><path class="raya a" pathLength="1" d="M7,14H29"/>'
    '<path class="raya b" pathLength="1" d="M7,19H22"/><path class="raya d" pathLength="1" d="M7,24H27"/>',
    # punto que recorre una curva
    '<path d="M2,27H34"/><path d="M2,25C12,25 12,5 18,5S24,25 34,25" opacity=".45"/><path class="raya a" pathLength="1" d="M2,25C12,25 12,5 18,5S24,25 34,25"/>'
    '<path d="M14,13V21L21,17Z" fill="{c}"/>',
    # celular con visto bueno
    '<rect x="9" y="0" width="18" height="29" rx="3"/><path class="raya a" pathLength="1" stroke-width="2.6" d="M13,15l4,4l7,-9"/>',
    # flecha que sube
    '<path d="M4,20V28H32V20"/><path class="vuela" d="M18,21V3M11,10L18,3L25,10"/>',
    # rutas que salen de un punto
    '<path class="raya a" pathLength="1" d="M5,15H14L22,5H31"/><path class="raya b" pathLength="1" d="M5,15H31"/><path class="raya d" pathLength="1" d="M5,15H14L22,25H31"/>'
    '<circle cx="5" cy="15" r="3.5" fill="{c}"/><circle cx="31" cy="5" r="2.5" fill="{c}"/><circle cx="31" cy="15" r="2.5" fill="{c}"/><circle cx="31" cy="25" r="2.5" fill="{c}"/>',
    # pantalla con botón de reproducir
    '<rect x="1" y="3" width="34" height="23" rx="5"/><path class="vuela" d="M14,9V20L23,14.5Z" fill="{c}"/>',
    # celular con reproducir
    '<rect x="9" y="0" width="18" height="29" rx="3"/><path class="vuela" d="M15,9V19L23,14Z" fill="{c}"/>',
    # lista que se va marcando
    '<path class="raya a" pathLength="1" d="M2,5l3,3l5,-6"/><path class="raya b" pathLength="1" d="M2,15l3,3l5,-6"/><path class="raya d" pathLength="1" d="M2,25l3,3l5,-6"/><path d="M16,6H34M16,16H34M16,26H34"/>',
]
MINI = {
    'cae': '0%,8%{opacity:0;transform:translateY(-8px)}22%,92%{opacity:1;transform:none}100%{opacity:0}',
    'gota': '0%{opacity:0;transform:none}15%{opacity:1}55%{opacity:1;transform:translate(var(--x,4px),16px)}70%,100%{opacity:0;transform:translate(var(--x,4px),20px)}',
    'raya': '0%,8%{stroke-dashoffset:1}35%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:1}',
    'entra': '0%,8%{opacity:0;transform:translateY(-14px)}28%,92%{opacity:1;transform:none}100%{opacity:0}',
    'sube': '0%,8%{transform:scaleY(0)}28%,92%{transform:none}100%{transform:scaleY(0)}',
    'vuela': '0%,100%{transform:translateY(3px)}50%{transform:translateY(-2px)}',
}


def ficha(x, y, letra, col, r=9):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/><text x="{x}" y="{y+r*.48:.1f}" fill="{FONDO}" font-size="{r*1.35:.1f}" '
            f'font-weight="700" text-anchor="middle">{letra}</text>')


def genera(archivo, w, cols, cw, ch, gx, gy, x0, y0, fcols):
    fw, fh = (w - 2 * x0 - (fcols - 1) * 12) / fcols, 84
    fy = y0 - 18
    y0 += -(-len(FUENTES) // fcols) * (fh + 12) + 44
    filas = -(-len(PASOS) // cols)
    h = y0 + filas * ch + (filas - 1) * gy + 58
    css, cajas, flechas, xy = [], [], [], []
    for i in range(len(PASOS)):
        f, c = divmod(i, cols)
        c = c if f % 2 == 0 else cols - 1 - c              # recorrido en zigzag
        xy.append((x0 + c * (cw + gx), y0 + f * (ch + gy)))
    for i, (col, titulo, a, b) in enumerate(PASOS):
        x, y = xy[i]
        t = 2 + 6 * i
        punt = ' stroke-dasharray="7 6"' if i >= HECHOS else ''
        css.append(f'@keyframes p{i}{{0%,{t}%{{opacity:0}}{t+3}%,96%{{opacity:1}}99%,100%{{opacity:0}}}}')
        cajas.append(
            f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="12" fill="{FONDO if punt else CAJA}" stroke="{EJE}"{punt}/>'
            f'<circle cx="{x+30}" cy="{y+31}" r="15" fill="{EJE}"/>'
            f'<g class="p{i}"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="12" fill="{col}" fill-opacity="{.03 if punt else .08}" stroke="{col}" stroke-width="2"{punt}/>'
            f'<circle cx="{x+30}" cy="{y+31}" r="15" fill="{col}" fill-opacity=".3" stroke="{col}" stroke-width="1.5"/></g>'
            f'<text x="{x+30}" y="{y+36.5}" fill="{TXT}" font-size="15" font-weight="700" text-anchor="middle">{i+1}</text>'
            f'<text x="{x+54}" y="{y+37}" fill="{TXT}" font-size="18" font-weight="700">{titulo}</text>'
            f'<text x="{x+18}" y="{y+68}" fill="{GRIS}" font-size="15">{a}</text>'
            f'<text x="{x+18}" y="{y+88}" fill="{GRIS}" font-size="15">{b}</text>'
            + ''.join(ficha(x + 27 + 23 * k, y + 110, l, dict((f[0], f[1]) for f in FUENTES)[l]) for k, l in enumerate(USA[i])) +
            f'<g class="ico" transform="translate({x+cw-50},{y+15})" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            f'{ICONOS[i].replace("{c}", col)}</g>')
        if i:
            px, py = xy[i - 1]
            if py == y:
                s = 1 if x > px else -1
                ini, fin = (px + cw + 5, x - 5) if s > 0 else (px - 5, x + cw + 5)
                cy = y + ch / 2
                d = f'M{ini},{cy}H{fin}M{fin-6*s},{cy-5}L{fin},{cy}L{fin-6*s},{cy+5}'
            else:
                cx, fin = x + cw / 2, y - 5
                d = f'M{cx},{py+ch+5}V{fin}M{cx-5},{fin-6}L{cx},{fin}L{cx+5},{fin-6}'
            linea = f'<path{punt} d="{d}" fill="none" stroke-width="2.2" stroke-linecap="round" stroke="'
            flechas.append(f'{linea}{EJE}"/><g class="p{i}">{linea}{col}"/></g>')
    fases = [f'<text x="{x0}" y="{fy-10}" fill="{TXT}" font-size="17" font-weight="700">Las fuentes</text>']
    for k, (letra, col, nombre, a, b) in enumerate(FUENTES):
        x, y = x0 + k % fcols * (fw + 12), fy + k // fcols * (fh + 12)
        fases.append(f'<rect x="{x:.1f}" y="{y}" width="{fw:.1f}" height="{fh}" rx="10" fill="{CAJA}" stroke="{col}" stroke-opacity=".6" stroke-width="1.5"/>'
                     + ficha(x + 19, y + 21, letra, col, 10)
                     + f'<text x="{x+36:.1f}" y="{y+26}" fill="{TXT}" font-size="15.5" font-weight="700">{nombre}</text>'
                     f'<text x="{x+12:.1f}" y="{y+51}" fill="{GRIS}" font-size="14">{a}</text><text x="{x+12:.1f}" y="{y+70}" fill="{GRIS}" font-size="14">{b}</text>')
    pie = ['Con ayuda de: Gemini (leer las fotos),', 'Claude (revisar y resolver) y R (calcular)']
    for k, l in enumerate([' '.join(pie)] if cols > 1 else pie):
        fases.append(f'<text x="{x0}" y="{h - (22 if cols > 1 else 36) + 19*k}" fill="{GRIS}" font-size="15">{l}</text>')
    for k, nombre in enumerate(FASES):
        x, y = min(xy[3*k:3*k+3])[0], min(b for _, b in xy[3*k:3*k+3]) - 14
        lado = cols > 1 and k and k % 2 == 0
        fases.append(f'<text x="{w - x0 if lado else x}" y="{y}" fill="{PASOS[3*k][0]}" font-size="17" font-weight="700"{" text-anchor=\"end\"" if lado else ""}>{k+1}. {nombre}</text>')
    usos = ''.join(f'.p{i}{{animation:p{i} {DUR}s linear infinite}}' for i in range(len(PASOS)))
    css += [f'@keyframes {n}{{{k}}}' for n, k in MINI.items()]
    usos += ''.join(f'.{n}{{animation:{n} {2.4 if n == "vuela" else 4.2}s ease-in-out infinite}}' for n in MINI)
    usos += '.a{animation-delay:0s}.b{animation-delay:.35s;--x:-4px}.d{animation-delay:.7s}'
    fijo = '.raya{stroke-dasharray:1}.sube{transform-box:fill-box;transform-origin:bottom;fill-opacity:.35}.cae{fill:#161b22}'
    Path(__file__).with_name(archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n'
        f'<title>Cómo se construyó este repositorio, en doce pasos, y tres que vienen</title>\n'
        f'<style>{fijo}{"".join(css)}@media (prefers-reduced-motion:no-preference){{{usos}}}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n'
        f'<text x="{x0}" y="42" fill="{TXT}" font-size="22" font-weight="700">De ocho fuentes a este repositorio</text>\n'
        + '\n'.join(fases + flechas + cajas) + '\n</svg>\n', encoding='utf-8')


genera('proceso.svg', 900, 3, 256, 130, 30, 52, 36, 98, 4)
genera('proceso-celular.svg', 440, 1, 392, 130, 0, 34, 24, 98, 2)

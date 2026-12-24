"""Genera mapa.svg (temas y MCMC), mapa-libros.svg (libros y metas), sus versiones de celular y las tablas de mas-alla-del-silabo.md a partir de temas.py. Uso: python3 assets/mapa.py

"""
import re
from collections import Counter
from textwrap import wrap
from pathlib import Path
from temas import SALE, codigo, VISTO, TOTAL_VISTO, CLASICOS, CAPITULOS, TOTAL, LIBROS, CURSO, cita, enlace, capitulo, ramas, sin_ubicar

N, TXT, GRIS, FONDO, CAJA = '#fb923c', '#e6edf3', '#a3acb7', '#0d1117', '#161b22'
AQUI = Path(__file__).parent
DOC = AQUI.parent / 'material/00-curso/mas-alla-del-silabo.md'
DOC_LIBROS = DOC.with_name('los-12-libros.md')
assert not sin_ubicar(), sin_ubicar()
PASO = 118      # ancho de un tema en el mapa de computadora


def t(x, y, s, c=TXT, f=13.5, b=False, a='start'):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{f}" text-anchor="{a}"{" font-weight=\"700\"" if b else ""}>{s}</text>'


def eme(x, y):
    return f'<circle cx="{x}" cy="{y}" r="8" fill="{TXT}" stroke="{CAJA}" stroke-width="2"/>' + t(x, y + 4, 'M', FONDO, 11, True, 'middle')


def estacion(x, y, n, col, hecho, mcmc, clasico=False):
    return (f'<circle cx="{x}" cy="{y}" r="12" fill="{N if hecho else FONDO}" stroke="{N if hecho else col}" stroke-width="2.5"{" stroke-dasharray=\"4 3.5\"" if clasico else ""}/>'
            + t(x, y + 4.5, n, FONDO if hecho else TXT, 12.5, True, 'middle') + (eme(x + 17, y - 12) if mcmc else ''))


def curso(x, y, col, cod):
    """Un tema visto con el profesor: placa rellena con su código."""
    return f'<rect x="{x-15}" y="{y-12}" width="30" height="24" rx="6" fill="{col}"/>' + t(x, y + 5, cod, FONDO, 13.5, True, 'middle')


def rama(x, y, g, f):
    """Nombre de la rama y, con el color de su capítulo, los temas del curso de los que sale."""
    de = ' '.join(f'<tspan fill="{CAPITULOS[int(c[0])-1][0]}">{c}</tspan>' for c in SALE[g].split())
    return t(x, y, f'{g} <tspan fill="{TXT}">←</tspan> {de}', GRIS, f, True)


def leyenda(x, y, dx, dy, ex, ey):
    return (f'<circle cx="{x+8}" cy="{y-5}" r="8" fill="{N}"/>' + t(x + 24, y, 'ya tiene ejercicios en la repo', GRIS, 14)
            + eme(x + dx + 8, y + dy - 5) + t(x + dx + 24, y + dy, 'suele necesitar MCMC', GRIS, 14)
            + f'<circle cx="{x+ex+8}" cy="{y+ey-5}" r="8" fill="{FONDO}" stroke="{GRIS}" stroke-width="2" stroke-dasharray="3.5 2.8"/>' + t(x + ex + 24, y + ey, 'clásico, para comparar', GRIS, 14))


def visto(k, vio):
    return f'En el curso: {vio}' if k <= 6 else vio[0].upper() + vio[1:]


def libros_de(temas, tope=4):
    """Libros de una rama: primero los que abren más temas."""
    abre, todos = Counter(x[3][0][0] for x in temas), Counter(l for x in temas for l in {c[0] for c in x[3]} - {'P'})
    ls = [LIBROS[l][0] for l in sorted(todos, key=lambda l: (-abre[l], -todos[l], LIBROS[l][0]))]
    ls = ls[:tope] + ([f'{len(ls)-tope} más'] if len(ls) > tope else []) + (['papers'] if any(c[0] == 'P' for x in temas for c in x[3]) else [])
    return ', '.join(ls[:-1]) + ' y ' + ls[-1] if len(ls) > tope or ls[-1] == 'papers' and len(ls) > 1 else ', '.join(ls)


def libros_total():
    n = Counter(l for _, _, r in ramas() for x in r[3] for l in {c[0] for c in x[3]} - {'P'})
    return ' · '.join(f'{LIBROS[l][0]} {k}' for l, k in sorted(n.items(), key=lambda p: (-p[1], LIBROS[p[0]][0])))


def guarda(archivo, w, h, titulo, css, cuerpo):
    (AQUI / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n'
        f'<title>{titulo}</title>\n<style>{css}</style>\n<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(cuerpo) + '\n</svg>\n', encoding='utf-8')


def bloque(x, y, w, h, col):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{CAJA}" stroke="{col}" stroke-opacity=".45"/>'


def filas(rs):
    """Reparte las ramas de un capítulo en filas de hasta ocho temas."""
    f = [[]]
    for r in rs:
        if sum(len(q[3]) for q in f[-1]) + len(r[3]) > 8:
            f.append([])
        f[-1].append(r)
    return f


TITULO = f'{TOTAL_VISTO} temas vistos en el curso y {TOTAL} más allá del sílabo'


def temas_escritorio():
    w, x0, y, d = 1000, 28, 170, 0
    s = [t(x0, 42, 'Mapa completo: del curso a todo lo que sigue', TXT, 24, True), t(x0, 70, f'{TOTAL_VISTO} temas que ya viste en el curso, y {TOTAL} para seguir.', GRIS, 15),
         curso(x0 + 15, 97, TXT, '2f'), t(x0 + 38, 102, 'visto con el profesor', GRIS, 14), t(218, 102, f'<tspan fill="{TXT}" font-weight="700">← 2f</tspan>  sale de ese tema', GRIS, 14), leyenda(x0, 130, 240, 0, 430, 0)]
    css, mov = '.tren{opacity:0}', ''
    for k, (col, nom, vio, rs) in enumerate(CAPITULOS, 1):
        fs, n = filas(rs), 0
        s += [bloque(x0 - 12, y - 14, w - 2 * x0 + 24, 42 + 98 * (len(fs) + (k in VISTO)), col), t(x0 + 4, y + 12, nom, col, 18, True)]
        if k > 6:
            s.append(t(w - x0 - 4, y + 12, visto(k, vio), GRIS, 14.5, a='end'))
        y += 26
        if k in VISTO:
            a, yl, v = x0 + 59, y + 36, VISTO[k][1]
            s += [f'<rect x="{x0-4}" y="{y-3}" width="{w-2*x0+8}" height="87" rx="10" fill="{col}" fill-opacity=".1"/>', t(a - 52, y + 13, 'En el curso', col, 13.5, True),
                  f'<path d="M{a},{yl}H{a+PASO*(len(v)-1)}" stroke="{col}" stroke-width="4"/>']
            for i, r in enumerate(v):
                s += [curso(a + PASO * i, yl, col, f'{k}{"abcdefgh"[i]}')] + [t(a + PASO * i, yl + 29 + 16 * q, l, TXT, 13, a='middle') for q, l in enumerate(r.split('|'))]
            y += 98
        for f in fs:
            c = 0
            for g, _, _, temas in f:
                a, yl, largo = x0 + PASO * c + 59, y + 36, PASO * (len(temas) - 1)
                s += [rama(a - 52, y + 13, g, 12 if len(temas) == 1 else 13.5), f'<path d="M{a},{yl}H{a+largo}" stroke="{col}" stroke-width="4" opacity=".7"/>', f'<circle class="tren r{d}" cx="{a}" cy="{yl}" r="4.5" fill="#fff"/>']
                css += f'@keyframes r{d}{{0%{{opacity:0;transform:none}}8%,80%{{opacity:1}}80%{{transform:translateX({largo}px)}}88%,100%{{opacity:0;transform:translateX({largo}px)}}}}'
                mov += f'.r{d}{{animation:r{d} {2+len(temas)*.9:.1f}s ease-in-out {d*.3:.1f}s infinite}}'
                d += 1
                for i, (nombre, rotulo, _, _, hecho, mcmc) in enumerate(temas):
                    n, x = n + 1, a + PASO * i
                    s.append(estacion(x, yl, n, col, hecho, mcmc, nombre in CLASICOS))
                    s += [t(x, yl + 29 + 16 * q, l, TXT, 13, a='middle') for q, l in enumerate(rotulo.split('|'))]
                c += len(temas)
            y += 98
        y += 28
    guarda('mapa.svg', w, y - 4, TITULO, css + f'@media (prefers-reduced-motion:no-preference){{{mov}}}', s)


def temas_celular():
    w, x0, y = 440, 20, 188
    s = [t(x0, 38, 'Mapa completo: el curso y lo que sigue', TXT, 21, True), t(x0, 62, f'{TOTAL_VISTO} temas que ya viste, y {TOTAL} para seguir', GRIS, 15),
         curso(x0 + 15, 85, TXT, '2f'), t(x0 + 38, 90, 'visto con el profesor', GRIS, 14), t(x0 + 200, 90, f'<tspan fill="{TXT}" font-weight="700">← 2f</tspan>  sale de ese tema', GRIS, 14), leyenda(x0, 118, 0, 24, 0, 48)]
    for k, (col, nom, vio, rs) in enumerate(CAPITULOS, 1):
        i0, y0, n, c = len(s), y, 0, []
        c.append(t(x0 + 2, y + 26, nom, col, 18, True))
        y += 47
        if k in VISTO:
            v, y1 = VISTO[k][1], y - 11
            medio = -(-len(v) // 2)
            c += ['', t(x0 + 2, y + 8, 'En el curso', col, 14, True)]
            hueco, y = len(c) - 2, y + 38
            for xs, m in ((x0 + 14, medio), (x0 + 214, len(v) - medio)):
                if m > 1:
                    c.append(f'<path d="M{xs},{y}V{y+(m-1)*46}" stroke="{col}" stroke-width="4"/>')
            for i, r in enumerate(v):
                xs, ys, ls = x0 + 14 + 200 * (i // medio), y + 46 * (i % medio), r.split('|')
                c.append(curso(xs, ys, col, f'{k}{"abcdefgh"[i]}'))
                c += [t(xs + 27, ys + (5 if len(ls) == 1 else -3 + 17 * q), l, TXT, 14.5) for q, l in enumerate(ls)]
            y += (medio - 1) * 46 + 26
            c[hueco] = f'<rect x="14" y="{y1}" width="{w-28}" height="{y-y1}" rx="10" fill="{col}" fill-opacity=".1"/>'
            y += 12
        for l in wrap(visto(k, vio), 52) if k > 6 else []:
            c.append(t(x0 + 2, y, l, GRIS, 14))
            y += 19
        for g, _, _, temas in rs:
            c.append(rama(x0 + 2, y + 14, g, 14))
            y += 44
            medio = -(-len(temas) // 2)
            for xs, m in ((x0 + 14, medio), (x0 + 214, len(temas) - medio)):
                if m > 1:
                    c.append(f'<path d="M{xs},{y}V{y+(m-1)*46}" stroke="{col}" stroke-width="4" opacity=".7"/>')
            for i, (nombre, rotulo, _, _, hecho, mcmc) in enumerate(temas):
                n += 1
                xs, ys = x0 + 14 + 200 * (i // medio), y + 46 * (i % medio)
                ls = rotulo.split('|')
                c.append(estacion(xs, ys, n, col, hecho, mcmc, nombre in CLASICOS))
                c += [t(xs + 27, ys + (5 if len(ls) == 1 else -3 + 17 * q), l, TXT, 14.5) for q, l in enumerate(ls)]
            y += (medio - 1) * 46 + 32
        s += [bloque(8, y0, w - 16, y - y0, col)] + c
        y += 14
    guarda('mapa-celular.svg', w, y, TITULO, '', s)


def libros_escritorio():
    w, x0, y = 1000, 28, 104
    s = [t(x0, 42, '¿Qué libro uso para cada rama?', TXT, 24, True), t(x0, 70, 'A la derecha, los libros: primero el que abre más temas. Debajo del nombre, lo que puedes hacer al terminar.', GRIS, 15)]
    for k, (col, nom, vio, rs) in enumerate(CAPITULOS, 1):
        s += [bloque(x0 - 12, y - 14, w - 2 * x0 + 24, 42 + 52 * len(rs), col), t(x0 + 4, y + 12, nom, col, 18, True)]
        y += 42
        for g, meta, _, temas in rs:
            s += [t(x0 + 4, y, g, TXT, 15.5, True), t(w - x0 - 4, y, libros_de(temas), col, 14.5, a='end'), t(x0 + 4, y + 20, meta[0].upper() + meta[1:], GRIS, 14)]
            y += 52
        y += 12
    s.append(t(x0, y + 6, 'En cuántos temas ayuda cada libro', TXT, 15.5, True))
    ls = wrap(libros_total(), 125)
    s += [t(x0, y + 30 + 21 * q, l.strip(' ·'), GRIS, 14.5) for q, l in enumerate(ls)]
    guarda('mapa-libros.svg', w, y + 30 + 21 * len(ls), 'Libros para cada rama y lo que puedes hacer al terminarla', '', s)


def libros_celular():
    w, x0, y = 440, 20, 92
    s = [t(x0, 38, '¿Qué libro uso para cada rama?', TXT, 22, True), t(x0, 64, 'Primero, el libro que abre más temas.', GRIS, 15)]
    for col, nom, _, rs in CAPITULOS:
        y0, c = y, [t(x0 + 2, y + 26, nom, col, 18, True)]
        y += 54
        for g, meta, _, temas in rs:
            c.append(t(x0 + 2, y, g, TXT, 15.5, True))
            y += 20
            for l, f in [(l, GRIS) for l in wrap(meta[0].upper() + meta[1:], 52)] + [(l, col) for l in wrap(libros_de(temas), 52)]:
                c.append(t(x0 + 2, y, l, f, 14))
                y += 19
            y += 13
        s += [bloque(8, y0, w - 16, y - y0 - 12, col)] + c
        y += 4
    s.append(t(x0, y + 18, 'En cuántos temas ayuda cada libro', TXT, 16, True))
    y += 42
    for l in wrap(libros_total(), 52):
        s.append(t(x0, y, l.strip(' ·'), GRIS, 14.5))
        y += 20
    guarda('mapa-libros-celular.svg', w, y, 'Libros para cada rama y lo que puedes hacer al terminarla', '', s)


def tablas():
    s = ''
    for k, (_, nom, vio, rs) in enumerate(CAPITULOS, 1):
        todos = [x for r in rs for x in r[3]]
        con = sum(bool(x[4]) for x in todos)
        s += (f'<details>\n<summary><b>{nom if nom[0].isdigit() else f"{k}. {nom}"}</b>: {len(todos)} temas' + (f', {con} con 🟠' if con else '') + f'</summary>\n\n') + (f'**✅ [En el curso](../{VISTO[k][0]}):** ' + ' · '.join(f'**{k}{"abcdefgh"[i]}** {r.replace("|", " ")}' for i, r in enumerate(VISTO[k][1])) if k in VISTO else visto(k, vio)) + '.\n\n'
        n = 0
        for g, meta, proyecto, temas in rs:
            s += f'**{g}.** Sale de ' + ' y '.join(', '.join(f'{c} ({codigo(c)[1]})' for c in SALE[g].split()).rsplit(', ', 1)) + f'. Al terminar puedes {meta}.\n\n| | Tema | Qué responde | Empieza por | Además |\n|---|---|---|---|---|\n'
            for tema, _, pregunta, refs, hecho, mcmc in temas:
                n += 1
                s += f'| {k}.{n} | {"🟠 " if hecho else ""}**{tema}**{" Ⓜ️" if mcmc else ""}{" ⚪" if tema in CLASICOS else ""} | {pregunta} | {cita(refs[0])} | {" · ".join([*map(cita, refs[1:])] + ([f"**[material completo]({hecho})**" if hecho.startswith("http") else f"[caso en R]({hecho})"] if isinstance(hecho, str) else [])) or "-"} |\n'
            s += '\n' + (f'*Proyecto para cerrar:* {proyecto}.\n\n' if proyecto else '')
        s += '</details>\n\n'
    lib = '| Libro | Lo que ya cubre el curso, o es introducción | Lo que abre: capítulo del libro → bloque del mapa |\n|---|---|---|\n'
    for l, (n, _) in LIBROS.items():
        d = {}
        for k, _, r in ramas():
            for tema in r[3]:
                for b, donde, _ in tema[3]:
                    if b == l != 'P' and capitulo(donde):
                        d.setdefault(capitulo(donde), set()).add(k)
        lib += f'| [{n}]({enlace(l)}) | {", ".join(map(str, CURSO.get(l, []))) or "-"} | ' + ' · '.join(f'{c} → {", ".join(map(str, sorted(v)))}' for c, v in sorted(d.items())) + ' |\n'
    for arch, marca, txt in ((DOC, 'temas', s), (DOC_LIBROS, 'libros', lib)):
        doc, n = re.subn(rf'(<!-- {marca} -->\n).*?(<!-- /{marca} -->)', lambda m: m[1] + '\n' + txt + '\n' + m[2], arch.read_text(encoding='utf-8'), flags=re.S)
        assert n == 1, marca
        arch.write_text(doc, encoding='utf-8')


temas_escritorio()
temas_celular()
libros_escritorio()
libros_celular()
tablas()

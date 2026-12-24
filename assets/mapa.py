"""Genera mapa.svg (temas y MCMC), mapa-libros.svg (niveles, libros y metas), sus versiones de celular y las tablas de mas-alla-del-silabo.md a partir de temas.py. Uso: python3 assets/mapa.py"""
import re
from collections import Counter
from textwrap import wrap
from pathlib import Path
from temas import RUTAS, TOTAL, LIBROS, CURSO, cita, capitulo, sin_ubicar

N, TXT, GRIS, EJE, FONDO, CAJA = '#fb923c', '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'
AQUI = Path(__file__).parent
DOC = AQUI.parent / 'material/00-curso/mas-alla-del-silabo.md'
assert not sin_ubicar(), sin_ubicar()
CAPS = ['1. Introducción', '2. Un parámetro', '3. Varios', '4. Inferencia', '5. Regresión', '6. Simulación']
# ruta con la que empieza cada nivel: (título, explicación)
NIVELES = {1: ('Nivel 1 · Se abre desde el curso', 'empieza por aquí'), 5: ('Nivel 2 · Los modelos que más se usan', 'después de la ruta 3'),
           8: ('Nivel 3 · Según tu interés', 'elige una, no hacen falta todas')}


def libros_de(temas, tope=4):
    """Libros de una ruta: primero los que abren más temas."""
    abre, todos = Counter(x[3][0][0] for x in temas), Counter(l for x in temas for l in {c[0] for c in x[3]})
    ls = [LIBROS[l][0] for l in sorted(todos, key=lambda l: (-abre[l], -todos[l]))]
    return 'Libros: ' + ', '.join(ls[:tope]) + (f' y {len(ls)-tope} más' if len(ls) > tope else '')


def libros_total():
    n = Counter(l for r in RUTAS for x in r[6] for l in {c[0] for c in x[3]})
    return ' · '.join(f'{LIBROS[l][0]} {k}' for l, k in n.most_common())


def t(x, y, s, c=TXT, f=13, extra=''):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{f}" {extra}>{s}</text>'


def estacion(x, y, i, col, hecho):
    return (f'<circle cx="{x}" cy="{y}" r="11.5" fill="{N if hecho else FONDO}" stroke="{N if hecho else col}" stroke-width="2.5"/>'
            + t(x, y + 4.5, i, FONDO if hecho else TXT, 13, 'font-weight="700" text-anchor="middle"'))


def leyenda(x, y, vertical=False):
    dx, dy = (0, 24) if vertical else (250, 0)
    return (f'<circle cx="{x+8}" cy="{y-5}" r="8" fill="{N}"/>' + t(x + 24, y, 'ya tiene ejercicios en la repo', GRIS, 14)
            + f'<rect x="{x+dx+5}" y="{y+dy-15}" width="6" height="19" rx="3" fill="{TXT}"/>' + t(x + dx + 24, y + dy, 'desde aquí necesitas MCMC', GRIS, 14))


def guarda(archivo, w, h, css, cuerpo):
    (AQUI / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n'
        f'<title>Mapa de {TOTAL} temas en {len(RUTAS)} rutas que salen de los capítulos del curso</title>\n<style>{css}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n{cuerpo}\n</svg>\n', encoding='utf-8')


def escritorio():
    w, x0, x1, paso, alto, y0 = 1000, 28, 184, 124, 108, 104
    s = [t(x0, 42, '¿Hasta dónde se puede llegar?', TXT, 24, 'font-weight="700"'),
         t(x0, 68, f'{TOTAL} temas en {len(RUTAS)} rutas. Cada una sale de un capítulo del curso.', GRIS, 15), leyenda(500, 68)]
    css = '.tren{opacity:0}'
    mov = ''
    for k, (col, nombre, sale, mcmc, _, _, temas) in enumerate(RUTAS):
        y = y0 + k * alto
        yl, fin = y + 46, x1 + (len(temas) - 1) * paso
        s.append(f'<path d="M{x0},{y-2}H{w-x0}" stroke="{EJE}" stroke-width="1"/>' + t(x0, y + 20, nombre, col, 16.5, 'font-weight="700"')
                 + f'<path d="M{x0+90},{yl}H{fin}" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity=".75"/>'
                 f'<rect x="{x0}" y="{yl-14}" width="92" height="28" rx="8" fill="{CAJA}" stroke="{N}" stroke-width="1.5"/>'
                 + t(x0 + 46, yl + 5, sale, TXT, 13.5, 'font-weight="600" text-anchor="middle"')
                 + f'<circle class="tren t{k}" cx="{x0+100}" cy="{yl}" r="5" fill="#fff"/>')
        for i, (_, rotulo, _, _, hecho) in enumerate(temas, 1):
            x = x1 + (i - 1) * paso
            if i == mcmc:
                s.append(f'<rect x="{x-paso/2+3}" y="{yl-13}" width="6" height="26" rx="3" fill="{TXT}"/>')
            s.append(estacion(x, yl, i, col, hecho))
            for j, l in enumerate(rotulo.split('|')):
                s.append(t(x, yl + 29 + 16 * j, l, TXT, 13.5, 'text-anchor="middle"'))
        css += f'@keyframes t{k}{{0%{{opacity:0;transform:none}}6%{{opacity:1}}80%{{opacity:1;transform:translateX({fin-x0-100}px)}}88%,100%{{opacity:0;transform:translateX({fin-x0-100}px)}}}}'
        mov += f'.t{k}{{animation:t{k} {len(temas)*1.3:.1f}s ease-in-out {k*.5:.1f}s infinite}}'
    guarda('mapa.svg', w, y0 + len(RUTAS) * alto + 6, css + f'@media (prefers-reduced-motion:no-preference){{{mov}}}', '\n'.join(s))


def celular():
    w, x0, y = 440, 20, 130
    s = [t(x0, 38, '¿Hasta dónde se puede llegar?', TXT, 23, 'font-weight="700"'), t(x0, 62, f'{TOTAL} temas en {len(RUTAS)} rutas', GRIS, 15), leyenda(x0, 88, True)]
    for col, nombre, sale, mcmc, _, _, temas in RUTAS:
        s.append(f'<path d="M{x0},{y}H{w-x0}" stroke="{EJE}"/>' + t(x0, y + 26, nombre, col, 17, 'font-weight="700"') + t(x0, y + 46, f'Sale de: {sale}', GRIS, 14))
        y += 72
        medio = -(-len(temas) // 2)
        for c, xs, n in ((0, x0 + 13, medio), (1, x0 + 215, len(temas) - medio)):
            s.append(f'<path d="M{xs},{y}V{y+(n-1)*44}" stroke="{col}" stroke-width="4" opacity=".75"/>')
        for i, (_, rotulo, _, _, hecho) in enumerate(temas, 1):
            c, f = divmod(i - 1, medio)
            xs, ys = x0 + 13 + 202 * c, y + 44 * f
            if i == mcmc:
                s.append(f'<rect x="{xs-13}" y="{ys-25}" width="26" height="6" rx="3" fill="{TXT}"/>')
            s.append(estacion(xs, ys, i, col, hecho))
            ls = rotulo.split('|')
            s += [t(xs + 21, ys + (5 if len(ls) == 1 else -3 + 17 * j), l, TXT, 14.5) for j, l in enumerate(ls)]
        y += (medio - 1) * 44 + 34
    guarda('mapa-celular.svg', w, y + 4, '', '\n'.join(s))


def escritorio_libros():
    w, x0, x1, paso, alto, y = 1000, 28, 184, 124, 134, 160
    s = [t(x0, 42, '¿Qué libro uso en cada ruta?', TXT, 24, 'font-weight="700"'),
         t(x0, 68, f'{TOTAL} temas en {len(RUTAS)} rutas, con {len(LIBROS)} libros.', GRIS, 15), leyenda(500, 68), t(x0, 116, 'El curso', N, 16, 'font-weight="700"')]
    for k, c in enumerate(CAPS):
        x = x0 + 86 + k * 144
        s.append(f'<rect x="{x}" y="94" width="138" height="34" rx="9" fill="{CAJA}" stroke="{N}" stroke-width="1.5"/>' + t(x + 69, 116, c, TXT, 14, 'font-weight="600" text-anchor="middle"'))
    css, mov = '.tren{opacity:0}', ''
    for k, (col, nombre, sale, mcmc, meta, _, temas) in enumerate(RUTAS):
        if k + 1 in NIVELES:
            a, b = NIVELES[k + 1]
            s.append(f'<rect x="{x0-10}" y="{y-10}" width="{w-2*x0+20}" height="34" rx="9" fill="{CAJA}"/>' + t(x0, y + 13, a, TXT, 17, 'font-weight="700"') + t(w - x0, y + 13, b, GRIS, 14.5, 'text-anchor="end"'))
            y += 40
        else:
            s.append(f'<path d="M{x0},{y-2}H{w-x0}" stroke="{EJE}" stroke-width="1"/>')
        yl, fin = y + 72, x1 + (len(temas) - 1) * paso
        s.append(t(x0, y + 20, f'{k+1}. {nombre}', col, 16.5, 'font-weight="700"') + t(w - x0, y + 20, libros_de(temas), col, 14, 'text-anchor="end"') + t(x0, y + 42, f'Al terminar puedes {meta}.', GRIS, 14)
                 + f'<path d="M{x0+90},{yl}H{fin}" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity=".75"/>'
                 f'<rect x="{x0}" y="{yl-14}" width="92" height="28" rx="8" fill="{CAJA}" stroke="{N}" stroke-width="1.5"/>'
                 + t(x0 + 46, yl + 5, sale, TXT, 13.5, 'font-weight="600" text-anchor="middle"')
                 + f'<circle class="tren t{k}" cx="{x0+100}" cy="{yl}" r="5" fill="#fff"/>')
        for i, (_, rotulo, _, _, hecho) in enumerate(temas, 1):
            x = x1 + (i - 1) * paso
            if i == mcmc:
                s.append(f'<rect x="{x-paso/2+3}" y="{yl-13}" width="6" height="26" rx="3" fill="{TXT}"/>')
            s.append(estacion(x, yl, i, col, hecho))
            for q, l in enumerate(rotulo.split('|')):
                s.append(t(x, yl + 29 + 16 * q, l, TXT, 13.5, 'text-anchor="middle"'))
        css += f'@keyframes t{k}{{0%{{opacity:0;transform:none}}6%{{opacity:1}}80%{{opacity:1;transform:translateX({fin-x0-100}px)}}88%,100%{{opacity:0;transform:translateX({fin-x0-100}px)}}}}'
        mov += f'.t{k}{{animation:t{k} {len(temas)*1.3:.1f}s ease-in-out {k*.5:.1f}s infinite}}'
        y += alto + (10 if k + 2 in NIVELES else 0)
    s.append(f'<path d="M{x0},{y-2}H{w-x0}" stroke="{EJE}" stroke-width="1"/>' + t(x0, y + 24, 'En cuántos temas ayuda cada libro', TXT, 15.5, 'font-weight="700"'))
    ls = wrap(libros_total(), 125)
    s += [t(x0, y + 48 + 21 * q, l.strip(' ·'), GRIS, 14.5) for q, l in enumerate(ls)]
    guarda('mapa-libros.svg', w, y + 48 + 21 * len(ls), css + f'@media (prefers-reduced-motion:no-preference){{{mov}}}', '\n'.join(s))


def celular_libros():
    w, x0 = 440, 20
    s = [t(x0, 38, '¿Qué libro uso en cada ruta?', TXT, 23, 'font-weight="700"'), t(x0, 62, f'{TOTAL} temas en {len(RUTAS)} rutas, con {len(LIBROS)} libros', GRIS, 15), leyenda(x0, 88, True),
         t(x0, 146, 'El curso', N, 16, 'font-weight="700"')]
    s += [t(x0 + 200 * (k % 2), 168 + 20 * (k // 2), c, TXT, 14.5) for k, c in enumerate(CAPS)]
    y = 236
    for k, (col, nombre, sale, mcmc, meta, _, temas) in enumerate(RUTAS, 1):
        if k in NIVELES:
            a, b = NIVELES[k]
            s.append(f'<rect x="10" y="{y-6}" width="{w-20}" height="52" rx="9" fill="{CAJA}"/>' + t(x0, y + 16, a, TXT, 17, 'font-weight="700"') + t(x0, y + 36, b, GRIS, 14.5))
            y += 54
        else:
            s.append(f'<path d="M{x0},{y}H{w-x0}" stroke="{EJE}"/>')
        s.append(t(x0, y + 26, f'{k}. {nombre}', col, 17, 'font-weight="700"') + t(x0, y + 47, f'Sale de: {sale}', GRIS, 14))
        y += 66
        for txt, c in ((f'Al terminar puedes {meta}.', GRIS), (libros_de(temas), col)):
            for l in wrap(txt, 54):
                s.append(t(x0, y, l, c, 14))
                y += 19
            y += 2
        y += 12
        medio = -(-len(temas) // 2)
        for xs, n in ((x0 + 13, medio), (x0 + 215, len(temas) - medio)):
            s.append(f'<path d="M{xs},{y}V{y+(n-1)*44}" stroke="{col}" stroke-width="4" opacity=".75"/>')
        for i, (_, rotulo, _, _, hecho) in enumerate(temas, 1):
            c, f = divmod(i - 1, medio)
            xs, ys = x0 + 13 + 202 * c, y + 44 * f
            if i == mcmc:
                s.append(f'<rect x="{xs-13}" y="{ys-25}" width="26" height="6" rx="3" fill="{TXT}"/>')
            s.append(estacion(xs, ys, i, col, hecho))
            ls = rotulo.split('|')
            s += [t(xs + 21, ys + (5 if len(ls) == 1 else -3 + 17 * q), l, TXT, 14.5) for q, l in enumerate(ls)]
        y += (medio - 1) * 44 + 34
    s.append(f'<path d="M{x0},{y}H{w-x0}" stroke="{EJE}"/>' + t(x0, y + 26, 'En cuántos temas ayuda cada libro', TXT, 16, 'font-weight="700"'))
    y += 50
    for l in wrap(libros_total(), 52):
        s.append(t(x0, y, l.strip(' ·'), GRIS, 14.5))
        y += 20
    guarda('mapa-libros-celular.svg', w, y, '', '\n'.join(s))


def tablas():
    s = ''
    for k, (_, nombre, sale, mcmc, meta, proyecto, temas) in enumerate(RUTAS, 1):
        s += f'### Ruta {k}. {nombre}\n\nSale de: {sale}. {f"Desde el tema {mcmc} hace falta MCMC (ruta 3). " if mcmc and k != 3 else ""}Al terminar puedes {meta}.\n\n'
        s += '| | Tema | Qué responde | Empieza por | Además |\n|---|---|---|---|---|\n'
        for i, (tema, _, pregunta, refs, hecho) in enumerate(temas, 1):
            s += f'| {i} | {"🟠 " if hecho else ""}**{tema}** | {pregunta} | {cita(refs[0])} | {" · ".join(map(cita, refs[1:])) or "-"} |\n'
        s += f'\n**Proyecto para cerrar:** {proyecto}.\n\n'
    lib = '| Libro | Lo que ya cubre el curso, o es introducción | Lo que abre: capítulo → ruta |\n|---|---|---|\n'
    for l, (n, total) in LIBROS.items():
        d = {}
        for k, r in enumerate(RUTAS, 1):
            for tema in r[6]:
                for b, donde, _ in tema[3]:
                    if b == l and capitulo(donde):
                        d.setdefault(capitulo(donde), set()).add(k)
        lib += f'| {n} | {", ".join(map(str, CURSO.get(l, []))) or "-"} | ' + ' · '.join(f'{c} → {", ".join(map(str, sorted(v)))}' for c, v in sorted(d.items())) + ' |\n'
    doc = DOC.read_text(encoding='utf-8')
    for marca, txt in (('rutas', s), ('libros', lib)):
        doc, n = re.subn(rf'(<!-- {marca} -->\n).*?(<!-- /{marca} -->)', lambda m: m[1] + '\n' + txt + '\n' + m[2], doc, flags=re.S)
        assert n == 1, marca
    DOC.write_text(doc, encoding='utf-8')


escritorio()
celular()
escritorio_libros()
celular_libros()
tablas()

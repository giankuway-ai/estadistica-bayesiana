r"""Versión para leer en GitHub: material/<capítulo>/github/, un archivo por apartado.

GitHub no ejecuta JavaScript: los niveles del botón son secciones desplegables.
Las fórmulas van como ```math y $`...`$ para que Markdown no las altere.
"""
import glob, json, os, random, re, shutil, unicodedata
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

COLOR = {'fu': 'blue', 've': 'teal', 'ap': 'orange', 'po': 'green', 'pr': 'purple'}
MARCA = {'f': '🔵', 'v': '🩵', 'a': '🟠', 'p': '🟢', 'r': '🟣', 'n': '⚪'}

def macros(t):
    r"""\fu{x} -> {\color{blue}x}, respetando las llaves anidadas."""
    t = re.sub(r'\\y(?![A-Za-z])', lambda m: r'\underline{y}', t)
    while True:
        m = re.search(r'\\(fu|ve|ap|po|pr)\{', t)
        if not m:
            return t
        n, i = 1, m.end()
        while n:
            if t[i] == '\\':
                i += 2
                continue
            n += {'{': 1, '}': -1}.get(t[i], 0)
            i += 1
        t = t[:m.start()] + r'{\color{' + COLOR[m[1]] + '}' + t[m.end():i - 1] + '}' + t[i:]

def formulas(texto):
    out, codigo = [], False
    for linea in texto.split('\n'):
        pre = re.match(r'^(?:> ?)*', linea)[0]
        s = linea[len(pre):]
        if s.startswith('```'):
            codigo = not codigo
        if codigo or s.startswith('```'):
            out.append(linea)
            continue
        m = re.fullmatch(r'\s*\$\$(.+)\$\$\s*', s)
        if m:
            out += [pre + '```math', pre + macros(m[1]), pre + '```']
            continue
        tabla = s.startswith('|')
        def en_linea(x):
            f = macros(x[1] or x[2])
            if tabla:
                f = f.replace('|', r'\vert ')
            return '$`' + f + '`$'
        s = re.sub(r'\$\$(.+?)\$\$|(?<![\\`])\$(?!`)([^$\n]+?)\$', en_linea, s)
        s = re.sub(r'\[\[([fvapr]) ([^\]]+)\]\]', lambda x: f'{MARCA[x[1]]} {x[2]}', s)
        s = s.replace('](fotos-revisados/', '](../fotos-revisados/')
        out.append(pre + s)
    return '\n'.join(out)

def sin_cita(bloque):
    return '\n'.join(re.sub(r'^> ?', '', l) for l in bloque.split('\n'))

def plegado(titulo, cuerpo):
    return f'<details>\n<summary><b>{titulo}</b></summary>\n\n{cuerpo.strip()}\n\n</details>'

def reto(pasos, semilla):
    azar, out = random.Random(semilla), []
    for i, (c, nombre, consigna, bien, malas) in enumerate(pasos, 1):
        ops = [(bien, '')] + [tuple(m) for m in malas]
        azar.shuffle(ops)
        letras = 'ABC'
        lista = '\n'.join(f'- **{letras[j]})** {o}' for j, (o, _) in enumerate(ops))
        resp = '\n'.join(f'- **{letras[j]})** ' + (f'❌ {p}' if p else '✅ correcta') for j, (_, p) in enumerate(ops))
        out.append(f'#### {MARCA[c]} Paso {i}. {nombre}\n\n{consigna}\n\n{lista}\n\n' + plegado('Ver respuesta', resp))
    return '\n\n'.join(out)

def apartado(cuerpo, pasos_reto, semilla):
    """Convierte las citas de enunciado, recordatorio, pistas y pasos."""
    trozos = re.findall(r'(?ms)^>[^\n]*(?:\n>[^\n]*)*|^(?!>)[^\n]*(?:\n(?!>)[^\n]*)*', cuerpo)
    antes, dist, pistas, pasos = [], [], [], []
    for t in trozos:
        t = t.strip()
        if not t or t == '**Solución**':
            continue
        if t.startswith('> **📌'):
            dist.append(sin_cita(t))
        elif t.startswith('> **💡'):
            pistas.append(sin_cita(t))
        elif t.startswith('> **§'):
            m = re.match(r'> \*\*§(\w) ([^\n]+)\*\*', t)
            resto = sin_cita(t[m.end():]).strip()
            pasos.append((MARCA[m[1]], m[2], resto))
        elif pasos:
            pasos.append(('', '', t.replace('**Solución**', '').strip()))
        else:
            antes.append(t.replace('**Solución**', '').strip())
    paso = lambda p, x: f'#### {p[0]} {p[1]}\n\n{x}' if p[1] else x
    if not pistas:  # teoría y ejemplos de clase: todo a la vista
        return '\n\n'.join(antes + dist + [paso(p, p[2]) for p in pasos])
    enun = [a for a in antes if a.startswith('> **Enunciado')]
    variable = [a for a in antes if a not in enun and a]
    niveles = []
    if dist:
        niveles.append(plegado('📌 Recordatorio', '\n\n'.join(dist)))
    niveles.append(plegado('🗺️ Esquema', ' → '.join(f'{c} {t}' for c, t, _ in pasos if t)))
    niveles.append(plegado('💡 Pistas', '\n\n'.join(pistas).replace('**💡 Pistas**', '')))
    empieza = lambda x: re.split(r'(?m)^② ', x)[0].strip()
    niveles.append(plegado('✏️ Cómo empieza cada paso', '\n\n'.join(paso(p, empieza(p[2])) for p in pasos if p[1])))
    niveles.append(plegado('✅ Solución completa', '\n\n'.join(variable + [paso(p, p[2]) for p in pasos])))
    if pasos_reto:
        niveles.append(plegado('✍️ Resolverla yo', reto(pasos_reto, semilla)))
    return '\n\n'.join(enun + niveles)

def nombre_archivo(n, titulo):
    s = unicodedata.normalize('NFKD', titulo).encode('ascii', 'ignore').decode().lower()
    return f'{n:02d}-' + re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:50].strip('-') + '.md'

for ruta in sorted(glob.glob('material/*/super.md')):
    d = os.path.dirname(ruta)
    t = open(ruta).read()
    titulo = t.split('\n', 1)[0].lstrip('# ').split(':')[0]
    retos = json.load(open(f'{d}/retos.json')) if os.path.exists(f'{d}/retos.json') else {}
    marca = re.compile(r'^(?:## (?P<sec>[^\n]+)\n\n)?### (?P<n>\d+)\. (?P<tit>[^\n]+)\n', re.M)
    ms = list(marca.finditer(t))
    shutil.rmtree(f'{d}/github', ignore_errors=True)
    os.makedirs(f'{d}/github')
    indice = [f'# {titulo}', 'Versión para leer en GitHub. Colores: 🔵 fundamental · 🩵 verosimilitud · 🟠 a priori · 🟢 posterior · 🟣 predictiva.']
    paginas = []
    for i, m in enumerate(ms):
        cuerpo = t[m.end(): ms[i + 1].start() if i + 1 < len(ms) else len(t)]
        cuerpo = re.split(r'(?m)^## ', cuerpo)[0].replace('<!-- en-practica -->', '')
        pasos_reto = next((v for k, v in retos.items() if m['tit'].startswith(k)), None)
        texto = apartado(cuerpo.strip(), pasos_reto, f'{d}{m["n"]}')
        paginas.append((nombre_archivo(int(m['n']), m['tit']), m['tit'], texto))
        if m['sec']:
            indice.append(f'\n## {m["sec"]}\n')
        indice.append(f'- [{m["tit"]}]({paginas[-1][0]})')
    for i, (f, tit, texto) in enumerate(paginas):
        nav = ['[⬆️ Índice](README.md)']
        if i:
            nav.insert(0, f'[⬅️ Anterior]({paginas[i - 1][0]})')
        if i + 1 < len(paginas):
            nav.append(f'[Siguiente ➡️]({paginas[i + 1][0]})')
        nav = ' · '.join(nav)
        open(f'{d}/github/{f}', 'w').write(formulas(f'{nav}\n\n# {tit}\n\n{texto}\n\n---\n\n{nav}\n'))
    open(f'{d}/github/README.md', 'w').write(formulas('\n'.join([indice[0], '', indice[1], *indice[2:]])) + '\n')
    print(d, len(paginas), 'archivos')

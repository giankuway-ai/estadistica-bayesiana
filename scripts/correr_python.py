# /// script
# dependencies = ["numpy", "scipy", "pandas", "matplotlib", "sympy"]
# ///
"""Ejecuta los bloques ```python del material, escribe su salida como `#> valor` y la compara con la de R.

Uso: uv run scripts/correr_python.py [archivo.md ...]        (sin archivos: todas las prácticas, apuntes, libros y casos)
Los bloques de un mismo ejercicio (### ) comparten variables, como en R. Cada bloque va debajo del de R que traduce.
El tema JAGS usa PyMC y va aparte: uv run --with pymc scripts/correr_python.py material/mas-alla/tema-jags.md
Lo simulado (default_rng) no puede dar el mismo número: ahí solo avisa si se aleja más de 5 %.
"""
import contextlib, glob, io, os, re, sys, traceback, warnings
from concurrent.futures import ProcessPoolExecutor
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ['MPLBACKEND'] = 'Agg'   # los gráficos se prueban sin abrir ventanas
BLOQUE = re.compile(r'(?ms)^```(r|python)[^\n]*\n(.*?)^```')
NUM = re.compile(r'(?<![\w.])-?\d+\.?\d*(?:e[+-]?\d+)?(?![\w])')


def numeros(codigo, r=False):
    """Números de las líneas de salida, sin los índices [1] o [2,] de R."""
    sal = '\n'.join(l[2:] for l in codigo.split('\n') if l.startswith('#>'))
    sal = re.sub(r'with absolute error.*|\d+\.?\d* ?%', '', sal)
    return NUM.findall(re.sub(r'\[\s*\d*,?\s*\d*\](?=\s|$)', ' ', sal) if r else sal)


def falta(r, py, azar):
    """Números de R que no salen en Python, con los decimales que muestra R."""
    vals, mal = [float(x) for x in py], []
    for x in r:
        v, d = float(x), len(x.split('e')[0].partition('.')[2])
        esc = 10 ** int(x.split('e')[1]) if 'e' in x else 1
        tol = max(abs(v) * .05, .02) if azar else .51 * 10 ** -d * esc + abs(v) * 2e-6 + 1e-9
        if not any(abs(v - p) <= tol for p in vals): mal.append(x)
    return mal


def archivo(f):
    warnings.simplefilter('ignore')
    os.chdir(os.path.join(RAIZ, os.path.dirname(f)))
    t = open(os.path.basename(f), encoding='utf-8').read()
    avisos, n, sin = [], 0, 0
    # los casos de «más allá», el tema JAGS y la teoría complementaria comparten variables en toda la página
    partes = [t] if ('mas-alla' in f and 'tema-mcmc' not in f) or 'teoria-' in f else re.split(r'(?m)^(?=### )', t)
    for k, p in enumerate(partes):
        ns, azar, previo = {'__name__': 'x'}, False, None
        tit = p.split('\n')[0].lstrip('# ')[:56]

        def uno(m):
            nonlocal azar, previo, n
            if m[1] == 'r':
                previo = m[2]; return m[0]
            n += 1
            # el código del profesor (recordatorio) corre solo: no comparte variables con la solución
            suelto = p[:m.start()].rfind('\n:::dist') > p[:m.start()].rfind('\n:::\n')
            cod = '\n'.join(l for l in m[2].rstrip().split('\n') if not l.startswith('#>'))
            if not suelto: azar = azar or 'default_rng' in cod or 'pymc' in cod
            s = io.StringIO()
            try:
                with contextlib.redirect_stdout(s): exec(compile(cod, tit, 'exec'), {'__name__': 'x'} if suelto else ns)
            except Exception:
                avisos.append(f'  ERROR {tit}: {traceback.format_exc().strip().splitlines()[-1]} | {cod[:70]!r}'); return m[0]
            if 'matplotlib.pyplot' in sys.modules: sys.modules['matplotlib.pyplot'].close('all')
            sal = [('#> ' + l).rstrip() for l in s.getvalue().rstrip().split('\n')] if s.getvalue().strip() else []
            nuevo = '\n'.join([cod, *sal])
            if previo is not None:
                mal = falta(numeros(previo, True), numeros(nuevo), azar)
                if mal: avisos.append(f'  {"azar " if azar else ""}{tit}: R da {mal[:8]} y Python {numeros(nuevo)[:10]}')
            previo = None
            return f'```python\n{nuevo}\n```'
        partes[k] = BLOQUE.sub(uno, p)
    nuevo = ''.join(partes)
    if nuevo != t: open(os.path.basename(f), 'w', encoding='utf-8').write(nuevo)
    return f, n, avisos


if __name__ == '__main__':
    os.chdir(RAIZ)
    fs = [os.path.relpath(os.path.abspath(a), RAIZ) for a in sys.argv[1:]] or sorted(x for p in ('0?-*/practica-resuelta', '0?-*/apuntes-revisados', '0?-*/teoria-complemento', '0?-*/complemento-libros', 'mas-alla/*') for x in glob.glob(f'material/{p}.md') if 'tema-jags' not in x)
    with ProcessPoolExecutor(4) as ex:
        for f, n, av in ex.map(archivo, fs):
            print(f'{f}: {n} bloques, {len(av)} avisos'); print('\n'.join(av)) if av else None

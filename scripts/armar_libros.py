"""Arma material/<cap>/complemento-libros.md desde trabajo/libros-fuente.md, y material/mas-alla/tema-X.md desde trabajo/tema-X-fuente.md.

En la fuente, cada ejercicio empieza con «### Título» y puede usar:
  {G2.1} {L2.3}   cita con página (Gelman, Lee; también K Kruschke, Y Lynch, N Ntzoufras)
  {l|K} {p|K|159} nombre del libro con enlace, y con la página
  ```r / ```rh    código que se ejecuta; con rh no se muestra
  ```r-fijo       código que se muestra sin ejecutar
  ⟦expr|3⟧        valor de R con 3 decimales, calculado con el código del ejercicio
Uso: uv run python scripts/armar_libros.py [02 03 mcmc ...]
El tema jags necesita el programa JAGS y el paquete rjags.
"""
import glob, json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, 'scripts/graficos')
from temas import enlace
PAG = json.load(open('scripts/paginas-libros.json'))
usadas = set()
AUTOR = {'G': 'Gelman', 'L': 'Lee', 'K': 'Kruschke', 'Y': 'Lynch', 'N': 'Ntzoufras'}
ANO = {'G': 'Gelman y otros, 2014', 'K': 'Kruschke, 2015', 'Y': 'Lynch, 2007', 'N': 'Ntzoufras, 2009'}
os.environ['RAIZ'] = os.getcwd()

def cita(m):
    k = m[1] + m[2]
    usadas.add(k)
    cap, num = m[2].split('.')
    if m[1] in ANO:
        t = f'[{ANO[m[1]]}]({enlace(m[1], int(PAG[k]))}), ejercicio {m[2]}, p. {PAG[k]}'
    else:
        t = f'[Lee, 2012]({enlace("L")}), cap. {cap}, ejercicio {num}'
        if k in PAG: t += f'; respuesta en su solucionario, p. {PAG[k]}'
    return f'(📖 adaptado de {t})'

def ejercicio(t):
    bloques = re.findall(r'```(rh?)\n(.*?)```', t, flags=re.S)
    inl = re.findall(r'⟦(.+?)\|(\d+)⟧', t)
    if bloques or inl:
        with tempfile.TemporaryDirectory() as d:
            s = 'options(digits=7, width=70)\nRNGkind(sample.kind="Rejection")\nsuppressWarnings(suppressMessages(library(TeachingDemos)))\n.e <- new.env()\n'
            for i, (_, c) in enumerate(bloques):
                open(f'{d}/{i}.R', 'w').write(c)
                s += f'cat("@@B{i}\\n"); source("{d}/{i}.R", local=.e, print.eval=TRUE, echo=FALSE)\ncat("\\n")\n'
            s += 'cat("@@I\\n")\n'
            for e, n in inl:
                s += f'cat(formatC(eval(quote({e}), .e), digits={n}, format="f", big.mark=""), "\\n")\n'
            open(f'{d}/x.R', 'w').write(s)
            r = subprocess.run(['Rscript', f'{d}/x.R'], capture_output=True, text=True, cwd=d)
        if r.returncode: raise SystemExit(t[:80] + '\n' + r.stderr)
        partes = re.split(r'@@(?:B\d+|I)\n', r.stdout)[1:]
        sal = iter(partes[:-1]); val = iter(partes[-1].split())
        def b(m):
            o = next(sal).rstrip()
            if m[1] == 'rh': return ''
            return '```r\n' + m[2].rstrip() + ('\n' + '\n'.join(('#> ' + l).rstrip() for l in o.split('\n')) if o else '') + '\n```'
        t = re.sub(r'```(rh?)\n(.*?)```\n?', lambda m: b(m) + ('\n' if m[1] == 'r' else ''), t, flags=re.S)
        t = re.sub(r'⟦(.+?)\|(\d+)⟧', lambda m: next(val), t)
    t = t.replace('```r-fijo', '```r')
    t = re.sub(r'\{l\|(\w)\}', lambda m: f'[{AUTOR[m[1]]}]({enlace(m[1])})', t)
    t = re.sub(r'\{p\|(\w)\|(\d+)\}', lambda m: f'[{AUTOR[m[1]]}, p. {m[2]}]({enlace(m[1], int(m[2]))})', t)
    return re.sub(r'\{([GLKYN])(\d+\.\d+)\}', cita, t).strip()

FIN = open('scripts/fuentes-libros.md').read()
for f in sorted(glob.glob('material/*/trabajo/libros-fuente.md') + glob.glob('material/mas-alla/trabajo/tema-*-fuente.md')):
    tema = 'tema-' in f
    if sys.argv[1:] and not any(a == os.path.basename(f)[5:-10] if tema else f.split('/')[1].startswith(a) for a in sys.argv[1:]): continue
    partes = re.split(r'(?m)^(?=### |## )', open(f).read() + ('' if tema else '\n\n' + FIN))
    with ThreadPoolExecutor(4) as ex: partes = list(ex.map(ejercicio, partes))
    n = 0; out = []
    for p in partes:
        if p.startswith('### '): n += 1; p = f'### {n}. ' + p[4:]
        out.append(p)
    open(f.replace('trabajo/', '').replace('-fuente', '') if tema else f.replace('trabajo/libros-fuente', 'complemento-libros'), 'w').write('\n\n'.join(out) + '\n')
    print(f, n, 'apartados')
print(len(usadas), 'ejercicios citados')

"""Une teoría, apuntes revisados y práctica resuelta en super.md, por capítulo."""
import glob, os, re
from distribuciones import expandir
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def secciones(ruta):
    """Partes de un .md que empiezan en '## '."""
    if not os.path.exists(ruta):
        return []
    return [p.strip() for p in re.split(r'(?m)^(?=## )', open(ruta).read()) if p.startswith('## ')]

for practica in sorted(glob.glob('material/*/practica-resuelta.md')):
    d = os.path.dirname(practica)
    titulo = open(practica).readline().lstrip('# ').split(':')[0]
    # los ejercicios de práctica de los apuntes se omiten: van completos al final
    clase = []
    for sec in secciones(f'{d}/apuntes-revisados.md'):
        if sec.startswith(('## Práctica', '## Ejercicios')):
            continue
        # apartados que repiten preguntas de la práctica o la tabla de teoría
        trozos = [t for t in re.split(r'(?m)^(?=### )', sec) if '<!-- en-practica -->' not in t]
        if any(t.startswith('### ') for t in trozos):
            clase.append(''.join(trozos).strip())
    partes = secciones(f'{d}/teoria-complemento.md') + clase + secciones(practica)
    texto = '\n\n'.join(partes)
    n = 0
    def numerar(m):
        global n
        n += 1
        return f'### {n}. '
    texto = re.sub(r'(?m)^### \d+\. ', numerar, texto)
    open(f'{d}/super.md', 'w').write(f'# {titulo}: material completo\n\n{expandir(texto)}\n')
    print(d, n, 'apartados')

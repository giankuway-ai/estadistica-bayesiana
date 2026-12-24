import json, os, subprocess, sys, time
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
fuera = {'IMG-20260615-WA0043.jpg','IMG-20261012-WA0012.jpg','IMG-20261012-WA0013.jpg',
         'IMG-20261012-WA0014.jpg','IMG-20261012-WA0015.jpg','IMG-20261211-WA0014.jpg'}
g = json.load(open('transcripciones/_repetidas.json'))
lista = sorted(k for k, v in g.items() if k not in fuera and not fuera & set(v))
open('transcripciones/_total.txt','w').write(str(len(lista)))
PROMPT = """Foto de un curso de Estadística Bayesiana (pizarra, examen o pantalla).
Responde exactamente con este formato:
CAPITULO: <un número: 1=introducción, teorema de Bayes, predictiva; 2=modelos de un parámetro (Bernoulli, Poisson, exponencial, normal con un parámetro, priori de Jeffreys uniparamétrica, mixturas); 3=multiparamétricos (normal con media y varianza desconocidas, multinomial, Jeffreys multiparamétrico); 4=inferencia (decisión, función de pérdida, intervalos de credibilidad, factor de Bayes); 5=regresión lineal bayesiana; 6=métodos computacionales (Monte Carlo, rechazo); 0=no se puede saber>
TIPO: <teoria | ejercicio | examen | codigo | otro>
TITULO: <tema en pocas palabras, incluyendo número de ejemplo o pregunta si se ve>
---
<transcripción completa en Markdown con fórmulas en LaTeX, en el mismo orden. No completes ni corrijas nada; si algo no se lee, escribe [ilegible]. No transcribas nombres de personas.>"""
# Trabaja en paralelo: HILOS fotos a la vez (una por clave). Uso: HILOS=3 GEMINI_MODELO=... python transcribir.py
import threading
from concurrent.futures import ThreadPoolExecutor
HILOS = int(os.environ.get('HILOS', '1'))
cerrojo = threading.Lock()
estado = {'fallos': 0, 'hechas': 0}
pendientes = [n for n in lista if not os.path.exists(f'transcripciones/{n[:-4]}.md')]

def hacer(args):
    j, n = args
    if estado['fallos'] >= 6: return
    out = f'transcripciones/{n[:-4]}.md'
    try:
        r = subprocess.run(['uv','run',os.path.expanduser('~/.claude/skills/delegar/scripts/delegar.py'),
            'imagen','-a',f'fotos-mejoradas/{n}','-i',PROMPT], capture_output=True, text=True, timeout=300,
            env={**os.environ, 'GEMINI_CLAVE_INICIO': str(j % HILOS)})
        ok, err = r.returncode == 0 and 'CAPITULO' in r.stdout, r.stderr[-300:] or r.stdout[:300]
    except subprocess.TimeoutExpired:
        ok, err = False, 'timeout'
    with cerrojo:
        if ok:
            open(out,'w').write(r.stdout); estado['fallos'] = 0; estado['hechas'] += 1
            print(len(lista) - len(pendientes) + estado['hechas'], len(lista), n, 'ok', flush=True)
        else:
            estado['fallos'] += 1; print(n, 'FALLO', err.replace('\n',' | ')[-160:], flush=True)
    time.sleep(2)

with ThreadPoolExecutor(HILOS) as ex:
    list(ex.map(hacer, enumerate(pendientes)))
print('DETENIDO: 6 fallos seguidos' if estado['fallos'] >= 6 else 'TERMINADO')

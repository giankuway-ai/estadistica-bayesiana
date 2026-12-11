import json, os, subprocess, sys, time
os.chdir('/home/gian/desarrollo/estadistica-bayesiana')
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
fallos = 0
for i, n in enumerate(lista):
    out = f'transcripciones/{n[:-4]}.md'
    if os.path.exists(out): continue
    try:
        r = subprocess.run(['uv','run',os.path.expanduser('~/.claude/skills/delegar/scripts/delegar.py'),
            'imagen','-a',f'fotos-mejoradas/{n}','-i',PROMPT], capture_output=True, text=True, timeout=300)
        ok, err = r.returncode == 0 and 'CAPITULO' in r.stdout, r.stderr[-600:] or r.stdout[:300]
    except subprocess.TimeoutExpired:
        ok, err = False, 'timeout'
    if ok:
        open(out,'w').write(r.stdout); fallos = 0; print(i+1, len(lista), n, 'ok', flush=True)
    else:
        fallos += 1; print(i+1, n, 'FALLO', err.replace('\n',' | '), flush=True)
        if fallos >= 6: print('DETENIDO: 6 fallos seguidos'); sys.exit(1)
        time.sleep(20 * fallos)
    time.sleep(4)
print('TERMINADO')

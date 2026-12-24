"""Arma apuntes-clase.md por capítulo a partir de transcripciones/. Se puede volver a ejecutar."""
import glob, json, os, re, shutil
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CAPS = {1:('01-introduccion','Introducción'),2:('02-uniparametricos','Modelos uniparamétricos'),
        3:('03-multiparametricos','Modelos multiparamétricos'),4:('04-inferencia','Inferencia bayesiana'),
        5:('05-regresion','Regresión bayesiana'),6:('06-computacionales','Métodos computacionales'),
        0:('00-curso','Sin clasificar')}
def s(fecha, *nums): return [f'{fecha}-WA{n:04d}' for n in nums]
A,B,C = '261203','261210','261211'
# Orden por contenido. Cada capítulo: [(sección, [fotos en orden])]
# Capítulo según la numeración de ejemplos y ejercicios de las diapositivas y prácticas del profesor:
# ejemplos 1-5 cap.1, 6-12 cap.2, 13-17 cap.3, 18-20 cap.4, 21 cap.5, 22-25 cap.6
ORDEN = {
 1: [('Teorema de Bayes (Ejemplo 1)', s(A,139,138,141,140)+s(C,7)),
     ('Modelo Bernoulli (Ejemplo 2)', s(A,137,136)+s(C,4,5,6)),
     ('Modelo Poisson (Ejemplo 3)', s(A,135,132)),
     ('Distribución predictiva (Ejemplos 4 y 5)', s(B,17)+s(A,131,134,91)+s(C,0)),
     ('Práctica 1', s(B,13)+s(A,130,142,241,121)+s(C,1)+s(B,82,27,83,28,76,89,21,51,75))],
 2: [('Modelo Bernoulli', s(B,37,33,61)),
     ('Modelo Poisson (Ejemplo 9)', s(B,46,70,91)),
     ('Normal con varianza conocida (Ejemplo 7)', s(A,122)+s('260905',3)+s(A,115,123,116,103)+s(B,6,7,52,29,44,25)),
     ('Normal con media conocida (Ejemplo 8)', s(B,16,60,88)),
     ('Ejemplo 10: tiempo de vida', s(B,4)),
     ('Priori de Jeffreys', s(A,177)+s(B,12)+s(A,179,181)+s(B,43,26,24,38,20,69,74)),
     ('Mixtura de prioris (Ejemplos 11 y 12)', s(A,167,169)+s(B,18)+s(A,171,165)),
     ('Práctica 2', s(A,143,148)+s(B,8)+s('261021',42,41,40)+s(B,30,31,45,47,50,49)+s(C,2,3,35,34)+s(B,67,68,79,80,85)),
     ('Otros ejercicios resueltos', s(A,240,86,133,147,146,210,211,208)),
     ('Exámenes', s(C,11,18,36,37)+s(B,90))],
 3: [('Priori de Jeffreys multiparamétrica', s(A,183,186,184,213,212,215,216,261)),
     ('Normal: priori no informativa', s(A,192,194,195,196,202,199,201)),
     ('Normal: priori conjugada', s(A,203,205,206)+s(B,87)),
     ('Multinomial (Ejemplo 17)', s(A,187,190,263,239)+s(B,32,35,42)),
     ('Intervalos y ejercicios con la normal', s(A,269,234,238,233)),
     ('Exámenes', s('260615',109,108)+s(C,20,30,31))],
 4: [('Teoría de decisión (Ejemplo 18)', s(A,218,267)+s(B,36,56,39,40,81)),
     ('Ejemplo 19', s(B,62)),
     ('Estimación puntual y funciones de pérdida', s(B,71,66,64)),
     ('Intervalos de credibilidad (Ejemplo 20)', s(B,48,59,63)),
     ('Pruebas de hipótesis (Ejemplo 20)', s(A,268)),
     ('Práctica 4', s(A,150)+s(B,3,15,72,57,58)),
     ('Exámenes', s('260615',98,99,100,101,106,107)+s(C,8,17,19,21,32,33))],
 5: [('Modelo de regresión lineal bayesiana (Ejemplo 21)', s(B,23,55,34,77)),
     ('Práctica 5', s(B,22)+s(C,12,24,27,28)),
     ('Ejercicios y examen', s('260615',59)+s(B,9)+s(C,9,16))],
 6: [('Familias no conjugadas (Ejemplo 22)', s(B,78,65,41,86)+s(C,10)),
     ('Monte Carlo y rechazo', s(B,14)+s(A,254)+s(B,84)),
     ('Ejemplo 23: tiempo de respuesta', s('260611',30)+s('260615',60)+s('260611',31)+s('260615',61,54,62)+s(B,73)+s(C,15,29,13,22,23,25,26)),
     ('Ejemplo 24: reacción a un antibiótico', s(A,253)),
     ('Ejemplo 25: incendios', s(B,53,54)),
     ('Práctica 6', s(B,10,11,5)+s(A,249)+s(B,19))],
}
datos = {}
for f in glob.glob('transcripciones/IMG-*.md'):
    n = os.path.basename(f)[4:-3]
    t = open(f).read(); cab, _, cuerpo = t.partition('\n---')
    m = re.search(r'CAPITULO:\s*(\d)', cab); tit = re.search(r'TITULO:\s*(.*)', cab)
    datos[n if n[0] != "2" else n[2:]] = (int(m[1]) if m else 0, tit[1].strip() if tit else n, cuerpo.strip())
usadas = set()
resumen = []
for cap, (carpeta, nombre) in CAPS.items():
    secciones = [(sec, [n for n in l if n in datos]) for sec, l in ORDEN.get(cap, [])]
    listadas = {n for _, l in ORDEN.get(cap, []) for n in l}
    ordenadas_en_otro = {n for c, ss in ORDEN.items() for _, l in ss for n in l}
    nuevas = sorted(n for n, d in datos.items() if d[0] == cap and n not in listadas and n not in ordenadas_en_otro)
    if nuevas: secciones.append(('Por ordenar', nuevas))
    total = sum(len(l) for _, l in secciones)
    if not total: continue
    dest = f'material/{carpeta}'; shutil.rmtree(f'{dest}/fotos', ignore_errors=True); os.makedirs(f'{dest}/fotos'); os.makedirs(f'{dest}/trabajo', exist_ok=True)
    out = [f'# {nombre}: apuntes de clase', '', '> Transcripción automática de las fotos, todavía sin revisar. Ante una duda, manda la foto.', '']
    k = 0
    for sec, lista in secciones:
        if not lista: continue
        out += [f'## {sec}', '']
        for n in lista:
            k += 1; usadas.add(n); _, tit, cuerpo = datos[n]
            foto = f'fotos/{k:02d}-{n}.jpg'
            shutil.copy(f'fotos-mejoradas/IMG-20{n}.jpg', f'{dest}/{foto}')
            aviso = ['> [!warning] Hay partes ilegibles: revisar con la foto.', ''] if '[ilegible]' in cuerpo else []
            out += [f'### {k}. {tit}', '', f'![foto {k}](../{foto})', ''] + aviso + [cuerpo, '']
    open(f'{dest}/trabajo/apuntes-clase.md', 'w').write('\n'.join(out))
    resumen.append((nombre, k, sum('[ilegible]' in datos[n][2] for _, l in secciones for n in l)))
# pendientes
total = json.load(open('transcripciones/_repetidas.json'))
fuera = {'IMG-20260615-WA0043.jpg','IMG-20261012-WA0012.jpg','IMG-20261012-WA0013.jpg','IMG-20261012-WA0014.jpg','IMG-20261012-WA0015.jpg','IMG-20261211-WA0014.jpg'}
pend = sorted(k for k, v in total.items() if k not in fuera and not fuera & set(v) and not os.path.exists(f'transcripciones/{k[:-4]}.md'))
open('transcripciones/_pendientes.md','w').write(f'# Fotos pendientes de transcribir: {len(pend)}\n\nPara retomar: `uv run python scripts/transcribir.py` y luego `uv run python scripts/armar_apuntes.py`.\n\n' + ''.join(f'- [ ] [{p}](../fotos-mejoradas/{p})\n' for p in pend))
for r in resumen: print(r)
print('usadas', len(usadas), 'de', len(datos), '| pendientes', len(pend), '| sin usar', sorted(set(datos)-usadas))

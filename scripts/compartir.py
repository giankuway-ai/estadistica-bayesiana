# /// script
# dependencies = ["pillow"]
# ///
"""Un solo archivo por capítulo, para enviar: fórmulas, lector y fotos van dentro."""
import base64, glob, io, json, os, re, urllib.request
from PIL import Image, ImageOps
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

CACHE = os.path.expanduser('~/.cache/bayesiana')
LIBS = {'marked.js': 'https://cdn.jsdelivr.net/npm/marked@12/marked.min.js',
        'mathjax.js': 'https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg-full.js'}

def lib(nombre):
    ruta = f'{CACHE}/{nombre}'
    if not os.path.exists(ruta):
        os.makedirs(CACHE, exist_ok=True)
        urllib.request.urlretrieve(LIBS[nombre], ruta)
    return open(ruta).read().replace('</script', '<\\/script')

# fotos donde salen compañeros: en la copia para enviar solo va la parte de arriba
RECORTAR = {'09-261210-WA0017.jpg': 0.5}

def foto(ruta):
    im = ImageOps.exif_transpose(Image.open(ruta)).convert('RGB')
    alto = RECORTAR.get(os.path.basename(ruta))
    if alto:
        im = im.crop((0, 0, im.width, int(im.height * alto)))
    im.thumbnail((1400, 1400))
    b = io.BytesIO()
    im.save(b, 'JPEG', quality=70)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

def cambia(t, a, b):
    assert t.count(a) == 1, a
    return t.replace(a, b)

# los libros y los temas extra van en su carpeta: el Release se publica con compartir/*.html y no debe incluirlos
os.makedirs('compartir/libros', exist_ok=True)
for ruta in sorted(glob.glob('material/*/super.html') + glob.glob('material/*/complemento-libros.html') + glob.glob('material/*/tema-*.html')):
    d = os.path.dirname(ruta)
    t = open(ruta).read()
    t = re.sub(r'"foto": ("[^"]+")', lambda m: '"foto": ' + json.dumps(foto(f'{d}/{json.loads(m[1])}')), t)
    t = re.sub(r'diagramas/[\w-]+\.svg', lambda m: 'data:image/svg+xml;base64,' + base64.b64encode(open(f'{d}/{m[0]}', 'rb').read()).decode(), t)
    t = cambia(t, "const s=document.createElement('script'); s.src='https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js'; document.body.appendChild(s);",
               '</script>\n<script>' + lib('mathjax.js') + '</script>\n<script>')
    t = cambia(t, '<script src="https://cdn.jsdelivr.net/npm/marked@12/marked.min.js"></script>', '<script>' + lib('marked.js') + '</script>')
    libros = 'complemento-libros' in ruta
    salida = f'compartir/{"libros/bayesiana-libros" if libros else "bayesiana-capitulo"}-{os.path.basename(d)}.html'
    if os.path.basename(ruta).startswith('tema-'): salida = f'compartir/libros/bayesiana-{os.path.basename(ruta)}'
    open(salida, 'w').write(t)
    print(salida, round(os.path.getsize(salida) / 1e6, 1), 'MB')

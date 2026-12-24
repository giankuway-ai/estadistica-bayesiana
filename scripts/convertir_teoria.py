"""Diapositivas (PDF de LaTeX) a Markdown. MarkItDown rompe las tildes en estos archivos."""
import glob, os, re, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for pdf in sorted(glob.glob('material/0[1-6]-*/teoria.pdf')):
    t = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True, check=True).stdout
    t = t.replace('\x1c', 'fi').replace('\x1d', 'fl').replace('¾', '¿').replace('½', '¡')
    t = re.sub(r'[\x00-\x08\x0b\x0e-\x1f]', '', t)
    out = [f'# Teoría: {os.path.basename(os.path.dirname(pdf))[3:]}', '',
           '> Texto de las diapositivas. Las fórmulas pueden verse desarmadas: para ellas, usar teoria.pdf.', '']
    n = 0
    for pag in t.split('\f'):
        lineas = [l.rstrip() for l in pag.split('\n') if 'Dr Carlos López de Castilla' not in l]
        # el título de la diapositiva es la primera línea sin sangría; lo anterior es el menú de navegación
        i = next((i for i, l in enumerate(lineas) if l and not l[0].isspace()), None)
        if i is None: continue  # portada
        titulo, resto = ' '.join(lineas[i].split()), '\n'.join(lineas[i+1:]).strip('\n')
        if not resto.strip(): continue
        n += 1
        out += [f'## {n}. {titulo}', '', '```text', resto, '```', '']
    open(os.path.dirname(pdf) + '/trabajo/teoria.md', 'w').write('\n'.join(out))
    print(pdf, n, 'diapositivas')

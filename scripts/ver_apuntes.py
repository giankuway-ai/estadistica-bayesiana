"""Genera apuntes.html (vista bonita) en cada capítulo a partir de apuntes-clase.md."""
import glob, json, os, re
from distribuciones import expandir
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PLANTILLA = r'''<!DOCTYPE html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>__TITULO__</title>
<style>
:root{--tinta:#1f2430;--gris:#6b7280;--azul:#2f5bea;--fondo:#f6f5f1;--borde:#e6e3da}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--fondo);color:var(--tinta);font:16px/1.7 "Inter",system-ui,sans-serif;display:grid;grid-template-columns:270px 1fr}
nav{position:sticky;top:0;height:100vh;overflow:auto;padding:28px 18px;border-right:1px solid var(--borde);background:#fff;font-size:13px;line-height:1.4}
nav b{display:block;margin:18px 0 6px;color:var(--azul);font-size:11px;text-transform:uppercase;letter-spacing:.08em}
nav a{display:block;color:var(--gris);text-decoration:none;padding:4px 0}nav a:hover{color:var(--azul)}
main{padding:40px clamp(16px,4vw,56px);max-width:1200px;width:100%}
h1{font:700 32px/1.2 Georgia,serif;margin:0 0 6px}.nota{color:var(--gris);font-size:13px;margin:0 0 32px}
h2{font:700 22px Georgia,serif;margin:48px 0 16px;padding-bottom:8px;border-bottom:3px solid var(--azul)}
article{background:#fff;border:1px solid var(--borde);border-radius:14px;padding:24px 28px;margin-bottom:22px;box-shadow:0 2px 10px #0000000a}
h3{margin:0 0 16px;font-size:17px}h3 span{display:inline-block;background:var(--azul);color:#fff;border-radius:6px;font-size:12px;padding:1px 8px;margin-right:10px;vertical-align:2px}
.par{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:28px;align-items:start}
.txt blockquote.enun,.txt blockquote.dist{background:#f0efea;border:0;border-left:3px solid #9a9789;font-size:15px}.txt blockquote.dist mjx-container[display="true"],.txt blockquote.paso mjx-container[display="true"]{background:none;border:0;margin:6px 0;padding:2px;overflow-x:auto;overflow-y:hidden}.txt blockquote.paso{background:#fff;border:1px solid #e6e3da;border-left:7px solid var(--c);border-radius:10px;padding:10px 18px;font-size:16px}.txt blockquote.paso p>strong:first-child{display:inline-block}.txt blockquote.paso>p:first-child>strong{background:var(--c);color:#fff;border-radius:6px;padding:1px 10px;font-size:14px}.paso.f{--c:#1d4ed8}.paso.v{--c:#0891b2}.paso.a{--c:#c2410c}.paso.p{--c:#15803d}.paso.r{--c:#7e22ce}.par>.txt:only-child{grid-column:1/-1}.txt{overflow-x:auto}.txt p{margin:0 0 12px}.txt mjx-container[display="true"]{background:#f3f6ff;border-left:3px solid var(--azul);border-radius:6px;padding:10px 14px;text-align:left!important;overflow-x:auto}
.txt blockquote{margin:0 0 12px;background:#eef8ee;border-radius:8px;padding:8px 14px;font-size:14px}.txt table{border-collapse:collapse;margin-bottom:12px}.txt td,.txt th{border:1px solid var(--borde);padding:4px 12px}.txt pre{background:#f3f4f6;padding:12px;border-radius:8px;overflow-x:auto;font-size:13px}
figure{margin:0;position:sticky;top:16px}figure img{width:100%;border-radius:10px;cursor:zoom-in}figcaption{font-size:11px;color:var(--gris);text-align:center}
.aviso{background:#fff4d6;color:#7a5600;border-radius:8px;padding:6px 12px;font-size:13px;margin-bottom:14px}
dialog{border:0;padding:0;background:none;max-width:96vw;max-height:96vh}dialog img{max-width:96vw;max-height:94vh;cursor:zoom-out}dialog::backdrop{background:#000d}
@media(max-width:900px){body{display:block}nav{position:static;height:auto;max-height:40vh}.par{grid-template-columns:1fr}figure{position:static}}
</style>
<nav id="n"></nav><main id="m"></main><dialog id="d"><img alt="foto ampliada"></dialog>
<script src="https://cdn.jsdelivr.net/npm/marked@12/marked.min.js"></script>
<script>
const datos = __DATOS__;
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
function render(src){
  const m=[]; const p = esc(src).replace(/\$\$[\s\S]+?\$\$|\$[^$\n]+?\$/g, x=>{
    m.push(x); return '@@M'+(m.length-1)+'@@';});
  // una fórmula sola en su línea se muestra grande
  const q = p.replace(/^[ \t]*@@M(\d+)@@[ \t]*$/gm, (_,i)=>{ if(!m[i].startsWith('$$')) m[i]='$'+m[i]+'$'; return '\n@@M'+i+'@@\n';});
  return marked.parse(q,{breaks:true}).replace(/<blockquote>\s*<p><strong>Enunciado/g,'<blockquote class="enun"><p><strong>Enunciado').replace(/<blockquote>\s*<p><strong>📌/g,'<blockquote class="dist"><p><strong>📌').replace(/<blockquote>\s*<p><strong>§([fvapr]) /g,'<blockquote class="paso $1"><p><strong>').replace(/@@M(\d+)@@/g,(_,i)=>m[i]);
}
let nav='<strong>__TITULO__</strong>', main='<h1>__TITULO__</h1><p class="nota">Transcripción automática, todavía sin revisar. Si algo no cuadra, manda la foto.</p>', k=0;
for(const sec of datos){
  nav+='<b>'+esc(sec.nombre)+'</b>'; main+='<h2>'+esc(sec.nombre)+'</h2>';
  for(const a of sec.apuntes){ k++;
    nav+=`<a href="#a${k}">${k}. ${esc(a.titulo)}</a>`;
    main+=`<article id="a${k}"><h3><span>${k}</span>${esc(a.titulo)}</h3>${a.aviso?'<div class="aviso">⚠️ Hay partes ilegibles: revisa con la foto.</div>':''}<div class="par"><div class="txt">${render(a.texto)}</div>${a.foto?`<figure><img loading="lazy" src="${a.foto}" alt="pizarra ${k}"><figcaption>clic para ampliar</figcaption></figure>`:""}</div></article>`;
  }
}
document.getElementById('n').innerHTML=nav; document.getElementById('m').innerHTML=main;
const d=document.getElementById('d');
document.addEventListener('click',e=>{ if(e.target.closest('figure img')){d.firstChild.src=e.target.src; d.showModal();} else if(d.open) d.close(); });
window.MathJax={tex:{inlineMath:[['$','$']],macros:{fu:['\\textcolor[RGB]{29,78,216}{#1}',1],ve:['\\textcolor[RGB]{8,145,178}{#1}',1],ap:['\\textcolor[RGB]{194,65,12}{#1}',1],po:['\\textcolor[RGB]{21,128,61}{#1}',1],pr:['\\textcolor[RGB]{126,34,206}{#1}',1],y:'\\underline{y}'}}};
const s=document.createElement('script'); s.src='https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js'; document.body.appendChild(s);
</script></html>'''
for md in sorted(glob.glob('material/*/apuntes-clase.md') + glob.glob('material/*/apuntes-revisados.md') + glob.glob('material/*/super.md')):
    t = expandir(open(md).read())
    titulo = t.split('\n',1)[0].lstrip('# ').split(':')[0]
    secciones = []
    # los textos pueden traer sus propios ## y ###, así que se corta solo en las marcas del armador
    marca = re.compile(r'^(?:## (?P<sec>[^\n]+)\n\n)?### \d+\. (?P<tit>[^\n]+)\n\n(?:!\[foto \d+\]\((?P<foto>[^)]+)\)\n)?', re.M)
    ms = list(marca.finditer(t))
    for i, m in enumerate(ms):
        texto = t[m.end(): ms[i+1].start() if i + 1 < len(ms) else len(t)]
        aviso = '> [!warning]' in texto
        texto = texto.replace('> [!note] ', '> 📝 ')
        texto = re.split(r'^## [^\n]+\n\n(?=### \d)', texto, flags=re.M)[0] if 'revisados' in md or 'super' in md else texto
        texto = re.sub(r'^> \[!warning\].*\n', '', texto, flags=re.M).strip()
        if m['sec']: secciones.append({'nombre': m['sec'], 'apuntes': []})
        secciones[-1]['apuntes'].append({'titulo': m['tit'], 'foto': m['foto'], 'texto': texto, 'aviso': aviso})
    print(len(ms), end=' ')
    html = PLANTILLA.replace('__TITULO__', titulo).replace('__DATOS__', json.dumps(secciones).replace('</', '<\\/'))
    rev = 'revisados' in md or 'super' in md
    if rev:
        html = html.replace('Transcripción automática, todavía sin revisar. Si algo no cuadra, manda la foto.', 'Versión revisada y corregida. Lo marcado con 📝 se añadió en la revisión.')
    open(os.path.join(os.path.dirname(md), 'super.html' if 'super' in md else 'apuntes-revisados.html' if rev else 'apuntes.html'), 'w').write(html)
    print(os.path.dirname(md))

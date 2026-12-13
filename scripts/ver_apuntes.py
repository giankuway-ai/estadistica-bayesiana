"""Genera apuntes.html (vista bonita) en cada capítulo a partir de apuntes-clase.md."""
import glob, json, os, re
from distribuciones import expandir
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PLANTILLA = r'''<!DOCTYPE html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>__TITULO__</title>
<style>
:root{--tinta:#23262f;--gris:#6a6f7c;--suave:#9aa0ab;--fondo:#f5f4f0;--papel:#fff;--borde:#e7e4dc;--acento:#2d3142;
 --f:#1d4ed8;--v:#0891b2;--a:#c2410c;--p:#15803d;--r:#7e22ce;--titulo:"Source Serif 4","Source Serif Pro",Charter,Georgia,serif}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:20px}
body{margin:0;background:var(--fondo);color:var(--tinta);font:16px/1.75 Inter,"Segoe UI",system-ui,sans-serif;display:grid;grid-template-columns:288px minmax(0,1fr)}
nav{position:sticky;top:0;height:100vh;overflow:auto;padding:26px 14px 40px;border-right:1px solid var(--borde);background:#fbfaf7;font-size:13px;line-height:1.4}
nav strong{display:block;font:700 19px/1.3 var(--titulo);padding:0 10px}
nav b{display:block;margin:22px 0 6px;padding:0 10px;color:var(--suave);font-size:10.5px;text-transform:uppercase;letter-spacing:.1em}
nav a{display:grid;grid-template-columns:24px 1fr;gap:6px;color:var(--gris);text-decoration:none;padding:6px 10px;border-radius:8px}
nav a i{font-style:normal;color:var(--suave);font-variant-numeric:tabular-nums}
nav a:hover{background:#efede6;color:var(--tinta)}nav a.on{background:var(--acento);color:#fff}nav a.on i{color:#c9ccd6}
main{padding:36px clamp(14px,4vw,56px) 80px;max-width:1240px;width:100%;margin:0 auto}
header{background:var(--papel);border:1px solid var(--borde);border-radius:20px;padding:30px 34px;box-shadow:0 1px 2px #0000000a,0 12px 32px #2d31420d}
h1{font:700 clamp(26px,3.4vw,38px)/1.2 var(--titulo);margin:0 0 8px;letter-spacing:-.01em}.nota{color:var(--gris);font-size:13.5px;margin:0}
.flujo{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:20px}.flujo u{text-decoration:none;color:var(--suave)}
.chip{display:inline-block;background:color-mix(in srgb,var(--c) 11%,white);color:var(--c);border:1px solid color-mix(in srgb,var(--c) 35%,white);border-radius:99px;padding:0 11px;font-size:.86em;font-weight:650;line-height:1.75;white-space:nowrap}
.f{--c:var(--f)}.v{--c:var(--v)}.a{--c:var(--a)}.p{--c:var(--p)}.r{--c:var(--r)}.n{--c:#6a6f7c}
h2{display:flex;align-items:center;gap:14px;font:700 23px var(--titulo);margin:52px 0 18px}h2:after{content:"";flex:1;height:1px;background:#d9d5ca}
article{background:var(--papel);border:1px solid var(--borde);border-radius:18px;padding:28px 32px;margin-bottom:24px;box-shadow:0 1px 2px #0000000a,0 8px 24px #2d314209}
h3{display:flex;align-items:center;gap:12px;margin:0 0 20px;font:700 19px/1.35 var(--titulo)}
h3 span{flex:none;display:inline-grid;place-items:center;min-width:32px;height:32px;border-radius:50%;background:#efede6;color:var(--acento);font:700 13px Inter,system-ui,sans-serif}
.par{display:grid;grid-template-columns:minmax(0,1fr) 290px;gap:30px;align-items:start}.par>.txt:only-child{grid-column:1/-1}
.txt{overflow-x:auto}.txt p{margin:0 0 12px}
.txt mjx-container[display="true"]{background:#f8f7f3;border-radius:10px;padding:12px 14px;margin:8px 0 14px!important;overflow-x:auto;overflow-y:hidden}
.txt blockquote{margin:0 0 14px;background:#eef6f0;border-radius:12px;padding:10px 16px;font-size:14px}.txt blockquote p:last-child{margin:0}
.txt blockquote mjx-container[display="true"]{background:none;padding:2px;margin:6px 0!important}
.txt blockquote.enun{background:#faf6ec;border:1px solid #eadfc4;font-size:15px;padding:16px 20px}
.txt blockquote.enun>p:first-child>strong{font-size:11px;text-transform:uppercase;letter-spacing:.1em;color:#8a6d1f}
.txt blockquote.dist{background:#f7f7f8;border:1px dashed #cfd0d6;font-size:14px;padding:14px 20px}
.txt blockquote.paso{background:color-mix(in srgb,var(--c) 3%,white);border:1px solid color-mix(in srgb,var(--c) 22%,white);border-left:5px solid var(--c);border-radius:14px;padding:16px 22px;font-size:15.5px;margin-bottom:16px}
.txt blockquote.paso>p:first-child>strong{display:inline-block;background:var(--c);color:#fff;border-radius:99px;padding:1px 14px;font-size:13.5px}
.txt table{border-collapse:separate;border-spacing:0;margin-bottom:16px;border:1px solid var(--borde);border-radius:12px;overflow:hidden;font-size:14.5px}
.txt td,.txt th{border-bottom:1px solid var(--borde);padding:8px 14px;text-align:left;vertical-align:middle}.txt th{background:#f5f3ed;font-size:12.5px;color:var(--gris)}
.txt tr:last-child td{border-bottom:0}.txt td mjx-container[display="true"]{background:none;padding:0}
.txt pre{background:#23262f;color:#eceef3;padding:14px 18px;border-radius:12px;overflow-x:auto;font-size:13px}
.txt li{margin-bottom:6px}
figure{margin:0;position:sticky;top:16px}figure img{width:100%;border-radius:12px;border:1px solid var(--borde);cursor:zoom-in}figcaption{font-size:11px;color:var(--suave);text-align:center}
.aviso{background:#fff4d6;color:#7a5600;border-radius:10px;padding:6px 12px;font-size:13px;margin-bottom:14px}
.sube{position:fixed;right:22px;bottom:22px;width:44px;height:44px;border-radius:50%;background:var(--acento);color:#fff;display:grid;place-items:center;text-decoration:none;box-shadow:0 6px 18px #0003}
dialog{border:0;padding:0;background:none;max-width:96vw;max-height:96vh}dialog img{max-width:96vw;max-height:94vh;cursor:zoom-out}dialog::backdrop{background:#000d}
@media(max-width:900px){body{display:block}nav{position:static;height:auto;max-height:38vh}.par{grid-template-columns:minmax(0,1fr)}figure{position:static}article,header{padding:20px 16px}
*{min-width:0}.txt{overflow-wrap:break-word}.txt table{display:block;max-width:100%;overflow-x:auto}
mjx-container{max-width:100%;overflow-x:auto;overflow-y:hidden}mjx-container:not([display="true"]){display:inline-block;vertical-align:middle}
.txt blockquote{padding-left:12px!important;padding-right:12px!important}.opcion{overflow-x:auto}}
.txt.ej{overflow:visible}
.txt blockquote.pistas{background:#fffbe8;border:1px solid #f0e2a8;font-size:15px;padding:14px 20px}.txt blockquote.pistas ul{margin:6px 0 0;padding-left:20px}
.boton{position:sticky;top:10px;z-index:5;display:flex;align-items:center;gap:14px;margin:4px 0 16px}
.boton button{font:650 14px Inter,system-ui,sans-serif;color:#fff;background:var(--acento);border:0;border-radius:99px;padding:10px 20px;cursor:pointer;box-shadow:0 6px 16px #2d314233}
.boton button:hover{filter:brightness(1.25)}.boton button:focus-visible{outline:3px solid #f0b429;outline-offset:2px}
.boton em{font-style:normal;display:flex;gap:6px}.boton em i{width:9px;height:9px;border-radius:50%;background:#d9d5ca}.boton em i.ya{background:var(--acento)}
.esq{display:flex;flex-wrap:wrap;align-items:stretch;gap:8px;background:#fbfaf7;border:1px solid var(--borde);border-radius:14px;padding:16px;margin:0 0 16px}
.esq>span{display:flex;align-items:center;gap:8px}.esq>span:not(:last-child):after{content:"→";color:var(--suave);font-size:18px}
.esq b{display:block;background:color-mix(in srgb,var(--c) 10%,white);border:2px solid var(--c);color:var(--c);border-radius:10px;padding:6px 12px;font-size:13px;line-height:1.35;max-width:210px}
article[data-n="0"] :is(.dist,.esq,.pistas,.sol),article[data-n="1"] :is(.esq,.pistas,.sol),article[data-n="2"] :is(.pistas,.sol),article[data-n="3"] .sol{display:none}
article[data-n="4"] .sol>:not(.paso,.intro),article[data-n="4"] .resto{display:none}
article.reto :is(.dist,.esq,.pistas,.sol,.boton,.pistas){display:none}
.resolver{font:650 14px Inter,system-ui,sans-serif;background:#fff;color:var(--acento);border:2px solid var(--acento);border-radius:99px;padding:8px 18px;cursor:pointer;margin:0 0 16px}
.reto-caja{margin:0 0 16px}.reto-caja .cab{display:flex;justify-content:space-between;gap:12px;color:var(--gris);font-size:13px;margin-bottom:12px}
.reto-caja .cab button,.reto-caja .otra{font:600 13px Inter,system-ui,sans-serif;background:none;border:1px solid var(--borde);border-radius:99px;padding:4px 14px;cursor:pointer;color:var(--tinta)}
.turno{border:1px solid color-mix(in srgb,var(--c) 25%,white);border-left:5px solid var(--c);border-radius:14px;padding:14px 20px;margin-bottom:14px}
.turno h4{margin:0 0 8px;color:var(--c);font-size:14px}
.opcion{display:block;width:100%;text-align:left;font:15px Inter,system-ui,sans-serif;color:var(--tinta);background:#fff;border:1.5px solid var(--borde);border-radius:10px;padding:12px 16px;margin:8px 0;cursor:pointer}
.opcion:hover:enabled{border-color:var(--c)}.opcion:disabled{cursor:default;color:inherit}.opcion.bien{border-color:#15803d;background:#eef8ee}.opcion.bien:after{content:" ✅"}.opcion.mal{border-color:#b91c1c;background:#fdeeee}.opcion.mal:after{content:" ❌"}
.porque{margin:8px 0 0;font-size:14px}
.txt pre,.txt pre code{white-space:pre-wrap;overflow-wrap:anywhere}
@media print{.resolver,.reto-caja{display:none}article[data-n] :is(.dist,.pistas,.esq,.sol,.resto),article[data-n] .sol>*{display:revert!important}.boton{display:none}
body{display:block;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}nav,.sube{display:none}article,header{box-shadow:none;break-inside:auto}.txt blockquote{break-inside:avoid}}
</style>
<nav id="n"></nav><main id="m"></main><a class="sube" href="#m" title="Subir">↑</a><dialog id="d"><img alt="foto ampliada"></dialog>
<script src="https://cdn.jsdelivr.net/npm/marked@12/marked.min.js"></script>
<script>
const datos = __DATOS__;
const RETOS = __RETOS__;
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
function render(src){
  const m=[]; const p = esc(src).replace(/\$\$[\s\S]+?\$\$|\$[^$\n]+?\$/g, x=>{
    m.push(x); return '@@M'+(m.length-1)+'@@';});
  // una fórmula sola en su línea se muestra grande
  const q = p.replace(/^[ \t]*@@M(\d+)@@[ \t]*$/gm, (_,i)=>{ if(!m[i].startsWith('$$')) m[i]='$'+m[i]+'$'; return '\n@@M'+i+'@@\n';});
  return marked.parse(q,{breaks:true}).replace(/&amp;(lt|amp|gt);/g,'&$1;').replace(/\[\[([fvapr]) ([^\]]+)\]\]/g,'<span class=\"chip $1\">$2</span>').replace(/<blockquote>\s*<p><strong>Enunciado/g,'<blockquote class="enun"><p><strong>Enunciado').replace(/<blockquote>\s*<p><strong>💡/g,'<blockquote class="pistas"><p><strong>💡').replace(/<blockquote>\s*<p><strong>📌/g,'<blockquote class="dist"><p><strong>📌').replace(/<blockquote>\s*<p><strong>§([fvaprn]) /g,'<blockquote class="paso $1"><p><strong>').replace(/@@M(\d+)@@/g,(_,i)=>m[i]);
}
const flujo=__FLUJO__?'<div class="flujo"><span class="chip f">Fundamental</span><u>→</u><span class="chip v">Verosimilitud</span><u>×</u><span class="chip a">A priori</span><u>→</u><span class="chip p">Posterior</span><u>→</u><span class="chip r">Predictiva</span></div>':'';
let nav='<strong>__TITULO__</strong>', main='<header><h1>__TITULO__</h1><p class="nota">Transcripción automática, todavía sin revisar. Si algo no cuadra, manda la foto.</p>'+flujo+'</header>', k=0;
for(const sec of datos){
  nav+='<b>'+esc(sec.nombre)+'</b>'; main+='<h2>'+esc(sec.nombre)+'</h2>';
  for(const a of sec.apuntes){ k++;
    nav+=`<a href="#a${k}"><i>${k}</i><span>${esc(a.titulo)}</span></a>`;
    main+=`<article id="a${k}"><h3><span>${k}</span>${esc(a.titulo)}</h3>${a.aviso?'<div class="aviso">⚠️ Hay partes ilegibles: revisa con la foto.</div>':''}<div class="par"><div class="txt">${render(a.texto)}</div>${a.foto?`<figure><img loading="lazy" src="${a.foto}" alt="pizarra ${k}"><figcaption>clic para ampliar</figcaption></figure>`:""}</div></article>`;
  }
}
document.getElementById('n').innerHTML=nav; document.getElementById('m').innerHTML=main;
// resolver uno mismo: se elige cada pieza; un error obliga a empezar de nuevo
function ponReto(art,txt){
  const titulo=art.querySelector('h3 span').nextSibling.textContent;
  const clave=Object.keys(RETOS).find(k=>titulo.startsWith(k)); if(!clave) return;
  const pasos=RETOS[clave];
  const abre=document.createElement('button'); abre.type='button'; abre.className='resolver'; abre.textContent='✍️ Resolverla yo';
  const caja=document.createElement('div'); caja.className='reto-caja'; caja.hidden=true;
  txt.querySelector('.enun').after(abre,caja);
  let errores=0;
  const mezcla=v=>v.map(x=>[Math.random(),x]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);
  const pinta=el=>window.MathJax&&MathJax.typesetPromise&&MathJax.typesetPromise([el]);
  function empieza(){
    caja.innerHTML=`<div class="cab"><span>${pasos.length} pasos, uno detrás de otro</span><button type="button">Salir</button></div>`;
    caja.querySelector('button').onclick=()=>{ caja.hidden=true; abre.hidden=false; art.classList.remove('reto'); };
    turno(0);
  }
  function turno(i){
    if(i===pasos.length){ const fin=document.createElement('p'); fin.innerHTML=`<strong>🎉 ¡Completa! ${errores?`Con ${errores} ${errores===1?'error':'errores'} en el camino.`:'Sin ningún error.'}</strong>`; caja.appendChild(fin); return; }
    const [color,nombre,consigna,bien,malas]=pasos[i];
    const t=document.createElement('div'); t.className='turno '+color;
    t.innerHTML=`<h4>Paso ${i+1}. ${nombre}</h4><p>${consigna}</p>`;
    const porque=document.createElement('p'); porque.className='porque';
    for(const [formula,motivo,ok] of mezcla([[bien,'',true],...malas.map(m=>[m[0],m[1],false])])){
      const b=document.createElement('button'); b.type='button'; b.className='opcion'; b.innerHTML=formula;
      b.onclick=()=>{
        b.disabled=true; b.classList.add(ok?'bien':'mal');
        if(!ok){ errores++; porque.textContent=motivo+' Prueba otra.'; return; }
        t.querySelectorAll('.opcion').forEach(x=>x.disabled=true); porque.textContent='';
        turno(i+1);
      };
      t.appendChild(b);
    }
    t.appendChild(porque);
    caja.appendChild(t); pinta(t);
  }
  abre.onclick=()=>{ art.classList.add('reto'); abre.hidden=true; caja.hidden=false; if(!caja.childElementCount) empieza(); };
}
// un solo botón por pregunta: enunciado → recordatorio → esquema → pistas → cómo empieza cada paso → solución
const NIVELES=['📌 Ver el recordatorio','🗺️ Ver el esquema','💡 Ver pistas','✏️ Ver cómo empieza cada paso','✅ Ver la solución completa','🙈 Ocultar todo'];
document.querySelectorAll('article').forEach(art=>{
  const txt=art.querySelector('.txt'); if(!txt.querySelector('.enun')) return;
  const marca=[...txt.children].find(e=>e.tagName==='P'&&e.textContent.trim()==='Solución'); if(!marca) return;
  const sol=document.createElement('div'); sol.className='sol';
  while(marca.nextSibling) sol.appendChild(marca.nextSibling);
  if(sol.firstElementChild&&sol.firstElementChild.tagName==='P') sol.firstElementChild.classList.add('intro');
  const pasos=[...sol.querySelectorAll(':scope>.paso')];
  for(const p of pasos){ let tapa=false; for(const h of p.children){ if(h.textContent.trim().startsWith('②')) tapa=true; if(tapa) h.classList.add('resto'); } }
  const esq=document.createElement('div'); esq.className='esq';
  esq.innerHTML=pasos.map(p=>`<span><b class="${p.classList[1]}">${p.querySelector('strong').innerHTML}</b></span>`).join('');
  const caja=document.createElement('div'); caja.className='boton';
  caja.innerHTML='<button type="button"></button><em aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></em>';
  const boton=caja.firstChild;
  const pon=n=>{ art.dataset.n=n; boton.textContent=NIVELES[n]; caja.querySelectorAll('i').forEach((x,i)=>x.classList.toggle('ya',i<n)); };
  boton.addEventListener('click',()=>{ const n=(+art.dataset.n+1)%NIVELES.length; pon(n); if(n===0) art.scrollIntoView(); });
  txt.classList.add('ej');
  ponReto(art,txt);
  txt.querySelector('.enun').after(caja);
  const pistas=txt.querySelector(':scope>.pistas');
  marca.replaceWith(esq,...(pistas?[pistas]:[]),sol);
  pon(0);
});
const vista=new IntersectionObserver(es=>{ for(const e of es) if(e.isIntersecting){ document.querySelectorAll('nav a').forEach(x=>x.classList.toggle('on',x.hash==='#'+e.target.id)); const on=document.querySelector('nav a.on'); if(on) on.scrollIntoView({block:'nearest'}); } },{rootMargin:'0px 0px -85% 0px'});
document.querySelectorAll('article').forEach(x=>vista.observe(x));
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
    html = PLANTILLA.replace('__RETOS__', json.dumps(json.load(open(os.path.join(os.path.dirname(md), 'retos.json'))) if 'super' in md and os.path.exists(os.path.join(os.path.dirname(md), 'retos.json')) else {}).replace('</', '<\\/')).replace('__TITULO__', titulo).replace('__DATOS__', json.dumps(secciones).replace('</', '<\\/'))
    rev = 'revisados' in md or 'super' in md
    html = html.replace('__FLUJO__', 'true' if rev else 'false')
    if rev:
        html = html.replace('Transcripción automática, todavía sin revisar. Si algo no cuadra, manda la foto.', 'Versión revisada y corregida. Lo marcado con 📝 se añadió en la revisión.')
    open(os.path.join(os.path.dirname(md), 'super.html' if 'super' in md else 'apuntes-revisados.html' if rev else 'apuntes.html'), 'w').write(html)
    print(os.path.dirname(md))

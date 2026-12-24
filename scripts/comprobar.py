# /// script
# dependencies = ["playwright"]
# ///
"""Abre cada capítulo en un navegador y revisa fórmulas, texto crudo y el modo «resolverla yo».
Uso: uv run scripts/comprobar.py [02-uniparametricos ...]
Por página: [apartados, fórmulas, primeros errores, nº de errores, con texto crudo, fórmulas anchas]."""
from playwright.sync_api import sync_playwright
import pathlib,sys,json
R=str(pathlib.Path(__file__).resolve().parent.parent/'material')+'/'
with sync_playwright() as p:
    b=p.chromium.launch()
    for cap in (sys.argv[1:] or sorted(x.parent.name for x in pathlib.Path(R).glob('*/super.html'))):
        for pag in ['super.html','apuntes-revisados.html']:
            g=b.new_page(viewport={'width':1300,'height':950}); errs=[]
            g.on('pageerror',lambda e:errs.append(str(e))); g.goto(pathlib.Path(R+cap+'/'+pag).as_uri(), timeout=180000); g.wait_for_timeout(25000)
            g.evaluate("document.querySelectorAll('article').forEach(a=>a.dataset.n=5)")
            q="""()=>{const bad=[...document.querySelectorAll('mjx-merror,[data-mjx-error]')].map(e=>e.closest('article').querySelector('h3').innerText+' :: '+(e.getAttribute('data-mjx-error')||e.textContent));
              // un comando que no existe (p. ej. \\ley) no es «error»: MathJax lo pinta en rojo
              for(const e of document.querySelectorAll('mjx-container [style*="color: red"]')) bad.push(e.closest('article').querySelector('h3').innerText+' :: comando desconocido');
              const crudo=[...document.querySelectorAll('article')].filter(a=>{const c=a.cloneNode(true);c.querySelectorAll('mjx-container,pre,code').forEach(x=>x.remove());return /\\$|\\\\[a-z]{2,}|:::|\\[\\[|§/.test(c.textContent)}).map(a=>a.querySelector('h3').innerText);
              const anchas=[...document.querySelectorAll('mjx-container[display=true]')].filter(m=>{const r=m.querySelector('mjx-math');return r&&r.getBoundingClientRect().width>m.closest('article').clientWidth-60}).map(m=>m.closest('article').querySelector('h3').innerText);
              return [document.querySelectorAll('article').length,document.querySelectorAll('mjx-container').length,bad.slice(0,12),bad.length,crudo.slice(0,10),[...new Set(anchas)]]}"""
            print(cap,pag,g.evaluate(q),errs)
            if pag=='super.html':
                retos=json.load(open(R+cap+'/trabajo/retos.json'))
                print(' botones resolver',g.locator('.resolver').count(),'de',len(retos))
                g.evaluate("document.querySelectorAll('article').forEach(a=>a.dataset.n=0)")
                res=g.evaluate("""async()=>{let n=0,fail=[];for(const b of document.querySelectorAll('.resolver')){b.click();const art=b.closest('article');
                  for(let i=0;i<30;i++){const t=art.querySelectorAll('.turno')[i];if(!t)break;for(const o of t.querySelectorAll('.opcion')){if(art.querySelectorAll('.turno').length>i+1)break;if(o.disabled)continue;o.click();if(o.classList.contains('bien')){n++;break}}}
                  if(!art.querySelector('.reto-caja').textContent.includes('¡Completa!'))fail.push(art.querySelector('h3').innerText)}
                  await new Promise(r=>setTimeout(r,8000));return [n,fail,document.querySelectorAll('mjx-merror,[data-mjx-error]').length,[...document.querySelectorAll('.opcion')].filter(e=>{const c=e.cloneNode(true);c.querySelectorAll('mjx-container,code').forEach(x=>x.remove());return /\\$|\\\\[a-z]/.test(c.textContent)}).length]}""")
                print(' pasos resueltos',res[0],'de',sum(map(len,retos.values())),'sin completar',res[1],'errores',res[2],'sin render',res[3])
            g.close()
    b.close()

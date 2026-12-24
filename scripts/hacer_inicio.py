"""Genera inicio.html (página de inicio local) con enlaces a todo el material de la PC."""
import glob, os, re, html
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
cap = [("1. Introducción","01-introduccion"),("2. Modelos uniparamétricos","02-uniparametricos"),
       ("3. Modelos multiparamétricos","03-multiparametricos"),("4. Inferencia bayesiana","04-inferencia"),
       ("5. Regresión bayesiana","05-regresion"),("6. Métodos computacionales","06-computacionales")]
def a(txt, ruta):
    return f'<a href="{ruta}">{txt}</a>' if os.path.exists(ruta) else ""
filas = ""
for nombre, d in cap:
    m = f"material/{d}/"
    fotos = len(os.listdir(m + "fotos")) if os.path.isdir(m + "fotos") else 0
    filas += f'''<section><h2>{html.escape(nombre)}</h2><div class="g">
{'<div class="b rev"><b>Material completo</b>'+a("Abrir", m+"super.html")+'</div>' if os.path.exists(m+"super.html") else ""}
{'<div class="b"><b>Ejercicios de libros</b>'+a("Abrir", m+"complemento-libros.html")+'</div>' if os.path.exists(m+"complemento-libros.html") else ""}
{"".join(f'<div class="b"><b>Tema extra: {os.path.basename(t)[5:-5].upper()}</b>'+a("Abrir", t)+"</div>" for t in sorted(glob.glob("material/mas-alla/tema-*.html") if d.startswith("06") else []))}
<div class="b rev"><b>Apuntes revisados</b>{a("Con fotos", m+"apuntes-revisados.html")}{a("Texto", m+"apuntes-revisados.md")}</div>
<div class="b"><b>Apuntes de clase</b>{a("Con fotos", m+"trabajo/apuntes.html")}{a("Texto", m+"trabajo/apuntes-clase.md")}</div>
<div class="b"><b>Teoría</b>{a("PDF", m+"teoria.pdf")}{a("Texto", m+"trabajo/teoria.md")}</div>
<div class="b"><b>Práctica</b>{a("PDF", m+"practica.pdf")}{a("Texto", m+"trabajo/practica.md")}</div>
<div class="b"><b>Código R</b>{a("Abrir", m+"codigo.R")}</div>
<div class="b"><b>Fotos ({fotos})</b>{a("Carpeta", m+"fotos/")}</div></div></section>'''
gen = "".join(f"<li>{a(t,r)}</li>" for t, r in [("Sílabo","material/00-curso/silabo.pdf"),("Trabajo encargado","material/00-curso/trabajo-encargado.pdf"),
        ("Distribuciones (Gelman)","material/00-curso/distribuciones-gelman.pdf"),("Plan de estudio","planes/plan-de-estudio.md"),
        ("Cómo se construyó","assets/proceso.svg"),("Fotos junto a su transcripción","comparar.html")])
open("inicio.html","w").write(f'''<!DOCTYPE html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Estadística Bayesiana</title>
<style>body{{margin:0;background:#f6f5f1;color:#1f2430;font:16px/1.5 system-ui,sans-serif;padding:32px clamp(16px,5vw,64px)}}
h1{{font:700 30px Georgia,serif;margin:0 0 4px}}p{{color:#6b7280;margin:0 0 24px}}
h2{{font:700 19px Georgia,serif;margin:28px 0 10px;border-bottom:3px solid #2f5bea;padding-bottom:6px}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px}}
.b{{background:#fff;border:1px solid #e6e3da;border-radius:12px;padding:12px 14px}}.rev{{border-color:#2f5bea;background:#f3f6ff}}
.b b{{display:block;font-size:13px;color:#6b7280;margin-bottom:6px}}.b a{{display:inline-block;margin-right:12px;color:#2f5bea;text-decoration:none;font-weight:600}}.b a:hover{{text-decoration:underline}}
ul{{display:flex;flex-wrap:wrap;gap:8px 24px;padding:0;list-style:none}}li a{{color:#2f5bea;font-weight:600;text-decoration:none}}</style>
<h1>Estadística Bayesiana</h1><p>Todo el material del curso. Los recuadros azules son los apuntes revisados.</p>{filas}
<section><h2>Generales</h2><ul>{gen}</ul></section></html>''')
print("inicio.html listo")

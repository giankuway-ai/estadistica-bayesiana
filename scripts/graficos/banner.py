"""Genera banner.svg: actualización Beta-Binomial. Uso: python3 banner.py"""
from math import exp, lgamma, log
from pathlib import Path

A, B = 3, 7                                    # priori Beta(3, 7)
DATOS = [(0, 0), (5, 4), (10, 7), (20, 14), (50, 35), (100, 70)]  # (n, éxitos)
X0, ANCHO, BASE, ESCALA = 60, 780, 250, 18


def puntos(a, b):
    c = lgamma(a + b) - lgamma(a) - lgamma(b)
    for i in range(121):
        t = min(max(i / 120, 1e-6), 1 - 1e-6)
        y = BASE - ESCALA * exp(c + (a - 1) * log(t) + (b - 1) * log(1 - t))
        yield f"{X0 + ANCHO * i / 120:.1f},{y:.1f}"


def curva(a, b):
    return "M" + " L".join(puntos(a, b))


curvas = [curva(A + k, B + n - k) for n, k in DATOS]
# cada estado se sostiene un momento y luego se transforma en el siguiente
valores = [c for c in curvas for _ in (0, 1)] + [curvas[0]]
paso = 1 / len(curvas)
tiempos = [f"{paso * (i + f):.4f}" for i in range(len(curvas)) for f in (0, 0.55)] + ["1"]
anim = f'dur="14s" repeatCount="indefinite"'

rotulos = ""
for i, (n, k) in enumerate(DATOS):
    a, b = A + k, B + n - k
    op = ";".join("1" if j == i else "0" for j in range(len(DATOS)))
    kt = ";".join(f"{j * paso:.4f}" for j in range(len(DATOS)))
    texto = "solo la priori" if n == 0 else f"n = {n} · éxitos = {k}"
    rotulos += (f'<text x="840" y="62" text-anchor="end" fill="#e6edf3" font-size="17" opacity="{int(i == 0)}">'
                f'{texto} · media = {a / (a + b):.2f}'
                f'<animate attributeName="opacity" calcMode="discrete" values="{op}" keyTimes="{kt}" {anim}/></text>\n')
    if n:  # la proporción observada solo existe cuando ya hay datos
        x = X0 + ANCHO * k / n
        rotulos += (f'<g opacity="0"><line x1="{x:.1f}" y1="80" x2="{x:.1f}" y2="{BASE}" stroke="#22d3ee" stroke-dasharray="3 5"/>'
                    f'<text x="{x + 8:.1f}" y="92" fill="#22d3ee" font-size="13">proporción observada = {k / n:.2f}</text>'
                    f'<animate attributeName="opacity" calcMode="discrete" values="{op}" keyTimes="{kt}" {anim}/></g>\n')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 300" font-family="system-ui,sans-serif">
<rect width="900" height="300" rx="14" fill="#0d1117"/>
<text x="60" y="40" fill="#e6edf3" font-size="24" font-weight="700">Estadística Bayesiana</text>
<text x="60" y="62" fill="#8b949e" font-size="15">priori Beta(3, 7) + datos → posteriori</text>
{rotulos}<line x1="{X0}" y1="{BASE}" x2="{X0 + ANCHO}" y2="{BASE}" stroke="#30363d"/>
<path d="{curvas[0]}" fill="none" stroke="#fb923c" stroke-width="1.5" stroke-dasharray="6 5"/>
<path d="{curvas[0]}" fill="#4ade80" fill-opacity="0.18" stroke="#4ade80" stroke-width="2.5">
<animate attributeName="d" values="{";".join(valores)}" keyTimes="{";".join(tiempos)}" {anim}/></path>
<text x="{X0}" y="274" fill="#8b949e" font-size="13" text-anchor="middle">0</text>
<text x="{X0 + ANCHO / 2}" y="274" fill="#8b949e" font-size="13" text-anchor="middle">θ</text>
<text x="{X0 + ANCHO}" y="274" fill="#8b949e" font-size="13" text-anchor="middle">1</text>
</svg>'''
(Path(__file__).parents[2] / 'assets' / "banner.svg").write_text(svg, encoding="utf-8")

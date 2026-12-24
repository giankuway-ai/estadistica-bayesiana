# /// script
# dependencies = ["numpy", "scipy", "contourpy"]
# ///
"""Genera cap-1.svg … cap-6.svg, una animación por capítulo. Uso: uv run scripts/graficos/animaciones.py"""
from pathlib import Path
import numpy as np
from contourpy import contour_generator
from scipy import stats
from scipy.optimize import brentq

# colores de las etapas (los de la página, aclarados para fondo oscuro)
F, V, A, P, R = '#79a8ff', '#22d3ee', '#fb923c', '#4ade80', '#c084fc'
TXT, GRIS, EJE = '#e6edf3', '#8b949e', '#30363d'
W, H, DUR = 440, 260, 12
X0, X1, Y0, Y1 = 30, 410, 222, 78          # área de dibujo


class Lienzo:
    def __init__(self, titulo, sub):
        self.css, self.c = {}, []
        self.titulo, self.sub = titulo, sub

    def clase(self, a, b=95, tipo='op'):
        """Visible entre a % y b % del ciclo. Sin animación se ve el estado final."""
        n = f'{tipo}{a:g}_{b:g}'.replace('.', 'd')
        ini, fin = ('opacity:0', 'opacity:1') if tipo == 'op' else ('transform:scaleY(0)', 'transform:scaleY(1)')
        entra = 2 if tipo == 'op' else 7
        self.css[n] = f'@keyframes {n}{{0%,{a:g}%{{{ini}}}{a+entra:g}%,{b:g}%{{{fin}}}{min(b+2,100):g}%,100%{{{ini}}}}}'
        return n

    def add(self, s, a=None, b=95, final=True):
        if a is not None:
            s = f'<g class="{self.clase(a, b)}"{"" if final else " opacity=\"0\""}>{s}</g>'
        self.c.append(s)

    def texto(self, x, y, s, color=TXT, t=13, ancla='start', **k):
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" font-size="{t}" text-anchor="{ancla}">{s}</text>', **k)

    def linea(self, xs, ys, color, ancho=2, extra='', **k):
        self.add(f'<path d="{camino(xs, ys)}" fill="none" stroke="{color}" stroke-width="{ancho}" {extra}/>', **k)

    def eje(self, nombre, marcas=()):
        self.add(f'<path d="M{X0},{Y0}H{X1}" stroke="{EJE}"/>')
        for px, m in marcas:
            self.texto(px, Y0 + 16, m, GRIS, 11, 'middle')
        self.texto(X1, Y0 + 31, nombre, GRIS, 12, 'end')

    def guarda(self, archivo):
        reglas = ''.join(self.css.values())
        usos = ''.join(f'.{n}{{animation:{n} {DUR}s linear infinite}}' for n in self.css)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui,sans-serif">\n'
               f'<title>{self.titulo}: {self.sub}</title>\n<style>[class^=sy]{{transform-box:fill-box;transform-origin:bottom}}'
               f'{reglas}@media (prefers-reduced-motion:no-preference){{{usos}}}</style>\n'
               f'<rect width="{W}" height="{H}" rx="12" fill="#0d1117"/>\n'
               f'<text x="20" y="30" fill="{TXT}" font-size="17" font-weight="700">{self.titulo}</text>\n'
               f'<text x="20" y="49" fill="{GRIS}" font-size="12.5">{self.sub}</text>\n' + '\n'.join(self.c) + '\n</svg>\n')
        (Path(__file__).parents[2] / 'assets' / archivo).write_text(svg, encoding='utf-8')


def camino(xs, ys):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys))


def ex(x, a, b):
    return X0 + (X1 - X0) * (np.asarray(x) - a) / (b - a)


def ey(y, tope):
    return Y0 - (Y0 - Y1) * np.asarray(y) / tope


def morfo(caminos, tiempos, extra):
    """Path que pasa por los caminos; se detiene en cada uno. Estado base: el último."""
    val, kt = [], []
    for i, c in enumerate(caminos):
        val += [c, c]
        kt += [tiempos[i], tiempos[i + 1] - .035 if i + 1 < len(caminos) else 1]
    return (f'<path d="{caminos[-1]}" {extra}><animate attributeName="d" values="{";".join(val)}" '
            f'keyTimes="{";".join(f"{k:.4f}" for k in kt)}" dur="{DUR}s" repeatCount="indefinite"/></path>')


def cap1():
    """Ejemplo 1: transmisión de señales."""
    L = Lienzo('Teorema de Bayes', 'Llega un 1: ¿de verdad enviaron un 1?')
    previa, vero = np.array([.6, .4]), np.array([.82, .18])
    post = previa * vero / (previa * vero).sum()
    base, alto = 206, 120
    grupos = [(82, 'A priori', A, previa, 4), (220, 'Pr(recibir 1)', F, vero, 28), (358, 'Posterior', P, post, 54)]
    for cx, nombre, col, val, t in grupos:
        L.add(f'<path d="M{cx-52},{base}H{cx+52}" stroke="{EJE}"/>')
        L.texto(cx, 246, nombre, col, 13, 'middle', a=t)
        for j, v in enumerate(val):
            x = cx - 44 + 48 * j
            L.add(f'<rect class="{L.clase(t, tipo="sy")}" x="{x}" y="{base-alto*v:.1f}" width="40" height="{alto*v:.1f}" rx="3" fill="{col}" fill-opacity="{1 if j == 0 else .4}"/>')
            L.texto(x + 20, base - alto * v - 6, f'{v:.2f}', TXT, 13, 'middle', a=t + 6)
            L.texto(x + 20, base + 16, f'envió {1-j}', GRIS, 11, 'middle')
    L.texto(151, 150, '×', TXT, 22, 'middle', a=26)
    L.texto(289, 150, '∝', TXT, 22, 'middle', a=50)
    L.guarda('cap-1.svg')


def cap2():
    """Ejemplo 7: presión sanguínea, varianza conocida."""
    L = Lienzo('La posterior aprende', 'Normal con varianza conocida: entra un dato a la vez')
    y, s2, mu0, t20 = np.array([3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9]), 25, 0, 100
    x = np.linspace(-20, 20, 121)
    px = ex(x, -20, 20)
    tiempos = [.02 + .1 * i for i in range(9)]
    tiempos[0] = 0
    curvas = []
    for n in range(9):
        t2 = 1 / (1 / t20 + n / s2)
        m = t2 * (mu0 / t20 + y[:n].sum() / s2)
        curvas.append(camino(px, ey(stats.norm.pdf(x, m, t2**.5), .24)))
        fin = 97 if n == 8 else 100 * tiempos[n + 1] - 2
        L.texto(420, 70, f'n = {n} · media {m:.1f} · varianza {t2:.1f}', TXT, 13, 'end',
                a=100 * tiempos[n], b=fin, final=n == 8)
    L.eje('θ: cambio medio de presión (mmHg)', [(ex(v, -20, 20), v) for v in (-20, -10, 0, 10, 20)])
    L.linea(px, ey(stats.norm.pdf(x, mu0, t20**.5), .24), A, 1.8, 'stroke-dasharray="6 5"')
    L.add(morfo(curvas, tiempos, f'fill="{P}" fill-opacity=".18" stroke="{P}" stroke-width="2.4"'))
    for i, v in enumerate(y):
        L.add(f'<circle cx="{ex(v, -20, 20):.1f}" cy="{Y0}" r="4.5" fill="{V}"/>', a=100 * tiempos[i + 1] - 4)
    L.texto(34, 100, '– – a priori', A, 12)
    L.texto(34, 117, '● datos', V, 12)
    L.texto(34, 134, '— posterior', P, 12)
    L.guarda('cap-2.svg')


def cap3():
    """Ejemplo 15: normal con media y varianza desconocidas."""
    L = Lienzo('Dos parámetros a la vez', 'Se simula (μ, σ²) y cada marginal sale de los puntos')
    y = np.array([28, 29, 24, 37, 36, 26, 29, 26, 22, 20, 25, 23, 32, 27, 33, 24, 36, 28, 27, 32, 28, 24, 21, 32, 26, 27,
                  24, 29, 34, 25, 36, 30, 28, 39, 16, 30, 28, 32, 27, 28, 23, 27, 23, 25, 36, 31, 24, 16, 29, 21, 26, 27,
                  25, 40, 31, 28, 30, 26, 32, 19, 29, 22, 33, 25])
    n, yb, s2 = len(y), y.mean(), y.var(ddof=1)
    m0, m1, v0, v1 = 25.4, 30, 12, 48
    fx = lambda m: 48 + 250 * (m - m0) / (m1 - m0)
    fy = lambda v: 222 - 112 * (v - v0) / (v1 - v0)
    marg_v = lambda v: stats.invgamma.pdf(v, (n - 1) / 2, scale=(n - 1) * s2 / 2)
    m, v = np.linspace(m0, m1, 90), np.linspace(v0, v1, 90)
    M, S = np.meshgrid(m, v)
    z = stats.norm.pdf(M, yb, (S / n)**.5) * marg_v(S)
    L.add(f'<path d="M48,110V222H298" fill="none" stroke="{EJE}"/>')
    for q in (.05, .2, .45, .75):
        for c in contour_generator(m, v, z).lines(q * z.max()):
            L.linea(fx(c[:, 0]), fy(c[:, 1]), P, 1.3, f'opacity="{.35 + .5 * q:.2f}"')
    g = np.random.default_rng(15)
    for b in range(10):
        vs = (n - 1) * s2 / g.chisquare(n - 1, 22)
        ms = g.normal(yb, (vs / n)**.5)
        pts = ''.join(f'<circle cx="{fx(a):.1f}" cy="{fy(c):.1f}" r="1.9"/>'
                      for a, c in zip(ms, vs) if m0 < a < m1 and v0 < c < v1)
        L.add(f'<g fill="{TXT}" fill-opacity=".8">{pts}</g>', a=6 + 5 * b)
    dm = stats.t.pdf(m, n - 1, yb, (s2 / n)**.5)
    L.linea(fx(m), 104 - 40 * dm / dm.max(), P, 2.2, f'style="fill:{P};fill-opacity:.18"', a=58)
    dv = marg_v(v)
    L.linea(306 + 48 * dv / dv.max(), fy(v), P, 2.2, f'style="fill:{P};fill-opacity:.18"', a=68)
    L.texto(306, 92, 'μ: t de Student', TXT, 12, a=58)
    L.texto(366, 160, 'σ²: χ²-inv', TXT, 12, a=68)
    for k in (26, 27, 28, 29):
        L.texto(fx(k), 238, k, GRIS, 11, 'middle')
    for k in (20, 30, 40):
        L.texto(42, fy(k) + 4, k, GRIS, 11, 'end')
    L.texto(298, 250, 'μ', GRIS, 13, 'end')
    L.texto(30, 112, 'σ²', GRIS, 13, 'middle')
    L.guarda('cap-3.svg')


def cap4():
    """Ejemplo 20: posterior Gamma(6, 11), intervalo de máxima densidad."""
    L = Lienzo('Intervalo de máxima densidad', 'La línea baja hasta encerrar el 98 % de la posterior')
    d = stats.gamma(6, scale=1 / 11)
    moda, tope = 5 / 11, d.pdf(5 / 11) * 1.12

    def hpd(p):
        def lados(h):
            return brentq(lambda t: d.pdf(t) - h, 1e-9, moda), brentq(lambda t: d.pdf(t) - h, moda, 5)
        h = brentq(lambda h: np.diff(d.cdf(lados(h)))[0] - p, 1e-6, d.pdf(moda) * (1 - 1e-9))
        return h, *lados(h)

    fx = lambda t: ex(t, 0, 1.6)
    x = np.linspace(0, 1.6, 161)
    niveles, tiempos = [.2, .5, .8, .9, .98], [0, .16, .32, .48, .64]
    zonas, lineas = [], []
    for i, p in enumerate(niveles):
        h, a, b = hpd(p)
        t = np.linspace(a, b, 60)
        zonas.append(camino(fx(np.r_[a, t, b]), np.r_[Y0, ey(d.pdf(t), tope), Y0]) + 'Z')
        lineas.append(camino([X0, 300], [ey(h, tope)] * 2))
        L.texto(405, 100, f'{100 * p:.0f} %', P, 26, 'end', a=100 * tiempos[i],
                b=97 if i == 4 else 100 * tiempos[i + 1] - 2, final=i == 4)
        L.texto(405, 120, f'[{a:.2f}, {b:.2f}]', TXT, 14, 'end', a=100 * tiempos[i],
                b=97 if i == 4 else 100 * tiempos[i + 1] - 2, final=i == 4)
    print('HPD 98 %:', hpd(.98)[1:])
    L.eje('θ', [(fx(k), f'{k:.1f}') for k in (0, .4, .8, 1.2, 1.6)])
    L.add(morfo(zonas, tiempos, f'fill="{P}" fill-opacity=".35"'))
    L.linea(fx(x), ey(d.pdf(x), tope), P, 2.4)
    L.add(morfo(lineas, tiempos, f'fill="none" stroke="{A}" stroke-width="1.6" stroke-dasharray="5 4"'))
    L.texto(405, 142, 'posterior Gamma(6, 11)', GRIS, 12, 'end')
    L.guarda('cap-4.svg')


def cap5():
    """Datos simulados: los del Ejemplo 21 no se publican."""
    L = Lienzo('Muchas rectas posibles', 'Promedio frente a una observación nueva')
    g = np.random.default_rng(5)
    n = 16
    x = np.sort(g.uniform(.6, 9.4, n))
    y = 2 + .6 * x + g.normal(0, .9, n)
    X = np.c_[np.ones(n), x]
    XtX = np.linalg.inv(X.T @ X)
    b = XtX @ X.T @ y
    s2 = ((y - X @ b)**2).sum() / (n - 2)
    fx, fy = lambda t: ex(t, 0, 10), lambda t: ey(t, 10.5)
    t = np.linspace(0, 10, 50)
    T = np.c_[np.ones(50), t]
    q, h = stats.t.ppf(.975, n - 2), np.einsum('ij,jk,ik->i', T, XtX, T)

    def banda(var, col, op, a):
        e = q * np.sqrt(var)
        L.add(f'<path d="{camino(fx(np.r_[t, t[::-1]]), fy(np.r_[T @ b + e, (T @ b - e)[::-1]]))}Z" fill="{col}" fill-opacity="{op}"/>', a=a)

    L.eje('x')
    banda(s2 * (1 + h), R, .22, 72)
    banda(s2 * h, P, .32, 56)
    for i in range(24):
        v = (n - 2) * s2 / g.chisquare(n - 2)
        c = g.multivariate_normal(b, v * XtX)
        L.linea(fx(np.array([0, 10])), fy(c[0] + c[1] * np.array([0, 10])), P, 1, 'opacity=".55"', a=22 + 1.3 * i)
    for i in range(n):
        L.add(f'<circle cx="{fx(x[i]):.1f}" cy="{fy(y[i]):.1f}" r="4" fill="{V}"/>', a=2 + i)
    L.texto(34, 80, '● datos simulados', V, 12)
    L.texto(34, 97, '— rectas de la posterior', P, 12, a=22)
    L.texto(406, 192, 'promedio, 95 %', P, 12, 'end', a=56)
    L.texto(406, 209, 'observación nueva, 95 %', R, 12, 'end', a=72)
    L.guarda('cap-5.svg')


def cap6():
    """Ejemplo 25: muestreo de rechazo con m = 2 y propuesta Gamma(2, escala 0.5)."""
    L = Lienzo('Muestreo de rechazo', 'Bajo la curva verde se acepta; entre las dos, se rechaza')
    f = lambda t: 114.5456 * t**3 * np.exp(-5 * t - t**2 / 8)
    prop = stats.gamma(2, scale=.5)
    m = 2
    x = np.linspace(0, 3, 151)
    assert (f(x[1:]) <= m * prop.pdf(x[1:])).all()
    fx, fy = lambda t: ex(t, 0, 3), lambda t: ey(t, 1.55)
    L.eje('θ', [(fx(k), k) for k in (0, 1, 2, 3)])
    L.linea(fx(x), fy(m * prop.pdf(x)), F, 2, 'stroke-dasharray="6 4"')
    L.linea(fx(x), fy(f(x)), P, 2.4, f'style="fill:{P};fill-opacity:.12"')
    g = np.random.default_rng(23)
    si = tot = 0
    for b in range(12):
        t = prop.rvs(25, random_state=g)
        alto = g.uniform(size=25) * m * prop.pdf(t)
        ok = alto < f(t)
        si, tot = si + ok.sum(), tot + 25
        ini = 4 + 6 * b
        for sel, col in ((ok, P), (~ok, '#f87171')):
            pts = ''.join(f'<circle cx="{fx(a):.1f}" cy="{fy(c):.1f}" r="2.1"/>' for a, c in zip(t[sel], alto[sel]) if a < 3)
            L.add(f'<g fill="{col}" fill-opacity=".9">{pts}</g>', a=ini)
        L.texto(405, 142, f'aceptados: {si} de {tot}', TXT, 14, 'end', a=ini, b=95 if b == 11 else ini + 4, final=b == 11)
    L.texto(405, 88, '– – 2 · g(θ), propuesta', F, 12, 'end')
    L.texto(405, 105, '— posterior', P, 12, 'end')
    L.texto(405, 122, '● rechazado', '#f87171', 12, 'end')
    L.guarda('cap-6.svg')


for c in (cap1, cap2, cap3, cap4, cap5, cap6):
    c()

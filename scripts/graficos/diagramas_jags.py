# /// script
# dependencies = ["matplotlib", "numpy", "scipy"]
# ///
"""Diagramas del tema JAGS, con simulaciones de JAGS. Necesita JAGS y rjags. Uso: uv run scripts/graficos/diagramas_jags.py"""
import io, os, subprocess
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.integrate import quad
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
F, V, A, P, R, GRIS = '#1d4ed8', '#0891b2', '#c2410c', '#15803d', '#7e22ce', '#6a6f7c'
D = 'material/mas-alla/diagramas'
plt.rcParams.update({'font.size': 11, 'svg.fonttype': 'path', 'axes.spines.top': False, 'axes.spines.right': False, 'axes.spines.left': False,
                     'axes.edgecolor': '#b9bcc4', 'svg.hashsalt': 'bayes', 'mathtext.fontset': 'cm', 'legend.frameon': False})

def r(codigo):
    s = subprocess.run(['Rscript', '-e', 'suppressMessages(source("scripts/correr.R"))\n' + codigo], capture_output=True, text=True, check=True).stdout
    return np.loadtxt(io.StringIO(s))

def guarda(fig, nombre):
    fig.tight_layout(); fig.savefig(f'{D}/{nombre}.svg', metadata={'Date': None}); plt.close(fig)

# --- el error de la precisión (práctica 6, pregunta 6)
x = r('''y <- c(7.1, 6.2, 4.3, 3.5, 8.4, 2.0, 7.4, 6.6, 2.7, 6.9)
s <- sapply(c("1/4", "4"), function(p) correr(sprintf("model{ for (i in 1:n){ y[i] ~ dnorm(theta, %s) }\\n theta ~ dt(0, 1, 1) }", p), list(y = y, n = 10), "theta")$x[, 1])
write.table(s, row.names = FALSE, col.names = FALSE)''')
f = lambda t: np.exp(-1.25*(t - 5.51)**2)/(1 + t*t)
k = 1/quad(f, 0, 11)[0]; g = np.linspace(2.8, 8, 400)
fig, a = plt.subplots(figsize=(5.2, 3.9)); b = np.linspace(2.8, 8, 90)
a.hist(x[:, 1], b, density=True, color=A, alpha=.45, label=r'mal: dnorm(theta, 4)')
a.hist(x[:, 0], b, density=True, color=P, alpha=.45, label=r'bien: dnorm(theta, 1/4)')
a.plot(g, k*f(g), color='#1f2330', lw=1.8, label='posterior exacta')
a.set_yticks([]); a.set_xlabel(r'resistencia media $\theta$ (MPa)'); a.legend(loc='upper center', bbox_to_anchor=(.5, -.2), fontsize=10.5)
guarda(fig, 'jags-precision')

# --- priori implícita de la diferencia (Kruschke 8.4)
x = r('''s <- sapply(c(2, 1, 0.5), function(a) correr("model{ for (j in 1:2){ theta[j] ~ dbeta(a, a) }\\n dif <- theta[1] - theta[2] }", list(a = a), "dif")$x[, 1])
write.table(s, row.names = FALSE, col.names = FALSE)''')
fig, ax = plt.subplots(3, 1, figsize=(5.2, 5.8), sharex=True, sharey=True)
for a, d, t in zip(ax, x.T, ['cada θ con beta(2, 2)', 'cada θ con beta(1, 1)', 'cada θ con beta(0.5, 0.5)']):
    n, bb, _ = a.hist(d, np.linspace(-1, 1, 41), density=True, color=A, alpha=.28)
    for p in a.patches:
        if abs(p.get_x() + p.get_width()/2) > .5: p.set_alpha(.8)
    a.set_yticks([]); a.set_title(t, fontsize=12, loc='left', color=A, fontweight='bold')
ax[2].set_xlabel(r'$\theta_1-\theta_2$, sin datos (oscuro: difieren más de 0.5)')
guarda(fig, 'jags-diferencia')

# --- mapa del tema
s = []
def caja(x, y, w, h, fill, stroke): s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
def txt(x, y, t, size=14, col='#1f2330', b=False, mono=False): s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="middle"{" font-weight=\'700\'" if b else ""}{" font-family=\'ui-monospace,Menlo,Consolas,monospace\'" if mono else ""}>{t}</text>')
def linea(d): s.append(f'<path d="{d}" fill="none" stroke="{GRIS}" stroke-width="1.8" marker-end="url(#f)"/>')
txt(220, 22, 'Tú escribes', 15, b=True)
for i, (n, c, col, bg) in enumerate((('Fundamental', 'y[i] ~ dpois(theta)', F, '#eef2fd'), ('A priori', 'theta ~ dweib(2, 1/8)', A, '#fdf1ea'), ('Lo que quieres saber', 'h &lt;- sqrt(theta)', R, '#f5eefb'))):
    y = 34 + 62*i
    caja(40, y, 360, 54, bg, col); txt(220, y + 22, n, 14.5, col, True); txt(220, y + 43, c, 14, mono=True)
linea('M220 212 V234')
txt(220, 254, 'JAGS hace', 15, b=True)
caja(40, 264, 360, 76, '#eaf5ee', P); txt(220, 288, 'Arma la posterior y elige cómo simularla', 14.5, P, True); txt(220, 309, 'sin k, sin condicionales, sin tamaño de salto', 13); txt(220, 329, 'también simula la predictiva', 13)
linea('M220 340 V362')
txt(220, 382, 'Tú revisas', 15, b=True)
caja(20, 392, 195, 96, '#f4f4f1', '#c9cbd2'); txt(117, 415, '¿Llegó la cadena?', 14.5, b=True); txt(117, 439, 'trazas, R-hat', 13.5); txt(117, 461, 'tamaño efectivo', 13.5)
caja(225, 392, 195, 96, '#fdf1ea', A); txt(322, 415, '¿Está bien escrito?', 14.5, A, True); txt(322, 439, 'precisión, no varianza', 13.5); txt(322, 461, 'predictiva contra datos', 13.5); txt(322, 480, 'JAGS no lo avisa', 12.5, GRIS)
open(f'{D}/jags-mapa.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="440" height="496" viewBox="0 0 440 496" font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
    f'<defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{GRIS}"/></marker></defs>' + ''.join(s) + '</svg>')
print('ok')

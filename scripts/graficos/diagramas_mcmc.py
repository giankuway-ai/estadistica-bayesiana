# /// script
# dependencies = ["matplotlib", "numpy"]
# ///
"""Diagramas del tema MCMC, con cadenas simuladas en R. Uso: uv run scripts/graficos/diagramas_mcmc.py"""
import io, os, subprocess
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
F, V, A, P, R, GRIS = '#1d4ed8', '#0891b2', '#c2410c', '#15803d', '#7e22ce', '#6a6f7c'
D = 'material/mas-alla/diagramas'
plt.rcParams.update({'font.size': 11, 'svg.fonttype': 'path', 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.edgecolor': '#b9bcc4', 'svg.hashsalt': 'bayes', 'mathtext.fontset': 'cm'})

def r(codigo):
    s = subprocess.run(['Rscript', '-e', 'RNGkind(sample.kind="Rejection")\n' + codigo], capture_output=True, text=True, check=True).stdout
    return np.loadtxt(io.StringIO(s))

def guarda(fig, nombre):
    fig.savefig(f'{D}/{nombre}.svg', metadata={'Date': None}); plt.close(fig)

# --- tres tamaños de salto: mismas semillas e inicio que la tabla del texto
c = r('''nucleo <- function(t) if (t <= 0) 0 else t^3*exp(-5*t - t^2/8)
met <- function(inicio, N, s){ th <- numeric(N); th[1] <- inicio
  for (i in 2:N){ p <- rnorm(1, th[i-1], s); th[i] <- if (runif(1) < nucleo(p)/nucleo(th[i-1])) p else th[i-1] }; th }
m <- sapply(c(0.05, 0.8, 10), function(s) { set.seed(1); met(3, 5000, s) })
write.table(m[1:500, ], row.names = FALSE, col.names = FALSE)''')
fig, ax = plt.subplots(3, 1, figsize=(5.2, 6), sharex=True, sharey=True)
for a, x, t, col in zip(ax, c.T, ['Salto 0.05: pasitos, tarda en llegar', 'Salto 0.8: llega rápido y recorre', 'Salto 10: casi todo se rechaza, se pega'], [A, P, A]):
    a.axhspan(.212, 1.647, color=P, alpha=.10, lw=0)
    a.plot(x, color=col, lw=1.1); a.set_title(t, fontsize=12, loc='left', color=col, fontweight='bold'); a.set_ylabel(r'$\theta$'); a.set_ylim(0, 3.2)
ax[2].set_xlabel('paso (primeros 500)    banda: 95 % central de la posterior', fontsize=10.5)
fig.tight_layout(); guarda(fig, 'mcmc-saltos')

# --- primeros pasos de Gibbs, velocidad de la luz
y = [28,29,24,37,36,26,29,26,22,20,25,23,32,27,33,24,36,28,27,32,28,24,21,32,26,27,24,29,34,25,36,30,28,39,16,30,28,32,27,28,23,27,23,25,36,31,24,16,29,21,26,27,25,40,31,28,30,26,32,19,29,22,33,25]
g = r(f'''y <- c({",".join(map(str, y))}); n <- 64; set.seed(500); mu <- s2 <- numeric(12); mu[1] <- 25.2; s2[1] <- 52
for (i in 2:12){{ mu[i] <- rnorm(1, mean(y), sqrt(s2[i-1]/n)); s2[i] <- 1/rgamma(1, n/2, sum((y - mu[i])^2)/2) }}
write.table(cbind(mu, s2), row.names = FALSE, col.names = FALSE)''')
y = np.array(y); n = 64
M, S2 = np.meshgrid(np.linspace(24.8, 30.2, 300), np.linspace(13, 56, 300))
l = -(n/2 + 1)*np.log(S2) - ((n - 1)*y.var(ddof=1) + n*(M - y.mean())**2)/(2*S2); z = np.exp(l - l.max())
fig, a = plt.subplots(figsize=(5.2, 4.3))
a.contourf(M, S2, z, levels=[.05, .25, .5, .75, 1], colors=[P], alpha=.18); a.contour(M, S2, z, levels=[.05, .25, .5, .75], colors=P, linewidths=.8)
for i in range(1, len(g)):
    a.plot([g[i-1, 0], g[i, 0]], [g[i-1, 1]]*2, color=F, lw=1.7, label=r'simula $\mu$, con $\sigma^2$ fijo' if i == 1 else None)
    a.plot([g[i, 0]]*2, [g[i-1, 1], g[i, 1]], color=A, lw=1.7, label=r'simula $\sigma^2$, con $\mu$ fijo' if i == 1 else None)
a.plot(*g.T, 'o', color='#1f2330', ms=4); a.annotate('inicio', g[0], xytext=(0, 7), textcoords='offset points', ha='center', fontsize=11)
a.set_xlabel(r'$\mu$'); a.set_ylabel(r'$\sigma^2$'); a.legend(frameon=False, loc='upper center', bbox_to_anchor=(.5, -.16), ncol=1, fontsize=10.5)
fig.tight_layout(); guarda(fig, 'mcmc-gibbs')

# --- mapa del tema
s = []
def caja(x, y, w, h, fill, stroke): s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
def txt(x, y, t, size=14, col='#1f2330', b=False): s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="middle"{" font-weight=\'700\'" if b else ""}>{t}</text>')
def linea(d): s.append(f'<path d="{d}" fill="none" stroke="{GRIS}" stroke-width="1.8" marker-end="url(#f)"/>')
caja(30, 6, 380, 56, '#f4f4f1', '#c9cbd2'); txt(220, 28, 'Lo que ya viste: Monte Carlo y rechazo', 15, b=True); txt(220, 49, 'con muchos parámetros, casi nada se acepta', 13)
linea('M220 62 V84')
caja(60, 86, 320, 36, '#2b3040', '#2b3040'); txt(220, 109, '¿Conozco las condicionales?', 14.5, '#fff', True)
linea('M120 122 V142'); linea('M320 122 V142')
caja(20, 144, 195, 100, '#eef2fd', F); txt(117, 166, 'No', 15, F, True); txt(117, 188, 'METROPOLIS', 14, F, True); txt(117, 210, 'proponer, comparar', 13); txt(117, 230, 'y decidir si u &lt; R', 13)
caja(225, 144, 195, 100, '#fdf1ea', A); txt(322, 166, 'Sí', 15, A, True); txt(322, 188, 'GIBBS', 14, A, True); txt(322, 210, 'un parámetro a la vez,', 13); txt(322, 230, 'siempre se acepta', 13)
linea('M117 244 V268'); linea('M322 244 V268')
caja(20, 270, 400, 100, '#f5eefb', R); txt(220, 293, '¿Le creo a la simulación?', 15, R, True); txt(220, 316, 'trazas · R-hat', 13.5); txt(220, 337, 'tamaño efectivo · error de simulación', 13.5); txt(220, 358, 'con varias cadenas e inicios alejados', 13, GRIS)
linea('M220 370 V394')
caja(30, 396, 380, 56, '#eaf5ee', P); txt(220, 418, 'Resumir la posterior', 15, P, True); txt(220, 439, 'medias, intervalos y predictiva, como siempre', 13)
open(f'{D}/mcmc-mapa.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="440" height="460" viewBox="0 0 440 460" font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
    f'<defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{GRIS}"/></marker></defs>' + ''.join(s) + '</svg>')
print('ok')

# /// script
# dependencies = ["matplotlib", "scipy", "numpy"]
# ///
"""Diagramas de la teoría, calculados con los datos de los ejemplos. Uso: uv run scripts/graficos/diagramas.py"""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy import stats
from scipy.special import betaln

# mismos colores que las etapas de la página
F, V, A, P, R, GRIS = '#1d4ed8', '#0891b2', '#c2410c', '#15803d', '#7e22ce', '#6a6f7c'
D = 'material/02-uniparametricos/diagramas'
plt.rcParams.update({'font.size': 11, 'svg.fonttype': 'path', 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.spines.left': False, 'axes.edgecolor': '#b9bcc4', 'legend.frameon': False, 'lines.linewidth': 2.2,
                     'svg.hashsalt': 'bayes', 'mathtext.fontset': 'cm'})

def figura(filas=1, alto=3.3):
    fig, ax = plt.subplots(filas, 1, figsize=(5.2, alto), squeeze=False)
    for a in ax[:, 0]:
        a.set_yticks([])
    return fig, ax[:, 0]

def guarda(fig, nombre, ax):
    for a in ax:
        a.set_ylim(bottom=0)
        a.legend(loc='upper center', bbox_to_anchor=(0.5, -0.3 if len(ax) == 1 else -0.25), ncol=1, fontsize=10.5, handlelength=2.4)
    fig.tight_layout(h_pad=1.6)
    fig.savefig(f'{D}/{nombre}.svg', metadata={'Date': None})
    plt.close(fig)

# --- normal, varianza conocida (Ejemplo 7: presión sanguínea)
y = np.array([3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9]); s2, mu0, t20 = 25, 0, 100
n, yb = len(y), y.mean()
t2n = 1/(1/t20 + n/s2); mun = t2n*(mu0/t20 + n*yb/s2)
print(f'ej7: ybar={yb:.4f} mu_n={mun:.4f} tau2_n={t2n:.4f}  pred var={t2n+s2:.4f}')
x = np.linspace(-20, 20, 600)
fig, ax = figura(); a = ax[0]
a.plot(x, stats.norm.pdf(x, mu0, t20**.5), color=A, ls='--', label=r'A priori $N(0,\ 100)$')
a.plot(x, stats.norm.pdf(x, yb, (s2/n)**.5), color=V, ls=':', label=rf'Verosimilitud: centro $\bar y={yb:.2f}$')
a.plot(x, stats.norm.pdf(x, mun, t2n**.5), color=P, label=rf'Posterior $N({mun:.2f},\ {t2n:.2f})$')
a.set_xlabel(r'$\theta$: cambio medio de presión (mmHg)')
guarda(fig, 'normal-posterior', ax)

x = np.linspace(-22, 15, 600)
fig, ax = figura(); a = ax[0]
a.plot(x, stats.norm.pdf(x, mun, t2n**.5), color=P, label=rf'Posterior de $\theta$: varianza {t2n:.2f}')
a.plot(x, stats.norm.pdf(x, mun, (t2n+s2/5)**.5), color=R, ls='--', label=rf'Promedio de 5 nuevos: {t2n:.2f} + 25/5 = {t2n+s2/5:.2f}')
a.plot(x, stats.norm.pdf(x, mun, (t2n+s2)**.5), color=R, label=rf'Un paciente nuevo: {t2n:.2f} + 25 = {t2n+s2:.2f}')
a.set_xlabel('mmHg')
guarda(fig, 'normal-predictiva', ax)

# --- normal, media conocida (Ejemplo 8: empaquetadora)
w = np.array([499.75,500.42,500.20,500.16,500.26,500.18,500.06,500.10,500.28,499.85,500.27,499.75,499.81,499.95])
v0, s0 = 4, 0.025; vn = v0+len(w); sn = (v0*s0 + ((w-500)**2).sum())/vn
inv = lambda x, v, s: stats.invgamma.pdf(x, v/2, scale=v*s/2)
fuera = stats.invgamma.sf(0.05, vn/2, scale=vn*sn/2)
print(f'ej8: nu_n={vn} sigma2_n={sn:.8f} P(>0.05)={fuera:.6f}')
x = np.linspace(0.001, 0.12, 600)
fig, ax = figura(); a = ax[0]
a.plot(x, inv(x, v0, s0), color=A, ls='--', label=r'A priori $\chi^2$-inv$(4,\ 0.025)$')
a.plot(x, inv(x, vn, sn), color=P, label=rf'Posterior $\chi^2$-inv$({vn},\ {sn:.4f})$')
a.fill_between(x[x > .05], inv(x[x > .05], vn, sn), color=P, alpha=.18, lw=0, label=rf'Fuera de control: Pr$(\sigma^2>0.05)$ = {fuera:.3f}')
a.axvline(.05, color=GRIS, lw=1)
a.set_xlabel(r'$\sigma^2$ (gramos$^2$)')
guarda(fig, 'varianza-posterior', ax)

x = np.linspace(-5, 5, 600)
fig, ax = figura(); a = ax[0]
a.plot(x, stats.norm.pdf(x), color=GRIS, ls='--', label=r'Normal: $\sigma^2$ conocida')
a.plot(x, stats.t.pdf(x, 3), color=R, label=r't con $\nu_n=3$: $\sigma^2$ incierta (ilustración)')
for c in (-1, 1):
    z = np.linspace(2.2*c, 5*c, 100)
    a.fill_between(z, stats.t.pdf(z, 3), color=R, alpha=.2, lw=0)
a.set_xlabel(r'$(\tilde y-\theta)/\sigma_n$')
guarda(fig, 't-colas', ax)

# --- Jeffreys (Ejemplo 11 frente al 6)
x = np.linspace(0.004, 0.996, 700)
fig, ax = figura(2, 6.6)
prioris = [((3, 7), A, '--', 'Informativa del Ejemplo 6'), ((1, 1), GRIS, ':', 'Uniforme'), ((.5, .5), F, '-', 'Jeffreys')]
for (al, be), c, ls, nom in prioris:
    ax[0].plot(x, stats.beta.pdf(x, al, be), color=c, ls=ls, label=f'{nom}: Be({al:g}, {be:g})')
    ax[1].plot(x, stats.beta.pdf(x, al+9, be+6), color=c, ls=ls, label=f'con {nom.lower().replace("jeffreys","Jeffreys").replace("ejemplo","Ejemplo")}: Be({al+9:g}, {be+6:g})')
ax[0].set_ylim(0, 4); ax[0].set_title('Antes de los datos', loc='left', fontsize=11); ax[1].set_title('Después de 9 éxitos en 15', loc='left', fontsize=11)
ax[1].set_xlabel(r'$\theta$')
guarda(fig, 'jeffreys', ax)

# --- mixtura (Ejemplo 12: la moneda)
comp = [(6, 14), (7, 3)]; wp = np.array([.25, .75]); s, f = 4, 6
m = np.array([np.exp(betaln(a+s, b+f) - betaln(a, b)) for a, b in comp]); ws = wp*m/(wp*m).sum()
print(f'ej12: m={m}  w*={ws}')
fig, ax = figura(2, 7)
for eje, pesos, ext, c, nom in ((ax[0], wp, (0, 0), A, 'A priori'), (ax[1], ws, (s, f), P, 'Posterior')):
    curvas = [stats.beta.pdf(x, a+ext[0], b+ext[1]) for a, b in comp]
    for (al, be), cur, wi, ls in zip(comp, curvas, pesos, ('--', ':')):
        eje.plot(x, wi*cur, color=GRIS, ls=ls, lw=1.6, label=f'{wi:.3f} × Be({al+ext[0]}, {be+ext[1]})')
    eje.plot(x, sum(wi*cur for wi, cur in zip(pesos, curvas)), color=c, label=f'{nom}: la suma')
ax[0].plot(x, stats.beta.pdf(x, s+1, f+1), color=V, ls='-.', lw=1.6, label='Verosimilitud (4 caras, 6 sellos)')
ax[0].set_title('Antes de los datos', loc='left', fontsize=11); ax[1].set_title('Después de los datos', loc='left', fontsize=11)
ax[1].set_xlabel(r'$\theta$: probabilidad de cara')
guarda(fig, 'mixtura', ax)

# ===================== capítulo 3 =====================
import re
D = 'material/03-multiparametricos/diagramas'
import os; os.makedirs(D, exist_ok=True)
cod = open('material/03-multiparametricos/codigo.R').read()
y = np.array([float(v) for v in re.search(r'y <- c\((.*?)\)', cod, re.S)[1].split(',')])
n, yb, s2 = len(y), y.mean(), y.var(ddof=1)
print(f'ej15: n={n} ybar={yb} s2={s2:.4f}')

# posterior conjunta y marginal
m = np.linspace(yb-2.5, yb+2.5, 300); v = np.linspace(12, 50, 300); M, VV = np.meshgrid(m, v)
dens = stats.norm.pdf(M, yb, np.sqrt(VV/n)) * stats.invgamma.pdf(VV, (n-1)/2, scale=(n-1)*s2/2)
fig, ax = plt.subplots(2, 1, figsize=(5.2, 6), sharex=True, gridspec_kw={'height_ratios': [2, 1]})
ax[0].contour(M, VV, dens, levels=np.array([.05, .2, .4, .6, .8, .95])*dens.max(), colors=P, linewidths=1.4)
ax[0].set_ylabel(r'$\sigma^2$'); ax[0].set_title('Posterior conjunta (curvas de nivel)', loc='left', fontsize=11)
ax[1].plot(m, stats.t.pdf(m, n-1, yb, np.sqrt(s2/n)), color=P); ax[1].set_yticks([]); ax[1].set_ylim(bottom=0)
ax[1].set_title(r'Marginal de $\mu$: se integró $\sigma^2$', loc='left', fontsize=11); ax[1].set_xlabel(r'$\mu$')
fig.tight_layout(h_pad=1.4); fig.savefig(f'{D}/conjunta.svg', metadata={'Date': None}); plt.close(fig)

x = np.linspace(yb-17, yb+17, 600)
fig, ax = figura(); a = ax[0]
a.plot(x, stats.t.pdf(x, n-1, yb, np.sqrt(s2/n)), color=P, label=r'Marginal de $\mu$: escala $s^2/n$')
a.plot(x, stats.t.pdf(x, n-1, yb, np.sqrt(s2*(1+1/n))), color=R, label=r'Predictiva de $\tilde y$: escala $(1+1/n)\,s^2$')
a.set_xlabel('desviación respecto de 24 800 ns')
guarda(fig, 'predictiva', ax)

# Ejemplo 16
n16, yb16, s216, mu0, k0, v0, s0 = 20, 11.5, 0.3567**2, 12, 2, 3, 4
kn, vn = k0+n16, v0+n16; mun = (k0*mu0+n16*yb16)/kn
sn = (v0*s0+(n16-1)*s216+k0*n16/kn*(yb16-mu0)**2)/vn
x = np.linspace(9, 15, 700)
fig, ax = figura(); a = ax[0]
a.plot(x, stats.t.pdf(x, v0, mu0, np.sqrt(s0/k0)), color=A, ls='--', label=r'A priori: $t_3(12,\ 4/2)$')
a.plot(x, stats.t.pdf(x, vn, mun, np.sqrt(sn/kn)), color=P, label=rf'Posterior: $t_{{{vn}}}({mun:.2f},\ {sn/kn:.4f})$')
a.axvline(12, color=GRIS, lw=1)
a.set_xlabel(r'$\mu$: rendimiento medio (%)')
guarda(fig, 'rendimiento', ax)

# Ejemplo 17: intención de voto
al = np.array([662, 583, 331]); a0 = al.sum()
x = np.linspace(.17, .46, 700)
fig, ax = figura(2, 6.4)
for k, (nom, c, ls) in enumerate((('A', F, '-'), ('B', A, '--'), ('blanco o nulo', GRIS, ':'))):
    ax[0].plot(x, stats.beta.pdf(x, al[k], a0-al[k]), color=c, ls=ls, label=rf'$\theta_{k+1}$ ({nom}): Be({al[k]}, {a0-al[k]})')
ax[0].set_title('Cada proporción por separado', loc='left', fontsize=11)
th = np.random.default_rng(300).dirichlet(al, 200000); dif = th[:, 0]-th[:, 1]
ax[1].hist(dif, bins=80, density=True, color=P, alpha=.55, label=rf'$\theta_1-\theta_2$ simulada: Pr(>0) = {np.mean(dif>0):.3f}')
ax[1].axvline(0, color=GRIS, lw=1)
ax[1].xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(6))
ax[1].set_title('La ventaja de A sobre B', loc='left', fontsize=11)
guarda(fig, 'voto', ax)

# curvatura de log f respecto de mu: informacion J = 1/phi
x = np.linspace(-4, 4, 400)
fig, ax = figura(); a = ax[0]
for phi, c, ls in ((1, F, '-'), (9, A, '--')):
    a.plot(x, -x**2/(2*phi), color=c, ls=ls, label=rf'$\sigma^2={phi}$: $J=1/{phi}$')
a.set_xlabel(r'$\mu - y$'); a.set_yticks([])
a.set_title(r'$\log f(y\mid\mu)$, sin la constante', loc='left', fontsize=11)
a.legend(loc='upper center', bbox_to_anchor=(0.5, -0.3), fontsize=10.5)
fig.tight_layout()
fig.savefig(f'{D}/curvatura.svg', metadata={'Date': None})
plt.close(fig)

# ===================== capítulo 4 =====================
D = 'material/04-inferencia/diagramas'
os.makedirs(D, exist_ok=True)
# Ejemplo 20 (incendios): priori G(2,1), posterior G(6,11)
post, priori = stats.gamma(6, scale=1/11), stats.gamma(2, scale=1)
x = np.linspace(0, 1.6, 600)

# estimadores según la pérdida
fig, ax = figura(); a = ax[0]
a.plot(x, post.pdf(x), color=P, label=r'posterior $G(6,11)$')
for v, ls, nom in ((5/11, ':', 'moda (0-1)'), (post.median(), '--', 'mediana (valor absoluto)'), (6/11, '-', 'media (cuadrática)')):
    a.vlines(v, 0, post.pdf(v), color=GRIS, ls=ls, lw=1.6, label=f'{nom}: {v:.4f}')
a.set_xlabel(r'$\theta$: incendios por semana (media)')
guarda(fig, 'estimadores', ax)

# central frente a máxima densidad, 98 %
fig, ax = figura(2, 5.2)
for a, (lo, hi), tit in zip(ax, ((post.ppf(.01), post.ppf(.99)), (0.1262341, 1.1174434)), ('Central: 1 % en cada cola', 'Máxima densidad (HPD): más corto')):
    a.plot(x, post.pdf(x), color=P)
    s = (x >= lo) & (x <= hi)
    a.fill_between(x[s], post.pdf(x[s]), color=P, alpha=.18, label=f'({lo:.3f}, {hi:.3f}), ancho {hi-lo:.3f}')
    a.set_title(tit, loc='left', fontsize=11)
ax[0].set_ylim(bottom=0); ax[1].set_xlabel(r'$\theta$')
guarda(fig, 'intervalos', ax)

# hipótesis theta < 1: antes y después
x = np.linspace(0, 4, 800)
fig, ax = figura(2, 5.2)
for a, d, c, tit, et in zip(ax, (priori, post), (A, P), ('Antes: priori $G(2,1)$', 'Después: posterior $G(6,11)$'), (r'$\pi_1$', r'$\alpha_1$')):
    a.plot(x, d.pdf(x), color=c)
    s = x < 1
    a.fill_between(x[s], d.pdf(x[s]), color=c, alpha=.22, label=et + rf'$=\Pr(\theta<1)={d.cdf(1):.3f}$')
    a.axvline(1, color=GRIS, lw=1, ls='--')
    a.set_title(tit, loc='left', fontsize=11)
ax[1].set_xlabel(r'$\theta$')
guarda(fig, 'hipotesis', ax)

# las tres pérdidas, en función del error
e = np.linspace(-2, 2, 801)
fig, ax = figura(); a = ax[0]
a.plot(e, e**2, color=F, label=r'cuadrática $(\theta-a)^2$')
a.plot(e, np.abs(e), color=A, ls='--', label=r'valor absoluto $|\theta-a|$')
a.plot(e, (np.abs(e) > .15).astype(float), color=R, ls=':', label=r'0-1: cero solo si $|\theta-a|\leq\epsilon$')
a.set_xlabel(r'error $\theta-a$')
guarda(fig, 'perdidas', ax)

# ρ(a) para el Ejemplo 20: cada estimador es el mínimo de su curva
a = np.linspace(0.1, 1.0, 901); t = np.linspace(1e-6, 4, 20001); ft = post.pdf(t); dt = t[1] - t[0]
eps = 0.05
curvas = ((r'Cuadrática: mínimo en la media', ((t - a[:, None])**2*ft).sum(1)*dt, 6/11, F),
          (r'Valor absoluto: mínimo en la mediana', (np.abs(t - a[:, None])*ft).sum(1)*dt, post.median(), A),
          (rf'0-1 con $\epsilon={eps}$: mínimo (casi) en la moda', 1 - (post.cdf(a + eps) - post.cdf(a - eps)), 5/11, R))
fig, ax = plt.subplots(3, 1, figsize=(5.2, 6.4), sharex=True)
for eje, (tit, rho, est, col) in zip(ax, curvas):
    i = rho.argmin()
    eje.plot(a, rho, color=col); eje.plot(a[i], rho[i], 'o', color=col, ms=7)
    eje.axvline(est, color=GRIS, lw=1, ls='--'); eje.set_yticks([])
    eje.annotate(f'{est:.4f}', (est, rho[i]), xytext=(8, 14), textcoords='offset points', fontsize=10.5)
    eje.set_title(tit, loc='left', fontsize=11); eje.set_ylabel(r'$\rho(a)$')
    print('rho', tit[:12], round(a[i], 4), round(est, 4))
ax[-1].set_xlabel(r'$a$: el valor que se propone como estimador')
fig.tight_layout(h_pad=1.2); fig.savefig(f'{D}/rho.svg', metadata={'Date': None}); plt.close(fig)

# mapa del capítulo (SVG escrito a mano: angosto para que se lea en el celular)
def mapa():
    W, s = 440, []
    def caja(x, y, w, h, fill, stroke, dash=''):
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.6"{dash}/>')
    def txt(x, y, t, size=14, col='#1f2330', bold=False, anc='middle'):
        s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anc}"{" font-weight=\'700\'" if bold else ""}>{t}</text>')
    def linea(d, col=GRIS, flecha=True, dash=''):
        s.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.8"{dash}{" marker-end=\'url(#f)\'" if flecha else ""}/>')
    caja(30, 6, 350, 36, '#f4f4f1', '#c9cbd2'); txt(205, 29, 'fundamental → verosimilitud × a priori', 14)
    linea('M205 42 V60')
    caja(30, 62, 350, 50, '#eaf5ee', P); txt(205, 83, 'Posterior  f(θ ∣ y)', 16, P, True); txt(205, 102, 'todo lo que se sabe de θ después de ver y', 12.5)
    linea('M205 112 V152'); txt(214, 137, '+ pérdida L(θ, a)', 13, A, True, 'start')
    caja(30, 154, 350, 58, '#2b3040', '#2b3040'); txt(205, 177, 'Elegir la a que minimiza', 13, '#fff')
    txt(205, 199, 'ρ(a, y) = ∫ L(θ, a) f(θ ∣ y) dθ', 16, '#fff', True)
    linea('M30 183 H12 V552', flecha=False); txt(205, 234, '¿qué es a?  Según eso, cambia el nombre', 13, GRIS, True)
    for y in (290, 420, 552): linea(f'M12 {y} H28')
    # a: acción
    caja(30, 248, 390, 86, '#f5eefb', R); txt(225, 270, 'a = una acción  →  DECISIÓN', 14.5, R, True)
    txt(225, 293, 'regla d(y): la mejor acción para cada y', 13.5); txt(225, 318, 'riesgo de Bayes  RB = Σ ρ(d(y), y) f(y)', 13.5)
    # a: número
    caja(30, 346, 390, 150, '#eef2fd', F); txt(225, 368, 'a = un número  →  ESTIMACIÓN PUNTUAL', 14.5, F, True)
    for k, (p1, p2) in enumerate((('cuadrática', 'media'), ('valor absoluto', 'mediana'), ('0-1', 'moda'))):
        x = 40 + k*125
        caja(x, 380, 118, 56, '#fff', '#b9c6ee'); txt(x + 59, 401, p1, 12.5, GRIS); txt(x + 59, 424, p2, 15.5, F, True)
    txt(225, 462, 'otra pérdida: se deriva ρ e iguala a 0', 13); txt(225, 483, 'lineal → cuantil ;  ponderada → E[θw] / E[w]', 13)
    # a: hipótesis
    caja(30, 508, 390, 90, '#fdf1ea', A); txt(225, 530, 'a = aceptar H₀ o H₁  →  HIPÓTESIS', 14.5, A, True)
    txt(225, 554, 'con pérdida 0-1 gana la de mayor α', 13.5); txt(225, 579, 'B = odds posterior / odds a priori', 13.5)
    # sin decidir: intervalos
    linea('M380 87 H432 V642 H422', P, dash=' stroke-dasharray="6 5"')
    caja(30, 614, 390, 56, '#eaf5ee', P, ' stroke-dasharray="6 5"')
    txt(225, 637, 'Sin elegir a: describir la posterior', 13.5, P, True); txt(225, 658, 'INTERVALOS: central o de máxima densidad (HPD)', 13)
    cab = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="678" viewBox="0 0 {W} 678" font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
           f'<defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{GRIS}"/></marker></defs>')
    open(f'{D}/mapa.svg', 'w').write(cab + ''.join(s) + '</svg>')
mapa()

# ===================== capítulo 5 =====================
import subprocess, json
D = 'material/05-regresion/diagramas'
_R = r'''suppressMessages(library(LearnBayes)); setwd("material/05-regresion")
A <- read.table("AlfaroSolano.txt", header=TRUE); m <- lm(Precio ~ Area + Distancia + Antiguedad, x=TRUE, y=TRUE, data=A)
RNGkind(sample.kind="Rejection"); set.seed(500); th <- blinreg(m$y, m$x, 5000)
X <- rbind(c(1,200,8,0),c(1,150,8,0),c(1,200,10,1),c(1,150,10,1))
mu <- blinregexpected(X, th); set.seed(600); p <- blinregpred(X, th)
set.seed(700); q <- apply(blinregpred(m$x, th), 2, quantile, c(.05,.95))
B <- read.table("PasoBebe.txt", header=TRUE); m2 <- lm(Peso ~ Tiempo + Genero, x=TRUE, y=TRUE, data=B)
set.seed(5971); th2 <- blinreg(m2$y, m2$x, 5000); po <- bayesresiduals(m2, th2, k=1.5)
j <- function(v) paste0("[", paste(v, collapse=","), "]")
cat(sprintf('{"mu":%s,"pred":%s,"lo":%s,"hi":%s,"y":%s,"t":%s,"g":%s,"po":%s}', j(mu[,1]), j(p[,1]), j(q[1,]), j(q[2,]), j(m$y), j(B$Tiempo), j(B$Genero), j(po)))'''
d = json.loads(subprocess.run(['Rscript', '-'], input=_R, capture_output=True, text=True, check=True).stdout)

fig, ax = figura(); a = ax[0]
caja = np.linspace(min(d['pred']), max(d['pred']), 80)
a.hist(d['pred'], bins=caja, density=True, color=R, alpha=.35, label='un departamento (blinregpred)')
a.hist(d['mu'], bins=caja, density=True, color=P, alpha=.75, label='el promedio (blinregexpected)')
a.set_xlabel('precio, combinación A (miles de dólares)')
guarda(fig, 'media-prediccion', ax)

i = np.arange(1, 22)
fig, ax = plt.subplots(figsize=(5.2, 3.6))
ax.vlines(i, d['lo'], d['hi'], color=R, lw=3, alpha=.45, label='predictiva: del percentil 5 al 95')
ax.plot(i, d['y'], 'o', color=F, ms=5, label='precio observado')
ax.set_xlabel('observación'); ax.set_ylabel('precio'); ax.set_xticks([1, 5, 10, 15, 21])
ax.legend(loc='upper left', fontsize=10)
fig.tight_layout(); fig.savefig(f'{D}/intervalos-ej21.svg', metadata={'Date': None}); plt.close(fig)

t, g, po = map(np.array, (d['t'], d['g'], d['po']))
fig, ax = plt.subplots(figsize=(5.2, 3.6))
ax.plot(t[g == 0], po[g == 0], 'o', color=F, label='niños'); ax.plot(t[g == 1], po[g == 1], '^', color=A, label='niñas')
ax.axhline(2*stats.norm.cdf(-1.5), color=GRIS, ls='--', lw=1.2, label='a priori: 0.134')
for k in np.argsort(po)[::-1][:4]:
    ax.annotate(str(k + 1), (t[k], po[k]), xytext=(6, 2), textcoords='offset points', fontsize=10)
ax.set_xlabel('semanas de gestación'); ax.set_ylabel(r'$p_i$ con $k=1.5$'); ax.set_ylim(-.03, .75)
ax.legend(loc='upper center', fontsize=10)
fig.tight_layout(); fig.savefig(f'{D}/outliers-bebe.svg', metadata={'Date': None}); plt.close(fig)

def mapa5():
    W, s = 440, []
    def caja(x, y, w, h, fill, stroke):
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
    def txt(x, y, t, size=14, col='#1f2330', bold=False):
        s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="middle"{" font-weight=\'700\'" if bold else ""}>{t}</text>')
    def linea(d, flecha=True):
        s.append(f'<path d="{d}" fill="none" stroke="{GRIS}" stroke-width="1.8"{" marker-end=\'url(#f)\'" if flecha else ""}/>')
    caja(30, 6, 380, 52, '#eef2fd', F); txt(220, 27, 'Modelo   y = xβ + ε,  ε ~ N(0, σ²)', 15, F, True); txt(220, 47, 'mínimos cuadrados: lm()', 13)
    linea('M220 58 V76')
    caja(30, 78, 380, 32, '#fdf1ea', A); txt(220, 99, '× a priori  f(β, σ²) ∝ 1/σ²', 14, A, True)
    linea('M220 110 V128')
    caja(30, 130, 380, 82, '#eaf5ee', P); txt(220, 151, 'Posterior  f(β, σ² ∣ y)', 16, P, True)
    txt(220, 175, 'σ² ∣ y ~ χ²-inv(n − k − 1, s²)', 14); txt(220, 198, 'β ∣ σ², y ~ N(β̂, σ² Vβ)', 14)
    linea('M220 212 V232')
    caja(70, 234, 300, 48, '#2b3040', '#2b3040'); txt(220, 254, 'SIMULAR una sola vez: blinreg()', 14.5, '#fff', True); txt(220, 273, 'miles de valores de β y σ', 12.5, '#fff')
    linea('M70 258 H14 V570', flecha=False)
    for y, col, fill, t1, t2, t3 in ((300, F, '#eef2fd', 'Modelo estimado', 'mediana de cada β', 'apply(theta$beta, 2, median)'),
                                     (390, P, '#eaf5ee', 'Valor promedio para unas x', 'xβ', 'blinregexpected()'),
                                     (480, R, '#f5eefb', 'Una observación nueva', 'xβ + ε  (predictiva)', 'blinregpred()')):
        linea(f'M14 {y+38} H28')
        caja(30, y, 380, 76, fill, col); txt(220, y+22, t1, 14.5, col, True); txt(220, y+44, t2, 13.5); txt(220, y+65, t3, 13, GRIS)
    linea('M14 570 V612 H28')
    caja(30, 572, 380, 80, '#fdf1ea', A); txt(220, 594, 'Validar el modelo', 14.5, A, True)
    txt(220, 617, '¿y cae entre los percentiles 5 y 95? blinregpred()', 13); txt(220, 640, '¿Pr(|ε| > kσ)? bayesresiduals()', 13)
    cab = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="660" viewBox="0 0 {W} 660" font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
           f'<defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{GRIS}"/></marker></defs>')
    open(f'{D}/mapa.svg', 'w').write(cab + ''.join(s) + '</svg>')
mapa5()

# ===================== capítulo 6 =====================
D = 'material/06-computacionales/diagramas'
x = np.linspace(1e-4, 2.6, 600)
fpost = 114.5456*x**3*np.exp(-5*x - x**2/8)
gx = stats.gamma.pdf(x, 2, scale=.5)
fig, ax = plt.subplots(figsize=(5.2, 3.6))
ax.fill_between(x, fpost, color=P, alpha=.3); ax.plot(x, fpost, color=P, label=r'posterior $f(\theta\mid y)$')
ax.plot(x, 2*gx, color=F, label=r'$2\,g(\theta)$: cubre')
ax.plot(x, gx, color=A, ls='--', label=r'$1\,g(\theta)$: no cubre')
ax.set_yticks([]); ax.set_ylim(bottom=0); ax.set_xlabel(r'$\theta$'); ax.legend(fontsize=10.5)
fig.tight_layout(); fig.savefig(f'{D}/rechazo.svg', metadata={'Date': None}); plt.close(fig)

def mapa6():
    W, s = 440, []
    def caja(x, y, w, h, fill, stroke):
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
    def txt(x, y, t, size=14, col='#1f2330', bold=False):
        s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="middle"{" font-weight=\'700\'" if bold else ""}>{t}</text>')
    def linea(d):
        s.append(f'<path d="{d}" fill="none" stroke="{GRIS}" stroke-width="1.8" marker-end="url(#f)"/>')
    caja(30, 6, 380, 56, '#eaf5ee', P); txt(220, 28, 'f(θ ∣ y) = k · f(y ∣ θ) · f(θ)', 17, P, True); txt(220, 49, 'priori no conjugada: falta la constante k', 13)
    linea('M220 62 V84')
    caja(60, 86, 320, 36, '#2b3040', '#2b3040'); txt(220, 109, '¿Qué tipo de parámetro es?', 14.5, '#fff', True)
    linea('M120 122 V142'); linea('M320 122 V142')
    caja(20, 144, 195, 80, '#fdf1ea', A); txt(117, 166, 'Entero (N)', 15, A, True); txt(117, 188, 'sumas con for', 13.5); txt(117, 210, 'k = 1 / Σ', 13.5)
    caja(225, 144, 195, 80, '#eef2fd', F); txt(322, 166, 'Continuo (θ)', 15, F, True); txt(322, 188, 'integrate()', 13.5); txt(322, 210, 'k = 1 / ∫', 13.5)
    linea('M220 226 V254')
    caja(30, 256, 380, 56, '#f4f4f1', '#c9cbd2'); txt(220, 278, 'Resumir: media, mediana, moda, intervalos', 14, '#1f2330', True); txt(220, 299, 'uniroot() · optimize() · hpd()', 13, GRIS)
    linea('M220 312 V340')
    caja(60, 342, 320, 36, '#2b3040', '#2b3040'); txt(220, 365, 'O por simulación: ¿sé simular f(θ ∣ y)?', 14, '#fff', True)
    linea('M120 378 V398'); linea('M320 378 V398')
    caja(20, 400, 195, 98, '#f5eefb', R); txt(117, 422, 'Sí', 15, R, True); txt(117, 444, 'MONTE CARLO', 14, R, True); txt(117, 466, 'rbeta, rgamma…', 13); txt(117, 486, 'promediar h(θ)', 13)
    caja(225, 400, 195, 98, '#f5eefb', R); txt(322, 422, 'No', 15, R, True); txt(322, 444, 'RECHAZO', 14, R, True); txt(322, 466, 'simular g, aceptar', 13); txt(322, 486, 'si u &lt; R', 13)
    cab = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="506" viewBox="0 0 {W} 506" font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
           f'<defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{GRIS}"/></marker></defs>')
    open(f'{D}/mapa.svg', 'w').write(cab + ''.join(s) + '</svg>')
mapa6()

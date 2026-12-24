# Series de tiempo con enfoque bayesiano

En una serie de tiempo, el orden importa: lo de hoy se parece a lo de ayer. Eso rompe la idea de datos independientes que usa casi todo el curso. Aquí hay cuatro casos en R, cada uno con su **priori**, su **posterior** y su **predictiva**.

<picture>
<source media="(max-width: 600px)" srcset="../../assets/series-celular.svg">
<img src="../../assets/series.svg" width="100%" alt="Cuatro situaciones con series de tiempo, con el objetivo y el método bayesiano para cada una">
</picture>

| Caso | Qué aprendes | Del curso usa | Para estudiarlo |
|---|---|---|---|
| [1. Pronosticar](#1-pronosticar-con-tendencia-y-estacionalidad) | tendencia y meses con una regresión, y cuándo falla | cap. 5 | tema 10.4 del [mapa](README.md) · [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=515), 21.2, p. 505 |
| [2. Seguir un nivel](#2-seguir-un-nivel-que-cambia) | filtro de Kalman | caps. 2 y 3 | temas 10.2 y 10.3 · [Migon](https://books.google.com/books?id=PRwbBAAAQBAJ&pg=PA302), 8.5, p. 302 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=528), 24.4, p. 504 |
| [3. Encontrar un cambio](#3-cuándo-cambió-la-serie) | la probabilidad de cada fecha de cambio | cap. 4 | tema 10.8 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=545), cap. 25, p. 521 |
| [4. Elegir el pronóstico](#4-qué-modelo-pronostica-mejor) | *backtesting* con la predictiva | caps. 4 y 5 | temas 10.1 y 10.6 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=523), 24.2, p. 499 |

**Los datos son reales y públicos:** vienen con R, así que puedes copiar y ejecutar. Los casos 1 y 4 usan `AirPassengers`, los pasajeros de avión de cada mes entre 1949 y 1960. Los casos 2 y 3 usan `Nile`, el caudal anual del Nilo en Asuán entre 1871 y 1970. No hace falta MCMC: todo sale con fórmulas o simulación directa.

## 1. Pronosticar con tendencia y estacionalidad

Tienes diez años de pasajeros por mes. ¿Cuántos habrá en los dos años siguientes?

**Modelo:** una regresión sobre el logaritmo, con una pendiente para el crecimiento y un nivel para cada mes.

**Priori:** normal-gamma inversa. El crecimiento se centra en 0,1 (cerca de 10 % al año); el nivel de cada mes, en 5 (unos 148 mil pasajeros), con mucha holgura; y la varianza tiene media 0,01, es decir, errores de cerca de 10 %.

```r
# regresión con priori normal-gamma inversa: posterior y t de la predictiva
predictiva <- function(X, y, x1, m0, V0, a0 = 2, b0 = 0.01) {
  P0 <- solve(V0); Vn <- solve(P0 + t(X) %*% X); mn <- Vn %*% (P0 %*% m0 + t(X) %*% y)
  an <- a0 + length(y) / 2
  bn <- b0 + drop(sum(y^2) + t(m0) %*% P0 %*% m0 - t(mn) %*% solve(Vn) %*% mn) / 2
  list(centro = drop(x1 %*% mn), escala = sqrt(bn / an * (1 + rowSums((x1 %*% Vn) * x1))),
       gl = 2 * an, coef = drop(mn), ee = sqrt(bn / an * diag(Vn)))
}
y <- log(as.numeric(AirPassengers)); n <- length(y)
X <- cbind((1:n - 1) / 12, diag(12)[rep(1:12, length.out = n), ])   # años y mes
m0 <- c(0.1, rep(5, 12)); V0 <- diag(c(1, rep(100, 12)))
fit <- 1:120; fut <- 121:144                    # aprende con 10 años, predice 2
p <- predictiva(X[fit, ], y[fit], X[fut, ], m0, V0)
# posterior del crecimiento anual, en %
round(100 * (exp(p$coef[1] + c(-1, 0, 1) * qt(0.975, p$gl) * p$ee[1]) - 1), 1)
#> [1] 13.2 13.6 14.0
# error medio del pronóstico, en %
round(100 * mean(abs(exp(p$centro) / exp(y[fut]) - 1)), 1)
#> [1] 9.9
# ¿cuántas veces acierta el intervalo predictivo de 80 %?
round(mean(abs(y[fut] - p$centro) / p$escala < qt(0.90, p$gl)), 2)
#> [1] 0.29
# ¿cuántos meses quedaron por debajo del pronóstico?
sum(y[fut] < p$centro)
#> [1] 24
# ¿se parecen los errores de un mes a los del mes anterior?
r <- y[fit] - X[fit, ] %*% p$coef
round(cor(r[-1], r[-120]), 2)
#> [1] 0.76
```

<details>
<summary>🐍 Lo mismo en Python</summary>

```python
import numpy as np
from scipy import stats
# regresión con priori normal-gamma inversa: posterior y t de la predictiva
def predictiva(X, y, x1, m0, V0, a0=2, b0=0.01):
    P0 = np.linalg.inv(V0); Pn = P0 + X.T @ X; Vn = np.linalg.inv(Pn); mn = Vn @ (P0 @ m0 + X.T @ y)
    an = a0 + len(y)/2
    bn = b0 + (y @ y + m0 @ P0 @ m0 - mn @ Pn @ mn)/2
    pred = stats.t(2*an, x1 @ mn, np.sqrt(bn/an*(1 + (x1 @ Vn*x1).sum(axis=1))))
    return pred, stats.t(2*an, mn, np.sqrt(bn/an*np.diag(Vn)))      # la predictiva y los coeficientes
# AirPassengers: miles de pasajeros por mes, de 1949 a 1960 (una fila por año)
y = np.log([112, 118, 132, 129, 121, 135, 148, 148, 136, 119, 104, 118,
            115, 126, 141, 135, 125, 149, 170, 170, 158, 133, 114, 140,
            145, 150, 178, 163, 172, 178, 199, 199, 184, 162, 146, 166,
            171, 180, 193, 181, 183, 218, 230, 242, 209, 191, 172, 194,
            196, 196, 236, 235, 229, 243, 264, 272, 237, 211, 180, 201,
            204, 188, 235, 227, 234, 264, 302, 293, 259, 229, 203, 229,
            242, 233, 267, 269, 270, 315, 364, 347, 312, 274, 237, 278,
            284, 277, 317, 313, 318, 374, 413, 405, 355, 306, 271, 306,
            315, 301, 356, 348, 355, 422, 465, 467, 404, 347, 305, 336,
            340, 318, 362, 348, 363, 435, 491, 505, 404, 359, 310, 337,
            360, 342, 406, 396, 420, 472, 548, 559, 463, 407, 362, 405,
            417, 391, 419, 461, 472, 535, 622, 606, 508, 461, 390, 432])
n = len(y)
X = np.column_stack([np.arange(n)/12, np.eye(12)[np.arange(n) % 12]])   # años y mes
m0 = np.array([0.1] + [5]*12); V0 = np.diag([1] + [100]*12)
fit, fut = slice(0, 120), slice(120, 144)          # aprende con 10 años, predice 2
p, coef = predictiva(X[fit], y[fit], X[fut], m0, V0)
print((100*(np.exp([coef.ppf(c)[0] for c in (0.025, 0.5, 0.975)]) - 1)).round(1))   # crecimiento anual, en %
print((100*abs(np.exp(p.mean() - y[fut]) - 1).mean()).round(1))             # error medio del pronóstico, en %
print(((p.cdf(y[fut]) > 0.1) & (p.cdf(y[fut]) < 0.9)).mean().round(2))      # aciertos del intervalo de 80 %
print((y[fut] < p.mean()).sum())                                            # meses por debajo del pronóstico
r = y[fit] - X[fit] @ coef.mean()
print(np.corrcoef(r[1:], r[:-1])[0, 1].round(2))                            # ¿se parecen los errores de un mes al anterior?
#> [13.2 13.6 14. ]
#> 9.9
#> 0.29
#> 24
#> 0.76
```

</details>

**El pronóstico falla, y el modelo no lo avisa:**

- El intervalo de 80 % acierta solo 29 % de las veces, y los 24 meses quedaron por debajo de lo previsto.
- La posterior del crecimiento va de 13,2 % a 14,0 %: muy segura, pero de una tendencia que ya se estaba frenando.
- **La causa está en los errores:** la correlación entre un mes y el anterior es 0,76. El modelo cree tener 120 datos independientes, y no los tiene.

La posterior solo es buena **si el modelo lo es**. Hay dos arreglos: dejar que el nivel cambie (caso 2) o usar el mes anterior (caso 4).

## 2. Seguir un nivel que cambia

Cada año mides el caudal del Nilo. La medida varía, y el nivel real también puede moverse. ¿Cuál es el nivel hoy, y qué esperas el próximo año?

**Modelo de nivel local:** $y_t = \mu_t + e_t$, con $e_t \sim N(0, \sigma^2)$, y el nivel camina: $\mu_t = \mu_{t-1} + w_t$, con $w_t \sim N(0, q\,\sigma^2)$. Si $q = 0$, el nivel es fijo, como en el capítulo 2.

**Prioris:** $\mu_0 \sim N(1000, \sigma^2)$; $\sigma^2$ gamma inversa con media 20 000 (una variación típica de 141), y seis valores de $q$ igual de probables.

**La posterior de un año es la priori del siguiente.** Eso es el filtro de Kalman: la normal con normal del capítulo 2, repetida cada año.

```r
kalman <- function(y, q, m = 1000, C = 1, a = 2, b = 20000) {
  nivel <- K <- numeric(length(y)); lp <- 0
  for (i in seq_along(y)) {
    R <- C + q                              # priori de hoy: posterior de ayer + movimiento
    Q <- R + 1; esc <- sqrt(b / a * Q)      # predictiva de hoy: una t
    e <- y[i] - m
    lp <- lp + dt(e / esc, 2 * a, log = TRUE) - log(esc)
    K[i] <- R / Q                           # cuánto le creo al dato nuevo
    m <- m + K[i] * e; C <- K[i]; a <- a + 1 / 2; b <- b + e^2 / Q / 2
    nivel[i] <- m
  }
  list(nivel = nivel, K = K, lp = lp, m = m, C = C, a = a, b = b)
}
rio <- as.numeric(Nile)
q <- c(0, 0.01, 0.03, 0.1, 0.3, 1)
ks <- lapply(q, function(v) kalman(rio, v))
lp <- sapply(ks, `[[`, "lp")
post <- exp(lp - max(lp)); post <- post / sum(post)
# posterior de q: ¿cuánto se mueve el nivel?
round(setNames(post, q), 3)
#>     0  0.01  0.03   0.1   0.3     1
#> 0.000 0.030 0.233 0.475 0.248 0.014
# con q = 0.1: nivel estimado en 1898 y en 1905, y peso del dato nuevo
round(c(ks[[4]]$nivel[c(28, 35)], ks[[4]]$K[100]), 2)
#> [1] 1133.10  832.37    0.27
# nivel en 1970 y caudal de 1971, promediando sobre q
set.seed(1); S <- 100000
k <- ks[sample(6, S, TRUE, post)]; g <- function(v) sapply(k, `[[`, v)
s <- sqrt(g("b") / rgamma(S, g("a")))
nivel <- rnorm(S, g("m"), s * sqrt(g("C")))
mov <- rnorm(S, 0, s * sqrt(q[match(g("lp"), lp)]))
round(quantile(nivel, c(0.025, 0.5, 0.975)))
#>  2.5%   50% 97.5%
#>   656   801   925
round(quantile(nivel + mov + rnorm(S, 0, s), c(0.025, 0.5, 0.975)))
#>  2.5%   50% 97.5%
#>   509   799  1088
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
def kalman(y, q, m=1000, C=1, a=2, b=20000):
    nivel, K, lp = [], [], 0
    for dato in y:
        R = C + q                                  # priori de hoy: posterior de ayer + movimiento
        Q = R + 1; e = dato - m                    # predictiva de hoy: una t
        lp += stats.t.logpdf(dato, 2*a, m, np.sqrt(b/a*Q))
        k = R/Q                                    # cuánto le creo al dato nuevo
        m += k*e; C = k; a += 1/2; b += e**2/Q/2
        nivel.append(m); K.append(k)
    return dict(nivel=nivel, K=K, lp=lp, m=m, C=C, a=a, b=b)
# Nile: caudal anual del Nilo, de 1871 a 1970
rio = np.array([1120, 1160, 963, 1210, 1160, 1160, 813, 1230, 1370, 1140, 995, 935, 1110, 994, 1020, 960, 1180, 799, 958, 1140,
                1100, 1210, 1150, 1250, 1260, 1220, 1030, 1100, 774, 840, 874, 694, 940, 833, 701, 916, 692, 1020, 1050, 969,
                831, 726, 456, 824, 702, 1120, 1100, 832, 764, 821, 768, 845, 864, 862, 698, 845, 744, 796, 1040, 759,
                781, 865, 845, 944, 984, 897, 822, 1010, 771, 676, 649, 846, 812, 742, 801, 1040, 860, 874, 848, 890,
                744, 749, 838, 1050, 918, 986, 797, 923, 975, 815, 1020, 906, 901, 1170, 912, 746, 919, 718, 714, 740])
q = np.array([0, 0.01, 0.03, 0.1, 0.3, 1])
ks = [kalman(rio, v) for v in q]
lp = np.array([k['lp'] for k in ks])
post = np.exp(lp - lp.max()); post /= post.sum()
print(dict(zip(q.tolist(), post.round(3).tolist())))      # posterior de q: ¿cuánto se mueve el nivel?
print(round(ks[3]['nivel'][27], 2), round(ks[3]['nivel'][34], 2), round(ks[3]['K'][99], 2))   # con q = 0.1: 1898, 1905 y peso del dato nuevo
# nivel en 1970 y caudal de 1971, promediando sobre q
rng = np.random.default_rng(1); S = 100000
i = rng.choice(6, S, p=post); g = lambda v: np.array([k[v] for k in ks])[i]
s = np.sqrt(g('b')/rng.gamma(g('a')))
nivel = rng.normal(g('m'), s*np.sqrt(g('C')))
c = [0.025, 0.5, 0.975]
print(np.quantile(nivel, c).round())
print(np.quantile(nivel + rng.normal(0, s*np.sqrt(q[i])) + rng.normal(0, s), c).round())
#> {0.0: 0.0, 0.01: 0.03, 0.03: 0.233, 0.1: 0.475, 0.3: 0.248, 1.0: 0.014}
#> 1133.1 832.37 0.27
#> [654. 801. 926.]
#> [ 509.  799. 1089.]
```

</details>

- **El nivel sí se mueve:** la probabilidad de $q = 0$ es casi cero.
- **Cada dato nuevo pesa 27 %** (con $q = 0.1$). El otro 73 % es lo que ya sabías.
- **La duda sobre el próximo año es mayor que la del nivel,** porque suma el movimiento y la variación de cada medida.

El nivel estimado baja de 1133 en 1898 a 832 en 1905. ¿Bajó de a pocos o de golpe? Es el caso siguiente.

## 3. ¿Cuándo cambió la serie?

Con los mismos datos del Nilo: ¿hubo un cambio de golpe? ¿En qué año?

**Prioris:** 50 % de que no haya cambio. Si lo hay, cualquiera de las 99 fechas es igual de probable. Cada tramo tiene su media, $\mu_j \sim N(1000, \sigma^2)$, con la misma varianza y la misma priori del caso 2.

```r
# posterior normal-gamma inversa con una media por tramo, y su verosimilitud marginal
tramos <- function(gs, m0 = 1000, a0 = 2, b0 = 20000) {
  n <- lengths(gs); m <- sapply(gs, mean); N <- sum(n)
  b <- b0 + sum(sapply(gs, function(g) sum((g - mean(g))^2))) / 2 + sum(n * (m - m0)^2 / (1 + n)) / 2
  list(m = (m0 + n * m) / (1 + n), v = 1 / (1 + n), a = a0 + N / 2, b = b,
       lm = a0 * log(b0) - (a0 + N / 2) * log(b) + lgamma(a0 + N / 2) - lgamma(a0) -
            N / 2 * log(2 * pi) - sum(log(1 + n)) / 2)
}
sin <- tramos(list(rio))
con <- lapply(1:99, function(k) tramos(list(rio[1:k], rio[-(1:k)])))
lm <- sapply(con, `[[`, "lm")
marg <- log(mean(exp(lm - max(lm)))) + max(lm)    # promedia sobre la fecha
# factor de Bayes en logaritmo: cambio contra sin cambio
round(marg - sin$lm, 1)
#> [1] 22.6
# posterior del último año antes del cambio
pk <- exp(lm - max(lm)); pk <- setNames(pk / sum(pk), 1871:1969)
round(sort(pk, decreasing = TRUE)[1:5], 3)
#>  1898  1897  1896  1899  1900
#> 0.764 0.121 0.057 0.045 0.008
# posterior del tamaño del cambio
set.seed(1)
d <- sapply(con[sample(99, 20000, TRUE, pk)], function(f) {
  s <- sqrt(f$b / rgamma(1, f$a)); x <- rnorm(2, f$m, s * sqrt(f$v)); x[2] - x[1] })
round(quantile(d, c(0.025, 0.5, 0.975)))
#>  2.5%   50% 97.5%
#>  -296  -241  -185
# contra el nivel que camina del caso 2
round(marg - (log(mean(exp(lp - max(lp)))) + max(lp)), 1)
#> [1] 4.8
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
from scipy.special import gammaln, logsumexp
# posterior normal-gamma inversa con una media por tramo, y su verosimilitud marginal
def tramos(*gs, m0=1000, a0=2, b0=20000):
    n = np.array([len(g) for g in gs]); m = np.array([g.mean() for g in gs]); N = n.sum()
    b = b0 + sum(((g - g.mean())**2).sum() for g in gs)/2 + (n*(m - m0)**2/(1 + n)).sum()/2
    a = a0 + N/2
    lm = a0*np.log(b0) - a*np.log(b) + gammaln(a) - gammaln(a0) - N/2*np.log(2*np.pi) - np.log(1 + n).sum()/2
    return (m0 + n*m)/(1 + n), 1/(1 + n), a, b, lm
con = [tramos(rio[:k], rio[k:]) for k in range(1, 100)]
lm = np.array([f[4] for f in con])
marg = logsumexp(lm) - np.log(99)                          # promedia sobre la fecha
print((marg - tramos(rio)[4]).round(1))                    # log del factor de Bayes: cambio contra sin cambio
pk = np.exp(lm - logsumexp(lm))
for j in pk.argsort()[::-1][:5]: print(1871 + j, pk[j].round(3))   # último año antes del cambio
def cambio(j):                                             # simula el tamaño del cambio
    m, v, a, b, _ = con[j]
    x = rng.normal(m, np.sqrt(b/rng.gamma(a)*v))
    return x[1] - x[0]
print(np.quantile([cambio(j) for j in rng.choice(99, 20000, p=pk)], c).round())
print((marg - (logsumexp(lp) - np.log(6))).round(1))       # contra el nivel que camina del caso 2
#> 22.6
#> 1898 0.764
#> 1897 0.121
#> 1896 0.057
#> 1899 0.045
#> 1900 0.008
#> [-297. -241. -185.]
#> 4.8
```

</details>

- **Hubo un cambio:** un factor de Bayes de 22,6 en logaritmo lleva el 50 % de la priori a casi 100 %.
- **Fue entre 1898 y 1899** con 76 % de probabilidad, y casi seguro entre 1896 y 1901.
- **El caudal bajó 241** (en cientos de millones de m³), entre 186 y 297.
- **Un salto explica mejor los datos que un nivel que camina:** gana por 4,8 en logaritmo, unas 117 veces. Con otras prioris ese número cambia.

**La posterior dice cuándo cambió, no por qué.** Para hablar de causas hace falta información de fuera de la serie. Además, el modelo solo contempla un cambio: si hubo dos, no lo dirá.

## 4. ¿Qué modelo pronostica mejor?

Volvemos a los pasajeros del caso 1, con el segundo arreglo: agregar **el mes anterior** a la regresión. ¿Mejora?

**Cómo se compara:** desde el mes 60, cada modelo aprende con el pasado, entrega la predictiva del mes siguiente y se compara con lo que pasó. Nunca ve el futuro.

**Prioris:** en el primero, las del caso 1. En el segundo, el coeficiente del mes anterior se centra en 0,5. Entonces el nivel de cada mes pasa a centrarse en 2,5 y el crecimiento en 0,05, la mitad de antes, porque la otra mitad ya viene del mes anterior.

```r
puntaje <- function(p, real) {
  z <- (real - p$centro) / p$escala
  c(error = 100 * abs(exp(p$centro - real) - 1), dentro = abs(z) < qt(0.90, p$gl),
    logdens = dt(z, p$gl, log = TRUE) - log(p$escala))
}
XB <- cbind(X, c(NA, y[-n]))                     # agrega el mes anterior
mB <- c(0.05, rep(2.5, 12), 0.5); VB <- diag(c(1, rep(10000, 12), 100))
A <- B <- NULL
for (m in 60:143) {
  h <- 2:m; s <- m + 1
  A <- rbind(A, puntaje(predictiva(X[h, ], y[h], X[s, , drop = FALSE], m0, V0), y[s]))
  B <- rbind(B, puntaje(predictiva(XB[h, ], y[h], XB[s, , drop = FALSE], mB, VB), y[s]))
}
round(rbind(sin_anterior = colMeans(A), con_anterior = colMeans(B)), 2)
#>              error dentro logdens
#> sin_anterior  5.84   0.71    1.11
#> con_anterior  3.13   0.85    1.75
# ventaja del segundo, en logaritmo
round(sum(B[, "logdens"]) - sum(A[, "logdens"]), 1)
#> [1] 53.7
# posterior del coeficiente del mes anterior
p <- predictiva(XB[2:n, ], y[2:n], XB[2:n, ], mB, VB)
round(p$coef[14] + c(-1, 0, 1) * qt(0.975, p$gl) * p$ee[14], 2)
#> [1] 0.66 0.76 0.87
```

<details>
<summary>🐍 Lo mismo en Python</summary>

```python
def puntaje(p, real):   # error en %, ¿dentro del intervalo de 80 %?, log de la densidad
    return np.array([100*abs(np.exp(p.mean() - real) - 1), (0.1 < p.cdf(real)) & (p.cdf(real) < 0.9), p.logpdf(real)]).ravel()
XB = np.column_stack([X, np.append(np.nan, y[:-1])])       # agrega el mes anterior
mB = np.array([0.05] + [2.5]*12 + [0.5]); VB = np.diag([1] + [10000]*12 + [100])
A, B = [], []
for m in range(60, 144):
    A.append(puntaje(predictiva(X[1:m], y[1:m], X[[m]], m0, V0)[0], y[m]))
    B.append(puntaje(predictiva(XB[1:m], y[1:m], XB[[m]], mB, VB)[0], y[m]))
A, B = np.array(A), np.array(B)
print('sin_anterior', A.mean(axis=0).round(2))             # error, dentro, logdens
print('con_anterior', B.mean(axis=0).round(2))
print((B[:, 2] - A[:, 2]).sum().round(1))                  # ventaja del segundo, en logaritmo
_, coef = predictiva(XB[1:], y[1:], XB[1:], mB, VB)
print(np.array([coef.ppf(c)[13] for c in (0.025, 0.5, 0.975)]).round(2))   # coeficiente del mes anterior
#> sin_anterior [5.84 0.71 1.11]
#> con_anterior [3.13 0.85 1.75]
#> 53.7
#> [0.66 0.76 0.87]
```

</details>

- **El mes anterior mejora mucho el pronóstico:** el error baja de 5,8 % a 3,1 %, y gana por 53,7 en logaritmo. Es un factor de Bayes, calculado desde el mes 61.
- **También mejora la calibración:** el intervalo de 80 % acierta 71 % de las veces en el primero y 85 % en el segundo, ahora un poco más ancho de lo necesario.
- **Lo de hoy depende mucho de lo de ayer:** el coeficiente está entre 0,66 y 0,87, con 95 % de probabilidad.

**Cuidado con copiar una priori de un modelo a otro.** Si en el segundo dejas el nivel de cada mes centrado en 5, como en el primero, el coeficiente sale 0,08 y casi no hay mejora. El nivel ya no significa lo mismo: ahora es solo lo que falta después de contar el mes anterior. Con las prioris ajustadas a ese significado, la conclusión se mantuvo en las 12 combinaciones que se probaron.

## Límites de esta página

- Son modelos sencillos. Para tendencia, estacionalidad y nivel cambiante a la vez se usan modelos lineales dinámicos completos (tema 10.2) o paquetes como `bsts` y `brms`.
- El pronóstico del caso 1 es a dos años y el del caso 4, a un mes: sus errores no se pueden comparar entre sí.
- Las prioris se eligieron para estos datos, con un orden de magnitud razonable. Antes de usar el código con los tuyos, cámbialas.

# Machine learning con enfoque bayesiano

Un modelo de machine learning común entrega una respuesta. Uno bayesiano entrega una **posterior**: la respuesta y cuánto dudar de ella. Aquí hay seis casos resueltos en R, sin paquetes adicionales.

<picture>
<source media="(max-width: 600px)" srcset="../../assets/aprender-celular.svg">
<img src="../../assets/aprender.svg" width="100%" alt="Seis situaciones de machine learning, con el objetivo y el método bayesiano que conviene en cada una">
</picture>

| Caso | Tipo | Del curso | Para estudiarlo |
|---|---|---|---|
| [1. Correo no deseado](#1-clasificar-correo-no-deseado) | supervisado | caps. 1 y 2 | tema 7.1 del [mapa](README.md) |
| [2. ¿Le creo al modelo?](#2-le-creo-al-modelo) | supervisado | caps. 5 y 6 | tema 7.2 · ◇ Guo y otros (2017), [arXiv 1706.04599](https://arxiv.org/abs/1706.04599) |
| [3. Grupos de clientes](#3-grupos-que-nadie-registró) | no supervisado | caps. 2 y 6 | temas 7.10 y 9.8 · Miller y Harrison (2013), [arXiv 1301.2708](https://arxiv.org/abs/1301.2708) |
| [4. Aprender mientras vendes](#4-aprender-mientras-vendes) | aprender actuando | cap. 2 | tema 7.17 · Russo y otros (2017), [arXiv 1707.02038](https://arxiv.org/abs/1707.02038) |
| [5. Ajustar un modelo caro](#5-ajustar-un-modelo-caro) | optimización | cap. 4 | tema 9.9 · Snoek y otros (2012), [arXiv 1206.2944](https://arxiv.org/abs/1206.2944) |
| [6. Red neuronal](#6-una-red-neuronal-que-duda) | supervisado | caps. 5 y 6 | tema 11.1 · Izmailov y otros (2021), [arXiv 2104.14421](https://arxiv.org/abs/2104.14421) |

El mapa tiene **19 temas** de machine learning, del 7.1 al 7.19. Los papers sobre IA están en [Bayes e inteligencia artificial](bayes-e-ia.md). **◇** marca un paper de apoyo, que no propone un método bayesiano ([Cómo leer](../00-curso/como-leer.md)). Todos los datos de los ejemplos son inventados.

## 1. Clasificar correo no deseado

Es el teorema de Bayes del capítulo 1, una vez por palabra. Se llama «Naive» (ingenuo) porque supone que, dentro de cada clase, las palabras son independientes.

**Priori:** $Beta(1,1)$ para la probabilidad de cada palabra en cada clase. Llega un correo con «gratis», «oferta» y «reunión», y «reunión» nunca había salido en un correo no deseado.

```r
# filas: correos; columnas: palabras (1 si aparece)
palabras <- c("gratis", "oferta", "reunion", "tarea")
spam   <- c(14, 11, 0, 1); n_spam   <- 20   # en cuántos correos aparece cada palabra
normal <- c( 2,  3, 12, 9); n_normal <- 30
pr <- function(correo, a) {                 # a: priori Beta(a, a) para cada palabra
  ts <- (spam + a) / (n_spam + 2 * a); tn <- (normal + a) / (n_normal + 2 * a)
  s <- (n_spam + 1) / (n_spam + n_normal + 2) * prod(ifelse(correo == 1, ts, 1 - ts))
  m <- (n_normal + 1) / (n_spam + n_normal + 2) * prod(ifelse(correo == 1, tn, 1 - tn))
  s / (s + m)
}
raro <- c(1, 1, 1, 0)                       # "oferta gratis para la reunion"
round(c(sin_priori = pr(raro, 0), con_priori = pr(raro, 1)), 2)
#> sin_priori 0.00 | con_priori 0.76
```

<details>
<summary>🐍 Lo mismo en Python</summary>

```python
import numpy as np
# palabras: gratis, oferta, reunión, tarea
spam = np.array([14, 11, 0, 1]); n_spam = 20      # en cuántos correos aparece cada palabra
normal = np.array([2, 3, 12, 9]); n_normal = 30
def pr(correo, a):                                # a: priori Beta(a, a) para cada palabra
    ts = (spam + a)/(n_spam + 2*a); tn = (normal + a)/(n_normal + 2*a)
    s = (n_spam + 1)/(n_spam + n_normal + 2)*np.where(correo, ts, 1 - ts).prod()
    m = (n_normal + 1)/(n_spam + n_normal + 2)*np.where(correo, tn, 1 - tn).prod()
    return s/(s + m)
raro = np.array([1, 1, 1, 0])                     # "oferta gratis para la reunión"
print('sin_priori', pr(raro, 0).round(2), '| con_priori', pr(raro, 1).round(2))
#> sin_priori 0.0 | con_priori 0.76
```

</details>

**Sin priori, la probabilidad de que sea correo no deseado es 0.** Una palabra que nunca se vio en esa clase anula todo lo demás. Con la priori sube a 0,76: no haberla visto en 20 correos no significa que sea imposible.

## 2. ¿Le creo al modelo?

Si un modelo dice «estoy 95 % seguro», debería acertar 95 de cada 100 veces. Eso es estar **calibrado**. Se comparan dos formas de usar la misma regresión logística, entrenada con solo 40 casos: con una sola estimación, o promediando sobre la posterior.

**Priori:** $N(0,\ 1.5^2)$ para cada coeficiente.

```r
set.seed(1)
p <- 6; b <- c(-0.5, 1.2, -0.8, 0.6, 0, 0, 0)          # intercepto y 6 variables; 3 no sirven
datos <- function(n) { X <- cbind(1, matrix(rnorm(n * p), n)); list(X = X, y = rbinom(n, 1, plogis(X %*% b))) }
tr <- datos(40); te <- datos(20000)
# posterior: verosimilitud por priori N(0, 1.5^2) en cada coeficiente
logpost <- function(w) sum(dbinom(tr$y, 1, plogis(tr$X %*% w), log = TRUE)) + sum(dnorm(w, 0, 1.5, log = TRUE))
mv <- suppressWarnings(glm(tr$y ~ tr$X - 1, family = binomial))
# Metropolis, tres cadenas
paso <- 0.9 * t(chol(vcov(mv) / 2)); cadena <- function(w, S = 12000) {
  W <- matrix(0, S, p + 1); l <- logpost(w)
  for (s in 1:S) { q <- w + drop(paso %*% rnorm(p + 1)); lq <- logpost(q)
    if (log(runif(1)) < lq - l) { w <- q; l <- lq }; W[s, ] <- w }
  W[-(1:2000), ] }
C <- lapply(1:3, function(i) cadena(rnorm(p + 1, 0, 0.5)))
rhat <- function(j) { m <- sapply(C, function(k) k[, j]); n <- nrow(m); W <- mean(apply(m, 2, var)); sqrt(((n - 1) / n * W + var(colMeans(m))) / W) }
round(max(sapply(1:7, rhat)), 2)
#> 1
W <- do.call(rbind, C); W <- W[seq(1, nrow(W), 30), ]
p_mv <- plogis(drop(te$X %*% coef(mv))); p_ba <- rowMeans(plogis(te$X %*% t(W)))
revisa <- function(q) { seguro <- pmax(q, 1 - q); ac <- (q > 0.5) == te$y; g <- seguro > 0.9
  round(c(acierta = mean(ac), casos_muy_seguros = mean(g), decia = mean(seguro[g]), acerto = mean(ac[g]), logpuntaje = mean(log(ifelse(te$y == 1, q, 1 - q)))), 3) }
rbind(una_estimacion = revisa(p_mv), posterior = revisa(p_ba))
#>                acierta casos_muy_seguros decia acerto logpuntaje
#> una_estimacion   0.728             0.436 0.963  0.863     -0.593
#> posterior        0.728             0.264 0.947  0.908     -0.543
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
from scipy.optimize import minimize
from scipy.special import expit
rng = np.random.default_rng(1)
b = np.array([-0.5, 1.2, -0.8, 0.6, 0, 0, 0])     # intercepto y 6 variables; 3 no sirven
def datos(n):
    X = np.column_stack([np.ones(n), rng.standard_normal((n, 6))])
    return X, rng.binomial(1, expit(X @ b))
Xtr, ytr = datos(40); Xte, yte = datos(20000)
logver = lambda w: -np.logaddexp(0, np.where(ytr == 1, -1, 1)*(Xtr @ w)).sum()
logpost = lambda w: logver(w) - (w**2).sum()/(2*1.5**2)      # priori N(0, 1.5^2) en cada coeficiente
mv = minimize(lambda w: -logver(w), np.zeros(7)).x           # una sola estimación, sin priori
p = expit(Xtr @ mv); V = np.linalg.inv(Xtr.T @ (Xtr*(p*(1 - p))[:, None]))
paso = 0.9*np.linalg.cholesky(V/2)
def cadena(w, S=12000):                                      # Metropolis
    W = np.empty((S, 7)); l = logpost(w)
    for s in range(S):
        q = w + paso @ rng.standard_normal(7); lq = logpost(q)
        if np.log(rng.uniform()) < lq - l: w, l = q, lq
        W[s] = w
    return W[2000:]
def rhat(C):                                                 # C: cadenas x pasos x parámetros
    n = C.shape[1]; W = C.var(axis=1, ddof=1).mean(axis=0)
    return np.sqrt(((n - 1)/n*W + C.mean(axis=1).var(axis=0, ddof=1))/W)
C = np.array([cadena(rng.normal(0, 0.5, 7)) for _ in range(3)])
print(rhat(C).max().round(2))
W = C.reshape(-1, 7)[::30]
def revisa(q):
    seguro = np.maximum(q, 1 - q); ac = (q > 0.5) == yte; g = seguro > 0.9
    return np.array([ac.mean(), g.mean(), seguro[g].mean(), ac[g].mean(), np.log(np.where(yte == 1, q, 1 - q)).mean()]).round(3)
print('acierta, casos_muy_seguros, decia, acerto, logpuntaje')
print('una_estimacion', revisa(expit(Xte @ mv)))
print('posterior     ', revisa(expit(Xte @ W.T).mean(axis=1)))
#> 1.01
#> acierta, casos_muy_seguros, decia, acerto, logpuntaje
#> una_estimacion [ 0.736  0.742  0.985  0.797 -0.979]
#> posterior      [ 0.739  0.402  0.961  0.882 -0.564]
```

</details>

| Cuando el modelo está muy seguro (más de 90 %) | Una estimación | Posterior |
|---|---|---|
| Cuántas veces se declara así | 44 % | 26 % |
| Seguridad que anuncia | 96 % | 95 % |
| Lo que de verdad acierta | **86 %** | **91 %** |

**Los dos aciertan lo mismo en total (73 %).** La diferencia es que la posterior exagera menos. No es perfecta: anuncia 95 % y acierta 91 %. Parte de la mejora viene de la priori, que evita coeficientes enormes, y parte de promediar. Es un solo conjunto de entrenamiento; con otros datos, las cifras cambian.

## 3. Grupos que nadie registró

Tienes el gasto de 130 clientes y sospechas que hay tipos distintos. Nadie los marcó: es **no supervisado**. Los datos se simularon con **3 grupos**.

**Priori:** hasta 8 grupos, con pesos Dirichlet de parámetro 0,05, que deja vacíos los que sobran. Se simula con Gibbs.

```r
set.seed(1)
gasto <- c(rnorm(60, 20, 4), rnorm(45, 45, 5), rnorm(25, 75, 6)); n <- length(gasto)
K <- 8; a <- 0.05                                     # hasta 8 grupos; a chico deja vacíos los que sobran
z <- sample(K, n, TRUE); S <- 6000; quema <- 2000; ocupados <- numeric(S); juntos <- matrix(0, n, n)
mu <- rnorm(K, 45, 25); s2 <- rep(25, K)
for (s in 1:S) {
  nk <- tabulate(z, K); w <- rgamma(K, a + nk); w <- w / sum(w)
  for (k in 1:K) { y <- gasto[z == k]
    v <- 1 / (1 / 25^2 + nk[k] / s2[k]); mu[k] <- rnorm(1, v * (45 / 25^2 + sum(y) / s2[k]), sqrt(v))
    s2[k] <- 1 / rgamma(1, 3 + nk[k] / 2, 50 + sum((y - mu[k])^2) / 2) }
  L <- sapply(1:K, function(k) log(w[k] + 1e-300) + dnorm(gasto, mu[k], sqrt(s2[k]), log = TRUE))
  z <- max.col(L - log(-log(matrix(runif(n * K), n))), "first")
  ocupados[s] <- length(unique(z)); if (s > quema) juntos <- juntos + outer(z, z, "==")
}
round(table(ocupados[-(1:quema)]) / (S - quema), 2)
#> grupos ocupados:  3    4    5    6
#>                0.40 0.39 0.18 0.03
juntos <- juntos / (S - quema)
i <- which.min(abs(gasto - 32)); round(gasto[i], 1)
#> 36
round(c(con_bajo = mean(juntos[i, 1:60]), con_medio = mean(juntos[i, 61:105])), 2)
#> con_bajo 0.00 | con_medio 0.91
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
rng = np.random.default_rng(1)
gasto = np.concatenate([rng.normal(20, 4, 60), rng.normal(45, 5, 45), rng.normal(75, 6, 25)]); n = len(gasto)
K = 8; a = 0.05                                   # hasta 8 grupos; a chico deja vacíos los que sobran
z = rng.integers(K, size=n); mu = rng.normal(45, 25, K); s2 = np.full(K, 25.0)
S, quema = 6000, 2000; ocupados = []; juntos = np.zeros((n, n))
for s in range(S):
    Z = z[:, None] == np.arange(K); nk = Z.sum(axis=0)
    w = rng.dirichlet(a + nk)
    v = 1/(1/25**2 + nk/s2); mu = rng.normal(v*(45/25**2 + gasto @ Z/s2), np.sqrt(v))
    s2 = (50 + ((gasto[:, None] - mu)**2*Z).sum(axis=0)/2)/rng.gamma(3 + nk/2)
    L = np.log(w + 1e-300) - np.log(s2)/2 - (gasto[:, None] - mu)**2/(2*s2)
    z = (L + rng.gumbel(size=(n, K))).argmax(axis=1)
    if s >= quema:
        ocupados.append(len(set(z))); juntos += z[:, None] == z
print('grupos ocupados:', {int(g): round(float(c)/len(ocupados), 2) for g, c in zip(*np.unique(ocupados, return_counts=True))})
juntos /= S - quema
i = abs(gasto - 32).argmin(); print(gasto[i].round(1))   # un cliente entre dos grupos
print('con_bajo', juntos[i, :60].mean().round(2), '| con_medio', juntos[i, 60:105].mean().round(2))
#> grupos ocupados: {3: 0.29, 4: 0.48, 5: 0.19, 6: 0.04, 7: 0.0}
#> 33.7
#> con_bajo 0.04 | con_medio 0.67
```

</details>

- **Contar grupos es dudoso.** El 3, que es el verdadero, tiene 0,40, y el 4, casi lo mismo. A menudo el modelo parte un grupo en dos. Miller y Harrison demuestran que, en un modelo parecido (mezclas de procesos de Dirichlet), este conteo puede fallar aunque tengas muchísimos datos.
- **Saber quién va con quién es más útil.** El cliente que gasta 36 va con el grupo del medio con probabilidad 0,91.

## 4. Aprender mientras vendes

Tienes 4 anuncios y 8000 visitas. ¿Las repartes parejo o vas enviando más al que parece mejor? El **muestreo de Thompson** saca un valor de la posterior de cada anuncio y muestra el que salga más alto. Es la beta con Bernoulli del capítulo 2.

```r
tasa <- c(0.05, 0.06, 0.08, 0.05)                    # la tercera es la mejor; nadie lo sabe
thompson <- function(N) {
  si <- no <- rep(1, 4)                               # priori Beta(1, 1)
  for (i in 1:N) { k <- which.max(rbeta(4, si, no)); y <- runif(1) < tasa[k]; si[k] <- si[k] + y; no[k] <- no[k] + !y }
  c(ventas = sum(si) - 4, a_la_mejor = (si + no - 2)[3] / N, acierta = which.max(si / (si + no)) == 3)
}
parejo <- function(N) { v <- rbinom(4, N / 4, tasa); c(ventas = sum(v), a_la_mejor = 1 / 4, acierta = which.max(v) == 3) }
set.seed(1)
round(rbind(parejo = rowMeans(replicate(100, parejo(8000))), thompson = rowMeans(replicate(100, thompson(8000)))), 2)
#>          ventas a_la_mejor acierta
#> parejo   481.97       0.25    0.99
#> thompson 601.51       0.81    1.00
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
tasa = np.array([0.05, 0.06, 0.08, 0.05])         # la tercera es la mejor; nadie lo sabe
def thompson(N):
    si, no = np.ones(4), np.ones(4)               # priori Beta(1, 1)
    u = rng.uniform(size=N)
    for i in range(N):
        k = rng.beta(si, no).argmax()
        if u[i] < tasa[k]: si[k] += 1
        else: no[k] += 1
    return si.sum() - 4, (si + no - 2)[2]/N, (si/(si + no)).argmax() == 2
def parejo(N):
    v = rng.binomial(N//4, tasa)
    return v.sum(), 1/4, v.argmax() == 2
np.set_printoptions(suppress=True)                # sin notación científica
print('ventas, a_la_mejor, acierta')
print('parejo  ', np.mean([parejo(8000) for _ in range(100)], axis=0).round(2))
print('thompson', np.mean([thompson(8000) for _ in range(100)], axis=0).round(2))
#> ventas, a_la_mejor, acierta
#> parejo   [478.64   0.25   0.99]
#> thompson [599.27   0.8    1.  ]
```

</details>

Thompson vende **25 % más** (602 contra 482), porque manda el 81 % de las visitas al mejor anuncio, y casi siempre lo identifica.

**Cuidado:** esto supone que los anuncios rinden igual todos los días. Y si lo que quieres es *medir* bien cuánto mejor es uno que otro, reparte parejo: Thompson casi no muestra los anuncios malos. Ver [pruebas A/B](ab-cuando-algo-falla.md).

## 5. Ajustar un modelo caro

Entrenar un modelo tarda horas, y hay que elegir una configuración, por ejemplo cuánto regularizar. Solo puedes probar 8 valores. La **optimización bayesiana** pone una priori sobre la función de error (un proceso gaussiano) y prueba donde espera mejorar más.

```r
error <- function(x) 0.30 + 0.12 * sin(3 * x) + 0.05 * (x - 2)^2   # lo que cuesta caro calcular
x <- seq(0, 5, 0.02); round(min(error(x)), 3)
#> 0.188
nucleo <- function(a, b) 0.15^2 * exp(-outer(a, b, "-")^2 / (2 * 0.6^2))
# proceso gaussiano: posterior de la función en cada x
gp <- function(xo, yo) { K <- nucleo(xo, xo) + diag(1e-6, length(xo)); k <- nucleo(x, xo); m <- mean(yo)
  list(m = m + drop(k %*% solve(K, yo - m)), s = sqrt(pmax(0.15^2 - rowSums((k %*% solve(K)) * k), 1e-12))) }
busca <- function(inicio, N = 8) { xo <- inicio
  while (length(xo) < N) { yo <- error(xo); g <- gp(xo, yo); z <- (min(yo) - g$m) / g$s
    mejora <- (min(yo) - g$m) * pnorm(z) + g$s * dnorm(z)   # mejora esperada
    xo <- c(xo, x[which.max(mejora)]) }
  xo }
v <- busca(c(0.5, 4.5)); v
#> 0.50 4.50 1.20 1.56 1.98 3.14 1.60 1.62
set.seed(1); I <- replicate(300, sample(x, 2))
round(c(bayes = mean(apply(I, 2, function(i) min(error(busca(i))))), azar = mean(replicate(300, min(error(sample(x, 8)))))), 3)
#> bayes 0.189 | azar 0.235
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
from scipy import stats
error = lambda x: 0.30 + 0.12*np.sin(3*x) + 0.05*(x - 2)**2   # lo que cuesta caro calcular
x = np.arange(0, 5.01, 0.02); print(error(x).min().round(3))
nucleo = lambda a, b: 0.15**2*np.exp(-(a[:, None] - b)**2/(2*0.6**2))
def gp(xo, yo):                                    # proceso gaussiano: posterior de la función en cada x
    K = nucleo(xo, xo) + 1e-6*np.eye(len(xo)); kK = np.linalg.solve(K, nucleo(xo, x)).T; m = yo.mean()
    return m + kK @ (yo - m), np.sqrt(np.maximum(0.15**2 - (kK*nucleo(x, xo)).sum(axis=1), 1e-12))
def busca(xo, N=8):
    while len(xo) < N:
        yo = error(xo); m, s = gp(xo, yo); z = (yo.min() - m)/s
        mejora = (yo.min() - m)*stats.norm.cdf(z) + s*stats.norm.pdf(z)   # mejora esperada
        xo = np.append(xo, x[mejora.argmax()])
    return xo
print(*busca(np.array([0.5, 4.5])).round(2))
bayes = np.mean([error(busca(rng.choice(x, 2, replace=False))).min() for _ in range(300)])
azar = np.mean([error(rng.choice(x, 8, replace=False)).min() for _ in range(300)])
print('bayes', bayes.round(3), '| azar', azar.round(3))
#> 0.188
#> 0.5 4.5 1.2 1.56 1.98 3.14 1.6 1.62
#> bayes 0.189 | azar 0.233
```

</details>

El mejor error posible es 0,188. Con 8 pruebas, la optimización bayesiana llega a **0,189** en promedio, y probar al azar, a 0,235. Al inicio explora y al final se concentra cerca de 1,6.

Aquí la función es suave y la priori le calza bien. Con funciones irregulares o muchas variables, la ventaja se reduce.

## 6. Una red neuronal que duda

Una red pequeña, de 6 neuronas, con una priori normal en cada peso. Se entrena con 30 puntos: ninguno entre −1 y 1, ni más allá de 3. ¿Reconoce dónde no sabe? El código tarda unos 20 segundos.

```r
set.seed(1)
x <- c(runif(15, -3, -1), runif(15, 1, 3)); y <- sin(1.5 * x) + rnorm(30, 0, 0.15); H <- 6; s <- 0.15
de <- c(rep(2, 2 * H), rep(1, H + 1))                # priori N(0, de^2) para cada peso
red <- function(w, x) { h <- tanh(outer(x, w[1:H]) + rep(w[H + 1:H], each = length(x))); drop(h %*% w[2 * H + 1:H]) + w[3 * H + 1] }
U <- function(w) sum((y - red(w, x))^2) / (2 * s^2) + sum(w^2 / de^2) / 2
dU <- function(w) { h <- tanh(outer(x, w[1:H]) + rep(w[H + 1:H], each = length(x))); v <- w[2 * H + 1:H]
  r <- (drop(h %*% v) + w[3 * H + 1] - y) / s^2; g <- (1 - h^2) * r
  c(colSums(g * x) * v, colSums(g) * v, colSums(h * r), sum(r)) + w / de^2 }
# Monte Carlo hamiltoniano (HMC): usa la derivada para moverse mejor
hmc <- function(S = 3000, quema = 1000) { w <- rnorm(3 * H + 1, 0, 0.5); e <- 0.005; out <- matrix(0, S, length(w));
  for (i in 1:S) { p <- rnorm(length(w)); q <- w; h0 <- U(w) + sum(p^2) / 2; L <- sample(20:60, 1)
    p <- p - e / 2 * dU(q); for (l in 1:L) { q <- q + e * p; if (l < L) p <- p - e * dU(q) }; p <- p - e / 2 * dU(q)
    a <- min(1, exp(h0 - U(q) - sum(p^2) / 2)); if (is.na(a)) a <- 0
    if (runif(1) < a) w <- q; if (i <= quema) e <- e * exp((a - 0.8) / sqrt(i) )
    out[i, ] <- w }
  out[-(1:quema), ] }
nuevo <- c(-5, -2, 0, 2, 5)
F <- lapply(1:4, function(i) t(apply(hmc()[seq(1, 2000, 2), ], 1, red, x = nuevo)))
rhat <- function(j) { m <- sapply(F, function(k) k[, j]); n <- nrow(m); W <- mean(apply(m, 2, var)); sqrt(((n - 1) / n * W + var(colMeans(m))) / W) }
round(sapply(1:5, rhat), 3)
#> 1.000 1.002 1.006 1.001 1.003
P <- do.call(rbind, F); round(rbind(x = nuevo, real = sin(1.5 * nuevo), apply(P, 2, quantile, c(0.025, 0.5, 0.975))), 2)
#> x     -5.00 -2.00  0.00 2.00  5.00
#> real  -0.94 -0.14  0.00 0.14  0.94
#> 2.5%   0.70 -0.35 -1.25 0.02 -2.35
#> 50%    1.42 -0.21  0.22 0.16 -1.25
#> 97.5%  2.78 -0.07  1.61 0.30 -0.66
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
# los mismos 30 puntos que simuló R
x = np.array([-2.469, -2.256, -1.854, -1.184, -2.597, -1.203, -1.111, -1.678, -1.742, -2.876, -2.588, -2.647, -1.626, -2.232, -1.460,
              1.995, 2.435, 2.984, 1.760, 2.555, 2.869, 1.424, 2.303, 1.251, 1.534, 1.772, 1.027, 1.765, 2.739, 1.681])
y = np.array([0.526, 0.237, -0.211, -0.856, 0.773, -0.835, -0.878, -0.573, -0.803, 1.015, 0.666, 0.714, -0.867, 0.133, -0.751,
              0.352, -0.505, -0.914, 0.473, -0.844, -0.980, 0.785, -0.317, 1.119, 0.859, 0.440, 0.962, 0.579, -0.740, 0.478])
H, s = 6, 0.15
de = np.array([2]*(2*H) + [1]*(H + 1))             # priori N(0, de^2) para cada peso
def red(w, x):
    h = np.tanh(x[:, None]*w[:H] + w[H:2*H])
    return h @ w[2*H:3*H] + w[-1], h
U = lambda w: ((y - red(w, x)[0])**2).sum()/(2*s**2) + (w**2/de**2).sum()/2
def dU(w):
    f, h = red(w, x); v = w[2*H:3*H]; r = (f - y)/s**2; g = (1 - h**2)*r[:, None]
    return np.concatenate([x @ g*v, g.sum(axis=0)*v, r @ h, [r.sum()]]) + w/de**2
def hmc(rng, S=3000, quema=1000):                  # Monte Carlo hamiltoniano: usa la derivada para moverse mejor
    w = rng.normal(0, 0.5, 3*H + 1); e = 0.005; out = []
    for i in range(1, S + 1):
        p = rng.standard_normal(len(w)); q = w; h0 = U(w) + p @ p/2; L = rng.integers(20, 61)
        p = p - e/2*dU(q)
        for l in range(L):
            q = q + e*p
            p = p - (e if l < L - 1 else e/2)*dU(q)
        a = np.nan_to_num(np.exp(min(0, h0 - U(q) - p @ p/2)))
        if rng.uniform() < a: w = q
        if i <= quema: e *= np.exp((a - 0.8)/np.sqrt(i))
        else: out.append(w)
    return out
nuevo = np.array([-5, -2, 0, 2, 5])
F = np.array([[red(w, nuevo)[0] for w in hmc(np.random.default_rng(c))[::2]] for c in range(1, 5)])
print(rhat(F).round(3))
print('x    ', nuevo)
print('real ', np.sin(1.5*nuevo).round(2))
for c in [0.025, 0.5, 0.975]: print(f'{c:<5}', np.quantile(F.reshape(-1, 5), c, axis=0).round(2))
#> [1.005 1.    1.002 1.    1.002]
#> x     [-5 -2  0  2  5]
#> real  [-0.94 -0.14  0.    0.14  0.94]
#> 0.025 [ 0.61 -0.35 -1.32  0.03 -2.41]
#> 0.5   [ 1.42 -0.21  0.17  0.16 -1.27]
#> 0.975 [ 2.96 -0.07  1.59  0.29 -0.7 ]
```

</details>

| Dónde | ¿Había datos? | Intervalo de 95 % | ¿Contiene el valor real? |
|---|---|---|---|
| $x = 2$ | sí | 0,02 a 0,30, angosto | sí |
| $x = 0$ | no, pero hay a los dos lados | −1,25 a 1,61, muy ancho | sí |
| $x = 5$ | no, está lejos | −2,35 a −0,66, ancho | **no** (0,94) |

**Entre los datos, la red duda como debe. Lejos de ellos se equivoca con demasiada seguridad.** Duda más que donde hay datos, pero no lo suficiente. La posterior solo considera las curvas que la priori hace creíbles, y aquí casi ninguna vuelve a subir. Izmailov y otros también encuentran que estas redes fallan cuando los datos nuevos no se parecen a los de entrenamiento.

**Ser bayesiano no garantiza que el modelo reconozca todo lo que no sabe.**

## Límites de esta página

- Son versiones pequeñas, para entender la idea. Para trabajar en serio conviene Stan o un paquete probado.
- De los papers se leyó el resumen, salvo los de Snoek y Russo, de los que solo se verificó que existen.

# Diseño de experimentos con enfoque bayesiano

Diseñar es decidir **antes** de tener datos: cuántos pedir, dónde y a quién. La idea bayesiana es una sola: **imagina los datos que podrías obtener, con tu priori, y elige el diseño que más te conviene en promedio.** Es la predictiva del capítulo 1 con la decisión del capítulo 4.

<picture>
<source media="(max-width: 600px)" srcset="../../assets/diseno-celular.svg">
<img src="../../assets/diseno.svg" width="100%" alt="Seis situaciones al diseñar un experimento, con la pregunta que hay que hacerse y qué hacer en cada una">
</picture>

| Tu situación | Qué pone Bayes | Para estudiarlo |
|---|---|---|
| No sabes cuántos datos pedir | la ganancia que esperas con cada tamaño | [caso 1](#1-cuántos-datos-pido) · temas 4.1 y 8.2 del [mapa](README.md) · Lindley (1997), [*The choice of sample size*](https://doi.org/10.1111/1467-9884.00068) |
| Las parcelas no son iguales | un efecto para cada bloque, y la probabilidad de que cada variedad sea la mejor | [caso 2](#2-las-parcelas-no-son-iguales) · tema 8.3 · Besag y Higdon (1999), [*Bayesian Analysis of Agricultural Field Experiments*](https://doi.org/10.1111/1467-9868.00201) |
| Quieres probar varios factores | la posterior de la interacción, y la ganancia de cada combinación | [caso 3](#3-dos-factores-a-la-vez) · tema 8.4 · Theobald y Talbot (2002), [*The Bayesian Choice of Crop Variety and Fertilizer Dose*](https://doi.org/10.1111/1467-9876.04863) |
| Puedes medir de a pocos | la siguiente medición, elegida con la posterior de hoy | [caso 4](#4-medir-de-a-pocos-y-elegir-la-siguiente) · temas 8.7 y 5.2 · Lindley (1956), [*On a Measure of the Information Provided by an Experiment*](https://doi.org/10.1214/aoms/1177728069) |
| Un factor solo cabe en parcelas grandes | un modelo jerárquico, con un error para cada tamaño de parcela | temas 8.5 y 3.4 |
| No pudiste repartir al azar | un modelo de quién recibió qué | tema 5.13 · Rubin (1978), [*The Role of Randomization*](https://doi.org/10.1214/aos/1176344064) |

**¿Hace falta el azar si uso Bayes?** Sí, en la práctica. Rubin muestra que, si no se reparte con un mecanismo conocido, hay que modelar cómo se repartió. El azar te ahorra ese problema.

Más papers, hasta 2026, en [Experimentos, pruebas A/B y no paramétrica](bayes-experimentos-no-parametrica.md#1-diseñar-experimentos). Todos los datos de los ejemplos son inventados.

## 1. ¿Cuántos datos pido?

Vas a comparar B con A, y hoy convierte el 10 %. Lanzar B cuesta lo que valen 0,5 puntos, y medir a cada persona también cuesta. ¿Cuántas personas por grupo?

**Priori:** $\delta \sim N(0.33,\ 0.82^2)$, la mejora según tus pruebas pasadas (sale del [caso 2 de pruebas A/B](ab-cuando-algo-falla.md#2-pocos-datos-y-un-resultado-dudoso)).

Para cada tamaño: imaginas los resultados posibles, ves qué decidirías con cada uno, promedias lo que ganas y restas lo que cuesta medir.

```r
m0 <- 0.33; t0 <- 0.82                # priori de la mejora, en puntos: pruebas pasadas
cambiar <- 0.5                        # lanzar B cuesta lo que valen 0.5 puntos
persona <- 0.01 / 1000                # cada persona medida cuesta esto, en puntos
n <- seq(500, 60000, by = 500)        # personas por grupo
v <- 100^2 * 2 * 0.10 * 0.90 / n      # varianza de la diferencia observada
s <- t0^2 / sqrt(t0^2 + v)            # cuánto se puede mover la media posterior
z <- (m0 - cambiar) / s
con_datos <- (m0 - cambiar) * pnorm(z) + s * dnorm(z)   # E[max(media posterior - costo, 0)]
sin_datos <- max(m0 - cambiar, 0)
gana <- con_datos - sin_datos - persona * 2 * n
n[which.max(gana)]
#> 3000
round(gana[n %in% c(500, 3000, 10000, 20000)], 3)
#> 0.052 0.102 0.013 -0.170
```

<details>
<summary>🐍 Lo mismo en Python</summary>

```python
import numpy as np
from scipy import stats
m0, t0 = 0.33, 0.82                # priori de la mejora, en puntos: pruebas pasadas
cambiar = 0.5                      # lanzar B cuesta lo que valen 0.5 puntos
persona = 0.01/1000                # cada persona medida cuesta esto, en puntos
n = np.arange(500, 60001, 500)     # personas por grupo
v = 100**2*2*0.10*0.90/n           # varianza de la diferencia observada
s = t0**2/np.sqrt(t0**2 + v)       # cuánto se puede mover la media posterior
z = (m0 - cambiar)/s
con_datos = (m0 - cambiar)*stats.norm.cdf(z) + s*stats.norm.pdf(z)   # E[max(media posterior - costo, 0)]
gana = con_datos - max(m0 - cambiar, 0) - persona*2*n
print(n[gana.argmax()])
print(gana[np.isin(n, [500, 3000, 10000, 20000])].round(3))
#> 3000
#> [ 0.052  0.102  0.013 -0.17 ]
```

</details>

**Conviene pedir 3000 por grupo**, y esperas ganar 0,10 puntos. Con 500 aprendes poco. Con 20 000 **pierdes**: el dato extra ya no cambia tu decisión, pero lo pagas igual.

Más datos no siempre es mejor. El tamaño depende de cuánto cuesta medir y cuánto cuesta equivocarse.

## 2. Las parcelas no son iguales

Cuatro variedades, en un terreno donde una punta rinde más que la otra. Divides el terreno en 5 bloques parejos y, **dentro de cada uno, sorteas** las cuatro variedades. El rendimiento está en toneladas por hectárea.

**Priori:** la no informativa, $p(\beta, \sigma^2) \propto 1/\sigma^2$, como en el capítulo 5.

```r
set.seed(1)
d <- expand.grid(variedad = factor(LETTERS[1:4]), bloque = factor(1:5))
d$y <- c(6.0, 6.3, 6.9, 6.2)[d$variedad] + c(-1.5, -0.6, 0.1, 0.8, 1.4)[d$bloque] + rnorm(20, 0, 0.35)
# simula la posterior de los coeficientes, con priori 1/sigma^2
posterior <- function(formula, d, S = 20000) {
  X <- model.matrix(formula, d); V <- solve(t(X) %*% X); b <- drop(V %*% t(X) %*% d$y)
  gl <- nrow(X) - ncol(X); sc <- sum((d$y - X %*% b)^2)
  sigma <- sqrt(sc / rchisq(S, gl))
  B <- t(b + sweep(t(chol(V)) %*% matrix(rnorm(ncol(X) * S), ncol(X)), 2, sigma, "*"))
  colnames(B) <- colnames(X); B
}
# probabilidad de ser la mejor variedad
mejor <- function(B) {
  M <- cbind(A = 0, B[, c("variedadB", "variedadC", "variedadD")])
  round(table(factor(LETTERS[max.col(M)], LETTERS[1:4])) / nrow(M), 2)
}
con <- posterior(y ~ variedad + bloque, d); sin <- posterior(y ~ variedad, d)
q <- c(0.025, 0.5, 0.975)
# sin usar los bloques: ventaja de C sobre A, y P(ser la mejor)
round(quantile(sin[, "variedadC"], q), 2); mejor(sin)
#> -0.44 1.14 2.69
#>    A    B    C    D
#> 0.04 0.07 0.73 0.16
# con bloques
round(quantile(con[, "variedadC"], q), 2); mejor(con)
#> 0.73 1.14 1.56
#> A B C D
#> 0 0 1 0
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
import pandas as pd
# los mismos rendimientos que simuló R: una fila por bloque, una columna por variedad (A, B, C, D)
y = np.array([[4.281, 4.864, 5.108, 5.258], [5.515, 5.413, 6.471, 5.858], [6.302, 6.293, 7.529, 6.436],
              [6.583, 6.325, 8.094, 6.984], [7.394, 8.030, 8.587, 7.808]]).ravel()
variedad = np.tile(range(4), 5); bloque = np.repeat(range(5), 4)
rng = np.random.default_rng(1)
# simula la posterior de los coeficientes, con priori 1/sigma^2
def posterior(X, y, S=20000):
    V = np.linalg.inv(X.T @ X); b = V @ X.T @ y
    sigma = np.sqrt(((y - X @ b)**2).sum()/rng.chisquare(len(y) - len(b), S))[:, None]
    return b + sigma*rng.multivariate_normal(np.zeros(len(b)), V, S)
def mejor(B):   # probabilidad de ser la mejor variedad: A, B, C, D
    M = np.column_stack([np.zeros(len(B)), B[:, 1:4]])
    return (np.bincount(M.argmax(axis=1), minlength=4)/len(M)).round(2)
uno = np.ones((20, 1)); XV = variedad[:, None] == [1, 2, 3]; XB = bloque[:, None] == [1, 2, 3, 4]
sin = posterior(np.hstack([uno, XV]), y); con = posterior(np.hstack([uno, XV, XB]), y)
q = [0.025, 0.5, 0.975]
print(np.quantile(sin[:, 2], q).round(2), mejor(sin))    # sin bloques: ventaja de C sobre A, y P(ser la mejor)
print(np.quantile(con[:, 2], q).round(2), mejor(con))    # con bloques
#> [-0.46  1.15  2.77] [0.04 0.07 0.73 0.15]
#> [0.73 1.14 1.55] [0. 0. 1. 0.]
```

</details>

| | Sin usar los bloques | Con bloques |
|---|---|---|
| Ventaja de C sobre A (95 %) | entre −0,44 y 2,69 | **entre 0,73 y 1,56** |
| P(C es la mejor) | 0,73 | **casi 1** |

Son **los mismos 20 datos**. Sin bloques, la diferencia entre suelos se confunde con ruido. Con bloques, el modelo la separa y queda clara la ganadora.

## 3. Dos factores a la vez

¿Conviene abonar, regar o las dos cosas? Se prueban las cuatro combinaciones, con 6 parcelas cada una. Usa la función `posterior` del caso 2, con la misma priori.

```r
set.seed(1)
f <- expand.grid(rep = 1:6, abono = 0:1, riego = 0:1)
f$y <- 5 + 0.4 * f$abono + 0.3 * f$riego + 0.9 * f$abono * f$riego + rnorm(24, 0, 0.4)
B <- posterior(y ~ abono * riego, f)
efectos <- cbind(abono_sin_riego = B[, "abono"],
                 abono_con_riego = B[, "abono"] + B[, "abono:riego"],
                 interaccion = B[, "abono:riego"])
round(apply(efectos, 2, quantile, q), 2)
#>       abono_sin_riego abono_con_riego interaccion
#> 2.5%             0.16            0.95        0.11
#> 50%              0.64            1.43        0.79
#> 97.5%            1.12            1.90        1.47
mean(B[, "abono:riego"] > 0)
#> 0.98745
# ganancia por hectárea: la tonelada se vende a 300; abonar cuesta 150 y regar, 200
gana <- cbind(abono = 300 * B[, "abono"] - 150,
              riego = 300 * B[, "riego"] - 200,
              ambos = 300 * (B[, "abono"] + B[, "riego"] + B[, "abono:riego"]) - 350)
round(colMeans(gana))
#> abono riego ambos
#>    41  -123   157
round(colMeans(gana < 0), 2)   # probabilidad de perder plata
#> abono riego ambos
#>  0.28  0.95  0.02
```

<details>
<summary>🐍 Lo mismo en Python</summary>

```python
# los mismos datos que simuló R: 6 parcelas por combinación
y = np.array([4.749, 5.073, 4.666, 5.638, 5.132, 4.672, 5.595, 5.695, 5.630, 5.278, 6.005, 5.556,
              5.052, 4.414, 5.750, 5.282, 5.294, 5.678, 6.928, 6.838, 6.968, 6.913, 6.630, 5.804])
abono = np.tile(np.repeat([0, 1], 6), 2); riego = np.repeat([0, 1], 12)
_, A, R, AR = posterior(np.column_stack([np.ones(24), abono, riego, abono*riego]), y).T
efectos = pd.DataFrame({'abono_sin_riego': A, 'abono_con_riego': A + AR, 'interaccion': AR})
print(efectos.quantile(q).round(2).to_string())
print((AR > 0).mean().round(5))
# ganancia por hectárea: la tonelada se vende a 300; abonar cuesta 150 y regar, 200
gana = pd.DataFrame({'abono': 300*A - 150, 'riego': 300*R - 200, 'ambos': 300*(A + R + AR) - 350})
print(gana.mean().round().to_dict())
print((gana < 0).mean().round(2).to_dict())   # probabilidad de perder plata
#>        abono_sin_riego  abono_con_riego  interaccion
#> 0.025             0.16             0.96         0.12
#> 0.500             0.64             1.44         0.80
#> 0.975             1.12             1.91         1.48
#> 0.98915
#> {'abono': 42.0, 'riego': -124.0, 'ambos': 157.0}
#> {'abono': 0.27, 'riego': 0.96, 'ambos': 0.02}
```

</details>

- **El abono rinde más si hay riego:** 1,43 toneladas contra 0,64. La probabilidad de que se potencien es 0,99.
- **La decisión es hacer las dos cosas:** se esperan 157 por hectárea, con 2 % de probabilidad de perder.

**Probar un factor a la vez te habría engañado.** El riego solo pierde 123, así que lo descartarías, y te quedarías con el abono solo, que gana 41.

## 4. Medir de a pocos, y elegir la siguiente

Buscas la dosis de un insecticida que mata a la mitad de los insectos (DL50). Tienes 20 insectos y los pruebas de uno en uno. ¿Qué dosis le das al siguiente?

**Priori:** uniforme sobre una rejilla de 41 valores de DL50 y 5 pendientes. Después de cada insecto se actualiza la posterior y se elige la dosis **de la que esperas aprender más**, como propuso Lindley en 1956.

```r
dosis <- seq(0, 10, 0.5)
g <- expand.grid(d50 = seq(0, 10, 0.25), pend = c(0.5, 1, 1.5, 2, 3))   # priori uniforme
P <- plogis(outer(1:nrow(g), dosis, function(i, x) g$pend[i] * (x - g$d50[i])))
H <- function(p) { p <- pmin(pmax(p, 1e-12), 1 - 1e-12); -p * log(p) - (1 - p) * log(1 - p) }
HP <- H(P)
ensayo <- function(elegir, d50 = 6.5, pend = 1.5, N = 20) {
  w <- rep(1 / nrow(g), nrow(g)); usadas <- numeric(N)
  for (i in 1:N) {
    j <- elegir(w, i); usadas[i] <- dosis[j]
    y <- rbinom(1, 1, plogis(pend * (dosis[j] - d50)))
    w <- w * (if (y == 1) P[, j] else 1 - P[, j]); w <- w / sum(w)
  }
  m <- sum(w * g$d50); list(m = m, de = sqrt(sum(w * (g$d50 - m)^2)), usadas = usadas)
}
# elige la dosis con más información esperada (Lindley)
informa <- function(w, i) which.max(H(colSums(w * P)) - colSums(w * HP)) 
# reparte las 20 dosis de forma pareja
pareja  <- function(w, i) round(seq(1, length(dosis), length.out = 20))[i]
set.seed(1)
ensayo(informa)$usadas[1:10]   # las primeras 10 dosis que elige
#> 5.0 7.5 6.0 7.0 8.0 7.5 8.5 8.5 6.5 5.5
repite <- function(e) {
  r <- replicate(500, unlist(ensayo(e)[c("m", "de")]))
  round(c(error = mean(abs(r["m", ] - 6.5)), de_posterior = mean(r["de", ])), 2)
}
repite(pareja)
#> error 0.50 | de_posterior 0.65
repite(informa)
#> error 0.33 | de_posterior 0.48
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
from scipy.special import expit
dosis = np.arange(0, 10.5, 0.5)
d50, pend = [v.ravel() for v in np.meshgrid(np.arange(0, 10.25, 0.25), [0.5, 1, 1.5, 2, 3])]   # priori uniforme
P = expit(pend[:, None]*(dosis - d50[:, None]))
def H(p):
    p = np.clip(p, 1e-12, 1 - 1e-12)
    return -p*np.log(p) - (1 - p)*np.log(1 - p)
HP = H(P)
def ensayo(elegir, real=6.5, N=20):
    w = np.full(len(d50), 1/len(d50)); usadas = []
    for i in range(N):
        j = elegir(w, i); usadas.append(dosis[j])
        y = rng.uniform() < expit(1.5*(dosis[j] - real))
        w = w*(P[:, j] if y else 1 - P[:, j]); w = w/w.sum()
    m = w @ d50
    return m, np.sqrt(w @ (d50 - m)**2), usadas
informa = lambda w, i: (H(w @ P) - w @ HP).argmax()      # la dosis con más información esperada (Lindley)
orden = np.linspace(0, len(dosis) - 1, 20).round().astype(int)
pareja = lambda w, i: orden[i]                           # reparte las 20 dosis de forma pareja
print(*ensayo(informa)[2][:10])                          # las primeras 10 dosis que elige
for nombre, e in [('pareja', pareja), ('informa', informa)]:
    r = np.array([ensayo(e)[:2] for _ in range(500)])
    print(nombre, '| error', abs(r[:, 0] - 6.5).mean().round(2), '| de_posterior', r[:, 1].mean().round(2))
#> 5.0 7.5 6.0 7.0 6.0 7.0 6.0 5.0 7.0 5.0
#> pareja | error 0.53 | de_posterior 0.64
#> informa | error 0.31 | de_posterior 0.48
```

</details>

El diseño adaptado deja de gastar insectos en dosis muy bajas o muy altas, donde ya se sabe qué pasará. Con los mismos 20 insectos, el error promedio baja de 0,50 a **0,33**.

Se simuló con una sola DL50 verdadera (6,5). Para un estudio real habría que repetirlo con otros valores.

## Límites de esta página

- **Los casos 2 y 3 usan prioris que casi no informan.** Con pocos datos, un análisis clásico daría intervalos muy parecidos. Lo que Bayes agrega es la probabilidad de que cada opción sea la mejor y la ganancia esperada. Con ensayos de años anteriores se podría poner una priori mejor.
- **Bayes no reemplaza el buen diseño.** Sortear, repetir y formar bloques hace falta igual.
- De los papers de la tabla se leyó parte del resumen de tres (Besag, Theobald y Rubin). De los dos de Lindley solo se comprobó que existen.

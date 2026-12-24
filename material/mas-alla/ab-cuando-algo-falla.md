# Cuando la prueba A/B no sale como esperabas

La [página anterior](bayes-experimentos-no-parametrica.md#2-pruebas-ab) resuelve una prueba A/B donde todo sale bien. Aquí va lo demás: qué hacer cuando algo falla, cuando no hubo experimento y cuándo sirve probar con datos pasados (*backtesting*).

<picture>
<source media="(max-width: 600px)" srcset="../../assets/ab-celular.svg">
<img src="../../assets/ab.svg" width="100%" alt="Seis situaciones en que una prueba A/B no sale como se esperaba, con qué revisar y qué hacer en cada una">
</picture>

**Todo se resuelve con enfoque bayesiano:** en cada caso se dice la priori, se obtiene la posterior o la predictiva, y con ella se decide. No hay valores p.

**Bayes no arregla un experimento mal hecho.** Repartir al azar y registrar bien es diseño, y hace falta con cualquier enfoque. Si el reparto está roto, Bayes entrega una posterior muy segura y equivocada. Por eso la primera fila se revisa siempre, antes de mirar el resultado.

| Qué pasó | Qué pone Bayes | Para estudiarlo |
|---|---|---|
| El reparto salió mal | la probabilidad de que esté roto; arreglarlo es diseño | [caso 1](#1-se-rompió-el-reparto) · tema 8.11 · ◇ Fabijan y otros (2019), [*Diagnosing Sample Ratio Mismatch*](https://doi.org/10.1145/3292500.3330722) |
| Pocos datos o un resultado dudoso | priori con pruebas pasadas y pérdida esperada | [caso 2](#2-pocos-datos-y-un-resultado-dudoso) · temas 8.10, 3.3 y 4.1 del [mapa](README.md) |
| Lanzaste a todos | la predictiva de lo que habría pasado sin el cambio | [caso 3](#3-lanzaste-a-todos-sin-grupo-de-control) · temas 8.13 y 10.2 · Brodersen y otros (2015), [*Inferring causal impact*](https://doi.org/10.1214/14-aoas788) |
| Un grupo afecta al otro, no usan lo asignado o faltan resultados | un modelo con todo eso como incógnitas | temas 8.12 y 3.6 · Ohnishi y Sabbaghi (2024), [*Bayesian Analysis*](https://doi.org/10.1214/22-ba1347) |
| El efecto cambia con los días | un efecto que se actualiza cada día | tema 10.2 |
| Nunca hubo reparto al azar | una posterior del efecto, que depende de supuestos sin comprobar | tema 5.13 · Li, Ding y Mealli (2023), [*Bayesian causal inference: a critical review*](https://doi.org/10.1098/rsta.2022.0153) |

**◇** marca un paper de apoyo, que no propone un método bayesiano ([Cómo leer](../00-curso/como-leer.md)). Todos los datos de los ejemplos son inventados.

## 1. ¿Se rompió el reparto?

Planeaste mitad y mitad, y de 10 000 personas llegaron 5300 a A y 4700 a B. Parece poca diferencia. ¿Es azar?

**Priori:** 1 de cada 100 repartos sale mal. Si salió mal, la proporción puede ser cualquiera: $\theta \sim Beta(1,1)$. Si no, $\theta = 0.5$.

```r
yA <- 5300; yB <- 4700; n <- yA + yB
# H0: theta = 0.5;  H1: theta ~ Beta(1, 1)
lfb <- lbeta(1 + yA, 1 + yB) - n * log(0.5)
exp(lfb)                                # factor de Bayes a favor de H1
#> 830313.5
priori <- 0.01                          # 1 de cada 100 repartos sale mal
1 / (1 + (1 - priori) / priori * exp(-lfb))  # P(reparto roto | datos)
#> 0.9998808
round(qbeta(c(0.025, 0.975), 1 + yA, 1 + yB), 3)
#> 0.52 0.54
```

<details>
<summary>🐍 Lo mismo en Python</summary>

```python
import numpy as np
from scipy import stats
from scipy.special import betaln
yA, yB = 5300, 4700; n = yA + yB
# H0: theta = 0.5;  H1: theta ~ Beta(1, 1)
lfb = betaln(1 + yA, 1 + yB) - n*np.log(0.5)
print(np.exp(lfb).round(1))                                          # factor de Bayes a favor de H1
priori = 0.01                                                        # 1 de cada 100 repartos sale mal
print((1/(1 + (1 - priori)/priori*np.exp(-lfb))).round(7))           # P(reparto roto | datos)
print(stats.beta.ppf([0.025, 0.975], 1 + yA, 1 + yB).round(3))
#> 830313.5
#> 0.9998808
#> [0.52 0.54]
```

</details>

**Casi seguro está roto:** la probabilidad pasó de 1 % a 99,99 %. No sirve corregir los números. Algo decidió quién quedó en cada grupo (un error de registro, un filtro, una página que carga lento), y ese algo también puede cambiar la conversión.

## 2. Pocos datos y un resultado dudoso

Con A compraron 20 de 200, y con B, 30 de 200. ¡Cinco puntos más! ¿Lanzas B?

**Priori:** la da tu propia historia. En 30 pruebas pasadas, los efectos fueron chicos. De ellas sale $\delta \sim N(m_0,\ t_0^2)$, descontando el ruido de cada prueba. Después es la normal con normal del capítulo 2.

```r
# 30 pruebas pasadas: diferencia B - A en puntos porcentuales y su error estándar
set.seed(1)
ee <- runif(30, 0.3, 0.6)
pasadas <- rnorm(30, rnorm(30, 0.2, 0.8), ee)
m0 <- mean(pasadas); t0 <- sqrt(var(pasadas) - mean(ee^2))
round(c(m0, t0), 2)
#> 0.33 0.82
# prueba nueva: 20 de 200 con A y 30 de 200 con B
pA <- 20 / 200; pB <- 30 / 200
d <- 100 * (pB - pA); s <- 100 * sqrt(pA * (1 - pA) / 200 + pB * (1 - pB) / 200)
round(c(d, s), 2)
#> 5.00 3.30
resumen <- function(m, v) {
  set.seed(1); x <- rnorm(100000, m, sqrt(v))
  round(c(efecto = m, qnorm(c(0.025, 0.975), m, sqrt(v)), P_B_mejor = mean(x > 0),
          pierdo_si_B = mean(pmax(-x, 0)), pierdo_si_A = mean(pmax(x, 0))), 2)
}
# priori plana: como si no supieras nada
resumen(d, s^2)
#> efecto 5.00 | intervalo -1.46 a 11.46 | P_B_mejor 0.93 | pierdo_si_B 0.10 | pierdo_si_A 5.09
# priori N(m0, t0^2), aprendida de las pruebas pasadas
v1 <- 1 / (1 / t0^2 + 1 / s^2)
resumen(v1 * (m0 / t0^2 + d / s^2), v1)
#> efecto 0.60 | intervalo -0.96 a 2.16 | P_B_mejor 0.77 | pierdo_si_B 0.11 | pierdo_si_A 0.71
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
# las mismas 30 pruebas pasadas que simuló R: diferencia B - A en puntos y su error estándar
pasadas = np.array([-0.105, 0.337, 1.318, 0.793, 0.993, 1.162, 0.469, 0.430, -1.943, 1.152, 0.872, -0.054, -1.505, 0.054, 0.463,
                    2.366, 0.098, 0.922, 0.169, -1.298, -0.022, -0.772, 0.879, 1.132, 1.636, 0.266, -0.219, 1.011, 0.121, -0.855])
ee = np.array([0.380, 0.412, 0.472, 0.572, 0.361, 0.570, 0.583, 0.498, 0.489, 0.319, 0.362, 0.353, 0.506, 0.415, 0.531,
               0.449, 0.515, 0.598, 0.414, 0.533, 0.580, 0.364, 0.496, 0.338, 0.380, 0.416, 0.304, 0.415, 0.561, 0.402])
m0 = pasadas.mean(); t0 = np.sqrt(pasadas.var(ddof=1) - (ee**2).mean())
print(m0.round(2), t0.round(2))
# prueba nueva: 20 de 200 con A y 30 de 200 con B
pA, pB = 20/200, 30/200
d = 100*(pB - pA); s = 100*np.sqrt(pA*(1 - pA)/200 + pB*(1 - pB)/200)
print(round(d, 2), s.round(2))
def resumen(m, v):
    F = stats.norm(m, np.sqrt(v))
    x = F.rvs(100000, random_state=np.random.default_rng(1))
    li, ls = F.ppf([0.025, 0.975])
    print(f'efecto {m:.2f} | intervalo {li:.2f} a {ls:.2f} | P_B_mejor {F.sf(0):.2f} | '
          f'pierdo_si_B {(-x).clip(0).mean():.2f} | pierdo_si_A {x.clip(0).mean():.2f}')
resumen(d, s**2)                              # priori plana: como si no supieras nada
v1 = 1/(1/t0**2 + 1/s**2)
resumen(v1*(m0/t0**2 + d/s**2), v1)           # priori N(m0, t0^2), aprendida de las pruebas pasadas
#> 0.33 0.82
#> 5.0 3.3
#> efecto 5.00 | intervalo -1.46 a 11.46 | P_B_mejor 0.94 | pierdo_si_B 0.09 | pierdo_si_A 5.08
#> efecto 0.60 | intervalo -0.96 a 2.16 | P_B_mejor 0.77 | pierdo_si_B 0.10 | pierdo_si_A 0.70
```

</details>

| | Priori plana | Priori de tus pruebas |
|---|---|---|
| Mejora que esperas con B | 5,0 puntos | **0,6 puntos** |
| P(B mejor que A) | 0,93 | **0,77** |

Los cinco puntos eran casi todo ruido: ninguna prueba pasada hacía creíble una mejora así con solo 200 personas por grupo.

**¿Qué decides?** Lo que cuesta equivocarse, como en el capítulo 4:

- **Si cambiar es gratis, lanza B.** Si te equivocas con B pierdes 0,11 puntos en promedio; quedándote con A, 0,71.
- **Si cambiar cuesta lo que vale 1 punto, quédate con A:** esperas ganar 0,6 y pagarías 1. Con la priori plana habrías lanzado, esperando ganar 5.

**Aquí la priori cambia la decisión.** Es la mayor ventaja de Bayes con pocos datos, y también su riesgo: si tus pruebas pasadas no se parecen a la nueva, la corrige de más.

Sacar la priori de los datos pasados se llama Bayes empírico (tema 3.3). El modelo jerárquico (3.4) hace lo mismo y suma la duda sobre $m_0$ y $t_0$.

## 3. Lanzaste a todos, sin grupo de control

El cambio salió en toda una ciudad el día 61. Hay otra ciudad parecida que no lo recibió. La idea es usarla para predecir **qué habría pasado sin el cambio** y restar. Es la predictiva de la regresión del capítulo 5.

**Priori:** la no informativa, $p(\beta, \sigma^2) \propto 1/\sigma^2$, porque los 60 días previos ya dicen bastante.

```r
set.seed(1)
dia <- 1:80; antes <- dia <= 60
# x: ciudad sin el cambio; y: ciudad con el cambio desde el día 61 (efecto real: 10)
x <- 100 + 0.3 * dia + 8 * sin(2 * pi * dia / 7) + rnorm(80, 0, 3)
y <- 20 + 0.8 * x + rnorm(80, 0, 4) + ifelse(antes, 0, 10)
# simula la posterior de (beta, sigma) y luego la predictiva sin el cambio
efecto <- function(y, x, fit, pred, S = 10000) {
  X <- cbind(1, x[fit]); V <- solve(t(X) %*% X); b <- drop(V %*% t(X) %*% y[fit])
  gl <- sum(fit) - 2; s2 <- sum((y[fit] - X %*% b)^2) / gl
  sig <- sqrt(gl * s2 / rchisq(S, gl))
  B <- b + t(chol(V)) %*% matrix(rnorm(2 * S), 2) %*% diag(sig)
  sin <- cbind(1, x[pred]) %*% B + matrix(rnorm(sum(pred) * S), sum(pred)) %*% diag(sig)
  colMeans(y[pred] - sin)
}
q <- c(0.025, 0.5, 0.975)
# comparar antes y después, sin más
mean(y[!antes]) - mean(y[antes])
#> 17.90143
# qué habría pasado sin el cambio
round(quantile(efecto(y, x, antes, !antes, 4000), q), 1)
#> 7.6 9.6 11.6
# prueba falsa: fingir que el cambio fue el día 41
round(quantile(efecto(y, x, dia <= 40, dia > 40 & antes, 4000), q), 1)
#> -2.9 -0.5 1.9
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
rng = np.random.default_rng(1)
dia = np.arange(1, 81); antes = dia <= 60
# x: ciudad sin el cambio; y: ciudad con el cambio desde el día 61 (efecto real: 10)
x = 100 + 0.3*dia + 8*np.sin(2*np.pi*dia/7) + rng.normal(0, 3, 80)
y = 20 + 0.8*x + rng.normal(0, 4, 80) + np.where(antes, 0, 10)
# simula la posterior de (beta, sigma) y luego la predictiva sin el cambio
def efecto(y, x, fit, pred, S=4000):
    X = np.column_stack([np.ones(80), x]); V = np.linalg.inv(X[fit].T @ X[fit]); b = V @ X[fit].T @ y[fit]
    sc = ((y[fit] - X[fit] @ b)**2).sum()
    sig = np.sqrt(sc/rng.chisquare(fit.sum() - 2, S))[:, None]
    B = b + sig*rng.multivariate_normal([0, 0], V, S)
    sin = B @ X[pred].T + sig*rng.standard_normal((S, pred.sum()))
    return np.quantile((y[pred] - sin).mean(axis=1), [0.025, 0.5, 0.975]).round(1)
print((y[~antes].mean() - y[antes].mean()).round(2))      # comparar antes y después, sin más
print(efecto(y, x, antes, ~antes))                        # qué habría pasado sin el cambio
print(efecto(y, x, dia <= 40, (dia > 40) & antes))        # prueba falsa: fingir que el cambio fue el día 41
#> 18.95
#> [ 7.9 10.4 12.7]
#> [-3.3 -1.   1.4]
```

</details>

- **Comparar antes y después da 17,9**, casi el doble del efecto real. Las ventas ya venían creciendo solas.
- **Con la otra ciudad sale 9,6.** Con 95 % de probabilidad, el efecto está entre 7,6 y 11,6. El efecto real, 10, queda dentro.
- **La prueba falsa da cerca de cero**, como debe ser. Si diera un efecto donde no hubo nada, el método no sería confiable.

Esto funciona **si el cambio no afectó a la otra ciudad** y si la relación entre las dos se habría mantenido. Los datos no pueden probar eso. El paquete `CausalImpact` (Brodersen) hace lo mismo con un modelo mejor, que admite tendencia y estacionalidad.

## 4. Backtesting: probar con el pasado

Se usa la misma palabra para tres cosas:

| Qué pruebas | Cómo | Cuidado |
|---|---|---|
| **un pronóstico** | entrenas hasta un mes, predices el siguiente, y repites | nunca usar datos del futuro. Bürkner y otros (2020), [*leave-future-out*](https://doi.org/10.1080/00949655.2020.1783262) |
| **una decisión** | «¿qué habría pasado si mostraba B?» | hace falta que antes se haya mostrado algo al azar. ◇ Li y otros (2011), [*Unbiased offline evaluation*](https://doi.org/10.1145/1935826.1935878) |
| **tu método de A/B** | lo corres con A contra A y cuentas los falsos ganadores | es la [simulación de mirar 20 veces](bayes-experimentos-no-parametrica.md#puedo-mirar-antes-de-terminar) |

### Ejemplo: ¿qué pronóstico es más confiable?

Son 120 meses de ventas. Desde el mes 36, cada modelo actualiza su posterior con el pasado y entrega la **predictiva** del mes siguiente. Se comparan dos: una recta con todo el pasado, y el último mes más un cambio promedio.

**Prioris:** normal para los coeficientes y gamma inversa para la varianza, con media 9 (un error típico de 3). En la recta, el nivel se centra en 100 y la pendiente en 0; en el otro modelo, el cambio promedio se centra en 0. Con ellas la predictiva es una t, sin MCMC.

```r
# regresión con priori normal-gamma inversa: devuelve la t de la predictiva
predictiva <- function(X, y, x1, m0, V0, a0 = 2, b0 = 9) {
  P0 <- solve(V0); Vn <- solve(P0 + t(X) %*% X); mn <- Vn %*% (P0 %*% m0 + t(X) %*% y)
  an <- a0 + length(y) / 2
  bn <- b0 + drop(sum(y^2) + t(m0) %*% P0 %*% m0 - t(mn) %*% solve(Vn) %*% mn) / 2
  c(centro = drop(x1 %*% mn), escala = sqrt(bn / an * drop(1 + x1 %*% Vn %*% x1)), gl = 2 * an)
}
puntaje <- function(p, real) {
  z <- (real - p[["centro"]]) / p[["escala"]]
  c(error = abs(real - p[["centro"]]), dentro = abs(z) < qt(0.90, p[["gl"]]),
    logdens = dt(z, p[["gl"]], log = TRUE) - log(p[["escala"]]))
}
set.seed(1)
ventas <- 100 + cumsum(rnorm(120, 0.5, 3))
recta <- ultimo <- NULL
for (m in 36:119) {
  v <- ventas[1:m]
  p1 <- predictiva(cbind(1, 1:m), v, c(1, m + 1), c(100, 0), diag(c(100, 1)))
  p2 <- predictiva(matrix(1, m - 1), diff(v), 1, 0, matrix(1))
  recta  <- rbind(recta,  puntaje(p1, ventas[m + 1]))
  ultimo <- rbind(ultimo, puntaje(p2, ventas[m + 1] - v[m]))
}
round(rbind(recta = colMeans(recta), ultimo = colMeans(ultimo)), 2)
#>        error dentro logdens
#> recta   3.79   0.73   -2.99
#> ultimo  2.13   0.81   -2.39
sum(ultimo[, "logdens"]) - sum(recta[, "logdens"])
#> 50.61674
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
# regresión con priori normal-gamma inversa: la t de la predictiva
def predictiva(X, y, x1, m0, V0, a0=2, b0=9):
    P0 = np.linalg.inv(V0); Pn = P0 + X.T @ X; Vn = np.linalg.inv(Pn); mn = Vn @ (P0 @ m0 + X.T @ y)
    an = a0 + len(y)/2
    bn = b0 + (y @ y + m0 @ P0 @ m0 - mn @ Pn @ mn)/2
    return stats.t(2*an, x1 @ mn, np.sqrt(bn/an*(1 + x1 @ Vn @ x1)))
def puntaje(p, real):   # error, ¿dentro del intervalo de 80 %?, log de la densidad
    return abs(real - p.mean()), 0.10 < p.cdf(real) < 0.90, p.logpdf(real)
rng = np.random.default_rng(1)
ventas = 100 + rng.normal(0.5, 3, 120).cumsum()
recta, ultimo = [], []
for m in range(36, 120):
    v = ventas[:m]; t = np.arange(1, m + 1)
    p1 = predictiva(np.column_stack([np.ones(m), t]), v, np.array([1, m + 1]), np.array([100, 0]), np.diag([100, 1]))
    p2 = predictiva(np.ones((m - 1, 1)), np.diff(v), np.ones(1), np.zeros(1), np.eye(1))
    recta.append(puntaje(p1, ventas[m]))
    ultimo.append(puntaje(p2, ventas[m] - v[-1]))
recta, ultimo = np.array(recta), np.array(ultimo)
print('recta ', recta.mean(axis=0).round(2))        # error, dentro, logdens
print('ultimo', ultimo.mean(axis=0).round(2))
print((ultimo[:, 2] - recta[:, 2]).sum().round(1))
#> recta  [ 2.93  0.77 -2.7 ]
#> ultimo [ 1.94  0.83 -2.32]
#> 31.8
```

</details>

- **Error:** la recta falla por 3,8 en promedio, y el segundo modelo, por 2,1.
- **Calibración:** el intervalo predictivo de 80 % debería acertar 8 de cada 10 veces. La recta acierta 73 %, y el segundo, 81 %.
- **Densidad predictiva** (`logdens`): cuánta probabilidad le daba el modelo a lo que de verdad pasó. Es la medida bayesiana, y premia acertar sin exagerar la seguridad. El segundo gana por 50,6 en logaritmo, una ventaja enorme.

Esa diferencia es un **factor de Bayes en logaritmo**, calculado desde el mes 37 y usando los primeros 36 para aprender. Así se une el backtesting con el capítulo 4.

**Un buen backtest no demuestra una causa.** Dice que predices bien mientras todo siga igual. Para saber si un cambio *provoca* algo, el experimento sigue siendo lo mejor.

## Límites de esta página

- Los ejemplos son versiones sencillas. Con datos reales, los días seguidos se parecen entre sí, y los intervalos del tercer caso saldrían demasiado cortos.
- De los papers se leyó el resumen, salvo el de Fabijan, del que solo se comprobó que existe.

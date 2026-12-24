# JAGS: escribir el modelo y dejar que simule

## Antes de empezar

### 1. Mapa del tema

![Mapa del tema: las etapas del profesor se escriben como líneas del modelo, JAGS elige cómo simular y al final se revisa y se resume](diagramas/jags-mapa.svg)

**La idea en una frase:** escribes la fundamental y la priori, y JAGS arma la posterior y la simula.

| Parte | Pregunta | Parte de lo que ya viste |
|---|---|---|
| Del cuaderno al modelo | ¿cómo se escribe? | las etapas del profesor |
| El primer modelo | ¿funciona? | Ejemplo 25 (6c), ya resuelto con rechazo y Metropolis |
| Predecir | ¿y una observación nueva? | Ejemplo 15 (3b), ya resuelto con Gibbs |
| Lo que JAGS no avisa | ¿qué puede salir mal? | práctica 6, pregunta 6 |
| Ejercicios | ¿y en otros problemas? | binomial, exponencial, normal y regresión |

**Más allá del curso.** El profesor no usa JAGS: todo este tema es extra. Conviene leer antes [MCMC: Metropolis y Gibbs](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-mcmc.html), porque aquí se usan R-hat y el tamaño efectivo sin volver a explicarlos.

**JAGS** significa en inglés *otro muestreador de Gibbs* (*Just Another Gibbs Sampler*). Su lenguaje es casi el de BUGS y WinBUGS, así que los libros que usan esos programas también sirven.

### 2. Instalar

Son dos piezas: el programa JAGS y el paquete de R que lo llama.

| Sistema | Qué hacer |
|---|---|
| Windows y Mac | instalar [JAGS](https://sourceforge.net/projects/mcmc-jags/files/) y, en R, `install.packages("rjags")` |
| Ubuntu | `sudo apt install jags r-cran-rjags` |

Si `library(rjags)` dice que no encuentra JAGS, falta la primera pieza. Lo de aquí se corrió con JAGS 4.3.2.

## Del cuaderno al modelo

### 3. Cada etapa es una línea

Es el Ejemplo 25: incendios por semana, con priori Rayleigh.

| Etapa | En el cuaderno | En JAGS |
|---|---|---|
| Fundamental | $\fu{y_i\mid\theta\sim\mathcal P(\theta)}$ | `y[i] ~ dpois(theta)` |
| Verosimilitud | $\ve{\prod_{i=1}^nf(y_i\mid\theta)}$ | `for (i in 1:n){ … }` |
| A priori | $\ap{\theta\sim\text{Rayleigh}(2)}$ | `theta ~ dweib(2, 1/8)` |
| Posterior | $\po{k\,f(\y\mid\theta)\,f(\theta)}$ | **no se escribe** |
| Predictiva | $\pr{\tilde y\mid\y}$ | `nueva ~ dpois(theta)` |

La posterior es el producto que JAGS arma solo. Por eso no hay $k$, ni condicionales, ni tamaño de salto.

**Dos símbolos que no son lo mismo:**

- `~` se lee «se distribuye como». Es para lo que tiene distribución: datos y parámetros.
- `<-` es «se calcula como». Es para lo que sale de una cuenta: `h <- sqrt(theta)`.

**No es un programa, es una descripción.** JAGS no ejecuta las líneas de arriba abajo, así que su orden no importa ([Kruschke, p. 199](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA199)). Tampoco se puede dar dos valores a lo mismo: `x <- x + 1` es un error.

### 4. Las distribuciones: cuidado con los parámetros

⚠️ Aquí está el error más común. JAGS no siempre usa los mismos parámetros que el curso, ni que R.

| Curso | JAGS | Qué cambia |
|---|---|---|
| $\mathcal N(\mu,\sigma^2)$ | `dnorm(mu, tau)` | **la precisión:** $\tau=1/\sigma^2$ |
| $\mathcal{BI}(n,\theta)$ | `dbin(theta, n)` | el orden |
| $t_\nu(\mu,\sigma^2)$ | `dt(mu, tau, nu)` | la precisión y el orden |
| $\mathcal P(\theta)$ | `dpois(theta)` | nada |
| $\mathcal E(\theta)$ | `dexp(theta)` | nada: $\theta$ es la tasa |
| $\mathcal G(\alpha,\beta)$ | `dgamma(alpha, beta)` | nada: $\beta$ es la tasa |
| $\mathcal{BE}(\alpha,\beta)$ | `dbeta(alpha, beta)` | nada |
| $\mathcal U(a,b)$ | `dunif(a, b)` | nada |

**Tres que no están con su nombre:**

- **Gamma inversa.** Se le pone una gamma a la precisión: si $\tau\sim\mathcal G(\alpha,\beta)$, entonces $\sigma^2=\frac1\tau\sim\mathcal{GI}(\alpha,\beta)$.
- **Cauchy(0, 1).** Es una t con 1 grado de libertad: `dt(0, 1, 1)`.
- **Rayleigh.** Es una Weibull de forma 2. JAGS la escribe $v\lambda\theta^{v-1}e^{-\lambda\theta^v}$. Comparamos con la del enunciado:

$$\begin{gathered}\ap{\frac{\theta}{\sigma^2}\,e^{-\theta^2/(2\sigma^2)}}=2\lambda\,\theta\,e^{-\lambda\theta^2}\\\text{con }\lambda=\frac1{2\sigma^2}\end{gathered}$$

Con $\sigma=2$, $\lambda=\frac18$: por eso `dweib(2, 1/8)`.

**Las prioris no informativas** impropias, como $f(\mu)\propto1$, no existen en JAGS: toda priori debe ser una distribución. Se usa una muy extendida, como `dnorm(0, 1.0E-6)`, que tiene varianza un millón.

## El primer modelo

### 5. El Ejemplo 25 en JAGS

> **Enunciado** (diapositivas del capítulo 6, Ejemplo 25; la pregunta 2 está adaptada)
>
> El número de incendios semanales tiene distribución de Poisson con parámetro $\theta$, cuya priori es Rayleigh con $\sigma=2$. En cinco semanas hubo dos incendios. **1.** Escribir el modelo. **2.** Estimar $h(\theta)=\sqrt\theta$ con JAGS.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
= Rayleigh(σ), la del enunciado @ \begin{gathered}\ap{f(\theta)=\frac{\theta}{\sigma^2}\,e^{-\theta^2/(2\sigma^2)}}\\\ap{\theta>0}\end{gathered}
~ El profesor no dio código de JAGS. Lo nuevo está explicado renglón por renglón.
:::

> **💡 Pistas**
>
> - El enunciado da el total, no cada semana. Con Poisson, solo importan $n$ y $\sum y_i$: cualquier reparto que sume 2 da la misma posterior.
> - La Rayleigh con $\sigma=2$ es `dweib(2, 1/8)`.
> - $h$ se calcula a partir de $\theta$: ¿`~` o `<-`?

**Solución**

**Variable:** $y$: número de incendios por semana, $n=5$, $\sum y_i=2$. **Dominio:** $y\in\{0,1,2,\dots\}$

:::paso p Paso 1. Qué posterior va a simular
? para saber después si acertó.
+ Verosimilitud por priori, como en el Ejemplo 25
$$\boxed{\po{f(\theta\mid\y)\propto\theta^3\,e^{-5\theta-\theta^2/8}}}$$
+ JAGS no necesita este paso. Nosotros sí, para comprobar
:::

:::paso n Paso 2. Escribir el modelo
? una línea por etapa.

```r
modelo <- "model{
  for (i in 1:n){
    y[i] ~ dpois(theta)       # fundamental, una vez por dato: verosimilitud
  }
  theta ~ dweib(2, 1/8)       # a priori: Rayleigh con sigma = 2
  h <- sqrt(theta)            # lo que se quiere estimar
}"
datos <- list(y = c(1, 0, 1, 0, 0), n = 5)
```
```python
import arviz as az
import numpy as np
import pymc as pm                                    # hace en Python lo que JAGS hace desde R
with pm.Model() as modelo:
    theta = pm.Weibull('theta', alpha=2, beta=np.sqrt(8))    # a priori: Rayleigh con sigma = 2
    pm.Poisson('y', theta, observed=[1, 0, 1, 0, 0])         # fundamental de todos los datos a la vez
    pm.Deterministic('h', np.sqrt(theta))                    # lo que se quiere estimar
```
:::

:::paso r Paso 3. Simular
? 4 cadenas desde inicios alejados.
+ `jags.model` arma el modelo, `update` descarta el calentamiento y `coda.samples` guarda los valores

```r
library(rjags)
inicio <- function(c) list(theta = c(0.1, 1, 3, 5)[c],
                           .RNG.name = "base::Mersenne-Twister", .RNG.seed = 500 + c)
m <- jags.model(textConnection(modelo), data = datos, inits = lapply(1:4, inicio),
                n.chains = 4, quiet = TRUE)
update(m, 1000, progress.bar = "none")
sim <- coda.samples(m, c("theta", "h"), n.iter = 10000, progress.bar = "none")
```
```python
with modelo:
    sim = pm.sample(4000, tune=1000, chains=4, random_seed=500, progressbar=False)   # tune: los pasos que se descartan
```
+ La semilla de JAGS va en `.RNG.seed`: `set.seed` no la controla
:::

:::paso r Paso 4. Revisar y resumir
? primero R-hat y tamaño efectivo, después el resultado.

```r
round(gelman.diag(sim)$psrf[, 1], 3)      # R-hat
round(effectiveSize(sim))                 # tamaño efectivo
x <- as.matrix(sim)                       # las 4 cadenas juntas
round(mean(x[, "h"]), 4)
round(sd(x[, "h"])/sqrt(effectiveSize(sim)["h"]), 4)   # error de simulación
#>     h theta
#>     1     1
#>     h theta
#> 19534 17527
#> [1] 0.8505
#>      h
#> 0.0015
```
```python
post = sim.posterior
h = post['h'].values.ravel()                          # las 4 cadenas juntas
ess = float(az.ess(post['h'].values))
print(round(float(az.rhat(post['h'].values)), 3), round(ess))        # R-hat y tamaño efectivo
print(h.mean().round(4), (h.std(ddof=1)/np.sqrt(ess)).round(4))      # media y error de simulación
#> 1.001 5302
#> 0.8472 0.003
```
$$\boxed{\bar h=0.8505}$$
:::

:::paso n Paso 5. Comparar
? el mismo número, por cuatro caminos.
+ Exacto con `integrate`: 0.8481. Rechazo: 0.8461. Metropolis: 0.8438. JAGS: 0.8505
+ La diferencia de JAGS con el exacto es de 1.6 errores de simulación: cabe por azar. Se repitió con otras 60 semillas y el promedio dio 0.8474, con error 0.0004
:::

**Qué significa:** el modelo tiene 4 líneas, y ya no hubo que elegir envolvente, $m$ ni salto. A cambio, hay que confiar en que se escribió bien.

### 6. Una función para no repetir

Los pasos 3 y 4 son siempre iguales. Se guardan en una función, que se usa en todo lo que sigue:

```r
library(rjags)
correr <- function(modelo, datos, ver, inicios = NULL, N = 10000){
  ini <- lapply(1:4, function(c) c(if (!is.null(inicios)) inicios(c),
           list(.RNG.name = "base::Mersenne-Twister", .RNG.seed = 500 + c)))
  m <- jags.model(textConnection(modelo), data = datos, inits = ini, n.chains = 4, quiet = TRUE)
  update(m, 1000, progress.bar = "none")
  sim <- coda.samples(m, ver, n.iter = N, progress.bar = "none")
  x <- as.matrix(sim)
  tabla <- cbind(media = colMeans(x), t(apply(x, 2, quantile, c(0.025, 0.5, 0.975))),
                 Rhat = gelman.diag(sim, multivariate = FALSE)$psrf[, 1], ESS = effectiveSize(sim))
  list(sim = sim, x = x, tabla = tabla)
}
```
```python
import pandas as pd
def correr(modelo, ver, N=4000):
    with modelo:
        sim = pm.sample(N, tune=1000, chains=4, random_seed=500, progressbar=False)
    filas, x = {}, {}
    for v in ver:
        a = sim.posterior[v].values                   # cadenas x pasos (x componentes)
        partes = {v: a} if a.ndim == 2 else {f'{v}[{j + 1}]': a[:, :, j] for j in range(a.shape[2])}
        for nombre, c in partes.items():
            x[nombre] = c.ravel()
            filas[nombre] = [c.mean(), *np.quantile(c, [0.025, 0.5, 0.975]), float(az.rhat(c)), float(az.ess(c))]
    return pd.DataFrame(filas, ['media', 'q025', 'q500', 'q975', 'Rhat', 'ESS']).T, x
```

| Se le da | Qué es |
|---|---|
| `modelo` | el texto del modelo |
| `datos` | una lista con todo lo conocido: `y`, `n`… |
| `ver` | los nombres que se quieren guardar |
| `inicios` | opcional: desde dónde empieza cada cadena |

Devuelve `tabla` (el resumen) y `x` (los valores, uno por fila).

**Para ver las trazas:** `plot(resultado$sim)`. Hazlo siempre, aunque aquí no se muestren.

**Sin `inicios`, JAGS elige uno y es el mismo para todas las cadenas.** En modelos sencillos alcanza. En los difíciles, da inicios alejados: si todas empiezan juntas, R-hat puede no ver un problema.

## Predecir

### 7. La velocidad de la luz, con predictiva

> **Enunciado** (diapositivas del capítulo 3, Ejemplo 15; resuelto aquí con otro método)
>
> Se tienen $n=64$ mediciones con distribución $\mathcal N(\mu,\sigma^2)$ y priori no informativa $f(\mu,\sigma^2)\propto\sigma^{-2}$. Obtener con **JAGS** los intervalos centrales del 95 % para $\mu$, $\sigma^2$ y una nueva observación.

:::dist
Fundamental @ N @ y_i\mid\mu,\sigma^2 @ \mu @ \sigma^2
= A priori no informativa (diapositiva) @ \ap{f(\mu,\sigma^2)\propto\sigma^{-2}}
Para la precisión @ G @ \tau @ \alpha @ \beta
~ Es del capítulo 3: el profesor no usa JAGS. Su código da los intervalos exactos, y sirve para comprobar.
:::

> **💡 Pistas**
>
> - `dnorm` pide la precisión $\tau=1/\sigma^2$.
> - Las dos prioris son impropias: hay que cambiarlas por unas muy extendidas.
> - La predictiva es una línea más, con la misma distribución que los datos.

**Solución**

**Variable:** $y$: medición de la velocidad de la luz, $\underline y=(y_1,\dots,y_{64})$. **Dominio:** $y\in\mathbb R$

:::paso a Paso 1. La priori, en precisión
? qué distribución de $\tau$ corresponde a $f(\sigma^2)\propto\frac1{\sigma^2}$.
+ Cambio de variable: $\sigma^2=\frac1\tau$ y $\left|\frac{d\sigma^2}{d\tau}\right|=\frac1{\tau^2}$
$$\ap{f(\tau)\propto\tau\cdot\frac1{\tau^2}=\frac1\tau}$$
+ El núcleo de una gamma es $\tau^{\alpha-1}e^{-\beta\tau}$. Se acerca a $\frac1\tau$ si $\alpha$ y $\beta$ se acercan a 0
$$\boxed{\begin{gathered}\ap{\tau\sim\mathcal G(0.001,\,0.001)}\\\ap{\mu\sim\mathcal N(0,\,10^6)}\end{gathered}}$$
:::

:::paso r Paso 2. Modelo con predictiva
? $\pr{\tilde y}$ sin resolver ninguna integral.

```r
 # correr() está en «Una función para no repetir»
y <- c(28, 29, 24, 37, 36, 26, 29, 26, 22, 20, 25, 23, 32, 27, 33, 24,
       36, 28, 27, 32, 28, 24, 21, 32, 26, 27, 24, 29, 34, 25, 36, 30,
       28, 39, 16, 30, 28, 32, 27, 28, 23, 27, 23, 25, 36, 31, 24, 16,
       29, 21, 26, 27, 25, 40, 31, 28, 30, 26, 32, 19, 29, 22, 33, 25)
modelo <- "model{
  for (i in 1:n){
    y[i] ~ dnorm(mu, tau)       # precisión, no varianza
  }
  mu ~ dnorm(0, 1.0E-6)
  tau ~ dgamma(0.001, 0.001)
  sigma2 <- 1/tau
  nueva ~ dnorm(mu, tau)        # predictiva
}"
r <- correr(modelo, list(y = y, n = 64), c("mu", "sigma2", "nueva"))
round(r$tabla, 2)
#>        media  2.5%   50% 97.5% Rhat      ESS
#> mu     27.75 26.48 27.75 29.03    1 40649.74
#> nueva  27.75 17.42 27.76 38.09    1 40436.45
#> sigma2 26.67 18.77 26.10 37.91    1 39315.68
```
```python
# correr() está en «Una función para no repetir»
y = np.array([28, 29, 24, 37, 36, 26, 29, 26, 22, 20, 25, 23, 32, 27, 33, 24,
              36, 28, 27, 32, 28, 24, 21, 32, 26, 27, 24, 29, 34, 25, 36, 30,
              28, 39, 16, 30, 28, 32, 27, 28, 23, 27, 23, 25, 36, 31, 24, 16,
              29, 21, 26, 27, 25, 40, 31, 28, 30, 26, 32, 19, 29, 22, 33, 25])
with pm.Model() as modelo:
    mu = pm.Normal('mu', 0, tau=1e-6)
    tau = pm.Gamma('tau', 0.001, 0.001)
    pm.Normal('y', mu, tau=tau, observed=y)           # PyMC acepta tau (precisión) o sigma (desviación)
    pm.Deterministic('sigma2', 1/tau)
    pm.Normal('nueva', mu, tau=tau)                   # predictiva
tabla, _ = correr(modelo, ['mu', 'nueva', 'sigma2'])
print(tabla.round(2).to_string())
#>         media   q025   q500   q975  Rhat       ESS
#> mu      27.75  26.47  27.75  29.02   1.0  20501.94
#> nueva   27.71  17.31  27.78  38.09   1.0  20587.08
#> sigma2  26.69  18.75  26.15  37.93   1.0  19555.43
```
:::

:::paso r Paso 3. Comparar con los intervalos exactos
? los del código del profesor.

```r
n <- length(y)
y.mean <- mean(y)
s2 <- var(y)
exacto <- rbind(mu = y.mean + c(-1, 1)*qt(0.975, df = n - 1)*sqrt(s2/n),
                nueva = y.mean + c(-1, 1)*qt(0.975, df = n - 1)*sqrt((1 + 1/n)*s2),
                sigma2 = (n - 1)*s2/qchisq(c(0.975, 0.025), n - 1))
round(exacto, 2)
#>         [,1]  [,2]
#> mu     26.48 29.02
#> nueva  17.51 37.99
#> sigma2 18.75 37.90
```
```python
from scipy import stats
n = len(y); s2 = y.var(ddof=1); c = [0.025, 0.975]
print('mu    ', stats.t.ppf(c, n - 1, y.mean(), np.sqrt(s2/n)).round(2))
print('nueva ', stats.t.ppf(c, n - 1, y.mean(), np.sqrt((1 + 1/n)*s2)).round(2))
print('sigma2', stats.invgamma.ppf(c, (n - 1)/2, scale=(n - 1)*s2/2).round(2))
#> mu     [26.48 29.02]
#> nueva  [17.51 37.99]
#> sigma2 [18.75 37.9 ]
```
$$\boxed{\begin{gathered}\mu:\;(26.48,\,29.03)\\\sigma^2:\;(18.77,\,37.91)\\\tilde y:\;(17.42,\,38.09)\end{gathered}}$$
+ Coinciden, salvo el error de simulación
:::

**Por qué `nueva` es la predictiva.** En cada paso, JAGS toma un $(\mu,\tau)$ de la posterior y con él simula una $\tilde y$. Juntar esas $\tilde y$ es promediar sobre la posterior, es decir, la integral:

$$\pr{f(\tilde y\mid\y)=\iint f(\tilde y\mid\mu,\sigma^2)}\,\po{f(\mu,\sigma^2\mid\y)}\,d\mu\,d\sigma^2$$

**Un dato que falta se trata igual.** Si se pone `NA` en `y`, JAGS lo simula de su predictiva.

⚠️ `dgamma(0.001, 0.001)` funciona aquí porque hay 64 datos. **En modelos jerárquicos con pocos grupos puede influir mucho** ([Gelman, p. 130](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=140)). Ese es el tema 3.4.

## Lo que JAGS no avisa

### 8. El error que pasa todas las revisiones

> **Enunciado** (práctica dirigida 6, pregunta 6; la parte 2 es añadida)
>
> Resistencias de diez probetas de concreto, en MPa: 7.1, 6.2, 4.3, 3.5, 8.4, 2.0, 7.4, 6.6, 2.7 y 6.9. Son normales con media $\theta$ y **varianza 4**. La priori de $\theta$ es Cauchy(0, 1). **1.** Estimar $\theta$ con pérdida cuadrática y dar el intervalo central del 95 %. **2.** ¿Qué pasa si en el modelo se escribe `dnorm(theta, 4)`?

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ 4
= Cauchy(0, 1): es la t de Student con 1 grado de libertad @ \ap{f(\theta)=\frac{1}{\pi(1+\theta^2)},\qquad\theta\in\mathbb R}
= Pérdida cuadrática @ \text{el estimador es la media posterior}
:::

> **💡 Pistas**
>
> - Con varianza 4, ¿cuánto vale la precisión?
> - La Cauchy es `dt(0, 1, 1)`.
> - La respuesta exacta para la media es 5.3641 (práctica resuelta, pregunta 6b).

**Solución**

:::paso p Paso 1. Posterior
? la de la práctica, para comparar.
$$\boxed{\po{f(\theta\mid\y)\propto\frac{e^{-1.25(\theta-5.51)^2}}{1+\theta^2}}}$$
+ No es conocida, pero con un parámetro se puede integrar
:::

:::paso r Paso 2. Los dos modelos
? la única diferencia es `1/4` o `4`.

```r
 # correr() está en «Una función para no repetir»
y <- c(7.1, 6.2, 4.3, 3.5, 8.4, 2.0, 7.4, 6.6, 2.7, 6.9)
bien <- "model{
  for (i in 1:n){
    y[i] ~ dnorm(theta, 1/4)    # precisión = 1/varianza
  }
  nueva ~ dnorm(theta, 1/4)     # predictiva, para revisar después
  theta ~ dt(0, 1, 1)           # Cauchy
}"
mal <- "model{
  for (i in 1:n){
    y[i] ~ dnorm(theta, 4)      # esto es varianza 0.25
  }
  nueva ~ dnorm(theta, 4)
  theta ~ dt(0, 1, 1)
}"
datos <- list(y = y, n = 10)
rb <- correr(bien, datos, c("theta", "nueva"))
rm <- correr(mal, datos, c("theta", "nueva"))
f <- function(t) exp(-1.25*(t - 5.51)^2)/(1 + t^2)
k <- 1/integrate(f, -Inf, Inf)$value
q <- function(p) uniroot(function(a) k*integrate(f, -Inf, a)$value - p, c(0, 10))$root
t <- rbind(bien = rb$tabla["theta", ], mal = rm$tabla["theta", ],
           exacto = c(k*integrate(function(t) t*f(t), -Inf, Inf)$value, q(0.025), q(0.5), q(0.975), NA, NA))
round(t, 3)
#>        media  2.5%   50% 97.5% Rhat      ESS
#> bien   5.363 4.111 5.363 6.631    1 24272.64
#> mal    5.502 5.190 5.502 5.816    1 24105.07
#> exacto 5.364 4.106 5.365 6.618   NA       NA
```
```python
# correr() está en «Una función para no repetir»
from scipy.integrate import quad
from scipy.optimize import brentq
y = np.array([7.1, 6.2, 4.3, 3.5, 8.4, 2.0, 7.4, 6.6, 2.7, 6.9])
def con_precision(tau):
    with pm.Model() as m:
        theta = pm.Cauchy('theta', 0, 1)
        pm.Normal('y', theta, tau=tau, observed=y)
        pm.Normal('nueva', theta, tau=tau)            # predictiva, para revisar después
    return correr(m, ['theta', 'nueva'])[0]
bien = con_precision(1/4)                             # precisión = 1/varianza
mal = con_precision(4)                                # esto es varianza 0.25; con sigma= el error sería poner 4 en vez de 2
f = lambda t: np.exp(-1.25*(t - 5.51)**2)/(1 + t**2)
k = 1/quad(f, -np.inf, np.inf)[0]
q = lambda p: brentq(lambda a: k*quad(f, -np.inf, a)[0] - p, 0, 10)
print(pd.DataFrame({'bien': bien.loc['theta'], 'mal': mal.loc['theta']}).T.round(3).to_string())
print('exacto', np.array([k*quad(lambda t: t*f(t), -np.inf, np.inf)[0], q(0.025), q(0.5), q(0.975)]).round(3))
#>       media   q025   q500   q975  Rhat        ESS
#> bien  5.370  4.101  5.368  6.595   1.0  14597.527
#> mal   5.501  5.184  5.501  5.814   1.0  14364.822
#> exacto [5.364 4.106 5.365 6.618]
```
$$\boxed{\hat\theta=5.363\qquad(4.11,\,6.63)}$$
:::

![Posterior exacta de la resistencia media; la simulación con precisión 1/4 la sigue, y la simulación con precisión 4 sale cuatro veces más angosta](diagramas/jags-precision.svg)

:::paso n Paso 3. Qué falló en el segundo
? sin mirar el exacto.
+ R-hat es 1 y el tamaño efectivo es enorme: **la simulación es perfecta, pero de otro modelo**
+ El intervalo mide 0.6 en vez de 2.5: promete unas cuatro veces más precisión
:::

**Cómo descubrirlo: preguntarle al modelo qué datos espera.** Para eso está la línea `nueva`. Se compara su intervalo del 95 % con los datos reales:

```r
r <- rbind(bien = rb$tabla["nueva", c(2, 4)], mal = rm$tabla["nueva", c(2, 4)], datos = range(y))
round(r, 1)
fuera <- function(i) sum(y < r[i, 1] | y > r[i, 2])
c(bien = fuera("bien"), mal = fuera("mal"))      # datos fuera del intervalo, de 10
#>       2.5% 97.5%
#> bien   1.2   9.5
#> mal    4.5   6.5
#> datos  2.0   8.4
#> bien  mal
#>    0    9
```
```python
for nombre, t in [('bien', bien), ('mal', mal)]:
    li, ls = t.loc['nueva', ['q025', 'q975']]
    print(nombre, round(li, 1), round(ls, 1), '| fuera:', ((y < li) | (y > ls)).sum())   # datos fuera del intervalo, de 10
print('datos', y.min(), y.max())
#> bien 1.3 9.4 | fuera: 0
#> mal 4.5 6.5 | fuera: 9
#> datos 2.0 8.4
```

**Qué significa:** R-hat responde «¿la cadena llegó?», no «¿el modelo está bien escrito?». Con el modelo malo, 9 de los 10 datos reales caen fuera de lo que predice; con el bueno, 0. Es la idea de la revisión predictiva, el tema 5.7 del mapa.

### 9. Errores frecuentes

| Mensaje o síntoma | Causa |
|---|---|
| intervalos demasiado angostos o anchos | se dio la varianza o la desviación en vez de la precisión |
| `Unknown variable` | falta en `datos`, o está mal escrita |
| `Attempt to redefine node` | la misma variable aparece dos veces a la izquierda |
| `Node inconsistent with parents` | un dato imposible para su distribución, como un negativo en una exponencial. No siempre avisa: con un 3 en una Bernoulli no dio error |
| `Incorrect number of parameters` | una coma decimal: `0,5` en vez de `0.5` |
| `syntax error` | una llave sin cerrar |
| R-hat alto, tamaño efectivo chico | parámetros muy correlacionados o muy pocas iteraciones |

**Si la distribución no existe en JAGS,** se puede escribir su fórmula con el «truco de los unos» ([Kruschke, p. 214](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA214)): se declara un dato igual a 1, con distribución de Bernoulli y probabilidad proporcional a la densidad que falta.

## Ejercicios

### 10. Tres grupos con cantidades muy distintas

> **Enunciado** (📖 adaptado de [Kruschke, 2015](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA218), ejercicio 8.1, p. 218)
>
> Inventar datos de sí o no para tres personas, con muchos intentos para una y pocos para otra. Estimar la probabilidad de cada una y las diferencias. ¿Son razonables? ¿Cómo influye el tamaño de muestra?

**(datos inventados, como pide el ejercicio)** Aciertos: 34 de 40, 5 de 15 y 1 de 6. Priori $\mathcal{BE}(2,2)$ para cada una.

:::dist
Fundamental @ B @ y_i\mid\theta_j @ \theta_j
A priori @ BE @ \theta_j @ 2 @ 2
:::

> **💡 Pistas**
>
> - Una sola columna con todos los intentos y otra, `s`, que dice de quién es cada uno: `theta[s[i]]`.
> - Una probabilidad, como $\Pr(\theta_2>\theta_3\mid\y)$, es el promedio de un indicador. En JAGS es `step(x)`, que vale 1 si $x\ge0$.

**Solución**

:::paso p Paso 1. Posterior exacta
? para comparar: cada persona por separado.
+ Con $z_j$ aciertos en $n_j$ intentos
$$\po{f(\theta_j\mid\y)\propto\theta_j^{z_j}(1-\theta_j)^{n_j-z_j}\cdot\theta_j(1-\theta_j)}$$
$$\boxed{\po{\theta_j\mid\y\sim\mathcal{BE}(z_j+2,\,n_j-z_j+2)}}$$
:::

:::paso r Paso 2. El modelo
? las tres a la vez, con sus diferencias.

```r
 # correr() está en «Una función para no repetir»
aciertos <- c(34, 5, 1)
intentos <- c(40, 15, 6)
s <- rep(1:3, intentos)
y <- unlist(lapply(1:3, function(j) rep(1:0, c(aciertos[j], intentos[j] - aciertos[j]))))
modelo <- "model{
  for (i in 1:n){
    y[i] ~ dbern(theta[s[i]])     # s[i] dice de quién es el intento i
  }
  for (j in 1:3){
    theta[j] ~ dbeta(2, 2)
  }
  d12 <- theta[1] - theta[2]
  d23 <- theta[2] - theta[3]
  mayor23 <- step(d23)            # 1 si theta[2] >= theta[3]
}"
r <- correr(modelo, list(y = y, s = s, n = length(y)), c("theta", "d12", "d23", "mayor23"))
round(r$tabla[, 1:4], 3)
round((aciertos + 2)/(intentos + 4), 3)       # medias exactas
#>          media   2.5%   50% 97.5%
#> d12      0.449  0.199 0.455 0.673
#> d23      0.069 -0.287 0.076 0.395
#> mayor23  0.661  0.000 1.000 1.000
#> theta[1] 0.818  0.692 0.823 0.915
#> theta[2] 0.368  0.173 0.363 0.591
#> theta[3] 0.300  0.076 0.286 0.599
#> [1] 0.818 0.368 0.300
```
```python
# correr() está en «Una función para no repetir»
aciertos = np.array([34, 5, 1])
intentos = np.array([40, 15, 6])
s = np.repeat([0, 1, 2], intentos)                    # de quién es cada intento; Python cuenta desde 0
y = np.concatenate([[1]*a + [0]*(n - a) for a, n in zip(aciertos, intentos)])
with pm.Model() as modelo:
    theta = pm.Beta('theta', 2, 2, shape=3)
    pm.Bernoulli('y', theta[s], observed=y)
    pm.Deterministic('d12', theta[0] - theta[1])
    d23 = pm.Deterministic('d23', theta[1] - theta[2])
    pm.Deterministic('mayor23', pm.math.ge(d23, 0)*1.0)   # 1 si el segundo grupo gana al tercero
tabla, _ = correr(modelo, ['d12', 'd23', 'mayor23', 'theta'])
print(tabla.iloc[:, :4].round(3).to_string())
print(((aciertos + 2)/(intentos + 4)).round(3))       # medias exactas
#>           media   q025   q500   q975
#> d12       0.451  0.199  0.456  0.675
#> d23       0.067 -0.294  0.073  0.392
#> mayor23   0.658  0.000  1.000  1.000
#> theta[1]  0.818  0.694  0.823  0.916
#> theta[2]  0.367  0.173  0.363  0.589
#> theta[3]  0.300  0.076  0.286  0.600
#> [0.818 0.368 0.3  ]
```
:::

:::paso n Paso 3. Respuesta
? ¿son razonables?
+ **Primera contra segunda:** el intervalo de la diferencia es (0.20, 0.67). No incluye 0
+ **Segunda contra tercera:** $\Pr(\theta_2>\theta_3\mid\y)=0.66$. Con 6 intentos no se puede asegurar
+ **Tamaño de muestra:** la tercera acertó 17 % y su media posterior es 0.30. Con pocos datos, la priori la acerca a 0.5. La primera pasa de 0.85 a 0.82, casi igual
:::

**Qué significa:** las diferencias salen restando simulaciones. A mano, la resta de dos betas no tiene una fórmula cómoda.

### 11. La priori que no sabías que tenías

> **Enunciado** (📖 adaptado de [Kruschke, 2015](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA219), ejercicio 8.4, p. 219)
>
> Para comparar dos probabilidades se da a cada una la misma priori, independiente. ¿Qué priori implica eso para la diferencia $\theta_1-\theta_2$? Simularla con $\mathcal{BE}(2,2)$, $\mathcal{BE}(1,1)$ y $\mathcal{BE}(0.5,0.5)$, y explicar.

:::dist
A priori @ BE @ \theta_j @ \alpha @ \alpha
:::

> **💡 Pistas**
>
> - Un modelo sin datos simula la priori ([Kruschke, p. 211](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA211)).
> - ¿Con qué valores de $\theta_1$ y $\theta_2$ la diferencia es 0? ¿Y con cuáles es 1?

**Solución**

:::paso r Paso 1. Simular sin datos
? la diferencia, y qué tan probable es que pase de 0.5.

```r
 # correr() está en «Una función para no repetir»
modelo <- "model{
  for (j in 1:2){
    theta[j] ~ dbeta(a, a)
  }
  dif <- theta[1] - theta[2]
  grande <- step(abs(dif) - 0.5)
}"
una <- function(a){
  t <- correr(modelo, list(a = a), c("dif", "grande"))$tabla
  c(a = a, t["dif", 1:4], Pr_grande = unname(t["grande", 1]))
}
p <- rbind(una(2), una(1), una(0.5))
round(p, 2)
#>        a media  2.5% 50% 97.5% Pr_grande
#> [1,] 2.0     0 -0.61   0  0.61      0.12
#> [2,] 1.0     0 -0.77   0  0.78      0.25
#> [3,] 0.5     0 -0.92   0  0.92      0.37
```
```python
# correr() está en «Una función para no repetir»
for a in [2, 1, 0.5]:
    with pm.Model() as modelo:
        theta = pm.Beta('theta', a, a, shape=2)       # sin datos: solo la priori
        dif = pm.Deterministic('dif', theta[0] - theta[1])
        pm.Deterministic('grande', pm.math.ge(abs(dif), 0.5)*1.0)
    t, _ = correr(modelo, ['dif', 'grande'])
    print(a, t.loc['dif'].iloc[:4].round(2).to_dict(), 'Pr_grande', t.loc['grande', 'media'].round(2))
#> 2 {'media': -0.0, 'q025': -0.61, 'q500': -0.0, 'q975': 0.61} Pr_grande 0.12
#> 1 {'media': 0.0, 'q025': -0.78, 'q500': -0.0, 'q975': 0.78} Pr_grande 0.26
#> 0.5 {'media': -0.0, 'q025': -0.93, 'q500': -0.0, 'q975': 0.92} Pr_grande 0.37
```
:::

![Priori implícita de la diferencia: con beta(2,2) se concentra cerca de 0, con beta(1,1) es un triángulo y con beta(0.5,0.5) tiene más peso en los extremos](diagramas/jags-diferencia.svg)

:::paso a Paso 2. Comprobar una a mano
? $\Pr(|\theta_1-\theta_2|>0.5)$ con prioris uniformes.
+ $(\theta_1,\theta_2)$ es uniforme en un cuadrado de lado 1. Las zonas donde difieren más de 0.5 son dos triángulos de lado 0.5
$$\ap{\Pr(|\theta_1-\theta_2|>0.5)=2\cdot\frac{0.5^2}2=0.25}$$
+ JAGS da 0.25
:::

:::paso n Paso 3. Respuesta
? qué se está suponiendo.
+ **Ninguna es plana para la diferencia.** Hay muchas parejas que dan una diferencia cercana a 0 y muy pocas que dan una cercana a 1
+ Con $\mathcal{BE}(2,2)$, una diferencia mayor que 0.5 tiene probabilidad 0.12. Con $\mathcal{BE}(0.5,0.5)$, 0.37
:::

**Qué significa:** «no informativa» para cada parámetro no quiere decir «no informativa» para lo que te interesa. Antes de usar los datos, simula la priori de tu pregunta.

### 12. Exponencial con priori en el logaritmo

> **Enunciado** (📖 adaptado de [Ntzoufras, 2009](https://books.google.com/books?id=1yZnwnOxXsEC), ejercicio 3.1, p. 121)
>
> Los datos 0.4, 0.01, 0.2, 0.1, 2.1, 0.1, 0.9, 2.4, 0.1 y 0.2 tienen distribución exponencial con tasa $\theta$, y se pone una priori normal a $\log\theta$. Escribir el modelo, revisar la convergencia y resumir $\theta$, $\frac1\theta$ y $\log\theta$.

**(añadido)** El enunciado no fija la priori: se usa $\log\theta\sim\mathcal N(0,100)$, muy extendida.

:::dist
Fundamental @ E @ y_i\mid\theta @ \theta
A priori @ N @ \lambda=\log\theta @ 0 @ 100
:::

> **💡 Pistas**
>
> - La priori es para `log.theta`; $\theta$ se calcula con `exp`.
> - $\frac1\theta$ es la media de los datos.
> - Con un solo parámetro, `integrate` da la respuesta exacta.

**Solución**

**Variable:** $y$: valor observado, $n=10$, $\sum y_i=6.51$. **Dominio:** $y>0$

:::paso p Paso 1. Posterior de $\lambda=\log\theta$
? verosimilitud × priori.
+ La verosimilitud exponencial es $\ve{\theta^{10}e^{-6.51\theta}}$. Reemplazamos $\theta=e^\lambda$
$$\ve{L(\lambda\mid\y)=e^{10\lambda-6.51e^\lambda}}$$
+ Por la priori, $\ap{e^{-\lambda^2/200}}$
$$\boxed{\begin{gathered}\po{f(\lambda\mid\y)\propto e^{10\lambda-6.51e^\lambda-\lambda^2/200}}\\\po{-\infty<\lambda<\infty}\end{gathered}}$$
+ No es conocida: aquí JAGS ahorra trabajo
:::

:::paso r Paso 2. Modelo y revisión
? con inicios alejados.

```r
 # correr() está en «Una función para no repetir»
y <- c(0.4, 0.01, 0.2, 0.1, 2.1, 0.1, 0.9, 2.4, 0.1, 0.2)
modelo <- "model{
  for (i in 1:n){
    y[i] ~ dexp(theta)
  }
  log.theta ~ dnorm(0, 1/100)
  theta <- exp(log.theta)
  media <- 1/theta
}"
r <- correr(modelo, list(y = y, n = 10), c("theta", "media", "log.theta"),
            inicios = function(c) list(log.theta = c(-3, -1, 1, 3)[c]))
round(r$tabla, 3)
#>           media   2.5%   50% 97.5% Rhat      ESS
#> log.theta 0.381 -0.305 0.399 0.970    1 23359.25
#> media     0.721  0.379 0.671 1.357    1 21773.05
#> theta     1.541  0.737 1.491 2.639    1 24275.44
```
```python
# correr() está en «Una función para no repetir»
y = np.array([0.4, 0.01, 0.2, 0.1, 2.1, 0.1, 0.9, 2.4, 0.1, 0.2])
with pm.Model() as modelo:
    log_theta = pm.Normal('log_theta', 0, tau=1/100)
    theta = pm.Deterministic('theta', pm.math.exp(log_theta))
    pm.Exponential('y', theta, observed=y)
    pm.Deterministic('media', 1/theta)
tabla, _ = correr(modelo, ['log_theta', 'media', 'theta'])
print(tabla.round(3).to_string())
#>            media   q025   q500   q975  Rhat       ESS
#> log_theta  0.380 -0.315  0.399  0.960   1.0  6184.092
#> media      0.723  0.383  0.671  1.370   1.0  6184.092
#> theta      1.540  0.730  1.491  2.612   1.0  6184.092
```
:::

:::paso r Paso 3. Comparar con el exacto
? las tres medias, con `integrate`.

```r
f <- function(l) exp(10*l - exp(l)*sum(y) - l^2/200)
k <- 1/integrate(f, -10, 10)$value
E <- function(g) k*integrate(function(l) g(l)*f(l), -10, 10)$value
round(c(log.theta = E(function(l) l), media = E(function(l) exp(-l)), theta = E(exp)), 3)
#> log.theta     media     theta
#>     0.378     0.724     1.536
```
```python
f = lambda l: np.exp(10*l - np.exp(l)*y.sum() - l**2/200)
k = 1/quad(f, -10, 10)[0]
E = lambda g: round(k*quad(lambda l: g(l)*f(l), -10, 10)[0], 3)
print('log_theta', E(lambda l: l), '| media', E(lambda l: np.exp(-l)), '| theta', E(np.exp))
#> log_theta 0.378 | media 0.724 | theta 1.536
```
+ Coinciden hasta la segunda cifra
:::

**Qué significa:** la media posterior de $\frac1\theta$ es 0.72, no $1/1.54=0.65$. Por eso lo que interesa se calcula **dentro** del modelo, en cada paso, y no al final con los promedios.

### 13. Dos muestras: ¿misma media y misma variabilidad?

> **Enunciado** (📖 adaptado de [Ntzoufras, 2009](https://books.google.com/books?id=1yZnwnOxXsEC), ejercicio 3.5, p. 123)
>
> Dos muestras de 15 datos cada una, con parámetros distintos. Modelarlas con la normal y con la t de Student. Hallar la posterior de $\mu_1-\mu_2$ y de $\sigma_1/\sigma_2$, y concluir si las medias y las variabilidades son iguales.

:::dist
Fundamental @ N @ y_{ij}\mid\mu_j,\sigma_j^2 @ \mu_j @ \sigma_j^2
= Alternativa con colas más pesadas @ \fu{y_{ij}\mid\mu_j,\sigma_j,\nu\sim t_\nu(\mu_j,\sigma_j^2)}
= A priori, poco informativa @ \ap{\mu_j\sim\mathcal N(0,10^6),\quad\tau_j\sim\mathcal G(0.001,0.001)}
:::

> **💡 Pistas**
>
> - Son dos columnas: `y[i, j]`, con $j=1,2$.
> - En la t, los grados de libertad $\nu$ también se estiman. Si $\nu$ es grande, es casi una normal.
> - Para la razón, compara con 1, no con 0.

**Solución**

:::paso r Paso 1. Los dos modelos
? cambia solo la línea de los datos.
+ **(añadido)** Para $\nu$ se usa 1 más una exponencial de media 30: permite colas pesadas y también casi normales

```r
 # correr() está en «Una función para no repetir»
y <- cbind(c(1.50, 0.54, 0.85, 2.04, -0.49, -0.65, 0.98, -0.63, -1.72, -0.06, 0.60, 1.25, -0.72, 0.66, -0.39),
           c(0.80, 0.03, -0.37, 0.67, 0.76, 2.47, 1.36, 2.29, 2.26, 2.71, -0.28, 1.70, 1.88, -0.35, 1.90))
normal <- "model{
  for (j in 1:2){
    for (i in 1:n){
      y[i, j] ~ dnorm(mu[j], tau[j])
    }
    mu[j] ~ dnorm(0, 1.0E-6)
    tau[j] ~ dgamma(0.001, 0.001)
    sigma[j] <- 1/sqrt(tau[j])
  }
  dif <- mu[1] - mu[2]
  razon <- sigma[1]/sigma[2]
}"
student <- sub("dnorm(mu[j], tau[j])", "dt(mu[j], tau[j], nu)", normal, fixed = TRUE)
student <- sub("dif <-", "nu1 ~ dexp(1/30)\n  nu <- nu1 + 1\n  dif <-", student, fixed = TRUE)
datos <- list(y = y, n = 15)
rn <- correr(normal, datos, c("dif", "razon"))
rt <- correr(student, datos, c("dif", "razon", "nu"))
round(rn$tabla, 2)
round(rt$tabla, 2)
round(c(Pr_mu2_mayor = mean(rn$x[, "dif"] < 0)), 3)
#>       media  2.5%   50% 97.5% Rhat      ESS
#> dif   -0.94 -1.75 -0.94 -0.13    1 40000.00
#> razon  0.98  0.54  0.94  1.63    1 35078.29
#>       media  2.5%   50%  97.5% Rhat      ESS
#> dif   -0.94 -1.77 -0.94  -0.11    1 23221.02
#> nu    38.98  5.21 30.21 121.76    1  9044.79
#> razon  0.97  0.52  0.93   1.64    1 18566.32
#> Pr_mu2_mayor
#>        0.987
```
```python
# correr() está en «Una función para no repetir»
y = np.array([[1.50, 0.54, 0.85, 2.04, -0.49, -0.65, 0.98, -0.63, -1.72, -0.06, 0.60, 1.25, -0.72, 0.66, -0.39],
              [0.80, 0.03, -0.37, 0.67, 0.76, 2.47, 1.36, 2.29, 2.26, 2.71, -0.28, 1.70, 1.88, -0.35, 1.90]]).T
def dos_muestras(student):
    with pm.Model() as m:
        mu = pm.Normal('mu', 0, tau=1e-6, shape=2)
        tau = pm.Gamma('tau', 0.001, 0.001, shape=2)
        if student:
            nu = pm.Deterministic('nu', pm.Exponential('nu1', 1/30) + 1)
            pm.StudentT('y', nu=nu, mu=mu, lam=tau, observed=y)
        else:
            pm.Normal('y', mu, tau=tau, observed=y)
        pm.Deterministic('dif', mu[0] - mu[1])
        pm.Deterministic('razon', pm.math.sqrt(tau[1]/tau[0]))   # sigma1/sigma2
    return correr(m, ['dif', 'razon'] + ['nu']*student)
tn, xn = dos_muestras(False)
print(tn.round(2).to_string())
print(dos_muestras(True)[0].round(2).to_string())
print('Pr_mu2_mayor', (xn['dif'] < 0).mean().round(3))
#>        media  q025  q500  q975  Rhat       ESS
#> dif    -0.94 -1.76 -0.94 -0.12   1.0  14931.94
#> razon   0.97  0.54  0.93  1.60   1.0  15775.12
#>        media  q025   q500    q975  Rhat       ESS
#> dif    -0.94 -1.78  -0.94   -0.11   1.0  15028.34
#> razon   0.96  0.52   0.92    1.63   1.0  13493.05
#> nu     38.62  5.18  30.04  120.55   1.0  13649.87
#> Pr_mu2_mayor 0.987
```
:::

:::paso n Paso 2. Respuesta
? ¿iguales?
$$\boxed{\begin{gathered}\mu_1-\mu_2:\;(-1.75,\,-0.13)\\\sigma_1/\sigma_2:\;(0.54,\,1.63)\end{gathered}}$$
+ **Medias:** 0 queda fuera del intervalo, aunque cerca del borde. La probabilidad de que $\mu_2$ sea mayor es 0.987
+ **Variabilidad:** 1 está bien adentro. Los datos no muestran una diferencia, pero tampoco prueban que sean iguales: el intervalo es ancho
+ **Normal o t:** la diferencia casi no cambia y la mediana de $\nu$ es 30. No hay señal de colas pesadas, pero con 30 datos se aprende poco de $\nu$: su priori ya tenía mediana 22
:::

:::paso r Paso 3. Comprobar la razón
? con la priori no informativa hay fórmula exacta.
+ De $\frac{(n-1)s_j^2}{\sigma_j^2}\sim\chi^2_{n-1}$, la razón de varianzas dividida entre $\frac{s_1^2}{s_2^2}$ tiene distribución F con 14 y 14 grados de libertad

```r
v <- apply(y, 2, var)
round(sqrt(v[1]/v[2]*qf(c(0.025, 0.975), 14, 14)), 2)
#> [1] 0.54 1.62
```
```python
v = y.var(axis=0, ddof=1)
print(np.sqrt(v[0]/v[1]*stats.f.ppf([0.025, 0.975], 14, 14)).round(2))
#> [0.54 1.62]
```
:::

**Qué significa:** la misma simulación responde las dos preguntas. No hace falta una prueba para las medias y otra para las varianzas.

### 14. La regresión del Ejemplo 21, y por qué centrar

> **Enunciado** (diapositivas del capítulo 5, Ejemplo 21; el método y la comparación son añadidos)
>
> Precio de 21 departamentos según área, distancia y antigüedad. Estimar los coeficientes con JAGS, con las variables tal como vienen y después **centradas** (restando su media). ¿Qué cambia?

:::dist
Fundamental @ N @ y_i\mid\underline\beta,\sigma^2 @ \underline x_i'\underline\beta @ \sigma^2
= A priori no informativa @ \ap{f(\underline\beta,\sigma^2)\propto\frac1{\sigma^2}}
```r
modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
```
```python
import numpy as np
import pandas as pd
# Ejemplo 21: mínimos cuadrados
d = pd.read_csv('../05-regresion/AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))
#> [75.7293  0.2847  0.9182 -3.3766]
```
:::

> **💡 Pistas**
>
> - La media de cada observación se calcula: `m[i] <- …`.
> - Centrar no cambia las pendientes, solo el significado de $\beta_0$.
> - Compara el tamaño efectivo, no solo las medias.

**Solución**

:::paso r Paso 1. Los dos modelos
? el mismo texto, con otros datos.

```r
 # correr() está en «Una función para no repetir»
 # AlfaroSolano <- read.table("AlfaroSolano.txt", header = TRUE)
texto <- "model{
  for (i in 1:n){
    y[i] ~ dnorm(m[i], tau)
    m[i] <- b0 + b[1]*X[i, 1] + b[2]*X[i, 2] + b[3]*X[i, 3]
  }
  b0 ~ dnorm(0, 1.0E-6)
  for (j in 1:3){
    b[j] ~ dnorm(0, 1.0E-6)
  }
  tau ~ dgamma(0.001, 0.001)
  sigma <- 1/sqrt(tau)
}"
X <- as.matrix(AlfaroSolano[, c("Area", "Distancia", "Antiguedad")])
datos <- function(X) list(y = AlfaroSolano$Precio, X = X, n = nrow(X))
crudo <- correr(texto, datos(X), c("b0", "b", "sigma"))
centrado <- correr(texto, datos(scale(X, scale = FALSE)), c("b0", "b", "sigma"))
round(centrado$tabla, 2)
round(rbind(crudo = crudo$tabla[, "ESS"], centrado = centrado$tabla[, "ESS"]))
round(c(crudo = max(crudo$tabla[, "Rhat"]), centrado = max(centrado$tabla[, "Rhat"])), 3)
#>        media   2.5%    50%  97.5% Rhat      ESS
#> b[1]    0.28   0.22   0.28   0.36    1 12493.03
#> b[2]    0.93  -1.89   0.92   3.73    1 32343.40
#> b[3]   -3.36  -6.52  -3.37  -0.18    1 13190.16
#> b0    112.87 105.82 112.87 119.88    1 40000.00
#> sigma  15.87  11.35  15.49  22.70    1 25557.40
#>           b[1]  b[2]  b[3]    b0 sigma
#> crudo     1745  4066  1253  1017 14417
#> centrado 12493 32343 13190 40000 25557
#>    crudo centrado
#>    1.012    1.001
```
```python
# correr() está en «Una función para no repetir»
d = pd.read_csv('../05-regresion/AlfaroSolano.txt', sep=r'\s+')
X = d[['Area', 'Distancia', 'Antiguedad']].to_numpy(dtype=float)
def regresion(X):
    with pm.Model() as m:
        b0 = pm.Normal('b0', 0, tau=1e-6)
        b = pm.Normal('b', 0, tau=1e-6, shape=3)
        tau = pm.Gamma('tau', 0.001, 0.001)
        pm.Normal('y', b0 + X @ b, tau=tau, observed=d['Precio'].to_numpy(dtype=float))
        pm.Deterministic('sigma', 1/pm.math.sqrt(tau))
    return correr(m, ['b', 'b0', 'sigma'])[0]
crudo = regresion(X)                                  # aquí PyMC avisa de «divergencias»: otra señal de que conviene centrar
centrado = regresion(X - X.mean(axis=0))
print(centrado.round(2).to_string())
print(pd.DataFrame({'ESS crudo': crudo.ESS, 'ESS centrado': centrado.ESS}).T.round().to_string())
#>         media    q025    q500    q975  Rhat       ESS
#> b[1]     0.28    0.22    0.28    0.35   1.0  11557.32
#> b[2]     0.93   -1.87    0.92    3.79   1.0  15326.33
#> b[3]    -3.38   -6.50   -3.37   -0.27   1.0  12154.21
#> b0     112.92  105.98  112.92  119.88   1.0  14670.66
#> sigma   15.83   11.38   15.42   22.69   1.0  10297.66
#>                  b[1]     b[2]     b[3]       b0    sigma
#> ESS crudo      5506.0   9800.0   5196.0   5072.0   5087.0
#> ESS centrado  11557.0  15326.0  12154.0  14671.0  10298.0
```
:::

:::paso r Paso 2. Comparar con el exacto
? el modelo del profesor: con esta priori, el intervalo posterior es el de la t.

```r
modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
round(confint(modelo)[2:4, ], 2)
#>            2.5 % 97.5 %
#> Area        0.21   0.35
#> Distancia  -1.91   3.74
#> Antiguedad -6.53  -0.22
```
```python
X1 = np.column_stack([np.ones(len(d)), X]); yy = d['Precio'].to_numpy()
V = np.linalg.inv(X1.T @ X1); b = V @ X1.T @ yy; gl = len(yy) - 4
s2 = ((yy - X1 @ b)**2).sum()/gl
for j, nombre in enumerate(['Area', 'Distancia', 'Antiguedad'], 1):
    print(nombre, stats.t.ppf([0.025, 0.975], gl, b[j], np.sqrt(s2*V[j, j])).round(2))
#> Area [0.21 0.35]
#> Distancia [-1.91  3.74]
#> Antiguedad [-6.53 -0.22]
```
:::

:::paso n Paso 3. Qué cambia
? las pendientes no; la eficiencia sí.
+ En las variables originales, $\beta_0$ es el precio de un departamento de 0 m². Está muy lejos de los datos y su valor depende de las pendientes: si una sube, $\beta_0$ baja
+ Esa correlación hace lenta la simulación. Al centrar, el tamaño efectivo de la primera pendiente pasa de 1745 a 12493
+ Con las centradas, $\beta_0$ es el precio promedio, que además se entiende mejor
:::

**Qué significa:** en el tema de MCMC hubo que copiar la forma de la posterior en la propuesta. Aquí bastó con escribir mejor el modelo. **Cuando JAGS va lento, primero revisa cómo está escrito, y después pide más iteraciones.**

## Para cerrar

### 15. Resumen y qué sigue

| Usa | Cuando |
|---|---|
| **la fórmula** | la posterior es conocida: es exacta e inmediata |
| **`integrate`** | hay un solo parámetro |
| **JAGS** | hay varios parámetros, o quieres cambiar una priori sin rehacer todo |
| **tu propio MCMC** | para aprender, o si el modelo no se puede escribir en JAGS |

**Lista antes de informar un resultado:**

1. Revisé cada `dnorm` y `dt`: ¿precisión?
2. Probé el modelo en un caso con respuesta conocida, o con datos simulados.
3. Miré trazas, R-hat y tamaño efectivo, desde inicios alejados.
4. Comparé la predictiva con los datos reales.

**Qué sigue:** los modelos jerárquicos (tema 3.4 del [mapa](https://github.com/giankuway-ai/estadistica-bayesiana/blob/main/material/mas-alla/README.md)). En «Tres grupos» cada persona se estimó por separado. ¿Y si las tres se ayudaran entre sí? En JAGS son dos líneas más. Para modelos grandes, donde JAGS se vuelve lento, está Stan (6.5).

### 16. Libros citados

Los enunciados de los ejercicios de libros son adaptaciones en español. Las soluciones se escribieron con las etapas del curso y se comprobaron en R.

- **[Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ), 2015.** *Doing Bayesian Data Analysis*, 2.ª ed. Capítulo 8, desde la p. 193: JAGS desde cero, con más detalle.
- **[Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), 2009.** *Bayesian Modeling Using WinBUGS*. Capítulos 3 y 4, desde la p. 83: el mismo lenguaje, en WinBUGS, con muchos modelos.
- **[Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf) y otros, 2014.** *Bayesian Data Analysis*, 3.ª ed. Sección 5.7: prioris para varianzas en modelos jerárquicos.
- **Plummer, M.** [Manual de JAGS](https://sourceforge.net/projects/mcmc-jags/files/Manuals/): la lista completa de distribuciones y sus parámetros.

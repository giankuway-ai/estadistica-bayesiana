# Libros · Capítulo 6: Métodos computacionales

## Cómo usar este complemento

### 1. Qué trae y qué se dejó fuera

Ejercicios de los capítulos 2, 4, 10 y 11 de Gelman y de los capítulos 3, 9 y 10 de Lee.

| Si quieres practicar | Ve a |
|---|---|
| Posterior sin forma conocida | cinco datos de una Cauchy, dos datos de una Cauchy |
| Monte Carlo | integral de $e^x$, cuántas simulaciones, dos tratamientos |
| Rechazo e importancia | demostración del rechazo, pesos buenos y malos, cola de la Cauchy |
| Cadenas de Markov | dos estados, Metropolis, Gibbs |
| Datos aumentados | ligamiento genético |

**Más allá del curso.** Las diapositivas llegan hasta Monte Carlo y muestreo de rechazo. Lo que va en «Temas que no están en las diapositivas» (importancia, Metropolis, Gibbs, EM) es extra: el código no es del profesor.

**No se repite** Gelman 2.10, que es la pregunta 1 de la práctica. Tampoco se incluyen los que piden otros programas o datos largos (Gelman 10.8, 11.4 a 11.7; Lee 9.7, 9.11, 9.13 y 10.6 a 10.11).

Lo que no está en el libro lleva la marca **(añadido)**.

## Posteriores sin forma conocida

### 2. Cinco datos de una Cauchy

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=69), ejercicio 2.11, p. 59)
>
> 43, 44, 45, 46.5 y 47.5 vienen de una Cauchy con centro $\theta$ y escala 1. La priori de $\theta$ es uniforme en $(0,100)$.
>
> **a.** Hallar la posterior normalizada.
>
> **b.** Sacar 1000 valores de $\theta$.
>
> **c.** Sacar 1000 valores de una nueva observación.

:::dist
= Fundamental, la del enunciado @ \fu{f(y_i\mid\theta)=\frac1{\pi[1+(y_i-\theta)^2]}}
A priori @ U @ \theta @ 0 @ 100
:::

**Solución**

:::paso v Paso 1. F.V.
? multiplicar las cinco densidades. Tachamos $\pi^{-5}$.
$$\ve{L(\theta)\propto\prod_{i=1}^5\frac1{1+(y_i-\theta)^2}}$$
:::

:::paso p Paso 2 (a). Posterior con su constante
? la priori es constante: tampoco aporta.
$$\boxed{\po{f(\theta\mid\y)=k\prod_{i=1}^5\frac1{1+(y_i-\theta)^2}}},\quad0<\theta<100$$
+ Con `integrate`, $k=95.59$. Media 45.08
:::

:::paso r Paso 3 (b y c). Simular
? una malla fina, sortear con esos pesos, y luego una Cauchy centrada en cada $\theta$.
+ Intervalo del 95 % para $\theta$: (43.4, 47.1)
+ $\pr{\tilde y}$: (34, 61), mucho más ancho por las colas de la Cauchy
:::

```r
y <- c(43, 44, 45, 46.5, 47.5)
f <- function(theta) sapply(theta, function(t) prod(1/(1 + (y - t)^2)))
k <- 1/integrate(f, lower = 35, upper = 55, rel.tol = 1e-10)$value   # fuera de ahí es casi 0
posterior <- function(theta) k*f(theta)
E <- integrate(function(t) t*posterior(t), 35, 55)$value
c(k, E)
set.seed(500)
malla <- seq(0, 100, by = 0.001)
theta <- sample(malla, 1000, replace = TRUE, prob = f(malla))
q <- quantile(theta, c(0.025, 0.975))
y6 <- rcauchy(1000, theta, 1)
qp <- quantile(y6, c(0.025, 0.975))
rbind(q, qp)
#> [1] 95.59451 45.07781
#>        2.5%    97.5%
#> q  43.41797 47.05025
#> qp 33.51380 60.97756
```
```python
import numpy as np
from scipy.integrate import quad
y = np.array([43, 44, 45, 46.5, 47.5])
f = lambda t: (1/(1 + (y - np.atleast_1d(t)[:, None])**2)).prod(axis=1)
k = 1/quad(lambda t: f(t)[0], 35, 55, epsabs=1e-13)[0]             # fuera de ahí es casi 0
print(round(k, 4), round(quad(lambda t: t*k*f(t)[0], 35, 55)[0], 5))
rng = np.random.default_rng(500)
malla = np.arange(0, 100.0005, 0.001)
p = f(malla)
theta = rng.choice(malla, 1000, p=p/p.sum())
print(np.quantile(theta, [0.025, 0.975]).round(5))
print(np.quantile(theta + rng.standard_cauchy(1000), [0.025, 0.975]).round(5))   # un dato nuevo
#> 95.5945 45.07781
#> [43.23195 47.0141 ]
#> [30.59731 60.18853]
```

### 3. Aproximación normal en la moda

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=108), ejercicio 4.1, p. 98)
>
> −2, −1, 0, 1.5 y 2.5 vienen de una Cauchy$(\theta,1)$ y la priori es uniforme en $[0,1]$.
>
> **a.** Hallar la primera y la segunda derivada del logaritmo de la posterior.
>
> **b.** Hallar la moda de forma iterativa.
>
> **c.** Dar la aproximación normal y compararla con la exacta.

:::dist
= Aproximación normal @ \po{f(\theta\mid\y)}\approx\mathcal N\left(\hat\theta,\,\left[-\tfrac{d^2}{d\theta^2}\log f(\hat\theta\mid\y)\right]^{-1}\right)
:::

**Solución**

:::paso n Paso 1 (a). Derivadas
? $\ell(\theta)=-\sum\log[1+(y_i-\theta)^2]+$ cte.
$$\ell'(\theta)=\sum\frac{2(y_i-\theta)}{1+(y_i-\theta)^2}$$
$$\ell''(\theta)=2\sum\frac{(y_i-\theta)^2-1}{[1+(y_i-\theta)^2]^2}$$
:::

:::paso n Paso 2 (b). Moda
? Newton-Raphson: $\theta\leftarrow\theta-\frac{\ell'(\theta)}{\ell''(\theta)}$, desde 0.
$$\boxed{\hat\theta=-0.138}$$
+ Es negativa: cae **fuera** de $[0,1]$. La moda de la posterior es el borde, 0
:::

:::paso p Paso 3 (c). Aproximación
? varianza $-1/\ell''(\hat\theta)=0.727$.
$$\boxed{\po{f(\theta\mid\y)}\approx\mathcal N(-0.138,\,0.727)}\;\text{cortada en }[0,1]$$
+ Media en $[0,1]$: exacta 0.453; aproximada 0.431
:::

**Qué significa:** la teoría pide que la moda esté **dentro** del espacio del parámetro. Aquí no lo está; sin cortarla en $[0,1]$, la normal daría probabilidad a valores imposibles.

```r
y <- c(-2, -1, 0, 1.5, 2.5)
l1 <- function(t) sum(2*(y - t)/(1 + (y - t)^2))
l2 <- function(t) 2*sum(((y - t)^2 - 1)/(1 + (y - t)^2)^2)
t <- 0
for (i in 1:20) t <- t - l1(t)/l2(t)
v <- -1/l2(t)
c(moda = t, varianza = v)
f <- function(th) sapply(th, function(u) prod(1/(1 + (y - u)^2)))
g <- function(th) dnorm(th, t, sqrt(v))
media <- function(h) integrate(function(u) u*h(u), 0, 1)$value/integrate(h, 0, 1)$value
me <- media(f)
ma <- media(g)
c(exacta = me, aproximada = ma)
#>       moda   varianza
#> -0.1376493  0.7273309
#>     exacta aproximada
#>  0.4533509  0.4310400
```
```python
import numpy as np
from scipy import stats
from scipy.integrate import quad
y = np.array([-2, -1, 0, 1.5, 2.5])
l1 = lambda t: (2*(y - t)/(1 + (y - t)**2)).sum()
l2 = lambda t: 2*(((y - t)**2 - 1)/(1 + (y - t)**2)**2).sum()
t = 0
for i in range(20): t = t - l1(t)/l2(t)
v = -1/l2(t)
print(t.round(7), v.round(7))                       # moda, varianza
f = lambda u: (1/(1 + (y - u)**2)).prod()
g = lambda u: stats.norm.pdf(u, t, np.sqrt(v))
media = lambda h: quad(lambda u: u*h(u), 0, 1)[0]/quad(h, 0, 1)[0]
print(round(media(f), 7), round(media(g), 7))       # exacta, aproximada
#> -0.1376493 0.7273309
#> 0.4533509 0.43104
```

### 4. Dos datos de una Cauchy con escala desconocida

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 17; respuesta en su solucionario, p. 11)
>
> 2 y 6 vienen de una Cauchy con centro $\mu$ y escala $\sigma$, con priori uniforme en los dos. Evaluar la posterior en $\mu=0,2,4,6,8$ y $\sigma=1,\dots,5$, y aproximar con la regla de Simpson $\Pr(3<\mu<5)$.

:::dist
= Fundamental, la del enunciado @ \fu{f(y\mid\mu,\sigma)=\frac1\pi\,\frac{\sigma}{\sigma^2+(y-\mu)^2}}
= Regla de Simpson, 5 puntos @ \int\approx\tfrac h3\left(f_1+4f_2+2f_3+4f_4+f_5\right)
:::

**Solución**

:::paso p Paso 1. Posterior
? el producto de las dos densidades. Tachamos $\pi^{-2}$.
$$\po{f(\mu,\sigma\mid\y)\propto\frac{\sigma^2}{[\sigma^2+(2-\mu)^2][\sigma^2+(6-\mu)^2]}}$$
:::

:::paso n Paso 2. Marginal de μ
? Simpson en $\sigma$, por cada fila de la tabla de R.
+ En 0, 2, 4, 6 y 8: 0.05, 0.16, 0.20, 0.16 y 0.05
:::

:::paso n Paso 3. Probabilidad
? integrar cada tramo de ancho 2 y dividir entre el total. El solucionario obtiene 3.24 de 10.28.
$$\boxed{\Pr(3<\mu<5)\approx0.31}$$
+ Con integración numérica en la misma región ($1<\sigma<5$, $-1<\mu<9$): 0.313
:::

⚠️ **(añadido) Esta posterior es impropia** si no se limita la región. Integrando $\sigma$ entre 0 e infinito, la marginal es $\frac{\pi}{2(|\mu-2|+|\mu-6|)}$, que decrece como $\frac1{|\mu|}$: su integral es infinita. La respuesta vale solo para el rango de la tabla.

```r
f <- function(mu, s) s^2/((s^2 + (2 - mu)^2)*(s^2 + (6 - mu)^2))
tabla <- outer(c(0, 2, 4, 6, 8), 1:5, f)
dimnames(tabla) <- list(mu = c(0, 2, 4, 6, 8), sigma = 1:5)
round(tabla, 2)
s <- tabla %*% c(1, 4, 2, 4, 1)/3
marginal <- function(mu) sapply(mu, function(m) integrate(function(u) f(m, u), 1, 5)$value)
p <- integrate(marginal, 3, 5)$value/integrate(marginal, -1, 9)$value
p
#>    sigma
#> mu     1    2    3    4    5
#>   0 0.01 0.01 0.02 0.02 0.01
#>   2 0.06 0.05 0.04 0.03 0.02
#>   4 0.04 0.06 0.05 0.04 0.03
#>   6 0.06 0.05 0.04 0.03 0.02
#>   8 0.01 0.01 0.02 0.02 0.01
#> [1] 0.3132176
```
```python
import numpy as np
from scipy.integrate import dblquad
f = lambda s, mu: s**2/((s**2 + (2 - mu)**2)*(s**2 + (6 - mu)**2))
print(np.array([[f(s, mu) for s in range(1, 6)] for mu in [0, 2, 4, 6, 8]]).round(2))   # filas: mu; columnas: sigma
print(round(dblquad(f, 3, 5, 1, 5)[0]/dblquad(f, -1, 9, 1, 5)[0], 7))
#> [[0.01 0.01 0.02 0.02 0.01]
#>  [0.06 0.05 0.04 0.03 0.02]
#>  [0.04 0.06 0.05 0.04 0.03]
#>  [0.06 0.05 0.04 0.03 0.02]
#>  [0.01 0.01 0.02 0.02 0.01]]
#> 0.3132176
```

### 5. Densidad logística: un solo máximo

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 18; respuesta en su solucionario, p. 11)
>
> **a.** Demostrar que si el logaritmo de la verosimilitud es cóncavo para cada dato, la verosimilitud de una muestra tiene a lo más un máximo.
>
> **b.** Comprobarlo para la logística $f(y\mid\theta)=\frac{e^{\theta-y}}{(1+e^{\theta-y})^2}$ y dar los pasos de Newton-Raphson.

:::dist
= Fundamental, la del enunciado @ \fu{f(y\mid\theta)=\frac{e^{\theta-y}}{(1+e^{\theta-y})^2}}
:::

**Solución**

:::paso v Paso 1 (a). Suma de cóncavas
? el logaritmo de la F.V. es $\ell(\theta)=\sum\ell_i(\theta)$.
+ $\ell''=\sum\ell_i''<0$: la derivada $\ell'$ siempre baja y puede cruzar el 0 una sola vez
:::

:::paso n Paso 2 (b). Logística
? $\ell_i=\theta-y_i-2\log(1+e^{\theta-y_i})$. Sea $p_i=\frac{e^{\theta-y_i}}{1+e^{\theta-y_i}}$.
$$\ell_i'=1-2p_i,\qquad\ell_i''=-2p_i(1-p_i)<0$$
$$\boxed{\theta\leftarrow\theta+\frac{\sum(1-2p_i)}{2\sum p_i(1-p_i)}}$$
+ Conviene empezar en $\bar y$, porque la densidad es simétrica en $\theta$
:::

:::paso n Paso 3. Método de scoring
? cambiar $-\ell''$ por su esperanza. $p$ es uniforme en $(0,1)$, porque es una acumulada.
$$I(\theta)=2\,E[p(1-p)]=2\left(\tfrac12-\tfrac13\right)=\tfrac13$$
$$\boxed{\theta\leftarrow\theta+\frac3n\sum(1-2p_i)}$$
:::

⚠️ **El solucionario da información $\frac16$** por dato. La integral vale $\frac13$, como se comprueba en R.

```r
integrate(function(u) 2*plogis(u)*(1 - plogis(u))*dlogis(u), -Inf, Inf)$value
#> [1] 0.3333333
```
```python
import numpy as np
from scipy import stats
from scipy.integrate import quad
F = stats.logistic
print(round(quad(lambda u: 2*F.cdf(u)*F.sf(u)*F.pdf(u), -np.inf, np.inf)[0], 7))
#> 0.3333333
```

## Monte Carlo

### 6. Integral de la exponencial

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 9, ejercicio 1; respuesta en su solucionario, p. 34)
>
> Hallar $\int_0^1e^x\,dx$ por Monte Carlo con $n=10$. Repetir diez veces, y comparar la media y la desviación con las teóricas.

:::dist
= Monte Carlo @ \int_0^1h(x)\,dx=E[h(U)]\approx\frac1n\sum_{j=1}^nh(u_j),\quad U\sim\mathcal U(0,1)
:::

**Solución**

:::paso n Paso 1. Valores teóricos
? media y varianza de $e^U$.
$$E(e^U)=e-1=1.71828$$
$$V(e^U)=\frac{e^2-1}2-(e-1)^2=\frac{(e-1)(3-e)}2=0.24204$$
$$\boxed{DE(\bar h)=\sqrt{\frac{0.24204}{10}}=0.1556}$$
:::

:::paso n Paso 2. Simular
? diez repeticiones.
+ Media 1.6859 y desviación 0.2190. Con solo diez valores, esa desviación también varía bastante
:::

```r
set.seed(500)
h <- replicate(10, mean(exp(runif(10))))
round(h, 4)
c(mean(h), sd(h))
#>  [1] 2.0616 1.7105 1.6275 1.5751 1.6729 1.7762 1.5703 1.2975 1.9870
#> [10] 1.5800
#> [1] 1.6858544 0.2190364
```
```python
import numpy as np
rng = np.random.default_rng(500)
h = np.exp(rng.uniform(size=(10, 10))).mean(axis=1)
print(h.round(4))
print(h.mean().round(6), h.std(ddof=1).round(7))
#> [1.7786 1.7369 1.5117 2.0972 1.4912 1.7249 1.5938 1.7368 1.5047 1.6414]
#> 1.681703 0.1813331
```

### 7. ¿Cuántas simulaciones hacen falta?

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=282), ejercicio 10.1, p. 272)
>
> La posterior de $\theta$ es casi normal. ¿Cuántas simulaciones se necesitan para que los cuantiles 2.5 % y 97.5 % tengan un error de 0.1 desviaciones estándar?

> **Continuación** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=282), ejercicio 10.2, p. 272): con 100 simulaciones, la media es 8 y la desviación, 4. **a.** Hallar el error de simulación de la media. **b.** ¿Cuántas para bajarlo a 0.1? **c.** y **d.** Lo mismo para los cuantiles.

:::dist
= Error de un cuantil simulado, para $n$ grande @ DE(\hat q_p)\approx\frac{\sqrt{p(1-p)/n}}{f(q_p)}
~ Esa fórmula no está en las diapositivas. Sale de que la proporción de valores bajo $q_p$ tiene varianza $\frac{p(1-p)}n$.
:::

**Solución**

:::paso n Paso 1. Cuantiles, en desviaciones estándar
? $p=0.025$, y la densidad normal en 1.96 es 0.0584.
$$\frac{\sqrt{0.025(0.975)}}{0.0584\sqrt n}=\frac{2.671}{\sqrt n}=0.1$$
$$\boxed{n=(10\cdot2.671)^2\approx714}$$
:::

:::paso n Paso 2 (a y b). La media
? $\frac4{\sqrt n}$.
$$\frac4{\sqrt{100}}=0.4,\qquad\frac4{\sqrt n}=0.1\;\Rightarrow\;\boxed{n=1600}$$
:::

:::paso n Paso 3 (c y d). Los cuantiles
? multiplicar por la desviación, 4.
$$\frac{4(2.671)}{10}=1.07,\qquad\boxed{n=(40\cdot2.671)^2\approx11418}$$
:::

**Qué significa:** los extremos cuestan unas 7 veces más simulaciones que la media, porque ahí caen pocos valores. (Se omiten **e** y **f**, sobre otro ejemplo del libro.)

```r
k <- sqrt(0.025*0.975)/dnorm(qnorm(0.975))
k
set.seed(500)
sd(replicate(4000, quantile(rnorm(713), 0.975)))   # comprobación: cerca de 0.1
#> [1] 2.671311
#> [1] 0.09785181
```
```python
import numpy as np
from scipy import stats
z = stats.norm.ppf(0.975)
print((np.sqrt(0.025*0.975)/stats.norm.pdf(z)).round(6))
rng = np.random.default_rng(500)
print(np.quantile(rng.standard_normal((4000, 713)), 0.975, axis=1).std(ddof=1).round(7))   # comprobación: cerca de 0.1
#> 2.671311
#> 0.0985163
```

### 8. Dos tratamientos: simular o integrar

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=282), ejercicio 10.3, p. 272)
>
> Con un fármaco nuevo mejoran 6 de 10; con el estándar, 10 de 20. Con prioris beta independientes, hallar un intervalo del 95 % para $p_1-p_2$ y $\Pr(p_1>p_2)$, **a.** simulando y **b.** con integración numérica. Repetir con varias prioris.

:::dist
Fundamental @ BI @ y_j\mid p_j @ n_j @ p_j
A priori @ BE @ p_j @ \alpha @ \beta
:::

**Solución**

:::paso p Paso 1. Posterior
? $\po{p_1\sim\mathcal{BE}(\alpha+6,\beta+4)}$ y $\po{p_2\sim\mathcal{BE}(\alpha+10,\beta+10)}$.
:::

:::paso n Paso 2 (b). La integral
? fijar $p_1$ y pedir que $p_2$ sea menor.
$$\boxed{\Pr(p_1>p_2\mid\y)=\int_0^1\po{f_1(p)}\,\po{F_2(p)}\,dp}$$
:::

:::paso n Paso 3. Resultados
? con priori uniforme:
+ Simulado: 0.689. Integrado: 0.686. Intervalo: (-0.26, 0.41)
+ Con prioris más fuertes hacia 0.5, la probabilidad se acerca a 1/2
:::

```r
set.seed(500)
caso <- function(a, b) {
  p1 <- rbeta(100000, a + 6, b + 4)
  p2 <- rbeta(100000, a + 10, b + 10)
  integral <- integrate(function(p) dbeta(p, a + 6, b + 4)*pbeta(p, a + 10, b + 10), 0, 1)$value
  c(quantile(p1 - p2, c(0.025, 0.975)), simulado = mean(p1 > p2), integrado = integral)
}
r <- rbind(uniforme = caso(1, 1), jeffreys = caso(0.5, 0.5), fuerte = caso(20, 20))
round(r, 3)
#>            2.5% 97.5% simulado integrado
#> uniforme -0.258 0.410    0.689     0.686
#> jeffreys -0.265 0.426    0.697     0.696
#> fuerte   -0.166 0.206    0.586     0.584
```
```python
import numpy as np
from scipy import stats
from scipy.integrate import quad
rng = np.random.default_rng(500)
def caso(a, b):
    d = rng.beta(a + 6, b + 4, 100000) - rng.beta(a + 10, b + 10, 100000)
    integral = quad(lambda p: stats.beta.pdf(p, a + 6, b + 4)*stats.beta.cdf(p, a + 10, b + 10), 0, 1)[0]
    return np.array([*np.quantile(d, [0.025, 0.975]), (d > 0).mean(), integral]).round(3)
print('uniforme', caso(1, 1))       # intervalo, simulado, integrado
print('jeffreys', caso(0.5, 0.5))
print('fuerte  ', caso(20, 20))
#> uniforme [-0.259  0.41   0.685  0.686]
#> jeffreys [-0.262  0.428  0.698  0.696]
#> fuerte   [-0.166  0.206  0.585  0.584]
```

## Muestreo de rechazo

### 9. ¿Por qué funciona?

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=283), ejercicio 10.4, p. 273)
>
> **a.** Demostrar que el muestreo de rechazo produce valores de $f(\theta\mid\y)$.
>
> **b.** ¿Por qué debe estar acotado el cociente $\frac{f(\theta\mid\y)}{g(\theta)}$?

:::dist
= Muestreo de rechazo @ \text{aceptar }\theta\sim g\text{ si }u\le\frac{\po{f(\theta\mid\y)}}{m\,g(\theta)},\quad u\sim\mathcal U(0,1)
:::

**Solución**

:::paso n Paso 1 (a). Acumulada de los aceptados
? $\Pr(\theta\le t\mid\text{aceptado})$, como cociente.
+ Arriba: para cada $\theta$, $u$ se acepta con probabilidad $\frac{f}{m\,g}$
$$\int_{-\infty}^t\frac{\po{f(\theta\mid\y)}}{m\,g(\theta)}\,g(\theta)\,d\theta=\frac1m\int_{-\infty}^t\po{f(\theta\mid\y)}\,d\theta$$
+ Abajo: lo mismo hasta $\infty$, que da $\frac1m$. Dividimos y tachamos $\frac1m$
$$\boxed{\Pr(\theta\le t\mid\text{aceptado})=\int_{-\infty}^t\po{f(\theta\mid\y)}\,d\theta}$$
:::

:::paso n Paso 2 (b). La cota
? $\frac f{m\,g}$ tiene que ser una probabilidad: no puede pasar de 1.
+ Si $\frac fg$ no está acotado, ningún $m$ sirve. Donde $f>m\,g$ se aceptaría siempre, pero harían falta más valores de los que $g$ entrega: esa zona quedaría con menos probabilidad de la debida
:::

**Qué significa:** además, la proporción de aceptados es $\frac1m$ (con $f$ normalizada). Un $m$ muy grande es correcto, pero desperdicia simulaciones.

## Temas que no están en las diapositivas

### 10. Muestreo por importancia, con pesos buenos y malos

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=283), ejercicio 10.6, p. 273)
>
> La posterior es normal estándar y se aproxima con una $t_3$ de la misma moda y curvatura.
>
> **a.** y **b.** Con 100 valores de la $t_3$, calcular los pesos y estimar la media y la varianza.
>
> **c.** y **d.** Repetir con 10 000 y calcular el tamaño efectivo.

> **Continuación** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=283), ejercicio 10.7, p. 273): hacerlo al revés, con posterior $t_3$ y aproximación normal. ¿Por qué la varianza sale siempre muy baja?

:::dist
= Importancia: pesos y estimador @ w_j=\frac{\po{f(\theta_j)}}{g(\theta_j)},\qquad E[h(\theta)]\approx\frac{\sum w_jh(\theta_j)}{\sum w_j}
= Tamaño efectivo, con pesos que suman 1 @ S_{ef}=\frac1{\sum\tilde w_j^2}
:::

**Solución**

:::paso n Paso 1. Igualar la curvatura
? segunda derivada del logaritmo en la moda.
+ Normal con desviación $\sigma$: $-\frac1{\sigma^2}$. $t_3$ con escala $s$: $-\frac4{3s^2}$
+ Para la normal estándar: $s^2=\frac43$. Al revés, para la $t_3$ de escala 1: $\sigma^2=\frac34$
:::

:::paso n Paso 2. Pesos buenos
? las colas de $g$ son más pesadas: $w$ está acotado.
+ Con 100: media 0.04 y varianza 1.16. Con 10 000: 0.00 y 1.01 (reales: 0 y 1)
$$\boxed{S_{ef}=8697\text{ de }10\,000}$$
:::

:::paso n Paso 3. Pesos malos
? las colas de $g$ son más livianas: $w\to\infty$ en los extremos.
+ Varianza real de la $t_3$: 3. Con 10 000, la mediana de 200 repeticiones es 1.53
$$\boxed{\text{queda por debajo de 3 en el }97\%\text{ de las repeticiones}}$$
+ Casi nunca salen valores extremos, y son los que forman la varianza. Cuando por fin sale uno, su peso es enorme
:::

**Qué significa:** para importancia y para rechazo, $g$ debe tener colas **más pesadas** que la posterior.

```r
imp <- function(x, w) {
  w <- w/sum(w)
  m <- sum(w*x)
  c(media = m, varianza = sum(w*(x - m)^2), S.ef = 1/sum(w^2))
}
bueno <- function(S) {
  x <- sqrt(4/3)*rt(S, 3)
  imp(x, dnorm(x)/(dt(x/sqrt(4/3), 3)/sqrt(4/3)))
}
malo <- function(S) {
  x <- rnorm(S, 0, sqrt(3/4))
  imp(x, dt(x, 3)/dnorm(x, 0, sqrt(3/4)))
}
set.seed(500)
b1 <- bueno(100)
b2 <- bueno(10000)
m1 <- malo(100)
m2 <- malo(10000)
round(rbind(bueno.100 = b1, bueno.10000 = b2, malo.100 = m1, malo.10000 = m2), 2)
mm <- replicate(200, malo(10000)[2])
#>             media varianza    S.ef
#> bueno.100    0.04     1.16   86.27
#> bueno.10000  0.00     1.01 8697.05
#> malo.100     0.02     0.81   96.37
#> malo.10000  -0.04     1.45 3746.01
```
```python
import numpy as np
from scipy import stats
def imp(x, w):
    w = w/w.sum()
    m = (w*x).sum()
    return np.array([m, (w*(x - m)**2).sum(), 1/(w**2).sum()]).round(2)   # media, varianza, S efectivo
def bueno(S):
    x = np.sqrt(4/3)*rng.standard_t(3, S)
    return imp(x, stats.norm.pdf(x)/stats.t.pdf(x, 3, 0, np.sqrt(4/3)))
def malo(S):
    x = rng.normal(0, np.sqrt(3/4), S)
    return imp(x, stats.t.pdf(x, 3)/stats.norm.pdf(x, 0, np.sqrt(3/4)))
rng = np.random.default_rng(500)
np.set_printoptions(suppress=True)   # sin notación científica
for f in (bueno, malo):
    for S in (100, 10000): print(f.__name__, S, f(S))
#> bueno 100 [-0.06  0.94 86.96]
#> bueno 10000 [  -0.01    0.98 8723.18]
#> malo 100 [-0.16  1.27 80.85]
#> malo 10000 [   0.01    1.29 5579.52]
```

### 11. La cola de una Cauchy

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 10, ejercicio 2)
>
> $x$ es Cauchy estándar y se quiere $\eta=\Pr(x>2)=\frac1\pi\arctan\frac12=0.1476$.
>
> **a.** Hallar la varianza del estimador simple: la proporción de valores mayores que 2.
>
> **b.** y **c.** Con $g(y)=\frac2{y^2}$ para $y>2$, construir un estimador por importancia usando uniformes.
>
> **d.** Demostrar que es insesgado y comparar las varianzas.

:::dist
= Fundamental @ \fu{f(x)=\frac1{\pi(1+x^2)}}
:::

**Solución**

:::paso n Paso 1 (a). Simple
? una proporción.
$$V=\frac{\eta(1-\eta)}n=\boxed{\frac{0.1258}n}$$
:::

:::paso n Paso 2 (b y c). Importancia
? simular de $g$: si $u\sim\mathcal U(0,1)$, entonces $y=\frac2u$ tiene densidad $\frac2{y^2}$ en $y>2$.
$$w(y)=\frac{f(y)}{g(y)}=\frac{y^2}{2\pi(1+y^2)}$$
+ Reemplazamos $y=\frac2u$ y multiplicamos arriba y abajo por $u^2$
$$\boxed{\hat\eta=\frac1n\sum_{i=1}^n\frac1{2\pi}\cdot\frac4{4+u_i^2}}$$
:::

:::paso n Paso 3 (d). Media y varianza
? integrar en $(0,1)$.
$$E=\frac1{2\pi}\int_0^1\frac4{4+u^2}du=\frac1{2\pi}\cdot2\arctan\tfrac12=\eta$$
$$E(w^2)=\frac1{4\pi^2}\int_0^1\frac{16}{(4+u^2)^2}du=\frac{\arctan\frac12+\frac25}{4\pi^2}$$
$$\boxed{V=\frac{0.0000955}n}$$
:::

**Qué significa:** la varianza baja unas 1317 veces. El estimador simple desperdicia el 85 % de los valores; este los usa todos.

```r
eta <- atan(1/2)/pi
v <- (atan(1/2) + 2/5)/(4*pi^2) - eta^2
c(eta, v)
set.seed(500)
u <- runif(10000)
c(simple = mean(rcauchy(10000) > 2), importancia = mean(4/(4 + u^2)/(2*pi)))
#> [1] 0.1475836177 0.0000955253
#>      simple importancia
#>   0.1477000   0.1476338
```
```python
import numpy as np
eta = np.arctan(1/2)/np.pi
v = (np.arctan(1/2) + 2/5)/(4*np.pi**2) - eta**2
print(eta.round(7), v.round(10))
rng = np.random.default_rng(500)
u = rng.uniform(size=10000)
print((rng.standard_cauchy(10000) > 2).mean(), (4/(4 + u**2)/(2*np.pi)).mean().round(7))   # simple, importancia
#> 0.1475836 9.55253e-05
#> 0.1507 0.1475512
```

### 12. Remuestreo por importancia

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 10, ejercicio 3)
>
> Partiendo de uniformes en $(0,1)$, usar remuestreo por importancia para estimar la media y la varianza de una beta(2, 3).

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 10, ejercicio 4): con esa muestra, hallar el HPD del 90 % y compararlo con el exacto. ¿Por qué difieren?

:::dist
A priori @ BE @ \theta @ 2 @ 3
:::

**Solución**

:::paso n Paso 1. Pesos
? con $g=1$, el peso es el núcleo: $w\propto\theta(1-\theta)^2$.
+ Se simulan uniformes y se **vuelve a sortear** entre ellos con esos pesos
:::

:::paso n Paso 2. Comparar
? valores exactos: media $\frac25=0.4$ y varianza $\frac{6}{25\cdot6}=0.04$.
+ Simulados: 0.402 y 0.0391
$$\boxed{\text{HPD: }(0.071,\,0.705)\text{ simulado; }(0.068,\,0.712)\text{ exacto}}$$
+ Difieren por el error de simulación. El HPD busca el intervalo más corto, y cerca del óptimo muchos intervalos miden casi lo mismo: sus extremos son más inestables que la media
:::

```r
set.seed(500)
u <- runif(100000)
th <- sample(u, 10000, replace = TRUE, prob = u*(1 - u)^2)
c(mean(th), var(th))
h <- emp.hpd(th, conf = 0.90)
e <- hpd(qbeta, shape1 = 2, shape2 = 3, conf = 0.90)
rbind(simulado = h, exacto = e)
#> [1] 0.40168938 0.03912883
#>                [,1]      [,2]
#> simulado 0.07105906 0.7051741
#> exacto   0.06790179 0.7121913
```
```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(500)
u = rng.uniform(size=100000)
p = u*(1 - u)**2
th = np.sort(rng.choice(u, 10000, p=p/p.sum()))
print(th.mean().round(7), th.var(ddof=1).round(8))
largo = th[9000:] - th[:1000]            # todos los intervalos que juntan 90 % de los valores
i = largo.argmin()
print('simulado', th[i].round(4), th[i + 9000].round(4))
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
print('exacto  ', hpd(stats.beta(2, 3), 0.90).round(7))
#> 0.3960164 0.03912849
#> simulado 0.071 0.7068
#> exacto   [0.0679018 0.7121913]
```

### 13. Una cadena de Markov con dos estados

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 9, ejercicio 2; respuesta en su solucionario, p. 35)
>
> Una cadena pasa del estado 1 al 1 o al 2 con probabilidades 1/4 y 3/4, y del 2 al 1 o al 2 con 1/2 y 1/2. Demostrar que $A^t$ da las probabilidades en $t$ pasos y hallar a qué tienden.

**Solución**

:::paso n Paso 1. En t pasos
? por inducción: para ir de $i$ a $j$ en $t+1$ pasos hay que pasar por algún $l$ en el paso $t$.
$$\Pr(i\to j\text{ en }t+1)=\sum_l(A^t)_{il}A_{lj}=(A^{t+1})_{ij}$$
:::

:::paso n Paso 2. Límite
? descomponer con los valores propios de $A$: 1 y $-\frac14$.
$$A^t=\begin{pmatrix}\frac25&\frac35\\\frac25&\frac35\end{pmatrix}+\left(-\tfrac14\right)^t\begin{pmatrix}\frac35&-\frac35\\-\frac25&\frac25\end{pmatrix}$$
+ Con $t=0$ da la identidad y con $t=1$, $A$. Como $(-\frac14)^t\to0$
$$\boxed{\text{estado 1: }\tfrac25,\quad\text{estado 2: }\tfrac35}$$
+ Sin importar dónde empezó
:::

**Qué significa:** es la base de Metropolis y de Gibbs: se arma una cadena cuyo límite sea la posterior, y se la deja correr hasta que olvide el inicio.

```r
A <- rbind(c(1/4, 3/4), c(1/2, 1/2))
P <- diag(2)
for (i in 1:10) P <- P %*% A
P
#>           [,1]      [,2]
#> [1,] 0.4000006 0.5999994
#> [2,] 0.3999996 0.6000004
```
```python
import numpy as np
A = np.array([[1/4, 3/4], [1/2, 1/2]])
print(np.linalg.matrix_power(A, 10).round(7))
#> [[0.4000006 0.5999994]
#>  [0.3999996 0.6000004]]
```

### 14. Por qué Metropolis-Hastings llega a la posterior

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=301), ejercicio 11.1, p. 291)
>
> Demostrar que la posterior es la distribución estacionaria del algoritmo de Metropolis-Hastings.

:::dist
= Probabilidad de aceptar el salto de $a$ a $b$ @ r=\min\left\{1,\;\frac{\po{f(b\mid\y)}\,J(a\mid b)}{\po{f(a\mid\y)}\,J(b\mid a)}\right\}
:::

**Solución**

:::paso n Demostración
? ver que el flujo de $a$ a $b$ iguala al de $b$ a $a$. $J(b\mid a)$ es la probabilidad de proponer $b$ desde $a$.
+ Supongamos que $\theta^{(t-1)}$ ya viene de la posterior. Nombramos los puntos para que $f(b\mid\y)J(a\mid b)\ge f(a\mid\y)J(b\mid a)$
+ De $a$ a $b$ se acepta siempre
$$\Pr(a\to b)=\po{f(a\mid\y)}\,J(b\mid a)$$
+ De $b$ a $a$ se acepta con probabilidad $\frac{f(a\mid\y)J(b\mid a)}{f(b\mid\y)J(a\mid b)}$. Tachamos
$$\Pr(b\to a)=\po{f(b\mid\y)}\,J(a\mid b)\cdot\frac{f(a\mid\y)\,J(b\mid a)}{f(b\mid\y)\,J(a\mid b)}=\po{f(a\mid\y)}\,J(b\mid a)$$
$$\boxed{\Pr(a\to b)=\Pr(b\to a)}$$
+ La conjunta de $(\theta^{(t-1)},\theta^{(t)})$ es simétrica: los dos tienen la misma marginal, la posterior
:::

**Qué significa:** la constante $k$ se cancela en $r$. Por eso basta con priori × verosimilitud. Para que el límite sea único, la cadena debe poder llegar a todos lados y no ser periódica.

### 15. Bioensayo con Metropolis

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=301), ejercicio 11.2, p. 291)
>
> En cuatro grupos de 5 animales, las dosis (log g/ml) −0.86, −0.30, −0.05 y 0.73 causaron 0, 1, 3 y 5 muertes. Con $\text{logit}(\theta_i)=\alpha+\beta x_i$ y priori uniforme en $(\alpha,\beta)$, simular la posterior con Metropolis.

:::dist
Fundamental @ BI @ y_i\mid\theta_i @ 5 @ \theta_i
= Logit @ \theta_i=\frac{e^{\alpha+\beta x_i}}{1+e^{\alpha+\beta x_i}}
:::

> **💡 Pistas**
>
> - Trabaja con logaritmos para que el producto no se haga 0.
> - Prueba varios inicios: si las cadenas coinciden, es buena señal.

**Solución**

:::paso p Paso 1. Posterior
? la priori es constante.
$$\boxed{\po{f(\alpha,\beta\mid\y)\propto\prod_{i=1}^4\theta_i^{y_i}(1-\theta_i)^{5-y_i}}}$$
:::

:::paso n Paso 2. Algoritmo
? desde $(\alpha,\beta)$, proponer un salto normal y aceptarlo con probabilidad $\min\{1,\text{cociente de posteriores}\}$.
+ Cuatro cadenas con inicios alejados; se descarta la primera mitad
:::

:::paso n Paso 3. Resultados
? medianas e intervalos del 95 %.
+ $\alpha$: 1.22, (-0.59, 3.73). $\beta$: 10.5, (3.4, 25.1)
+ Dosis que mata a la mitad, $DL_{50}=-\frac\alpha\beta$: -0.11, (-0.28, 0.10)
+ Convergencia: $\hat R=1.000$ y 1.000 (cerca de 1 es bueno)
:::

```r
x <- c(-0.86, -0.30, -0.05, 0.73)
y <- c(0, 1, 3, 5)
lpost <- function(p) {
  eta <- p[1] + p[2]*x
  sum(y*plogis(eta, log.p = TRUE) + (5 - y)*plogis(-eta, log.p = TRUE))
}
metropolis <- function(p, N) {
  sal <- matrix(NA, N, 2)
  l <- lpost(p)
  for (i in 1:N) {
    q <- p + c(rnorm(1, 0, 1.5), rnorm(1, 0, 7))
    lq <- lpost(q)
    if (log(runif(1)) < lq - l) { p <- q; l <- lq }
    sal[i, ] <- p
  }
  sal[(N/2 + 1):N, ]
}
set.seed(500)
cadenas <- lapply(list(c(0, 1), c(3, 30), c(-2, 5), c(5, 10)), metropolis, N = 40000)
Rhat <- function(j) {
  z <- sapply(cadenas, function(m) m[, j])
  W <- mean(apply(z, 2, var))
  sqrt((W*(1 - 1/nrow(z)) + var(colMeans(z)))/W)
}
R <- c(Rhat(1), Rhat(2))
s <- do.call(rbind, cadenas)
q <- c(0.025, 0.5, 0.975)
r <- rbind(alfa = quantile(s[, 1], q), beta = quantile(s[, 2], q),
           DL50 = quantile((-s[, 1]/s[, 2])[s[, 2] > 0], q))
round(r, 2)
R
#>       2.5%   50% 97.5%
#> alfa -0.59  1.22  3.73
#> beta  3.39 10.55 25.09
#> DL50 -0.28 -0.11  0.10
#> [1] 1.000027 1.000029
```
```python
import numpy as np
x = np.array([-0.86, -0.30, -0.05, 0.73])
y = np.array([0, 1, 3, 5]); n = 5
def lp(eta):   # log de la verosimilitud binomial con enlace logit
    return -(y*np.logaddexp(0, -eta) + (n - y)*np.logaddexp(0, eta)).sum()
def metropolis(p, N, rng):
    sal = np.empty((N, 2)); l = lp(p[0] + p[1]*x)
    pasos = rng.normal(0, [1.5, 7], (N, 2)); lu = np.log(rng.uniform(size=N))
    for i in range(N):
        q = p + pasos[i]; lq = lp(q[0] + q[1]*x)
        if lu[i] < lq - l: p, l = q, lq
        sal[i] = p
    return sal[N//2:]
rng = np.random.default_rng(500)
cadenas = np.array([metropolis(np.array(p0), 40000, rng) for p0 in [(0, 1), (3, 30), (-2, 5), (5, 10)]])
W = cadenas.var(axis=1, ddof=1).mean(axis=0); k = cadenas.shape[1]
Rhat = np.sqrt((W*(1 - 1/k) + cadenas.mean(axis=1).var(axis=0, ddof=1))/W)
a, b = cadenas.reshape(-1, 2).T
for nombre, v in [('alfa', a), ('beta', b), ('DL50', (-a/b)[b > 0])]:
    print(nombre, np.quantile(v, [0.025, 0.5, 0.975]).round(2))
print(Rhat.round(5))
#> alfa [-0.58  1.23  3.86]
#> beta [ 3.46 10.66 25.6 ]
#> DL50 [-0.28 -0.11  0.1 ]
#> [1.00047 1.00045]
```

### 16. Escarabajos: regresión logística

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 9, ejercicio 14; respuesta en su solucionario, p. 37)
>
> Escarabajos expuestos cinco horas a disulfuro de carbono. Dosis (log₁₀): 1.6907, 1.7242, 1.7552, 1.7842, 1.8113, 1.8369, 1.8610 y 1.8839. Expuestos: 59, 60, 62, 56, 63, 59, 62 y 60. Muertos: 6, 13, 18, 28, 52, 53, 61 y 60. Ajustar una regresión logística y comparar la proporción observada con la ajustada.

:::dist
Fundamental @ BI @ y_i\mid\theta_i @ n_i @ \theta_i
= Logit, con la dosis centrada @ \theta_i=\frac{e^{\alpha+\beta(x_i-\bar x)}}{1+e^{\alpha+\beta(x_i-\bar x)}}
:::

**Solución**

:::paso p Solución
? el mismo Metropolis del ejercicio anterior, con priori uniforme en $(\alpha,\beta)$.
+ Centrar la dosis separa a $\alpha$ de $\beta$ y la cadena avanza mejor
+ $\alpha$: 0.75, (0.49, 1.03). $\beta$: 34.5, (29.1, 40.5)
+ Dosis que mata a la mitad: $\bar x-\frac\alpha\beta=1.772$
:::

**Qué significa:** la curva sigue bien los datos, aunque se queda corta en las dosis altas: con 1.8610 murió el 98 % y el ajuste espera algo menos.

```r
x <- c(1.6907, 1.7242, 1.7552, 1.7842, 1.8113, 1.8369, 1.8610, 1.8839)
n <- c(59, 60, 62, 56, 63, 59, 62, 60)
y <- c(6, 13, 18, 28, 52, 53, 61, 60)
xc <- x - mean(x)
lpost <- function(p) {
  eta <- p[1] + p[2]*xc
  sum(y*plogis(eta, log.p = TRUE) + (n - y)*plogis(-eta, log.p = TRUE))
}
set.seed(500)
p <- c(0, 20)
l <- lpost(p)
s <- matrix(NA, 40000, 2)
for (i in 1:40000) {
  q <- p + c(rnorm(1, 0, 0.2), rnorm(1, 0, 4))
  lq <- lpost(q)
  if (log(runif(1)) < lq - l) { p <- q; l <- lq }
  s[i, ] <- p
}
s <- s[-(1:5000), ]
r <- t(apply(s, 2, quantile, c(0.025, 0.5, 0.975)))
round(r, 2)
ajuste <- sapply(xc, function(d) mean(plogis(s[, 1] + s[, 2]*d)))
round(rbind(dosis = x, observado = y/n, ajustado = ajuste), 2)
#>       2.5%   50% 97.5%
#> [1,]  0.49  0.75  1.03
#> [2,] 29.13 34.46 40.48
#>           [,1] [,2] [,3] [,4] [,5] [,6] [,7] [,8]
#> dosis     1.69 1.72 1.76 1.78 1.81 1.84 1.86 1.88
#> observado 0.10 0.22 0.29 0.50 0.83 0.90 0.98 1.00
#> ajustado  0.06 0.16 0.36 0.61 0.80 0.90 0.95 0.98
```
```python
import numpy as np
from scipy.special import expit
x = np.array([1.6907, 1.7242, 1.7552, 1.7842, 1.8113, 1.8369, 1.8610, 1.8839])
n = np.array([59, 60, 62, 56, 63, 59, 62, 60])
y = np.array([6, 13, 18, 28, 52, 53, 61, 60])
xc = x - x.mean()
def lp(eta):   # log de la verosimilitud binomial con enlace logit
    return -(y*np.logaddexp(0, -eta) + (n - y)*np.logaddexp(0, eta)).sum()
rng = np.random.default_rng(500)
p = np.array([0, 20]); l = lp(p[0] + p[1]*xc)
s = np.empty((40000, 2))
for i in range(40000):
    q = p + rng.normal(0, [0.2, 4]); lq = lp(q[0] + q[1]*xc)
    if np.log(rng.uniform()) < lq - l: p, l = q, lq
    s[i] = p
s = s[5000:]
print(np.quantile(s, [0.025, 0.5, 0.975], axis=0).T.round(2))
ajuste = expit(s[:, :1] + s[:, 1:]*xc).mean(axis=0)
print(np.array([x, y/n, ajuste]).round(2))   # dosis, observado, ajustado
#> [[ 0.48  0.75  1.02]
#>  [29.06 34.54 40.73]]
#> [[1.69 1.72 1.76 1.78 1.81 1.84 1.86 1.88]
#>  [0.1  0.22 0.29 0.5  0.83 0.9  0.98 1.  ]
#>  [0.06 0.16 0.36 0.61 0.8  0.9  0.96 0.98]]
```

### 17. Ligamiento genético, de tres formas

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 9, ejercicio 3; respuesta en su solucionario, p. 35)
>
> Se observan 461, 130, 161 y 515 casos en cuatro clases con probabilidades $\frac14+\frac\eta4$, $\frac\eta4$, $\frac{1-\eta}4$ y $\frac{1-\eta}4+\frac14$. Estimar $\eta$ con el algoritmo EM, partiendo en dos la primera y la última clase.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 9, ejercicio 8; respuesta en su solucionario, p. 36) y (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 9, ejercicio 12; respuesta en su solucionario, p. 37): estimar la posterior con datos aumentados, y con Metropolis-Hastings proponiendo uniformes.

:::dist
Fundamental @ M @ \y\mid\eta @ 1267
A priori @ U @ \eta @ 0 @ 1
~ Se usa priori uniforme. El solucionario usa la de Haldane en el EM; cambia la cuarta cifra.
:::

> **💡 Pistas**
>
> - Parte $461=z_1+(461-z_1)$, donde $z_1$ son los que vienen de $\frac\eta4$. Igual con 515 y $\frac{1-\eta}4$.
> - Con $z_1$ y $z_4$ conocidos, la posterior es beta.

**Solución**

:::paso p Paso 1. Posterior con datos completos
? los que vienen de $\frac14$ no informan.
$$\boxed{\po{\eta\mid\underline z,\y\sim\mathcal{BE}(z_1+130+1,\;161+z_4+1)}}$$
:::

:::paso n Paso 2. Lo que falta, dado η
? repartir cada clase según sus dos partes.
$$z_1\sim\text{bin}\left(461,\tfrac\eta{1+\eta}\right),\qquad z_4\sim\text{bin}\left(515,\tfrac{1-\eta}{2-\eta}\right)$$
:::

:::paso n Paso 3. EM
? reemplazar $z_1$ y $z_4$ por su esperanza y tomar la moda de la beta. Repetir.
$$\eta\leftarrow\frac{\frac{461\,\eta}{1+\eta}+130}{\frac{461\,\eta}{1+\eta}+130+161+\frac{515(1-\eta)}{2-\eta}}$$
$$\boxed{\hat\eta=0.4387}\quad\text{(solucionario: 0.4384)}$$
:::

:::paso n Paso 4. Datos aumentados y Metropolis
? sortear, en vez de promediar.
+ Aumentados: sortear $z_1,z_4$ dado $\eta$; luego $\eta$ de la beta. Media 0.4389, intervalo (0.391, 0.487)
+ Metropolis: media 0.4400. Acepta solo el 8 %, porque proponer en todo $(0,1)$ desperdicia
+ Exacta, con `integrate`: 0.4390
:::

```r
em <- 0.5
for (i in 1:50) {
  z1 <- 461*em/(1 + em)
  z4 <- 515*(1 - em)/(2 - em)
  em <- (z1 + 130)/(z1 + 130 + 161 + z4)
}
em
set.seed(500)
g <- numeric(20000)
e <- 0.5
for (i in 1:20000) {
  z1 <- rbinom(1, 461, e/(1 + e))
  z4 <- rbinom(1, 515, (1 - e)/(2 - e))
  e <- rbeta(1, z1 + 131, z4 + 162)
  g[i] <- e
}
lp <- function(e) 461*log(1 + e) + 130*log(e) + 161*log(1 - e) + 515*log(2 - e)
m <- numeric(50000)
e <- 0.5
for (i in 1:50000) {
  q <- runif(1)
  if (log(runif(1)) < lp(q) - lp(e)) e <- q
  m[i] <- e
}
ac <- mean(diff(m) != 0)
d <- function(e) exp(lp(e) - lp(0.44))
ex <- integrate(function(e) e*d(e), 0.2, 0.7)$value/integrate(d, 0.2, 0.7)$value
c(aumentados = mean(g), metropolis = mean(m), exacta = ex)
#> [1] 0.4387437
#> aumentados metropolis     exacta
#>  0.4389160  0.4399532  0.4389902
```
```python
import numpy as np
from scipy.integrate import quad
em = 0.5
for i in range(50):
    z1 = 461*em/(1 + em); z4 = 515*(1 - em)/(2 - em)
    em = (z1 + 130)/(z1 + 130 + 161 + z4)
print(round(em, 7))
rng = np.random.default_rng(500)
g = np.empty(20000); e = 0.5                       # datos aumentados
for i in range(20000):
    z1 = rng.binomial(461, e/(1 + e)); z4 = rng.binomial(515, (1 - e)/(2 - e))
    e = g[i] = rng.beta(z1 + 131, z4 + 162)
lp = lambda e: 461*np.log(1 + e) + 130*np.log(e) + 161*np.log(1 - e) + 515*np.log(2 - e)
m = np.empty(50000); e = 0.5                       # Metropolis
for i in range(50000):
    q = rng.uniform()
    if np.log(rng.uniform()) < lp(q) - lp(e): e = q
    m[i] = e
d = lambda e: np.exp(lp(e) - lp(0.44))
exacta = quad(lambda e: e*d(e), 0.2, 0.7)[0]/quad(d, 0.2, 0.7)[0]
print(g.mean().round(7), m.mean().round(7), round(exacta, 7))   # aumentados, metropolis, exacta
#> 0.4387437
#> 0.4389857 0.439181 0.4389902
```

### 18. Media y varianza independientes a priori

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 9, ejercicio 5; respuesta en su solucionario, p. 35)
>
> En el ejercicio 2.16 (complemento del capítulo 3), la priori normal chi-cuadrado inversa ataba la media a la varianza. Buscar una priori parecida en la que sean independientes, y hallar la media posterior con EM. Datos: $n=100$, $\bar y=89$, $s^2=30$.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 9, ejercicio 10; respuesta en su solucionario, p. 36): hallar la media y la varianza posterior de $\mu$ con Gibbs.

:::dist
Fundamental @ N @ y_i\mid\mu,\sigma^2 @ \mu @ \sigma^2
A priori @ N @ \mu @ 85 @ 175
A priori @ CI @ \sigma^2 @ 4 @ 87.5
:::

**Solución**

:::paso a Paso 1. A priori
? conservar las marginales.
+ $\ap{\sigma^2}$: la misma, con $\nu_0\sigma_0^2=350$
+ $\ap{\mu}$: era una t con varianza $\frac{\nu_0\sigma_0^2}{k_0(\nu_0-2)}=\frac{350}2=175$. Tomamos la normal con esa varianza
:::

:::paso p Paso 2. Condicionales
? cada una, con el otro parámetro fijo.
$$\po{\mu\mid\sigma^2,\y\sim\mathcal N\left(v\left[\tfrac{85}{175}+\tfrac{100(89)}{\sigma^2}\right],\,v\right)},\quad v=\left[\tfrac1{175}+\tfrac{100}{\sigma^2}\right]^{-1}$$
$$\po{\sigma^2\mid\mu,\y\sim\frac{350+2970+100(89-\mu)^2}{\chi^2_{104}}}$$
:::

:::paso n Paso 3. Resultados
? Gibbs alterna los dos sorteos. EM alterna la esperanza de $\frac1{\sigma^2}$ con la moda de $\mu$.
$$\boxed{\begin{gathered}\text{EM: }88.9927\\\text{Gibbs: media }88.992,\;\text{varianza }0.331\end{gathered}}$$
+ Con la priori conjugada salía 88.96. El solucionario da 88.9862
:::

```r
em <- 85
for (i in 1:50) {
  prec <- 104/(3320 + 100*(89 - em)^2)   # E(1/sigma2) dado mu
  em <- (85/175 + 8900*prec)/(1/175 + 100*prec)
}
em
set.seed(500)
M <- V <- numeric(20000)
mu <- 85
for (i in 1:20000) {
  s2 <- (3320 + 100*(89 - mu)^2)/rchisq(1, 104)
  v <- 1/(1/175 + 100/s2)
  mu <- rnorm(1, v*(85/175 + 8900/s2), sqrt(v))
  M[i] <- mu
  V[i] <- s2
}
M <- M[-(1:500)]
c(media = mean(M), varianza = var(M), sigma2 = mean(V[-(1:500)]))
#> [1] 88.99272
#>      media   varianza     sigma2
#> 88.9922648  0.3314693 32.8979510
```
```python
import numpy as np
em = 85
for i in range(50):
    prec = 104/(3320 + 100*(89 - em)**2)   # E(1/sigma2) dado mu
    em = (85/175 + 8900*prec)/(1/175 + 100*prec)
print(round(em, 5))
rng = np.random.default_rng(500)
M = np.empty(20000); V = np.empty(20000); mu = 85
for i in range(20000):
    s2 = (3320 + 100*(89 - mu)**2)/rng.chisquare(104)
    v = 1/(1/175 + 100/s2)
    mu = rng.normal(v*(85/175 + 8900/s2), np.sqrt(v))
    M[i], V[i] = mu, s2
print(M[500:].mean().round(5), M[500:].var(ddof=1).round(5), V[500:].mean().round(4))   # media, varianza, sigma2
#> 88.99272
#> 88.99177 0.33113 32.8435
```

### 19. Gibbs con el número de ensayos desconocido

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 9, ejercicio 9; respuesta en su solucionario, p. 36)
>
> $y\mid\theta,n\sim$ binomial$(n,\theta)$ con $\theta\sim$ beta$(\alpha,\beta)$ y $n\sim\mathcal P(\lambda)$. Con $\lambda=16$, $\alpha=2$ y $\beta=4$, hallar la distribución de $n$ con Gibbs.

:::dist
Fundamental @ BI @ y\mid\theta,n @ n @ \theta
A priori @ BE @ \theta @ 2 @ 4
A priori @ P @ n @ 16
:::

**Solución**

:::paso n Paso 1. Condicionales
? de la conjunta, dejar lo que depende de cada variable.
+ $y\mid\theta,n\sim$ binomial$(n,\theta)$
+ $\theta\mid y,n\sim\mathcal{BE}(y+2,\,n-y+4)$
+ $n$: $\frac{1}{(n-y)!}[16(1-\theta)]^{n}$ para $n\ge y$. Es decir
$$\boxed{n-y\mid y,\theta\sim\mathcal P(16(1-\theta))}$$
:::

:::paso n Paso 2. Resultado
? la cadena da media 15.97 y varianza 15.90.
+ **(añadido)** Se sabía de antemano: no se observó $y$, así que $n$ sigue siendo $\mathcal P(16)$, con media y varianza 16. Es una buena forma de comprobar que el Gibbs está bien programado
:::

```r
set.seed(500)
n <- 16
th <- 0.5
N <- numeric(50000)
for (i in 1:50000) {
  y <- rbinom(1, n, th)
  th <- rbeta(1, y + 2, n - y + 4)
  n <- y + rpois(1, 16*(1 - th))
  N[i] <- n
}
c(mean(N), var(N))
round(rbind(gibbs = sapply(c(8, 12, 16, 20, 24), function(k) mean(N == k)),
            exacta = dpois(c(8, 12, 16, 20, 24), 16)), 3)
#> [1] 15.96842 15.89926
#>         [,1]  [,2]  [,3]  [,4]  [,5]
#> gibbs  0.012 0.066 0.099 0.057 0.014
#> exacta 0.012 0.066 0.099 0.056 0.014
```
```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(500)
n = 16; th = 0.5
N = np.empty(50000)
for i in range(50000):
    y = rng.binomial(n, th)
    th = rng.beta(y + 2, n - y + 4)
    n = N[i] = y + rng.poisson(16*(1 - th))
print(N.mean(), N.var(ddof=1).round(5))
k = np.array([8, 12, 16, 20, 24])
print('gibbs ', (N[:, None] == k).mean(axis=0).round(3))
print('exacta', stats.poisson.pmf(k, 16).round(3))
#> 15.99334 16.00854
#> gibbs  [0.012 0.068 0.101 0.055 0.014]
#> exacta [0.012 0.066 0.099 0.056 0.014]
```

### 20. Seis máquinas: separar, juntar o un punto medio

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=301), ejercicio 11.3, p. 291)
>
> Cinco medidas de calidad en cada una de seis máquinas: 1: 83, 92, 92, 46, 67. 2: 117, 109, 114, 104, 87. 3: 101, 93, 92, 86, 67. 4: 105, 119, 116, 102, 116. 5: 79, 97, 103, 79, 92. 6: 57, 92, 104, 77, 100. Con varianza común, ajustar un modelo **separado**, uno **agrupado** y uno **jerárquico**. En cada uno, dar: (i) la media de la máquina 6; (ii) la predictiva de otra medida de la 6; (iii) la media de una máquina 7, nueva.

:::dist
Fundamental @ N @ y_{ij}\mid\theta_j,\sigma^2 @ \theta_j @ \sigma^2
A priori @ N @ \theta_j\mid\mu,\tau^2 @ \mu @ \tau^2
= Prioris del nivel superior @ \ap{f(\mu,\log\sigma,\tau)\propto1}
:::

**Solución**

:::paso p Paso 1. Separado y agrupado
? son casos del capítulo 3.
+ **Separado:** $\po{\theta_6\mid\y\sim\mathcal T_{24}(\bar y_6,\,s^2/5)}$, con $s^2$ de las seis. De la máquina 7 no dice nada
+ **Agrupado:** una sola media, $\po{\mu\mid\y\sim\mathcal T_{29}(\bar y,\,s^2/30)}$. Las siete máquinas son iguales
:::

:::paso p Paso 2. Jerárquico: condicionales
? las cuatro que alterna Gibbs.
$$\po{\theta_j\sim\mathcal N\left(\frac{\frac\mu{\tau^2}+\frac{5\bar y_j}{\sigma^2}}{\frac1{\tau^2}+\frac5{\sigma^2}},\;\frac1{\frac1{\tau^2}+\frac5{\sigma^2}}\right)},\qquad\po{\mu\sim\mathcal N\left(\bar\theta,\tfrac{\tau^2}6\right)}$$
$$\po{\sigma^2\sim\frac{\sum\sum(y_{ij}-\theta_j)^2}{\chi^2_{30}}},\qquad\po{\tau^2\sim\frac{\sum(\theta_j-\mu)^2}{\chi^2_5}}$$
:::

:::paso n Paso 3. Comparar
? medianas e intervalos del 95 % en la tabla de R.
+ Media de la 6: separado 86, agrupado 93, jerárquico 88
+ Media de la 7: el jerárquico da (51, 133)
:::

**Qué significa:** el jerárquico acerca la máquina 6 hacia las demás, según cuánto se parezcan. Y es el único que dice algo sensato de la 7: puede parecerse a cualquiera de las seis.

```r
y <- rbind(c(83, 92, 92, 46, 67), c(117, 109, 114, 104, 87), c(101, 93, 92, 86, 67),
           c(105, 119, 116, 102, 116), c(79, 97, 103, 79, 92), c(57, 92, 104, 77, 100))
yb <- rowMeans(y)
N <- 50000
set.seed(500)
s2 <- sum((y - yb)^2)/rchisq(N, 24)                    # separado
sep <- rnorm(N, yb[6], sqrt(s2/5))
sep.y <- rnorm(N, sep, sqrt(s2))
s2 <- sum((y - mean(y))^2)/rchisq(N, 29)               # agrupado
agr <- rnorm(N, mean(y), sqrt(s2/30))
agr.y <- rnorm(N, agr, sqrt(s2))
H <- matrix(NA, N, 3)                                  # jerárquico
th <- yb
mu <- mean(th)
for (i in 1:N) {
  s2 <- sum((y - th)^2)/rchisq(1, 30)
  t2 <- sum((th - mu)^2)/rchisq(1, 5)
  v <- 1/(1/t2 + 5/s2)
  th <- rnorm(6, v*(mu/t2 + 5*yb/s2), sqrt(v))
  mu <- rnorm(1, mean(th), sqrt(t2/6))
  H[i, ] <- c(th[6], rnorm(1, th[6], sqrt(s2)), rnorm(1, mu, sqrt(t2)))
}
H <- H[-(1:1000), ]
q <- function(x) quantile(x, c(0.025, 0.5, 0.975))
r <- rbind(media6.separado = q(sep), media6.agrupado = q(agr), media6.jerarquico = q(H[, 1]),
           nueva6.separado = q(sep.y), nueva6.agrupado = q(agr.y), nueva6.jerarquico = q(H[, 2]),
           media7.jerarquico = q(H[, 3]))
round(r, 1)
#>                   2.5%  50% 97.5%
#> media6.separado   72.8 86.0  99.2
#> media6.agrupado   86.3 92.9  99.6
#> media6.jerarquico 75.3 87.6  99.6
#> nueva6.separado   53.6 86.0 118.5
#> nueva6.agrupado   55.4 92.9 130.3
#> nueva6.jerarquico 55.6 87.6 120.1
#> media7.jerarquico 51.3 93.0 133.5
```
```python
import numpy as np
import pandas as pd
y = np.array([[83, 92, 92, 46, 67], [117, 109, 114, 104, 87], [101, 93, 92, 86, 67],
              [105, 119, 116, 102, 116], [79, 97, 103, 79, 92], [57, 92, 104, 77, 100]])
yb = y.mean(axis=1); N = 50000
rng = np.random.default_rng(500)
s2 = ((y.T - yb)**2).sum()/rng.chisquare(24, N)            # separado
sep = rng.normal(yb[5], np.sqrt(s2/5)); sep_y = rng.normal(sep, np.sqrt(s2))
s2 = ((y - y.mean())**2).sum()/rng.chisquare(29, N)        # agrupado
agr = rng.normal(y.mean(), np.sqrt(s2/30)); agr_y = rng.normal(agr, np.sqrt(s2))
H = np.empty((N, 3)); th = yb; mu = th.mean()              # jerárquico
for i in range(N):
    s2 = ((y.T - th)**2).sum()/rng.chisquare(30)
    t2 = ((th - mu)**2).sum()/rng.chisquare(5)
    v = 1/(1/t2 + 5/s2)
    th = rng.normal(v*(mu/t2 + 5*yb/s2), np.sqrt(v))
    mu = rng.normal(th.mean(), np.sqrt(t2/6))
    H[i] = th[5], rng.normal(th[5], np.sqrt(s2)), rng.normal(mu, np.sqrt(t2))
H = H[1000:]
r = {'media 6 separado': sep, 'media 6 agrupado': agr, 'media 6 jerárquico': H[:, 0], 'nueva 6 separado': sep_y,
     'nueva 6 agrupado': agr_y, 'nueva 6 jerárquico': H[:, 1], 'media 7 jerárquico': H[:, 2]}
for nombre, v in r.items(): print(f'{nombre:19}', np.quantile(v, [0.025, 0.5, 0.975]).round(1))
#> media 6 separado    [72.9 86.  99.4]
#> media 6 agrupado    [86.2 92.9 99.7]
#> media 6 jerárquico  [75.4 87.6 99.5]
#> nueva 6 separado    [ 53.5  86.  118.8]
#> nueva 6 agrupado    [ 55.3  93.  130.1]
#> nueva 6 jerárquico  [ 55.5  87.5 119.9]
#> media 7 jerárquico  [ 51.8  93.  135.1]
```

## Fuentes

### 21. Libros citados

Los enunciados son adaptaciones en español; las soluciones se escribieron con las etapas del curso.

- **[Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf).** Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A. y Rubin, D. B. *Bayesian Data Analysis*, 3.ª ed. CRC Press, Taylor & Francis. Las páginas son las de la edición impresa. Los autores ofrecen el PDF gratis para uso no comercial: al hacer clic en la cita se abre en esa página.
- **[Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm).** Lee, P. M. *Bayesian Statistics: An Introduction*, 4.ª ed. John Wiley & Sons. No está gratis en línea: el enlace lleva a la página del autor. Se consultó la edición electrónica, que **no trae número de página**: por eso se cita el capítulo y el ejercicio.
- **Solucionario de Gelman.** Gelman, A., Carlin, J., Stern, H. y Charnigo, R. *Solutions to some exercises from Bayesian Data Analysis, first edition* (3 de enero de 2003). Sigue la numeración de la 1.ª edición.
- **Solucionario de Lee.** Lee, P. M. *Appendix D: Answers to Exercises*, de *Bayesian Statistics: An Introduction*, 3.ª ed. Las páginas citadas son las de ese documento.

Donde el solucionario no coincide con el cálculo, hay un aviso ⚠️ con la explicación.

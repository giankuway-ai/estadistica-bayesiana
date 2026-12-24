# Libros · Capítulo 3: Modelos multiparamétricos

## Cómo usar este complemento

### 1. Qué trae y qué se dejó fuera

Ejercicios del capítulo 3 de Gelman y de los capítulos 2, 3 y 5 de Lee, resueltos con las etapas del profesor.

| Si quieres practicar | Ve a |
|---|---|
| Normal con media y varianza desconocidas | semillas, prueba con priori conjugada |
| Comparar dos medias | cerebros de pollo, dos analistas, huevos de cucú |
| Comparar dos varianzas | dos métodos, dos instrumentos |
| Dirichlet y multinomial | debate presidencial, Jeffreys de la trinomial |
| Comparar dos proporciones | betabloqueadores, radiación, penicilina |
| Sin fórmula cerrada | datos redondeados, binomial con N y θ desconocidos |

**No se repiten** porque ya están en la práctica dirigida: Gelman 3.1 (pregunta 12) y 3.9 (pregunta 13, con otra forma de escribir la priori).

Lo que no está en el libro lleva la marca **(añadido)**.

## Normal con media y varianza desconocidas

### 2. Peso seco de semillas

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 10; respuesta en su solucionario, p. 7)
>
> Pesos secos, en gramos, de diez plantas: 4.17, 5.58, 5.18, 6.11, 4.50, 4.61, 5.17, 4.53, 5.33 y 5.14. Dar intervalos del 90 % para la media y para la varianza.

:::dist
Fundamental @ N @ y_i\mid\mu,\sigma^2 @ \mu @ \sigma^2
= Priori no informativa @ \ap{f(\mu,\sigma^2)\propto(\sigma^2)^{-1}}
:::

**Solución**

:::paso v Paso 1. F.V.
? separar la media de la varianza.
+ $\sum(y_i-\mu)^2=(n-1)s^2+n(\bar y-\mu)^2$
$$\ve{L(\mu,\sigma^2)\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{(n-1)s^2+n(\mu-\bar y)^2}{2\sigma^2}\right\}}$$
:::

:::paso p Paso 2. Posterior de la varianza
? integrar $\mu$: es el núcleo de una normal y deja $(\sigma^2)^{1/2}$.
$$\po{f(\sigma^2\mid\y)}\propto(\sigma^2)^{-\left(\frac{n-1}2+1\right)}e^{-\frac{(n-1)s^2}{2\sigma^2}}$$
$$\boxed{\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(9,\,s^2)}},\quad(0.181,\;0.920)$$
:::

:::paso p Paso 3. Posterior de la media
? integrar $\sigma^2$: sale una t con $n-1$ grados.
$$\boxed{\po{\mu\mid\y\sim\mathcal T_9\left(\bar y,\,\tfrac{s^2}{n}\right)}},\quad(4.69,\;5.37)$$
+ $\bar y=5.032$ y $(n-1)s^2=3.060$
:::

El solucionario da (0.17, 0.84) para la varianza: es un HPD en escala logarítmica, y aquí es el central. La media coincide.

```r
y <- c(4.17, 5.58, 5.18, 6.11, 4.50, 4.61, 5.17, 4.53, 5.33, 5.14)
n <- length(y)
im <- mean(y) + qt(c(0.05, 0.95), n - 1)*sd(y)/sqrt(n)
iv <- (n - 1)*var(y)/qchisq(c(0.95, 0.05), n - 1)
im
iv
#> [1] 4.693993 5.370007
#> [1] 0.1808596 0.9202575
```
```python
import numpy as np
from scipy import stats
y = np.array([4.17, 5.58, 5.18, 6.11, 4.50, 4.61, 5.17, 4.53, 5.33, 5.14])
n = len(y); s2 = y.var(ddof=1)
print(stats.t.ppf([0.05, 0.95], n - 1, y.mean(), np.sqrt(s2/n)).round(6))
print(((n - 1)*s2/stats.chi2.ppf([0.95, 0.05], n - 1)).round(7))
#> [4.693993 5.370007]
#> [0.1808596 0.9202575]
```

### 3. Prueba con priori normal chi-cuadrado inversa

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 16; respuesta en su solucionario, p. 8)
>
> Los resultados de una prueba son $\mathcal N(\mu,\sigma^2)$. La priori es normal chi-cuadrado inversa con $\nu_0=4$, $\nu_0\sigma_0^2=350$, $k_0=1$ y $\mu_0=85$. En 100 datos, $\bar y=89$ y $s^2=30$. Hallar la posterior y comparar los HPD del 50 % para $\mu$ antes y después.

:::dist
A priori @ NX @ \mu,\sigma^2 @ 0
= Actualización @ \begin{gathered}k_n=k_0+n,\quad\nu_n=\nu_0+n\\\mu_n=\frac{k_0\mu_0+n\bar y}{k_n}\\\nu_n\sigma_n^2=\nu_0\sigma_0^2+(n-1)s^2+\frac{k_0n}{k_n}(\bar y-\mu_0)^2\end{gathered}
:::

**Solución**

:::paso p Paso 1. Posterior
? reemplazar en cada parámetro.
+ $k_n=101$ y $\nu_n=104$
+ $\mu_n=\frac{85+8900}{101}=88.96$
+ $\nu_n\sigma_n^2=350+2970+\frac{100}{101}(4)^2=3335.8$
$$\boxed{\po{\mu\mid\y\sim\mathcal T_{104}\left(88.96,\;0.318\right)}}$$
:::

:::paso n Paso 2. HPD del 50 %
? la marginal de $\mu$ es una t, simétrica.
+ Antes: $85\pm0.741\sqrt{\frac{350/4}{1}}$
$$\ap{(78.1,\;91.9)}$$
+ Después
$$\boxed{\po{(88.58,\;89.34)}}$$
:::

⚠️ **Diferencia con el solucionario:** para la priori da (75.6, 94.4). Con sus mismos números, $0.741\sqrt{87.5}=6.93$, y el intervalo es el de arriba. La posterior coincide.

```r
mn <- (1*85 + 100*89)/101
Sn <- 350 + 99*30 + 100/101*(89 - 85)^2
i0 <- 85 + qt(c(0.25, 0.75), 4)*sqrt(350/4/1)
i1 <- mn + qt(c(0.25, 0.75), 104)*sqrt(Sn/104/101)
rbind(i0, i1)
#>        [,1]     [,2]
#> i0 78.07141 91.92859
#> i1 88.57896 89.34183
```
```python
import numpy as np
from scipy import stats
mn = (1*85 + 100*89)/101
Sn = 350 + 99*30 + 100/101*(89 - 85)**2
c = [0.25, 0.75]
print(stats.t.ppf(c, 4, 85, np.sqrt(350/4/1)).round(5))
print(stats.t.ppf(c, 104, mn, np.sqrt(Sn/104/101)).round(5))
#> [78.07141 91.92859]
#> [88.57896 89.34183]
```

### 4. Una fórmula más estable para la suma de cuadrados

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 18; respuesta en su solucionario, p. 9)
>
> Demostrar que $n\bar y^2+k_0\mu_0^2-k_n\mu_n^2=\left(\frac1{k_0}+\frac1n\right)^{-1}(\bar y-\mu_0)^2$, con $k_n=k_0+n$ y $\mu_n=\frac{k_0\mu_0+n\bar y}{k_n}$.

**Solución**

:::paso n Demostración
? reemplazar $\mu_n$ y poner denominador común $k_n$.
$$\frac{(n+k_0)(n\bar y^2+k_0\mu_0^2)-(k_0\mu_0+n\bar y)^2}{k_n}$$
+ Desarrollamos y tachamos $n^2\bar y^2$ y $k_0^2\mu_0^2$, que aparecen con signo contrario
$$\frac{nk_0\bar y^2+nk_0\mu_0^2-2nk_0\bar y\mu_0}{k_n}=\boxed{\frac{nk_0}{n+k_0}(\bar y-\mu_0)^2}$$
+ Y $\frac{nk_0}{n+k_0}=\left(\frac1{k_0}+\frac1n\right)^{-1}$
:::

**Qué significa:** es el tercer término de $\nu_n\sigma_n^2$: mide cuánto contradicen los datos a la priori. En esta forma no se restan números grandes casi iguales, y la computadora pierde menos precisión.

### 5. Medidas redondeadas

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=90), ejercicio 3.5, p. 80)
>
> Un objeto se pesa cinco veces y se anota redondeado a la libra: 10, 10, 12, 11 y 9. Los pesos sin redondear son $\mathcal N(\mu,\sigma^2)$, con priori no informativa.
>
> **a.** Hallar la posterior como si los datos fueran exactos.
>
> **b.** Hallar la posterior correcta, con el redondeo.
>
> **c.** Comparar.
>
> **d.** Si $z_i$ son los pesos sin redondear, hallar la media posterior de $(z_1-z_2)^2$.

:::dist
Fundamental @ N @ z_i\mid\mu,\sigma^2 @ \mu @ \sigma^2
= Priori no informativa @ \ap{f(\mu,\sigma^2)\propto(\sigma^2)^{-1}}
:::

> **💡 Pistas**
>
> - Anotar 10 significa que el peso está entre 9.5 y 10.5.
> - Usa una malla en $(\mu,\log\sigma)$: ahí la priori es constante.

**Solución**

:::paso p Paso 1 (a). Sin redondeo
? el caso conocido, con $\bar y=10.4$ y $s^2=1.3$.
$$\boxed{\begin{gathered}\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(4,\,1.3)}\\\po{\mu\mid\sigma^2,\y\sim\mathcal N(10.4,\,\sigma^2/5)}\end{gathered}}$$
:::

:::paso v Paso 2 (b). F.V. con redondeo
? cada dato es un intervalo, no un punto.
$$\ve{L(\mu,\sigma)=\prod_{i=1}^5\left[\Phi\left(\tfrac{y_i+0.5-\mu}\sigma\right)-\Phi\left(\tfrac{y_i-0.5-\mu}\sigma\right)\right]}$$
+ Por la priori $\ap{\sigma^{-2}}$ da la posterior. No tiene fórmula conocida: se simula en una malla
:::

:::paso n Paso 3 (c). Comparar
? media y desviación de cada una.
+ Las dos dan casi la misma media de $\mu$. Con redondeo, $\sigma$ puede ser algo más chica, porque parte de la variación es del redondeo
:::

:::paso n Paso 4 (d). Pesos sin redondear
? para cada $(\mu,\sigma)$ simulado, sacar $z_1$ y $z_2$ de la normal cortada en (9.5, 10.5).
$$\boxed{E[(z_1-z_2)^2\mid\y]\approx0.16}$$
+ Los dos se anotaron como 10, pero no son iguales
:::

```r
y <- c(10, 10, 12, 11, 9)
set.seed(500)
mu <- seq(3, 18, length = 300)
ls <- seq(-2, 4, length = 300)
g <- expand.grid(mu = mu, ls = ls)
a <- b <- 0
for (yi in y) {
  a <- a + dnorm(yi, g$mu, exp(g$ls), log = TRUE)
  b <- b + log(pnorm(yi + 0.5, g$mu, exp(g$ls)) - pnorm(yi - 0.5, g$mu, exp(g$ls)))
}
simula <- function(l) g[sample(nrow(g), 20000, TRUE, exp(l - max(l))), ]
A <- simula(a)
B <- simula(b)
res <- function(x) round(c(media = mean(x), quantile(x, c(0.025, 0.5, 0.975))), 2)
rbind(mu.exacto = res(A$mu), mu.redondeo = res(B$mu),
      sigma.exacto = res(exp(A$ls)), sigma.redondeo = res(exp(B$ls)))
z <- function() {
  u <- runif(20000)
  lo <- pnorm(9.5, B$mu, exp(B$ls))
  hi <- pnorm(10.5, B$mu, exp(B$ls))
  qnorm(lo + u*(hi - lo), B$mu, exp(B$ls))
}
e <- mean((z() - z())^2)
e
#>                media 2.5%   50% 97.5%
#> mu.exacto      10.40 8.97 10.42 11.83
#> mu.redondeo    10.40 9.02 10.37 11.78
#> sigma.exacto    1.43 0.67  1.23  3.29
#> sigma.redondeo  1.37 0.61  1.18  3.22
#> [1] 0.1573149
```
```python
import numpy as np
from scipy import stats
import pandas as pd
y = [10, 10, 12, 11, 9]
rng = np.random.default_rng(500)
mu, ls = [v.ravel() for v in np.meshgrid(np.linspace(3, 18, 300), np.linspace(-2, 4, 300))]
F = stats.norm(mu, np.exp(ls))
a = sum(F.logpdf(yi) for yi in y)
b = sum(np.log(F.cdf(yi + 0.5) - F.cdf(yi - 0.5)) for yi in y)
def simula(l):
    p = np.exp(l - l.max())
    i = rng.choice(len(p), 20000, p=p/p.sum())
    return mu[i], np.exp(ls[i])
A, B = simula(a), simula(b)
res = lambda x: [x.mean(), *np.quantile(x, [0.025, 0.5, 0.975])]
print(pd.DataFrame([res(A[0]), res(B[0]), res(A[1]), res(B[1])], ['mu exacto', 'mu redondeo', 'sigma exacto', 'sigma redondeo'], ['media', 'q025', 'q500', 'q975']).round(2).to_string())
post = stats.norm(*B)
z = lambda: post.ppf(rng.uniform(post.cdf(9.5), post.cdf(10.5)))
print(((z() - z())**2).mean().round(4))
#>                 media  q025   q500   q975
#> mu exacto       10.40  8.97  10.37  11.83
#> mu redondeo     10.40  9.02  10.42  11.78
#> sigma exacto     1.43  0.69   1.23   3.29
#> sigma redondeo   1.36  0.61   1.18   3.22
#> 0.1574
```

### 6. Normal multivariada: completar cuadrados con matrices

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=92), ejercicio 3.13, p. 82)
>
> $\underline y_i\mid\underline\mu\sim\mathcal N_d(\underline\mu,\Sigma)$ con $\Sigma$ conocida, y $\underline\mu\sim\mathcal N_d(\underline\mu_0,\Lambda_0)$. Hallar la posterior de $\underline\mu$.

**Solución**

:::paso v Paso 1. Juntar exponentes
? fundamental y priori, sin el $-\frac12$.
$$(\underline\mu-\underline\mu_0)^T\Lambda_0^{-1}(\underline\mu-\underline\mu_0)+\sum_i(\underline y_i-\underline\mu)^T\Sigma^{-1}(\underline y_i-\underline\mu)$$
+ Desarrollamos y dejamos lo que tiene $\underline\mu$
$$\underline\mu^T(\Lambda_0^{-1}+n\Sigma^{-1})\underline\mu-2\underline\mu^T(\Lambda_0^{-1}\underline\mu_0+n\Sigma^{-1}\bar{\underline y})$$
:::

:::paso p Paso 2. Completar cuadrados
? comparar con $(\underline\mu-\underline\mu_n)^T\Lambda_n^{-1}(\underline\mu-\underline\mu_n)$, que da $\underline\mu^T\Lambda_n^{-1}\underline\mu-2\underline\mu^T\Lambda_n^{-1}\underline\mu_n$.
$$\boxed{\begin{gathered}\po{\underline\mu\mid\y\sim\mathcal N_d(\underline\mu_n,\Lambda_n)}\\\Lambda_n^{-1}=\Lambda_0^{-1}+n\Sigma^{-1}\\\underline\mu_n=\Lambda_n(\Lambda_0^{-1}\underline\mu_0+n\Sigma^{-1}\bar{\underline y})\end{gathered}}$$
:::

**Qué significa:** es la misma cuenta del caso con un parámetro, cambiando «dividir entre la varianza» por «multiplicar por la inversa».

### 7. Serie de tiempo: qué dicen los vecinos

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=92), ejercicio 3.15, p. 82)
>
> $y_t\mid y_{t-1},y_{t-2},\dots\sim\mathcal N(0.8\,y_{t-1},\,1)$.
>
> **a.** Demostrar que $y_t$, dados todos los demás, depende solo de $y_{t-1}$ e $y_{t+1}$.
>
> **b.** Hallar esa distribución.

:::dist
Fundamental @ N @ y_t\mid y_{t-1} @ 0.8\,y_{t-1} @ 1
:::

**Solución**

:::paso n Paso 1 (a). Conjunta
? el producto de todas las condicionales, viendo dónde sale $y_t$.
+ Solo en dos factores: $f(y_t\mid y_{t-1})$ y $f(y_{t+1}\mid y_t)$. Lo demás es constante
$$f(y_t\mid\text{resto})\propto e^{-\frac12(y_t-0.8y_{t-1})^2}\,e^{-\frac12(y_{t+1}-0.8y_t)^2}$$
:::

:::paso n Paso 2 (b). Completar cuadrados
? juntar $y_t^2$ y $y_t$.
$$(1+0.64)\,y_t^2-2\,y_t\,(0.8y_{t-1}+0.8y_{t+1})$$
+ Varianza $\frac1{1.64}=0.610$ y media $\frac{0.8}{1.64}(y_{t-1}+y_{t+1})$
$$\boxed{y_t\mid\text{resto}\sim\mathcal N\left(0.488\,(y_{t-1}+y_{t+1}),\;0.610\right)}$$
:::

**Qué significa:** son las condicionales completas que usa el muestreo de Gibbs. Conocer también el futuro baja la varianza de 1 a 0.61.

## Comparar dos medias y dos varianzas

### 8. Calcio en cerebros de pollo

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=89), ejercicio 3.3, p. 79)
>
> Flujo de calcio en dos grupos de pollos. Control: 32 pollos, media 1.013, desviación 0.24. Tratados con campos magnéticos: 36 pollos, media 1.173, desviación 0.20. Los datos son normales y la priori es uniforme en $(\mu_c,\mu_t,\log\sigma_c,\log\sigma_t)$.
>
> **a.** Hallar la posterior de cada media.
>
> **b.** Dar un intervalo del 95 % para $\mu_t-\mu_c$.

:::dist
Fundamental @ N @ y_i\mid\mu,\sigma^2 @ \mu @ \sigma^2
= Marginal de la media, con priori no informativa @ \po{\mu\mid\y\sim\mathcal T_{n-1}\left(\bar y,\,\tfrac{s^2}n\right)}
:::

**Solución**

:::paso p Paso 1 (a). Cada grupo
? la posterior se separa en dos: grupos y prioris independientes.
$$\boxed{\begin{gathered}\po{\mu_c\mid\y\sim\mathcal T_{31}(1.013,\,0.24^2/32)}\\\po{\mu_t\mid\y\sim\mathcal T_{35}(1.173,\,0.20^2/36)}\end{gathered}}$$
:::

:::paso n Paso 2 (b). La diferencia
? restar dos t independientes no da una distribución conocida: se simula.
$$\boxed{\mu_t-\mu_c:\;(0.05,\;0.27)}$$
+ No contiene al 0 y $\Pr(\mu_t>\mu_c\mid\y)=0.998$: el tratamiento sube el flujo
:::

```r
set.seed(500)
mu.c <- 1.013 + 0.24/sqrt(32)*rt(100000, 31)
mu.t <- 1.173 + 0.20/sqrt(36)*rt(100000, 35)
d <- mu.t - mu.c
q <- quantile(d, c(0.025, 0.975))
q
mean(d > 0)
#>      2.5%     97.5%
#> 0.0503230 0.2700769
#> [1] 0.9975
```
```python
import numpy as np
rng = np.random.default_rng(500)
mu_c = 1.013 + 0.24/np.sqrt(32)*rng.standard_t(31, 100000)
mu_t = 1.173 + 0.20/np.sqrt(36)*rng.standard_t(35, 100000)
d = mu_t - mu_c
print(np.quantile(d, [0.025, 0.975]).round(5))
print((d > 0).mean())
#> [0.04971 0.26966]
#> 0.99736
```

### 9. Dos analistas, mismos días

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 1; respuesta en su solucionario, p. 16)
>
> Dos analistas miden el porcentaje de amoníaco durante 9 días. A: 12.04, 12.37, 12.35, 12.43, 12.34, 12.36, 12.48, 12.33, 12.33. B: 12.18, 12.37, 12.38, 12.36, 12.47, 12.48, 12.57, 12.28, 12.42. Dar un intervalo del 90 % para la diferencia media $\theta$.

:::dist
Fundamental @ N @ w_i\mid\theta,\sigma^2 @ \theta @ \sigma^2
= Priori no informativa @ \ap{f(\theta,\sigma^2)\propto(\sigma^2)^{-1}}
:::

> **💡 Pistas**
>
> - Están emparejados por día. Trabaja con $w_i=B_i-A_i$.

**Solución**

:::paso n Paso 1. Reducir a una muestra
? las diferencias por día.
+ $\bar w=0.0533$ y $s=0.0789$, con $n=9$
:::

:::paso p Paso 2. Posterior
? la t de una media.
$$\boxed{\po{\theta\mid\underline w\sim\mathcal T_8\left(0.053,\;\tfrac{0.0789^2}9\right)}},\quad(0.004,\;0.102)$$
:::

El solucionario primero supone la varianza conocida y da (0.010, 0.097); después avisa que lo correcto es la t con 8 grados, que es la de arriba.

**Qué significa:** el 0 queda fuera por poco: B mide un poco más alto que A.

```r
A <- c(12.04, 12.37, 12.35, 12.43, 12.34, 12.36, 12.48, 12.33, 12.33)
B <- c(12.18, 12.37, 12.38, 12.36, 12.47, 12.48, 12.57, 12.28, 12.42)
w <- B - A
i <- mean(w) + qt(c(0.05, 0.95), 8)*sd(w)/3
i
#> [1] 0.004428045 0.102238622
```
```python
import numpy as np
from scipy import stats
A = np.array([12.04, 12.37, 12.35, 12.43, 12.34, 12.36, 12.48, 12.33, 12.33])
B = np.array([12.18, 12.37, 12.38, 12.36, 12.47, 12.48, 12.57, 12.28, 12.42])
w = B - A
print(stats.t.ppf([0.05, 0.95], 8, w.mean(), w.std(ddof=1)/3).round(8))
#> [0.00442804 0.10223862]
```

### 10. Pares con varianzas distintas

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 3; respuesta en su solucionario, p. 16)
>
> $x_i\sim\mathcal N(\theta,\sigma_i^2)$ e $y_i\sim\mathcal N(\theta,\sigma_i^2)$ son independientes para $i=1,\dots,n$, pero las $\sigma_i^2$ no son iguales entre sí. ¿Qué estadístico usarías para $\theta$?

:::dist
Fundamental @ N @ x_i\mid\theta,\sigma_i^2 @ \theta @ \sigma_i^2
:::

**Solución**

:::paso n Demostración
? separar cada par en suma y resta.
+ $x_i+y_i\sim\mathcal N(2\theta,2\sigma_i^2)$ y $x_i-y_i\sim\mathcal N(0,2\sigma_i^2)$, independientes entre sí
+ La suma informa sobre $\theta$ y la resta, sobre $\sigma_i^2$
$$\sum(x_i+y_i)\sim\mathcal N\left(2n\theta,\;2\textstyle\sum\sigma_i^2\right)$$
+ $\sum(x_i-y_i)^2$ tiene media $2\sum\sigma_i^2$: estima justo la varianza que hace falta
$$\boxed{t=\frac{\sum(x_i+y_i)-2n\theta}{\sqrt{\sum(x_i-y_i)^2}}},\qquad\hat\theta=\frac{\sum(x_i+y_i)}{2n}$$
:::

⚠️ **Cuidado con el solucionario:** dice que $t$ tiene una t de Student con $n$ grados, y estima $\theta$ con $\frac12\sum(x_i+y_i)$, donde falta dividir entre $n$. La t con $n$ grados es exacta solo si las $\sigma_i^2$ son iguales; si no, es una aproximación.

### 11. Dos analistas con muestras distintas

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 5; respuesta en su solucionario, p. 17)
>
> Porcentaje de fibra. A: 12.38, 12.53, 12.25, 12.37, 12.48, 12.58, 12.43, 12.43, 12.30. B: 12.25, 12.45, 12.31, 12.31, 12.30, 12.20, 12.25, 12.25, 12.26, 12.42, 12.17, 12.09. Dar un intervalo del 90 % para la diferencia de medias:
>
> **a.** si las dos desviaciones son 0.1; **b.** si solo se sabe que son iguales.

:::dist
Fundamental @ N @ x_i\mid\lambda,\sigma^2 @ \lambda @ \sigma^2
= Priori no informativa @ \ap{f(\lambda,\mu,\sigma^2)\propto(\sigma^2)^{-1}}
:::

**Solución**

:::paso p Paso 1 (a). Varianza conocida
? cada media tiene posterior normal; al restar, se suman las varianzas.
+ $\bar x=12.417$ con $m=9$ e $\bar y=12.272$ con $n=12$
$$\boxed{\po{\delta\mid\underline x,\y\sim\mathcal N\left(0.145,\;0.1^2\left(\tfrac19+\tfrac1{12}\right)\right)}}$$
+ Intervalo: (0.072, 0.218)
:::

:::paso p Paso 2 (b). Varianza común desconocida
? juntar las dos sumas de cuadrados, con $\nu=m+n-2=19$.
$$s^2=\frac{8s_x^2+11s_y^2}{19}=0.01034$$
$$\boxed{\po{\delta\mid\underline x,\y\sim\mathcal T_{19}\left(\bar x-\bar y,\;s^2\left(\tfrac19+\tfrac1{12}\right)\right)}}$$
+ Intervalo: (0.067, 0.223)
:::

El solucionario da (0.077, 0.223) y (0.072, 0.228): parte de la diferencia redondeada a 0.15.

```r
A <- c(12.38, 12.53, 12.25, 12.37, 12.48, 12.58, 12.43, 12.43, 12.30)
B <- c(12.25, 12.45, 12.31, 12.31, 12.30, 12.20, 12.25, 12.25, 12.26,
       12.42, 12.17, 12.09)
d <- mean(A) - mean(B)
ia <- d + qnorm(c(0.05, 0.95))*0.1*sqrt(1/9 + 1/12)
s2 <- (8*var(A) + 11*var(B))/19
ib <- d + qt(c(0.05, 0.95), 19)*sqrt(s2*(1/9 + 1/12))
rbind(ia, ib)
#>          [,1]      [,2]
#> ia 0.07246877 0.2175312
#> ib 0.06748545 0.2225145
```
```python
import numpy as np
from scipy import stats
A = np.array([12.38, 12.53, 12.25, 12.37, 12.48, 12.58, 12.43, 12.43, 12.30])
B = np.array([12.25, 12.45, 12.31, 12.31, 12.30, 12.20, 12.25, 12.25, 12.26, 12.42, 12.17, 12.09])
d = A.mean() - B.mean()
c = [0.05, 0.95]
print(stats.norm.ppf(c, d, 0.1*np.sqrt(1/9 + 1/12)).round(8))
s2 = (8*A.var(ddof=1) + 11*B.var(ddof=1))/19
print(stats.t.ppf(c, 19, d, np.sqrt(s2*(1/9 + 1/12))).round(8))
#> [0.07246877 0.21753123]
#> [0.06748545 0.22251455]
```

### 12. Una muestra con el doble de varianza

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 6; respuesta en su solucionario, p. 17)
>
> $x_1,\dots,x_m\sim\mathcal N(\lambda,\sigma^2)$ e $y_1,\dots,y_n\sim\mathcal N(\mu,2\sigma^2)$. Con priori $f(\lambda,\mu,\sigma^2)\propto1/\sigma^2$, hallar las posteriores de $\sigma^2$ y de $\delta=\lambda-\mu$.

:::dist
Fundamental @ N @ x_i\mid\lambda,\sigma^2 @ \lambda @ \sigma^2
Fundamental @ N @ y_i\mid\mu,\sigma^2 @ \mu @ 2\sigma^2
:::

**Solución**

:::paso v Paso 1. F.V.
? con $S_x=\sum(x_i-\bar x)^2$ y $S_y=\sum(y_i-\bar y)^2$.
$$\ve{L\propto(\sigma^2)^{-\frac{m+n}2}\exp\left\{-\frac{S_x+m(\lambda-\bar x)^2+\frac12S_y+\frac n2(\mu-\bar y)^2}{2\sigma^2}\right\}}$$
:::

:::paso p Paso 2. Varianza
? integrar $\lambda$ y $\mu$: cada una deja $(\sigma^2)^{1/2}$.
+ Sea $S=S_x+\frac12S_y$ y $\nu=m+n-2$
$$\boxed{\po{\sigma^2\mid\underline x,\y\sim\chi^2\text{-inv}\left(\nu,\,\tfrac S\nu\right)}}$$
:::

:::paso p Paso 3. Diferencia
? dado $\sigma^2$, $\lambda\sim\mathcal N(\bar x,\frac{\sigma^2}m)$ y $\mu\sim\mathcal N(\bar y,\frac{2\sigma^2}n)$.
+ Restamos y luego integramos $\sigma^2$, que convierte la normal en t
$$\boxed{\po{\delta\mid\underline x,\y\sim\mathcal T_\nu\left(\bar x-\bar y,\;\tfrac S\nu\left(\tfrac1m+\tfrac2n\right)\right)}}$$
:::

**Qué significa:** basta dividir entre 2 la suma de cuadrados de $y$ y poner $\frac2n$. Sirve cuando se conoce la razón entre varianzas.

### 13. Huevos de cucú

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 8; respuesta en su solucionario, p. 18)
>
> Longitud (mm) de huevos de cucú en nidos de dos especies. Acentor: 22.0, 23.9, 20.9, 23.8, 25.0, 24.0, 21.7, 23.8, 22.8, 23.1. Carricero: 23.2, 22.0, 22.2, 21.2, 21.6, 21.9, 22.0, 22.9, 22.8. Sin suponer varianzas iguales, dar un intervalo del 90 % para la diferencia de medias.

:::dist
Fundamental @ N @ y_i\mid\mu,\sigma^2 @ \mu @ \sigma^2
= Marginal de la media, con priori no informativa @ \po{\mu\mid\y\sim\mathcal T_{n-1}\left(\bar y,\,\tfrac{s^2}n\right)}
:::

**Solución**

:::paso p Paso 1. Cada especie
? dos t independientes.
$$\begin{gathered}\po{\mu_A\mid\y\sim\mathcal T_9(23.1,\,1.253^2/10)}\\\po{\mu_C\mid\y\sim\mathcal T_8(22.2,\,0.650^2/9)}\end{gathered}$$
:::

:::paso n Paso 2. Diferencia
? simular y restar (problema de Behrens-Fisher).
$$\boxed{\mu_A-\mu_C:\;(0.06,\;1.73)}$$
:::

⚠️ **Diferencia con el solucionario:** da (−1.54, −0.26), con las especies en orden contrario y un percentil de Behrens de 1.42. Al simular, el percentil es cerca de 1.8, así que ese intervalo sale demasiado corto.

```r
A <- c(22.0, 23.9, 20.9, 23.8, 25.0, 24.0, 21.7, 23.8, 22.8, 23.1)
C <- c(23.2, 22.0, 22.2, 21.2, 21.6, 21.9, 22.0, 22.9, 22.8)
set.seed(500)
d <- mean(A) - mean(C) + sd(A)/sqrt(10)*rt(200000, 9) - sd(C)/3*rt(200000, 8)
q <- quantile(d, c(0.05, 0.95))
q
(q[2] - 0.9)/sqrt(var(A)/10 + var(C)/9)   # percentil estandarizado
#>         5%        95%
#> 0.06273218 1.73314539
#>      95%
#> 1.844364
```
```python
import numpy as np
A = np.array([22.0, 23.9, 20.9, 23.8, 25.0, 24.0, 21.7, 23.8, 22.8, 23.1])
C = np.array([23.2, 22.0, 22.2, 21.2, 21.6, 21.9, 22.0, 22.9, 22.8])
sA, sC = A.std(ddof=1), C.std(ddof=1)
rng = np.random.default_rng(500)
d = A.mean() - C.mean() + sA/np.sqrt(10)*rng.standard_t(9, 200000) - sC/3*rng.standard_t(8, 200000)
q = np.quantile(d, [0.05, 0.95])
print(q.round(6))
print(((q[1] - 0.9)/np.sqrt(sA**2/10 + sC**2/9)).round(6))   # percentil estandarizado
#> [0.063897 1.739924]
#> 1.85937
```

### 14. Cociente de dos varianzas: aparece la F

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=92), ejercicio 3.10, p. 82)
>
> Dos muestras normales independientes, con priori $f(\mu_j,\sigma_j^2)\propto\sigma_j^{-2}$ en cada una. Demostrar que $\frac{s_1^2/s_2^2}{\sigma_1^2/\sigma_2^2}\mid\y$ tiene distribución $F$ con $n_1-1$ y $n_2-1$ grados.

:::dist
= Posterior de cada varianza @ \po{\sigma_j^2\mid\y\sim\chi^2\text{-inv}(n_j-1,\,s_j^2)}
:::

**Solución**

:::paso n Paso 1. De la inversa a la chi-cuadrado
? cambio de variable $w_j=\frac{(n_j-1)s_j^2}{\sigma_j^2}$.
+ $\sigma_j^2\propto w_j^{-1}$ y el jacobiano es $\propto w_j^{-2}$
$$f(w_j)\propto w_j^{\frac{n_j-1}2+1}e^{-w_j/2}\cdot w_j^{-2}=w_j^{\frac{n_j-1}2-1}e^{-w_j/2}$$
+ Es una $\chi^2_{n_j-1}$
:::

:::paso n Paso 2. Cociente
? dos chi-cuadrado independientes, cada una entre sus grados.
$$\boxed{\frac{w_1/(n_1-1)}{w_2/(n_2-1)}=\frac{s_1^2/\sigma_1^2}{s_2^2/\sigma_2^2}\;\Big|\;\y\sim F(n_1-1,\,n_2-1)}$$
:::

### 15. ¿Qué método es más preciso?

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 12; respuesta en su solucionario, p. 18)
>
> Dos métodos microscópicos. A: 15 medidas, varianza 7.533. B: 25 medidas, varianza 1.112. Dar un intervalo del 95 % para $\kappa=\sigma_A^2/\sigma_B^2$.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 13; respuesta en su solucionario, p. 18): con dos instrumentos y 10 medidas en cada uno, una desviación muestral es el triple de la otra. Dar un intervalo del 99 % para la razón de las **desviaciones**.

:::dist
= Resultado del ejercicio anterior @ \frac{s_1^2/s_2^2}{\sigma_1^2/\sigma_2^2}\;\Big|\;\y\sim F(n_1-1,\,n_2-1)
:::

**Solución**

:::paso p Paso 1. Métodos
? despejar $\kappa$: es la razón muestral dividida entre una F(14, 24), o por una F(24, 14).
$$\frac{7.533}{1.112}=6.77,\qquad\boxed{\kappa:\;(2.75,\;18.89)}$$
+ No contiene al 1: B es más preciso
:::

:::paso p Paso 2. Instrumentos
? razón de desviaciones 3, luego razón de varianzas 9.
+ Hallamos el intervalo para la razón de varianzas y sacamos raíz
$$\sqrt{9\cdot F_{0.005}(9,9)},\;\sqrt{9\cdot F_{0.995}(9,9)}$$
$$\boxed{(1.17,\;7.67)}$$
:::

⚠️ **Diferencia con el solucionario:** en el primero da (2.5, 16.9), con tablas y otra convención de intervalo. En el segundo da (0.67, 4.43) porque usa 3 como razón de **varianzas**; el enunciado dice desviaciones, y entonces es 9. Cambia la conclusión: el 1 queda fuera.

```r
k <- 7.533/1.112
i1 <- k*qf(c(0.025, 0.975), 24, 14)
i2 <- sqrt(9*qf(c(0.005, 0.995), 9, 9))
rbind(i1, i2)
#>        [,1]      [,2]
#> i1 2.745223 18.892191
#> i2 1.172995  7.672666
```
```python
import numpy as np
from scipy import stats
k = 7.533/1.112
print((k*stats.f.ppf([0.025, 0.975], 24, 14)).round(6))
print(np.sqrt(9*stats.f.ppf([0.005, 0.995], 9, 9)).round(6))
#> [ 2.745223 18.892191]
#> [1.172995 7.672666]
```

### 16. De la F a la beta

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 11; respuesta en su solucionario, p. 18)
>
> Demostrar que si $x\sim F(\nu_1,\nu_2)$, entonces $\frac{\nu_1x}{\nu_2+\nu_1x}\sim\mathcal{BE}\left(\frac{\nu_1}2,\frac{\nu_2}2\right)$.

:::dist
Fundamental @ F @ x @ \nu_1 @ \nu_2
:::

**Solución**

:::paso n Demostración
? cambio de variable. Sea $w$ el cociente.
+ $1-w=\frac{\nu_2}{\nu_2+\nu_1x}$, así que $x=\frac{\nu_2}{\nu_1}\cdot\frac w{1-w}$ y $\frac{dx}{dw}\propto(1-w)^{-2}$
+ $f(x)\propto x^{\nu_1/2-1}(\nu_2+\nu_1x)^{-(\nu_1+\nu_2)/2}$. Reemplazamos, con $\nu_2+\nu_1x\propto(1-w)^{-1}$
$$f(w)\propto\left(\frac w{1-w}\right)^{\frac{\nu_1}2-1}(1-w)^{\frac{\nu_1+\nu_2}2}(1-w)^{-2}$$
+ Juntamos exponentes de $1-w$: $-\frac{\nu_1}2+1+\frac{\nu_1+\nu_2}2-2=\frac{\nu_2}2-1$
$$\boxed{f(w)\propto w^{\frac{\nu_1}2-1}(1-w)^{\frac{\nu_2}2-1}}$$
:::

## Multinomial, Dirichlet y uniforme

### 17. El debate presidencial

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=89), ejercicio 3.2, p. 79)
>
> Encuesta en EE. UU. antes y después de un debate, con 639 personas distintas en cada una. Antes: Bush 294, Dukakis 307, otros 38. Después: 288, 332 y 19. Sea $\alpha_j$ la proporción de Bush entre quienes prefieren a uno de los dos. ¿Con qué probabilidad subió Bush?

:::dist
Fundamental @ M @ \y\mid\underline\theta @ 639
A priori @ D @ \underline\theta @ 1
:::

> **💡 Pistas**
>
> - Por la pregunta 12 de la práctica, $\alpha=\frac{\theta_1}{\theta_1+\theta_2}$ tiene posterior beta.

**Solución**

:::paso p Paso 1. Posterior de cada encuesta
? sumar 1 a cada conteo.
$$\begin{gathered}\po{\underline\theta_1\mid\y\sim D(295,\,308,\,39)}\\\po{\underline\theta_2\mid\y\sim D(289,\,333,\,20)}\end{gathered}$$
:::

:::paso p Paso 2. Proporción entre dos candidatos
? la tercera categoría no interviene.
$$\boxed{\po{\alpha_1\mid\y\sim\mathcal{BE}(295,308)},\quad\po{\alpha_2\mid\y\sim\mathcal{BE}(289,333)}}$$
:::

:::paso n Paso 3. Comparar
? simular la diferencia.
$$\boxed{\Pr(\alpha_2>\alpha_1\mid\y)\approx0.195}$$
:::

**Qué significa:** hay 81 % de probabilidad de que Bush bajara. El solucionario da 19 % para la subida.

```r
set.seed(500)
d <- rbeta(100000, 289, 333) - rbeta(100000, 295, 308)
mean(d > 0)
quantile(d, c(0.025, 0.5, 0.975))
#> [1] 0.19452
#>        2.5%         50%       97.5%
#> -0.08092753 -0.02471419  0.03139652
```
```python
import numpy as np
rng = np.random.default_rng(500)
d = rng.beta(289, 333, 100000) - rng.beta(295, 308, 100000)
print((d > 0).mean())
print(np.quantile(d, [0.025, 0.5, 0.975]).round(7))
#> 0.19428
#> [-0.0807712 -0.0247351  0.031203 ]
```

### 18. La trinomial es familia exponencial, y su Jeffreys

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 15; respuesta en su solucionario, p. 7)
>
> $(x,y,z)$ es trinomial con índice $n$ y probabilidades $\pi$, $\rho$ y $1-\pi-\rho$. Demostrar que pertenece a la familia exponencial de dos parámetros.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 10; respuesta en su solucionario, p. 10): hallar la priori de Jeffreys para $(\pi,\rho)$.

:::dist
= Fundamental @ \fu{f(x,y,z)=\frac{n!}{x!\,y!\,z!}\pi^x\rho^y(1-\pi-\rho)^z}
= Jeffreys con varios parámetros @ \ap{f(\pi,\rho)\propto\sqrt{\det I(\pi,\rho)}}
:::

**Solución**

:::paso f Paso 1. Familia exponencial
? reemplazar $z=n-x-y$ y escribir todo como exponencial.
$$\frac{n!}{x!\,y!\,z!}(1-\pi-\rho)^n\exp\left\{x\log\tfrac\pi{1-\pi-\rho}+y\log\tfrac\rho{1-\pi-\rho}\right\}$$
+ Los dos parámetros naturales son los logaritmos que multiplican a $x$ y a $y$
:::

:::paso n Paso 2. Derivadas
? $\log L=x\log\pi+y\log\rho+z\log(1-\pi-\rho)$. Sea $\kappa=1-\pi-\rho$.
$$\begin{gathered}\frac{\partial^2}{\partial\pi^2}=-\frac x{\pi^2}-\frac z{\kappa^2},\quad\frac{\partial^2}{\partial\rho^2}=-\frac y{\rho^2}-\frac z{\kappa^2}\\\frac{\partial^2}{\partial\pi\,\partial\rho}=-\frac z{\kappa^2}\end{gathered}$$
:::

:::paso n Paso 3. Información
? esperanzas: $E(x)=n\pi$, $E(y)=n\rho$, $E(z)=n\kappa$.
$$I=n\begin{pmatrix}\frac1\pi+\frac1\kappa&\frac1\kappa\\\frac1\kappa&\frac1\rho+\frac1\kappa\end{pmatrix}$$
+ Determinante: el producto cruzado cancela $\frac1{\kappa^2}$
$$\det I=n^2\left(\frac1{\pi\rho}+\frac1{\pi\kappa}+\frac1{\rho\kappa}\right)=n^2\,\frac{\kappa+\rho+\pi}{\pi\rho\kappa}=\frac{n^2}{\pi\rho\kappa}$$
:::

:::paso a Paso 4. A priori
? la raíz.
$$\boxed{\ap{f(\pi,\rho)\propto\pi^{-1/2}\rho^{-1/2}(1-\pi-\rho)^{-1/2}}=D(\tfrac12,\tfrac12,\tfrac12)}$$
:::

**Qué significa:** extiende la beta(1/2, 1/2) de la binomial, y es propia. (El solucionario escribe $n$ en lugar de $n^2$; no afecta, es constante.)

### 19. Uniforme con los dos extremos desconocidos

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 12; respuesta en su solucionario, p. 10)
>
> Se toma una muestra de una uniforme$(\alpha,\beta)$ con ambos extremos desconocidos y priori Pareto bivariada. ¿Cuántos datos hacen falta para que el coeficiente de variación de la longitud $\beta-\alpha$ sea 0.01 o menos?

:::dist
Fundamental @ U @ x_i\mid\alpha,\beta @ \alpha @ \beta
= Priori de referencia que usa Lee @ \ap{f(\alpha,\beta)\propto(\beta-\alpha)^{-2}}
:::

**Solución**

:::paso p Paso 1. Posterior
? con mínimo $a$ y máximo $b$ de la muestra.
$$\po{f(\alpha,\beta\mid\underline x)\propto(\beta-\alpha)^{-(n+2)}},\quad\alpha<a,\;\beta>b$$
:::

:::paso n Paso 2. Longitud
? la densidad de $w=\beta-\alpha$, con $r=b-a$.
+ Para cada $w>r$, $\alpha$ puede moverse en un tramo de largo $w-r$
$$\po{f(w)\propto(w-r)\,w^{-(n+2)}},\quad w>r$$
+ Con $\gamma=n-1$ y $t=r/w$: $t$ tiene densidad $\propto t^{\gamma}(1-t)$, es decir, una beta$(\gamma+1,2)$
$$E(w)=r\,\frac{\gamma+2}\gamma,\qquad E(w^2)=r^2\,\frac{(\gamma+2)(\gamma+1)}{\gamma(\gamma-1)}$$
:::

:::paso n Paso 3. Coeficiente de variación
? $CV^2=\frac{E(w^2)}{E(w)^2}-1$. Tachamos $r^2$ y $\frac{\gamma+2}\gamma$.
$$CV^2=\frac{\gamma(\gamma+1)}{(\gamma+2)(\gamma-1)}-1=\frac2{(\gamma+2)(\gamma-1)}$$
+ Pedimos $CV\le0.01$: $(\gamma+2)(\gamma-1)\ge20\,000$, luego $\gamma\ge140.9$
+ $\gamma=n-1$
$$\boxed{n\ge142}$$
:::

⚠️ **Diferencia de uno con el solucionario:** allí $CV^2=\frac2{(\gamma+1)(\gamma-2)}$ y sale $n\ge143$. Depende de cómo se cuente el parámetro de la Pareto bivariada; con $f(w)\propto(w-r)w^{-(n+2)}$, integrada numéricamente abajo, basta con 142.

```r
g <- (-1 + sqrt(1 + 4*20002))/2
n <- ceiling(g + 1)
n
cv <- function(n) {      # comprobación numérica con r = 1
  m <- function(k) integrate(function(t) t^(n - 1 - k)*(1 - t), 0, 1, rel.tol = 1e-10)$value
  sqrt(m(2)*m(0)/m(1)^2 - 1)
}
c(cv(n - 1), cv(n))
#> [1] 142
#> [1] 0.010066151 0.009995004
```
```python
from math import ceil, sqrt
from scipy.integrate import quad
g = (-1 + sqrt(1 + 4*20002))/2
n = ceil(g + 1)
print(n)
def cv(n):      # comprobación numérica con r = 1
    m = lambda k: quad(lambda t: t**(n - 1 - k)*(1 - t), 0, 1, epsabs=0, epsrel=1e-10)[0]
    return sqrt(m(2)*m(0)/m(1)**2 - 1)
print(round(cv(n - 1), 9), round(cv(n), 9))
#> 142
#> 0.010066151 0.009995004
```

## Comparar proporciones

### 20. Betabloqueadores: razón de odds

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=90), ejercicio 3.4, p. 80)
>
> De 674 pacientes con placebo murieron 39; de 680 con betabloqueadores, 22. Sean $p_0$ y $p_1$ las probabilidades de muerte.
>
> **a.** Proponer una priori no informativa y simular la posterior.
>
> **b.** Resumir la razón de odds $\frac{p_1/(1-p_1)}{p_0/(1-p_0)}$.
>
> **c.** ¿Cuánto influye la priori?

:::dist
Fundamental @ BI @ y_j\mid p_j @ n_j @ p_j
A priori @ BE @ p_j @ \alpha @ \beta
:::

**Solución**

:::paso p Paso 1 (a). Posterior
? con priori uniforme en cada una.
$$\boxed{\po{p_0\mid\y\sim\mathcal{BE}(40,\,636)},\quad\po{p_1\mid\y\sim\mathcal{BE}(23,\,659)}}$$
:::

:::paso n Paso 2 (b). Razón de odds
? simular los dos y transformar.
+ Mediana 0.55 e intervalo del 95 %
$$\boxed{(0.32,\;0.93)},\quad\Pr(OR<1\mid\y)=0.988$$
:::

:::paso n Paso 3 (c). Sensibilidad
? repetir con Jeffreys y casi Haldane.
+ La tabla de R muestra que cambia solo en la segunda cifra: hay muchos datos
:::

**Qué significa:** el tratamiento baja las odds de morir a cerca de la mitad, y es casi seguro que ayuda.

```r
set.seed(500)
or <- function(a) {
  p0 <- rbeta(200000, 39 + a, 635 + a)
  p1 <- rbeta(200000, 22 + a, 658 + a)
  o <- p1/(1 - p1)/(p0/(1 - p0))
  c(quantile(o, c(0.025, 0.5, 0.975)), menor.1 = mean(o < 1))
}
r <- rbind(uniforme = or(1), jeffreys = or(0.5), haldane = or(0.001))
round(r, 3)
#>           2.5%   50% 97.5% menor.1
#> uniforme 0.320 0.551 0.925   0.988
#> jeffreys 0.316 0.545 0.919   0.988
#> haldane  0.312 0.541 0.914   0.989
```
```python
import numpy as np
rng = np.random.default_rng(500)
def razon(a):
    p0 = rng.beta(39 + a, 635 + a, 200000)
    p1 = rng.beta(22 + a, 658 + a, 200000)
    o = p1/(1 - p1)/(p0/(1 - p0))
    return np.array([*np.quantile(o, [0.025, 0.5, 0.975]), (o < 1).mean()]).round(3)
for nombre, a in [('uniforme', 1), ('jeffreys', 0.5), ('haldane', 0.001)]:
    print(nombre, razon(a))
#> uniforme [0.321 0.551 0.925 0.988]
#> jeffreys [0.316 0.545 0.92  0.989]
#> haldane [0.311 0.541 0.917 0.989]
```

### 21. Radiación en cáncer de pulmón

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 17; respuesta en su solucionario, p. 19)
>
> De 308 pacientes con radiación, 56 sobrevivieron un año; de 246 con placebo, 34. ¿Cuáles son las odds posteriores de que la supervivencia con radiación sea al menos 0.01 mayor?

:::dist
Fundamental @ BI @ y_j\mid\pi_j @ n_j @ \pi_j
A priori @ BE @ \pi_j @ \alpha @ \beta
:::

**Solución**

:::paso p Paso 1. Posterior
? con la priori de Haldane, la que usa Lee.
$$\po{\pi\mid\y\sim\mathcal{BE}(56,252)},\qquad\po{\rho\mid\y\sim\mathcal{BE}(34,212)}$$
:::

:::paso n Paso 2. Aproximación normal
? la diferencia: medias 0.1818 y 0.1382, varianzas 0.000481 y 0.000482.
$$\pi-\rho\approx\mathcal N(0.0436,\;0.000964)$$
$$\Pr(\pi-\rho>0.01)=\Phi\left(\frac{0.0436-0.01}{\sqrt{0.000964}}\right)=0.861$$
:::

:::paso n Paso 3. Odds
? probabilidad entre su complemento.
$$\boxed{\frac{0.861}{1-0.861}=6.2}$$
:::

⚠️ **El solucionario da 0.31, y es un error.** Escribe 0.0324 en lugar de 0.0436 y toma la cola contraria. Como la diferencia estimada (0.044) supera a 0.01, la probabilidad tiene que ser mayor que 1/2.

```r
m <- 56/308 - 34/246
v <- 56*252/(308^2*309) + 34*212/(246^2*247)
p <- pnorm((m - 0.01)/sqrt(v))
p
set.seed(500)
mean(rbeta(200000, 56, 252) - rbeta(200000, 34, 212) > 0.01)   # sin aproximar
#> [1] 0.860507
#> [1] 0.860625
```
```python
import numpy as np
from scipy import stats
m = 56/308 - 34/246
v = 56*252/(308**2*309) + 34*212/(246**2*247)
print(stats.norm.cdf((m - 0.01)/np.sqrt(v)).round(7))
rng = np.random.default_rng(500)
print((rng.beta(56, 252, 200000) - rng.beta(34, 212, 200000) > 0.01).mean())   # sin aproximar
#> 0.860507
#> 0.859925
```

### 22. Penicilina con información previa

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 14; respuesta en su solucionario, p. 18)
>
> En un experimento con ratones, con la inyección estándar sobrevivieron 8 y murieron 12; con penicilina, 48 y 62. La priori vale por 6 ratones en cada grupo, con media 1/2 para la estándar y 2/3 para la penicilina. ¿Con qué probabilidad es mejor la estándar?

:::dist
A priori @ BE @ \pi @ \alpha @ \beta
= Log odds, aproximación normal @ \log\frac\pi{1-\pi}\approx\mathcal N\left(\log\tfrac{\alpha-1/2}{\beta-1/2},\;\tfrac1\alpha+\tfrac1\beta\right)
:::

**Solución**

:::paso p Paso 1. Posterior
? prioris beta(3, 3) y beta(4, 2), más los conteos.
$$\boxed{\po{\pi\mid\y\sim\mathcal{BE}(11,15)},\quad\po{\rho\mid\y\sim\mathcal{BE}(52,64)}}$$
:::

:::paso n Paso 2. Diferencia de log odds
? restar las dos normales.
+ Media $\log\frac{10.5\cdot63.5}{14.5\cdot51.5}=-0.113$ y varianza $\frac1{11}+\frac1{15}+\frac1{52}+\frac1{64}=0.192$
$$\boxed{\Pr(\pi>\rho\mid\y)\approx\Phi\left(\tfrac{-0.113}{\sqrt{0.192}}\right)=0.398}$$
:::

**Qué significa:** los datos casi no distinguen los grupos (40 % y 43.6 % de supervivencia) y la priori a favor de la penicilina no alcanza para decidir.

```r
m <- log(10.5*63.5/(14.5*51.5))
v <- 1/11 + 1/15 + 1/52 + 1/64
p <- pnorm(m/sqrt(v))
p
set.seed(500)
mean(rbeta(200000, 11, 15) > rbeta(200000, 52, 64))   # sin aproximar
#> [1] 0.3980817
#> [1] 0.401045
```
```python
import numpy as np
from scipy import stats
m = np.log(10.5*63.5/(14.5*51.5))
v = 1/11 + 1/15 + 1/52 + 1/64
print(stats.norm.cdf(m/np.sqrt(v)).round(7))
rng = np.random.default_rng(500)
print((rng.beta(11, 15, 200000) > rng.beta(52, 64, 200000)).mean())   # sin aproximar
#> 0.3980817
#> 0.40246
```

### 23. Género gramatical y símbolos

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 15; respuesta en su solucionario, p. 19)
>
> Una tabla cruza el género en galés de 132 palabras con su género simbólico según Freud. De 73 masculinas en gramática, 45 lo son también en el símbolo. De 59 femeninas, 30 son masculinas en el símbolo. Hallar la probabilidad posterior de que el log de la razón de odds sea positivo.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 16; respuesta en su solucionario, p. 19): demostrar que si $\pi-\rho=\alpha$ es chico, el log de la razón de odds es aproximadamente $\frac\alpha{\pi(1-\pi)}$.

:::dist
= Log razón de odds, aproximación normal @ \log\frac{ad}{bc}\;\text{con varianza}\;\tfrac1a+\tfrac1b+\tfrac1c+\tfrac1d
:::

**Solución**

:::paso n Paso 1. Aproximación
? $a=45$, $b=28$, $c=30$, $d=29$.
$$\log\frac{45\cdot29}{28\cdot30}=0.441,\quad\text{varianza }0.126$$
$$\boxed{\Pr(\log OR>0\mid\y)\approx\Phi(1.24)=0.893}$$
:::

:::paso n Paso 2. Diferencia chica
? reemplazar $\rho=\pi-\alpha$.
$$\log\frac\pi{\pi-\alpha}-\log\frac{1-\pi}{1-\pi+\alpha}=-\log\left(1-\tfrac\alpha\pi\right)+\log\left(1+\tfrac\alpha{1-\pi}\right)$$
+ Con $\log(1+u)\approx u$
$$\approx\frac\alpha\pi+\frac\alpha{1-\pi}=\boxed{\frac\alpha{\pi(1-\pi)}}$$
:::

```r
m <- log(45*29/(28*30))
v <- 1/45 + 1/28 + 1/30 + 1/29
pnorm(m/sqrt(v))
set.seed(500)
mean(rbeta(200000, 45.5, 28.5) > rbeta(200000, 30.5, 29.5))   # Jeffreys, sin aproximar
#> [1] 0.8929458
#> [1] 0.893375
```
```python
import numpy as np
from scipy import stats
m = np.log(45*29/(28*30))
v = 1/45 + 1/28 + 1/30 + 1/29
print(stats.norm.cdf(m/np.sqrt(v)).round(7))
rng = np.random.default_rng(500)
print((rng.beta(45.5, 28.5, 200000) > rng.beta(30.5, 29.5, 200000)).mean())   # Jeffreys, sin aproximar
#> 0.8929458
#> 0.892845
```

## Conteos

### 24. Bicicletas y autos: dos modelos, una verosimilitud

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=91), ejercicio 3.7, p. 81)
>
> En una hora pasan $b$ bicicletas y $v$ otros vehículos. Modelo 1: $b\sim\mathcal P(\theta_b)$ y $v\sim\mathcal P(\theta_v)$, independientes. Modelo 2: $b\sim$ binomial$(b+v,\,p)$. Demostrar que tienen la misma verosimilitud para $p=\frac{\theta_b}{\theta_b+\theta_v}$.

:::dist
Fundamental @ P @ b\mid\theta_b @ \theta_b
Fundamental @ BI @ b\mid p @ b+v @ p
:::

**Solución**

:::paso v Demostración
? cambiar de $(\theta_b,\theta_v)$ a $p$ y $\lambda=\theta_b+\theta_v$.
+ $\theta_b=p\lambda$ y $\theta_v=(1-p)\lambda$
$$\ve{\theta_b^be^{-\theta_b}\,\theta_v^ve^{-\theta_v}}=\underbrace{p^b(1-p)^v}_{\text{solo }p}\cdot\underbrace{\lambda^{b+v}e^{-\lambda}}_{\text{solo }\lambda}$$
$$\boxed{\ve{L(p)\propto p^b(1-p)^v}}$$
+ Es la de la binomial
:::

**Qué significa:** si solo interesa la proporción, se puede usar la binomial y olvidar $\lambda$ (con prioris independientes para $p$ y $\lambda$).

### 25. Ciclovías: ¿pasan más bicicletas?

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=91), ejercicio 3.8, p. 81)
>
> En calles residenciales de Berkeley se contaron bicicletas y otros vehículos por una hora. Con ciclovía (10 cuadras): 16/58, 9/90, 10/48, 13/57, 19/103, 20/57, 18/86, 17/112, 35/273, 55/64. Sin ciclovía (8 cuadras): 12/113, 1/18, 2/14, 4/44, 9/208, 7/67, 9/29, 8/154. Sean $y_i$ y $z_i$ las proporciones de bicicletas. Proponer un modelo, hallar la posterior y comparar las medias $\mu_y$ y $\mu_z$.

:::dist
Fundamental @ N @ y_i\mid\mu_y,\sigma_y^2 @ \mu_y @ \sigma_y^2
= Marginal de la media, con priori no informativa @ \po{\mu\mid\y\sim\mathcal T_{n-1}\left(\bar y,\,\tfrac{s^2}n\right)}
~ El modelo lo elige uno: aquí, normal para las proporciones. Es simple, pero ignora que están entre 0 y 1.
:::

**Solución**

:::paso p Paso 1. Posterior
? prioris no informativas e independientes: dos t.
$$\begin{gathered}\po{\mu_y\mid\y\sim\mathcal T_9(0.196,\,0.105^2/10)}\\\po{\mu_z\mid\underline z\sim\mathcal T_7(0.097,\,0.063^2/8)}\end{gathered}$$
:::

:::paso n Paso 2. Diferencia
? simular.
$$\boxed{\mu_y-\mu_z:\;(0.007,\;0.190),\quad\Pr(\mu_y>\mu_z)=0.982}$$
:::

**Qué significa:** hay más proporción de bicicletas donde hay ciclovía. Eso no prueba que la ciclovía sea la causa: pueden haberla puesto donde ya pasaban más.

```r
y <- c(16/74, 9/99, 10/58, 13/70, 19/122, 20/77, 18/104, 17/129, 35/308, 55/119)
z <- c(12/125, 1/19, 2/16, 4/48, 9/217, 7/74, 9/38, 8/162)
set.seed(500)
d <- mean(y) + sd(y)/sqrt(10)*rt(100000, 9) - mean(z) - sd(z)/sqrt(8)*rt(100000, 7)
q <- quantile(d, c(0.025, 0.975))
q
mean(d > 0)
#>       2.5%      97.5%
#> 0.00724319 0.19020216
#> [1] 0.98193
```
```python
import numpy as np
y = np.array([16/74, 9/99, 10/58, 13/70, 19/122, 20/77, 18/104, 17/129, 35/308, 55/119])
z = np.array([12/125, 1/19, 2/16, 4/48, 9/217, 7/74, 9/38, 8/162])
rng = np.random.default_rng(500)
d = (y.mean() + y.std(ddof=1)/np.sqrt(10)*rng.standard_t(9, 100000)
     - z.mean() - z.std(ddof=1)/np.sqrt(8)*rng.standard_t(7, 100000))
print(np.quantile(d, [0.025, 0.975]).round(6))
print((d > 0).mean())
#> [0.007585 0.190127]
#> 0.98189
```

### 26. Diferencia de dos Poisson

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 18; respuesta en su solucionario, p. 19)
>
> $x\sim\mathcal P(8.5)$ e $y\sim\mathcal P(11)$ son independientes. ¿Qué distribución aproximada tiene $x-y$?

:::dist
Fundamental @ P @ x @ 8.5
:::

**Solución**

:::paso n Solución
? aproximar cada una por una normal con la misma media y varianza.
$$x\approx\mathcal N(8.5,8.5),\quad y\approx\mathcal N(11,11)$$
$$\boxed{x-y\approx\mathcal N(-2.5,\;19.5)}$$
+ Las varianzas se **suman** aunque las variables se resten
:::

```r
d <- 0
for (x in 0:80) d <- d + dpois(x, 8.5)*(1 - ppois(x, 11))   # Pr(x - y < 0)
c(exacta = d, normal = pnorm((-0.5 + 2.5)/sqrt(19.5)))
#>    exacta    normal
#> 0.6746176 0.6746935
```
```python
import numpy as np
from scipy import stats
x = np.arange(81)
print((stats.poisson.pmf(x, 8.5)*stats.poisson.sf(x, 11)).sum().round(7))   # Pr(x - y < 0), exacta
print(stats.norm.cdf((-0.5 + 2.5)/np.sqrt(19.5)).round(7))                  # aproximación normal
#> 0.6746176
#> 0.6746935
```

### 27. Contar animales sin saber cuántos hay ni cuántos se ven

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=90), ejercicio 3.6, p. 80)
>
> En cinco días se cuentan 53, 57, 66, 67 y 72 antílopes, con $y_i\sim$ binomial$(N,\theta)$ y los dos parámetros desconocidos. Raftery propone $N\sim\mathcal P(\mu)$, con $\lambda=\mu\theta$ y priori $f(\lambda,\theta)\propto\lambda^{-1}$.
>
> **a.** Hallar $f(N,\theta)$. ¿Es propia?
>
> **b.** Hallar $\Pr(N>100\mid\y)$.
>
> **c.** ¿Por qué no usar una Poisson con $\mu$ fijo?

:::dist
Fundamental @ BI @ y_i\mid N,\theta @ N @ \theta
A priori @ P @ N\mid\mu @ \mu
:::

**Solución**

:::paso a Paso 1 (a). A priori
? pasar de $(\lambda,\theta)$ a $(\mu,\theta)$ e integrar $\mu$.
+ $\lambda=\mu\theta$, con jacobiano $\theta$: $f(\mu,\theta)\propto\frac1{\mu\theta}\cdot\theta=\frac1\mu$
$$f(N,\theta)\propto\int_0^\infty\frac1\mu\cdot\frac{\mu^Ne^{-\mu}}{N!}\,d\mu=\frac{(N-1)!}{N!}$$
$$\boxed{\ap{f(N,\theta)\propto\frac1N}},\quad\text{impropia: }\textstyle\sum\frac1N=\infty$$
:::

:::paso p Paso 2 (b). Posterior de N
? integrar $\theta$, que deja una función beta. Sea $S=\sum y_i=315$ y $n=5$.
$$\boxed{\po{f(N\mid\y)\propto\frac1N\prod_{i=1}^5\binom N{y_i}\cdot B(S+1,\,5N-S+1)}},\quad N\ge72$$
+ Se evalúa y se normaliza en R
$$\Pr(N>100\mid\y)=0.96$$
:::

:::paso n Paso 3 (c). μ fijo
? qué se estaría afirmando.
+ Una Poisson con $\mu$ fijo tiene varianza igual a la media: diría que ya conocemos $N$ con mucha precisión, y los datos casi no pesarían
:::

**Qué significa:** la cola es larguísima. Muchos animales poco visibles o pocos muy visibles dan conteos parecidos.

```r
y <- c(53, 57, 66, 67, 72)
N <- 72:200000
l <- -log(N) + lbeta(sum(y) + 1, 5*N - sum(y) + 1)
for (yi in y) l <- l + lchoose(N, yi)
f <- exp(l - max(l))
f <- f/sum(f)
p <- sum(f[N > 100])
p
N[sapply(c(0.025, 0.5, 0.975), function(q) which(cumsum(f) >= q)[1])]
#> [1] 0.957637
#> [1]   95  235 4685
```
```python
import numpy as np
from scipy.special import betaln, gammaln
y = [53, 57, 66, 67, 72]
N = np.arange(72, 200001)
lcomb = lambda n, k: gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1)
l = -np.log(N) + betaln(sum(y) + 1, 5*N - sum(y) + 1) + sum(lcomb(N, yi) for yi in y)
f = np.exp(l - l.max())
f = f/f.sum()
print(f[N > 100].sum().round(7))
print(N[np.searchsorted(f.cumsum(), [0.025, 0.5, 0.975])])
#> 0.957637
#> [  95  235 4685]
```

### 28. Accidentes aéreos con tendencia

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=92), ejercicio 3.12, p. 82)
>
> Con los accidentes de 1976 a 1985 (24, 25, 31, 31, 22, 21, 26, 20, 16, 22), suponer $y_t\sim\mathcal P(\alpha+\beta t)$. Con priori uniforme en $(\alpha,\beta)$, simular la posterior, y dar el número esperado y un intervalo predictivo del 95 % para 1986.

:::dist
Fundamental @ P @ y_t\mid\alpha,\beta @ \alpha+\beta t
= Priori del ejercicio @ \ap{f(\alpha,\beta)\propto1},\quad\alpha+\beta t>0
:::

> **💡 Pistas**
>
> - Mide el tiempo desde el centro ($t-1980.5$): $\alpha$ y $\beta$ quedan casi sin correlación y la malla es más chica.

**Solución**

:::paso v Paso 1. F.V. y posterior
? con priori constante son proporcionales.
$$\po{f(\alpha,\beta\mid\y)}\propto\ve{\prod_{t}(\alpha+\beta t)^{y_t}e^{-(\alpha+\beta t)}}$$
+ La base $\alpha+\beta t$ cambia con $t$: no hay suficientes más simples que los diez datos, ni forma conocida. Se usa una malla
:::

:::paso n Paso 2. Resultados
? simular $(\alpha,\beta)$ de la malla.
+ Pendiente: $\beta$ en (-1.99, 0.12), con $\Pr(\beta<0\mid\y)=0.960$
+ Esperado en 1986, $\alpha+5.5\beta$: mediana 18.7
$$\boxed{\pr{\text{predictivo 95\%: }9\text{ a }30}}$$
:::

**Qué significa:** la tendencia baja y el intervalo se corre hacia abajo frente al modelo sin tendencia (14 a 34). En 1986 hubo 22.

```r
y <- c(24, 25, 31, 31, 22, 21, 26, 20, 16, 22)
t <- 1976:1985 - 1980.5
g <- expand.grid(a = seq(15, 34, length = 300), b = seq(-3.2, 2.2, length = 300))
l <- rep(0, nrow(g))
for (i in 1:10) {
  m <- g$a + g$b*t[i]
  l <- l + ifelse(m > 0, y[i]*log(pmax(m, 1e-9)) - m, -Inf)
}
set.seed(500)
s <- g[sample(nrow(g), 50000, TRUE, exp(l - max(l))), ]
m <- pmax(s$a + 5.5*s$b, 0)
qb <- quantile(s$b, c(0.025, 0.975))
qp <- quantile(rpois(50000, m), c(0.025, 0.975))
qb
quantile(m, c(0.025, 0.5, 0.975))
qp
#>       2.5%      97.5%
#> -1.9899666  0.1230769
#>     2.5%      50%    97.5%
#> 12.84114 18.72943 25.38764
#>  2.5% 97.5%
#>     9    30
```
```python
import numpy as np
y = [24, 25, 31, 31, 22, 21, 26, 20, 16, 22]
t = np.arange(1976, 1986) - 1980.5
a, b = [v.ravel() for v in np.meshgrid(np.linspace(15, 34, 300), np.linspace(-3.2, 2.2, 300))]
l = np.zeros(len(a))
for yi, ti in zip(y, t):
    m = a + b*ti
    l += np.where(m > 0, yi*np.log(np.maximum(m, 1e-9)) - m, -np.inf)
p = np.exp(l - l.max())
rng = np.random.default_rng(500)
i = rng.choice(len(p), 50000, p=p/p.sum())
m = np.maximum(a[i] + 5.5*b[i], 0)
c = [0.025, 0.5, 0.975]
print(np.quantile(b[i], [0.025, 0.975]).round(4))
print(np.quantile(m, c).round(3))
print(np.quantile(rng.poisson(m), [0.025, 0.975]))
#> [-1.99    0.1231]
#> [12.825 18.717 25.293]
#> [ 9. 30.]
```

## Fuentes

### 29. Libros citados

Los enunciados son adaptaciones en español; las soluciones se escribieron con las etapas del curso.

- **[Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf).** Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A. y Rubin, D. B. *Bayesian Data Analysis*, 3.ª ed. CRC Press, Taylor & Francis. Las páginas son las de la edición impresa. Los autores ofrecen el PDF gratis para uso no comercial: al hacer clic en la cita se abre en esa página.
- **[Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm).** Lee, P. M. *Bayesian Statistics: An Introduction*, 4.ª ed. John Wiley & Sons. No está gratis en línea: el enlace lleva a la página del autor. Se consultó la edición electrónica, que **no trae número de página**: por eso se cita el capítulo y el ejercicio.
- **Solucionario de Gelman.** Gelman, A., Carlin, J., Stern, H. y Charnigo, R. *Solutions to some exercises from Bayesian Data Analysis, first edition* (3 de enero de 2003). Sigue la numeración de la 1.ª edición.
- **Solucionario de Lee.** Lee, P. M. *Appendix D: Answers to Exercises*, de *Bayesian Statistics: An Introduction*, 3.ª ed. Las páginas citadas son las de ese documento.

Donde el solucionario no coincide con el cálculo, hay un aviso ⚠️ con la explicación.

# Modelos uniparamétricos: práctica resuelta

## Práctica Dirigida 2 resuelta

### 1. Pregunta 1: artículos defectuosos

> **Enunciado**
>
> Control de calidad de componentes electrónicos: en una muestra de 20 artículos se obtiene (1 = defectuoso):
> 1 1 1 0 1 1 1 0 1 1 · 0 1 1 0 1 1 0 1 0 0. A priori $\theta$, la probabilidad de que un artículo sea defectuoso, es beta$(\alpha=1,\beta=3)$.
>
> **a.** Hallar la distribución posterior.
>
> **b.** Probabilidad posterior de que el porcentaje de defectuosos sea mayor a 60% pero menor a 90%.
>
> **c.** Probabilidad de que en una nueva muestra de 10, más de la mitad sean defectuosos.

:::dist
Fundamental @ B @ y\mid\theta @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
Predictiva @ BB @ \tilde y\mid\underline{y} @ m @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 6)
 # Pregunta 1: Distribucion posterior

alpha <- 3
beta <- 7
n <- 15
suma.y <- 9
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
alpha.n
beta.n

library(LearnBayes)

 # Pregunta 2: Probabilidad posterior

1 - pbeta(0.6, shape1 = alpha.n, shape2 = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

library(extraDistr)
dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)
```
:::

> **💡 Pistas**
>
> - Cada observación es 0 o 1: fundamental Bernoulli.
> - La priori Beta es conjugada: no hace falta integrar para la posterior.
> - Para lo nuevo, la suma de éxitos tiene distribución Beta-binomial.

**Solución**

**Variable:** $y=1$ si el artículo es defectuoso, $0$ en caso contrario. $\underline{y}=(y_1,\dots,y_{20})$. **Parámetro:** $\theta\in(0,1)$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y\in\{0,1\}$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}=\theta^{13}(1-\theta)^{7}$$
+ Identificamos los datos: $n=20$, $\sum y_i=13$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{13}(1-\theta)^{7}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos.
+ Partimos de la función completa
$$\ap{f(\theta)=\frac{\Gamma(1+3)}{\Gamma(1)\Gamma(3)}\theta^{1-1}(1-\theta)^{3-1}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \theta^{0}(1-\theta)^{2}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}\;\ve{\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}$$
+ Se juntan las bases iguales: es el núcleo de una Beta
$$\po{=\theta^{(\alpha+\sum y_i)-1}(1-\theta)^{(\beta+n-\sum y_i)-1}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}$$
+ Identificamos las partes: $\ap{\alpha=1,\ \beta=3}$, $\ve{n=20,\ \sum y_i=13}$
+ Reemplazamos
$$\alpha_n=\ap{1}+\ve{13}=14,\qquad\beta_n=\ap{3}+\ve{20-13}=10$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{\Gamma(24)}{\Gamma(14)\Gamma(10)}\theta^{13}(1-\theta)^{9}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? la probabilidad pedida sobre $\theta$.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(0.6<\theta<0.9\mid\y)=\int_{0.6}^{0.9}f(\theta\mid\y)\,d\theta}$$
+ Calculamos el área en R
```r
y <- c(1,1,1,0,1,1,1,0,1,1,0,1,1,0,1,1,0,1,0,0)
n <- length(y); suma.y <- sum(y)  # cambia: los datos
alpha <- 1
beta <- 3
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
pbeta(0.9, shape1 = alpha.n, shape2 = beta.n) - pbeta(0.6, shape1 = alpha.n, shape2 = beta.n)  # cambia: un intervalo
#> [1] 0.4437373
```
+ Queda
$$\boxed{\po{\Pr(0.6<\theta<0.9\mid\y)=\int_{0.6}^{0.9}f(\theta\mid\y)\,d\theta}=0.4437373}$$
:::

:::paso r Paso 6. Predictiva posterior
? cuántos éxitos habrá en una **nueva** muestra de 10.
+ Partimos de la fórmula (θ continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ La fundamental de lo nuevo es la suma de 10 Bernoulli
$$\fu{\tilde y=\sum_{i=1}^{10}\tilde y_i\mid\theta\sim\mathcal{BI}(10,\theta)}$$
+ Reemplazamos las dos en la integral
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{\binom{10}{\tilde y}\theta^{\tilde y}(1-\theta)^{10-\tilde y}}\;\po{\frac{\theta^{14-1}(1-\theta)^{10-1}}{B(14,10)}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\binom{10}{\tilde y}\frac{1}{B(14,10)}\int_0^1\theta^{14+\tilde y-1}(1-\theta)^{10+10-\tilde y-1}\,d\theta$$
+ La integral es el núcleo de una Beta
$$=B(14+\tilde y,\;10+10-\tilde y)$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal{BB}(10,\,14,\,10)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\binom{10}{\tilde y}\frac{B(14+\tilde y,\;10+10-\tilde y)}{B(14,\,10)}},\quad\tilde y=0,\dots,10$$
:::

:::paso r Paso 7. Probabilidad predictiva
? más de la mitad de 10 artículos.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y>5\mid\y)=\sum_{\tilde y=6}^{10}f(\tilde y\mid\y)}$$
+ Sumamos en R los valores que cumplen
```r
library(extraDistr)
sum(dbbinom(6:10, size = 10, alpha = alpha.n, beta = beta.n))  # cambia: se suman varios valores
#> [1] 0.5808491
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>5\mid\y)=\sum_{\tilde y=6}^{10}f(\tilde y\mid\y)}=0.5808491}$$
:::

### 2. Pregunta 2: cuentas sospechosas

> **Enunciado**
>
> Auditoría de lavado de activos: en 16 cuentas (1 = sospechosa) se obtiene 0 1 0 0 1 0 0 0 · 1 0 0 0 0 1 0 0. Se usa una priori conjugada con $\alpha=2$ y media 0.04.
>
> **a.** Probabilidad posterior de que la proporción de cuentas sospechosas sea mayor del 5%.
>
> **b.** Probabilidad de que en una nueva muestra de seis cuentas más de una sea sospechosa.

:::dist
Fundamental @ B @ y\mid\theta @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
Predictiva @ BB @ \tilde y\mid\underline{y} @ m @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 6)
 # Pregunta 1: Distribucion posterior

alpha <- 3
beta <- 7
n <- 15
suma.y <- 9
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
alpha.n
beta.n

library(LearnBayes)

 # Pregunta 2: Probabilidad posterior

1 - pbeta(0.6, shape1 = alpha.n, shape2 = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

library(extraDistr)
dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)
```
:::

> **💡 Pistas**
>
> - Primero halla β usando la media de la Beta.
> - Cada observación es 0 o 1: fundamental Bernoulli.
> - La priori Beta es conjugada: no hace falta integrar para la posterior.
> - Para lo nuevo, la suma de éxitos tiene distribución Beta-binomial.

**Solución**

**Variable:** $y=1$ si la cuenta es sospechosa, $0$ en caso contrario. $\underline{y}=(y_1,\dots,y_{16})$. **Parámetro:** $\theta\in(0,1)$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y\in\{0,1\}$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}=\theta^{4}(1-\theta)^{12}$$
+ Identificamos los datos: $n=16$, $\sum y_i=4$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{4}(1-\theta)^{12}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos.
+ Partimos de la media de la Beta para hallar el parámetro que falta
$$E[\theta]=\frac{\alpha}{\alpha+\beta}\;\Rightarrow\;0.04=\frac{2}{2+\beta}\;\Rightarrow\;\beta=48$$
+ Partimos de la función completa
$$\ap{f(\theta)=\frac{\Gamma(2+48)}{\Gamma(2)\Gamma(48)}\theta^{2-1}(1-\theta)^{48-1}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \theta^{1}(1-\theta)^{47}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}\;\ve{\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}$$
+ Se juntan las bases iguales: es el núcleo de una Beta
$$\po{=\theta^{(\alpha+\sum y_i)-1}(1-\theta)^{(\beta+n-\sum y_i)-1}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}$$
+ Identificamos las partes: $\ap{\alpha=2,\ \beta=48}$, $\ve{n=16,\ \sum y_i=4}$
+ Reemplazamos
$$\alpha_n=\ap{2}+\ve{4}=6,\qquad\beta_n=\ap{48}+\ve{16-4}=60$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{\Gamma(66)}{\Gamma(6)\Gamma(60)}\theta^{5}(1-\theta)^{59}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? la probabilidad pedida sobre $\theta$.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta>0.05\mid\y)=\int_{0.05}^{1}f(\theta\mid\y)\,d\theta}$$
+ Calculamos el área en R
```r
n <- 16; suma.y <- 4  # cambia: los datos
alpha <- 2
beta <- alpha*(1 - 0.04)/0.04  # cambia: sale de la media 0.04
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
1 - pbeta(0.05, shape1 = alpha.n, shape2 = beta.n)
#> [1] 0.8941257
```
+ Queda
$$\boxed{\po{\Pr(\theta>0.05\mid\y)=\int_{0.05}^{1}f(\theta\mid\y)\,d\theta}=0.8941257}$$
:::

:::paso r Paso 6. Predictiva posterior
? cuántos éxitos habrá en una **nueva** muestra de 6.
+ Partimos de la fórmula (θ continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ La fundamental de lo nuevo es la suma de 6 Bernoulli
$$\fu{\tilde y=\sum_{i=1}^{6}\tilde y_i\mid\theta\sim\mathcal{BI}(6,\theta)}$$
+ Reemplazamos las dos en la integral
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{\binom{6}{\tilde y}\theta^{\tilde y}(1-\theta)^{6-\tilde y}}\;\po{\frac{\theta^{6-1}(1-\theta)^{60-1}}{B(6,60)}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\binom{6}{\tilde y}\frac{1}{B(6,60)}\int_0^1\theta^{6+\tilde y-1}(1-\theta)^{60+6-\tilde y-1}\,d\theta$$
+ La integral es el núcleo de una Beta
$$=B(6+\tilde y,\;60+6-\tilde y)$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal{BB}(6,\,6,\,60)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\binom{6}{\tilde y}\frac{B(6+\tilde y,\;60+6-\tilde y)}{B(6,\,60)}},\quad\tilde y=0,\dots,6$$
:::

:::paso r Paso 7. Probabilidad predictiva
? más de una cuenta sospechosa de 6.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y>1\mid\y)=\sum_{\tilde y=2}^{6}f(\tilde y\mid\y)}$$
+ Sumamos en R los valores que cumplen
```r
library(extraDistr)
sum(dbbinom(2:6, size = 6, alpha = alpha.n, beta = beta.n))  # cambia: se suman varios valores
#> [1] 0.1038483
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>1\mid\y)=\sum_{\tilde y=2}^{6}f(\tilde y\mid\y)}=0.1038483}$$
:::

### 3. Pregunta 3: placenta previa

> **Enunciado**
>
> De 980 nacimientos con placenta previa, 437 fueron niñas. La priori conjugada tiene $\alpha=2$ y media 0.08.
>
> **a.** Probabilidad posterior de que la proporción de niñas sea mayor del 45%.
>
> **b.** Probabilidad de que en una nueva muestra de ocho nacimientos con placenta previa más de la mitad sean niñas.

:::dist
Fundamental @ B @ y\mid\theta @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
Predictiva @ BB @ \tilde y\mid\underline{y} @ m @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 6)
 # Pregunta 1: Distribucion posterior

alpha <- 3
beta <- 7
n <- 15
suma.y <- 9
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
alpha.n
beta.n

library(LearnBayes)

 # Pregunta 2: Probabilidad posterior

1 - pbeta(0.6, shape1 = alpha.n, shape2 = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

library(extraDistr)
dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)
```
:::

> **💡 Pistas**
>
> - Primero halla β usando la media de la Beta.
> - Cada observación es 0 o 1: fundamental Bernoulli.
> - La priori Beta es conjugada: no hace falta integrar para la posterior.
> - Para lo nuevo, la suma de éxitos tiene distribución Beta-binomial.

**Solución**

**Variable:** $y=1$ si nace niña, $0$ en caso contrario. $\underline{y}=(y_1,\dots,y_{980})$. **Parámetro:** $\theta\in(0,1)$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y\in\{0,1\}$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}=\theta^{437}(1-\theta)^{543}$$
+ Identificamos los datos: $n=980$, $\sum y_i=437$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{437}(1-\theta)^{543}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos.
+ Partimos de la media de la Beta para hallar el parámetro que falta
$$E[\theta]=\frac{\alpha}{\alpha+\beta}\;\Rightarrow\;0.08=\frac{2}{2+\beta}\;\Rightarrow\;\beta=23$$
+ Partimos de la función completa
$$\ap{f(\theta)=\frac{\Gamma(2+23)}{\Gamma(2)\Gamma(23)}\theta^{2-1}(1-\theta)^{23-1}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \theta^{1}(1-\theta)^{22}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}\;\ve{\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}$$
+ Se juntan las bases iguales: es el núcleo de una Beta
$$\po{=\theta^{(\alpha+\sum y_i)-1}(1-\theta)^{(\beta+n-\sum y_i)-1}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}$$
+ Identificamos las partes: $\ap{\alpha=2,\ \beta=23}$, $\ve{n=980,\ \sum y_i=437}$
+ Reemplazamos
$$\alpha_n=\ap{2}+\ve{437}=439,\qquad\beta_n=\ap{23}+\ve{980-437}=566$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{\Gamma(1005)}{\Gamma(439)\Gamma(566)}\theta^{438}(1-\theta)^{565}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? la probabilidad pedida sobre $\theta$.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta>0.45\mid\y)=\int_{0.45}^{1}f(\theta\mid\y)\,d\theta}$$
+ Calculamos el área en R
```r
n <- 980; suma.y <- 437  # cambia: los datos
alpha <- 2
beta <- alpha*(1 - 0.08)/0.08  # cambia: sale de la media 0.08
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
1 - pbeta(0.45, shape1 = alpha.n, shape2 = beta.n)
#> [1] 0.1995043
```
+ Queda
$$\boxed{\po{\Pr(\theta>0.45\mid\y)=\int_{0.45}^{1}f(\theta\mid\y)\,d\theta}=0.1995043}$$
:::

:::paso r Paso 6. Predictiva posterior
? cuántos éxitos habrá en una **nueva** muestra de 8.
+ Partimos de la fórmula (θ continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ La fundamental de lo nuevo es la suma de 8 Bernoulli
$$\fu{\tilde y=\sum_{i=1}^{8}\tilde y_i\mid\theta\sim\mathcal{BI}(8,\theta)}$$
+ Reemplazamos las dos en la integral
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{\binom{8}{\tilde y}\theta^{\tilde y}(1-\theta)^{8-\tilde y}}\;\po{\frac{\theta^{439-1}(1-\theta)^{566-1}}{B(439,566)}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\binom{8}{\tilde y}\frac{1}{B(439,566)}\int_0^1\theta^{439+\tilde y-1}(1-\theta)^{566+8-\tilde y-1}\,d\theta$$
+ La integral es el núcleo de una Beta
$$=B(439+\tilde y,\;566+8-\tilde y)$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal{BB}(8,\,439,\,566)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\binom{8}{\tilde y}\frac{B(439+\tilde y,\;566+8-\tilde y)}{B(439,\,566)}},\quad\tilde y=0,\dots,8$$
:::

:::paso r Paso 7. Probabilidad predictiva
? más de la mitad de 8 nacimientos.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y>4\mid\y)=\sum_{\tilde y=5}^{8}f(\tilde y\mid\y)}$$
+ Sumamos en R los valores que cumplen
```r
library(extraDistr)
sum(dbbinom(5:8, size = 8, alpha = alpha.n, beta = beta.n))  # cambia: se suman varios valores
#> [1] 0.2366276
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>4\mid\y)=\sum_{\tilde y=5}^{8}f(\tilde y\mid\y)}=0.2366276}$$
:::

### 4. Pregunta 4: bolsas de arroz

> **Enunciado**
>
> Los pesos de bolsas de arroz son normales con desviación 10 g. Muestra: 1017 1019 998 1013 1014 982 1030 1001 1003 991. Priori: media normal con media 1000 y desviación 10.
>
> **a.** Posterior de la media.
>
> **b.** Probabilidad posterior de que el peso promedio sea menor de 1008 g.
>
> **c.** Probabilidad de que el promedio de una nueva muestra de 5 bolsas sea mayor de 1005 g.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
Posterior @ N @ \theta\mid\underline{y} @ \mu_n @ \tau_n^2
Predictiva (una) @ N @ \tilde y\mid\underline{y} @ \mu_n @ \tau_n^2+\sigma^2
```r
 # código del profesor (Ejemplo 7)
 # Pregunta 1: Distribucion posterior

y <- c(3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9)
sigma2 <- 25
n <- length(y)
mu.0 <- 0
tau2.0 <- 100

mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n

 # Pregunta 2: Probabilidad posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n))

 # Pregunta 3: Probabilidad predictiva posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))
```
:::

> **💡 Pistas**
>
> - Modelo normal con varianza conocida.
> - Las precisiones (1/varianza) se suman.
> - En c se predice un promedio: la varianza de los datos se divide entre 5.

**Solución**

**Variable:** $y$: peso de una bolsa (g). **Parámetro:** $\theta$, peso medio

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de la normal con $\sigma^2=100$ conocida
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}\propto\exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}$$
+ Tachamos $\sum y_i^2$ (no depende de $\theta$) e identificamos $n=10$, $\bar y=1006.8$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos.
+ Partimos de la función completa
$$\ap{f(\theta)=\frac{1}{\sqrt{2\pi\cdot 100}}\exp\left\{-\frac{(\theta-(1000))^2}{2\cdot 100}\right\}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \exp\left\{-\frac{(\theta-(1000))^2}{2\cdot 100}\right\}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud
$$\po{f(\theta\mid\y)}\propto\ap{\exp\left\{-\tfrac{(\theta-\mu_0)^2}{2\tau_0^2}\right\}}\;\ve{\exp\left\{-\tfrac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Se desarrollan los cuadrados y se tacha lo que no tiene $\theta$
$$\po{\propto\exp\left\{-\tfrac12\left[\theta^2\left(\tfrac{1}{\tau_0^2}+\tfrac{n}{\sigma^2}\right)-2\theta\left(\tfrac{\mu_0}{\tau_0^2}+\tfrac{n\bar y}{\sigma^2}\right)\right]\right\}}$$
+ Se completa el cuadrado: es el núcleo de una normal
$$\po{\propto\exp\left\{-\frac{(\theta-\mu_n)^2}{2\tau_n^2}\right\}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal N(\mu_n,\tau_n^2),\quad \tau_n^2=\left(\frac1{\tau_0^2}+\frac{n}{\sigma^2}\right)^{-1},\;\;\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)}$$
+ Identificamos las partes: $\ap{\mu_0=1000,\ \tau_0^2=100}$, $\ve{n=10,\ \bar y=1006.8}$, $\fu{\sigma^2=100}$
+ Reemplazamos
$$\tau_n^2=\left(\frac{1}{\ap{100}}+\frac{\ve{10}}{\fu{100}}\right)^{-1}=9.09090909,\qquad\mu_n=1006.1818182$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{1}{\sqrt{2\pi\cdot9.09090909}}\exp\left\{-\frac{(\theta-(1006.1818182))^2}{2\cdot9.09090909}\right\}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? que el peso promedio sea menor de 1008 g.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta<1008\mid\y)}$$
+ En R
```r
y <- c(1017,1019,998,1013,1014,982,1030,1001,1003,991)  # cambia: datos y priori
sigma2 <- 10^2; n <- length(y)
mu.0 <- 1000; tau2.0 <- 10^2
mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
pnorm(1008, mean = mu.n, sd = sqrt(tau2.n))
#> [1] 0.7267532
```
+ Queda
$$\boxed{\po{\Pr(\theta<1008\mid\y)}=0.7267532}$$
:::

:::paso r Paso 6. Predictiva posterior
? el **promedio** de una nueva muestra de 5 bolsas.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_{-\infty}^{\infty}\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Fundamental de lo nuevo
$$\fu{\bar{\tilde y}\mid\theta\sim\mathcal N(\theta,\sigma^2/5)}$$
+ Reemplazamos las dos normales en la integral (sin constantes)
$$\pr{f(\tilde y\mid\y)}\propto\int_{-\infty}^{\infty}\fu{e^{-(\tilde y-\theta)^2/(2\sigma^2/m)}}\;\po{e^{-(\theta-\mu_n)^2/(2\tau_n^2)}}\,d\theta$$
+ Se completa el cuadrado en $\theta$ y se separa lo que no lo tiene
$$\frac{(\tilde y-\theta)^2}{\sigma^2/m}+\frac{(\theta-\mu_n)^2}{\tau_n^2}=\left(\tfrac1{\sigma^2/m}+\tfrac1{\tau_n^2}\right)(\theta-\hat\theta)^2+\frac{(\tilde y-\mu_n)^2}{\sigma^2/m+\tau_n^2}$$
+ La integral en $\theta$ es una constante (núcleo normal) y se tacha. Queda el núcleo de una normal
$$\pr{f(\tilde y\mid\y)\propto\exp\left\{-\frac{(\tilde y-\mu_n)^2}{2(\sigma^2/m+\tau_n^2)}\right\}}$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal N(\mu_n,\;\tau_n^2+\sigma^2/m)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\frac{1}{\sqrt{2\pi\cdot29.0909091}}\exp\left\{-\frac{(\tilde y-(1006.1818182))^2}{2\cdot29.0909091}\right\}}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\bar{\tilde y}>1005\mid\y)}$$
+ En R, `pnorm` recibe la **desviación**
```r
m <- 5
1 - pnorm(1005, mean = mu.n, sd = sqrt(tau2.n + sigma2/m))  # cambia: promedio de m, sigma2/m
#> [1] 0.5867197
```
+ Queda
$$\boxed{\pr{\Pr(\bar{\tilde y}>1005\mid\y)}=0.5867197}$$
:::

### 5. Pregunta 5: errores de solubilidad

> **Enunciado**
>
> El error al determinar la solubilidad es normal con desviación 0.025 mol/L. Errores de 12 determinaciones: 0.024, −0.032, −0.038, −0.022, −0.047, 0.025, 0.038, −0.031, 0.026, 0.015, −0.018, −0.014. A priori la distribución del parámetro es simétrica respecto de cero, unimodal y su primer cuartil es −0.02023. Las especificaciones exigen el error en 0 ± 0.01.
>
> **a.** Parámetros de la posterior.
>
> **b.** Probabilidad posterior de que el error medio esté fuera de las especificaciones.
>
> **c.** Probabilidad de que el error de una nueva muestra esté dentro de las especificaciones.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
Posterior @ N @ \theta\mid\underline{y} @ \mu_n @ \tau_n^2
Predictiva (una) @ N @ \tilde y\mid\underline{y} @ \mu_n @ \tau_n^2+\sigma^2
```r
 # código del profesor (Ejemplo 7)
 # Pregunta 1: Distribucion posterior

y <- c(3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9)
sigma2 <- 25
n <- length(y)
mu.0 <- 0
tau2.0 <- 100

mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n

 # Pregunta 2: Probabilidad posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n))

 # Pregunta 3: Probabilidad predictiva posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))
```
:::

> **💡 Pistas**
>
> - Simétrica y unimodal sugiere una normal centrada en 0.
> - El primer cuartil te da la desviación a priori.
> - Fuera de especificaciones son dos colas.

**Solución**

**Variable:** $y$: error de una determinación (mol/L). **Parámetro:** $\theta$, error medio

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de la normal con $\sigma^2=6.2500\times10^{-4}$ conocida
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}\propto\exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}$$
+ Tachamos $\sum y_i^2$ (no depende de $\theta$) e identificamos $n=12$, $\bar y=-0.006167$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos.
+ Partimos de la información: simétrica respecto de 0 y unimodal → normal con μ₀ = 0. El primer cuartil fija τ₀
$$\Phi\left(\frac{-0.02023}{\tau_0}\right)=0.25\;\Rightarrow\;\tau_0=\frac{0.02023}{0.6745}=0.03$$
+ Partimos de la función completa
$$\ap{f(\theta)=\frac{1}{\sqrt{2\pi\cdot 9.0000\times10^{-4}}}\exp\left\{-\frac{(\theta-(0))^2}{2\cdot 9.0000\times10^{-4}}\right\}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \exp\left\{-\frac{(\theta-(0))^2}{2\cdot 9.0000\times10^{-4}}\right\}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud
$$\po{f(\theta\mid\y)}\propto\ap{\exp\left\{-\tfrac{(\theta-\mu_0)^2}{2\tau_0^2}\right\}}\;\ve{\exp\left\{-\tfrac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Se desarrollan los cuadrados y se tacha lo que no tiene $\theta$
$$\po{\propto\exp\left\{-\tfrac12\left[\theta^2\left(\tfrac{1}{\tau_0^2}+\tfrac{n}{\sigma^2}\right)-2\theta\left(\tfrac{\mu_0}{\tau_0^2}+\tfrac{n\bar y}{\sigma^2}\right)\right]\right\}}$$
+ Se completa el cuadrado: es el núcleo de una normal
$$\po{\propto\exp\left\{-\frac{(\theta-\mu_n)^2}{2\tau_n^2}\right\}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal N(\mu_n,\tau_n^2),\quad \tau_n^2=\left(\frac1{\tau_0^2}+\frac{n}{\sigma^2}\right)^{-1},\;\;\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)}$$
+ Identificamos las partes: $\ap{\mu_0=0,\ \tau_0^2=9.0000\times10^{-4}}$, $\ve{n=12,\ \bar y=-0.006167}$, $\fu{\sigma^2=6.2500\times10^{-4}}$
+ Reemplazamos
$$\tau_n^2=\left(\frac{1}{\ap{9.0000\times10^{-4}}}+\frac{\ve{12}}{\fu{6.2500\times10^{-4}}}\right)^{-1}=4.9234\times10^{-5},\qquad\mu_n=-0.0058293$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{1}{\sqrt{2\pi\cdot4.9234\times10^{-5}}}\exp\left\{-\frac{(\theta-(-0.0058293))^2}{2\cdot4.9234\times10^{-5}}\right\}}$$
:::

> [!warning] La hoja dice **-0.05829174**, pero el cálculo da **-0.005829322**. Parece un error de tipeo: sobra una cifra (es −0.005829174); con ese valor salen las respuestas b y c.

:::paso p Paso 5. Probabilidad posterior
? que el error medio esté **fuera** de 0 ± 0.01.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta<-0.01\mid\y)+\Pr(\theta>0.01\mid\y)}$$
+ Sumamos las dos colas en R
```r
y <- c(0.024,-0.032,-0.038,-0.022,-0.047,0.025,0.038,-0.031,0.026,0.015,-0.018,-0.014)
sigma2 <- 0.025^2; n <- length(y)
mu.0 <- 0  # cambia: simétrica respecto de cero
tau2.0 <- 0.03^2  # cambia: del cuartil, 0.02023/qnorm(0.75) = 0.03
mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
pnorm(-0.01, mean = mu.n, sd = sqrt(tau2.n)) + 1 - pnorm(0.01, mean = mu.n, sd = sqrt(tau2.n))  # cambia: fuera de 0 ± 0.01
#> [1] 0.2881616
```
+ Queda
$$\boxed{\po{\Pr(\theta<-0.01\mid\y)+\Pr(\theta>0.01\mid\y)}=0.2881616}$$
:::

:::paso r Paso 6. Predictiva posterior
? el error de **una** nueva determinación.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_{-\infty}^{\infty}\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Fundamental de lo nuevo
$$\fu{\tilde y\mid\theta\sim\mathcal N(\theta,\sigma^2)}$$
+ Reemplazamos las dos normales en la integral (sin constantes)
$$\pr{f(\tilde y\mid\y)}\propto\int_{-\infty}^{\infty}\fu{e^{-(\tilde y-\theta)^2/(2\sigma^2)}}\;\po{e^{-(\theta-\mu_n)^2/(2\tau_n^2)}}\,d\theta$$
+ Se completa el cuadrado en $\theta$ y se separa lo que no lo tiene
$$\frac{(\tilde y-\theta)^2}{\sigma^2}+\frac{(\theta-\mu_n)^2}{\tau_n^2}=\left(\tfrac1{\sigma^2}+\tfrac1{\tau_n^2}\right)(\theta-\hat\theta)^2+\frac{(\tilde y-\mu_n)^2}{\sigma^2+\tau_n^2}$$
+ La integral en $\theta$ es una constante (núcleo normal) y se tacha. Queda el núcleo de una normal
$$\pr{f(\tilde y\mid\y)\propto\exp\left\{-\frac{(\tilde y-\mu_n)^2}{2(\sigma^2+\tau_n^2)}\right\}}$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal N(\mu_n,\;\tau_n^2+\sigma^2)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\frac{1}{\sqrt{2\pi\cdot6.7423\times10^{-4}}}\exp\left\{-\frac{(\tilde y-(-0.0058293))^2}{2\cdot6.7423\times10^{-4}}\right\}}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(-0.01<\tilde y<0.01\mid\y)}$$
+ En R, `pnorm` recibe la **desviación**
```r
pnorm(0.01, mean = mu.n, sd = sqrt(tau2.n + sigma2)) - pnorm(-0.01, mean = mu.n, sd = sqrt(tau2.n + sigma2))
#> [1] 0.2927461
```
+ Queda
$$\boxed{\pr{\Pr(-0.01<\tilde y<0.01\mid\y)}=0.2927461}$$
:::

### 6. Pregunta 6: materia orgánica en el aire

> **Enunciado**
>
> Montos de materia orgánica soluble en benceno (12 muestras): 2.212 1.839 3.152 2.608 2.456 2.747 2.913 1.265 2.346 2.333 1.909 2.333. Son normales con media 2 y varianza desconocida, con priori $\chi^2$-inv$(\nu_0=2,\sigma_0^2=4)$.
>
> **a.** Posterior de la varianza.
>
> **b.** Probabilidad posterior de que la desviación estándar sea menor de 1.2.
>
> **c.** Probabilidad de que en una nueva muestra el monto sea mayor de 2.5.

:::dist
Fundamental @ N @ y\mid\sigma^2 @ \theta @ \sigma^2
A priori @ CI @ \sigma^2 @ \nu_0 @ \sigma_0^2
Posterior @ CI @ \sigma^2\mid\underline{y} @ \nu_n @ \sigma_n^2
```r
 # código del profesor (Ejemplo 8)
 # Pregunta 1: Distribucion posterior

y <- c(499.75, 500.42, 500.20, 500.16, 500.26, 500.18, 500.06, 500.10, 500.28, 499.85,
       500.27, 499.75, 499.81, 499.95)
n <- length(y)
theta <- 500
v0 <- 4
sigma2.0 <- 0.025

vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + sum((y - theta)^2))/vn
vn
sigma2.n

 # Pregunta 2: Probabilidad posterior

1 - pinvchisq(0.05, nu = vn, tau = sigma2.n)

 # Otras funciones importantes
library(LaplacesDemon)
pst(q = , mu = , sigma = , nu = )
```
:::

> **💡 Pistas**
>
> - La media es conocida: se desconoce la varianza.
> - La conjugada es la chi-cuadrado inversa escalada.
> - Calcula la suma de cuadrados respecto de la media **conocida**, no de la muestral.
> - Al final reconoce la forma $\left[1+\frac{1}{\nu}\left(\frac{x-\mu}{\sigma}\right)^2\right]^{-(\nu+1)/2}$: es una t de Student con $\nu$ grados de libertad, centro $\mu$ y escala $\sigma^2$.

**Solución**

**Variable:** $y$: monto de materia orgánica. **Parámetro:** $\sigma^2>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de la normal con media conocida $\theta=2$
$$\fu{f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y-2)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\sigma^2$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\sigma^2\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \sigma^2)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\sigma^2\mid\y)}\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}$$
+ Identificamos $n=12$ y $\sum(y_i-2)^2=4.257147$
+ Queda
$$\boxed{\ve{L(\sigma^2\mid\y)\propto (\sigma^2)^{-12/2}\exp\left\{-\frac{4.257147}{2\sigma^2}\right\}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\sigma^2$ antes de ver los datos.
+ Partimos de la función completa
$$\ap{f(\sigma^2)=\frac{(2/2)^{2/2}}{\Gamma(2/2)}(4)^{2/2}(\sigma^2)^{-(2/2+1)}e^{-\frac{2\cdot4}{2\sigma^2}}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\sigma^2)\propto (\sigma^2)^{-(2/2+1)}\exp\left\{-\frac{2\cdot4}{2\sigma^2}\right\}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\sigma^2\mid\y)}$: lo que se sabe de $\sigma^2$ después de los datos.
+ Partimos de priori × verosimilitud
$$\po{f(\sigma^2\mid\y)}\propto\ap{(\sigma^2)^{-(\nu_0/2+1)}e^{-\nu_0\sigma_0^2/(2\sigma^2)}}\;\ve{(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}}$$
+ Se juntan las bases iguales: es el núcleo de una chi-cuadrado inversa
$$\po{=(\sigma^2)^{-\left(\frac{\nu_0+n}{2}+1\right)}\exp\left\{-\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Queda
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}\left(\nu_n=\nu_0+n,\;\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_n}\right)}$$
+ Identificamos las partes: $\ap{\nu_0=2,\ \sigma_0^2=4}$, $\ve{n=12,\ \sum(y_i-\theta)^2=4.257147}$
+ Reemplazamos
$$\nu_n=\ap{2}+\ve{12}=14,\qquad\sigma_n^2=\frac{\ap{2\cdot4}+\ve{4.257147}}{14}=0.8755105$$
+ Con su función completa
$$\po{f(\sigma^2\mid\y)=\frac{(14/2)^{14/2}}{\Gamma(14/2)}(0.8755105)^{14/2}(\sigma^2)^{-(14/2+1)}e^{-\frac{14\cdot0.8755105}{2\sigma^2}}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? que la desviación estándar sea menor de 1.2.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\sigma<1.2\mid\y)=\Pr(\sigma^2<1.44\mid\y)}$$
+ Como $\nu_n\sigma_n^2/\sigma^2\sim\chi^2_{\nu_n}$, al invertir se da vuelta la desigualdad
```r
y <- c(2.212,1.839,3.152,2.608,2.456,2.747,2.913,1.265,2.346,2.333,1.909,2.333)
n <- length(y)
theta <- 2; v0 <- 2; sigma2.0 <- 4  # cambia: media conocida y priori
vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + sum((y - theta)^2))/vn
library(extraDistr)
pinvchisq(1.2^2, nu = vn, tau = sigma2.n)  # cambia: se pide «menor», sin 1 -; desviación al cuadrado
#> [1] 0.8609911
```
+ Queda
$$\boxed{\po{\Pr(\sigma<1.2\mid\y)=\Pr(\sigma^2<1.44\mid\y)}=0.8609911}$$
:::

:::paso r Paso 6. Predictiva posterior
? el monto de **una** nueva muestra de aire. El resultado no está en las diapositivas: se deduce (la función de la t sí está en Gelman).
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{f(\tilde y\mid\sigma^2)}\,\po{f(\sigma^2\mid\y)}\,d\sigma^2$$
+ Reemplazamos la normal y la posterior, con $\nu_n=14$ y $\sigma_n^2=0.8755105$
$$\propto\int_0^\infty\fu{(\sigma^2)^{-1/2}e^{-(\tilde y-2)^2/(2\sigma^2)}}\,\po{(\sigma^2)^{-(14/2+1)}e^{-14\cdot 0.8755105/(2\sigma^2)}}\,d\sigma^2$$
+ Juntamos las bases iguales
$$\int_0^\infty(\sigma^2)^{-\left(\frac{15}{2}+1\right)}\exp\left\{-\frac{14\cdot 0.8755105+(\tilde y-2)^2}{2\sigma^2}\right\}d\sigma^2$$
+ Núcleo de una gamma inversa: la integral vale
$$\Gamma\left(\tfrac{15}{2}\right)\left[\frac{14\cdot 0.8755105+(\tilde y-2)^2}{2}\right]^{-15/2}$$
+ Sacamos $14\cdot 0.8755105$ del corchete y tachamos lo que no depende de $\tilde y$
$$\pr{f(\tilde y\mid\y)\propto\left[1+\frac{1}{14}\frac{(\tilde y-2)^2}{0.8755105}\right]^{-15/2}}$$
+ Queda
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal T_{14}(2,\;0.8755105)}}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? la probabilidad pedida.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y>2.5\mid\y)}$$
+ Con `pst` del profesor: `sigma` es la desviación, $\sigma_n=\sqrt{\sigma_n^2}$
```r
library(LaplacesDemon)
1 - pst(2.5, mu = theta, sigma = sqrt(sigma2.n), nu = vn)  # cambia: predictiva t; sigma es la desviación
#> [1] 0.3007357
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>2.5\mid\y)}=0.3007357}$$
:::

### 7. Pregunta 7: longitud de tornillos

> **Enunciado**
>
> La longitud de tornillos es normal con media 5 cm. Muestra: 4.990 5.018 4.991 4.995 5.022 4.997 4.995 5.009 4.972 4.991 5.004 5.022. Priori: $\sigma^2\sim\chi^2$-inv$(\nu_0=2,\sigma_0^2=0.065)$.
>
> **a.** Probabilidad posterior de que la desviación estándar sea menor de 0.1 cm.
>
> **b.** Probabilidad de que un nuevo tornillo mida más de 5.05 cm.

:::dist
Fundamental @ N @ y\mid\sigma^2 @ \theta @ \sigma^2
A priori @ CI @ \sigma^2 @ \nu_0 @ \sigma_0^2
Posterior @ CI @ \sigma^2\mid\underline{y} @ \nu_n @ \sigma_n^2
```r
 # código del profesor (Ejemplo 8)
 # Pregunta 1: Distribucion posterior

y <- c(499.75, 500.42, 500.20, 500.16, 500.26, 500.18, 500.06, 500.10, 500.28, 499.85,
       500.27, 499.75, 499.81, 499.95)
n <- length(y)
theta <- 500
v0 <- 4
sigma2.0 <- 0.025

vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + sum((y - theta)^2))/vn
vn
sigma2.n

 # Pregunta 2: Probabilidad posterior

1 - pinvchisq(0.05, nu = vn, tau = sigma2.n)

 # Otras funciones importantes
library(LaplacesDemon)
pst(q = , mu = , sigma = , nu = )
```
:::

> **💡 Pistas**
>
> - La media es conocida: se desconoce la varianza.
> - La conjugada es la chi-cuadrado inversa escalada.
> - Calcula la suma de cuadrados respecto de la media **conocida**, no de la muestral.
> - Al final reconoce la forma $\left[1+\frac{1}{\nu}\left(\frac{x-\mu}{\sigma}\right)^2\right]^{-(\nu+1)/2}$: es una t de Student con $\nu$ grados de libertad, centro $\mu$ y escala $\sigma^2$.

**Solución**

**Variable:** $y$: longitud de un tornillo (cm). **Parámetro:** $\sigma^2>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de la normal con media conocida $\theta=5$
$$\fu{f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y-5)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\sigma^2$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\sigma^2\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \sigma^2)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\sigma^2\mid\y)}\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}$$
+ Identificamos $n=12$ y $\sum(y_i-5)^2=0.002494$
+ Queda
$$\boxed{\ve{L(\sigma^2\mid\y)\propto (\sigma^2)^{-12/2}\exp\left\{-\frac{0.002494}{2\sigma^2}\right\}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\sigma^2$ antes de ver los datos.
+ Partimos de la función completa
$$\ap{f(\sigma^2)=\frac{(2/2)^{2/2}}{\Gamma(2/2)}(0.065)^{2/2}(\sigma^2)^{-(2/2+1)}e^{-\frac{2\cdot0.065}{2\sigma^2}}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\sigma^2)\propto (\sigma^2)^{-(2/2+1)}\exp\left\{-\frac{2\cdot0.065}{2\sigma^2}\right\}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\sigma^2\mid\y)}$: lo que se sabe de $\sigma^2$ después de los datos.
+ Partimos de priori × verosimilitud
$$\po{f(\sigma^2\mid\y)}\propto\ap{(\sigma^2)^{-(\nu_0/2+1)}e^{-\nu_0\sigma_0^2/(2\sigma^2)}}\;\ve{(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}}$$
+ Se juntan las bases iguales: es el núcleo de una chi-cuadrado inversa
$$\po{=(\sigma^2)^{-\left(\frac{\nu_0+n}{2}+1\right)}\exp\left\{-\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Queda
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}\left(\nu_n=\nu_0+n,\;\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_n}\right)}$$
+ Identificamos las partes: $\ap{\nu_0=2,\ \sigma_0^2=0.065}$, $\ve{n=12,\ \sum(y_i-\theta)^2=0.002494}$
+ Reemplazamos
$$\nu_n=\ap{2}+\ve{12}=14,\qquad\sigma_n^2=\frac{\ap{2\cdot0.065}+\ve{0.002494}}{14}=0.0094639$$
+ Con su función completa
$$\po{f(\sigma^2\mid\y)=\frac{(14/2)^{14/2}}{\Gamma(14/2)}(0.0094639)^{14/2}(\sigma^2)^{-(14/2+1)}e^{-\frac{14\cdot0.0094639}{2\sigma^2}}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? que la desviación estándar sea menor de 0.1 cm.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\sigma<0.1\mid\y)=\Pr(\sigma^2<0.01\mid\y)}$$
+ Como $\nu_n\sigma_n^2/\sigma^2\sim\chi^2_{\nu_n}$, al invertir se da vuelta la desigualdad
```r
y <- c(4.990,5.018,4.991,4.995,5.022,4.997,4.995,5.009,4.972,4.991,5.004,5.022)
n <- length(y)
theta <- 5; v0 <- 2; sigma2.0 <- 0.065  # cambia: media conocida y priori
vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + sum((y - theta)^2))/vn
library(extraDistr)
pinvchisq(0.1^2, nu = vn, tau = sigma2.n)  # cambia: se pide «menor», sin 1 -; desviación al cuadrado
#> [1] 0.5069865
```
+ Queda
$$\boxed{\po{\Pr(\sigma<0.1\mid\y)=\Pr(\sigma^2<0.01\mid\y)}=0.5069865}$$
:::

:::paso r Paso 6. Predictiva posterior
? la longitud de **un** nuevo tornillo. El resultado no está en las diapositivas: se deduce (la función de la t sí está en Gelman).
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{f(\tilde y\mid\sigma^2)}\,\po{f(\sigma^2\mid\y)}\,d\sigma^2$$
+ Reemplazamos la normal y la posterior, con $\nu_n=14$ y $\sigma_n^2=0.0094639$
$$\propto\int_0^\infty\fu{(\sigma^2)^{-1/2}e^{-(\tilde y-5)^2/(2\sigma^2)}}\,\po{(\sigma^2)^{-(14/2+1)}e^{-14\cdot 0.0094639/(2\sigma^2)}}\,d\sigma^2$$
+ Juntamos las bases iguales
$$\int_0^\infty(\sigma^2)^{-\left(\frac{15}{2}+1\right)}\exp\left\{-\frac{14\cdot 0.0094639+(\tilde y-5)^2}{2\sigma^2}\right\}d\sigma^2$$
+ Núcleo de una gamma inversa: la integral vale
$$\Gamma\left(\tfrac{15}{2}\right)\left[\frac{14\cdot 0.0094639+(\tilde y-5)^2}{2}\right]^{-15/2}$$
+ Sacamos $14\cdot 0.0094639$ del corchete y tachamos lo que no depende de $\tilde y$
$$\pr{f(\tilde y\mid\y)\propto\left[1+\frac{1}{14}\frac{(\tilde y-5)^2}{0.0094639}\right]^{-15/2}}$$
+ Queda
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal T_{14}(5,\;0.0094639)}}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? la probabilidad pedida.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y>5.05\mid\y)}$$
+ Con `pst` del profesor: `sigma` es la desviación, $\sigma_n=\sqrt{\sigma_n^2}$
```r
library(LaplacesDemon)
1 - pst(5.05, mu = theta, sigma = sqrt(sigma2.n), nu = vn)  # cambia: predictiva t; sigma es la desviación
#> [1] 0.3076454
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>5.05\mid\y)}=0.3076454}$$
:::

### 8. Pregunta 8: glóbulos rojos

> **Enunciado**
>
> El número de glóbulos rojos por cuadrante es Poisson$(\theta)$. En 8 cuadrantes: 3 0 1 2 1 3 2 1. Priori $\theta\sim\mathcal G(\alpha=12,\beta=5)$.
>
> **a.** Posterior de $\theta$.
>
> **b.** Probabilidad posterior de que la tasa sea mayor a 2.
>
> **c.** Probabilidad de que en un nuevo cuadrante haya menos de 2.
>
> **d.** Probabilidad de que el promedio en 10 cuadrantes nuevos sea mayor de 1.2.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
Predictiva @ BN @ \tilde y\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 9)
 # Pregunta 1: Distribucion posterior

y <- c(1, 0, 2, 0, 0, 0, 1, 0, 0, 0)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(1, shape = alpha.n, rate = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))
```
:::

> **💡 Pistas**
>
> - Son conteos: fundamental Poisson.
> - La priori Gamma es conjugada.
> - Para lo nuevo sale una binomial negativa; con una suma de m, la tasa es βₙ/m.

**Solución**

**Variable:** $y$: glóbulos rojos en un cuadrante. **Parámetro:** $\theta>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac{\theta^{y}e^{-\theta}}{y!}},\qquad y=0,1,2,\dots$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\frac{\theta^{\sum y_i}e^{-n\theta}}{\prod y_i!}$$
+ Tachamos $\prod y_i!$ (no depende de $\theta$) e identificamos $n=8$, $\sum y_i=13$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{13}e^{-8\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos.
+ Partimos de la función completa
$$\ap{f(\theta)=\frac{5^{12}}{\Gamma(12)}\theta^{12-1}e^{-5\theta}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \theta^{11}e^{-5\theta}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}e^{-\beta \theta}}\;\ve{\theta^{\sum y_i}e^{-n\theta}}$$
+ Se juntan las bases iguales: es el núcleo de una Gamma
$$\po{=\theta^{(\alpha+\sum y_i)-1}e^{-(\beta+n)\theta}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}$$
+ Identificamos las partes: $\ap{\alpha=12,\ \beta=5}$, $\ve{n=8,\ \sum y_i=13}$
+ Reemplazamos
$$\alpha_n=\ap{12}+\ve{13}=25,\qquad\beta_n=\ap{5}+\ve{8}=13$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{13^{25}}{\Gamma(25)}\theta^{24}e^{-13\theta}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? la probabilidad pedida sobre $\theta$.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta>2\mid\y)}$$
+ Calculamos el área en R
```r
y <- c(3,0,1,2,1,3,2,1); n <- length(y); suma.y <- sum(y)  # cambia: los datos
alpha <- 12
beta <- 5
alpha.n <- alpha + suma.y
beta.n <- beta + n
1 - pgamma(2, shape = alpha.n, rate = beta.n)  # cambia: «mayor que»
#> [1] 0.3959266
```
+ Queda
$$\boxed{\po{\Pr(\theta>2\mid\y)}=0.3959266}$$
:::

:::paso r Paso 6. Predictiva posterior
? los glóbulos en **un** nuevo cuadrante.
+ Partimos de la fórmula
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Fundamental de lo nuevo
$$\fu{\tilde y\mid\theta\sim\mathcal P(\theta)}$$
+ Reemplazamos las dos en la integral
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{\theta^{\tilde y}e^{-\theta}}{\tilde y!}}\;\po{\frac{13^{25}}{\Gamma(25)}\theta^{25-1}e^{-13\theta}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\frac{13^{25}}{\Gamma(25)\,\tilde y!}\int_0^\infty \theta^{25+\tilde y-1}e^{-(13+1)\theta}\,d\theta$$
+ Núcleo de una Gamma: la integral vale
$$\frac{\Gamma(25+\tilde y)}{(13+1)^{25+\tilde y}}$$
+ Como $\Gamma(a+\tilde y)/(\Gamma(a)\,\tilde y!)=\binom{\tilde y+a-1}{a-1}$ con $a$ entero, se ordena en dos potencias
$$\pr{f(\tilde y\mid\y)}=\binom{\tilde y+25-1}{25-1}\left(\frac{13}{13+1}\right)^{25}\left(\frac{1}{13+1}\right)^{\tilde y}$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal{BN}(25,\,13)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\binom{\tilde y+25-1}{25-1}\left(\frac{13}{13+1}\right)^{25}\left(\frac{1}{13+1}\right)^{\tilde y}}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y<2\mid\y)=\Pr(\tilde y\le1\mid\y)}$$
+ En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)
```r
pnbinom(1, size = alpha.n, prob = beta.n/(1 + beta.n))  # cambia: menos de 2 es hasta 1
#> [1] 0.4368371
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y<2\mid\y)=\Pr(\tilde y\le1\mid\y)}=0.4368371}$$
:::

:::paso r Paso 8. Predictiva posterior
? el **promedio** de 10 cuadrantes nuevos: se trabaja con la suma, y promedio > 1.2 equivale a suma > 12.
+ Partimos de la fórmula
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Fundamental de lo nuevo
$$\fu{\tilde y=\sum_{i=1}^{10}\tilde y_i\mid\theta\sim\mathcal P(10\theta)}$$
+ Reemplazamos las dos en la integral
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{(10\theta)^{\tilde y}e^{-10\theta}}{\tilde y!}}\;\po{\frac{13^{25}}{\Gamma(25)}\theta^{25-1}e^{-13\theta}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\frac{13^{25}\;10^{\tilde y}}{\Gamma(25)\,\tilde y!}\int_0^\infty \theta^{25+\tilde y-1}e^{-(13+10)\theta}\,d\theta$$
+ Núcleo de una Gamma: la integral vale
$$\frac{\Gamma(25+\tilde y)}{(13+10)^{25+\tilde y}}$$
+ Como $\Gamma(a+\tilde y)/(\Gamma(a)\,\tilde y!)=\binom{\tilde y+a-1}{a-1}$ con $a$ entero, se ordena en dos potencias
$$\pr{f(\tilde y\mid\y)}=\binom{\tilde y+25-1}{25-1}\left(\frac{13}{13+10}\right)^{25}\left(\frac{10}{13+10}\right)^{\tilde y}$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal{BN}(25,\,13/10)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\binom{\tilde y+25-1}{25-1}\left(\frac{13/10}{13/10+1}\right)^{25}\left(\frac{1}{13/10+1}\right)^{\tilde y}}$$
:::

:::paso r Paso 9. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\bar{\tilde y}>1.2\mid\y)=\Pr(\textstyle\sum\tilde y_i>12\mid\y)}$$
+ En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)
```r
m <- 10  # cambia: promedio > 1.2 es suma > 12, y beta.n se divide entre m
1 - pnbinom(12, size = alpha.n, prob = (beta.n/m)/(1 + beta.n/m))
#> [1] 0.8837152
```
+ Queda
$$\boxed{\pr{\Pr(\bar{\tilde y}>1.2\mid\y)=\Pr(\textstyle\sum\tilde y_i>12\mid\y)}=0.8837152}$$
:::

### 9. Pregunta 9: malezas en trigo

> **Enunciado**
>
> Las malezas por m² siguen Poisson$(\lambda)$. En 8 cuadrantes hay 167 en total. Priori conjugada con $\alpha=12$ y media 3.
>
> **a.** Probabilidad posterior de que el promedio de malezas sea mayor a 14.
>
> **b.** Probabilidad de encontrar menos de 16 en un nuevo cuadrante.

:::dist
Fundamental @ P @ y\mid\lambda @ \lambda
A priori @ G @ \lambda @ \alpha @ \beta
Posterior @ G @ \lambda\mid\underline{y} @ \alpha_n @ \beta_n
Predictiva @ BN @ \tilde y\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 9)
 # Pregunta 1: Distribucion posterior

y <- c(1, 0, 2, 0, 0, 0, 1, 0, 0, 0)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(1, shape = alpha.n, rate = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))
```
:::

> **💡 Pistas**
>
> - Halla β con la media de la Gamma.
> - Son conteos: fundamental Poisson.
> - La priori Gamma es conjugada.
> - Para lo nuevo sale una binomial negativa; con una suma de m, la tasa es βₙ/m.

**Solución**

**Variable:** $y$: malezas en un m². **Parámetro:** $\lambda>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\lambda)=\frac{\lambda^{y}e^{-\lambda}}{y!}},\qquad y=0,1,2,\dots$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\lambda$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\lambda\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \lambda)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\lambda\mid\y)}=\frac{\lambda^{\sum y_i}e^{-n\lambda}}{\prod y_i!}$$
+ Tachamos $\prod y_i!$ (no depende de $\lambda$) e identificamos $n=8$, $\sum y_i=167$
+ Queda
$$\boxed{\ve{L(\lambda\mid\y)\propto \lambda^{167}e^{-8\lambda}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\lambda$ antes de ver los datos.
+ Partimos de la media de la Gamma para hallar β
$$E[\lambda]=\frac\alpha\beta\;\Rightarrow\;3=\frac{12}{\beta}\;\Rightarrow\;\beta=4$$
+ Partimos de la función completa
$$\ap{f(\lambda)=\frac{4^{12}}{\Gamma(12)}\lambda^{12-1}e^{-4\lambda}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\lambda)\propto \lambda^{11}e^{-4\lambda}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\lambda\mid\y)}$: lo que se sabe de $\lambda$ después de los datos.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\lambda\mid\y)}\propto\ap{\lambda^{\alpha-1}e^{-\beta \lambda}}\;\ve{\lambda^{\sum y_i}e^{-n\lambda}}$$
+ Se juntan las bases iguales: es el núcleo de una Gamma
$$\po{=\lambda^{(\alpha+\sum y_i)-1}e^{-(\beta+n)\lambda}}$$
+ Queda
$$\po{\lambda\mid\y\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}$$
+ Identificamos las partes: $\ap{\alpha=12,\ \beta=4}$, $\ve{n=8,\ \sum y_i=167}$
+ Reemplazamos
$$\alpha_n=\ap{12}+\ve{167}=179,\qquad\beta_n=\ap{4}+\ve{8}=12$$
+ Con su función completa
$$\po{f(\lambda\mid\y)=\frac{12^{179}}{\Gamma(179)}\lambda^{178}e^{-12\lambda}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? la probabilidad pedida sobre $\lambda$.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\lambda>14\mid\y)}$$
+ Calculamos el área en R
```r
n <- 8; suma.y <- 167  # cambia: los datos
alpha <- 12
beta <- alpha/3  # cambia: sale de la media 3
alpha.n <- alpha + suma.y
beta.n <- beta + n
1 - pgamma(14, shape = alpha.n, rate = beta.n)
#> [1] 0.7923503
```
+ Queda
$$\boxed{\po{\Pr(\lambda>14\mid\y)}=0.7923503}$$
:::

:::paso r Paso 6. Predictiva posterior
? las malezas en **un** nuevo cuadrante.
+ Partimos de la fórmula
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{f(\tilde y\mid\lambda)}\,\po{f(\lambda\mid\y)}\,d\lambda$$
+ Fundamental de lo nuevo
$$\fu{\tilde y\mid\lambda\sim\mathcal P(\lambda)}$$
+ Reemplazamos las dos en la integral
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{\lambda^{\tilde y}e^{-\lambda}}{\tilde y!}}\;\po{\frac{12^{179}}{\Gamma(179)}\lambda^{179-1}e^{-12\lambda}}\,d\lambda$$
+ Salen las constantes y se juntan las bases iguales
$$=\frac{12^{179}}{\Gamma(179)\,\tilde y!}\int_0^\infty \lambda^{179+\tilde y-1}e^{-(12+1)\lambda}\,d\lambda$$
+ Núcleo de una Gamma: la integral vale
$$\frac{\Gamma(179+\tilde y)}{(12+1)^{179+\tilde y}}$$
+ Como $\Gamma(a+\tilde y)/(\Gamma(a)\,\tilde y!)=\binom{\tilde y+a-1}{a-1}$ con $a$ entero, se ordena en dos potencias
$$\pr{f(\tilde y\mid\y)}=\binom{\tilde y+179-1}{179-1}\left(\frac{12}{12+1}\right)^{179}\left(\frac{1}{12+1}\right)^{\tilde y}$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal{BN}(179,\,12)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\binom{\tilde y+179-1}{179-1}\left(\frac{12}{12+1}\right)^{179}\left(\frac{1}{12+1}\right)^{\tilde y}}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y<16\mid\y)=\Pr(\tilde y\le15\mid\y)}$$
+ En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)
```r
pnbinom(15, size = alpha.n, prob = beta.n/(1 + beta.n))
#> [1] 0.5763454
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y<16\mid\y)=\Pr(\tilde y\le15\mid\y)}=0.5763454}$$
:::

### 10. Pregunta 10: partículas PM2.5

> **Enunciado**
>
> El número de partículas por unidad de volumen es Poisson$(\theta)$. En 10 puntos: 2 1 0 3 2 1 2 1 0 3. Priori conjugada con $\alpha=10$ y varianza 0.625.
>
> **a.** Posterior de $\theta$.
>
> **b.** Probabilidad de menos de 3 partículas en un nuevo punto.
>
> **c.** Probabilidad de que el total en 10 puntos nuevos sea mayor que 15.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
Predictiva @ BN @ \tilde y\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 9)
 # Pregunta 1: Distribucion posterior

y <- c(1, 0, 2, 0, 0, 0, 1, 0, 0, 0)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(1, shape = alpha.n, rate = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))
```
:::

> **💡 Pistas**
>
> - Halla β con la varianza de la Gamma.
> - Son conteos: fundamental Poisson.
> - La priori Gamma es conjugada.
> - Para lo nuevo sale una binomial negativa; con una suma de m, la tasa es βₙ/m.

**Solución**

**Variable:** $y$: partículas en un punto. **Parámetro:** $\theta>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac{\theta^{y}e^{-\theta}}{y!}},\qquad y=0,1,2,\dots$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\frac{\theta^{\sum y_i}e^{-n\theta}}{\prod y_i!}$$
+ Tachamos $\prod y_i!$ (no depende de $\theta$) e identificamos $n=10$, $\sum y_i=15$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{15}e^{-10\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos.
+ Partimos de la varianza de la Gamma para hallar β
$$Var(\theta)=\frac{\alpha}{\beta^2}\;\Rightarrow\;0.625=\frac{10}{\beta^2}\;\Rightarrow\;\beta=4$$
+ Partimos de la función completa
$$\ap{f(\theta)=\frac{4^{10}}{\Gamma(10)}\theta^{10-1}e^{-4\theta}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \theta^{9}e^{-4\theta}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}e^{-\beta \theta}}\;\ve{\theta^{\sum y_i}e^{-n\theta}}$$
+ Se juntan las bases iguales: es el núcleo de una Gamma
$$\po{=\theta^{(\alpha+\sum y_i)-1}e^{-(\beta+n)\theta}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}$$
+ Identificamos las partes: $\ap{\alpha=10,\ \beta=4}$, $\ve{n=10,\ \sum y_i=15}$
+ Reemplazamos
$$\alpha_n=\ap{10}+\ve{15}=25,\qquad\beta_n=\ap{4}+\ve{10}=14$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{14^{25}}{\Gamma(25)}\theta^{24}e^{-14\theta}}$$
:::

:::paso r Paso 5. Predictiva posterior
? las partículas en **un** nuevo punto.
+ Partimos de la fórmula
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Fundamental de lo nuevo
$$\fu{\tilde y\mid\theta\sim\mathcal P(\theta)}$$
+ Reemplazamos las dos en la integral
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{\theta^{\tilde y}e^{-\theta}}{\tilde y!}}\;\po{\frac{14^{25}}{\Gamma(25)}\theta^{25-1}e^{-14\theta}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\frac{14^{25}}{\Gamma(25)\,\tilde y!}\int_0^\infty \theta^{25+\tilde y-1}e^{-(14+1)\theta}\,d\theta$$
+ Núcleo de una Gamma: la integral vale
$$\frac{\Gamma(25+\tilde y)}{(14+1)^{25+\tilde y}}$$
+ Como $\Gamma(a+\tilde y)/(\Gamma(a)\,\tilde y!)=\binom{\tilde y+a-1}{a-1}$ con $a$ entero, se ordena en dos potencias
$$\pr{f(\tilde y\mid\y)}=\binom{\tilde y+25-1}{25-1}\left(\frac{14}{14+1}\right)^{25}\left(\frac{1}{14+1}\right)^{\tilde y}$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal{BN}(25,\,14)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\binom{\tilde y+25-1}{25-1}\left(\frac{14}{14+1}\right)^{25}\left(\frac{1}{14+1}\right)^{\tilde y}}$$
:::

:::paso r Paso 6. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y<3\mid\y)=\Pr(\tilde y\le2\mid\y)}$$
+ En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)
```r
y <- c(2,1,0,3,2,1,2,1,0,3); n <- length(y); suma.y <- sum(y)  # cambia: los datos
alpha <- 10
beta <- sqrt(alpha/0.625)  # cambia: sale de la varianza
alpha.n <- alpha + suma.y
beta.n <- beta + n
pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))
#> [1] 0.7326198
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y<3\mid\y)=\Pr(\tilde y\le2\mid\y)}=0.7326198}$$
:::

:::paso r Paso 7. Predictiva posterior
? el **total** en 10 puntos nuevos.
+ Partimos de la fórmula
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Fundamental de lo nuevo
$$\fu{\tilde y=\sum_{i=1}^{10}\tilde y_i\mid\theta\sim\mathcal P(10\theta)}$$
+ Reemplazamos las dos en la integral
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{(10\theta)^{\tilde y}e^{-10\theta}}{\tilde y!}}\;\po{\frac{14^{25}}{\Gamma(25)}\theta^{25-1}e^{-14\theta}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\frac{14^{25}\;10^{\tilde y}}{\Gamma(25)\,\tilde y!}\int_0^\infty \theta^{25+\tilde y-1}e^{-(14+10)\theta}\,d\theta$$
+ Núcleo de una Gamma: la integral vale
$$\frac{\Gamma(25+\tilde y)}{(14+10)^{25+\tilde y}}$$
+ Como $\Gamma(a+\tilde y)/(\Gamma(a)\,\tilde y!)=\binom{\tilde y+a-1}{a-1}$ con $a$ entero, se ordena en dos potencias
$$\pr{f(\tilde y\mid\y)}=\binom{\tilde y+25-1}{25-1}\left(\frac{14}{14+10}\right)^{25}\left(\frac{10}{14+10}\right)^{\tilde y}$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal{BN}(25,\,14/10)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\binom{\tilde y+25-1}{25-1}\left(\frac{14/10}{14/10+1}\right)^{25}\left(\frac{1}{14/10+1}\right)^{\tilde y}}$$
:::

:::paso r Paso 8. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\textstyle\sum\tilde y_i>15\mid\y)}$$
+ En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)
```r
m <- 10  # cambia: total de m puntos, beta.n se divide entre m
1 - pnbinom(15, size = alpha.n, prob = (beta.n/m)/(1 + beta.n/m))
#> [1] 0.6426958
```
+ Queda
$$\boxed{\pr{\Pr(\textstyle\sum\tilde y_i>15\mid\y)}=0.6426958}$$
:::

### 11. Pregunta 11: duración de baterías

> **Enunciado**
>
> La duración de una batería es exponencial$(\lambda)$ con priori $\lambda\sim\mathcal G(8,4)$. En 10 baterías (miles de horas): 5.3 4.8 5.5 4.7 5.2 5.0 4.6 5.1 4.9 5.4.
>
> **a.** Posterior de $\lambda$.
>
> **b.** Probabilidad posterior de que $\lambda$ esté entre 0.2 y 0.4.
>
> **c.** Probabilidad de que una nueva batería dure más de 6000 horas.
>
> **d.** Probabilidad de que la duración total de 5 baterías nuevas esté entre 15000 y 35000 horas.

:::dist
Fundamental @ E @ y\mid\lambda @ \lambda
A priori @ G @ \lambda @ \alpha @ \beta
Posterior @ G @ \lambda\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 10)
 # Pregunta 1: Distribucion posterior

y <- c(0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007)
n <- length(y)
alpha <- 45
beta <- 5

alpha.n <- alpha + n
beta.n <- beta + sum(y)
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(10, shape = alpha.n, rate = beta.n)

 # Otras funciones importantes
library(extraDistr)
ppareto(q = , a = , b = )
pbetapr(q, shape1 = , shape2 = )
pf(q = , df1 = , df2 = )
```
:::

> **💡 Pistas**
>
> - Son tiempos: fundamental exponencial con tasa.
> - La priori Gamma es conjugada: n a la forma, Σy a la tasa.
> - Una observación nueva lleva a una Pareto; una suma, a una F.
> - Ojo con las unidades: los datos están en miles de horas.

**Solución**

**Variable:** $y$: duración (miles de horas). **Parámetro:** $\lambda>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\lambda)=\lambda e^{-\lambda y}},\qquad y>0$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\lambda$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\lambda\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \lambda)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\lambda\mid\y)}=\lambda^{n}e^{-\lambda\sum y_i}$$
+ Identificamos $n=10$, $\sum y_i=50.5$
+ Queda
$$\boxed{\ve{L(\lambda\mid\y)\propto \lambda^{10}e^{-50.5\lambda}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\lambda$ antes de ver los datos.
+ Partimos de la función completa
$$\ap{f(\lambda)=\frac{4^{8}}{\Gamma(8)}\lambda^{8-1}e^{-4\lambda}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\lambda)\propto \lambda^{7}e^{-4\lambda}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\lambda\mid\y)}$: lo que se sabe de $\lambda$ después de los datos.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\lambda\mid\y)}\propto\ap{\lambda^{\alpha-1}e^{-\beta \lambda}}\;\ve{\lambda^{n}e^{-\lambda\sum y_i}}$$
+ Se juntan las bases iguales: es el núcleo de una Gamma
$$\po{=\lambda^{(\alpha+n)-1}e^{-(\beta+\sum y_i)\lambda}}$$
+ Queda
$$\po{\lambda\mid\y\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}$$
+ Identificamos las partes: $\ap{\alpha=8,\ \beta=4}$, $\ve{n=10,\ \sum y_i=50.5}$
+ Reemplazamos
$$\alpha_n=\ap{8}+\ve{10}=18,\qquad\beta_n=\ap{4}+\ve{50.5}=54.5$$
+ Con su función completa
$$\po{f(\lambda\mid\y)=\frac{54.5^{18}}{\Gamma(18)}\lambda^{17}e^{-54.5\lambda}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? la probabilidad pedida sobre $\lambda$.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(0.2<\lambda<0.4\mid\y)}$$
+ Calculamos el área en R
```r
y <- c(5.3,4.8,5.5,4.7,5.2,5.0,4.6,5.1,4.9,5.4)  # cambia: datos
n <- length(y)
alpha <- 8
beta <- 4
alpha.n <- alpha + n
beta.n <- beta + sum(y)
pgamma(0.4, shape = alpha.n, rate = beta.n) - pgamma(0.2, shape = alpha.n, rate = beta.n)  # cambia: un intervalo
#> [1] 0.7904942
```
+ Queda
$$\boxed{\po{\Pr(0.2<\lambda<0.4\mid\y)}=0.7904942}$$
:::

:::paso r Paso 6. Predictiva posterior
? la duración de **una** observación nueva. No está en las diapositivas: se deduce.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{f(\tilde y\mid\lambda)}\,\po{f(\lambda\mid\y)}\,d\lambda$$
+ Reemplazamos la exponencial y la posterior
$$=\int_0^\infty\fu{\lambda e^{-\lambda\tilde y}}\,\po{\frac{54.5^{18}}{\Gamma(18)}\lambda^{18-1}e^{-54.5\lambda}}\,d\lambda$$
+ Sale la constante y se juntan las bases iguales
$$=\frac{54.5^{18}}{\Gamma(18)}\int_0^\infty\lambda^{19-1}e^{-(54.5+\tilde y)\lambda}\,d\lambda$$
+ Núcleo de una Gamma$(19,\,54.5+\tilde y)$: la integral vale
$$\frac{\Gamma(19)}{(54.5+\tilde y)^{19}}$$
+ Como $\Gamma(19)=18\,\Gamma(18)$, se tacha $\Gamma(18)$
$$\pr{f(\tilde y\mid\y)=\frac{18\cdot54.5^{18}}{(\tilde y+54.5)^{19}}},\qquad\tilde y>0$$
+ Con $\tilde w=\tilde y+54.5$ (la derivada es 1) queda la densidad de una Pareto
$$\pr{f(\tilde w\mid\y)=\frac{18\cdot54.5^{18}}{\tilde w^{18+1}}},\quad\tilde w>54.5\;\Rightarrow\;\boxed{\pr{\tilde w\mid\y\sim\text{Pareto}(18,\,54.5)}}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? que dure más de 6.
+ Integramos la Pareto desde $\tilde w=6+54.5$
$$\pr{\Pr(\tilde y>6\mid\y)}=\int_{6+54.5}^\infty\frac{18\cdot54.5^{18}}{\tilde w^{18+1}}\,d\tilde w=\left(\frac{54.5}{6+54.5}\right)^{18}$$
+ En R es la cola de la Pareto
```r
library(extraDistr)  # extraDistr:: porque LaplacesDemon tiene otro ppareto
extraDistr::ppareto(6 + beta.n, a = alpha.n, b = beta.n, lower.tail = FALSE)  # cambia: q = y + beta.n
#> [1] 0.152595
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>6\mid\y)=\left(\frac{\beta_n}{6+\beta_n}\right)^{\alpha_n}}=0.152595}$$
:::

:::paso r Paso 8. Predictiva de la suma
? la duración **total** de 5 observaciones nuevas. Ni la beta prima ni la F están en las diapositivas: se llega a ellas.
+ La suma de exponenciales es Gamma
$$\fu{\tilde y=\sum_{i=1}^{5}\tilde y_i\mid\lambda\sim\mathcal G(5,\lambda)}$$
+ Planteamos la integral contra la posterior
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{\lambda^{5}}{\Gamma(5)}\tilde y^{5-1}e^{-\lambda\tilde y}}\,\po{\frac{54.5^{18}}{\Gamma(18)}\lambda^{18-1}e^{-54.5\lambda}}\,d\lambda$$
+ Núcleo de una Gamma$(23,\,54.5+\tilde y)$
$$\pr{f(\tilde y\mid\y)=\frac{\Gamma(23)}{\Gamma(5)\Gamma(18)}\frac{54.5^{18}\,\tilde y^{5-1}}{(54.5+\tilde y)^{23}}}$$
+ Con $u=\tilde y/54.5$ (así $d\tilde y=54.5\,du$) se van las potencias de 54.5
$$f(u\mid\y)=\frac{\Gamma(23)}{\Gamma(5)\Gamma(18)}\,u^{5-1}(1+u)^{-23}$$
+ Es una **beta prima**$(5,\,18)$: por eso el profesor usa `pbetapr`
+ Cambiando además $\tilde w=\dfrac{18\,u}{5}$ queda la densidad de una F, la de `pf`
$$\boxed{\pr{\tilde w=\frac{18\,\tilde y}{5\cdot54.5}\,\Big|\,\y\sim F(10,\,36)}}$$
:::

:::paso r Paso 9. Probabilidad predictiva
? que el total esté entre 15 y 35.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(15<\tilde y<35\mid\y)}$$
+ Con `pbetapr` (se dividen los límites entre $\beta_n$) o con `pf`
```r
m <- 5
diff(pbetapr(c(15, 35)/beta.n, shape1 = m, shape2 = alpha.n))  # cambia: q = suma/beta.n
w <- alpha.n * c(15, 35) / (m * beta.n)
diff(pf(w, df1 = 2*m, df2 = 2*alpha.n))  # lo mismo con la F
#> [1] 0.4367966
#> [1] 0.4367966
```
+ Queda
$$\boxed{\pr{\Pr(15<\tilde y<35\mid\y)}=0.4367966}$$
:::

### 12. Pregunta 12: lámparas de proyector

> **Enunciado**
>
> La duración (años) de lámparas es exponencial. En 5 proyectores: 4.5, 4.2, 3.8, 4.3, 3.9. La priori es conjugada con media 2 y varianza 1.
>
> **a.** Posterior y probabilidad de que la tasa de fallas por año sea mayor de 0.5.
>
> **b.** Probabilidad de que una lámpara nueva dure más de 4 años.
>
> **c.** Probabilidad de que la duración total de 8 lámparas nuevas esté entre 30 y 45 años.

:::dist
Fundamental @ E @ y\mid\lambda @ \lambda
A priori @ G @ \lambda @ \alpha @ \beta
Posterior @ G @ \lambda\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 10)
 # Pregunta 1: Distribucion posterior

y <- c(0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007)
n <- length(y)
alpha <- 45
beta <- 5

alpha.n <- alpha + n
beta.n <- beta + sum(y)
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(10, shape = alpha.n, rate = beta.n)

 # Otras funciones importantes
library(extraDistr)
ppareto(q = , a = , b = )
pbetapr(q, shape1 = , shape2 = )
pf(q = , df1 = , df2 = )
```
:::

> **💡 Pistas**
>
> - Con la media y la varianza salen α y β.
> - Son tiempos: fundamental exponencial con tasa.
> - La priori Gamma es conjugada: n a la forma, Σy a la tasa.
> - Una observación nueva lleva a una Pareto; una suma, a una F.

**Solución**

**Variable:** $y$: duración de una lámpara (años). **Parámetro:** $\lambda>0$, tasa de fallas

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\lambda)=\lambda e^{-\lambda y}},\qquad y>0$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\lambda$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\lambda\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \lambda)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\lambda\mid\y)}=\lambda^{n}e^{-\lambda\sum y_i}$$
+ Identificamos $n=5$, $\sum y_i=20.7$
+ Queda
$$\boxed{\ve{L(\lambda\mid\y)\propto \lambda^{5}e^{-20.7\lambda}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\lambda$ antes de ver los datos.
+ Partimos de la media y la varianza para hallar α y β
$$\frac\alpha\beta=2,\;\;\frac{\alpha}{\beta^2}=1\;\Rightarrow\;\beta=\frac{2}{1}=2,\;\;\alpha=4$$
+ Partimos de la función completa
$$\ap{f(\lambda)=\frac{2^{4}}{\Gamma(4)}\lambda^{4-1}e^{-2\lambda}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\lambda)\propto \lambda^{3}e^{-2\lambda}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\lambda\mid\y)}$: lo que se sabe de $\lambda$ después de los datos.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\lambda\mid\y)}\propto\ap{\lambda^{\alpha-1}e^{-\beta \lambda}}\;\ve{\lambda^{n}e^{-\lambda\sum y_i}}$$
+ Se juntan las bases iguales: es el núcleo de una Gamma
$$\po{=\lambda^{(\alpha+n)-1}e^{-(\beta+\sum y_i)\lambda}}$$
+ Queda
$$\po{\lambda\mid\y\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}$$
+ Identificamos las partes: $\ap{\alpha=4,\ \beta=2}$, $\ve{n=5,\ \sum y_i=20.7}$
+ Reemplazamos
$$\alpha_n=\ap{4}+\ve{5}=9,\qquad\beta_n=\ap{2}+\ve{20.7}=22.7$$
+ Con su función completa
$$\po{f(\lambda\mid\y)=\frac{22.7^{9}}{\Gamma(9)}\lambda^{8}e^{-22.7\lambda}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? la probabilidad pedida sobre $\lambda$.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\lambda>0.5\mid\y)}$$
+ Calculamos el área en R
```r
y <- c(4.5,4.2,3.8,4.3,3.9)  # cambia: datos
n <- length(y)
alpha <- 4  # cambia: media 2 y varianza 1
beta <- 2
alpha.n <- alpha + n
beta.n <- beta + sum(y)
1 - pgamma(0.5, shape = alpha.n, rate = beta.n)
#> [1] 0.2023829
```
+ Queda
$$\boxed{\po{\Pr(\lambda>0.5\mid\y)}=0.2023829}$$
:::

:::paso r Paso 6. Predictiva posterior
? la duración de **una** observación nueva. No está en las diapositivas: se deduce.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{f(\tilde y\mid\lambda)}\,\po{f(\lambda\mid\y)}\,d\lambda$$
+ Reemplazamos la exponencial y la posterior
$$=\int_0^\infty\fu{\lambda e^{-\lambda\tilde y}}\,\po{\frac{22.7^{9}}{\Gamma(9)}\lambda^{9-1}e^{-22.7\lambda}}\,d\lambda$$
+ Sale la constante y se juntan las bases iguales
$$=\frac{22.7^{9}}{\Gamma(9)}\int_0^\infty\lambda^{10-1}e^{-(22.7+\tilde y)\lambda}\,d\lambda$$
+ Núcleo de una Gamma$(10,\,22.7+\tilde y)$: la integral vale
$$\frac{\Gamma(10)}{(22.7+\tilde y)^{10}}$$
+ Como $\Gamma(10)=9\,\Gamma(9)$, se tacha $\Gamma(9)$
$$\pr{f(\tilde y\mid\y)=\frac{9\cdot22.7^{9}}{(\tilde y+22.7)^{10}}},\qquad\tilde y>0$$
+ Con $\tilde w=\tilde y+22.7$ (la derivada es 1) queda la densidad de una Pareto
$$\pr{f(\tilde w\mid\y)=\frac{9\cdot22.7^{9}}{\tilde w^{9+1}}},\quad\tilde w>22.7\;\Rightarrow\;\boxed{\pr{\tilde w\mid\y\sim\text{Pareto}(9,\,22.7)}}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? que dure más de 4.
+ Integramos la Pareto desde $\tilde w=4+22.7$
$$\pr{\Pr(\tilde y>4\mid\y)}=\int_{4+22.7}^\infty\frac{9\cdot22.7^{9}}{\tilde w^{9+1}}\,d\tilde w=\left(\frac{22.7}{4+22.7}\right)^{9}$$
+ En R es la cola de la Pareto
```r
library(extraDistr)  # extraDistr:: porque LaplacesDemon tiene otro ppareto
extraDistr::ppareto(4 + beta.n, a = alpha.n, b = beta.n, lower.tail = FALSE)  # cambia: q = y + beta.n
#> [1] 0.2320766
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>4\mid\y)=\left(\frac{\beta_n}{4+\beta_n}\right)^{\alpha_n}}=0.2320766}$$
:::

:::paso r Paso 8. Predictiva de la suma
? la duración **total** de 8 observaciones nuevas. Ni la beta prima ni la F están en las diapositivas: se llega a ellas.
+ La suma de exponenciales es Gamma
$$\fu{\tilde y=\sum_{i=1}^{8}\tilde y_i\mid\lambda\sim\mathcal G(8,\lambda)}$$
+ Planteamos la integral contra la posterior
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{\lambda^{8}}{\Gamma(8)}\tilde y^{8-1}e^{-\lambda\tilde y}}\,\po{\frac{22.7^{9}}{\Gamma(9)}\lambda^{9-1}e^{-22.7\lambda}}\,d\lambda$$
+ Núcleo de una Gamma$(17,\,22.7+\tilde y)$
$$\pr{f(\tilde y\mid\y)=\frac{\Gamma(17)}{\Gamma(8)\Gamma(9)}\frac{22.7^{9}\,\tilde y^{8-1}}{(22.7+\tilde y)^{17}}}$$
+ Con $u=\tilde y/22.7$ (así $d\tilde y=22.7\,du$) se van las potencias de 22.7
$$f(u\mid\y)=\frac{\Gamma(17)}{\Gamma(8)\Gamma(9)}\,u^{8-1}(1+u)^{-17}$$
+ Es una **beta prima**$(8,\,9)$: por eso el profesor usa `pbetapr`
+ Cambiando además $\tilde w=\dfrac{9\,u}{8}$ queda la densidad de una F, la de `pf`
$$\boxed{\pr{\tilde w=\frac{9\,\tilde y}{8\cdot22.7}\,\Big|\,\y\sim F(16,\,18)}}$$
:::

:::paso r Paso 9. Probabilidad predictiva
? que el total esté entre 30 y 45.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(30<\tilde y<45\mid\y)}$$
+ Con `pbetapr` (se dividen los límites entre $\beta_n$) o con `pf`
```r
m <- 8
diff(pbetapr(c(30, 45)/beta.n, shape1 = m, shape2 = alpha.n))  # cambia: q = suma/beta.n
w <- alpha.n * c(30, 45) / (m * beta.n)
diff(pf(w, df1 = 2*m, df2 = 2*alpha.n))  # lo mismo con la F
#> [1] 0.1559056
#> [1] 0.1559056
```
+ Queda
$$\boxed{\pr{\Pr(30<\tilde y<45\mid\y)}=0.1559056}$$
:::

### 13. Pregunta 13: tamaño de muestra

> **Enunciado**
>
> El tiempo de vida de un foco es exponencial$(\theta)$ y la priori de $\theta$ es gamma con coeficiente de variación 0.5. Si se desea que el coeficiente de variación posterior sea 0.1, ¿cuántos focos deben conformar la muestra?

:::dist
A priori+E @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha+n @ \beta+\sum y_i
```r
 # código del profesor (Ejemplo 7, capítulo 2)
y <- c(3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9)
sigma2 <- 25
n <- length(y)
mu.0 <- 0
tau2.0 <- 100

mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n

 # Pregunta 2: Probabilidad posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n))

 # Pregunta 3: Probabilidad predictiva posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))
```
:::

> **💡 Pistas**
>
> - El coeficiente de variación es desviación entre media.
> - En la Gamma solo depende de la forma.
> - La forma posterior es α + n.

**Solución**

**Variable:** $y$: tiempo de vida de un foco. **Incógnita:** $n$

:::paso a Paso 1. Coeficiente de variación a priori
? hallar α.
+ Partimos de la definición
$$CV=\frac{\sqrt{Var(\theta)}}{E[\theta]}=\frac{\sqrt{\alpha/\beta^2}}{\alpha/\beta}$$
+ Tachamos β, que se cancela
$$CV=\frac{\sqrt{\alpha}/\cancel{\beta}}{\alpha/\cancel{\beta}}=\frac{1}{\sqrt\alpha}$$
+ Reemplazamos y queda
$$\ap{0.5=\frac1{\sqrt\alpha}\;\Rightarrow\;\alpha=4}$$
:::

:::paso p Paso 2. Coeficiente de variación posterior
? hallar n.
+ Partimos de la posterior conjugada
$$\po{\theta\mid\y\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}$$
+ La misma fórmula, con la forma posterior
$$\po{CV=\frac{1}{\sqrt{\alpha+n}}}$$
+ Reemplazamos
$$0.1=\frac{1}{\sqrt{4+n}}\;\Rightarrow\;4+n=100$$
+ Queda (no depende de los datos observados)
$$\boxed{n=96\text{ focos}}$$
:::

### 14. Pregunta 14: predictiva de la suma y del promedio (normal)

> **Enunciado**
>
> $y_1,\dots,y_n$ es una muestra de $\mathcal N(\theta,\sigma^2)$, con $\sigma^2$ conocido y $\theta\sim\mathcal N(\mu_0,\tau_0^2)$.
>
> **a.** Predictiva posterior de la suma de $m$ observaciones.
>
> **b.** Predictiva posterior del promedio de $m$ observaciones.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
Posterior @ N @ \theta\mid\underline{y} @ \mu_n @ \tau_n^2
```r
 # código del profesor (Ejemplo 7, capítulo 2)
y <- c(3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9)
sigma2 <- 25
n <- length(y)
mu.0 <- 0
tau2.0 <- 100

mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n

 # Pregunta 2: Probabilidad posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n))

 # Pregunta 3: Probabilidad predictiva posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))
```
:::

> **💡 Pistas**
>
> - La posterior es la de siempre.
> - Cambia la fundamental de lo nuevo: suma de normales independientes.
> - Usa la media y la varianza totales: E[ỹ] = E[E[ỹ|θ]] y Var = E[Var] + Var[E].

**Solución**

**Variable:** $\tilde y$: suma (o promedio) de $m$ observaciones nuevas. **Parámetro:** $\theta$

:::paso p Paso 1. Dist. posterior
? partir de lo ya conocido.
+ Partimos de priori × verosimilitud
$$\po{f(\theta\mid\y)}\propto\ap{\exp\left\{-\tfrac{(\theta-\mu_0)^2}{2\tau_0^2}\right\}}\;\ve{\exp\left\{-\tfrac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Se desarrollan los cuadrados y se tacha lo que no tiene $\theta$
$$\po{\propto\exp\left\{-\tfrac12\left[\theta^2\left(\tfrac{1}{\tau_0^2}+\tfrac{n}{\sigma^2}\right)-2\theta\left(\tfrac{\mu_0}{\tau_0^2}+\tfrac{n\bar y}{\sigma^2}\right)\right]\right\}}$$
+ Se completa el cuadrado: es el núcleo de una normal
$$\po{\propto\exp\left\{-\frac{(\theta-\mu_n)^2}{2\tau_n^2}\right\}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal N(\mu_n,\tau_n^2)}$$
+ Con
$$\tau_n^2=\left(\frac1{\tau_0^2}+\frac n{\sigma^2}\right)^{-1},\qquad\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)$$
:::

:::paso f Paso 2 (a). Fundamental de la suma
? cómo se comporta la suma dado θ.
+ Partimos de la suma de normales independientes
$$\fu{\tilde y=\sum_{i=1}^m\tilde y_i\mid\theta\sim\mathcal N(m\theta,\;m\sigma^2)}$$
:::

:::paso r Paso 3 (a). Predictiva de la suma
? quitar θ.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Fundamental de lo nuevo: la suma de $m$ normales
$$\fu{\tilde y\mid\theta\sim\mathcal N(m\theta,\;m\sigma^2)}$$
+ Reemplazamos las dos normales (sin constantes)
$$\pr{f(\tilde y\mid\y)}\propto\int\fu{e^{-(\tilde y-m\theta)^2/(2m\sigma^2)}}\;\po{e^{-(\theta-\mu_n)^2/(2\tau_n^2)}}\,d\theta$$
+ Se escribe $(\tilde y-m\theta)^2/m\sigma^2=(\theta-\tilde y/m)^2/(\sigma^2/m)$ y se completa el cuadrado en $\theta$
$$\left(\tfrac{m}{\sigma^2}+\tfrac1{\tau_n^2}\right)(\theta-\hat\theta)^2+\frac{(\tilde y/m-\mu_n)^2}{\sigma^2/m+\tau_n^2}$$
+ La integral en $\theta$ es constante. Se multiplica arriba y abajo por $m^2$
$$\pr{f(\tilde y\mid\y)\propto\exp\left\{-\frac{(\tilde y-m\mu_n)^2}{2(m\sigma^2+m^2\tau_n^2)}\right\}}$$
+ Queda
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal N(m\mu_n,\;m^2\tau_n^2+m\sigma^2)}}$$
:::

:::paso r Paso 4 (b). Predictiva del promedio
? la misma, dividida entre m.
+ Partimos del cambio de variable
$$\bar{\tilde y}=\tilde y/m$$
+ La media se divide entre m y la varianza entre m²
$$E=\frac{m\mu_n}{m},\qquad Var=\frac{m^2\tau_n^2+m\sigma^2}{m^2}$$
+ Queda
$$\boxed{\pr{\bar{\tilde y}\mid\y\sim\mathcal N\left(\mu_n,\;\tau_n^2+\frac{\sigma^2}{m}\right)}}\;\;\blacksquare$$
:::

### 15. Pregunta 15: predictiva con varianza desconocida

> **Enunciado**
>
> $y_1,\dots,y_n$ es una muestra de $\mathcal N(\theta,\sigma^2)$, con $\theta$ conocido y $\sigma^2\sim\chi^2$-inv$(\nu_0,\sigma_0^2)$.
>
> **a.** Predictiva posterior de una nueva observación.
>
> **b.** Predictiva posterior de la suma de $m$ observaciones nuevas.

:::dist
Fundamental @ N @ y\mid\sigma^2 @ \theta @ \sigma^2
Posterior @ CI @ \sigma^2\mid\underline{y} @ \nu_n @ \sigma_n^2
```r
 # código del profesor (Ejemplo 8, capítulo 2)
y <- c(499.75, 500.42, 500.20, 500.16, 500.26, 500.18, 500.06, 500.10, 500.28, 499.85,
       500.27, 499.75, 499.81, 499.95)
n <- length(y)
theta <- 500
v0 <- 4
sigma2.0 <- 0.025

vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + sum((y - theta)^2))/vn
vn
sigma2.n

 # Pregunta 2: Probabilidad posterior

1 - pinvchisq(0.05, nu = vn, tau = sigma2.n)
```
:::

> **💡 Pistas**
>
> - La posterior es chi-cuadrado inversa.
> - Dentro de la integral queda otra chi-cuadrado inversa.
> - Para la suma cambian la media y la varianza de la fundamental.
> - Al final reconoce la forma $\left[1+\frac{1}{\nu}\left(\frac{x-\mu}{\sigma}\right)^2\right]^{-(\nu+1)/2}$: es una t de Student con $\nu$ grados de libertad, centro $\mu$ y escala $\sigma^2$.

**Solución**

**Variable:** $\tilde y$ continua. **Parámetro:** $\sigma^2>0$

:::paso p Paso 1. Dist. posterior
? partir de lo ya conocido.
+ Partimos de priori × verosimilitud
$$\po{f(\sigma^2\mid\y)}\propto\ap{(\sigma^2)^{-(\nu_0/2+1)}e^{-\nu_0\sigma_0^2/(2\sigma^2)}}\;\ve{(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}}$$
+ Se juntan las bases iguales: es el núcleo de una chi-cuadrado inversa
$$\po{=(\sigma^2)^{-\left(\frac{\nu_0+n}{2}+1\right)}\exp\left\{-\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Queda
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(\nu_n,\sigma_n^2)}$$
+ Solo la parte con σ²
$$\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(\nu_n/2+1)}e^{-\nu_n\sigma_n^2/(2\sigma^2)}}$$
:::

:::paso r Paso 2 (a). Predictiva de una observación
? quitar σ².
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{f(\tilde y\mid\sigma^2)}\,\po{f(\sigma^2\mid\y)}\,d\sigma^2$$
+ Reemplazamos
$$\propto\int_0^\infty\fu{(\sigma^2)^{-1/2}e^{-(\tilde y-\theta)^2/(2\sigma^2)}}\,\po{(\sigma^2)^{-(\nu_n/2+1)}e^{-\nu_n\sigma_n^2/(2\sigma^2)}}\,d\sigma^2$$
+ Juntamos las bases iguales
$$\int_0^\infty(\sigma^2)^{-\left(\frac{\nu_n+1}{2}+1\right)}\exp\left\{-\frac{(\tilde y-\theta)^2+\nu_n\sigma_n^2}{2\sigma^2}\right\}d\sigma^2$$
+ Es el núcleo de una inversa: la integral vale
$$\Gamma\left(\tfrac{\nu_n+1}{2}\right)\left[\frac{(\tilde y-\theta)^2+\nu_n\sigma_n^2}{2}\right]^{-\frac{\nu_n+1}{2}}$$
+ Sacamos $\nu_n\sigma_n^2$ del corchete y tachamos lo que no depende de $\tilde y$
$$\left[\cancel{\nu_n\sigma_n^2}\left(1+\frac{1}{\nu_n}\frac{(\tilde y-\theta)^2}{\sigma_n^2}\right)\right]^{-\frac{\nu_n+1}{2}}$$
+ Queda
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal T_{\nu_n}(\theta,\;\sigma_n^2)}}$$
:::

:::paso r Paso 3 (b). Predictiva de la suma
? cambiar la fundamental de lo nuevo.
+ Partimos de la suma de normales
$$\fu{\tilde y=\sum_{i=1}^m\tilde y_i\mid\sigma^2\sim\mathcal N(m\theta,\;m\sigma^2)}$$
+ Es la misma integral, cambiando $\theta$ por $m\theta$ y el exponente por $(\tilde y-m\theta)^2/(2m\sigma^2)$
$$\left[1+\frac{1}{\nu_n}\frac{(\tilde y-m\theta)^2}{m\sigma_n^2}\right]^{-\frac{\nu_n+1}{2}}$$
+ Queda
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal T_{\nu_n}(m\theta,\;m\sigma_n^2)}}\;\;\blacksquare$$
:::

### 16. Pregunta 16: prioris de Jeffreys

> **Enunciado**
>
> Hallar la priori no informativa de Jeffreys para el parámetro de:
>
> **a.** $y\mid\theta\sim\mathcal B(\theta)$
>
> **b.** $y\mid\theta\sim\mathcal P(\theta)$
>
> **c.** $y\mid\mu\sim\mathcal N(\mu,\sigma^2)$, $\sigma^2$ conocido
>
> **d.** $y\mid\sigma^2\sim\mathcal N(\mu,\sigma^2)$, $\mu$ conocido
>
> **e.** $y\mid\lambda\sim\mathcal E(\lambda)$
>
> **f.** $y\mid\alpha$ Maxwell: $f(y\mid\alpha)=\sqrt{\dfrac2\pi}\,\alpha^{3/2}y^2\exp\{-\alpha y^2/2\}$, $y>0$.

:::dist
a @ B @ y\mid\theta @ \theta
b @ P @ y\mid\theta @ \theta
c y d @ N @ y\mid\mu @ \mu @ \sigma^2
e @ E @ y\mid\lambda @ \lambda
```r
 # código del profesor (Ejemplo 11, capítulo 2)
n <- 15
sum.y <- 9
alpha <- 1/2
beta <- 1/2

alpha.n <- sum.y + alpha
beta.n <- n - sum.y + beta
alpha.n
beta.n

triplot(prior = c(alpha, beta), data = c(n, n - sum.y))

 # Pregunta 3: Probabilidad predictiva posterior

dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)
```
:::

> **💡 Pistas**
>
> - La receta: log f, derivar dos veces, J = −E, y raíz.
> - Al derivar, todo lo que no tiene el parámetro desaparece.
> - Al final reemplaza E[y] por su valor en cada modelo.

**Solución**

**Receta:** $f(y\mid\theta)\to\log f\to\dfrac{d^2}{d\theta^2}\to J(\theta)=-E[\cdot]\to f(\theta)\propto\sqrt{J(\theta)}$

:::paso a Paso (a). Bernoulli
? $\ap{f(\theta)\propto\sqrt{J(\theta)}}$
+ Partimos de la fundamental
$$\fu{f=\theta^y(1-\theta)^{1-y}}$$
+ Logaritmo
$$\log f=y\log\theta+(1-y)\log(1-\theta)$$
+ Primera derivada
$$\frac{y}{\theta}-\frac{1-y}{1-\theta}$$
+ Segunda derivada
$$-\frac{y}{\theta^2}-\frac{1-y}{(1-\theta)^2}$$
+ Información de Fisher: $J=-E[\text{segunda derivada}]$
$$E[y]=\theta\Rightarrow J=\frac{\theta}{\theta^2}+\frac{1-\theta}{(1-\theta)^2}=\frac1{\theta(1-\theta)}$$
+ Queda (la raíz de J, sin constantes)
$$\boxed{\ap{f(\theta)\propto \theta^{-1/2}(1-\theta)^{-1/2}}}$$
Es una $\mathcal{BE}(\frac12,\frac12)$: **propia** (integra 1).
:::

:::paso a Paso (b). Poisson
? $\ap{f(\theta)\propto\sqrt{J(\theta)}}$
+ Partimos de la fundamental
$$\fu{f=\theta^ye^{-\theta}/y!}$$
+ Logaritmo
$$\log f=y\log\theta-\theta-\cancel{\log y!}$$
+ Primera derivada
$$\frac{y}{\theta}-1$$
+ Segunda derivada
$$-\frac{y}{\theta^2}$$
+ Información de Fisher: $J=-E[\text{segunda derivada}]$
$$E[y]=\theta\Rightarrow J=\frac{\theta}{\theta^2}=\frac1\theta$$
+ Queda (la raíz de J, sin constantes)
$$\boxed{\ap{f(\theta)\propto \theta^{-1/2}}}$$
Es **impropia** (su integral no converge); sirve porque la posterior sí es una densidad.
:::

:::paso a Paso (c). Normal, media
? $\ap{f(\mu)\propto\sqrt{J(\mu)}}$
+ Partimos de la fundamental
$$\fu{f\propto e^{-(y-\mu)^2/(2\sigma^2)}}$$
+ Logaritmo
$$\log f=\text{cte}-\frac{(y-\mu)^2}{2\sigma^2}$$
+ Primera derivada
$$\frac{y-\mu}{\sigma^2}$$
+ Segunda derivada
$$-\frac1{\sigma^2}$$
+ Información de Fisher: $J=-E[\text{segunda derivada}]$
$$J=\frac1{\sigma^2}\text{ (no depende de }\mu)$$
+ Queda (la raíz de J, sin constantes)
$$\boxed{\ap{f(\mu)\propto 1}}$$
Es **impropia** (su integral no converge); sirve porque la posterior sí es una densidad.
:::

:::paso a Paso (d). Normal, varianza
? $\ap{f(\sigma^2)\propto\sqrt{J(\sigma^2)}}$
+ Partimos de la fundamental
$$\fu{f\propto(\sigma^2)^{-1/2}e^{-(y-\mu)^2/(2\sigma^2)}}$$
+ Logaritmo
$$\log f=-\tfrac12\log\sigma^2-\frac{(y-\mu)^2}{2\sigma^2}$$
+ Primera derivada
$$-\frac{1}{2\sigma^2}+\frac{(y-\mu)^2}{2(\sigma^2)^2}$$
+ Segunda derivada
$$\frac{1}{2(\sigma^2)^2}-\frac{(y-\mu)^2}{(\sigma^2)^3}$$
+ Información de Fisher: $J=-E[\text{segunda derivada}]$
$$E[(y-\mu)^2]=\sigma^2\Rightarrow J=-\frac1{2\sigma^4}+\frac1{\sigma^4}=\frac1{2\sigma^4}$$
+ Queda (la raíz de J, sin constantes)
$$\boxed{\ap{f(\sigma^2)\propto \sigma^{-2}}}$$
Es **impropia** (su integral no converge); sirve porque la posterior sí es una densidad.
:::

:::paso a Paso (e). Exponencial
? $\ap{f(\lambda)\propto\sqrt{J(\lambda)}}$
+ Partimos de la fundamental
$$\fu{f=\lambda e^{-\lambda y}}$$
+ Logaritmo
$$\log f=\log\lambda-\lambda y$$
+ Primera derivada
$$\frac1\lambda-y$$
+ Segunda derivada
$$-\frac1{\lambda^2}$$
+ Información de Fisher: $J=-E[\text{segunda derivada}]$
$$J=\frac1{\lambda^2}$$
+ Queda (la raíz de J, sin constantes)
$$\boxed{\ap{f(\lambda)\propto \lambda^{-1}}}$$
Es **impropia** (su integral no converge); sirve porque la posterior sí es una densidad.
:::

:::paso a Paso (f). Maxwell
? $\ap{f(\alpha)\propto\sqrt{J(\alpha)}}$
+ Partimos de la fundamental
$$\fu{f=\sqrt{2/\pi}\,\alpha^{3/2}y^2e^{-\alpha y^2/2}}$$
+ Logaritmo
$$\log f=\text{cte}+\tfrac32\log\alpha-\frac{\alpha y^2}{2}$$
+ Primera derivada
$$\frac{3}{2\alpha}-\frac{y^2}{2}$$
+ Segunda derivada
$$-\frac{3}{2\alpha^2}$$
+ Información de Fisher: $J=-E[\text{segunda derivada}]$
$$J=\frac3{2\alpha^2}$$
+ Queda (la raíz de J, sin constantes)
$$\boxed{\ap{f(\alpha)\propto \alpha^{-1}}}$$
Es **impropia** (su integral no converge); sirve porque la posterior sí es una densidad.
:::

### 17. Pregunta 17: Jeffreys para Rayleigh

> **Enunciado**
>
> Hallar la priori de Jeffreys para $\theta$ cuando $f(y\mid\theta)=\dfrac{1}{\theta^2}\,y\exp\left\{-\dfrac{y^2}{2\theta^2}\right\}$, $y>0$. Sugerencia: si $w=y^2$, entonces $w\mid\theta$ es exponencial.

:::dist
Para w = y² @ E @ w\mid\theta @ \frac{1}{2\theta^2}
```r
 # código del profesor (Ejemplo 11, capítulo 2)
n <- 15
sum.y <- 9
alpha <- 1/2
beta <- 1/2

alpha.n <- sum.y + alpha
beta.n <- n - sum.y + beta
alpha.n
beta.n

triplot(prior = c(alpha, beta), data = c(n, n - sum.y))

 # Pregunta 3: Probabilidad predictiva posterior

dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)
```
:::

> **💡 Pistas**
>
> - Misma receta de siempre.
> - Vas a necesitar E[y²].
> - w = y² es exponencial con media 2θ².

**Solución**

**Variable:** $y>0$. **Parámetro:** $\theta>0$

:::paso f Paso 1. Cambio de variable
? hallar E[y²].
+ Partimos del cambio
$$w=y^2,\quad y=\sqrt w,\quad\left|\frac{dy}{dw}\right|=\frac1{2\sqrt w}$$
+ Reemplazamos y tachamos
$$f(w\mid\theta)=\fu{\frac{\cancel{\sqrt w}}{\theta^2}e^{-w/(2\theta^2)}}\cdot\frac{1}{2\cancel{\sqrt w}}$$
+ Queda una exponencial
$$\fu{w\mid\theta\sim\mathcal E\left(\tfrac1{2\theta^2}\right)}\;\Rightarrow\;E[y^2]=2\theta^2$$
:::

:::paso a Paso (2). Información y priori
? $\ap{f(\theta)\propto\sqrt{J(\theta)}}$
+ Partimos de la fundamental
$$\fu{f=\theta^{-2}ye^{-y^2/(2\theta^2)}}$$
+ Logaritmo
$$\log f=-2\log\theta+\log y-\frac{y^2}{2\theta^2}$$
+ Primera derivada
$$-\frac{2}{\theta}+\frac{y^2}{\theta^3}$$
+ Segunda derivada
$$\frac{2}{\theta^2}-\frac{3y^2}{\theta^4}$$
+ Información de Fisher: $J=-E[\text{segunda derivada}]$
$$J=-\frac2{\theta^2}+\frac{3\cdot2\theta^2}{\theta^4}=\frac{4}{\theta^2}$$
+ Queda (la raíz de J, sin constantes)
$$\boxed{\ap{f(\theta)\propto \theta^{-1}}}$$
Es **impropia** (su integral no converge); sirve porque la posterior sí es una densidad.
:::

### 18. Pregunta 18: defectos en tela sin información previa

> **Enunciado**
>
> El número de defectos por m² de tela es Poisson$(\theta)$. No se sabe nada de $\theta$, así que se usa Jeffreys. Muestra: 2, 1, 0, 0, 3, 2, 1.
>
> **a.** Posterior de $\theta$.
>
> **b.** Probabilidad posterior de que el promedio de defectos sea mayor de uno.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplos 11, 9)
 # Pregunta 2: Distribucion posterior

n <- 15
sum.y <- 9
alpha <- 1/2
beta <- 1/2

alpha.n <- sum.y + alpha
beta.n <- n - sum.y + beta
alpha.n
beta.n

 # Pregunta 3: Probabilidad predictiva posterior

dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)

 # Pregunta 1: Distribucion posterior

y <- c(1, 0, 2, 0, 0, 0, 1, 0, 0, 0)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(1, shape = alpha.n, rate = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))
```
:::

> **💡 Pistas**
>
> - La priori de Jeffreys de la Poisson está en la pregunta 16b.
> - No es una distribución propia, pero la posterior sí.
> - Multiplica y lee la Gamma.

**Solución**

**Variable:** $y$: defectos en un m². $n=7$, $\sum y_i=9$. **Parámetro:** $\theta>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}},\qquad y=0,1,2,\dots$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}\propto\theta^{\sum y_i}e^{-n\theta}$$
+ Identificamos $n=7$, $\sum y_i=9$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{9}e^{-7\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori de Jeffreys
? una priori sin información.
+ Partimos del resultado de la pregunta 16b
$$\ap{f(\theta)\propto\theta^{-1/2}}$$
:::

:::paso p Paso 4 (a). Dist. posterior
? $\po{f(\theta\mid\y)}$
+ Partimos de Bayes
$$\po{f(\theta\mid\y)}\propto\ve{L(\theta\mid\y)}\,\ap{f(\theta)}$$
+ Reemplazamos y juntamos
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{9}e^{-7\theta}}\cdot\ap{\theta^{-1/2}}=\theta^{8.5}e^{-7\theta}$$
+ Comparamos con $\theta^{a-1}e^{-b\theta}$. Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal G(9.5,\;7)}}$$
:::

:::paso p Paso 5 (b). Probabilidad posterior
? que la tasa sea mayor de 1.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta>1\mid\y)}$$
+ En R
```r
alpha <- 0.5; beta <- 0  # cambia: Jeffreys de Poisson (Gamma(1/2, 0))
n <- 7; suma.y <- 9
alpha.n <- alpha + suma.y
beta.n <- beta + n
1 - pgamma(1, shape = alpha.n, rate = beta.n)
#> [1] 0.7836913
```
+ Queda
$$\boxed{\po{\Pr(\theta>1\mid\y)}=0.7836913}$$
:::

### 19. Pregunta 19: media posterior en Poisson

> **Enunciado**
>
> Muestra de tamaño $n$ de $\mathcal P(\theta)$ con $\theta\sim\mathcal G(\alpha,\beta)$. Demostrar que la media posterior siempre está entre la media a priori y el estimador de máxima verosimilitud. Sugerencia: $E[\theta\mid y]=wE[\theta]+(1-w)\hat\theta$.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 9, capítulo 2)
y <- c(1, 0, 2, 0, 0, 0, 1, 0, 0, 0)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(1, shape = alpha.n, rate = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))
```
:::

> **💡 Pistas**
>
> - Halla tres cosas: el estimador clásico, la media a priori y la media posterior.
> - Un promedio ponderado siempre está entre los dos valores.
> - Multiplica y divide por lo que te falta para que aparezcan la media a priori y el estimador.

**Solución**

**Idea:** escribir la media posterior como $w\,E[\theta]+(1-w)\,\hat\theta$ con $0<w<1$: un promedio ponderado siempre queda entre los dos.

:::paso v Paso 1. Verosimilitud y estimador de máxima verosimilitud
? $\hat\theta$, lo que dicen los datos solos.
+ Partimos de la verosimilitud
$$\ve{L\propto\theta^{\sum y_i}e^{-n\theta}}$$
+ Se deriva el logaritmo y se iguala a cero. Queda
$$\ve{\hat\theta=\bar y}$$
:::

:::paso a Paso 2. Media a priori
? lo que se esperaba antes de los datos.
+ Partimos de la priori
$$\ap{E[\theta]=\frac\alpha\beta}$$
:::

:::paso p Paso 3. Media posterior
? la media después de los datos.
+ Partimos de la posterior conjugada
$$\po{\theta\mid\y\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}$$
+ Su media
$$\po{E[\theta\mid\y]=\frac{\alpha+\sum y_i}{\beta+n}}$$
:::

:::paso p Paso 4. Separar en dos pesos
? ver el promedio ponderado.
+ Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo
$$\frac{\alpha+\sum y_i}{\beta+n}=\underbrace{\frac{\beta}{\beta+n}}_{w}\ap{\frac\alpha\beta}+\underbrace{\frac{n}{\beta+n}}_{1-w}\ve{\bar y}$$
+ Los pesos son positivos y suman 1, así que la media posterior queda entre ambos
$$\boxed{\po{E[\theta\mid\y]}=w\,\ap{E[\theta]}+(1-w)\,\ve{\hat\theta},\quad 0<w<1}\;\;\blacksquare$$
:::

### 20. Pregunta 20: media posterior en exponencial

> **Enunciado**
>
> Muestra de tamaño $n$ de $\mathcal E(\theta)$ con $\theta\sim\mathcal G(\alpha,\beta)$.
>
> **a.** Demostrar que la media posterior está entre la media a priori y el estimador de máxima verosimilitud.
>
> **b.** Demostrar que con la priori de Jeffreys la media posterior es igual al estimador.

:::dist
Fundamental @ E @ y\mid\theta @ \theta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 10, capítulo 2)
y <- c(0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007)
n <- length(y)
alpha <- 45
beta <- 5

alpha.n <- alpha + n
beta.n <- beta + sum(y)
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(10, shape = alpha.n, rate = beta.n)
```
:::

> **💡 Pistas**
>
> - Halla tres cosas: el estimador clásico, la media a priori y la media posterior.
> - Un promedio ponderado siempre está entre los dos valores.
> - Multiplica y divide por lo que te falta para que aparezcan la media a priori y el estimador.

**Solución**

**Idea:** escribir la media posterior como $w\,E[\theta]+(1-w)\,\hat\theta$ con $0<w<1$: un promedio ponderado siempre queda entre los dos.

:::paso v Paso 1. Verosimilitud y estimador de máxima verosimilitud
? $\hat\theta$, lo que dicen los datos solos.
+ Partimos de la verosimilitud
$$\ve{L=\theta^ne^{-\theta\sum y_i}}$$
+ Se deriva el logaritmo y se iguala a cero. Queda
$$\ve{\hat\theta=\frac{n}{\sum y_i}}$$
:::

:::paso a Paso 2. Media a priori
? lo que se esperaba antes de los datos.
+ Partimos de la priori
$$\ap{E[\theta]=\frac\alpha\beta}$$
:::

:::paso p Paso 3. Media posterior
? la media después de los datos.
+ Partimos de la posterior conjugada
$$\po{\theta\mid\y\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}$$
+ Su media
$$\po{E[\theta\mid\y]=\frac{\alpha+n}{\beta+\sum y_i}}$$
:::

:::paso p Paso 4. Separar en dos pesos
? ver el promedio ponderado.
+ Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo
$$\frac{\alpha+n}{\beta+\sum y_i}=\underbrace{\frac{\beta}{\beta+\sum y_i}}_{w}\ap{\frac\alpha\beta}+\underbrace{\frac{\sum y_i}{\beta+\sum y_i}}_{1-w}\ve{\frac{n}{\sum y_i}}$$
+ Los pesos son positivos y suman 1, así que la media posterior queda entre ambos
$$\boxed{\po{E[\theta\mid\y]}=w\,\ap{E[\theta]}+(1-w)\,\ve{\hat\theta},\quad 0<w<1}\;\;\blacksquare$$
:::

:::paso p Paso 5 (b). Con la priori de Jeffreys
? comparar la media posterior con el estimador.
+ Partimos de la priori (16e)
$$\ap{f(\theta)\propto\theta^{-1}}$$
+ Multiplicamos por la verosimilitud
$$\po{f(\theta\mid\y)}\propto\theta^{n-1}e^{-\theta\sum y_i}\;\Rightarrow\;\po{\theta\mid\y\sim\mathcal G(n,\textstyle\sum y_i)}$$
+ Queda
$$\boxed{\po{E[\theta\mid\y]=\frac{n}{\sum y_i}}=\ve{\hat\theta}}\;\;\blacksquare$$
:::

### 21. Pregunta 21: media posterior en Bernoulli

> **Enunciado**
>
> Se tienen $n$ ensayos de Bernoulli con parámetro $\theta\sim$ beta$(\alpha,\beta)$. Demostrar que la media posterior está entre la media a priori y la proporción de éxitos.

:::dist
Fundamental @ B @ y\mid\theta @ \theta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 6, capítulo 2)
alpha <- 3
beta <- 7
n <- 15
suma.y <- 9
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
alpha.n
beta.n

library(LearnBayes)
triplot(prior = c(alpha, beta), data = c(n, n - suma.y), where = "topleft")

 # Pregunta 2: Probabilidad posterior

1 - pbeta(0.6, shape1 = alpha.n, shape2 = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

library(extraDistr)
dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)
```
:::

> **💡 Pistas**
>
> - Halla tres cosas: el estimador clásico, la media a priori y la media posterior.
> - Un promedio ponderado siempre está entre los dos valores.
> - Multiplica y divide por lo que te falta para que aparezcan la media a priori y el estimador.

**Solución**

**Idea:** escribir la media posterior como $w\,E[\theta]+(1-w)\,\hat\theta$ con $0<w<1$: un promedio ponderado siempre queda entre los dos.

:::paso v Paso 1. Verosimilitud y estimador de máxima verosimilitud
? $\hat\theta$, lo que dicen los datos solos.
+ Partimos de la verosimilitud
$$\ve{L=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}$$
+ Se deriva el logaritmo y se iguala a cero. Queda
$$\ve{\hat\theta=\bar y}$$
:::

:::paso a Paso 2. Media a priori
? lo que se esperaba antes de los datos.
+ Partimos de la priori
$$\ap{E[\theta]=\frac{\alpha}{\alpha+\beta}}$$
:::

:::paso p Paso 3. Media posterior
? la media después de los datos.
+ Partimos de la posterior conjugada
$$\po{\theta\mid\y\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}$$
+ Su media
$$\po{E[\theta\mid\y]=\frac{\alpha+\sum y_i}{\alpha+\beta+n}}$$
:::

:::paso p Paso 4. Separar en dos pesos
? ver el promedio ponderado.
+ Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo
$$\frac{\alpha+\sum y_i}{\alpha+\beta+n}=\underbrace{\frac{\alpha+\beta}{\alpha+\beta+n}}_{w}\ap{\frac{\alpha}{\alpha+\beta}}+\underbrace{\frac{n}{\alpha+\beta+n}}_{1-w}\ve{\bar y}$$
+ Los pesos son positivos y suman 1, así que la media posterior queda entre ambos
$$\boxed{\po{E[\theta\mid\y]}=w\,\ap{E[\theta]}+(1-w)\,\ve{\hat\theta},\quad 0<w<1}\;\;\blacksquare$$
:::

### 22. Pregunta 22: media posterior en la normal

> **Enunciado**
>
> Muestra de tamaño $n$ de $\mathcal N(\theta,\sigma^2)$ con varianza conocida. Demostrar que la media posterior está entre la media a priori y el estimador de máxima verosimilitud.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
Posterior @ N @ \theta\mid\underline{y} @ \mu_n @ \tau_n^2
```r
 # código del profesor (Ejemplo 7, capítulo 2)
y <- c(3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9)
sigma2 <- 25
n <- length(y)
mu.0 <- 0
tau2.0 <- 100

mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n

 # Pregunta 2: Probabilidad posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n))

 # Pregunta 3: Probabilidad predictiva posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))
```
:::

> **💡 Pistas**
>
> - Halla tres cosas: el estimador clásico, la media a priori y la media posterior.
> - Un promedio ponderado siempre está entre los dos valores.
> - Multiplica y divide por lo que te falta para que aparezcan la media a priori y el estimador.

**Solución**

**Idea:** escribir la media posterior como $w\,E[\theta]+(1-w)\,\hat\theta$ con $0<w<1$: un promedio ponderado siempre queda entre los dos.

:::paso v Paso 1. Verosimilitud y estimador de máxima verosimilitud
? $\hat\theta$, lo que dicen los datos solos.
+ Partimos de la verosimilitud
$$\ve{L\propto\exp\{-n(\theta-\bar y)^2/(2\sigma^2)\}}$$
+ Se deriva el logaritmo y se iguala a cero. Queda
$$\ve{\hat\theta=\bar y}$$
:::

:::paso a Paso 2. Media a priori
? lo que se esperaba antes de los datos.
+ Partimos de la priori
$$\ap{E[\theta]=\mu_0}$$
:::

:::paso p Paso 3. Media posterior
? la media después de los datos.
+ Partimos de la posterior conjugada
$$\po{\theta\mid\y\sim\mathcal N(\mu_n,\tau_n^2)}$$
+ Su media
$$\po{E[\theta\mid\y]=\frac{\mu_0/\tau_0^2+n\bar y/\sigma^2}{1/\tau_0^2+n/\sigma^2}}$$
:::

:::paso p Paso 4. Separar en dos pesos
? ver el promedio ponderado.
+ Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo
$$\mu_n=\underbrace{\frac{1/\tau_0^2}{1/\tau_0^2+n/\sigma^2}}_{w}\ap{\mu_0}+\underbrace{\frac{n/\sigma^2}{1/\tau_0^2+n/\sigma^2}}_{1-w}\ve{\bar y}$$
+ Los pesos son positivos y suman 1, así que la media posterior queda entre ambos
$$\boxed{\po{E[\theta\mid\y]}=w\,\ap{E[\theta]}+(1-w)\,\ve{\hat\theta},\quad 0<w<1}\;\;\blacksquare$$
:::

### 23. Pregunta 23: dato censurado y no censurado

> **Enunciado**
>
> **a.** $y\mid\theta$ es exponencial con tasa $\theta$ y $\theta\sim\mathcal G(\alpha,\beta)$. Se observa que $y\ge100$, sin el valor exacto. Hallar la posterior, su media y varianza.
>
> **b.** ¿Y si se observa $y=100$?

:::dist
Fundamental @ E @ y\mid\theta @ \theta
A priori+E @ G @ \theta @ \alpha @ \beta
```r
 # código del profesor (Ejemplo 10, capítulo 2)
y <- c(0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007)
n <- length(y)
alpha <- 45
beta <- 5

alpha.n <- alpha + n
beta.n <- beta + sum(y)
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(10, shape = alpha.n, rate = beta.n)
```
:::

> **💡 Pistas**
>
> - Si no conoces el valor, la verosimilitud es la probabilidad del suceso.
> - Pr(y ≥ 100) es la cola de la exponencial.
> - En b la verosimilitud es la densidad: trae un θ más.

**Solución**

**Variable:** $y$: tiempo de espera, $y>0$. **Parámetro:** $\theta>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0$$
:::

:::paso v Paso 2 (a). Verosimilitud censurada
? lo que informa saber que y ≥ 100.
+ Partimos de la probabilidad del suceso, no de la densidad
$$\ve{L(\theta)}=\Pr(y\ge100\mid\theta)=\int_{100}^\infty\fu{\theta e^{-\theta y}}\,dy$$
+ Queda
$$\boxed{\ve{L(\theta)=e^{-100\theta}}}$$
:::

:::paso p Paso 3 (a). Posterior
? actualizar con y ≥ 100.
+ Partimos de Bayes
$$\po{f(\theta\mid y\ge100)}\propto\ve{e^{-100\theta}}\cdot\ap{\theta^{\alpha-1}e^{-\beta\theta}}$$
+ Juntamos. Queda
$$\boxed{\po{\theta\mid y\ge100\sim\mathcal G(\alpha,\;\beta+100)}}$$
+ Media y varianza de la Gamma
$$\po{E=\frac{\alpha}{\beta+100},\qquad Var=\frac{\alpha}{(\beta+100)^2}}$$
:::

:::paso p Paso 4 (b). Posterior con el dato exacto
? actualizar con y = 100.
+ La verosimilitud ahora es la densidad
$$\ve{L(\theta)=\theta e^{-100\theta}}$$
+ Multiplicamos por la priori. Queda
$$\boxed{\po{\theta\mid y=100\sim\mathcal G(\alpha+1,\;\beta+100)}}$$
+ Media y varianza
$$\po{E=\frac{\alpha+1}{\beta+100},\qquad Var=\frac{\alpha+1}{(\beta+100)^2}}$$
:::

### 24. Pregunta 24: priori de Haldane

> **Enunciado**
>
> Demostrar que si $y\mid\theta\sim\mathcal B(\theta)$, con la priori de Haldane $f(\theta)\propto\dfrac{1}{\theta(1-\theta)}$ la media posterior es igual al estimador de máxima verosimilitud.

:::dist
Fundamental @ B @ y\mid\theta @ \theta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 11, capítulo 2)
n <- 15
sum.y <- 9
alpha <- 1/2
beta <- 1/2

alpha.n <- sum.y + alpha
beta.n <- n - sum.y + beta
alpha.n
beta.n

triplot(prior = c(alpha, beta), data = c(n, n - sum.y))

 # Pregunta 3: Probabilidad predictiva posterior

dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)
```
:::

> **💡 Pistas**
>
> - Haldane es como una Beta(0,0), impropia.
> - Multiplica y reconoce la Beta.
> - Compara su media con la proporción muestral.

**Solución**

**Variable:** $y\in\{0,1\}$, $\sum y_i=k$. **Parámetro:** $\theta$

:::paso a Paso 1. Dist. a priori
? escribirla como potencias.
+ Partimos de
$$\ap{f(\theta)\propto\theta^{-1}(1-\theta)^{-1}}$$
:::

:::paso v Paso 2. Verosimilitud
? la información de los datos.
+ Partimos del producto
$$\ve{L(\theta\mid\y)=\theta^{k}(1-\theta)^{n-k}}$$
+ Su máximo está en
$$\ve{\hat\theta=k/n}$$
:::

:::paso p Paso 3. Posterior y su media
? $\po{E[\theta\mid\y]}$
+ Multiplicamos y juntamos
$$\po{f(\theta\mid\y)}\propto\theta^{k-1}(1-\theta)^{n-k-1}\;\Rightarrow\;\po{\theta\mid\y\sim\mathcal{BE}(k,\;n-k)}$$
+ La media de la Beta
$$\po{E[\theta\mid\y]}=\frac{k}{\cancel{k}+n-\cancel{k}}$$
+ Queda (válido si 0 < k < n, para que la posterior sea propia)
$$\boxed{\po{E[\theta\mid\y]=\frac kn}=\ve{\hat\theta}}\;\;\blacksquare$$
:::

### 25. Pregunta 25: priori plana solo en valores positivos

> **Enunciado**
>
> La priori es $f(\theta)=1$ si $\theta\ge0$ y $0$ si $\theta<0$. Una muestra de $n=25$ de $\mathcal N(\theta,1)$ da $\bar y=0.33$. Hallar la posterior.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ 1
```r
 # código del profesor (Ejemplo 7)
 # Pregunta 1: Distribucion posterior

y <- c(3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9)
sigma2 <- 25
n <- length(y)
mu.0 <- 0
tau2.0 <- 100

mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n

 # Pregunta 2: Probabilidad posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n))

 # Pregunta 3: Probabilidad predictiva posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))
```
:::

> **💡 Pistas**
>
> - La posterior es la de siempre, pero solo para θ ≥ 0.
> - El núcleo es una normal centrada en ȳ.
> - La constante sale de exigir que el área sobre θ ≥ 0 sea 1.

**Solución**

**Variable:** $y\in\mathbb R$, $n=25$, $\bar y=0.33$. **Parámetro:** $\theta\ge0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de la normal con $\sigma^2=1$
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi}}e^{-(y-\theta)^2/2}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}\propto\exp\left\{-\tfrac{25}{2}(\theta-0.33)^2\right\}$$
+ Identificamos $n=25$, $\bar y=0.33$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto e^{-\frac{25}{2}(\theta-0.33)^2}}}$$
:::

:::paso a Paso 3. Dist. a priori
? descartar los valores negativos.
+ Partimos de
$$\ap{f(\theta)=I(\theta\ge0)}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$
+ Multiplicamos
$$\po{f(\theta\mid\y)}=c\;\ve{e^{-\frac{25}{2}(\theta-0.33)^2}}\;\ap{I(\theta\ge0)}$$
+ La constante hace que integre 1
$$c^{-1}=\int_0^\infty e^{-\frac{25}{2}(\theta-0.33)^2}d\theta=\sqrt{2\pi/25}\;\Pr\big(\mathcal N(0.33,\tfrac1{25})\ge0\big)$$
+ En R
```r
ybar <- 0.33; n <- 25; sigma2 <- 1
mu.n <- ybar  # cambia: priori plana, no hay mu.0 ni tau2.0
tau2.n <- sigma2/n
1 / (sqrt(2*pi*tau2.n) * pnorm(0, mean = mu.n, sd = sqrt(tau2.n), lower.tail = FALSE))  # constante por truncar en 0
#> [1] 2.098529
```
+ Queda una normal truncada
$$\boxed{\po{f(\theta\mid\y)=2.098529\,e^{-\frac{25}{2}(\theta-0.33)^2},\quad\theta\ge0}}$$
:::

### 26. Pregunta 26: accidentes de tránsito (mixtura)

> **Enunciado**
>
> Los accidentes semanales son Poisson$(\theta)$. A priori: mixtura de gamma(8, 2) y gamma(9, 3), la segunda con la mitad del peso de la primera.
>
> **a.** Posterior, si en 20 semanas hubo 8 accidentes.
>
> **b.** Probabilidad de que el promedio sea menor de 0.6.
>
> **c.** Probabilidad de menos de 2 accidentes en una nueva semana.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
Cada componente a priori @ G @ \theta @ \alpha_i @ \beta_i
Cada predictiva @ BN @ \tilde y\mid\underline{y} @ \alpha_i+\sum y @ \beta_i+n
```r
 # código del profesor (Ejemplos 12, 9)
 # Pregunta 1: Distribucion posterior

priori.1 <- c(6, 14)
priori.2 <- c(7, 3)
beta.priori <- rbind(priori.1, priori.2)
beta.priori

beta.post <- binomial.beta.mix(probs = c(1, 3), betapar = beta.priori,
                               data = c(4, 6))
beta.post$probs
beta.post$betapar

 # Pregunta 2: Probabilidad posterior

p1 <- pbeta(0.7, shape1 = 10, shape2 = 20) - pbeta(0.3, shape1 = 10, shape2 = 20)
p2 <- pbeta(0.7, shape1 = 11, shape2 = 9) - pbeta(0.3, shape1 = 11, shape2 = 9)
p <- c(p1, p2)
p

beta.post$probs%*%p

 # Pregunta 1: Distribucion posterior

y <- c(1, 0, 2, 0, 0, 0, 1, 0, 0, 0)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(1, shape = alpha.n, rate = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))
```
:::

> **💡 Pistas**
>
> - Cada componente se actualiza por separado, como si fuera la única priori.
> - Los pesos nuevos dependen de qué tan bien explica cada componente los datos.
> - La predictiva es la misma mezcla, con los pesos nuevos.

**Solución**

**Variable:** $y$: accidentes por semana. **Parámetro:** $\theta>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}},\qquad y=0,1,2,\dots$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}\propto\theta^{\sum y_i}e^{-n\theta}$$
+ Identificamos $n=20$, $\sum y_i=8$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{8}e^{-20\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori: la mixtura
? la información previa, con más de un pico.
+ Partimos de la definición
$$\ap{f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1$$
+ Reemplazamos pesos y componentes
$$\ap{f(\theta)=0.6667\;G(8,2) + 0.3333\;G(9,3)}$$
:::

:::paso p Paso 4. Dist. posterior
? los componentes actualizados y sus **nuevos pesos**.
+ Partimos de
$$\po{f(\theta\mid\y)=\sum_i w_i^*f_i(\theta\mid\y)},\qquad w_i^*=\frac{w_iL_i}{\sum_j w_jL_j}$$
+ Cada componente se actualiza con la regla conjugada
$$\mathcal G(\alpha_i,\beta_i)\;\to\;\mathcal G(\alpha_i+\textstyle\sum y_i,\;\beta_i+n)$$
+ De dónde sale cada componente: priori $i$ × verosimilitud, con $s=\sum y_i$ en $t$ periodos
$$\po{f_i(\theta\mid\y)}\propto\ap{\theta^{\alpha_i-1}e^{-\beta_i\theta}}\;\ve{\theta^{s}e^{-t\theta}}=\theta^{\alpha_i+s-1}e^{-(\beta_i+t)\theta}$$
+ De dónde sale $L_i$: la integral de ese producto, con las constantes (núcleo Gamma)
$$L_i=\int_0^\infty\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta\;\propto\;\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\cdot\frac{\Gamma(\alpha_i+s)}{(\beta_i+t)^{\alpha_i+s}}$$
+ Los pesos salen de esa fórmula con R básico (su código solo trae la función para Binomial–Beta)
```r
alfa <- c(8, 9); beta <- c(2, 3)   # cambia: parámetros de cada componente
w <- c(2, 1)/3                                  # cambia: pesos a priori
s <- 8; t <- 20                        # cambia: total de sucesos y de periodos
L <- exp(alfa*log(beta) - lgamma(alfa) + lgamma(alfa + s) - (alfa + s)*log(beta + t))
gamma.post <- list(probs = w*L/sum(w*L), gammapar = cbind(alfa + s, beta + t))
gamma.post$probs
gamma.post$gammapar
#> [1] 0.3785727 0.6214273
#>      [,1] [,2]
#> [1,]   16   22
#> [2,]   17   23
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=0.3786\;G(16,22) + 0.6214\;G(17,23)}}$$
:::

:::paso p Paso 5 (b). Probabilidad posterior
? que el promedio sea menor de 0.6.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta<0.6\mid\y)}$$
+ Se pondera la probabilidad de cada componente
```r
al <- gamma.post$gammapar[,1]; be <- gamma.post$gammapar[,2]
p <- pgamma(0.6, shape = al, rate = be)
gamma.post$probs %*% p
#>          [,1]
#> [1,] 0.2373705
```
+ Queda
$$\boxed{\po{\Pr(\theta<0.6\mid\y)}=0.2373705}$$
:::

:::paso r Paso 6. Predictiva posterior
? los accidentes de **una** nueva semana.
+ Partimos de la predictiva de una mixtura: la mezcla de las predictivas
$$\pr{f(\tilde y\mid\y)=\sum_i w_i^*\,f_i(\tilde y\mid\y)}$$
+ Cada componente es una integral Poisson × Gamma$(a,b)$
$$f_i(\tilde y\mid\y)=\int_0^\infty\fu{\frac{\theta^{\tilde y}e^{-\theta}}{\tilde y!}}\;\po{\frac{b^a}{\Gamma(a)}\theta^{a-1}e^{-b\theta}}\,d\theta$$
+ Se juntan las bases y el núcleo Gamma da
$$=\frac{\Gamma(a+\tilde y)}{\Gamma(a)\,\tilde y!}\left(\frac{b}{b+1}\right)^{a}\left(\frac{1}{b+1}\right)^{\tilde y}$$
+ Cada una es entonces una binomial negativa. Queda
$$\pr{\tilde y\mid\y\sim 0.3786\;\mathcal{BN}(16,22) + 0.6214\;\mathcal{BN}(17,23)}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y<2\mid\y)}$$
+ Se calcula en cada componente y se pondera
```r
p <- pnbinom(1, size = al, prob = be/(1 + be))
gamma.post$probs %*% p
#>          [,1]
#> [1,] 0.8301389
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y<2\mid\y)}=0.8301389}$$
:::

### 27. Pregunta 27: inspección técnica (mixtura)

> **Enunciado**
>
> Los vehículos atendidos por día son Poisson$(\theta)$. A priori: mixtura de gamma(27,3) y gamma(16,2), con pesos proporcionales a 2 y 8. En 8 días (los días 4 y 5 solo se sabe que sumaron 15): 4, 1, 5, 15, 5, 5, 5.
>
> **a.** Posterior.
>
> **b.** Probabilidad de que el promedio diario esté entre 3 y 6.
>
> **c.** Probabilidad de atender más de 23 vehículos en una nueva muestra de cinco.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
Cada componente a priori @ G @ \theta @ \alpha_i @ \beta_i
Cada predictiva @ BN @ \tilde y\mid\underline{y} @ \alpha_i+\sum y @ \beta_i+n
```r
 # código del profesor (Ejemplos 12, 9)
 # Pregunta 1: Distribucion posterior

priori.1 <- c(6, 14)
priori.2 <- c(7, 3)
beta.priori <- rbind(priori.1, priori.2)
beta.priori

beta.post <- binomial.beta.mix(probs = c(1, 3), betapar = beta.priori,
                               data = c(4, 6))
beta.post$probs
beta.post$betapar

 # Pregunta 2: Probabilidad posterior

p1 <- pbeta(0.7, shape1 = 10, shape2 = 20) - pbeta(0.3, shape1 = 10, shape2 = 20)
p2 <- pbeta(0.7, shape1 = 11, shape2 = 9) - pbeta(0.3, shape1 = 11, shape2 = 9)
p <- c(p1, p2)
p

beta.post$probs%*%p

 # Pregunta 1: Distribucion posterior

y <- c(1, 0, 2, 0, 0, 0, 1, 0, 0, 0)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(1, shape = alpha.n, rate = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))
```
:::

> **💡 Pistas**
>
> - Cada componente se actualiza por separado, como si fuera la única priori.
> - Los pesos nuevos dependen de qué tan bien explica cada componente los datos.
> - La predictiva es la misma mezcla, con los pesos nuevos.
> - Para la verosimilitud basta el total de vehículos y el número de días.

**Solución**

**Variable:** $y$: vehículos por día. $n=8$, $\sum y_i=40$. **Parámetro:** $\theta>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}},\qquad y=0,1,2,\dots$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}\propto\theta^{\sum y_i}e^{-n\theta}$$
+ Identificamos $n=8$, $\sum y_i=40$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{40}e^{-8\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori: la mixtura
? la información previa, con más de un pico.
+ Partimos de la definición
$$\ap{f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1$$
+ Reemplazamos pesos y componentes
$$\ap{f(\theta)=0.2000\;G(27,3) + 0.8000\;G(16,2)}$$
:::

:::paso p Paso 4. Dist. posterior
? los componentes actualizados y sus **nuevos pesos**.
+ Partimos de
$$\po{f(\theta\mid\y)=\sum_i w_i^*f_i(\theta\mid\y)},\qquad w_i^*=\frac{w_iL_i}{\sum_j w_jL_j}$$
+ Cada componente se actualiza con la regla conjugada
$$\mathcal G(\alpha_i,\beta_i)\;\to\;\mathcal G(\alpha_i+\textstyle\sum y_i,\;\beta_i+n)$$
+ De dónde sale cada componente: priori $i$ × verosimilitud, con $s=\sum y_i$ en $t$ periodos
$$\po{f_i(\theta\mid\y)}\propto\ap{\theta^{\alpha_i-1}e^{-\beta_i\theta}}\;\ve{\theta^{s}e^{-t\theta}}=\theta^{\alpha_i+s-1}e^{-(\beta_i+t)\theta}$$
+ De dónde sale $L_i$: la integral de ese producto, con las constantes (núcleo Gamma)
$$L_i=\int_0^\infty\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta\;\propto\;\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\cdot\frac{\Gamma(\alpha_i+s)}{(\beta_i+t)^{\alpha_i+s}}$$
+ Los pesos salen de esa fórmula con R básico (su código solo trae la función para Binomial–Beta)
```r
alfa <- c(27, 16); beta <- c(3, 2)   # cambia: parámetros de cada componente
w <- c(2, 8)/10                                  # cambia: pesos a priori
s <- 40; t <- 8                        # cambia: total de sucesos y de periodos
L <- exp(alfa*log(beta) - lgamma(alfa) + lgamma(alfa + s) - (alfa + s)*log(beta + t))
gamma.post <- list(probs = w*L/sum(w*L), gammapar = cbind(alfa + s, beta + t))
gamma.post$probs
gamma.post$gammapar
#> [1] 0.06380634 0.93619366
#>      [,1] [,2]
#> [1,]   67   11
#> [2,]   56   10
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=0.0638\;G(67,11) + 0.9362\;G(56,10)}}$$
:::

:::paso p Paso 5 (b). Probabilidad posterior
? que el promedio esté entre 3 y 6.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(3<\theta<6\mid\y)}$$
+ Se pondera cada componente
```r
al <- gamma.post$gammapar[,1]; be <- gamma.post$gammapar[,2]
p <- pgamma(6, shape = al, rate = be) - pgamma(3, shape = al, rate = be)
gamma.post$probs %*% p
#>          [,1]
#> [1,] 0.6987234
```
+ Queda
$$\boxed{\po{\Pr(3<\theta<6\mid\y)}=0.6987234}$$
:::

:::paso r Paso 6. Predictiva posterior
? el total de 5 períodos nuevos (la hoja dice «semanas»; los datos son por día).
+ Partimos de la predictiva de una mixtura: la mezcla de las predictivas
$$\pr{f(\tilde y\mid\y)=\sum_i w_i^*\,f_i(\tilde y\mid\y)}$$
+ Cada componente es una integral Poisson × Gamma$(a,b)$ con $m=5$
$$f_i(\tilde y\mid\y)=\int_0^\infty\fu{\frac{(m\theta)^{\tilde y}e^{-m\theta}}{\tilde y!}}\;\po{\frac{b^a}{\Gamma(a)}\theta^{a-1}e^{-b\theta}}\,d\theta$$
+ Se juntan las bases y el núcleo Gamma da
$$=\frac{\Gamma(a+\tilde y)}{\Gamma(a)\,\tilde y!}\left(\frac{b}{b+m}\right)^{a}\left(\frac{m}{b+m}\right)^{\tilde y}$$
+ Cada una es entonces una binomial negativa. Queda
$$\pr{\tilde y\mid\y\sim 0.0638\;\mathcal{BN}(67,11/5) + 0.9362\;\mathcal{BN}(56,10/5)}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y>23\mid\y)}$$
+ Se calcula en cada componente y se pondera
```r
p <- pnbinom(23, size = al, prob = (be/5)/(1 + be/5), lower.tail = FALSE)  # cambia: total de 5 días
gamma.post$probs %*% p
#>          [,1]
#> [1,] 0.754865
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>23\mid\y)}=0.754865}$$
:::

### 28. Pregunta 28: huevos de mariposa (mixtura de tres)

> **Enunciado**
>
> Los huevos por semana son Poisson$(\theta)$, con priori $f(\theta)=w_1\mathcal G(4,\beta_1)+w_2\mathcal G(\alpha_2,2)+w_3\mathcal G(5,\beta_3)$, pesos proporcionales a 2, 5 y 3, y medias 2, 3 y 5.
>
> **a.** Posterior si en 8 semanas hubo 3 huevos en total.
>
> **b.** Probabilidad de que la cantidad media semanal sea menor que uno.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
Cada componente a priori @ G @ \theta @ \alpha_i @ \beta_i
Cada predictiva @ BN @ \tilde y\mid\underline{y} @ \alpha_i+\sum y @ \beta_i+n
```r
 # código del profesor (Ejemplos 12, 9)
 # Pregunta 1: Distribucion posterior

priori.1 <- c(6, 14)
priori.2 <- c(7, 3)
beta.priori <- rbind(priori.1, priori.2)
beta.priori

beta.post <- binomial.beta.mix(probs = c(1, 3), betapar = beta.priori,
                               data = c(4, 6))
beta.post$probs
beta.post$betapar

 # Pregunta 2: Probabilidad posterior

p1 <- pbeta(0.7, shape1 = 10, shape2 = 20) - pbeta(0.3, shape1 = 10, shape2 = 20)
p2 <- pbeta(0.7, shape1 = 11, shape2 = 9) - pbeta(0.3, shape1 = 11, shape2 = 9)
p <- c(p1, p2)
p

beta.post$probs%*%p

 # Pregunta 1: Distribucion posterior

y <- c(1, 0, 2, 0, 0, 0, 1, 0, 0, 0)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(1, shape = alpha.n, rate = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))
```
:::

> **💡 Pistas**
>
> - Con las medias completas los parámetros que faltan.
> - Cada componente se actualiza por separado, como si fuera la única priori.
> - Los pesos nuevos dependen de qué tan bien explica cada componente los datos.
> - La predictiva es la misma mezcla, con los pesos nuevos.

**Solución**

**Variable:** $y$: huevos por semana. $n=8$, $\sum y_i=3$. **Parámetro:** $\theta>0$

:::paso a Paso 0. Completar los parámetros
? los que no da el enunciado.
+ Partimos de la media de la Gamma, $E=\alpha/\beta$
$$\frac4{\beta_1}=2,\quad\frac{\alpha_2}{2}=3,\quad\frac5{\beta_3}=5$$
+ Queda
$$\ap{\beta_1=2,\qquad\alpha_2=6,\qquad\beta_3=1}$$
:::

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}},\qquad y=0,1,2,\dots$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}\propto\theta^{\sum y_i}e^{-n\theta}$$
+ Identificamos $n=8$, $\sum y_i=3$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{3}e^{-8\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori: la mixtura
? la información previa, con más de un pico.
+ Partimos de la definición
$$\ap{f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1$$
+ Reemplazamos pesos y componentes
$$\ap{f(\theta)=0.2000\;G(4,2) + 0.5000\;G(6,2) + 0.3000\;G(5,1)}$$
:::

:::paso p Paso 4. Dist. posterior
? los componentes actualizados y sus **nuevos pesos**.
+ Partimos de
$$\po{f(\theta\mid\y)=\sum_i w_i^*f_i(\theta\mid\y)},\qquad w_i^*=\frac{w_iL_i}{\sum_j w_jL_j}$$
+ Cada componente se actualiza con la regla conjugada
$$\mathcal G(\alpha_i,\beta_i)\;\to\;\mathcal G(\alpha_i+\textstyle\sum y_i,\;\beta_i+n)$$
+ De dónde sale cada componente: priori $i$ × verosimilitud, con $s=\sum y_i$ en $t$ periodos
$$\po{f_i(\theta\mid\y)}\propto\ap{\theta^{\alpha_i-1}e^{-\beta_i\theta}}\;\ve{\theta^{s}e^{-t\theta}}=\theta^{\alpha_i+s-1}e^{-(\beta_i+t)\theta}$$
+ De dónde sale $L_i$: la integral de ese producto, con las constantes (núcleo Gamma)
$$L_i=\int_0^\infty\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta\;\propto\;\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\cdot\frac{\Gamma(\alpha_i+s)}{(\beta_i+t)^{\alpha_i+s}}$$
+ Los pesos salen de esa fórmula con R básico (su código solo trae la función para Binomial–Beta)
```r
alfa <- c(4, 6, 5); beta <- c(2, 2, 1)   # cambia: parámetros de cada componente
w <- c(2, 5, 3)/10                                  # cambia: pesos a priori
s <- 3; t <- 8                        # cambia: total de sucesos y de periodos
L <- exp(alfa*log(beta) - lgamma(alfa) + lgamma(alfa + s) - (alfa + s)*log(beta + t))
gamma.post <- list(probs = w*L/sum(w*L), gammapar = cbind(alfa + s, beta + t))
gamma.post$probs
gamma.post$gammapar
#> [1] 0.75866049 0.21242494 0.02891457
#>      [,1] [,2]
#> [1,]    7   10
#> [2,]    9   10
#> [3,]    8    9
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=0.7587\;G(7,10) + 0.2124\;G(9,10) + 0.0289\;G(8,9)}}$$
:::

:::paso p Paso 5 (b). Probabilidad posterior
? que la media de puesta sea menor que 1.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta<1\mid\y)}$$
+ Se pondera cada componente
```r
al <- gamma.post$gammapar[,1]; be <- gamma.post$gammapar[,2]
p <- pgamma(1, shape = al, rate = be)
gamma.post$probs %*% p
#>          [,1]
#> [1,] 0.8212023
```
+ Queda
$$\boxed{\po{\Pr(\theta<1\mid\y)}=0.8212023}$$
:::

### 29. Pregunta 29: errores de transmisión (mixtura de tres)

> **Enunciado**
>
> Los errores por bloque de bits son Poisson. En 25 bloques: 1 error en 4 bloques, 2 en 8, 6 en 6, 8 en 4 y 10 en 3. A priori: mixtura de gamma(4,2), gamma(12,2) y gamma(9,1), con pesos proporcionales a sus medias.
>
> **a.** Posterior.
>
> **b.** Probabilidad de que el promedio de errores por bloque sea mayor de 5.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
Cada componente a priori @ G @ \theta @ \alpha_i @ \beta_i
Cada predictiva @ BN @ \tilde y\mid\underline{y} @ \alpha_i+\sum y @ \beta_i+n
```r
 # código del profesor (Ejemplos 12, 9)
 # Pregunta 1: Distribucion posterior

priori.1 <- c(6, 14)
priori.2 <- c(7, 3)
beta.priori <- rbind(priori.1, priori.2)
beta.priori

beta.post <- binomial.beta.mix(probs = c(1, 3), betapar = beta.priori,
                               data = c(4, 6))
beta.post$probs
beta.post$betapar

 # Pregunta 2: Probabilidad posterior

p1 <- pbeta(0.7, shape1 = 10, shape2 = 20) - pbeta(0.3, shape1 = 10, shape2 = 20)
p2 <- pbeta(0.7, shape1 = 11, shape2 = 9) - pbeta(0.3, shape1 = 11, shape2 = 9)
p <- c(p1, p2)
p

beta.post$probs%*%p

 # Pregunta 1: Distribucion posterior

y <- c(1, 0, 2, 0, 0, 0, 1, 0, 0, 0)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(1, shape = alpha.n, rate = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))
```
:::

> **💡 Pistas**
>
> - El número de bloques son las repeticiones: n = 25.
> - Cada componente se actualiza por separado, como si fuera la única priori.
> - Los pesos nuevos dependen de qué tan bien explica cada componente los datos.
> - La predictiva es la misma mezcla, con los pesos nuevos.

**Solución**

**Variable:** $y$: errores en un bloque. **Parámetro:** $\theta>0$

:::paso a Paso 0. Pesos y datos
? lo que hay que calcular antes.
+ Los pesos son proporcionales a la media $\alpha/\beta$ de cada componente
$$\ap{\frac42=2,\quad\frac{12}2=6,\quad\frac91=9}$$
+ Total de errores y de bloques
$$\ve{\sum y=1(4)+2(8)+6(6)+8(4)+10(3)=118,\qquad n=4+8+6+4+3=25}$$
:::

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}},\qquad y=0,1,2,\dots$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}\propto\theta^{\sum y_i}e^{-n\theta}$$
+ Identificamos $n=25$, $\sum y_i=118$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{118}e^{-25\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori: la mixtura
? la información previa, con más de un pico.
+ Partimos de la definición
$$\ap{f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1$$
+ Reemplazamos pesos y componentes
$$\ap{f(\theta)=0.1176\;G(4,2) + 0.3529\;G(12,2) + 0.5294\;G(9,1)}$$
:::

:::paso p Paso 4. Dist. posterior
? los componentes actualizados y sus **nuevos pesos**.
+ Partimos de
$$\po{f(\theta\mid\y)=\sum_i w_i^*f_i(\theta\mid\y)},\qquad w_i^*=\frac{w_iL_i}{\sum_j w_jL_j}$$
+ Cada componente se actualiza con la regla conjugada
$$\mathcal G(\alpha_i,\beta_i)\;\to\;\mathcal G(\alpha_i+\textstyle\sum y_i,\;\beta_i+n)$$
+ De dónde sale cada componente: priori $i$ × verosimilitud, con $s=\sum y_i$ en $t$ periodos
$$\po{f_i(\theta\mid\y)}\propto\ap{\theta^{\alpha_i-1}e^{-\beta_i\theta}}\;\ve{\theta^{s}e^{-t\theta}}=\theta^{\alpha_i+s-1}e^{-(\beta_i+t)\theta}$$
+ De dónde sale $L_i$: la integral de ese producto, con las constantes (núcleo Gamma)
$$L_i=\int_0^\infty\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta\;\propto\;\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\cdot\frac{\Gamma(\alpha_i+s)}{(\beta_i+t)^{\alpha_i+s}}$$
+ Los pesos salen de esa fórmula con R básico (su código solo trae la función para Binomial–Beta)
```r
alfa <- c(4, 12, 9); beta <- c(2, 2, 1)   # cambia: parámetros de cada componente
w <- c(2, 6, 9)/17                                  # cambia: pesos a priori
s <- 118; t <- 25                        # cambia: total de sucesos y de periodos
L <- exp(alfa*log(beta) - lgamma(alfa) + lgamma(alfa + s) - (alfa + s)*log(beta + t))
gamma.post <- list(probs = w*L/sum(w*L), gammapar = cbind(alfa + s, beta + t))
gamma.post$probs
gamma.post$gammapar
#> [1] 0.02744651 0.68945240 0.28310109
#>      [,1] [,2]
#> [1,]  122   27
#> [2,]  130   27
#> [3,]  127   26
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=0.0274\;G(122,27) + 0.6895\;G(130,27) + 0.2831\;G(127,26)}}$$
:::

:::paso p Paso 5 (b). Probabilidad posterior
? que el promedio de errores supere 5.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta>5\mid\y)}$$
+ Se pondera cada componente
```r
al <- gamma.post$gammapar[,1]; be <- gamma.post$gammapar[,2]
p <- pgamma(5, shape = al, rate = be, lower.tail = FALSE)
gamma.post$probs %*% p
#>          [,1]
#> [1,] 0.3341768
```
+ Queda
$$\boxed{\po{\Pr(\theta>5\mid\y)}=0.3341769}$$
:::

### 30. Pregunta 30: gastos de Navidad (mixtura de normales)

> **Enunciado**
>
> Los gastos en Navidad son normales con desviación 300 soles. A priori, el gasto promedio sigue una mixtura: normal(1500, 200) con 60% y normal(1000, 100) el resto. Muestra (miles de soles): 1.25 1.01 0.98 1.30 1.15 0.85 1.43 1.05 1.30 0.80.
>
> **a.** Posterior de la media.
>
> **b.** Probabilidad de que el gasto promedio sea mayor de 1100 soles.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ 0.3^2
Cada componente a priori @ N @ \theta @ \mu_i @ \tau_i^2
```r
 # código del profesor (Ejemplos 12, 7)
 # Pregunta 1: Distribucion posterior

priori.1 <- c(6, 14)
priori.2 <- c(7, 3)
beta.priori <- rbind(priori.1, priori.2)
beta.priori

beta.post <- binomial.beta.mix(probs = c(1, 3), betapar = beta.priori,
                               data = c(4, 6))
beta.post$probs
beta.post$betapar

 # Pregunta 2: Probabilidad posterior

p1 <- pbeta(0.7, shape1 = 10, shape2 = 20) - pbeta(0.3, shape1 = 10, shape2 = 20)
p2 <- pbeta(0.7, shape1 = 11, shape2 = 9) - pbeta(0.3, shape1 = 11, shape2 = 9)
p <- c(p1, p2)
p

beta.post$probs%*%p

 # Pregunta 1: Distribucion posterior

y <- c(3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9)
sigma2 <- 25
n <- length(y)
mu.0 <- 0
tau2.0 <- 100

mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n

 # Pregunta 2: Probabilidad posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n))

 # Pregunta 3: Probabilidad predictiva posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))
```
:::

> **💡 Pistas**
>
> - Trabaja todo en miles de soles.
> - Las desviaciones del enunciado van al cuadrado.
> - Cada componente se actualiza por separado, como si fuera la única priori.
> - Los pesos nuevos dependen de qué tan bien explica cada componente los datos.
> - La predictiva es la misma mezcla, con los pesos nuevos.

**Solución**

**Variable:** $y$: gasto de una persona (miles de soles). **Parámetro:** $\theta$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de la normal con $\sigma=0.3$
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,0.3}e^{-\frac{(y-\theta)^2}{2\cdot0.09}}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}\propto\exp\left\{-\frac{n(\theta-\bar y)^2}{2\sigma^2}\right\}$$
+ Identificamos $n=10$, $\bar y=1.112$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \exp\left\{-\frac{10(\theta-1.112)^2}{2\cdot0.09}\right\}}}$$
:::

:::paso a Paso 3. Dist. a priori: la mixtura
? la información previa, con más de un pico.
+ Partimos de la definición
$$\ap{f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1$$
+ Reemplazamos (todo en miles de soles)
$$\ap{f(\theta)=0.6000\;N(1.5,\,0.2^2) + 0.4000\;N(1.0,\,0.1^2)}$$
:::

:::paso p Paso 4. Dist. posterior
? los componentes actualizados y sus **nuevos pesos**.
+ Partimos de
$$\po{f(\theta\mid\y)=\sum_i w_i^*f_i(\theta\mid\y)},\qquad w_i^*=\frac{w_iL_i}{\sum_j w_jL_j}$$
+ Cada componente se actualiza con la regla conjugada
$$\tau_i^{2*}=\left(\frac1{\tau_i^2}+\frac{n}{\sigma^2}\right)^{-1},\qquad\mu_i^*=\tau_i^{2*}\left(\frac{\mu_i}{\tau_i^2}+\frac{n\bar y}{\sigma^2}\right)$$
+ De dónde sale cada componente: priori $i$ × verosimilitud, completando el cuadrado en $\theta$
$$\po{f_i(\theta\mid\y)}\propto\ap{e^{-(\theta-\mu_i)^2/(2\tau_i^2)}}\;\ve{e^{-n(\theta-\bar y)^2/(2\sigma^2)}}\propto e^{-(\theta-\mu_i^*)^2/(2\tau_i^{2*})}$$
+ De dónde sale $L_i$: al integrar $\theta$ solo queda lo que no lo tiene
$$L_i=\int\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta\;\propto\;\mathcal N\left(\bar y\;\Big|\;\mu_i,\;\tau_i^2+\tfrac{\sigma^2}{n}\right)$$
+ Los pesos salen de esa fórmula con R básico (su código solo trae la función para Binomial–Beta)
```r
y <- c(1.25,1.01,0.98,1.30,1.15,0.85,1.43,1.05,1.30,0.80)
sigma2 <- 0.3^2; n <- length(y)
mu <- c(1.5, 1.0); tau2 <- c(0.2^2, 0.1^2)   # cambia: media y varianza de cada componente
w <- c(0.6, 0.4)
L <- dnorm(mean(y), mean = mu, sd = sqrt(tau2 + sigma2/n))
tau2.post <- 1/(1/tau2 + n/sigma2)
mu.post <- tau2.post*(mu/tau2 + n*mean(y)/sigma2)
normal.post <- list(probs = w*L/sum(w*L), normalpar = cbind(mu.post, tau2.post))
normal.post$probs
normal.post$normalpar
#> [1] 0.2185249 0.7814751
#>       mu.post   tau2.post
#> [1,] 1.183265 0.007346939
#> [2,] 1.058947 0.004736842
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=0.2185\;N(1.1833,0.007347) + 0.7815\;N(1.0589,0.004737)}}$$
:::

:::paso p Paso 5 (b). Probabilidad posterior
? que el gasto promedio supere 1100 soles.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta>1.1\mid\y)}$$
+ Se pondera cada componente
```r
mu.n <- normal.post$normalpar[,1]; tau2.n <- normal.post$normalpar[,2]
p <- pnorm(1.1, mean = mu.n, sd = sqrt(tau2.n), lower.tail = FALSE)
normal.post$probs %*% p
#>          [,1]
#> [1,] 0.3975618
```
+ Queda
$$\boxed{\po{\Pr(\theta>1.1\mid\y)}=0.3975602}$$
:::

### 31. Pregunta 31: mixtura en Bernoulli

> **Enunciado**
>
> Modelo Bernoulli con priori $f(\theta)=w_1\mathcal{BE}_1(\alpha_1,\beta_1)+w_2\mathcal{BE}_2(\alpha_2,\beta_2)$; en $n$ ensayos hubo $k$ éxitos.
>
> **a.** Demostrar que la posterior es $w_1^*\mathcal{BE}_1(\alpha_1+k,\,n-k+\beta_1)+w_2^*\mathcal{BE}_2(\alpha_2+k,\,n-k+\beta_2)$ y hallar $L_i$.
>
> **b.** Demostrar que la predictiva de $\tilde y=\sum_{i=1}^m\tilde y_i$ es la mezcla de Beta-binomiales.

:::dist
Fundamental @ B @ y\mid\theta @ \theta
Componente i @ BE @ \theta @ \alpha_i @ \beta_i
Predictiva i @ BB @ \tilde y\mid\underline{y} @ m @ \alpha_i+k @ \beta_i+n-k
```r
 # código del profesor (Ejemplo 12, capítulo 2)
priori.1 <- c(6, 14)
priori.2 <- c(7, 3)
beta.priori <- rbind(priori.1, priori.2)
beta.priori

beta.post <- binomial.beta.mix(probs = c(1, 3), betapar = beta.priori,
                               data = c(4, 6))
beta.post$probs
beta.post$betapar

 # Pregunta 2: Probabilidad posterior

p1 <- pbeta(0.7, shape1 = 10, shape2 = 20) - pbeta(0.3, shape1 = 10, shape2 = 20)
p2 <- pbeta(0.7, shape1 = 11, shape2 = 9) - pbeta(0.3, shape1 = 11, shape2 = 9)
p <- c(p1, p2)
p

beta.post$probs%*%p

 # Graficos

theta <- seq(0, 1, by = 0.01)
densidad.mix.priori <- 0.25*dbeta(theta, 6, 14) + 0.75*dbeta(theta, 7, 3)
plot(theta, densidad.mix.priori, type = "l", col = "red")
densidad.mix.post <- 0.4719616*dbeta(theta, 10, 20) + 0.5280384*dbeta(theta, 11, 9)
plot(theta, densidad.mix.post, type = "l", col = "blue")

 # Otras funciones importantes

library(LaplacesDemon)
pst(q = , mu = , sigma = , nu = )

library(extraDistr)
ppareto(q = , a = , b = )
pbetapr(q, shape1 = , shape2 = )

pf(q = , df1 = , df2 = )

 # código del profesor (Ejemplo 6, capítulo 2)
alpha <- 3
beta <- 7
n <- 15
suma.y <- 9
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
alpha.n
beta.n

library(LearnBayes)
triplot(prior = c(alpha, beta), data = c(n, n - suma.y), where = "topleft")

 # Pregunta 2: Probabilidad posterior

1 - pbeta(0.6, shape1 = alpha.n, shape2 = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

library(extraDistr)
dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)
```
:::

> **💡 Pistas**
>
> - Parte de Bayes con la suma en el numerador y en el denominador.
> - En cada término, completa la constante de la posterior conjugada.
> - La constante que sobra es L_i.

**Solución**

**Idea:** la mezcla se conserva. Cada componente aporta su posterior, y su peso se corrige con la probabilidad de los datos, $L_i$.

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta^y(1-\theta)^{1-y}},\qquad $$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\theta^k(1-\theta)^{n-k}$$
+ Tachamos lo que no depende del parámetro
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^k(1-\theta)^{n-k}}}$$
:::

:::paso a Paso 3. Dist. a priori
? la mixtura de dos conjugadas.
+ Partimos de
$$\ap{f(\theta)=w_1f_1(\theta)+w_2f_2(\theta)}$$
+ Cada componente completo
$$\ap{f_i(\theta)=\frac{\Gamma(\alpha_i+\beta_i)}{\Gamma(\alpha_i)\Gamma(\beta_i)}\theta^{\alpha_i-1}(1-\theta)^{\beta_i-1}}$$
:::

:::paso p Paso 4 (a). Dist. posterior
? ver que queda otra mezcla.
+ Partimos de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L}\,\ap{(w_1f_1+w_2f_2)}}{\int\ve{L}\,\ap{(w_1f_1+w_2f_2)}\,d\theta}$$
+ En cada componente se multiplica y se divide por $L_i^0=\int \ve{L}f_i\,d\theta$: así $\ve{L}f_i/L_i^0$ es la posterior conjugada del componente
$$\po{f(\theta\mid\y)}=\frac{w_1L_1^0\,\po{f_1(\theta\mid\y)}+w_2L_2^0\,\po{f_2(\theta\mid\y)}}{w_1L_1^0+w_2L_2^0}$$
+ La integral de cada componente
$$L_i^0=\frac{\Gamma(\alpha_i+\beta_i)}{\Gamma(\alpha_i)\Gamma(\beta_i)}\int_0^1\theta^{\alpha_i+k-1}(1-\theta)^{\beta_i+n-k-1}d\theta=\frac{\Gamma(\alpha_i+\beta_i)}{\Gamma(\alpha_i)\Gamma(\beta_i)}\cdot\frac{\Gamma(\alpha_i+k)\Gamma(\beta_i+n-k)}{\Gamma(\alpha_i+\beta_i+n)}$$
+ Con $L_i=w_iL_i^0$. Queda
$$\begin{gathered}\boxed{\po{\begin{gathered}f(\theta\mid\y)=w_1^*\mathcal{BE}_1(\alpha_1+k,\,\beta_1+n-k)\\+w_2^*\mathcal{BE}_2(\alpha_2+k,\,\beta_2+n-k)\end{gathered}}}\\w_i^*=\frac{L_i}{L_1+L_2},\quad L_i=w_iL_i^0\end{gathered}$$
:::

:::paso r Paso 5 (b). Predictiva posterior
? los éxitos en m ensayos nuevos.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int\fu{f(\tilde y\mid\theta)}\,\po{\big[w_1^*f_1(\theta\mid\y)+w_2^*f_2(\theta\mid\y)\big]}\,d\theta$$
+ La integral se separa en dos, una por componente
$$=w_1^*\int\fu{f(\tilde y\mid\theta)}\po{f_1(\theta\mid\y)}d\theta+w_2^*\int\fu{f(\tilde y\mid\theta)}\po{f_2(\theta\mid\y)}d\theta$$
+ Lo nuevo: $\tilde y\mid\theta\sim\mathcal{BI}(m,\theta)$
+ Resolvemos la del componente $i$, con Beta$(a_i,b_i)$
$$\int_0^1\fu{\binom{m}{\tilde y}\theta^{\tilde y}(1-\theta)^{m-\tilde y}}\po{\frac{\theta^{a_i-1}(1-\theta)^{b_i-1}}{B(a_i,b_i)}}d\theta=\binom{m}{\tilde y}\frac{B(a_i+\tilde y,\;b_i+m-\tilde y)}{B(a_i,b_i)}$$
+ Queda
$$\boxed{\pr{\begin{gathered}f(\tilde y\mid\y)=w_1^*\mathcal{BB}_1(m,\alpha_1+k,\beta_1+n-k)\\+w_2^*\mathcal{BB}_2(m,\alpha_2+k,\beta_2+n-k)\end{gathered}}}\;\;\blacksquare$$
:::

### 32. Pregunta 32: mixtura en Poisson

> **Enunciado**
>
> Modelo Poisson con priori $f(\theta)=w_1\mathcal G_1(\alpha_1,\beta_1)+w_2\mathcal G_2(\alpha_2,\beta_2)$; en una muestra de tamaño $n$, $\sum y_i=k$.
>
> **a.** Demostrar la posterior y hallar $L_i$.
>
> **b.** Predictiva de $\tilde y=\tilde y_i$.
>
> **c.** Predictiva de $\tilde y=\sum_{i=1}^m\tilde y_i$.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
Componente i @ G @ \theta @ \alpha_i @ \beta_i
Predictiva i @ BN @ \tilde y\mid\underline{y} @ \alpha_i+k @ \beta_i+n
```r
 # código del profesor (Ejemplo 12, capítulo 2)
priori.1 <- c(6, 14)
priori.2 <- c(7, 3)
beta.priori <- rbind(priori.1, priori.2)
beta.priori

beta.post <- binomial.beta.mix(probs = c(1, 3), betapar = beta.priori,
                               data = c(4, 6))
beta.post$probs
beta.post$betapar

 # Pregunta 2: Probabilidad posterior

p1 <- pbeta(0.7, shape1 = 10, shape2 = 20) - pbeta(0.3, shape1 = 10, shape2 = 20)
p2 <- pbeta(0.7, shape1 = 11, shape2 = 9) - pbeta(0.3, shape1 = 11, shape2 = 9)
p <- c(p1, p2)
p

beta.post$probs%*%p

 # Graficos

theta <- seq(0, 1, by = 0.01)
densidad.mix.priori <- 0.25*dbeta(theta, 6, 14) + 0.75*dbeta(theta, 7, 3)
plot(theta, densidad.mix.priori, type = "l", col = "red")
densidad.mix.post <- 0.4719616*dbeta(theta, 10, 20) + 0.5280384*dbeta(theta, 11, 9)
plot(theta, densidad.mix.post, type = "l", col = "blue")

 # Otras funciones importantes

library(LaplacesDemon)
pst(q = , mu = , sigma = , nu = )

library(extraDistr)
ppareto(q = , a = , b = )
pbetapr(q, shape1 = , shape2 = )

pf(q = , df1 = , df2 = )

 # código del profesor (Ejemplo 9, capítulo 2)
y <- c(1, 0, 2, 0, 0, 0, 1, 0, 0, 0)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(1, shape = alpha.n, rate = beta.n)

 # Pregunta 3: Probabilidad predictiva posterior

pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))
```
:::

> **💡 Pistas**
>
> - Parte de Bayes con la suma en el numerador y en el denominador.
> - En cada término, completa la constante de la posterior conjugada.
> - La constante que sobra es L_i.

**Solución**

**Idea:** la mezcla se conserva. Cada componente aporta su posterior, y su peso se corrige con la probabilidad de los datos, $L_i$.

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta^ye^{-\theta}/y!},\qquad $$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\theta^ke^{-n\theta}$$
+ Tachamos lo que no depende del parámetro
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^ke^{-n\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori
? la mixtura de dos conjugadas.
+ Partimos de
$$\ap{f(\theta)=w_1f_1(\theta)+w_2f_2(\theta)}$$
+ Cada componente completo
$$\ap{f_i(\theta)=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\theta^{\alpha_i-1}e^{-\beta_i\theta}}$$
:::

:::paso p Paso 4 (a). Dist. posterior
? ver que queda otra mezcla.
+ Partimos de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L}\,\ap{(w_1f_1+w_2f_2)}}{\int\ve{L}\,\ap{(w_1f_1+w_2f_2)}\,d\theta}$$
+ En cada componente se multiplica y se divide por $L_i^0=\int \ve{L}f_i\,d\theta$: así $\ve{L}f_i/L_i^0$ es la posterior conjugada del componente
$$\po{f(\theta\mid\y)}=\frac{w_1L_1^0\,\po{f_1(\theta\mid\y)}+w_2L_2^0\,\po{f_2(\theta\mid\y)}}{w_1L_1^0+w_2L_2^0}$$
+ La integral de cada componente
$$L_i^0=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\int_0^\infty\theta^{\alpha_i+k-1}e^{-(\beta_i+n)\theta}d\theta=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\cdot\frac{\Gamma(\alpha_i+k)}{(\beta_i+n)^{\alpha_i+k}}$$
+ Con $L_i=w_iL_i^0$. Queda
$$\boxed{\po{f(\theta\mid\y)=w_1^*\mathcal G_1(\alpha_1+k,\,\beta_1+n)+w_2^*\mathcal G_2(\alpha_2+k,\,\beta_2+n)}},\quad w_i^*=\frac{L_i}{L_1+L_2},\quad L_i=w_iL_i^0$$
:::

:::paso r Paso 5 (b). Predictiva posterior
? una observación nueva.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int\fu{f(\tilde y\mid\theta)}\,\po{\big[w_1^*f_1(\theta\mid\y)+w_2^*f_2(\theta\mid\y)\big]}\,d\theta$$
+ La integral se separa en dos, una por componente
$$=w_1^*\int\fu{f(\tilde y\mid\theta)}\po{f_1(\theta\mid\y)}d\theta+w_2^*\int\fu{f(\tilde y\mid\theta)}\po{f_2(\theta\mid\y)}d\theta$$
+ Lo nuevo: $\tilde y\mid\theta\sim\mathcal P(\theta)$
+ Resolvemos la del componente $i$, con Gamma$(a_i,b_i)$
$$\int_0^\infty\fu{\frac{\theta^{\tilde y}e^{-\theta}}{\tilde y!}}\po{\frac{b_i^{a_i}\theta^{a_i-1}e^{-b_i\theta}}{\Gamma(a_i)}}d\theta=\frac{\Gamma(a_i+\tilde y)}{\Gamma(a_i)\,\tilde y!}\left(\frac{b_i}{b_i+1}\right)^{a_i}\left(\frac{1}{b_i+1}\right)^{\tilde y}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=w_1^*\mathcal{BN}(\alpha_1+k,\beta_1+n)+w_2^*\mathcal{BN}(\alpha_2+k,\beta_2+n)}}\;\;\blacksquare$$
:::

:::paso r Paso 6 (c). Predictiva posterior
? la suma de m observaciones.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int\fu{f(\tilde y\mid\theta)}\,\po{\big[w_1^*f_1(\theta\mid\y)+w_2^*f_2(\theta\mid\y)\big]}\,d\theta$$
+ La integral se separa en dos, una por componente
$$=w_1^*\int\fu{f(\tilde y\mid\theta)}\po{f_1(\theta\mid\y)}d\theta+w_2^*\int\fu{f(\tilde y\mid\theta)}\po{f_2(\theta\mid\y)}d\theta$$
+ Lo nuevo: $\tilde y\mid\theta\sim\mathcal P(m\theta)$
+ Resolvemos la del componente $i$, con Gamma$(a_i,b_i)$
$$\int_0^\infty\fu{\frac{(m\theta)^{\tilde y}e^{-m\theta}}{\tilde y!}}\po{\frac{b_i^{a_i}\theta^{a_i-1}e^{-b_i\theta}}{\Gamma(a_i)}}d\theta=\frac{\Gamma(a_i+\tilde y)}{\Gamma(a_i)\,\tilde y!}\left(\frac{b_i}{b_i+m}\right)^{a_i}\left(\frac{m}{b_i+m}\right)^{\tilde y}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=w_1^*\mathcal{BN}\left(\alpha_1+k,\tfrac{\beta_1+n}{m}\right)+w_2^*\mathcal{BN}\left(\alpha_2+k,\tfrac{\beta_2+n}{m}\right)}}\;\;\blacksquare$$
:::

### 33. Pregunta 33: mixtura en exponencial

> **Enunciado**
>
> Modelo exponencial con priori $f(\theta)=w_1\mathcal G(\alpha_1,\beta_1)+w_2\mathcal G(\alpha_2,\beta_2)$; en una muestra de tamaño $n$, $\sum y_i=k$.
>
> **a.** Demostrar la posterior y hallar $L_i$.
>
> **b.** Predictiva de $\tilde y=\sum_{i=1}^m\tilde y_i$.

:::dist
Fundamental @ E @ y\mid\theta @ \theta
Componente i @ G @ \theta @ \alpha_i @ \beta_i
```r
 # código del profesor (Ejemplo 12, capítulo 2)
priori.1 <- c(6, 14)
priori.2 <- c(7, 3)
beta.priori <- rbind(priori.1, priori.2)
beta.priori

beta.post <- binomial.beta.mix(probs = c(1, 3), betapar = beta.priori,
                               data = c(4, 6))
beta.post$probs
beta.post$betapar

 # Pregunta 2: Probabilidad posterior

p1 <- pbeta(0.7, shape1 = 10, shape2 = 20) - pbeta(0.3, shape1 = 10, shape2 = 20)
p2 <- pbeta(0.7, shape1 = 11, shape2 = 9) - pbeta(0.3, shape1 = 11, shape2 = 9)
p <- c(p1, p2)
p

beta.post$probs%*%p

 # Graficos

theta <- seq(0, 1, by = 0.01)
densidad.mix.priori <- 0.25*dbeta(theta, 6, 14) + 0.75*dbeta(theta, 7, 3)
plot(theta, densidad.mix.priori, type = "l", col = "red")
densidad.mix.post <- 0.4719616*dbeta(theta, 10, 20) + 0.5280384*dbeta(theta, 11, 9)
plot(theta, densidad.mix.post, type = "l", col = "blue")

 # Otras funciones importantes

library(LaplacesDemon)
pst(q = , mu = , sigma = , nu = )

library(extraDistr)
ppareto(q = , a = , b = )
pbetapr(q, shape1 = , shape2 = )

pf(q = , df1 = , df2 = )

 # código del profesor (Ejemplo 10, capítulo 2)
y <- c(0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007)
n <- length(y)
alpha <- 45
beta <- 5

alpha.n <- alpha + n
beta.n <- beta + sum(y)
alpha.n
beta.n

 # Pregunta 2: Probabilidad posterior

pgamma(10, shape = alpha.n, rate = beta.n)
```
:::

> **💡 Pistas**
>
> - Parte de Bayes con la suma en el numerador y en el denominador.
> - En cada término, completa la constante de la posterior conjugada.
> - La constante que sobra es L_i.

**Solución**

**Idea:** la mezcla se conserva. Cada componente aporta su posterior, y su peso se corrige con la probabilidad de los datos, $L_i$.

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}},\qquad $$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\theta^ne^{-k\theta}$$
+ Tachamos lo que no depende del parámetro
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^ne^{-k\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori
? la mixtura de dos conjugadas.
+ Partimos de
$$\ap{f(\theta)=w_1f_1(\theta)+w_2f_2(\theta)}$$
+ Cada componente completo
$$\ap{f_i(\theta)=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\theta^{\alpha_i-1}e^{-\beta_i\theta}}$$
:::

:::paso p Paso 4 (a). Dist. posterior
? ver que queda otra mezcla.
+ Partimos de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L}\,\ap{(w_1f_1+w_2f_2)}}{\int\ve{L}\,\ap{(w_1f_1+w_2f_2)}\,d\theta}$$
+ En cada componente se multiplica y se divide por $L_i^0=\int \ve{L}f_i\,d\theta$: así $\ve{L}f_i/L_i^0$ es la posterior conjugada del componente
$$\po{f(\theta\mid\y)}=\frac{w_1L_1^0\,\po{f_1(\theta\mid\y)}+w_2L_2^0\,\po{f_2(\theta\mid\y)}}{w_1L_1^0+w_2L_2^0}$$
+ La integral de cada componente
$$L_i^0=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\int_0^\infty\theta^{\alpha_i+n-1}e^{-(\beta_i+k)\theta}d\theta=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\cdot\frac{\Gamma(\alpha_i+n)}{(\beta_i+k)^{\alpha_i+n}}$$
+ Con $L_i=w_iL_i^0$. Queda
$$\boxed{\po{f(\theta\mid\y)=w_1^*\mathcal G(\alpha_1+n,\,\beta_1+k)+w_2^*\mathcal G(\alpha_2+n,\,\beta_2+k)}},\quad w_i^*=\frac{L_i}{L_1+L_2},\quad L_i=w_iL_i^0$$
:::

:::paso r Paso 5 (b). Predictiva posterior
? la suma de m observaciones.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int\fu{f(\tilde y\mid\theta)}\,\po{\big[w_1^*f_1(\theta\mid\y)+w_2^*f_2(\theta\mid\y)\big]}\,d\theta$$
+ La integral se separa en dos, una por componente
$$=w_1^*\int\fu{f(\tilde y\mid\theta)}\po{f_1(\theta\mid\y)}d\theta+w_2^*\int\fu{f(\tilde y\mid\theta)}\po{f_2(\theta\mid\y)}d\theta$$
+ Lo nuevo: $\tilde y\mid\theta\sim\mathcal G(m,\theta)$
+ Resolvemos la del componente $i$, con Gamma$(a_i,b_i)$
$$\int_0^\infty\fu{\frac{\theta^{m}\tilde y^{m-1}e^{-\theta\tilde y}}{\Gamma(m)}}\po{\frac{b_i^{a_i}\theta^{a_i-1}e^{-b_i\theta}}{\Gamma(a_i)}}d\theta=\frac{\Gamma(a_i+m)}{\Gamma(m)\,\Gamma(a_i)}\cdot\frac{b_i^{a_i}\,\tilde y^{m-1}}{(\tilde y+b_i)^{a_i+m}}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\sum_{i=1}^2w_i^*\,\frac{\Gamma(\alpha_i+n+m)}{\Gamma(m)\Gamma(\alpha_i+n)}\cdot\frac{(\beta_i+k)^{\alpha_i+n}\,\tilde y^{m-1}}{(\tilde y+\beta_i+k)^{\alpha_i+n+m}}}}\;\;\blacksquare$$
:::

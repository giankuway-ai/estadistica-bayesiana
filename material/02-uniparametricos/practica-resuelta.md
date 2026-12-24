# Modelos uniparamétricos: práctica resuelta

## Práctica Dirigida 2 resuelta

### 1. Pregunta 1: artículos defectuosos

> **Enunciado**
>
> En una empresa dedicada a la producción de componentes electrónicos, se implementa un proceso de control de calidad con el objetivo de monitorear la proporción de artículos defectuosos que salen de su línea de producción. Para evaluar el desempeño reciente del proceso, el departamento de calidad selecciona una muestra aleatoria de 20 artículos, obteniendo los siguientes resultados: 1 1 1 0 1 1 1 0 1 1 · 0 1 1 0 1 1 0 1 0 0.
>
> Se considera que a priori $\theta$, la probabilidad que un artículo sea defectuoso, tiene distribución beta$(\alpha=1,\beta=3)$.
>
> **a.** Hallar la distribución posterior para $\theta$.
>
> **b.** ¿Cuál es la probabilidad posterior que el porcentaje de artículos defectuosos sea mayor a 60% pero menor a 90%?
>
> **c.** Calcular la probabilidad que en una nueva muestra de tamaño 10, más de la mitad de los artículos sean defectuosos.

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
```python
from scipy import stats
# Ejemplo 6: posterior
alpha, beta = 3, 7
n, suma_y = 15, 9
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(alpha_n, beta_n)

# Probabilidad posterior: sf es 1 - cdf
print(stats.beta.sf(0.6, alpha_n, beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.betabinom.pmf(2, 5, alpha_n, beta_n).round(7))
#> 12 13
#> 0.1142651
#> 0.2988506
```
:::

> **💡 Pistas**
>
> - Cada observación es 0 o 1: fundamental Bernoulli.
> - La priori Beta es conjugada: no hace falta integrar para la posterior.
> - Para lo nuevo, la suma de éxitos tiene distribución Beta-binomial.

**Solución**

**Variable:** $y=1$ si el artículo es defectuoso, $0$ en caso contrario. $\underline{y}=(y_1,\dots,y_{20})$. **Parámetro:** $\theta\in(0,1)$

⚠️ **La hoja no dice** qué significa el 1. Se toma 1 = defectuoso: hay trece unos y así sale su respuesta, $\mathcal{BE}(14,10)$.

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
y <- c(1,1,1,0,1,1,1,0,1,1,0,1,1,0,1,1,0,1,0,0)  # cambia: los datos
n <- length(y); suma.y <- sum(y)  # cambia: los datos
alpha <- 1  # cambia: la priori
beta <- 3  # cambia: la priori
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
pbeta(0.9, shape1 = alpha.n, shape2 = beta.n) - pbeta(0.6, shape1 = alpha.n, shape2 = beta.n)  # cambia: un intervalo
#> [1] 0.4437373
```
```python
from scipy import stats
y = [1,1,1,0,1,1,1,0,1,1,0,1,1,0,1,1,0,1,0,0]
n = len(y); suma_y = sum(y)
alpha = 1
beta = 3
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(round(stats.beta.cdf(0.9, alpha_n, beta_n) - stats.beta.cdf(0.6, alpha_n, beta_n), 7))
#> 0.4437373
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
```python
import numpy as np
print(stats.betabinom.pmf(np.arange(6, 11), 10, alpha_n, beta_n).sum().round(7))
#> 0.5808491
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>5\mid\y)=\sum_{\tilde y=6}^{10}f(\tilde y\mid\y)}=0.5808491}$$
:::

### 2. Pregunta 2: cuentas sospechosas

> **Enunciado**
>
> Una financiera se encuentra realizando auditorías internas debido a las regulaciones para la prevención del lavado de activos que exige la SBS. Se desea estimar la proporción de sus cuentas, cuyas operaciones la califican como sospechosas. Se selecciona una muestra aleatoria de 16 cuentas. Los resultados obtenidos se presentan a continuación: 0 1 0 0 1 0 0 0 · 1 0 0 0 0 1 0 0,
>
> donde $y=1$ indica que la cuenta es sospechosa y $y=0$ en caso contrario. Suponga que se decide usar una distribución a priori conjugada con parámetro $\alpha=2$ y media 0.04.
>
> **a.** Calcular la probabilidad posterior de que la proporción de cuentas que califican como sospechosas sea mayor del 5%.
>
> **b.** Calcular la probabilidad que, en una nueva muestra de seis cuentas, más de una califique como sospechosa.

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
```python
from scipy import stats
# Ejemplo 6: posterior
alpha, beta = 3, 7
n, suma_y = 15, 9
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(alpha_n, beta_n)

# Probabilidad posterior: sf es 1 - cdf
print(stats.beta.sf(0.6, alpha_n, beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.betabinom.pmf(2, 5, alpha_n, beta_n).round(7))
#> 12 13
#> 0.1142651
#> 0.2988506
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
alpha <- 2  # cambia: la priori
beta <- alpha*(1 - 0.04)/0.04  # cambia: sale de la media 0.04
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
1 - pbeta(0.05, shape1 = alpha.n, shape2 = beta.n)  # cambia: lo que se pide
#> [1] 0.8941257
```
```python
from scipy import stats
n = 16; suma_y = 4
alpha = 2
beta = alpha*(1 - 0.04)/0.04   # sale de la media 0.04
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(round(1 - stats.beta.cdf(0.05, alpha_n, beta_n), 7))
#> 0.8941257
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
```python
import numpy as np
print(stats.betabinom.pmf(np.arange(2, 7), 6, alpha_n, beta_n).sum().round(7))
#> 0.1038483
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>1\mid\y)=\sum_{\tilde y=2}^{6}f(\tilde y\mid\y)}=0.1038483}$$
:::

### 3. Pregunta 3: placenta previa

> **Enunciado**
>
> Se conoce como placenta previa a la condición inusual del embarazo en la cual la placenta está implantada muy debajo del útero, obstruyendo la salida natural del feto por la vagina. Un estudio relativo al sexo de los nacimientos con placenta previa encontró que, de una muestra de 980 nacimientos, 437 fueron niñas. Suponga que la distribución a priori conjugada tiene parámetros $\alpha=2$ y media 0.08.
>
> **a.** Calcular la probabilidad posterior de que la proporción de nacimientos con placenta previa que resultan niñas sea mayor del 45%.
>
> **b.** Calcular la probabilidad que, en una nueva muestra de ocho nacimientos con placenta previa, más de la mitad sean niñas.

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
```python
from scipy import stats
# Ejemplo 6: posterior
alpha, beta = 3, 7
n, suma_y = 15, 9
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(alpha_n, beta_n)

# Probabilidad posterior: sf es 1 - cdf
print(stats.beta.sf(0.6, alpha_n, beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.betabinom.pmf(2, 5, alpha_n, beta_n).round(7))
#> 12 13
#> 0.1142651
#> 0.2988506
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
alpha <- 2  # cambia: la priori
beta <- alpha*(1 - 0.08)/0.08  # cambia: sale de la media 0.08
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
1 - pbeta(0.45, shape1 = alpha.n, shape2 = beta.n)  # cambia: lo que se pide
#> [1] 0.1995043
```
```python
from scipy import stats
n = 980; suma_y = 437
alpha = 2
beta = alpha*(1 - 0.08)/0.08   # sale de la media 0.08
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(round(1 - stats.beta.cdf(0.45, alpha_n, beta_n), 7))
#> 0.1995043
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
```python
import numpy as np
print(stats.betabinom.pmf(np.arange(5, 9), 8, alpha_n, beta_n).sum().round(7))
#> 0.2366276
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>4\mid\y)=\sum_{\tilde y=5}^{8}f(\tilde y\mid\y)}=0.2366276}$$
:::

### 4. Pregunta 4: bolsas de arroz

> **Enunciado**
>
> Una máquina empaca bolsas de arroz de un kilogramo. En teoría, la distribución de los pesos de las bolsas de arroz debiera ser normal, con una desviación estándar de 10 gramos. Para controlar estos valores periódicamente se seleccionan muestras aleatorias de bolsas para verificar su peso. En una muestra de 10 bolsas se obtuvieron los siguientes pesos: 1017 1019 998 1013 1014 982 1030 1001 1003 991.
>
> Asumir que la distribución a priori para la media es normal con media 1000 gramos y desviación estándar 10 gramos.
>
> **a.** Hallar la distribución posterior para la media.
>
> **b.** Calcular la probabilidad posterior que el peso promedio de las bolsas de arroz sea menor de 1008 gramos.
>
> **c.** Obtener la probabilidad que el peso promedio, obtenido en una nueva muestra de 5 bolsas, sea mayor de 1005 gramos.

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
```python
import numpy as np
from scipy import stats
# Ejemplo 7: normal con varianza conocida
y = np.array([3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9])
sigma2 = 25; n = len(y)
mu_0, tau2_0 = 0, 100
mu_n = (mu_0/tau2_0 + n*y.mean()/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(mu_n.round(6), round(tau2_n, 6))

# Probabilidad posterior
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n)).round(7))

# Probabilidad predictiva posterior: se suma la varianza del dato nuevo
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n + sigma2)).round(7))
#> -3.721212 3.030303
#> 0.9837284
#> 0.7589294
```
:::

> **💡 Pistas**
>
> - Modelo normal con varianza conocida.
> - Las precisiones (1/varianza) se suman.
> - En c se predice un promedio: la varianza de los datos se divide entre 5.

**Solución**

**Variable:** $y$: peso de una bolsa (g), $y\in\mathbb R$. $\underline{y}=(y_1,\dots,y_{10})$. **Parámetro:** $\theta\in\mathbb R$, peso medio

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
$$\ap{f(\theta)=\frac{1}{\sqrt{2\pi\cdot 100}}\exp\left\{-\frac{(\theta-1000)^2}{2\cdot 100}\right\}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \exp\left\{-\frac{(\theta-1000)^2}{2\cdot 100}\right\}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud
$$\po{f(\theta\mid\y)}\propto\ap{\exp\left\{-\tfrac{(\theta-\mu_0)^2}{2\tau_0^2}\right\}}\;\ve{\exp\left\{-\tfrac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Se desarrollan los cuadrados y se tacha lo que no tiene $\theta$
$$\po{\propto\exp\left\{-\tfrac12\left[\theta^2\left(\tfrac{1}{\tau_0^2}+\tfrac{n}{\sigma^2}\right)-2\theta\left(\tfrac{\mu_0}{\tau_0^2}+\tfrac{n\bar y}{\sigma^2}\right)\right]\right\}}$$
+ Se completa el cuadrado (se suma y se resta $\mu_n^2$, que no tiene $\theta$): es el núcleo de una normal
$$\po{\propto\exp\left\{-\frac{(\theta-\mu_n)^2}{2\tau_n^2}\right\}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal N(\mu_n,\tau_n^2),\quad \tau_n^2=\left(\frac1{\tau_0^2}+\frac{n}{\sigma^2}\right)^{-1},\;\;\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)}$$
+ Identificamos las partes: $\ap{\mu_0=1000,\ \tau_0^2=100}$, $\ve{n=10,\ \bar y=1006.8}$, $\fu{\sigma^2=100}$
+ Reemplazamos
$$\tau_n^2=\left(\frac{1}{\ap{100}}+\frac{\ve{10}}{\fu{100}}\right)^{-1}=9.09090909$$
$$\mu_n=9.09090909\left(\frac{\ap{1000}}{\ap{100}}+\frac{\ve{10\cdot1006.8}}{\fu{100}}\right)=1006.1818182$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{1}{\sqrt{2\pi\cdot9.09090909}}\exp\left\{-\frac{(\theta-1006.1818182)^2}{2\cdot9.09090909}\right\}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? que el peso promedio sea menor de 1008 g.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta<1008\mid\y)}$$
+ En R
```r
y <- c(1017,1019,998,1013,1014,982,1030,1001,1003,991)  # cambia: datos y priori
sigma2 <- 10^2; n <- length(y)  # cambia: varianza conocida
mu.0 <- 1000; tau2.0 <- 10^2  # cambia: la priori
mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
pnorm(1008, mean = mu.n, sd = sqrt(tau2.n))  # cambia: lo que se pide
#> [1] 0.7267532
```
```python
import numpy as np
from scipy import stats
y = [1017,1019,998,1013,1014,982,1030,1001,1003,991]
sigma2 = 10**2; n = len(y)   # varianza conocida
mu_0 = 1000; tau2_0 = 10**2
mu_n = (mu_0/tau2_0 + n*np.mean(y)/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(stats.norm.cdf(1008, loc=mu_n, scale=np.sqrt(tau2_n)).round(7))   # scale es la desviación
#> 0.7267532
```
+ Queda
$$\boxed{\po{\Pr(\theta<1008\mid\y)}=0.7267532}$$
:::

:::paso r Paso 6. Predictiva posterior
? el **promedio** de una nueva muestra de 5 bolsas; lo llamamos $\tilde y$, con $m=5$. La diapositiva solo da el caso de una observación: se deduce.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_{-\infty}^{\infty}\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Fundamental de lo nuevo
$$\fu{\tilde y=\frac15\sum_{i=1}^5\tilde y_i\mid\theta\sim\mathcal N(\theta,\sigma^2/5)}$$
+ Reemplazamos las dos normales en la integral (sin constantes)
$$\pr{f(\tilde y\mid\y)}\propto\int_{-\infty}^{\infty}\fu{e^{-(\tilde y-\theta)^2/(2\sigma^2/m)}}\;\po{e^{-(\theta-\mu_n)^2/(2\tau_n^2)}}\,d\theta$$
+ Se completa el cuadrado en $\theta$, con $\hat\theta=\dfrac{m\tilde y/\sigma^2+\mu_n/\tau_n^2}{m/\sigma^2+1/\tau_n^2}$, y se separa lo que no tiene $\theta$
$$\frac{(\tilde y-\theta)^2}{\sigma^2/m}+\frac{(\theta-\mu_n)^2}{\tau_n^2}=\left(\tfrac1{\sigma^2/m}+\tfrac1{\tau_n^2}\right)(\theta-\hat\theta)^2+\frac{(\tilde y-\mu_n)^2}{\sigma^2/m+\tau_n^2}$$
+ La integral en $\theta$ es una constante (núcleo normal) y se tacha. Queda el núcleo de una normal
$$\pr{f(\tilde y\mid\y)\propto\exp\left\{-\frac{(\tilde y-\mu_n)^2}{2(\sigma^2/m+\tau_n^2)}\right\}}$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal N(\mu_n,\;\tau_n^2+\sigma^2/m)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\frac{1}{\sqrt{2\pi\cdot29.0909091}}\exp\left\{-\frac{(\tilde y-1006.1818182)^2}{2\cdot29.0909091}\right\}}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y>1005\mid\y)}$$
+ En R, `pnorm` recibe la **desviación**
```r
m <- 5
1 - pnorm(1005, mean = mu.n, sd = sqrt(tau2.n + sigma2/m))  # cambia: promedio de m, sigma2/m
#> [1] 0.5867197
```
```python
m = 5
print((1 - stats.norm.cdf(1005, loc=mu_n, scale=np.sqrt(tau2_n + sigma2/m))).round(7))   # promedio de m
#> 0.5867197
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>1005\mid\y)}=0.5867197}$$
:::

### 5. Pregunta 5: errores de solubilidad

> **Enunciado**
>
> En ciertos experimentos, el error cometido en la determinación de la solubilidad de una sustancia es una variable aleatoria con distribución normal cuya desviación estándar es 0.025 mol/L. Los errores observados en una muestra de doce determinaciones de solubilidad se presentan a continuación: 0.024, −0.032, −0.038, −0.022, −0.047, 0.025, 0.038, −0.031, 0.026, 0.015, −0.018, −0.014.
>
> La información inicial sobre el parámetro desconocido es que su distribución es simétrica con respecto de cero, unimodal y su primer cuartil es −0.02023. Las especificaciones técnicas con respecto al error requieren que su valor se encuentre en el intervalo 0 ± 0.01.
>
> **a.** Obtener los parámetros de la distribución posterior.
>
> **b.** Calcular la probabilidad posterior que el error medio cometido en la determinación de la solubilidad se encuentre fuera de las especificaciones técnicas.
>
> **c.** ¿Cuál es la probabilidad que, en una nueva muestra, el error cometido en la determinación de la solubilidad se encuentre dentro de las especificaciones técnicas?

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
```python
import numpy as np
from scipy import stats
# Ejemplo 7: normal con varianza conocida
y = np.array([3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9])
sigma2 = 25; n = len(y)
mu_0, tau2_0 = 0, 100
mu_n = (mu_0/tau2_0 + n*y.mean()/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(mu_n.round(6), round(tau2_n, 6))

# Probabilidad posterior
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n)).round(7))

# Probabilidad predictiva posterior: se suma la varianza del dato nuevo
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n + sigma2)).round(7))
#> -3.721212 3.030303
#> 0.9837284
#> 0.7589294
```
:::

> **💡 Pistas**
>
> - Simétrica y unimodal sugiere una normal centrada en 0.
> - El primer cuartil te da la desviación a priori.
> - Fuera de especificaciones son dos colas.

**Solución**

**Variable:** $y$: error de una determinación (mol/L), $y\in\mathbb R$. $\underline{y}=(y_1,\dots,y_{12})$. **Parámetro:** $\theta\in\mathbb R$, error medio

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
$$\Phi\left(\frac{-0.02023}{\tau_0}\right)=0.25\;\Rightarrow\;\tau_0=\frac{0.02023}{0.6744898}=0.029993$$
+ Partimos de la función completa
$$\ap{f(\theta)=\frac{1}{\sqrt{2\pi\cdot 8.9958\times10^{-4}}}\exp\left\{-\frac{(\theta-0)^2}{2\cdot 8.9958\times10^{-4}}\right\}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \exp\left\{-\frac{(\theta-0)^2}{2\cdot 8.9958\times10^{-4}}\right\}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud
$$\po{f(\theta\mid\y)}\propto\ap{\exp\left\{-\tfrac{(\theta-\mu_0)^2}{2\tau_0^2}\right\}}\;\ve{\exp\left\{-\tfrac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Se desarrollan los cuadrados y se tacha lo que no tiene $\theta$
$$\po{\propto\exp\left\{-\tfrac12\left[\theta^2\left(\tfrac{1}{\tau_0^2}+\tfrac{n}{\sigma^2}\right)-2\theta\left(\tfrac{\mu_0}{\tau_0^2}+\tfrac{n\bar y}{\sigma^2}\right)\right]\right\}}$$
+ Se completa el cuadrado (se suma y se resta $\mu_n^2$, que no tiene $\theta$): es el núcleo de una normal
$$\po{\propto\exp\left\{-\frac{(\theta-\mu_n)^2}{2\tau_n^2}\right\}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal N(\mu_n,\tau_n^2),\quad \tau_n^2=\left(\frac1{\tau_0^2}+\frac{n}{\sigma^2}\right)^{-1},\;\;\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)}$$
+ Identificamos las partes: $\ap{\mu_0=0,\ \tau_0^2=8.9958\times10^{-4}}$, $\ve{n=12,\ \bar y=-0.006167}$, $\fu{\sigma^2=6.2500\times10^{-4}}$
+ Reemplazamos
$$\tau_n^2=\left(\frac{1}{\ap{8.9958\times10^{-4}}}+\frac{\ve{12}}{\fu{6.2500\times10^{-4}}}\right)^{-1}=4.9233\times10^{-5}$$
$$\mu_n=4.9233\times10^{-5}\left(0+\frac{\ve{12\cdot(-0.0061667)}}{\fu{6.2500\times10^{-4}}}\right)=-0.0058292$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{1}{\sqrt{2\pi\cdot4.9233\times10^{-5}}}\exp\left\{-\frac{(\theta+0.0058292)^2}{2\cdot4.9233\times10^{-5}}\right\}}$$
:::

⚠️ **Error en la hoja (a):** dice $\mu_{12}=-0.05829174$, pero el cálculo da $-0.005829174$: le falta un cero después del punto. La varianza y las respuestas de b y c sí salen con $-0.005829174$.

:::paso p Paso 5. Probabilidad posterior
? que el error medio esté **fuera** de 0 ± 0.01.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta<-0.01\mid\y)+\Pr(\theta>0.01\mid\y)}$$
+ Sumamos las dos colas en R
```r
y <- c(0.024,-0.032,-0.038,-0.022,-0.047,0.025,0.038,-0.031,0.026,0.015,-0.018,-0.014)  # cambia: los datos
sigma2 <- 0.025^2; n <- length(y)  # cambia: varianza conocida
mu.0 <- 0  # cambia: simétrica respecto de cero
tau2.0 <- (0.02023/qnorm(0.75))^2  # cambia: del primer cuartil, sin redondear
mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
pnorm(-0.01, mean = mu.n, sd = sqrt(tau2.n)) + 1 - pnorm(0.01, mean = mu.n, sd = sqrt(tau2.n))  # cambia: fuera de 0 ± 0.01
#> [1] 0.2881518
```
```python
import numpy as np
from scipy import stats
y = [0.024,-0.032,-0.038,-0.022,-0.047,0.025,0.038,-0.031,0.026,0.015,-0.018,-0.014]
sigma2 = 0.025**2; n = len(y)   # varianza conocida
mu_0 = 0   # simétrica respecto de cero
tau2_0 = (0.02023/stats.norm.ppf(0.75))**2   # del primer cuartil, sin redondear
mu_n = (mu_0/tau2_0 + n*np.mean(y)/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
de = np.sqrt(tau2_n)
print((stats.norm.cdf(-0.01, mu_n, de) + 1 - stats.norm.cdf(0.01, mu_n, de)).round(7))
#> 0.2881518
```
+ Queda
$$\boxed{\po{\Pr(\theta<-0.01\mid\y)+\Pr(\theta>0.01\mid\y)}=0.2881518}$$
:::

:::paso r Paso 6. Predictiva posterior
? el error de **una** nueva determinación.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_{-\infty}^{\infty}\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Fundamental de lo nuevo
$$\fu{\tilde y\mid\theta\sim\mathcal N(\theta,\sigma^2)}$$
+ Reemplazamos las dos normales en la integral (sin constantes)
$$\pr{f(\tilde y\mid\y)}\propto\int_{-\infty}^{\infty}\fu{e^{-(\tilde y-\theta)^2/(2\sigma^2)}}\;\po{e^{-(\theta-\mu_n)^2/(2\tau_n^2)}}\,d\theta$$
+ Se completa el cuadrado en $\theta$, con $\hat\theta=\dfrac{\tilde y/\sigma^2+\mu_n/\tau_n^2}{1/\sigma^2+1/\tau_n^2}$, y se separa lo que no tiene $\theta$
$$\frac{(\tilde y-\theta)^2}{\sigma^2}+\frac{(\theta-\mu_n)^2}{\tau_n^2}=\left(\tfrac1{\sigma^2}+\tfrac1{\tau_n^2}\right)(\theta-\hat\theta)^2+\frac{(\tilde y-\mu_n)^2}{\sigma^2+\tau_n^2}$$
+ La integral en $\theta$ es una constante (núcleo normal) y se tacha. Queda el núcleo de una normal
$$\pr{f(\tilde y\mid\y)\propto\exp\left\{-\frac{(\tilde y-\mu_n)^2}{2(\sigma^2+\tau_n^2)}\right\}}$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal N(\mu_n,\;\tau_n^2+\sigma^2)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\frac{1}{\sqrt{2\pi\cdot6.7423\times10^{-4}}}\exp\left\{-\frac{(\tilde y+0.0058292)^2}{2\cdot6.7423\times10^{-4}}\right\}}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(-0.01<\tilde y<0.01\mid\y)}$$
+ En R, `pnorm` recibe la **desviación**
```r
pnorm(0.01, mean = mu.n, sd = sqrt(tau2.n + sigma2)) - pnorm(-0.01, mean = mu.n, sd = sqrt(tau2.n + sigma2))  # cambia: lo que se pide
#> [1] 0.2927467
```
```python
de = np.sqrt(tau2_n + sigma2)
print((stats.norm.cdf(0.01, mu_n, de) - stats.norm.cdf(-0.01, mu_n, de)).round(7))
#> 0.2927467
```
+ Queda
$$\boxed{\pr{\Pr(-0.01<\tilde y<0.01\mid\y)}=0.2927467}$$
:::

### 6. Pregunta 6: materia orgánica en el aire

> **Enunciado**
>
> En un estudio de contaminación del aire realizado en una estación experimental, de 12 muestras diferentes de aire se obtuvieron los siguientes montos de materia orgánica suspendida soluble en benceno (en microorganismos por metro cúbico): 2.212 1.839 3.152 2.608 2.456 2.747 · 2.913 1.265 2.346 2.333 1.909 2.333.
>
> Suponga que el monto de materia orgánica suspendida soluble en benceno tiene distribución normal con media 2 microorganismos por metro cúbico y varianza desconocida, cuya distribución a priori es $\chi^2$ inv esc$(\nu_0=2,\sigma_0^2=4)$.
>
> **a.** Hallar la distribución posterior para la varianza.
>
> **b.** Calcular la probabilidad posterior que la desviación estándar sea menor de 1.2 microorganismos por metro cúbico.
>
> **c.** Obtener la probabilidad que en una nueva muestra de aire el monto de materia orgánica suspendida soluble en benceno sea mayor de 2.5 microorganismos por metro cúbico. Usar la función `pst(q = , mu = theta, sigma = ` $\sigma_n$ `, nu = ` $\nu_n$ `)` de la librería `LaplacesDemon`.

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
```python
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
# Ejemplo 8: normal con media conocida
y = np.array([499.75, 500.42, 500.20, 500.16, 500.26, 500.18, 500.06, 500.10, 500.28, 499.85,
              500.27, 499.75, 499.81, 499.95])
n = len(y); theta = 500
v0, sigma2_0 = 4, 0.025
vn = v0 + n
sigma2_n = (v0*sigma2_0 + ((y - theta)**2).sum())/vn
print(vn, sigma2_n.round(8))

# Probabilidad posterior
print(chi2inv(vn, sigma2_n).sf(0.05).round(7))

# Otras funciones importantes
# t escalada:  stats.t.cdf(q, nu, mu, sigma)
#> 18 0.04405556
#> 0.3976826
```
:::

> **💡 Pistas**
>
> - La media es conocida: se desconoce la varianza.
> - La conjugada es la chi-cuadrado inversa escalada.
> - Calcula la suma de cuadrados respecto de la media **conocida**, no de la muestral.
> - Al final reconoce la forma $\left[1+\frac{1}{\nu}\left(\frac{x-\mu}{\sigma}\right)^2\right]^{-(\nu+1)/2}$: es una t de Student con $\nu$ grados de libertad, centro $\mu$ y escala $\sigma^2$.

**Solución**

**Variable:** $y$: monto de materia orgánica, $y\in\mathbb R$ por el modelo normal. $\underline{y}=(y_1,\dots,y_{12})$. **Parámetro:** $\sigma^2>0$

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
y <- c(2.212,1.839,3.152,2.608,2.456,2.747,2.913,1.265,2.346,2.333,1.909,2.333)  # cambia: los datos
n <- length(y)
theta <- 2; v0 <- 2; sigma2.0 <- 4  # cambia: media conocida y priori
vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + sum((y - theta)^2))/vn
library(extraDistr)
pinvchisq(1.2^2, nu = vn, tau = sigma2.n)  # cambia: se pide «menor», sin 1 -; desviación al cuadrado
#> [1] 0.8609911
```
```python
import numpy as np
from scipy import stats
y = np.array([2.212,1.839,3.152,2.608,2.456,2.747,2.913,1.265,2.346,2.333,1.909,2.333])
n = len(y)
theta = 2; v0 = 2; sigma2_0 = 4   # media conocida y priori
vn = v0 + n
sigma2_n = (v0*sigma2_0 + ((y - theta)**2).sum())/vn
# la chi-cuadrado inversa escalada es una gamma inversa(vn/2, vn*sigma2_n/2)
print(stats.invgamma.cdf(1.2**2, vn/2, scale=vn*sigma2_n/2).round(7))
#> 0.8609911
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
```python
print((1 - stats.t.cdf(2.5, df=vn, loc=theta, scale=np.sqrt(sigma2_n))).round(7))   # predictiva t
#> 0.3007357
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>2.5\mid\y)}=0.3007357}$$
:::

### 7. Pregunta 7: longitud de tornillos

> **Enunciado**
>
> Una máquina produce tornillos cuya longitud tiene distribución normal con media 5 centímetros. La variabilidad en la longitud de los tornillos puede tener un impacto significativo en la calidad, el funcionamiento y los costos de producción. Por lo tanto, es fundamental implementar medidas de control para garantizar que los tornillos se fabriquen dentro de las tolerancias especificadas. Se toma una muestra aleatoria de 12 tornillos y se mide su longitud, obteniéndose los siguientes resultados: 4.990 5.018 4.991 4.995 5.022 4.997 · 4.995 5.009 4.972 4.991 5.004 5.022.
>
> Suponga que la distribución a priori para $\sigma^2\sim\chi^2$ inv esc$(\nu_0=2,\sigma_0^2=0.065)$.
>
> **a.** Calcular la probabilidad posterior de que desviación estándar de la longitud de los tornillos sea menor de 0.1 centímetros.
>
> **b.** Si se elige al azar un nuevo tornillo, ¿cuál es la probabilidad que tenga una longitud mayor de 5.05 centímetros?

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
```python
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
# Ejemplo 8: normal con media conocida
y = np.array([499.75, 500.42, 500.20, 500.16, 500.26, 500.18, 500.06, 500.10, 500.28, 499.85,
              500.27, 499.75, 499.81, 499.95])
n = len(y); theta = 500
v0, sigma2_0 = 4, 0.025
vn = v0 + n
sigma2_n = (v0*sigma2_0 + ((y - theta)**2).sum())/vn
print(vn, sigma2_n.round(8))

# Probabilidad posterior
print(chi2inv(vn, sigma2_n).sf(0.05).round(7))

# Otras funciones importantes
# t escalada:  stats.t.cdf(q, nu, mu, sigma)
#> 18 0.04405556
#> 0.3976826
```
:::

> **💡 Pistas**
>
> - La media es conocida: se desconoce la varianza.
> - La conjugada es la chi-cuadrado inversa escalada.
> - Calcula la suma de cuadrados respecto de la media **conocida**, no de la muestral.
> - Al final reconoce la forma $\left[1+\frac{1}{\nu}\left(\frac{x-\mu}{\sigma}\right)^2\right]^{-(\nu+1)/2}$: es una t de Student con $\nu$ grados de libertad, centro $\mu$ y escala $\sigma^2$.

**Solución**

**Variable:** $y$: longitud de un tornillo (cm), $y\in\mathbb R$ por el modelo normal. $\underline{y}=(y_1,\dots,y_{12})$. **Parámetro:** $\sigma^2>0$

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
y <- c(4.990,5.018,4.991,4.995,5.022,4.997,4.995,5.009,4.972,4.991,5.004,5.022)  # cambia: los datos
n <- length(y)
theta <- 5; v0 <- 2; sigma2.0 <- 0.065  # cambia: media conocida y priori
vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + sum((y - theta)^2))/vn
library(extraDistr)
pinvchisq(0.1^2, nu = vn, tau = sigma2.n)  # cambia: se pide «menor», sin 1 -; desviación al cuadrado
#> [1] 0.5069865
```
```python
import numpy as np
from scipy import stats
y = np.array([4.990,5.018,4.991,4.995,5.022,4.997,4.995,5.009,4.972,4.991,5.004,5.022])
n = len(y)
theta = 5; v0 = 2; sigma2_0 = 0.065   # media conocida y priori
vn = v0 + n
sigma2_n = (v0*sigma2_0 + ((y - theta)**2).sum())/vn
# la chi-cuadrado inversa escalada es una gamma inversa(vn/2, vn*sigma2_n/2)
print(stats.invgamma.cdf(0.1**2, vn/2, scale=vn*sigma2_n/2).round(7))
#> 0.5069865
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
```python
print((1 - stats.t.cdf(5.05, df=vn, loc=theta, scale=np.sqrt(sigma2_n))).round(7))   # predictiva t
#> 0.3076454
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>5.05\mid\y)}=0.3076454}$$
:::

### 8. Pregunta 8: glóbulos rojos

> **Enunciado**
>
> En un laboratorio clínico, un tecnólogo médico está analizando muestras de sangre para estudiar la concentración de glóbulos rojos en pacientes con sospecha de anemia. Para ello, utiliza un microscopio y divide cada muestra en pequeños cuadrantes de observación de igual tamaño. Se sabe por estudios previos que el número de glóbulos rojos observados en cada cuadrante sigue una distribución de Poisson con parámetro desconocido $\theta$, el cual representa la tasa promedio de glóbulos rojos por cuadrante. Los resultados obtenidos en una muestra de 8 cuadrantes se presentan a continuación: 3 0 1 2 1 3 2 1.
>
> Suponiendo que la distribución a priori para $\theta\sim\mathcal G(\alpha=12,\beta=5)$.
>
> **a.** Obtener la distribución posterior para $\theta$.
>
> **b.** Calcular la probabilidad posterior de que la tasa promedio de glóbulos rojos por cuadrante sea mayor a 2.
>
> **c.** ¿Cuál es la probabilidad de que el número de glóbulos rojos, en un nuevo cuadrante de sangre, sea menor que 2?
>
> **d.** ¿Cuál es la probabilidad que el número promedio de glóbulos rojos, en una nueva muestra de 10 cuadrantes de sangre, sea mayor de 1.2?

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
```python
from scipy import stats
# Ejemplo 9: Poisson con priori gamma
y = [1, 0, 2, 0, 0, 0, 1, 0, 0, 0]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(alpha_n, beta_n)

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(1, alpha_n, scale=1/beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.nbinom.cdf(2, alpha_n, beta_n/(1 + beta_n)).round(7))
#> 6 11
#> 0.9624802
#> 0.9764601
```
:::

> **💡 Pistas**
>
> - Son conteos: fundamental Poisson.
> - La priori Gamma es conjugada.
> - Para lo nuevo sale una binomial negativa; con una suma de m, la tasa es βₙ/m.

**Solución**

**Variable:** $y$: glóbulos rojos en un cuadrante, $y=0,1,2,\dots$ $\underline{y}=(y_1,\dots,y_8)$. **Parámetro:** $\theta>0$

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
alpha <- 12  # cambia: la priori
beta <- 5  # cambia: la priori
alpha.n <- alpha + suma.y
beta.n <- beta + n
1 - pgamma(2, shape = alpha.n, rate = beta.n)  # cambia: «mayor que»
#> [1] 0.3959266
```
```python
from scipy import stats
y = [3,0,1,2,1,3,2,1]; n = len(y); suma_y = sum(y)
alpha = 12; beta = 5
alpha_n = alpha + suma_y
beta_n = beta + n
print((1 - stats.gamma.cdf(2, alpha_n, scale=1/beta_n)).round(7))   # scale = 1/tasa
#> 0.3959266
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
```python
print(stats.nbinom.cdf(1, alpha_n, beta_n/(1 + beta_n)).round(7))   # menos de 2 es hasta 1
#> 0.4368371
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y<2\mid\y)=\Pr(\tilde y\le1\mid\y)}=0.4368371}$$
:::

:::paso r Paso 8. Predictiva posterior
? el **promedio** de 10 cuadrantes nuevos: se trabaja con la suma, y promedio > 1.2 equivale a suma > 12. La diapositiva solo da el caso de una observación: se deduce.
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
$$\pr{\Pr(\tilde y/10>1.2\mid\y)=\Pr(\tilde y>12\mid\y)}$$
+ En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)
```r
m <- 10  # cambia: promedio > 1.2 es suma > 12, y beta.n se divide entre m
1 - pnbinom(12, size = alpha.n, prob = (beta.n/m)/(1 + beta.n/m))  # cambia: lo que se pide
#> [1] 0.8837152
```
```python
m = 10   # promedio > 1.2 es suma > 12
print((1 - stats.nbinom.cdf(12, alpha_n, (beta_n/m)/(1 + beta_n/m))).round(7))
#> 0.8837152
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y/10>1.2\mid\y)=\Pr(\tilde y>12\mid\y)}=0.8837152}$$
:::

### 9. Pregunta 9: malezas en trigo

> **Enunciado**
>
> Un grupo de agrónomos está estudiando la presencia de malezas invasoras en cultivos de trigo en una determinada región agrícola. Las malezas compiten con el trigo por recursos esenciales como luz, agua y nutrientes, afectando el rendimiento del cultivo. Se sabe que el número de malezas invasoras por metro cuadrado sigue un modelo de Poisson con parámetro $\lambda$. Se seleccionan al azar 8 cuadrantes de un metro cuadrado en las parcelas de trigo, obteniendo un total de 167 malezas invasoras. A partir de estudios previos en la misma región, los agrónomos creen que el número promedio de malezas invasoras por metro cuadrado sigue una distribución a priori conjugada con parámetro $\alpha=12$ con una media igual a 3.
>
> **a.** Calcular la probabilidad posterior de que el número promedio de malezas por metro cuadrado sea mayor a 14.
>
> **b.** Suponga que la semana siguiente se examinará un nuevo cuadrante de un metro cuadrado, elegido al azar. Calcular la probabilidad de encontrar menos de 16 malezas invasoras.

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
```python
from scipy import stats
# Ejemplo 9: Poisson con priori gamma
y = [1, 0, 2, 0, 0, 0, 1, 0, 0, 0]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(alpha_n, beta_n)

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(1, alpha_n, scale=1/beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.nbinom.cdf(2, alpha_n, beta_n/(1 + beta_n)).round(7))
#> 6 11
#> 0.9624802
#> 0.9764601
```
:::

> **💡 Pistas**
>
> - Halla β con la media de la Gamma.
> - Son conteos: fundamental Poisson.
> - La priori Gamma es conjugada.
> - Para lo nuevo sale una binomial negativa; con una suma de m, la tasa es βₙ/m.

**Solución**

**Variable:** $y$: malezas en un m², $y=0,1,2,\dots$ $\underline{y}=(y_1,\dots,y_8)$. **Parámetro:** $\lambda>0$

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
alpha <- 12  # cambia: la priori
beta <- alpha/3  # cambia: sale de la media 3
alpha.n <- alpha + suma.y
beta.n <- beta + n
1 - pgamma(14, shape = alpha.n, rate = beta.n)  # cambia: lo que se pide
#> [1] 0.7923503
```
```python
from scipy import stats
n = 8; suma_y = 167
alpha = 12
beta = alpha/3   # sale de la media 3
alpha_n = alpha + suma_y
beta_n = beta + n
print((1 - stats.gamma.cdf(14, alpha_n, scale=1/beta_n)).round(7))   # scale = 1/tasa
#> 0.7923503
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
pnbinom(15, size = alpha.n, prob = beta.n/(1 + beta.n))  # cambia: lo que se pide
#> [1] 0.5763454
```
```python
print(stats.nbinom.cdf(15, alpha_n, beta_n/(1 + beta_n)).round(7))
#> 0.5763454
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y<16\mid\y)=\Pr(\tilde y\le15\mid\y)}=0.5763454}$$
:::

### 10. Pregunta 10: partículas PM2.5

> **Enunciado**
>
> Una agencia de monitoreo ambiental evalúa la calidad del aire en una zona urbana con alto tráfico vehicular. Como indicador, se mide el número de partículas contaminantes finas (PM2.5) por unidad de volumen de aire en distintos puntos de la ciudad. Para el análisis se toma una muestra de 10 puntos de monitoreo, seleccionados aleatoriamente durante un mismo periodo de tiempo, obteniéndose los siguientes valores: 2 1 0 3 2 1 2 1 0 3.
>
> Se asume que el número de partículas por unidad de volumen sigue una distribución de Poisson con parámetro $\theta$, que representa la tasa promedio de contaminación. Con base en estudios previos en zonas similares, se asume que la tasa sigue una distribución a priori conjugada con parámetro $\alpha=10$ y variancia 0.625.
>
> **a.** Obtener la distribución posterior para $\theta$.
>
> **b.** ¿Cuál es la probabilidad de que el número de partículas contaminantes, en un nuevo punto de monitoreo, sea menor que 3?
>
> **c.** ¿Cuál es la probabilidad de que el número total de partículas contaminantes, en una nueva muestra de 10 puntos de monitoreo, sea mayor que 15?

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
```python
from scipy import stats
# Ejemplo 9: Poisson con priori gamma
y = [1, 0, 2, 0, 0, 0, 1, 0, 0, 0]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(alpha_n, beta_n)

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(1, alpha_n, scale=1/beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.nbinom.cdf(2, alpha_n, beta_n/(1 + beta_n)).round(7))
#> 6 11
#> 0.9624802
#> 0.9764601
```
:::

> **💡 Pistas**
>
> - Halla β con la varianza de la Gamma.
> - Son conteos: fundamental Poisson.
> - La priori Gamma es conjugada.
> - Para lo nuevo sale una binomial negativa; con una suma de m, la tasa es βₙ/m.

**Solución**

**Variable:** $y$: partículas en un punto, $y=0,1,2,\dots$ $\underline{y}=(y_1,\dots,y_{10})$. **Parámetro:** $\theta>0$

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
$$Var(\theta)=\frac{\alpha}{\beta^2}\;\Rightarrow\;0.625=\frac{10}{\beta^2}\;\Rightarrow\;\beta^2=16\;\Rightarrow\;\beta=4$$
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
alpha <- 10  # cambia: la priori
beta <- sqrt(alpha/0.625)  # cambia: sale de la varianza
alpha.n <- alpha + suma.y
beta.n <- beta + n
pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))  # cambia: lo que se pide
#> [1] 0.7326198
```
```python
import numpy as np
from scipy import stats
y = [2,1,0,3,2,1,2,1,0,3]; n = len(y); suma_y = sum(y)
alpha = 10
beta = np.sqrt(alpha/0.625)   # sale de la varianza
alpha_n = alpha + suma_y
beta_n = beta + n
print(stats.nbinom.cdf(2, alpha_n, beta_n/(1 + beta_n)).round(7))
#> 0.7326198
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y<3\mid\y)=\Pr(\tilde y\le2\mid\y)}=0.7326198}$$
:::

:::paso r Paso 7. Predictiva posterior
? el **total** en 10 puntos nuevos. La diapositiva solo da el caso de una observación: se deduce.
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
$$\pr{\Pr(\tilde y>15\mid\y)}$$
+ En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)
```r
m <- 10  # cambia: total de m puntos, beta.n se divide entre m
1 - pnbinom(15, size = alpha.n, prob = (beta.n/m)/(1 + beta.n/m))  # cambia: lo que se pide
#> [1] 0.6426958
```
```python
m = 10   # total de m puntos
print((1 - stats.nbinom.cdf(15, alpha_n, (beta_n/m)/(1 + beta_n/m))).round(7))
#> 0.6426958
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>15\mid\y)}=0.6426958}$$
:::

### 11. Pregunta 11: duración de baterías

> **Enunciado**
>
> La duración de un modelo de batería tiene una distribución exponencial con parámetro $\lambda$ cuya distribución a priori es $\lambda\sim\mathcal G(\alpha=8,\beta=4)$. En una muestra de 10 baterías se registraron las siguientes duraciones (en miles de horas): 5.3 4.8 5.5 4.7 5.2 5.0 4.6 5.1 4.9 5.4.
>
> **a.** Hallar la distribución posterior para $\lambda$.
>
> **b.** Obtener la probabilidad posterior de que el parámetro se encuentre entre 0.2 y 0.4.
>
> **c.** Calcular la probabilidad que la duración de una nueva batería sea mayor de 6000 horas. Considerar que si $\tilde y=\tilde y_i$ y se define $\tilde w=\tilde y+\beta_n$, entonces $\tilde w\mid\y\sim\mathcal{PA}(\alpha_n,\beta_n)$. Usar la función `ppareto(q, a = ` $\alpha_n$ `, b = ` $\beta_n$ `)` de la librería `extraDistr`.
>
> **d.** ¿Cuál es la probabilidad que la duración total, obtenida en una nueva muestra de 5 baterías, se encuentre entre 15000 y 35000 horas? Considerar que si $\tilde y=\sum_{i=1}^m\tilde y_i$ y se define $\tilde w=\frac{\alpha_n}{m\beta_n}\tilde y$, entonces $\tilde w\mid\y\sim\mathcal F(2m,2\alpha_n)$. Usar la función `pf(q, df1 = ` $2m$ `, df2 = ` $2\alpha_n$ `)`. También se puede considerar que si $\tilde z=\frac{\tilde y}{\beta_n}$, entonces $\tilde z\mid\y\sim\mathcal{BP}(m,\alpha_n)$ (beta prime). Usar la función `pbetapr(q, shape1 = ` $m$ `, shape2 = ` $\alpha_n$ `)` de la librería `extraDistr`.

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
```python
from scipy import stats
# Ejemplo 10: exponencial con priori gamma
y = [0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007]
n = len(y)
alpha, beta = 45, 5
alpha_n = alpha + n
beta_n = beta + sum(y)
print(alpha_n, round(beta_n, 6))

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(10, alpha_n, scale=1/beta_n).round(7))

# Pareto:      stats.pareto.cdf(q, a, scale=b)
# beta prima:  stats.betaprime.cdf(q, shape1, shape2)
# F:           stats.f.cdf(q, df1, df2)
#> 55 6.066
#> 0.7832084
```
:::

> **💡 Pistas**
>
> - Son tiempos: fundamental exponencial con tasa.
> - La priori Gamma es conjugada: n a la forma, Σy a la tasa.
> - Una observación nueva lleva a una Pareto; una suma, a una F.
> - Ojo con las unidades: los datos están en miles de horas.

**Solución**

**Variable:** $y$: duración de una batería (miles de horas), $y>0$. $\underline{y}=(y_1,\dots,y_{10})$. **Parámetro:** $\lambda>0$, la tasa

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
alpha <- 8  # cambia: la priori
beta <- 4  # cambia: la priori
alpha.n <- alpha + n
beta.n <- beta + sum(y)
pgamma(0.4, shape = alpha.n, rate = beta.n) - pgamma(0.2, shape = alpha.n, rate = beta.n)  # cambia: un intervalo
#> [1] 0.7904942
```
```python
from scipy import stats
y = [5.3,4.8,5.5,4.7,5.2,5.0,4.6,5.1,4.9,5.4]; n = len(y)
alpha = 8; beta = 4
alpha_n = alpha + n
beta_n = beta + sum(y)
print((stats.gamma.cdf(0.4, alpha_n, scale=1/beta_n) - stats.gamma.cdf(0.2, alpha_n, scale=1/beta_n)).round(7))   # scale = 1/tasa
#> 0.7904942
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
```python
print(stats.lomax.sf(6, alpha_n, scale=beta_n).round(7))   # Pareto corrida al cero: aquí q es el valor de y
#> 0.152595
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>6\mid\y)=\left(\frac{\beta_n}{6+\beta_n}\right)^{\alpha_n}}=0.152595}$$
:::

:::paso r Paso 8. Predictiva de la suma
? la duración **total** de 5 observaciones nuevas. Ni la beta prima ni la F están en las diapositivas: se deducen.
+ La suma de exponenciales es Gamma
$$\fu{\tilde y=\sum_{i=1}^{5}\tilde y_i\mid\lambda\sim\mathcal G(5,\lambda)}$$
+ Planteamos la integral contra la posterior
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{\lambda^{5}}{\Gamma(5)}\tilde y^{5-1}e^{-\lambda\tilde y}}\,\po{\frac{54.5^{18}}{\Gamma(18)}\lambda^{18-1}e^{-54.5\lambda}}\,d\lambda$$
+ Se juntan las potencias de $\lambda$: núcleo de una Gamma$(23,\,54.5+\tilde y)$, cuya integral vale $\Gamma(23)/(54.5+\tilde y)^{23}$
$$\pr{f(\tilde y\mid\y)=\frac{\Gamma(23)}{\Gamma(5)\Gamma(18)}\frac{54.5^{18}\,\tilde y^{5-1}}{(54.5+\tilde y)^{23}}}$$
+ Con $u=\tilde y/54.5$ (así $d\tilde y=54.5\,du$) se van las potencias de 54.5
$$f(u\mid\y)=\frac{\Gamma(23)}{\Gamma(5)\Gamma(18)}\,u^{5-1}(1+u)^{-23}$$
+ Es una **beta prima**$(5,\,18)$: por eso el profesor usa `pbetapr`
+ Cambiando además $\tilde w=\dfrac{18\,u}{5}$, es decir $u=\dfrac{10}{36}\tilde w$ y $du=\dfrac{10}{36}d\tilde w$
$$f(\tilde w\mid\y)=\frac{\Gamma(23)}{\Gamma(5)\Gamma(18)}\left(\frac{10}{36}\right)^{5}\tilde w^{5-1}\left(1+\frac{10}{36}\tilde w\right)^{-23}$$
+ Es la densidad de una F con $10$ y $36$ grados de libertad, la de `pf`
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
```python
import numpy as np
m = 5; a, b = 15, 35
print(np.diff(stats.betaprime.cdf([a, b], m, alpha_n, scale=beta_n)).round(7))
w = alpha_n * np.array([a, b]) / (m * beta_n)
print(np.diff(stats.f.cdf(w, 2*m, 2*alpha_n)).round(7))   # lo mismo con la F
#> [0.4367966]
#> [0.4367966]
```
+ Queda
$$\boxed{\pr{\Pr(15<\tilde y<35\mid\y)}=0.4367966}$$
:::

La hoja da 0.4367967; con más cifras es 0.43679665, así que solo cambia el redondeo de la última.

### 12. Pregunta 12: lámparas de proyector

> **Enunciado**
>
> En el área de mantenimiento y gestión de equipos audiovisuales de una universidad, se desea estudiar la vida útil de las lámparas de los proyectores de cañón, ya que su reemplazo implica costos económicos y posibles interrupciones en las actividades académicas. Estudios previos sugieren que el tiempo de duración (en años) de este tipo de lámparas puede modelarse adecuadamente mediante una distribución exponencial. Los resultados obtenidos en una muestra de cinco proyectores se muestran a continuación: 4.5, 4.2, 3.8, 4.3 y 3.9. Suponga que la distribución a priori es conjugada con media dos y varianza uno.
>
> **a.** Hallar la distribución posterior y sus parámetros. Calcule la probabilidad posterior de que la tasa de fallas por año de las lámparas sea mayor de 0.5.
>
> **b.** Calcular la probabilidad que la duración de una nueva lámpara de proyector sea mayor de 4 años.
>
> **c.** ¿Cuál es la probabilidad que la duración total, obtenida en una nueva muestra de 8 lámparas de proyector de cañón, se encuentre entre 30 y 45 años?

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
```python
from scipy import stats
# Ejemplo 10: exponencial con priori gamma
y = [0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007]
n = len(y)
alpha, beta = 45, 5
alpha_n = alpha + n
beta_n = beta + sum(y)
print(alpha_n, round(beta_n, 6))

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(10, alpha_n, scale=1/beta_n).round(7))

# Pareto:      stats.pareto.cdf(q, a, scale=b)
# beta prima:  stats.betaprime.cdf(q, shape1, shape2)
# F:           stats.f.cdf(q, df1, df2)
#> 55 6.066
#> 0.7832084
```
:::

> **💡 Pistas**
>
> - Con la media y la varianza salen α y β.
> - Son tiempos: fundamental exponencial con tasa.
> - La priori Gamma es conjugada: n a la forma, Σy a la tasa.
> - Una observación nueva lleva a una Pareto; una suma, a una F.

**Solución**

**Variable:** $y$: duración de una lámpara (años), $y>0$. $\underline{y}=(y_1,\dots,y_5)$. **Parámetro:** $\lambda>0$, tasa de fallas (la hoja no le pone letra)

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
beta <- 2  # cambia: la priori
alpha.n <- alpha + n
beta.n <- beta + sum(y)
1 - pgamma(0.5, shape = alpha.n, rate = beta.n)  # cambia: lo que se pide
#> [1] 0.2023829
```
```python
from scipy import stats
y = [4.5,4.2,3.8,4.3,3.9]; n = len(y)
alpha = 4; beta = 2
alpha_n = alpha + n
beta_n = beta + sum(y)
print((1 - stats.gamma.cdf(0.5, alpha_n, scale=1/beta_n)).round(7))   # scale = 1/tasa
#> 0.2023829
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
```python
print(stats.lomax.sf(4, alpha_n, scale=beta_n).round(7))   # Pareto corrida al cero: aquí q es el valor de y
#> 0.2320766
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>4\mid\y)=\left(\frac{\beta_n}{4+\beta_n}\right)^{\alpha_n}}=0.2320766}$$
:::

:::paso r Paso 8. Predictiva de la suma
? la duración **total** de 8 observaciones nuevas. Ni la beta prima ni la F están en las diapositivas: se deducen.
+ La suma de exponenciales es Gamma
$$\fu{\tilde y=\sum_{i=1}^{8}\tilde y_i\mid\lambda\sim\mathcal G(8,\lambda)}$$
+ Planteamos la integral contra la posterior
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{\lambda^{8}}{\Gamma(8)}\tilde y^{8-1}e^{-\lambda\tilde y}}\,\po{\frac{22.7^{9}}{\Gamma(9)}\lambda^{9-1}e^{-22.7\lambda}}\,d\lambda$$
+ Se juntan las potencias de $\lambda$: núcleo de una Gamma$(17,\,22.7+\tilde y)$, cuya integral vale $\Gamma(17)/(22.7+\tilde y)^{17}$
$$\pr{f(\tilde y\mid\y)=\frac{\Gamma(17)}{\Gamma(8)\Gamma(9)}\frac{22.7^{9}\,\tilde y^{8-1}}{(22.7+\tilde y)^{17}}}$$
+ Con $u=\tilde y/22.7$ (así $d\tilde y=22.7\,du$) se van las potencias de 22.7
$$f(u\mid\y)=\frac{\Gamma(17)}{\Gamma(8)\Gamma(9)}\,u^{8-1}(1+u)^{-17}$$
+ Es una **beta prima**$(8,\,9)$: por eso el profesor usa `pbetapr`
+ Cambiando además $\tilde w=\dfrac{9\,u}{8}$, es decir $u=\dfrac{16}{18}\tilde w$ y $du=\dfrac{16}{18}d\tilde w$
$$f(\tilde w\mid\y)=\frac{\Gamma(17)}{\Gamma(8)\Gamma(9)}\left(\frac{16}{18}\right)^{8}\tilde w^{8-1}\left(1+\frac{16}{18}\tilde w\right)^{-17}$$
+ Es la densidad de una F con $16$ y $18$ grados de libertad, la de `pf`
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
```python
import numpy as np
m = 8; a, b = 30, 45
print(np.diff(stats.betaprime.cdf([a, b], m, alpha_n, scale=beta_n)).round(7))
w = alpha_n * np.array([a, b]) / (m * beta_n)
print(np.diff(stats.f.cdf(w, 2*m, 2*alpha_n)).round(7))   # lo mismo con la F
#> [0.1559056]
#> [0.1559056]
```
+ Queda
$$\boxed{\pr{\Pr(30<\tilde y<45\mid\y)}=0.1559056}$$
:::

### 13. Pregunta 13: tamaño de muestra

> **Enunciado**
>
> El tiempo de vida de un foco fabricado por un cierto proceso tiene una distribución exponencial con parámetro $\theta$. Suponga que la distribución a priori para $\theta$ es gamma con coeficiente de variación 0.5. Se selecciona una muestra aleatoria de focos y se mide el tiempo de vida de cada uno de sus elementos. Si se desea que el coeficiente de variación posterior de $\theta$ sea reducido a 0.1, ¿cuántos focos deben conformar la muestra seleccionada?

:::dist
Fundamental @ E @ y\mid\theta @ \theta
A priori+E @ G @ \theta @ \alpha @ \beta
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
```
```python
from scipy import stats
# Ejemplo 10: exponencial con priori gamma
y = [0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007]
n = len(y)
alpha, beta = 45, 5
alpha_n = alpha + n
beta_n = beta + sum(y)
print(alpha_n, round(beta_n, 6))

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(10, alpha_n, scale=1/beta_n).round(7))
#> 55 6.066
#> 0.7832084
```
:::

> **💡 Pistas**
>
> - El coeficiente de variación es desviación entre media.
> - En la Gamma solo depende de la forma.
> - Desarrolla la posterior: la exponencial suma n a la forma.

**Solución**

**Variable:** $y$: tiempo de vida de un foco, $y>0$. $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\theta>0$. **Incógnita:** $n$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Se suman los exponentes. Queda
$$\boxed{\ve{L(\theta\mid\y)=\theta^{n}e^{-\theta\sum y_i}}}$$
:::

:::paso a Paso 3. Dist. a priori y su coeficiente de variación
? hallar α.
+ Partimos de la Gamma, sin constantes
$$\ap{f(\theta)\propto\theta^{\alpha-1}e^{-\beta\theta}}$$
+ El coeficiente de variación es la desviación entre la media
$$CV=\frac{\sqrt{Var(\theta)}}{E[\theta]}=\frac{\sqrt{\alpha/\beta^2}}{\alpha/\beta}$$
+ Tachamos β, que se cancela
$$CV=\frac{\sqrt{\alpha}/\cancel{\beta}}{\alpha/\cancel{\beta}}=\frac{1}{\sqrt\alpha}$$
+ Reemplazamos y queda
$$\ap{0.5=\frac1{\sqrt\alpha}\;\Rightarrow\;\sqrt\alpha=2\;\Rightarrow\;\alpha=4}$$
:::

:::paso p Paso 4. Dist. posterior y su coeficiente de variación
? hallar n.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}e^{-\beta\theta}}\;\ve{\theta^{n}e^{-\theta\sum y_i}}=\theta^{(\alpha+n)-1}e^{-(\beta+\sum y_i)\theta}$$
+ Es el núcleo de una Gamma
$$\po{\theta\mid\y\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}$$
+ La misma fórmula del coeficiente, con la forma posterior
$$\po{CV=\frac{1}{\sqrt{\alpha+n}}}$$
+ Reemplazamos
$$0.1=\frac{1}{\sqrt{4+n}}\;\Rightarrow\;\sqrt{4+n}=10\;\Rightarrow\;4+n=100$$
+ Queda (no depende de los datos observados ni de β)
$$\boxed{n=96\text{ focos}}$$
:::

### 14. Pregunta 14: predictiva de la suma y del promedio (normal)

> **Enunciado**
>
> Suponga que $\y=(y_1,\cdots,y_n)$ es una muestra aleatoria de la distribución normal$(\theta,\sigma^2)$, donde $\sigma^2$ es un valor conocido, y que $\theta\sim\mathcal N(\mu_0,\tau_0^2)$.
>
> **a.** Hallar la distribución predictiva posterior para la suma en una muestra de $m$ observaciones.
>
> **b.** Hallar la distribución predictiva posterior para la media en una muestra de $m$ observaciones.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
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
```python
import numpy as np
from scipy import stats
# Ejemplo 7: normal con varianza conocida
y = np.array([3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9])
sigma2 = 25; n = len(y)
mu_0, tau2_0 = 0, 100
mu_n = (mu_0/tau2_0 + n*y.mean()/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(mu_n.round(6), round(tau2_n, 6))

# Probabilidad posterior
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n)).round(7))

# Probabilidad predictiva posterior: se suma la varianza del dato nuevo
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n + sigma2)).round(7))
#> -3.721212 3.030303
#> 0.9837284
#> 0.7589294
```
:::

> **💡 Pistas**
>
> - La posterior es la de siempre.
> - Cambia la fundamental de lo nuevo: suma de normales independientes.
> - En la integral, completa el cuadrado en θ: lo que sobra es el núcleo de ỹ.
> - Ninguno de los dos casos está en las diapositivas: se deducen.

**Solución**

**Variable:** $y\in\mathbb R$, $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\theta\in\mathbb R$, con $\sigma^2$ conocida. **Lo nuevo:** $\tilde y$, la suma (o el promedio) de $m$ observaciones

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de la normal con $\sigma^2$ conocida
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Se suman los exponentes. Queda
$$\boxed{\ve{L(\theta\mid\y)\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos.
+ Partimos de la normal del enunciado, sin constantes
$$\ap{f(\theta)\propto\exp\left\{-\frac{(\theta-\mu_0)^2}{2\tau_0^2}\right\}}$$
:::

:::paso p Paso 4. Dist. posterior
? lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud
$$\po{f(\theta\mid\y)}\propto\ap{\exp\left\{-\tfrac{(\theta-\mu_0)^2}{2\tau_0^2}\right\}}\;\ve{\exp\left\{-\tfrac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Se desarrollan los cuadrados y se tacha lo que no tiene $\theta$
$$\po{\propto\exp\left\{-\tfrac12\left[\theta^2\left(\tfrac{1}{\tau_0^2}+\tfrac{n}{\sigma^2}\right)-2\theta\left(\tfrac{\mu_0}{\tau_0^2}+\tfrac{n\bar y}{\sigma^2}\right)\right]\right\}}$$
+ Se completa el cuadrado (se suma y se resta $\mu_n^2$, que no tiene $\theta$): es el núcleo de una normal
$$\po{\propto\exp\left\{-\frac{(\theta-\mu_n)^2}{2\tau_n^2}\right\}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal N(\mu_n,\tau_n^2)}$$
+ Con
$$\tau_n^2=\left(\frac1{\tau_0^2}+\frac n{\sigma^2}\right)^{-1},\qquad\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)$$
:::

:::paso f Paso 5 (a). Fundamental de la suma
? cómo se comporta la suma dado θ.
+ Partimos de la suma de normales independientes
$$\fu{\tilde y=\sum_{i=1}^m\tilde y_i\mid\theta\sim\mathcal N(m\theta,\;m\sigma^2)}$$
:::

:::paso r Paso 6 (a). Predictiva de la suma
? quitar θ. No está en las diapositivas (solo dan una observación): se deduce.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Fundamental de lo nuevo: la suma de $m$ normales
$$\fu{\tilde y\mid\theta\sim\mathcal N(m\theta,\;m\sigma^2)}$$
+ Reemplazamos las dos normales (sin constantes)
$$\pr{f(\tilde y\mid\y)}\propto\int\fu{e^{-(\tilde y-m\theta)^2/(2m\sigma^2)}}\;\po{e^{-(\theta-\mu_n)^2/(2\tau_n^2)}}\,d\theta$$
+ Se escribe $(\tilde y-m\theta)^2/(m\sigma^2)=(\theta-\tilde y/m)^2/(\sigma^2/m)$
+ Se completa el cuadrado en $\theta$, con $\hat\theta=\dfrac{\tilde y/\sigma^2+\mu_n/\tau_n^2}{m/\sigma^2+1/\tau_n^2}$
$$\frac{(\theta-\tilde y/m)^2}{\sigma^2/m}+\frac{(\theta-\mu_n)^2}{\tau_n^2}=\left(\tfrac{m}{\sigma^2}+\tfrac1{\tau_n^2}\right)(\theta-\hat\theta)^2+\frac{(\tilde y/m-\mu_n)^2}{\sigma^2/m+\tau_n^2}$$
+ La integral en $\theta$ es constante (núcleo normal) y se tacha. En lo que queda se multiplica arriba y abajo por $m^2$
$$\pr{f(\tilde y\mid\y)\propto\exp\left\{-\frac{(\tilde y-m\mu_n)^2}{2(m\sigma^2+m^2\tau_n^2)}\right\}}$$
+ Queda
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal N(m\mu_n,\;m^2\tau_n^2+m\sigma^2)}}$$
:::

:::paso r Paso 7 (b). Predictiva del promedio
? la misma, dividida entre m.
+ Partimos del cambio de variable
$$\bar{\tilde y}=\tilde y/m$$
+ Una normal dividida entre una constante sigue siendo normal: la media se divide entre m y la varianza entre m²
$$E=\frac{m\mu_n}{m},\qquad Var=\frac{m^2\tau_n^2+m\sigma^2}{m^2}$$
+ Queda
$$\boxed{\pr{\bar{\tilde y}\mid\y\sim\mathcal N\left(\mu_n,\;\tau_n^2+\frac{\sigma^2}{m}\right)}}\;\;\blacksquare$$
:::

### 15. Pregunta 15: predictiva con varianza desconocida

> **Enunciado**
>
> Suponga que $\y=(y_1,\cdots,y_n)$ es una muestra aleatoria de la distribución normal$(\theta,\sigma^2)$, donde $\theta$ es un valor conocido, y que $\sigma^2\sim\chi^2$ inversa escalada$(\nu_0,\sigma_0^2)$.
>
> **a.** Hallar la distribución predictiva posterior para una nueva observación.
>
> **b.** Hallar la distribución predictiva posterior para la suma en una muestra de $m$ nuevas observaciones.

:::dist
Fundamental @ N @ y\mid\sigma^2 @ \theta @ \sigma^2
A priori @ CI @ \sigma^2 @ \nu_0 @ \sigma_0^2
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
```python
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
# Ejemplo 8: normal con media conocida
y = np.array([499.75, 500.42, 500.20, 500.16, 500.26, 500.18, 500.06, 500.10, 500.28, 499.85,
              500.27, 499.75, 499.81, 499.95])
n = len(y); theta = 500
v0, sigma2_0 = 4, 0.025
vn = v0 + n
sigma2_n = (v0*sigma2_0 + ((y - theta)**2).sum())/vn
print(vn, sigma2_n.round(8))

# Probabilidad posterior
print(chi2inv(vn, sigma2_n).sf(0.05).round(7))
#> 18 0.04405556
#> 0.3976826
```
:::

> **💡 Pistas**
>
> - La posterior es chi-cuadrado inversa.
> - Dentro de la integral queda otra chi-cuadrado inversa.
> - Para la suma cambian la media y la varianza de la fundamental.
> - Al final reconoce la forma $\left[1+\frac{1}{\nu}\left(\frac{x-\mu}{\sigma}\right)^2\right]^{-(\nu+1)/2}$: es una t de Student con $\nu$ grados de libertad, centro $\mu$ y escala $\sigma^2$.

**Solución**

**Variable:** $y\in\mathbb R$, $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\sigma^2>0$, con $\theta$ conocida. **Lo nuevo:** $\tilde y\in\mathbb R$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de la normal con $\theta$ conocida; $\sigma^2$ no se tacha
$$\fu{f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\sigma^2$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\sigma^2\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \sigma^2)}$$
+ Cada dato aporta $(\sigma^2)^{-1/2}$ y se suman los exponentes. Queda
$$\boxed{\ve{L(\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\sigma^2$ antes de ver los datos.
+ Partimos de la $\chi^2$ inversa escalada, sin constantes
$$\ap{f(\sigma^2)\propto(\sigma^2)^{-(\nu_0/2+1)}\exp\left\{-\frac{\nu_0\sigma_0^2}{2\sigma^2}\right\}}$$
:::

:::paso p Paso 4. Dist. posterior
? lo que se sabe de $\sigma^2$ después de los datos.
+ Partimos de priori × verosimilitud
$$\po{f(\sigma^2\mid\y)}\propto\ap{(\sigma^2)^{-(\nu_0/2+1)}e^{-\nu_0\sigma_0^2/(2\sigma^2)}}\;\ve{(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}}$$
+ Se juntan las bases iguales: es el núcleo de una chi-cuadrado inversa
$$\po{=(\sigma^2)^{-\left(\frac{\nu_0+n}{2}+1\right)}\exp\left\{-\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Queda
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(\nu_n,\sigma_n^2)}$$
+ Con
$$\nu_n=\nu_0+n,\qquad\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_n}$$
+ Solo la parte con σ²
$$\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(\nu_n/2+1)}e^{-\nu_n\sigma_n^2/(2\sigma^2)}}$$
:::

:::paso r Paso 5 (a). Predictiva de una observación
? quitar σ². El resultado no está en las diapositivas: se deduce (la función de la t sí está en Gelman).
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
+ Es el núcleo de una t con $\nu_n$ grados de libertad. Queda
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal T_{\nu_n}(\theta,\;\sigma_n^2)}}$$
:::

:::paso r Paso 6 (b). Predictiva de la suma
? cambiar la fundamental de lo nuevo. Tampoco está en las diapositivas: se deduce.
+ Partimos de la suma de normales independientes
$$\fu{\tilde y=\sum_{i=1}^m\tilde y_i\mid\sigma^2\sim\mathcal N(m\theta,\;m\sigma^2)}$$
+ Reemplazamos en la integral ($m$ es constante y sale)
$$\pr{f(\tilde y\mid\y)}\propto\int_0^\infty\fu{(\sigma^2)^{-1/2}e^{-(\tilde y-m\theta)^2/(2m\sigma^2)}}\,\po{(\sigma^2)^{-(\nu_n/2+1)}e^{-\nu_n\sigma_n^2/(2\sigma^2)}}\,d\sigma^2$$
+ Juntamos las bases iguales
$$\int_0^\infty(\sigma^2)^{-\left(\frac{\nu_n+1}{2}+1\right)}\exp\left\{-\frac{(\tilde y-m\theta)^2/m+\nu_n\sigma_n^2}{2\sigma^2}\right\}d\sigma^2$$
+ Es el mismo núcleo de una inversa: la integral vale
$$\Gamma\left(\tfrac{\nu_n+1}{2}\right)\left[\frac{(\tilde y-m\theta)^2/m+\nu_n\sigma_n^2}{2}\right]^{-\frac{\nu_n+1}{2}}$$
+ Sacamos $\nu_n\sigma_n^2$ del corchete y tachamos lo que no depende de $\tilde y$
$$\pr{f(\tilde y\mid\y)}\propto\left[1+\frac{1}{\nu_n}\frac{(\tilde y-m\theta)^2}{m\sigma_n^2}\right]^{-\frac{\nu_n+1}{2}}$$
+ Queda
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal T_{\nu_n}(m\theta,\;m\sigma_n^2)}}\;\;\blacksquare$$
:::

### 16. Pregunta 16: prioris de Jeffreys

> **Enunciado**
>
> Hallar la distribución a priori no informativa de Jeffreys para el parámetro de las siguientes distribuciones:
>
> **a.** $y\mid\theta\sim\mathcal B(\theta)$
>
> **b.** $y\mid\theta\sim\mathcal P(\theta)$
>
> **c.** $y\mid\mu\sim\mathcal N(\mu,\sigma^2)$, con $\sigma^2$ valor conocido.
>
> **d.** $y\mid\sigma^2\sim\mathcal N(\mu,\sigma^2)$, con $\mu$ valor conocido.
>
> **e.** $y\mid\lambda\sim\mathcal E(\lambda)$
>
> **f.** $y\mid\alpha$ tiene distribución Maxwell cuya función de densidad es: $f(y\mid\alpha)=\sqrt{\dfrac2\pi}\,\alpha^{3/2}y^2\exp\left\{-\dfrac{\alpha y^2}{2}\right\}$, $y>0$.

:::dist
= Priori de Jeffreys (diapositivas) @ f(\theta)\propto[J(\theta)]^{1/2}
= Información de Fisher (diapositivas) @ J(\theta)=-E\left[\frac{d^2}{d\theta^2}\log f(y\mid\theta)\,\Big|\,\theta\right]
a+E @ B @ y\mid\theta @ \theta
b+E @ P @ y\mid\theta @ \theta
c+E @ N @ y\mid\mu @ \mu @ \sigma^2
d+E @ N @ y\mid\sigma^2 @ \mu @ \sigma^2
e @ E @ y\mid\lambda @ \lambda
= f. Maxwell (la del enunciado) @ \begin{gathered}f(y\mid\alpha)=\sqrt{\frac2\pi}\,\alpha^{3/2}y^2\exp\left\{-\frac{\alpha y^2}{2}\right\}\\y>0\end{gathered}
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
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
# Ejemplo 11: posterior con la priori de Jeffreys
n, suma_y = 15, 9
alpha, beta = 1/2, 1/2
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(alpha_n, beta_n)

# triplot: priori, verosimilitud y posterior juntas
t = np.linspace(0.001, 0.999, 500)
for a, b, nombre in [(alpha, beta, 'a priori'), (suma_y + 1, n - suma_y + 1, 'verosimilitud'), (alpha_n, beta_n, 'posterior')]:
    plt.plot(t, stats.beta.pdf(t, a, b), label=nombre)
plt.legend(); plt.show()

# Probabilidad predictiva posterior
print(stats.betabinom.pmf(2, 5, alpha_n, beta_n).round(7))
#> 9.5 6.5
#> 0.222168
```
:::

> **💡 Pistas**
>
> - La receta: log f, derivar dos veces, J = −E, y raíz.
> - Al derivar, todo lo que no tiene el parámetro desaparece.
> - Al final reemplaza E[y] por su valor en cada modelo.

**Solución**

**Variable:** en cada inciso, $y$ es una sola observación, con el dominio que se indica en su fundamental.

**Receta:** $f(y\mid\theta)\to\log f\to\dfrac{d^2}{d\theta^2}\to J(\theta)=-E[\cdot]\to f(\theta)\propto\sqrt{J(\theta)}$

:::paso a Paso (a). Bernoulli
? $\ap{f(\theta)\propto\sqrt{J(\theta)}}$
+ Partimos de la fundamental
$$\fu{f(y\mid\theta)=\theta^y(1-\theta)^{1-y}},\qquad y\in\{0,1\}$$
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
Es el núcleo de una $\mathcal{BE}(\frac12,\frac12)$: **propia**, porque su integral es finita, $B(\frac12,\frac12)=\pi$.
:::

:::paso a Paso (b). Poisson
? $\ap{f(\theta)\propto\sqrt{J(\theta)}}$
+ Partimos de la fundamental
$$\fu{f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}},\qquad y=0,1,2,\dots$$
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
Es **impropia**: $\int_0^\infty\theta^{-1/2}d\theta=\infty$. Sirve porque la posterior sí es una densidad.
:::

:::paso a Paso (c). Normal, media
? $\ap{f(\mu)\propto\sqrt{J(\mu)}}$
+ Partimos de la fundamental
$$\fu{f(y\mid\mu)=\frac{1}{\sqrt{2\pi\sigma^2}}e^{-(y-\mu)^2/(2\sigma^2)}},\qquad y\in\mathbb R$$
+ Logaritmo
$$\log f=\text{cte}-\frac{(y-\mu)^2}{2\sigma^2}$$
+ Primera derivada
$$\frac{y-\mu}{\sigma^2}$$
+ Segunda derivada
$$-\frac1{\sigma^2}$$
+ Información de Fisher: $J=-E[\text{segunda derivada}]$
$$J=-E\left[-\frac1{\sigma^2}\right]=\frac1{\sigma^2}\text{ (no depende de }\mu)$$
+ Queda (la raíz de J, sin constantes)
$$\boxed{\ap{f(\mu)\propto 1}}$$
Es **impropia**: $\int_{-\infty}^\infty1\,d\mu=\infty$. Sirve porque la posterior sí es una densidad.
:::

:::paso a Paso (d). Normal, varianza
? $\ap{f(\sigma^2)\propto\sqrt{J(\sigma^2)}}$
+ Partimos de la fundamental
$$\fu{f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi}}(\sigma^2)^{-1/2}e^{-(y-\mu)^2/(2\sigma^2)}},\qquad y\in\mathbb R$$
+ Logaritmo
$$\log f=\text{cte}-\tfrac12\log\sigma^2-\frac{(y-\mu)^2}{2\sigma^2}$$
+ Primera derivada
$$-\frac{1}{2\sigma^2}+\frac{(y-\mu)^2}{2(\sigma^2)^2}$$
+ Segunda derivada
$$\frac{1}{2(\sigma^2)^2}-\frac{(y-\mu)^2}{(\sigma^2)^3}$$
+ Información de Fisher: $J=-E[\text{segunda derivada}]$
$$E[(y-\mu)^2]=\sigma^2\Rightarrow J=-\frac1{2\sigma^4}+\frac{\sigma^2}{\sigma^6}=\frac1{2\sigma^4}$$
+ Queda (la raíz de J, sin constantes)
$$\boxed{\ap{f(\sigma^2)\propto \sigma^{-2}}}$$
Es **impropia**: $\int_0^\infty\frac{1}{\sigma^2}\,d\sigma^2=\infty$. Sirve porque la posterior sí es una densidad.
:::

:::paso a Paso (e). Exponencial
? $\ap{f(\lambda)\propto\sqrt{J(\lambda)}}$
+ Partimos de la fundamental
$$\fu{f(y\mid\lambda)=\lambda e^{-\lambda y}},\qquad y>0$$
+ Logaritmo
$$\log f=\log\lambda-\lambda y$$
+ Primera derivada
$$\frac1\lambda-y$$
+ Segunda derivada
$$-\frac1{\lambda^2}$$
+ Información de Fisher: $J=-E[\text{segunda derivada}]$
$$J=-E\left[-\frac1{\lambda^2}\right]=\frac1{\lambda^2}\text{ (no aparece }y)$$
+ Queda (la raíz de J, sin constantes)
$$\boxed{\ap{f(\lambda)\propto \lambda^{-1}}}$$
Es **impropia**: $\int_0^\infty\lambda^{-1}d\lambda=\infty$. Sirve porque la posterior sí es una densidad.
:::

:::paso a Paso (f). Maxwell
? $\ap{f(\alpha)\propto\sqrt{J(\alpha)}}$
+ Partimos de la fundamental
$$\fu{f(y\mid\alpha)=\sqrt{\frac2\pi}\,\alpha^{3/2}y^2e^{-\alpha y^2/2}},\qquad y>0$$
+ Logaritmo
$$\log f=\text{cte}+\tfrac32\log\alpha-\frac{\alpha y^2}{2}$$
+ Primera derivada
$$\frac{3}{2\alpha}-\frac{y^2}{2}$$
+ Segunda derivada
$$-\frac{3}{2\alpha^2}$$
+ Información de Fisher: $J=-E[\text{segunda derivada}]$
$$J=-E\left[-\frac{3}{2\alpha^2}\right]=\frac3{2\alpha^2}\text{ (no aparece }y)$$
+ Queda (la raíz de J, sin constantes)
$$\boxed{\ap{f(\alpha)\propto \alpha^{-1}}}$$
Es **impropia**: $\int_0^\infty\alpha^{-1}d\alpha=\infty$. Sirve porque la posterior sí es una densidad.
:::

### 17. Pregunta 17: Jeffreys para Rayleigh

> **Enunciado**
>
> Hallar la distribución a priori no informativa de Jeffreys para $\theta$ cuando la distribución fundamental es Rayleigh: $f(y\mid\theta)=\dfrac{1}{\theta^2}\,y\exp\left\{-\dfrac{y^2}{2\theta^2}\right\}$, $y>0$.
>
> Sugerencia: Si $w=y^2$, entonces $w\mid\theta$ tiene distribución exponencial.

:::dist
= Priori de Jeffreys (diapositivas) @ f(\theta)\propto[J(\theta)]^{1/2}
= Información de Fisher (diapositivas) @ J(\theta)=-E\left[\frac{d^2}{d\theta^2}\log f(y\mid\theta)\,\Big|\,\theta\right]
= Rayleigh (la del enunciado) @ \begin{gathered}f(y\mid\theta)=\frac{1}{\theta^2}\,y\exp\left\{-\frac{y^2}{2\theta^2}\right\}\\y>0\end{gathered}
Exponencial de tasa λ (por la sugerencia)+E @ E @ w @ \lambda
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
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
# Ejemplo 11: posterior con la priori de Jeffreys
n, suma_y = 15, 9
alpha, beta = 1/2, 1/2
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(alpha_n, beta_n)

# triplot: priori, verosimilitud y posterior juntas
t = np.linspace(0.001, 0.999, 500)
for a, b, nombre in [(alpha, beta, 'a priori'), (suma_y + 1, n - suma_y + 1, 'verosimilitud'), (alpha_n, beta_n, 'posterior')]:
    plt.plot(t, stats.beta.pdf(t, a, b), label=nombre)
plt.legend(); plt.show()

# Probabilidad predictiva posterior
print(stats.betabinom.pmf(2, 5, alpha_n, beta_n).round(7))
#> 9.5 6.5
#> 0.222168
```
:::

> **💡 Pistas**
>
> - Misma receta de siempre.
> - Vas a necesitar E[y²].
> - Haz el cambio w = y² y reconoce la tasa de la exponencial: su media es 1/tasa.

**Solución**

**Variable:** $y>0$, de distribución Rayleigh. **Parámetro:** $\theta>0$

:::paso f Paso 1. Cambio de variable
? hallar E[y²].
+ Partimos del cambio
$$w=y^2,\quad y=\sqrt w,\quad\left|\frac{dy}{dw}\right|=\frac1{2\sqrt w}$$
+ Reemplazamos y tachamos
$$f(w\mid\theta)=\fu{\frac{\cancel{\sqrt w}}{\theta^2}e^{-w/(2\theta^2)}}\cdot\frac{1}{2\cancel{\sqrt w}}$$
+ Queda una exponencial de tasa $1/(2\theta^2)$, cuya media es la inversa de la tasa
$$\fu{w\mid\theta\sim\mathcal E\left(\tfrac1{2\theta^2}\right)}\;\Rightarrow\;E[y^2]=2\theta^2$$
:::

:::paso a Paso 2. Información y priori
? $\ap{f(\theta)\propto\sqrt{J(\theta)}}$
+ Partimos de la fundamental
$$\fu{f(y\mid\theta)=\theta^{-2}\,y\,e^{-y^2/(2\theta^2)}},\qquad y>0$$
+ Logaritmo
$$\log f=-2\log\theta+\log y-\frac{y^2}{2\theta^2}$$
+ Primera derivada
$$-\frac{2}{\theta}+\frac{y^2}{\theta^3}$$
+ Segunda derivada
$$\frac{2}{\theta^2}-\frac{3y^2}{\theta^4}$$
+ Información de Fisher: $J=-E[\text{segunda derivada}]$
$$J=-\frac2{\theta^2}+\frac{3E[y^2]}{\theta^4}=-\frac2{\theta^2}+\frac{3\cdot2\theta^2}{\theta^4}=\frac{4}{\theta^2}$$
+ Queda (la raíz de J, sin constantes)
$$\boxed{\ap{f(\theta)\propto \theta^{-1}}}$$
Es **impropia**: $\int_0^\infty\theta^{-1}d\theta=\infty$. Sirve porque la posterior sí es una densidad.
:::

### 18. Pregunta 18: defectos en tela sin información previa

> **Enunciado**
>
> Suponga que el número de defectos por metro cuadrado de tela tiene distribución de Poisson con parámetro $\theta$. Nada es conocido a priori sobre $\theta$ por lo que se considera apropiado usar una distribución no informativa de Jeffreys. Los resultados obtenidos en una muestra se presentan a continuación: 2, 1, 0, 0, 3, 2, 1.
>
> **a.** Hallar la distribución posterior para $\theta$.
>
> **b.** ¿Cuál es la probabilidad posterior de que el número promedio de defectos por metro cuadrado de tela sea mayor de uno?

:::dist
= Priori de Jeffreys (diapositivas) @ f(\theta)\propto[J(\theta)]^{1/2}
= Información de Fisher (diapositivas) @ J(\theta)=-E\left[\frac{d^2}{d\theta^2}\log f(y\mid\theta)\,\Big|\,\theta\right]
Fundamental+E @ P @ y\mid\theta @ \theta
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
```python
from scipy import stats
# Ejemplo 11: posterior con la priori de Jeffreys
n, suma_y = 15, 9
alpha, beta = 1/2, 1/2
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(alpha_n, beta_n)

# Probabilidad predictiva posterior
print(stats.betabinom.pmf(2, 5, alpha_n, beta_n).round(7))

# Ejemplo 9: Poisson con priori gamma
y = [1, 0, 2, 0, 0, 0, 1, 0, 0, 0]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(alpha_n, beta_n)

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(1, alpha_n, scale=1/beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.nbinom.cdf(2, alpha_n, beta_n/(1 + beta_n)).round(7))
#> 9.5 6.5
#> 0.222168
#> 6 11
#> 0.9624802
#> 0.9764601
```
:::

> **💡 Pistas**
>
> - Halla la priori de Jeffreys de la Poisson: log, dos derivadas, J y raíz.
> - No es una distribución propia, pero la posterior sí.
> - Multiplica y lee la Gamma.

**Solución**

**Variable:** $y$: defectos en un m², $y=0,1,2,\dots$ $\underline{y}=(y_1,\dots,y_7)$, $\sum y_i=9$. **Parámetro:** $\theta>0$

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
$$\ve{L(\theta\mid\y)}=\frac{\theta^{\sum y_i}e^{-n\theta}}{\prod y_i!}$$
+ Tachamos $\prod y_i!$ (no depende de $\theta$) e identificamos $n=7$, $\sum y_i=9$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{9}e^{-7\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori de Jeffreys
? una priori sin información (la misma de la pregunta 16b).
+ Partimos del logaritmo de la fundamental
$$\log f=y\log\theta-\theta-\cancel{\log y!}$$
+ Primera y segunda derivada
$$\frac{y}{\theta}-1,\qquad-\frac{y}{\theta^2}$$
+ Información de Fisher, con $E[y\mid\theta]=\theta$
$$J(\theta)=-E\left[-\frac{y}{\theta^2}\right]=\frac{\theta}{\theta^2}=\frac1\theta$$
+ La raíz de J. Queda
$$\boxed{\ap{f(\theta)\propto\theta^{-1/2}}}$$
Es **impropia**: $\int_0^\infty\theta^{-1/2}d\theta=\infty$.
:::

:::paso p Paso 4 (a). Dist. posterior
? $\po{f(\theta\mid\y)}$
+ Partimos de Bayes
$$\po{f(\theta\mid\y)}\propto\ve{L(\theta\mid\y)}\,\ap{f(\theta)}$$
+ Reemplazamos y juntamos
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{9}e^{-7\theta}}\cdot\ap{\theta^{-1/2}}=\theta^{8.5}e^{-7\theta}$$
+ Comparamos con $\theta^{a-1}e^{-b\theta}$: $a-1=8.5$ y $b=7$. Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal G(9.5,\;7)}}$$
+ Con su función completa (ya es propia)
$$\po{f(\theta\mid\y)=\frac{7^{9.5}}{\Gamma(9.5)}\theta^{8.5}e^{-7\theta}}$$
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
1 - pgamma(1, shape = alpha.n, rate = beta.n)  # cambia: lo que se pide
#> [1] 0.7836913
```
```python
from scipy import stats
alpha = 0.5; beta = 0   # Jeffreys de Poisson
n = 7; suma_y = 9
alpha_n = alpha + suma_y
beta_n = beta + n
print((1 - stats.gamma.cdf(1, alpha_n, scale=1/beta_n)).round(7))
#> 0.7836913
```
+ Queda
$$\boxed{\po{\Pr(\theta>1\mid\y)}=0.7836913}$$
:::

### 19. Pregunta 19: media posterior en Poisson

> **Enunciado**
>
> Suponga que se toma una muestra aleatoria de tamaño $n$ desde la distribución $\mathcal P(\theta)$ y que la distribución a priori de $\theta$ es gamma$(\alpha,\beta)$. Demostrar que la media posterior siempre se encuentra entre la media a priori y el estimador de máxima verosimilitud para $\theta$.
>
> Sugerencia: Considerar que $E[\theta\mid\y]=wE[\theta]+(1-w)\hat\theta$, siendo $\hat\theta$ el estimador de máxima verosimilitud. Hallar $w$ y verificar que $0\lt w\lt1$.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
A priori+E @ G @ \theta @ \alpha @ \beta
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
```python
from scipy import stats
# Ejemplo 9: Poisson con priori gamma
y = [1, 0, 2, 0, 0, 0, 1, 0, 0, 0]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(alpha_n, beta_n)

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(1, alpha_n, scale=1/beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.nbinom.cdf(2, alpha_n, beta_n/(1 + beta_n)).round(7))
#> 6 11
#> 0.9624802
#> 0.9764601
```
:::

> **💡 Pistas**
>
> - Halla tres cosas: el estimador clásico, la media a priori y la media posterior.
> - Un promedio ponderado siempre está entre los dos valores.
> - Multiplica y divide por lo que te falta para que aparezcan la media a priori y el estimador.

**Solución**

**Variable:** $y=0,1,2,\dots$, $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\theta>0$

**Idea:** escribir la media posterior como $w\,E[\theta]+(1-w)\,\hat\theta$ con $0<w<1$: un promedio ponderado siempre queda entre los dos.

:::paso v Paso 1. Verosimilitud y estimador de máxima verosimilitud
? $\hat\theta$, lo que dicen los datos solos.
+ Partimos de la fundamental
$$\fu{f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}},\qquad y=0,1,2,\dots$$
+ Se multiplica sobre toda la muestra
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid\theta)}\ve{\propto\theta^{\sum y_i}e^{-n\theta}}$$
+ Se toma el logaritmo
$$\ell(\theta)=\textstyle\sum y_i\log\theta-n\theta$$
+ Se deriva y se iguala a cero
$$\frac{\sum y_i}{\theta}-n=0\;\Rightarrow\;\theta=\frac{\sum y_i}{n}$$
+ Es un máximo: la segunda derivada es $-\sum y_i/\theta^2\lt0$. Queda
$$\ve{\hat\theta=\bar y}$$
:::

:::paso a Paso 2. Media a priori
? lo que se esperaba antes de los datos.
+ Partimos de la priori, sin constantes
$$\ap{f(\theta)\propto\theta^{\alpha-1}e^{-\beta\theta}}$$
+ Su media
$$\ap{E[\theta]=\frac\alpha\beta}$$
:::

:::paso p Paso 3. Media posterior
? la media después de los datos.
+ Partimos de priori × verosimilitud y juntamos las bases iguales
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}e^{-\beta\theta}}\;\ve{\theta^{\sum y_i}e^{-n\theta}}=\theta^{(\alpha+\sum y_i)-1}e^{-(\beta+n)\theta}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}$$
+ Su media
$$\po{E[\theta\mid\y]=\frac{\alpha+\sum y_i}{\beta+n}}$$
:::

:::paso p Paso 4. Separar en dos pesos
? ver el promedio ponderado.
+ Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo
$$\frac{\alpha+\sum y_i}{\beta+n}=\underbrace{\frac{\beta}{\beta+n}}_{w}\ap{\frac\alpha\beta}+\underbrace{\frac{n}{\beta+n}}_{1-w}\ve{\bar y}$$
+ Los dos pesos son positivos y suman 1 (por eso $0\lt w\lt1$), así que la media posterior queda entre ambos
$$\boxed{\po{E[\theta\mid\y]}=w\,\ap{E[\theta]}+(1-w)\,\ve{\hat\theta},\quad 0<w<1}\;\;\blacksquare$$
:::

### 20. Pregunta 20: media posterior en exponencial

> **Enunciado**
>
> Suponga que se toma una muestra aleatoria de tamaño $n$ desde la distribución $\mathcal E(\theta)$ y que la distribución a priori de $\theta$ es gamma$(\alpha,\beta)$.
>
> **a.** Demostrar que la media posterior siempre se encuentra entre la media a priori y el estimador de máxima verosimilitud para $\theta$.
>
> **b.** Demostrar que la media posterior, cuando se utiliza una distribución a priori no informativa de Jeffreys, es igual al estimador de máxima verosimilitud para $\theta$.

:::dist
Fundamental @ E @ y\mid\theta @ \theta
= Priori de Jeffreys (diapositivas) @ f(\theta)\propto[J(\theta)]^{1/2}
= Información de Fisher (diapositivas) @ J(\theta)=-E\left[\frac{d^2}{d\theta^2}\log f(y\mid\theta)\,\Big|\,\theta\right]
A priori+E @ G @ \theta @ \alpha @ \beta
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
```python
from scipy import stats
# Ejemplo 10: exponencial con priori gamma
y = [0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007]
n = len(y)
alpha, beta = 45, 5
alpha_n = alpha + n
beta_n = beta + sum(y)
print(alpha_n, round(beta_n, 6))

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(10, alpha_n, scale=1/beta_n).round(7))
#> 55 6.066
#> 0.7832084
```
:::

> **💡 Pistas**
>
> - Halla tres cosas: el estimador clásico, la media a priori y la media posterior.
> - Un promedio ponderado siempre está entre los dos valores.
> - Multiplica y divide por lo que te falta para que aparezcan la media a priori y el estimador.

**Solución**

**Variable:** $y>0$, $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\theta>0$

**Idea:** escribir la media posterior como $w\,E[\theta]+(1-w)\,\hat\theta$ con $0<w<1$: un promedio ponderado siempre queda entre los dos.

:::paso v Paso 1. Verosimilitud y estimador de máxima verosimilitud
? $\hat\theta$, lo que dicen los datos solos.
+ Partimos de la fundamental
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0$$
+ Se multiplica sobre toda la muestra
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid\theta)}\ve{=\theta^ne^{-\theta\sum y_i}}$$
+ Se toma el logaritmo
$$\ell(\theta)=n\log\theta-\theta\textstyle\sum y_i$$
+ Se deriva y se iguala a cero
$$\frac{n}{\theta}-\sum y_i=0$$
+ Es un máximo: la segunda derivada es $-n/\theta^2\lt0$. Queda
$$\ve{\hat\theta=\frac{n}{\sum y_i}}$$
:::

:::paso a Paso 2. Media a priori
? lo que se esperaba antes de los datos.
+ Partimos de la priori, sin constantes
$$\ap{f(\theta)\propto\theta^{\alpha-1}e^{-\beta\theta}}$$
+ Su media
$$\ap{E[\theta]=\frac\alpha\beta}$$
:::

:::paso p Paso 3. Media posterior
? la media después de los datos.
+ Partimos de priori × verosimilitud y juntamos las bases iguales
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}e^{-\beta\theta}}\;\ve{\theta^{n}e^{-\theta\sum y_i}}=\theta^{(\alpha+n)-1}e^{-(\beta+\sum y_i)\theta}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}$$
+ Su media
$$\po{E[\theta\mid\y]=\frac{\alpha+n}{\beta+\sum y_i}}$$
:::

:::paso p Paso 4. Separar en dos pesos
? ver el promedio ponderado.
+ Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo
$$\frac{\alpha+n}{\beta+\sum y_i}=\underbrace{\frac{\beta}{\beta+\sum y_i}}_{w}\ap{\frac\alpha\beta}+\underbrace{\frac{\sum y_i}{\beta+\sum y_i}}_{1-w}\ve{\frac{n}{\sum y_i}}$$
+ Los dos pesos son positivos y suman 1 (por eso $0\lt w\lt1$), así que la media posterior queda entre ambos
$$\boxed{\po{E[\theta\mid\y]}=w\,\ap{E[\theta]}+(1-w)\,\ve{\hat\theta},\quad 0<w<1}\;\;\blacksquare$$
:::

:::paso p Paso 5 (b). Con la priori de Jeffreys
? comparar la media posterior con el estimador.
+ Partimos del logaritmo de la fundamental y sus dos derivadas
$$\log f=\log\theta-\theta y,\qquad\frac1\theta-y,\qquad-\frac1{\theta^2}$$
+ Información de Fisher y su raíz
$$J(\theta)=\frac{1}{\theta^2}\;\Rightarrow\;\ap{f(\theta)\propto\theta^{-1}}$$
+ Multiplicamos por la verosimilitud
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{-1}}\;\ve{\theta^{n}e^{-\theta\sum y_i}}=\theta^{n-1}e^{-\theta\sum y_i}$$
+ Es el núcleo de una Gamma (propia, aunque la priori no lo sea)
$$\po{\theta\mid\y\sim\mathcal G(n,\textstyle\sum y_i)}$$
+ Su media es forma entre tasa. Queda
$$\boxed{\po{E[\theta\mid\y]=\frac{n}{\sum y_i}}=\ve{\hat\theta}}\;\;\blacksquare$$
:::

### 21. Pregunta 21: media posterior en Bernoulli

> **Enunciado**
>
> Suponga que se tienen $n$ ensayos independientes de Bernoulli con parámetro $\theta$, cuya distribución es beta$(\alpha,\beta)$. Demostrar que la media posterior de $\theta$ se encuentra entre la media de la distribución a priori y la proporción de éxitos en la muestra.

:::dist
Fundamental @ B @ y\mid\theta @ \theta
A priori+E @ BE @ \theta @ \alpha @ \beta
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
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
# Ejemplo 6: posterior
alpha, beta = 3, 7
n, suma_y = 15, 9
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(alpha_n, beta_n)

# triplot: priori, verosimilitud y posterior juntas
t = np.linspace(0.001, 0.999, 500)
for a, b, nombre in [(alpha, beta, 'a priori'), (suma_y + 1, n - suma_y + 1, 'verosimilitud'), (alpha_n, beta_n, 'posterior')]:
    plt.plot(t, stats.beta.pdf(t, a, b), label=nombre)
plt.legend(); plt.show()

# Probabilidad posterior: sf es 1 - cdf
print(stats.beta.sf(0.6, alpha_n, beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.betabinom.pmf(2, 5, alpha_n, beta_n).round(7))
#> 12 13
#> 0.1142651
#> 0.2988506
```
:::

> **💡 Pistas**
>
> - Halla tres cosas: el estimador clásico, la media a priori y la media posterior.
> - Un promedio ponderado siempre está entre los dos valores.
> - Multiplica y divide por lo que te falta para que aparezcan la media a priori y el estimador.

**Solución**

**Variable:** $y\in\{0,1\}$, $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\theta\in(0,1)$

**Idea:** escribir la media posterior como $w\,E[\theta]+(1-w)\,\hat\theta$ con $0<w<1$: un promedio ponderado siempre queda entre los dos.

:::paso v Paso 1. Verosimilitud y estimador de máxima verosimilitud
? $\hat\theta$, lo que dicen los datos solos.
+ Partimos de la fundamental
$$\fu{f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y\in\{0,1\}$$
+ Se multiplica sobre toda la muestra
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid\theta)}\ve{=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}$$
+ Se toma el logaritmo, con $k=\sum y_i$
$$\ell(\theta)=k\log\theta+(n-k)\log(1-\theta)$$
+ Se deriva y se iguala a cero
$$\frac{k}{\theta}-\frac{n-k}{1-\theta}=0\;\Rightarrow\;k(1-\theta)=(n-k)\theta\;\Rightarrow\;k=n\theta$$
+ Queda la proporción de éxitos en la muestra
$$\ve{\hat\theta=\frac{\sum y_i}{n}=\bar y}$$
:::

:::paso a Paso 2. Media a priori
? lo que se esperaba antes de los datos.
+ Partimos de la priori, sin constantes
$$\ap{f(\theta)\propto\theta^{\alpha-1}(1-\theta)^{\beta-1}}$$
+ Su media
$$\ap{E[\theta]=\frac{\alpha}{\alpha+\beta}}$$
:::

:::paso p Paso 3. Media posterior
? la media después de los datos.
+ Partimos de priori × verosimilitud y juntamos las bases iguales
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}\;\ve{\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}$$
$$=\theta^{(\alpha+\sum y_i)-1}(1-\theta)^{(\beta+n-\sum y_i)-1}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}$$
+ Su media
$$\po{E[\theta\mid\y]=\frac{\alpha+\sum y_i}{(\alpha+\cancel{\sum y_i})+(\beta+n-\cancel{\sum y_i})}=\frac{\alpha+\sum y_i}{\alpha+\beta+n}}$$
:::

:::paso p Paso 4. Separar en dos pesos
? ver el promedio ponderado.
+ Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo
$$\frac{\alpha+\sum y_i}{\alpha+\beta+n}=\underbrace{\frac{\alpha+\beta}{\alpha+\beta+n}}_{w}\ap{\frac{\alpha}{\alpha+\beta}}+\underbrace{\frac{n}{\alpha+\beta+n}}_{1-w}\ve{\bar y}$$
+ Los dos pesos son positivos y suman 1 (por eso $0\lt w\lt1$), así que la media posterior queda entre ambos
$$\boxed{\po{E[\theta\mid\y]}=w\,\ap{E[\theta]}+(1-w)\,\ve{\hat\theta},\quad 0<w<1}\;\;\blacksquare$$
:::

### 22. Pregunta 22: media posterior en la normal

> **Enunciado**
>
> Suponga que se toma una muestra aleatoria de tamaño $n$ desde la distribución $\mathcal N(\theta,\sigma^2)$, con varianza conocida. Demostrar que la media posterior se encuentra entre la media a priori y el estimador de máxima verosimilitud para $\mu$.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
A priori+E @ N @ \theta @ \mu_0 @ \tau_0^2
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
```python
import numpy as np
from scipy import stats
# Ejemplo 7: normal con varianza conocida
y = np.array([3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9])
sigma2 = 25; n = len(y)
mu_0, tau2_0 = 0, 100
mu_n = (mu_0/tau2_0 + n*y.mean()/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(mu_n.round(6), round(tau2_n, 6))

# Probabilidad posterior
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n)).round(7))

# Probabilidad predictiva posterior: se suma la varianza del dato nuevo
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n + sigma2)).round(7))
#> -3.721212 3.030303
#> 0.9837284
#> 0.7589294
```
:::

> **💡 Pistas**
>
> - Halla tres cosas: el estimador clásico, la media a priori y la media posterior.
> - Un promedio ponderado siempre está entre los dos valores.
> - Multiplica y divide por lo que te falta para que aparezcan la media a priori y el estimador.

**Solución**

**Variable:** $y\in\mathbb R$, $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\theta\in\mathbb R$, con $\sigma^2$ conocida

⚠️ **La hoja dice** «estimador de máxima verosimilitud para $\mu$», pero el parámetro de la pregunta es $\theta$. Se entiende que es el mismo: la media de la normal.

**Idea:** escribir la media posterior como $w\,E[\theta]+(1-w)\,\hat\theta$ con $0<w<1$: un promedio ponderado siempre queda entre los dos.

:::paso v Paso 1. Verosimilitud y estimador de máxima verosimilitud
? $\hat\theta$, lo que dicen los datos solos.
+ Partimos de la fundamental
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R$$
+ Se multiplica sobre toda la muestra
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid\theta)}\ve{\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Se deriva el logaritmo y se iguala a cero
$$\frac{\sum(y_i-\theta)}{\sigma^2}=0\;\Rightarrow\;\sum y_i=n\theta$$
+ Es un máximo: la segunda derivada es $-n/\sigma^2\lt0$. Queda
$$\ve{\hat\theta=\bar y}$$
:::

:::paso a Paso 2. Media a priori
? lo que se esperaba antes de los datos.
+ Partimos de la priori, sin constantes
$$\ap{f(\theta)\propto\exp\left\{-\frac{(\theta-\mu_0)^2}{2\tau_0^2}\right\}}$$
+ Su media
$$\ap{E[\theta]=\mu_0}$$
:::

:::paso p Paso 3. Media posterior
? la media después de los datos.
+ Partimos de priori × verosimilitud
$$\po{f(\theta\mid\y)}\propto\ap{\exp\left\{-\tfrac{(\theta-\mu_0)^2}{2\tau_0^2}\right\}}\;\ve{\exp\left\{-\tfrac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Se desarrollan los cuadrados y se tacha lo que no tiene $\theta$
$$\po{\propto\exp\left\{-\tfrac12\left[\theta^2\left(\tfrac{1}{\tau_0^2}+\tfrac{n}{\sigma^2}\right)-2\theta\left(\tfrac{\mu_0}{\tau_0^2}+\tfrac{n\bar y}{\sigma^2}\right)\right]\right\}}$$
+ Al completar el cuadrado, la media es el coeficiente de $2\theta$ entre el de $\theta^2$
+ Queda
$$\po{\theta\mid\y\sim\mathcal N(\mu_n,\tau_n^2)}$$
+ Su media
$$\po{E[\theta\mid\y]=\frac{\mu_0/\tau_0^2+n\bar y/\sigma^2}{1/\tau_0^2+n/\sigma^2}}$$
:::

:::paso p Paso 4. Separar en dos pesos
? ver el promedio ponderado.
+ Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo
$$\mu_n=\underbrace{\frac{1/\tau_0^2}{1/\tau_0^2+n/\sigma^2}}_{w}\ap{\mu_0}+\underbrace{\frac{n/\sigma^2}{1/\tau_0^2+n/\sigma^2}}_{1-w}\ve{\bar y}$$
+ Los dos pesos son positivos y suman 1 (por eso $0\lt w\lt1$), así que la media posterior queda entre ambos
$$\boxed{\po{E[\theta\mid\y]}=w\,\ap{E[\theta]}+(1-w)\,\ve{\hat\theta},\quad 0<w<1}\;\;\blacksquare$$
:::

### 23. Pregunta 23: dato censurado y no censurado

> **Enunciado**
>
> Data censurada y no censurada en el modelo exponencial:
>
> **a.** Suponga que $y\mid\theta$ tiene distribución exponencial con tasa $\theta$ y la distribución a priori para $\theta$ es gamma$(\alpha,\beta)$. Suponga que se observa que $y\ge100$ pero no se conoce el valor exacto. Obtener la distribución posterior de $\theta\mid y\ge100$ en función de $\alpha$ y $\beta$. ¿Cuál es la media y la varianza posterior para $\theta$?
>
> **b.** En la pregunta anterior, suponga que en lugar de $y\ge100$ se observa $y=100$. ¿Cuál es ahora la media y la varianza posterior para $\theta$?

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
```python
from scipy import stats
# Ejemplo 10: exponencial con priori gamma
y = [0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007]
n = len(y)
alpha, beta = 45, 5
alpha_n = alpha + n
beta_n = beta + sum(y)
print(alpha_n, round(beta_n, 6))

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(10, alpha_n, scale=1/beta_n).round(7))
#> 55 6.066
#> 0.7832084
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
$$\ve{L(\theta)}=\Pr(y\ge100\mid\theta)=\int_{100}^\infty\fu{\theta e^{-\theta y}}\,dy=\Big[-e^{-\theta y}\Big]_{100}^{\infty}$$
+ Queda
$$\boxed{\ve{L(\theta)=e^{-100\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes del dato.
+ Partimos de la Gamma del enunciado
$$\ap{f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\theta^{\alpha-1}e^{-\beta\theta}}$$
+ Tachamos la constante. Queda
$$\boxed{\ap{f(\theta)\propto\theta^{\alpha-1}e^{-\beta\theta}}}$$
:::

:::paso p Paso 4 (a). Posterior
? actualizar con y ≥ 100.
+ Partimos de Bayes
$$\po{f(\theta\mid y\ge100)}\propto\ve{e^{-100\theta}}\cdot\ap{\theta^{\alpha-1}e^{-\beta\theta}}$$
+ Juntamos las exponenciales: es el núcleo de una Gamma
$$\po{f(\theta\mid y\ge100)}\propto\theta^{\alpha-1}e^{-(\beta+100)\theta}$$
+ Queda
$$\boxed{\po{\theta\mid y\ge100\sim\mathcal G(\alpha,\;\beta+100)}}$$
+ Media y varianza de la Gamma
$$\po{E=\frac{\alpha}{\beta+100},\qquad Var=\frac{\alpha}{(\beta+100)^2}}$$
:::

:::paso p Paso 5 (b). Posterior con el dato exacto
? actualizar con y = 100.
+ La verosimilitud ahora es la densidad
$$\ve{L(\theta)=\theta e^{-100\theta}}$$
+ Multiplicamos por la priori y juntamos
$$\po{f(\theta\mid y=100)}\propto\ve{\theta e^{-100\theta}}\cdot\ap{\theta^{\alpha-1}e^{-\beta\theta}}=\theta^{(\alpha+1)-1}e^{-(\beta+100)\theta}$$
+ Queda
$$\boxed{\po{\theta\mid y=100\sim\mathcal G(\alpha+1,\;\beta+100)}}$$
+ Media y varianza
$$\po{E=\frac{\alpha+1}{\beta+100},\qquad Var=\frac{\alpha+1}{(\beta+100)^2}}$$
:::

### 24. Pregunta 24: priori de Haldane

> **Enunciado**
>
> Demostrar que si $y\mid\theta\sim\mathcal B(\theta)$, la media posterior de $\theta$ es igual al estimador de máxima verosimilitud cuando se utiliza la distribución a priori de Haldane: $f(\theta)\propto\dfrac{1}{\theta(1-\theta)}$.

:::dist
= Priori de Haldane (la del enunciado) @ \begin{gathered}f(\theta)\propto\frac{1}{\theta(1-\theta)}\\0\lt\theta\lt1\end{gathered}
Fundamental @ B @ y\mid\theta @ \theta
Posterior+E @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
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
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
# Ejemplo 11: posterior con la priori de Jeffreys
n, suma_y = 15, 9
alpha, beta = 1/2, 1/2
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(alpha_n, beta_n)

# triplot: priori, verosimilitud y posterior juntas
t = np.linspace(0.001, 0.999, 500)
for a, b, nombre in [(alpha, beta, 'a priori'), (suma_y + 1, n - suma_y + 1, 'verosimilitud'), (alpha_n, beta_n, 'posterior')]:
    plt.plot(t, stats.beta.pdf(t, a, b), label=nombre)
plt.legend(); plt.show()

# Probabilidad predictiva posterior
print(stats.betabinom.pmf(2, 5, alpha_n, beta_n).round(7))
#> 9.5 6.5
#> 0.222168
```
:::

> **💡 Pistas**
>
> - Haldane es como una Beta(0,0), impropia.
> - Multiplica y reconoce la Beta.
> - Compara su media con la proporción muestral.

**Solución**

**Variable:** $y\in\{0,1\}$, $\underline{y}=(y_1,\dots,y_n)$, $\sum y_i=k$. **Parámetro:** $\theta\in(0,1)$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y\in\{0,1\}$$
:::

:::paso v Paso 2. Verosimilitud y su máximo
? la información de los datos.
+ Partimos del producto de las fundamentales
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid\theta)}\ve{=\theta^{k}(1-\theta)^{n-k}}$$
+ Se deriva el logaritmo y se iguala a cero
$$\frac{k}{\theta}-\frac{n-k}{1-\theta}=0\;\Rightarrow\;k(1-\theta)=(n-k)\theta\;\Rightarrow\;k=n\theta$$
+ Su máximo está en
$$\ve{\hat\theta=k/n}$$
:::

:::paso a Paso 3. Dist. a priori de Haldane
? escribirla como potencias.
+ Partimos de
$$\ap{f(\theta)\propto\theta^{-1}(1-\theta)^{-1}}$$
Es **impropia**: su integral en $(0,1)$ diverge en los dos extremos.
:::

:::paso p Paso 4. Posterior y su media
? $\po{E[\theta\mid\y]}$
+ Multiplicamos y juntamos
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{-1}(1-\theta)^{-1}}\;\ve{\theta^{k}(1-\theta)^{n-k}}=\theta^{k-1}(1-\theta)^{n-k-1}$$
+ Es el núcleo de una Beta
$$\po{\theta\mid\y\sim\mathcal{BE}(k,\;n-k)}$$
+ La media de la Beta
$$\po{E[\theta\mid\y]}=\frac{k}{\cancel{k}+n-\cancel{k}}$$
+ Queda (válido si 0 < k < n, para que la posterior sea propia)
$$\boxed{\po{E[\theta\mid\y]=\frac kn}=\ve{\hat\theta}}\;\;\blacksquare$$
:::

### 25. Pregunta 25: priori plana solo en valores positivos

> **Enunciado**
>
> Suponga que la distribución a priori para $\theta$ es tal que: $f(\theta)=1$ si $\theta\ge0$ y $f(\theta)=0$ si $\theta\lt0$.
>
> Se toma una muestra de tamaño $n=25$ de la distribución normal con media $\theta$ y varianza uno obteniéndose una media muestral igual a 0.33. Hallar la distribución posterior para $\theta$.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ 1
= A priori (la del enunciado) @ f(\theta)=\begin{cases}1&\theta\ge0\\0&\theta\lt0\end{cases}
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
```python
import numpy as np
from scipy import stats
# Ejemplo 7: normal con varianza conocida
y = np.array([3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9])
sigma2 = 25; n = len(y)
mu_0, tau2_0 = 0, 100
mu_n = (mu_0/tau2_0 + n*y.mean()/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(mu_n.round(6), round(tau2_n, 6))

# Probabilidad posterior
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n)).round(7))

# Probabilidad predictiva posterior: se suma la varianza del dato nuevo
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n + sigma2)).round(7))
#> -3.721212 3.030303
#> 0.9837284
#> 0.7589294
```
:::

> **💡 Pistas**
>
> - La posterior es la de siempre, pero solo para θ ≥ 0.
> - El núcleo es una normal centrada en ȳ.
> - La constante sale de exigir que el área sobre θ ≥ 0 sea 1.

**Solución**

**Variable:** $y\in\mathbb R$, $\underline{y}=(y_1,\dots,y_{25})$, $\bar y=0.33$. **Parámetro:** $\theta\ge0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de la normal con $\sigma^2=1$
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi}}e^{-(y-\theta)^2/2}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Se suman los exponentes y se separa la media muestral
$$\sum(y_i-\theta)^2=\cancel{\sum(y_i-\bar y)^2}+n(\theta-\bar y)^2$$
+ Se tachó lo que no depende de $\theta$; con $n=25$
$$\ve{L(\theta\mid\y)}\propto\exp\left\{-\tfrac{25}{2}(\theta-0.33)^2\right\}$$
+ Identificamos $n=25$, $\bar y=0.33$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto e^{-\frac{25}{2}(\theta-0.33)^2}}}$$
:::

:::paso a Paso 3. Dist. a priori
? descartar los valores negativos.
+ Partimos de
$$\ap{f(\theta)=I(\theta\ge0)}$$
Es **impropia**: $\int_0^\infty1\,d\theta=\infty$.
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$
+ Multiplicamos
$$\po{f(\theta\mid\y)}=c\;\ve{e^{-\frac{25}{2}(\theta-0.33)^2}}\;\ap{I(\theta\ge0)}$$
+ La constante hace que integre 1
$$c^{-1}=\int_0^\infty e^{-\frac{25}{2}(\theta-0.33)^2}d\theta$$
+ El núcleo es el de una $\mathcal N(0.33,\frac1{25})$: se multiplica y se divide por $\sqrt{2\pi/25}$
$$c^{-1}=\sqrt{\frac{2\pi}{25}}\;\Pr\left(\mathcal N(0.33,\tfrac1{25})\ge0\right)$$
+ En R
```r
ybar <- 0.33; n <- 25; sigma2 <- 1
mu.n <- ybar  # cambia: priori plana, no hay mu.0 ni tau2.0
tau2.n <- sigma2/n
1 / (sqrt(2*pi*tau2.n) * pnorm(0, mean = mu.n, sd = sqrt(tau2.n), lower.tail = FALSE))  # cambia: constante por truncar en 0
#> [1] 2.098529
```
```python
import numpy as np
from scipy import stats
ybar = 0.33; n = 25; sigma2 = 1
mu_n = ybar   # priori plana
tau2_n = sigma2/n
print((1 / (np.sqrt(2*np.pi*tau2_n) * stats.norm.sf(0, mu_n, np.sqrt(tau2_n)))).round(6))   # constante por truncar en 0
#> 2.098529
```
+ Queda una normal truncada
$$\boxed{\po{f(\theta\mid\y)=2.098529\,e^{-\frac{25}{2}(\theta-0.33)^2},\quad\theta\ge0}}$$
y vale 0 si $\theta\lt0$.
:::

### 26. Pregunta 26: accidentes de tránsito (mixtura)

> **Enunciado**
>
> El número de accidentes de tránsito semanales ocurridos en el distrito de la Molina tiene distribución de Poisson con parámetro $\theta$. Se decide utilizar a priori una mixtura de las distribuciones gamma(8, 2) y gamma(9, 3) considerando que la segunda distribución tiene la mitad del peso asignado a la primera distribución.
>
> **a.** Hallar la distribución posterior considerando que en una muestra de 20 semanas se observaron en total 8 accidentes. Sugerencia: usar `y <- 8` y `t <- 20`.
>
> **b.** Calcular la probabilidad posterior que el número promedio de accidentes de tránsito en el distrito sea menor de 0.6.
>
> **c.** Obtener la probabilidad que, en una nueva semana, el número de accidentes de tránsito sea menor de 2.

:::dist
= Mixtura (diapositivas) @ \begin{gathered}f(\theta)=\sum_{i=1}^kw_if_i(\theta)\\f(\theta\mid\underline{y})=\sum_{i=1}^kw_i^*f_i(\theta\mid\underline{y})\end{gathered}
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
```python
import numpy as np
from scipy import stats
from scipy.special import betaln
# Ejemplo 12: mixtura de betas
beta_priori = np.array([[6, 14], [7, 3]])
probs = np.array([1, 3]); s, f = 4, 6             # pesos a priori, éxitos y fracasos
print(beta_priori)
# lo que hace binomial.beta.mix: actualiza cada beta y el peso de cada una
beta_post = beta_priori + [s, f]
w = probs*np.exp(betaln(*beta_post.T) - betaln(*beta_priori.T))
probs_post = w/w.sum()
print(probs_post.round(7))
print(beta_post)

# Probabilidad posterior: la de cada beta, pesada
p = stats.beta.cdf(0.7, *beta_post.T) - stats.beta.cdf(0.3, *beta_post.T)
print(p.round(7))
print((probs_post @ p).round(7))

# Ejemplo 9: Poisson con priori gamma
y = [1, 0, 2, 0, 0, 0, 1, 0, 0, 0]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(alpha_n, beta_n)

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(1, alpha_n, scale=1/beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.nbinom.cdf(2, alpha_n, beta_n/(1 + beta_n)).round(7))
#> [[ 6 14]
#>  [ 7  3]]
#> [0.4719616 0.5280384]
#> [[10 20]
#>  [11  9]]
#> [0.6359788 0.9055437]
#> 0.7783194
#> 6 11
#> 0.9624802
#> 0.9764601
```
:::

> **💡 Pistas**
>
> - Cada componente se actualiza por separado, como si fuera la única priori.
> - Los pesos nuevos dependen de qué tan bien explica cada componente los datos.
> - La predictiva es la misma mezcla, con los pesos nuevos.

**Solución**

**Variable:** $y$: accidentes por semana, $y=0,1,2,\dots$ $\underline{y}=(y_1,\dots,y_{20})$, $\sum y_i=8$. **Parámetro:** $\theta>0$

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
$$\ve{L(\theta\mid\y)}=\frac{\theta^{\sum y_i}e^{-n\theta}}{\prod y_i!}$$
+ Tachamos $\prod y_i!$ (no depende de $\theta$) e identificamos $n=20$, $\sum y_i=8$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{8}e^{-20\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori: la mixtura
? la información previa, con más de un pico.
+ Partimos de la definición
$$\ap{f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1$$
+ La segunda tiene la mitad del peso de la primera: $w_1=2w_2$ y $w_1+w_2=1$, así que $w_1=\frac23$ y $w_2=\frac13$
$$\ap{f(\theta)=0.6667\;\mathcal G(8,2) + 0.3333\;\mathcal G(9,3)}$$
:::

:::paso p Paso 4. Dist. posterior
? los componentes actualizados y sus **nuevos pesos** (cuánto valen $w_i^*$ no está en las diapositivas: se deduce).
+ Partimos de
$$\po{f(\theta\mid\y)=\sum_i w_i^*f_i(\theta\mid\y)},\qquad\textstyle\sum w_i^*=1$$
+ Bayes con la mixtura, llamando $L_i=w_i\int\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta$; así $\ve{L(\theta)}\,w_i\,\ap{f_i(\theta)}=L_i\,\po{f_i(\theta\mid\y)}$
$$\po{f(\theta\mid\y)}=\frac{\sum_i\ve{L(\theta)}\,w_i\,\ap{f_i(\theta)}}{\sum_j L_j}\;\Rightarrow\;w_i^*=\frac{L_i}{\sum_j L_j}$$
+ Cada componente se actualiza con la regla conjugada
$$\mathcal G(\alpha_i,\beta_i)\;\to\;\mathcal G(\alpha_i+\textstyle\sum y_i,\;\beta_i+n)$$
+ De dónde sale cada componente: priori $i$ × verosimilitud, con $s=\sum y_i$ en $t$ periodos
$$\po{f_i(\theta\mid\y)}\propto\ap{\theta^{\alpha_i-1}e^{-\beta_i\theta}}\;\ve{\theta^{s}e^{-t\theta}}=\theta^{\alpha_i+s-1}e^{-(\beta_i+t)\theta}$$
+ De dónde sale $L_i$: la integral de ese producto, con las constantes (núcleo Gamma)
$$L_i=w_i\int_0^\infty\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta\;\propto\;w_i\,\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\cdot\frac{\Gamma(\alpha_i+s)}{(\beta_i+t)^{\alpha_i+s}}$$
+ Los pesos salen de esa fórmula con R básico (su código solo trae la función para Binomial–Beta). La sugerencia `y`, `t` es de `poisson.gamma.mix`, de `LearnBayes`: sirve de comprobación
```r
alfa <- c(8, 9); beta <- c(2, 3)  # cambia: parámetros de cada componente
w <- c(2, 1)/3  # cambia: pesos a priori
s <- 8; t <- 20  # cambia: total de sucesos y de periodos
L <- w*exp(alfa*log(beta) - lgamma(alfa) + lgamma(alfa + s) - (alfa + s)*log(beta + t))
gamma.post <- list(probs = L/sum(L), gammapar = cbind(alfa + s, beta + t))
gamma.post$probs
gamma.post$gammapar
poisson.gamma.mix(w, cbind(alfa, beta), list(y = s, t = t))$probs  # comprobación
#> [1] 0.3785727 0.6214273
#>      [,1] [,2]
#> [1,]   16   22
#> [2,]   17   23
#> [1] 0.3785727 0.6214273
```
```python
import numpy as np
from scipy import stats
from scipy.special import gammaln
alfa = np.array([8, 9]); beta = np.array([2, 3])   # parámetros de cada componente
w = np.array([2, 1])   # pesos a priori, sin normalizar
s = 8; t = 20
L = w*np.exp(alfa*np.log(beta) - gammaln(alfa) + gammaln(alfa + s) - (alfa + s)*np.log(beta + t))
probs = L/L.sum()
al = alfa + s; be = beta + t
print(probs.round(8))
print(al, be)
#> [0.37857272 0.62142728]
#> [16 17] [22 23]
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=0.3786\;\mathcal G(16,22) + 0.6214\;\mathcal G(17,23)}}$$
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
#>           [,1]
#> [1,] 0.2373705
```
```python
p = stats.gamma.cdf(0.6, al, scale=1/be)
print((probs @ p).round(7))
#> 0.2373705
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
+ Se juntan las bases
$$=\frac{b^a}{\Gamma(a)\,\tilde y!}\int_0^\infty\theta^{a+\tilde y-1}e^{-(b+1)\theta}\,d\theta$$
+ La integral es el núcleo de una Gamma y vale $\Gamma(a+\tilde y)/(b+1)^{a+\tilde y}$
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
#>           [,1]
#> [1,] 0.8301389
```
```python
p = stats.nbinom.cdf(1, al, be/(1 + be))
print((probs @ p).round(7))
#> 0.8301389
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y<2\mid\y)}=0.8301389}$$
:::

### 27. Pregunta 27: inspección técnica (mixtura)

> **Enunciado**
>
> El número de vehículos atendidos diariamente en un centro de inspección técnica tiene distribución de Poisson con parámetro $\theta$. Se considera que la distribución a priori es una mixtura de las distribuciones gamma(27,3) y gamma(16,2) con pesos proporcionales a 2 y 8 respectivamente. Se elige una muestra de 8 días y debido a una complicación con el personal encargado de recoger la información, no se pudo registrar el número de vehículos atendidos los días 4 y 5, pero se sabe que en total fueron 15. Los resultados obtenidos se presentan a continuación:
>
> Día 1: 4 · Día 2: 1 · Día 3: 5 · Días 4 y 5: 15 · Día 6: 5 · Día 7: 5 · Día 8: 5.
>
> **a.** Hallar la distribución posterior para $\theta$.
>
> **b.** Calcular la probabilidad posterior que el número promedio de vehículos atendidos diariamente se encuentre entre 3 y 6.
>
> **c.** Obtener la probabilidad de atender más de 23 vehículos en una nueva muestra de cinco semanas.

:::dist
= Mixtura (diapositivas) @ \begin{gathered}f(\theta)=\sum_{i=1}^kw_if_i(\theta)\\f(\theta\mid\underline{y})=\sum_{i=1}^kw_i^*f_i(\theta\mid\underline{y})\end{gathered}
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
```python
import numpy as np
from scipy import stats
from scipy.special import betaln
# Ejemplo 12: mixtura de betas
beta_priori = np.array([[6, 14], [7, 3]])
probs = np.array([1, 3]); s, f = 4, 6             # pesos a priori, éxitos y fracasos
print(beta_priori)
# lo que hace binomial.beta.mix: actualiza cada beta y el peso de cada una
beta_post = beta_priori + [s, f]
w = probs*np.exp(betaln(*beta_post.T) - betaln(*beta_priori.T))
probs_post = w/w.sum()
print(probs_post.round(7))
print(beta_post)

# Probabilidad posterior: la de cada beta, pesada
p = stats.beta.cdf(0.7, *beta_post.T) - stats.beta.cdf(0.3, *beta_post.T)
print(p.round(7))
print((probs_post @ p).round(7))

# Ejemplo 9: Poisson con priori gamma
y = [1, 0, 2, 0, 0, 0, 1, 0, 0, 0]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(alpha_n, beta_n)

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(1, alpha_n, scale=1/beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.nbinom.cdf(2, alpha_n, beta_n/(1 + beta_n)).round(7))
#> [[ 6 14]
#>  [ 7  3]]
#> [0.4719616 0.5280384]
#> [[10 20]
#>  [11  9]]
#> [0.6359788 0.9055437]
#> 0.7783194
#> 6 11
#> 0.9624802
#> 0.9764601
```
:::

> **💡 Pistas**
>
> - Cada componente se actualiza por separado, como si fuera la única priori.
> - Los pesos nuevos dependen de qué tan bien explica cada componente los datos.
> - La predictiva es la misma mezcla, con los pesos nuevos.
> - Para la verosimilitud basta el total de vehículos y el número de días.

**Solución**

**Variable:** $y$: vehículos por día, $y=0,1,2,\dots$ $\underline{y}=(y_1,\dots,y_8)$, $\sum y_i=40$. **Parámetro:** $\theta>0$

⚠️ **Revisa el enunciado (c):** pide «cinco semanas», pero $\theta$ es la tasa **por día**. La respuesta de la hoja (0.754865) sale con $m=5$ **días**, y así se resuelve.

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
$$\ve{L(\theta\mid\y)}=\frac{\theta^{\sum y_i}e^{-n\theta}}{\prod y_i!}$$
+ Tachamos $\prod y_i!$ (no depende de $\theta$) e identificamos $n=8$, $\sum y_i=40$
+ Los días 4 y 5 solo se conocen juntos: $y_4+y_5\mid\theta\sim\mathcal P(2\theta)$ aporta $\theta^{15}e^{-2\theta}$, lo mismo que dos días separados que suman 15. No se pierde nada
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{40}e^{-8\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori: la mixtura
? la información previa, con más de un pico.
+ Partimos de la definición
$$\ap{f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1$$
+ Los pesos deben sumar 1: $\frac{2}{10}$ y $\frac{8}{10}$. Reemplazamos pesos y componentes
$$\ap{f(\theta)=0.2000\;\mathcal G(27,3) + 0.8000\;\mathcal G(16,2)}$$
:::

:::paso p Paso 4. Dist. posterior
? los componentes actualizados y sus **nuevos pesos** (cuánto valen $w_i^*$ no está en las diapositivas: se deduce).
+ Partimos de
$$\po{f(\theta\mid\y)=\sum_i w_i^*f_i(\theta\mid\y)},\qquad\textstyle\sum w_i^*=1$$
+ Bayes con la mixtura, llamando $L_i=w_i\int\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta$; así $\ve{L(\theta)}\,w_i\,\ap{f_i(\theta)}=L_i\,\po{f_i(\theta\mid\y)}$
$$\po{f(\theta\mid\y)}=\frac{\sum_i\ve{L(\theta)}\,w_i\,\ap{f_i(\theta)}}{\sum_j L_j}\;\Rightarrow\;w_i^*=\frac{L_i}{\sum_j L_j}$$
+ Cada componente se actualiza con la regla conjugada
$$\mathcal G(\alpha_i,\beta_i)\;\to\;\mathcal G(\alpha_i+\textstyle\sum y_i,\;\beta_i+n)$$
+ De dónde sale cada componente: priori $i$ × verosimilitud, con $s=\sum y_i$ en $t$ periodos
$$\po{f_i(\theta\mid\y)}\propto\ap{\theta^{\alpha_i-1}e^{-\beta_i\theta}}\;\ve{\theta^{s}e^{-t\theta}}=\theta^{\alpha_i+s-1}e^{-(\beta_i+t)\theta}$$
+ De dónde sale $L_i$: la integral de ese producto, con las constantes (núcleo Gamma)
$$L_i=w_i\int_0^\infty\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta\;\propto\;w_i\,\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\cdot\frac{\Gamma(\alpha_i+s)}{(\beta_i+t)^{\alpha_i+s}}$$
+ Los pesos salen de esa fórmula con R básico (su código solo trae la función para Binomial–Beta)
```r
alfa <- c(27, 16); beta <- c(3, 2)  # cambia: parámetros de cada componente
w <- c(2, 8)/10  # cambia: pesos a priori
s <- 40; t <- 8  # cambia: total de sucesos y de periodos
L <- w*exp(alfa*log(beta) - lgamma(alfa) + lgamma(alfa + s) - (alfa + s)*log(beta + t))
gamma.post <- list(probs = L/sum(L), gammapar = cbind(alfa + s, beta + t))
gamma.post$probs
gamma.post$gammapar
#> [1] 0.06380634 0.93619366
#>      [,1] [,2]
#> [1,]   67   11
#> [2,]   56   10
```
```python
import numpy as np
from scipy import stats
from scipy.special import gammaln
alfa = np.array([27, 16]); beta = np.array([3, 2])   # parámetros de cada componente
w = np.array([2, 8])   # pesos a priori, sin normalizar
s = 40; t = 8
L = w*np.exp(alfa*np.log(beta) - gammaln(alfa) + gammaln(alfa + s) - (alfa + s)*np.log(beta + t))
probs = L/L.sum()
al = alfa + s; be = beta + t
print(probs.round(8))
print(al, be)
#> [0.06380634 0.93619366]
#> [67 56] [11 10]
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=0.0638\;\mathcal G(67,11) + 0.9362\;\mathcal G(56,10)}}$$
:::

:::paso p Paso 5 (b). Probabilidad posterior
? que el promedio esté entre 3 y 6.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(3<\theta<6\mid\y)}$$
+ Se pondera cada componente
```r
al <- gamma.post$gammapar[,1]; be <- gamma.post$gammapar[,2]
p <- pgamma(6, shape = al, rate = be) - pgamma(3, shape = al, rate = be)  # cambia: un intervalo
gamma.post$probs %*% p
#>           [,1]
#> [1,] 0.6987234
```
```python
p = stats.gamma.cdf(6, al, scale=1/be) - stats.gamma.cdf(3, al, scale=1/be)
print((probs @ p).round(7))
#> 0.6987234
```
+ Queda
$$\boxed{\po{\Pr(3<\theta<6\mid\y)}=0.6987234}$$
:::

:::paso r Paso 6. Predictiva posterior
? el total de 5 **días** nuevos, $\tilde y\mid\theta\sim\mathcal P(5\theta)$. La diapositiva solo da el caso de una observación: se deduce.
+ Partimos de la predictiva de una mixtura: la mezcla de las predictivas
$$\pr{f(\tilde y\mid\y)=\sum_i w_i^*\,f_i(\tilde y\mid\y)}$$
+ Cada componente es una integral Poisson × Gamma$(a,b)$ con $m=5$
$$f_i(\tilde y\mid\y)=\int_0^\infty\fu{\frac{(m\theta)^{\tilde y}e^{-m\theta}}{\tilde y!}}\;\po{\frac{b^a}{\Gamma(a)}\theta^{a-1}e^{-b\theta}}\,d\theta$$
+ Se juntan las bases
$$=\frac{b^a\,m^{\tilde y}}{\Gamma(a)\,\tilde y!}\int_0^\infty\theta^{a+\tilde y-1}e^{-(b+m)\theta}\,d\theta$$
+ La integral es el núcleo de una Gamma y vale $\Gamma(a+\tilde y)/(b+m)^{a+\tilde y}$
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
```python
p = stats.nbinom.sf(23, al, (be/5)/(1 + be/5))   # total de 5 días
print((probs @ p).round(7))
#> 0.754865
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y>23\mid\y)}=0.754865}$$
:::

### 28. Pregunta 28: huevos de mariposa (mixtura de tres)

> **Enunciado**
>
> Suponga que se realiza un estudio sobre la reproducción de una especie de mariposas en un área específica. Se sabe que la cantidad de huevos depositados por semana por esta especie sigue una distribución de Poisson con parámetro $\theta$, que representa la tasa media de puesta de huevos por semana. Para modelar la distribución a priori, se emplea la siguiente mezcla de distribuciones gamma:
>
> $f(\theta)=w_1\mathcal G_1(\alpha_1=4,\beta_1)$ $+\,w_2\mathcal G_2(\alpha_2,\beta_2=2)$ $+\,w_3\mathcal G_3(\alpha_3=5,\beta_3)$
>
> considerando que los pesos son proporcionales a 2, 5 y 3 respectivamente y que la media de cada distribución a priori es 2, 3 y 5 respectivamente.
>
> **a.** Hallar la distribución posterior si se observa que el número total de huevos depositados en una muestra de 8 semanas es de 3.
>
> **b.** Calcular la probabilidad posterior de que la cantidad media de puesta de huevos por semana sea menor que uno.

:::dist
= Mixtura (diapositivas) @ \begin{gathered}f(\theta)=\sum_{i=1}^kw_if_i(\theta)\\f(\theta\mid\underline{y})=\sum_{i=1}^kw_i^*f_i(\theta\mid\underline{y})\end{gathered}
Fundamental @ P @ y\mid\theta @ \theta
Cada componente a priori @ G @ \theta @ \alpha_i @ \beta_i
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
```python
import numpy as np
from scipy import stats
from scipy.special import betaln
# Ejemplo 12: mixtura de betas
beta_priori = np.array([[6, 14], [7, 3]])
probs = np.array([1, 3]); s, f = 4, 6             # pesos a priori, éxitos y fracasos
print(beta_priori)
# lo que hace binomial.beta.mix: actualiza cada beta y el peso de cada una
beta_post = beta_priori + [s, f]
w = probs*np.exp(betaln(*beta_post.T) - betaln(*beta_priori.T))
probs_post = w/w.sum()
print(probs_post.round(7))
print(beta_post)

# Probabilidad posterior: la de cada beta, pesada
p = stats.beta.cdf(0.7, *beta_post.T) - stats.beta.cdf(0.3, *beta_post.T)
print(p.round(7))
print((probs_post @ p).round(7))

# Ejemplo 9: Poisson con priori gamma
y = [1, 0, 2, 0, 0, 0, 1, 0, 0, 0]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(alpha_n, beta_n)

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(1, alpha_n, scale=1/beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.nbinom.cdf(2, alpha_n, beta_n/(1 + beta_n)).round(7))
#> [[ 6 14]
#>  [ 7  3]]
#> [0.4719616 0.5280384]
#> [[10 20]
#>  [11  9]]
#> [0.6359788 0.9055437]
#> 0.7783194
#> 6 11
#> 0.9624802
#> 0.9764601
```
:::

> **💡 Pistas**
>
> - Con las medias completas los parámetros que faltan.
> - Cada componente se actualiza por separado, como si fuera la única priori.
> - Los pesos nuevos dependen de qué tan bien explica cada componente los datos.

**Solución**

**Variable:** $y$: huevos por semana, $y=0,1,2,\dots$ $\underline{y}=(y_1,\dots,y_8)$, $\sum y_i=3$. **Parámetro:** $\theta>0$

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
$$\ve{L(\theta\mid\y)}=\frac{\theta^{\sum y_i}e^{-n\theta}}{\prod y_i!}$$
+ Tachamos $\prod y_i!$ (no depende de $\theta$) e identificamos $n=8$, $\sum y_i=3$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{3}e^{-8\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori: la mixtura
? la información previa, con más de un pico.
+ Partimos de la definición
$$\ap{f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1$$
+ Los pesos deben sumar 1: $\frac{2}{10},\frac{5}{10},\frac{3}{10}$. Reemplazamos pesos y componentes
$$\ap{f(\theta)=0.2000\;\mathcal G(4,2) + 0.5000\;\mathcal G(6,2) + 0.3000\;\mathcal G(5,1)}$$
:::

:::paso p Paso 4. Dist. posterior
? los componentes actualizados y sus **nuevos pesos** (cuánto valen $w_i^*$ no está en las diapositivas: se deduce).
+ Partimos de
$$\po{f(\theta\mid\y)=\sum_i w_i^*f_i(\theta\mid\y)},\qquad\textstyle\sum w_i^*=1$$
+ Bayes con la mixtura, llamando $L_i=w_i\int\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta$; así $\ve{L(\theta)}\,w_i\,\ap{f_i(\theta)}=L_i\,\po{f_i(\theta\mid\y)}$
$$\po{f(\theta\mid\y)}=\frac{\sum_i\ve{L(\theta)}\,w_i\,\ap{f_i(\theta)}}{\sum_j L_j}\;\Rightarrow\;w_i^*=\frac{L_i}{\sum_j L_j}$$
+ Cada componente se actualiza con la regla conjugada
$$\mathcal G(\alpha_i,\beta_i)\;\to\;\mathcal G(\alpha_i+\textstyle\sum y_i,\;\beta_i+n)$$
+ De dónde sale cada componente: priori $i$ × verosimilitud, con $s=\sum y_i$ en $t$ periodos
$$\po{f_i(\theta\mid\y)}\propto\ap{\theta^{\alpha_i-1}e^{-\beta_i\theta}}\;\ve{\theta^{s}e^{-t\theta}}=\theta^{\alpha_i+s-1}e^{-(\beta_i+t)\theta}$$
+ De dónde sale $L_i$: la integral de ese producto, con las constantes (núcleo Gamma)
$$L_i=w_i\int_0^\infty\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta\;\propto\;w_i\,\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\cdot\frac{\Gamma(\alpha_i+s)}{(\beta_i+t)^{\alpha_i+s}}$$
+ Los pesos salen de esa fórmula con R básico (su código solo trae la función para Binomial–Beta)
```r
alfa <- c(4, 6, 5); beta <- c(2, 2, 1)  # cambia: parámetros de cada componente
w <- c(2, 5, 3)/10  # cambia: pesos a priori
s <- 3; t <- 8  # cambia: total de sucesos y de periodos
L <- w*exp(alfa*log(beta) - lgamma(alfa) + lgamma(alfa + s) - (alfa + s)*log(beta + t))
gamma.post <- list(probs = L/sum(L), gammapar = cbind(alfa + s, beta + t))
gamma.post$probs
gamma.post$gammapar
#> [1] 0.75866049 0.21242494 0.02891457
#>      [,1] [,2]
#> [1,]    7   10
#> [2,]    9   10
#> [3,]    8    9
```
```python
import numpy as np
from scipy import stats
from scipy.special import gammaln
alfa = np.array([4, 6, 5]); beta = np.array([2, 2, 1])   # parámetros de cada componente
w = np.array([2, 5, 3])   # pesos a priori, sin normalizar
s = 3; t = 8
L = w*np.exp(alfa*np.log(beta) - gammaln(alfa) + gammaln(alfa + s) - (alfa + s)*np.log(beta + t))
probs = L/L.sum()
al = alfa + s; be = beta + t
print(probs.round(8))
print(al, be)
#> [0.75866049 0.21242494 0.02891457]
#> [7 9 8] [10 10  9]
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=0.7587\;\mathcal G(7,10) + 0.2124\;\mathcal G(9,10) + 0.0289\;\mathcal G(8,9)}}$$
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
#>           [,1]
#> [1,] 0.8212023
```
```python
p = stats.gamma.cdf(1, al, scale=1/be)
print((probs @ p).round(7))
#> 0.8212023
```
+ Queda
$$\boxed{\po{\Pr(\theta<1\mid\y)}=0.8212023}$$
:::

### 29. Pregunta 29: errores de transmisión (mixtura de tres)

> **Enunciado**
>
> Una empresa de telecomunicaciones se encuentra interesada en estudiar el número de errores cometidos al transmitir un bloque de bits a través de un canal de comunicaciones. La empresa asume que estos errores siguen un proceso de Poisson. Los resultados obtenidos en una muestra de 25 bloques de bits se muestran a continuación:
>
> 1 error en 4 bloques · 2 errores en 8 · 6 errores en 6 · 8 errores en 4 · 10 errores en 3.
>
> Suponga que se desea utilizar una distribución a priori usando una mixtura de distribuciones conjugadas de acuerdo con los siguientes requerimientos (peso ∝ media):
>
> Distribución 1: forma = 4, escala inversa = 2 · Distribución 2: forma = 12, escala inversa = 2 · Distribución 3: forma = 9, escala inversa = 1.
>
> **a.** Obtener la distribución posterior.
>
> **b.** Calcular la probabilidad posterior de que el número promedio de errores cometidos al transmitir un bloque de bits sea mayor de 5.

:::dist
= Mixtura (diapositivas) @ \begin{gathered}f(\theta)=\sum_{i=1}^kw_if_i(\theta)\\f(\theta\mid\underline{y})=\sum_{i=1}^kw_i^*f_i(\theta\mid\underline{y})\end{gathered}
Fundamental @ P @ y\mid\theta @ \theta
Cada componente a priori @ G @ \theta @ \alpha_i @ \beta_i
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
```python
import numpy as np
from scipy import stats
from scipy.special import betaln
# Ejemplo 12: mixtura de betas
beta_priori = np.array([[6, 14], [7, 3]])
probs = np.array([1, 3]); s, f = 4, 6             # pesos a priori, éxitos y fracasos
print(beta_priori)
# lo que hace binomial.beta.mix: actualiza cada beta y el peso de cada una
beta_post = beta_priori + [s, f]
w = probs*np.exp(betaln(*beta_post.T) - betaln(*beta_priori.T))
probs_post = w/w.sum()
print(probs_post.round(7))
print(beta_post)

# Probabilidad posterior: la de cada beta, pesada
p = stats.beta.cdf(0.7, *beta_post.T) - stats.beta.cdf(0.3, *beta_post.T)
print(p.round(7))
print((probs_post @ p).round(7))

# Ejemplo 9: Poisson con priori gamma
y = [1, 0, 2, 0, 0, 0, 1, 0, 0, 0]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(alpha_n, beta_n)

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(1, alpha_n, scale=1/beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.nbinom.cdf(2, alpha_n, beta_n/(1 + beta_n)).round(7))
#> [[ 6 14]
#>  [ 7  3]]
#> [0.4719616 0.5280384]
#> [[10 20]
#>  [11  9]]
#> [0.6359788 0.9055437]
#> 0.7783194
#> 6 11
#> 0.9624802
#> 0.9764601
```
:::

> **💡 Pistas**
>
> - El número de bloques son las repeticiones: n = 25.
> - Cada componente se actualiza por separado, como si fuera la única priori.
> - Los pesos nuevos dependen de qué tan bien explica cada componente los datos.

**Solución**

**Variable:** $y$: errores en un bloque, $y=0,1,2,\dots$ $\underline{y}=(y_1,\dots,y_{25})$. **Parámetro:** $\theta>0$

:::paso a Paso 0. Pesos y datos
? lo que hay que calcular antes.
+ Los pesos son proporcionales a la media $\alpha/\beta$ de cada componente
$$\ap{\frac42=2,\quad\frac{12}2=6,\quad\frac91=9}$$
+ Se dividen entre su suma, $2+6+9=17$, para que sumen 1
$$\ap{w_1=\frac{2}{17},\quad w_2=\frac{6}{17},\quad w_3=\frac{9}{17}}$$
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
$$\ve{L(\theta\mid\y)}=\frac{\theta^{\sum y_i}e^{-n\theta}}{\prod y_i!}$$
+ Tachamos $\prod y_i!$ (no depende de $\theta$) e identificamos $n=25$, $\sum y_i=118$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{118}e^{-25\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori: la mixtura
? la información previa, con más de un pico.
+ Partimos de la definición
$$\ap{f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1$$
+ Reemplazamos pesos y componentes
$$\ap{f(\theta)=0.1176\;\mathcal G(4,2) + 0.3529\;\mathcal G(12,2) + 0.5294\;\mathcal G(9,1)}$$
:::

:::paso p Paso 4. Dist. posterior
? los componentes actualizados y sus **nuevos pesos** (cuánto valen $w_i^*$ no está en las diapositivas: se deduce).
+ Partimos de
$$\po{f(\theta\mid\y)=\sum_i w_i^*f_i(\theta\mid\y)},\qquad\textstyle\sum w_i^*=1$$
+ Bayes con la mixtura, llamando $L_i=w_i\int\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta$; así $\ve{L(\theta)}\,w_i\,\ap{f_i(\theta)}=L_i\,\po{f_i(\theta\mid\y)}$
$$\po{f(\theta\mid\y)}=\frac{\sum_i\ve{L(\theta)}\,w_i\,\ap{f_i(\theta)}}{\sum_j L_j}\;\Rightarrow\;w_i^*=\frac{L_i}{\sum_j L_j}$$
+ Cada componente se actualiza con la regla conjugada
$$\mathcal G(\alpha_i,\beta_i)\;\to\;\mathcal G(\alpha_i+\textstyle\sum y_i,\;\beta_i+n)$$
+ De dónde sale cada componente: priori $i$ × verosimilitud, con $s=\sum y_i$ en $t$ periodos
$$\po{f_i(\theta\mid\y)}\propto\ap{\theta^{\alpha_i-1}e^{-\beta_i\theta}}\;\ve{\theta^{s}e^{-t\theta}}=\theta^{\alpha_i+s-1}e^{-(\beta_i+t)\theta}$$
+ De dónde sale $L_i$: la integral de ese producto, con las constantes (núcleo Gamma)
$$L_i=w_i\int_0^\infty\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta\;\propto\;w_i\,\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\cdot\frac{\Gamma(\alpha_i+s)}{(\beta_i+t)^{\alpha_i+s}}$$
+ Los pesos salen de esa fórmula con R básico (su código solo trae la función para Binomial–Beta)
```r
alfa <- c(4, 12, 9); beta <- c(2, 2, 1)  # cambia: parámetros de cada componente
w <- c(2, 6, 9)/17  # cambia: pesos a priori
s <- 118; t <- 25  # cambia: total de sucesos y de periodos
L <- w*exp(alfa*log(beta) - lgamma(alfa) + lgamma(alfa + s) - (alfa + s)*log(beta + t))
gamma.post <- list(probs = L/sum(L), gammapar = cbind(alfa + s, beta + t))
gamma.post$probs
gamma.post$gammapar
#> [1] 0.02744651 0.68945240 0.28310109
#>      [,1] [,2]
#> [1,]  122   27
#> [2,]  130   27
#> [3,]  127   26
```
```python
import numpy as np
from scipy import stats
from scipy.special import gammaln
alfa = np.array([4, 12, 9]); beta = np.array([2, 2, 1])   # parámetros de cada componente
w = np.array([2, 6, 9])   # pesos a priori, sin normalizar
s = 118; t = 25
L = w*np.exp(alfa*np.log(beta) - gammaln(alfa) + gammaln(alfa + s) - (alfa + s)*np.log(beta + t))
probs = L/L.sum()
al = alfa + s; be = beta + t
print(probs.round(8))
print(al, be)
#> [0.02744651 0.6894524  0.28310109]
#> [122 130 127] [27 27 26]
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=0.0274\;\mathcal G(122,27) + 0.6895\;\mathcal G(130,27) + 0.2831\;\mathcal G(127,26)}}$$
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
#>           [,1]
#> [1,] 0.3341768
```
```python
p = stats.gamma.sf(5, al, scale=1/be)
print((probs @ p).round(7))
#> 0.3341768
```
+ Queda
$$\boxed{\po{\Pr(\theta>5\mid\y)}=0.3341768}$$
:::

### 30. Pregunta 30: gastos de Navidad (mixtura de normales)

> **Enunciado**
>
> Suponga que los gastos de las personas en navidad de un distrito tienen distribución normal con una desviación estándar de 300 soles. Se considera a priori que el gasto promedio está definido por una mixtura de distribuciones a priori: normal con media 1500 soles y desviación estándar 200 soles y normal con media 1000 soles y desviación estándar 100 soles. Se sabe que el 60% de los gastos de las personas están relacionadas con la primera distribución. En una muestra de diez personas en ese distrito se obtuvieron los siguientes resultados (en miles de soles): 1.25 1.01 0.98 1.30 1.15 0.85 1.43 1.05 1.30 0.80.
>
> **a.** Hallar la distribución posterior para la media. Sugerencia: La función `normal.normal.mix` de la librería `LearnBayes` considera el vector: `data <- c(` $\bar y,\frac{\sigma^2}{n}$ `)`.
>
> **b.** Calcular la probabilidad posterior que el gasto promedio de las personas en este distrito sea mayor de 1100 soles.

:::dist
= Mixtura (diapositivas) @ \begin{gathered}f(\theta)=\sum_{i=1}^kw_if_i(\theta)\\f(\theta\mid\underline{y})=\sum_{i=1}^kw_i^*f_i(\theta\mid\underline{y})\end{gathered}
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
```python
import numpy as np
from scipy import stats
from scipy.special import betaln
# Ejemplo 12: mixtura de betas
beta_priori = np.array([[6, 14], [7, 3]])
probs = np.array([1, 3]); s, f = 4, 6             # pesos a priori, éxitos y fracasos
print(beta_priori)
# lo que hace binomial.beta.mix: actualiza cada beta y el peso de cada una
beta_post = beta_priori + [s, f]
w = probs*np.exp(betaln(*beta_post.T) - betaln(*beta_priori.T))
probs_post = w/w.sum()
print(probs_post.round(7))
print(beta_post)

# Probabilidad posterior: la de cada beta, pesada
p = stats.beta.cdf(0.7, *beta_post.T) - stats.beta.cdf(0.3, *beta_post.T)
print(p.round(7))
print((probs_post @ p).round(7))

# Ejemplo 7: normal con varianza conocida
y = np.array([3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9])
sigma2 = 25; n = len(y)
mu_0, tau2_0 = 0, 100
mu_n = (mu_0/tau2_0 + n*y.mean()/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(mu_n.round(6), round(tau2_n, 6))

# Probabilidad posterior
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n)).round(7))

# Probabilidad predictiva posterior: se suma la varianza del dato nuevo
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n + sigma2)).round(7))
#> [[ 6 14]
#>  [ 7  3]]
#> [0.4719616 0.5280384]
#> [[10 20]
#>  [11  9]]
#> [0.6359788 0.9055437]
#> 0.7783194
#> -3.721212 3.030303
#> 0.9837284
#> 0.7589294
```
:::

> **💡 Pistas**
>
> - Trabaja todo en miles de soles.
> - Las desviaciones del enunciado van al cuadrado.
> - Cada componente se actualiza por separado, como si fuera la única priori.
> - Los pesos nuevos dependen de qué tan bien explica cada componente los datos.

**Solución**

**Variable:** $y$: gasto de una persona (miles de soles), $y\in\mathbb R$ por el modelo normal. $\underline{y}=(y_1,\dots,y_{10})$. **Parámetro:** $\theta\in\mathbb R$, gasto promedio

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de la normal con $\sigma=0.3$
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,0.3}e^{-\frac{(y-\theta)^2}{2\cdot0.09}}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Se suman los exponentes, con $\sum(y_i-\theta)^2=\cancel{\sum(y_i-\bar y)^2}+n(\theta-\bar y)^2$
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
$$\ap{f(\theta)=0.6000\;\mathcal N(1.5,\,0.2^2) + 0.4000\;\mathcal N(1.0,\,0.1^2)}$$
:::

:::paso p Paso 4. Dist. posterior
? los componentes actualizados y sus **nuevos pesos** (cuánto valen $w_i^*$ no está en las diapositivas: se deduce).
+ Partimos de
$$\po{f(\theta\mid\y)=\sum_i w_i^*f_i(\theta\mid\y)},\qquad\textstyle\sum w_i^*=1$$
+ Bayes con la mixtura, llamando $L_i=w_i\int\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta$; así $\ve{L(\theta)}\,w_i\,\ap{f_i(\theta)}=L_i\,\po{f_i(\theta\mid\y)}$
$$\po{f(\theta\mid\y)}=\frac{\sum_i\ve{L(\theta)}\,w_i\,\ap{f_i(\theta)}}{\sum_j L_j}\;\Rightarrow\;w_i^*=\frac{L_i}{\sum_j L_j}$$
+ Cada componente se actualiza con la regla conjugada
$$\tau_i^{2*}=\left(\frac1{\tau_i^2}+\frac{n}{\sigma^2}\right)^{-1},\qquad\mu_i^*=\tau_i^{2*}\left(\frac{\mu_i}{\tau_i^2}+\frac{n\bar y}{\sigma^2}\right)$$
+ De dónde sale cada componente: priori $i$ × verosimilitud, completando el cuadrado en $\theta$
$$\po{f_i(\theta\mid\y)}\propto\ap{e^{-(\theta-\mu_i)^2/(2\tau_i^2)}}\;\ve{e^{-n(\theta-\bar y)^2/(2\sigma^2)}}\propto e^{-(\theta-\mu_i^*)^2/(2\tau_i^{2*})}$$
+ De dónde sale $L_i$: al completar el cuadrado, lo que no tiene $\theta$ es $\frac{(\bar y-\mu_i)^2}{\tau_i^2+\sigma^2/n}$; al integrar queda una normal en $\bar y$
$$L_i=w_i\int\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta\;\propto\;w_i\,\mathcal N\left(\bar y\;\Big|\;\mu_i,\;\tau_i^2+\tfrac{\sigma^2}{n}\right)$$
+ Los pesos salen de esa fórmula. Al final se comprueba con la función que sugiere la hoja, `normal.normal.mix`
```r
y <- c(1.25,1.01,0.98,1.30,1.15,0.85,1.43,1.05,1.30,0.80)  # cambia: los datos
sigma2 <- 0.3^2; n <- length(y)  # cambia: varianza conocida
mu <- c(1.5, 1.0); tau2 <- c(0.2^2, 0.1^2)   # cambia: media y varianza de cada componente
w <- c(0.6, 0.4)  # cambia: pesos a priori
L <- w*dnorm(mean(y), mean = mu, sd = sqrt(tau2 + sigma2/n))
tau2.post <- 1/(1/tau2 + n/sigma2)
mu.post <- tau2.post*(mu/tau2 + n*mean(y)/sigma2)
normal.post <- list(probs = L/sum(L), normalpar = cbind(mu.post, tau2.post))
normal.post$probs
normal.post$normalpar
normal.normal.mix(probs = w, normalpar = cbind(mu, tau2), data = c(mean(y), sigma2/n))$probs  # comprobación
#> [1] 0.2185249 0.7814751
#>       mu.post   tau2.post
#> [1,] 1.183265 0.007346939
#> [2,] 1.058947 0.004736842
#> [1] 0.2185249 0.7814751
```
```python
import numpy as np
from scipy import stats
y = [1.25,1.01,0.98,1.30,1.15,0.85,1.43,1.05,1.30,0.80]
sigma2 = 0.3**2; n = len(y)   # varianza conocida
mu = np.array([1.5, 1.0]); tau2 = np.array([0.2**2, 0.1**2])   # cada componente
w = np.array([0.6, 0.4])   # pesos a priori
L = w*stats.norm.pdf(np.mean(y), mu, np.sqrt(tau2 + sigma2/n))
probs = L/L.sum()
tau2_n = 1/(1/tau2 + n/sigma2)
mu_n = tau2_n*(mu/tau2 + n*np.mean(y)/sigma2)
print(probs.round(7))
print(mu_n.round(6), tau2_n.round(9))
#> [0.2185249 0.7814751]
#> [1.183265 1.058947] [0.00734694 0.00473684]
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=0.2185\;\mathcal N(1.1833,0.007347) + 0.7815\;\mathcal N(1.0589,0.004737)}}$$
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
#>           [,1]
#> [1,] 0.3975618
```
```python
p = stats.norm.sf(1.1, mu_n, np.sqrt(tau2_n))
print((probs @ p).round(7))
#> 0.3975618
```
+ Queda
$$\boxed{\po{\Pr(\theta>1.1\mid\y)}=0.3975618}$$
:::

⚠️ **La hoja da 0.3975602.** Ese valor sale al copiar de la pantalla las medias y varianzas ya redondeadas (1.183265, 0.007346939, 1.058947, 0.004736842). Con todos los decimales es 0.3975618.

### 31. Pregunta 31: mixtura en Bernoulli

> **Enunciado**
>
> Sea el modelo de Bernoulli y la mixtura de distribuciones conjugadas a priori dada por: $f(\theta)=w_1\mathcal{BE}_1(\alpha_1,\beta_1)+w_2\mathcal{BE}_2(\alpha_2,\beta_2)$. Suponga que se elige una muestra aleatoria de $n$ ensayos, en los que se obtuvieron $k$ éxitos.
>
> **a.** Demostrar que la distribución posterior para $\theta$ es: $f(\theta\mid\y)=w_1^*\mathcal{BE}_1(\alpha_1+k,\,n-k+\beta_1)$ $+\,w_2^*\mathcal{BE}_2(\alpha_2+k,\,n-k+\beta_2)$, donde $w_1^*=\frac{L_1}{L_1+L_2}$ y $w_2^*=\frac{L_2}{L_1+L_2}$, siendo $L_i=w_i\dfrac{\Gamma(\alpha_i+\beta_i)}{\Gamma(\alpha_i)\Gamma(\beta_i)}\dfrac{\Gamma(\alpha_i+k)\Gamma(n-k+\beta_i)}{\Gamma(n+\alpha_i+\beta_i)}$, $i=1,2$.
>
> **b.** Demostrar que la distribución predictiva posterior para $\tilde y=\sum_{i=1}^m\tilde y_i$, el número de éxitos en una nueva muestra de tamaño $m$, es: $f(\tilde y\mid\y)=w_1^*\mathcal{BB}_1(m,\alpha_1+k,n-k+\beta_1)$ $+\,w_2^*\mathcal{BB}_2(m,\alpha_2+k,n-k+\beta_2)$.

:::dist
= Mixtura (diapositivas) @ \begin{gathered}f(\theta)=\sum_{i=1}^kw_if_i(\theta)\\f(\theta\mid\underline{y})=\sum_{i=1}^kw_i^*f_i(\theta\mid\underline{y})\end{gathered}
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
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from scipy.special import betaln
# Ejemplo 12: mixtura de betas
beta_priori = np.array([[6, 14], [7, 3]])
probs = np.array([1, 3]); s, f = 4, 6             # pesos a priori, éxitos y fracasos
print(beta_priori)
# lo que hace binomial.beta.mix: actualiza cada beta y el peso de cada una
beta_post = beta_priori + [s, f]
w = probs*np.exp(betaln(*beta_post.T) - betaln(*beta_priori.T))
probs_post = w/w.sum()
print(probs_post.round(7))
print(beta_post)

# Probabilidad posterior: la de cada beta, pesada
p = stats.beta.cdf(0.7, *beta_post.T) - stats.beta.cdf(0.3, *beta_post.T)
print(p.round(7))
print((probs_post @ p).round(7))

# Gráficos
theta = np.arange(0, 1.01, 0.01)
plt.plot(theta, 0.25*stats.beta.pdf(theta, 6, 14) + 0.75*stats.beta.pdf(theta, 7, 3), 'r'); plt.show()
plt.plot(theta, 0.4719616*stats.beta.pdf(theta, 10, 20) + 0.5280384*stats.beta.pdf(theta, 11, 9), 'b'); plt.show()

# Otras funciones importantes
# t escalada:  stats.t.cdf(q, nu, mu, sigma)

# Pareto:      stats.pareto.cdf(q, a, scale=b)
# beta prima:  stats.betaprime.cdf(q, shape1, shape2)
# F:           stats.f.cdf(q, df1, df2)

# Ejemplo 6: posterior
alpha, beta = 3, 7
n, suma_y = 15, 9
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(alpha_n, beta_n)

# triplot: priori, verosimilitud y posterior juntas
t = np.linspace(0.001, 0.999, 500)
for a, b, nombre in [(alpha, beta, 'a priori'), (suma_y + 1, n - suma_y + 1, 'verosimilitud'), (alpha_n, beta_n, 'posterior')]:
    plt.plot(t, stats.beta.pdf(t, a, b), label=nombre)
plt.legend(); plt.show()

# Probabilidad posterior: sf es 1 - cdf
print(stats.beta.sf(0.6, alpha_n, beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.betabinom.pmf(2, 5, alpha_n, beta_n).round(7))
#> [[ 6 14]
#>  [ 7  3]]
#> [0.4719616 0.5280384]
#> [[10 20]
#>  [11  9]]
#> [0.6359788 0.9055437]
#> 0.7783194
#> 12 13
#> 0.1142651
#> 0.2988506
```
:::

> **💡 Pistas**
>
> - Parte de Bayes con la suma en el numerador y en el denominador.
> - En cada término, completa la constante de la posterior conjugada.
> - La constante que sobra es L_i.

**Solución**

**Variable:** $y\in\{0,1\}$, $\underline{y}=(y_1,\dots,y_n)$, $\sum y_i=k$. **Parámetro:** $\theta\in(0,1)$

**Idea:** la mezcla se conserva. Cada componente aporta su posterior, y su peso se corrige con la probabilidad de los datos, $L_i$.

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta^y(1-\theta)^{1-y}},\qquad y\in\{0,1\}$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\theta^k(1-\theta)^{n-k}$$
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
? ver que queda otra mezcla (los pesos no están en las diapositivas: se deducen).
+ Partimos de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L}\,\ap{(w_1f_1+w_2f_2)}}{\int\ve{L}\,\ap{(w_1f_1+w_2f_2)}\,d\theta}$$
+ La suma sale de la integral. En cada componente se multiplica y se divide por $L_i^0=\int \ve{L}f_i\,d\theta$: así $\ve{L}f_i/L_i^0$ es la posterior conjugada del componente
$$\po{f(\theta\mid\y)}=\frac{w_1L_1^0\,\po{f_1(\theta\mid\y)}+w_2L_2^0\,\po{f_2(\theta\mid\y)}}{w_1L_1^0+w_2L_2^0}$$
+ La integral de cada componente es un núcleo de Beta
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
+ Resolvemos la del componente $i$, con Beta$(a_i=\alpha_i+k,\;b_i=\beta_i+n-k)$
$$\int_0^1\fu{\binom{m}{\tilde y}\theta^{\tilde y}(1-\theta)^{m-\tilde y}}\po{\frac{\theta^{a_i-1}(1-\theta)^{b_i-1}}{B(a_i,b_i)}}d\theta$$
+ Salen las constantes y queda el núcleo de otra Beta
$$=\binom{m}{\tilde y}\frac{1}{B(a_i,b_i)}\int_0^1\theta^{a_i+\tilde y-1}(1-\theta)^{b_i+m-\tilde y-1}d\theta=\binom{m}{\tilde y}\frac{B(a_i+\tilde y,\;b_i+m-\tilde y)}{B(a_i,b_i)}$$
+ Es una Beta-binomial$(m,a_i,b_i)$. Queda
$$\boxed{\pr{\begin{gathered}f(\tilde y\mid\y)=w_1^*\mathcal{BB}_1(m,\alpha_1+k,\beta_1+n-k)\\+w_2^*\mathcal{BB}_2(m,\alpha_2+k,\beta_2+n-k)\end{gathered}}}\;\;\blacksquare$$
:::

### 32. Pregunta 32: mixtura en Poisson

> **Enunciado**
>
> Sea el modelo de Poisson con parámetro $\theta$ y la mixtura de distribuciones conjugadas a priori dada por: $f(\theta)=w_1\mathcal G_1(\alpha_1,\beta_1)+w_2\mathcal G_2(\alpha_2,\beta_2)$. Suponga que se elige una muestra aleatoria de tamaño $n$, donde $\sum_{i=1}^ny_i=k$.
>
> **a.** Demostrar que la distribución posterior para $\theta$ es: $f(\theta\mid\y)=w_1^*\mathcal G_1(\alpha_1+k,n+\beta_1)$ $+\,w_2^*\mathcal G_2(\alpha_2+k,n+\beta_2)$, donde $w_1^*=\frac{L_1}{L_1+L_2}$ y $w_2^*=\frac{L_2}{L_1+L_2}$, siendo $L_i=w_i\dfrac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\dfrac{\Gamma(\alpha_i+k)}{(n+\beta_i)^{\alpha_i+k}}$, $i=1,2$.
>
> **b.** Demostrar que la distribución predictiva posterior para $\tilde y=\tilde y_i$ es: $f(\tilde y\mid\y)=w_1^*\mathcal{BN}_1(\alpha_1+k,n+\beta_1)$ $+\,w_2^*\mathcal{BN}_2(\alpha_2+k,n+\beta_2)$.
>
> **c.** Demostrar que la distribución predictiva posterior para $\tilde y=\sum_{i=1}^m\tilde y_i$, el número de eventos en una nueva muestra de tamaño $m$, es: $f(\tilde y\mid\y)=w_1^*\mathcal{BN}_1\left(\alpha_1+k,\frac{n+\beta_1}{m}\right)$ $+\,w_2^*\mathcal{BN}_2\left(\alpha_2+k,\frac{n+\beta_2}{m}\right)$.

:::dist
= Mixtura (diapositivas) @ \begin{gathered}f(\theta)=\sum_{i=1}^kw_if_i(\theta)\\f(\theta\mid\underline{y})=\sum_{i=1}^kw_i^*f_i(\theta\mid\underline{y})\end{gathered}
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
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from scipy.special import betaln
# Ejemplo 12: mixtura de betas
beta_priori = np.array([[6, 14], [7, 3]])
probs = np.array([1, 3]); s, f = 4, 6             # pesos a priori, éxitos y fracasos
print(beta_priori)
# lo que hace binomial.beta.mix: actualiza cada beta y el peso de cada una
beta_post = beta_priori + [s, f]
w = probs*np.exp(betaln(*beta_post.T) - betaln(*beta_priori.T))
probs_post = w/w.sum()
print(probs_post.round(7))
print(beta_post)

# Probabilidad posterior: la de cada beta, pesada
p = stats.beta.cdf(0.7, *beta_post.T) - stats.beta.cdf(0.3, *beta_post.T)
print(p.round(7))
print((probs_post @ p).round(7))

# Gráficos
theta = np.arange(0, 1.01, 0.01)
plt.plot(theta, 0.25*stats.beta.pdf(theta, 6, 14) + 0.75*stats.beta.pdf(theta, 7, 3), 'r'); plt.show()
plt.plot(theta, 0.4719616*stats.beta.pdf(theta, 10, 20) + 0.5280384*stats.beta.pdf(theta, 11, 9), 'b'); plt.show()

# Otras funciones importantes
# t escalada:  stats.t.cdf(q, nu, mu, sigma)

# Pareto:      stats.pareto.cdf(q, a, scale=b)
# beta prima:  stats.betaprime.cdf(q, shape1, shape2)
# F:           stats.f.cdf(q, df1, df2)

# Ejemplo 9: Poisson con priori gamma
y = [1, 0, 2, 0, 0, 0, 1, 0, 0, 0]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(alpha_n, beta_n)

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(1, alpha_n, scale=1/beta_n).round(7))

# Probabilidad predictiva posterior
print(stats.nbinom.cdf(2, alpha_n, beta_n/(1 + beta_n)).round(7))
#> [[ 6 14]
#>  [ 7  3]]
#> [0.4719616 0.5280384]
#> [[10 20]
#>  [11  9]]
#> [0.6359788 0.9055437]
#> 0.7783194
#> 6 11
#> 0.9624802
#> 0.9764601
```
:::

> **💡 Pistas**
>
> - Parte de Bayes con la suma en el numerador y en el denominador.
> - En cada término, completa la constante de la posterior conjugada.
> - La constante que sobra es L_i.

**Solución**

**Variable:** $y=0,1,2,\dots$, $\underline{y}=(y_1,\dots,y_n)$, $\sum y_i=k$. **Parámetro:** $\theta>0$

**Idea:** la mezcla se conserva. Cada componente aporta su posterior, y su peso se corrige con la probabilidad de los datos, $L_i$.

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
$$\ve{L(\theta\mid\y)}=\frac{\theta^ke^{-n\theta}}{\prod y_i!}$$
+ Tachamos $\prod y_i!$: no depende de $\theta$ y se cancela en los pesos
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
? ver que queda otra mezcla (los pesos no están en las diapositivas: se deducen).
+ Partimos de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L}\,\ap{(w_1f_1+w_2f_2)}}{\int\ve{L}\,\ap{(w_1f_1+w_2f_2)}\,d\theta}$$
+ La suma sale de la integral. En cada componente se multiplica y se divide por $L_i^0=\int \ve{L}f_i\,d\theta$: así $\ve{L}f_i/L_i^0$ es la posterior conjugada del componente
$$\po{f(\theta\mid\y)}=\frac{w_1L_1^0\,\po{f_1(\theta\mid\y)}+w_2L_2^0\,\po{f_2(\theta\mid\y)}}{w_1L_1^0+w_2L_2^0}$$
+ La integral de cada componente es un núcleo de Gamma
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
+ Resolvemos la del componente $i$, con Gamma$(a_i=\alpha_i+k,\;b_i=\beta_i+n)$
$$\int_0^\infty\fu{\frac{\theta^{\tilde y}e^{-\theta}}{\tilde y!}}\po{\frac{b_i^{a_i}\theta^{a_i-1}e^{-b_i\theta}}{\Gamma(a_i)}}d\theta$$
+ Salen las constantes y queda el núcleo de otra Gamma
$$=\frac{b_i^{a_i}}{\Gamma(a_i)\,\tilde y!}\int_0^\infty\theta^{a_i+\tilde y-1}e^{-(b_i+1)\theta}d\theta=\frac{b_i^{a_i}}{\Gamma(a_i)\,\tilde y!}\cdot\frac{\Gamma(a_i+\tilde y)}{(b_i+1)^{a_i+\tilde y}}$$
+ Se ordena en dos potencias: es una binomial negativa
$$=\frac{\Gamma(a_i+\tilde y)}{\Gamma(a_i)\,\tilde y!}\left(\frac{b_i}{b_i+1}\right)^{a_i}\left(\frac{1}{b_i+1}\right)^{\tilde y}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=w_1^*\mathcal{BN}(\alpha_1+k,\beta_1+n)+w_2^*\mathcal{BN}(\alpha_2+k,\beta_2+n)}}\;\;\blacksquare$$
:::

:::paso r Paso 6 (c). Predictiva posterior
? la suma de m observaciones. La diapositiva solo da el caso de una observación: se deduce.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int\fu{f(\tilde y\mid\theta)}\,\po{\big[w_1^*f_1(\theta\mid\y)+w_2^*f_2(\theta\mid\y)\big]}\,d\theta$$
+ La integral se separa en dos, una por componente
$$=w_1^*\int\fu{f(\tilde y\mid\theta)}\po{f_1(\theta\mid\y)}d\theta+w_2^*\int\fu{f(\tilde y\mid\theta)}\po{f_2(\theta\mid\y)}d\theta$$
+ Lo nuevo: $\tilde y\mid\theta\sim\mathcal P(m\theta)$
+ Resolvemos la del componente $i$, con Gamma$(a_i=\alpha_i+k,\;b_i=\beta_i+n)$
$$\int_0^\infty\fu{\frac{(m\theta)^{\tilde y}e^{-m\theta}}{\tilde y!}}\po{\frac{b_i^{a_i}\theta^{a_i-1}e^{-b_i\theta}}{\Gamma(a_i)}}d\theta$$
+ Salen las constantes y queda el núcleo de otra Gamma
$$=\frac{b_i^{a_i}\,m^{\tilde y}}{\Gamma(a_i)\,\tilde y!}\int_0^\infty\theta^{a_i+\tilde y-1}e^{-(b_i+m)\theta}d\theta=\frac{b_i^{a_i}\,m^{\tilde y}}{\Gamma(a_i)\,\tilde y!}\cdot\frac{\Gamma(a_i+\tilde y)}{(b_i+m)^{a_i+\tilde y}}$$
+ Se ordena en dos potencias: es una binomial negativa con tasa $b_i/m$
$$=\frac{\Gamma(a_i+\tilde y)}{\Gamma(a_i)\,\tilde y!}\left(\frac{b_i}{b_i+m}\right)^{a_i}\left(\frac{m}{b_i+m}\right)^{\tilde y}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=w_1^*\mathcal{BN}\left(\alpha_1+k,\tfrac{\beta_1+n}{m}\right)+w_2^*\mathcal{BN}\left(\alpha_2+k,\tfrac{\beta_2+n}{m}\right)}}\;\;\blacksquare$$
:::

### 33. Pregunta 33: mixtura en exponencial

> **Enunciado**
>
> Sea el modelo exponencial con parámetro $\theta$ y la mixtura de distribuciones conjugadas a priori dada por: $f(\theta)=w_1\mathcal G_1(\alpha_1,\beta_1)+w_2\mathcal G_2(\alpha_2,\beta_2)$. Suponga que se elige una muestra aleatoria de tamaño $n$, donde $\sum_{i=1}^ny_i=k$.
>
> **a.** Demostrar que la distribución posterior para $\theta$ es: $f(\theta\mid\y)=w_1^*\mathcal G_1(\alpha_1+n,k+\beta_1)$ $+\,w_2^*\mathcal G_2(\alpha_2+n,k+\beta_2)$, donde $w_1^*=\frac{L_1}{L_1+L_2}$ y $w_2^*=\frac{L_2}{L_1+L_2}$, siendo $L_i=w_i\dfrac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\dfrac{\Gamma(\alpha_i+n)}{(k+\beta_i)^{\alpha_i+n}}$, $i=1,2$.
>
> **b.** Demostrar que la distribución predictiva posterior para $\tilde y=\sum_{i=1}^m\tilde y_i$ es: $f(\tilde y\mid\y)=\sum_{i=1}^2w_i^*\dfrac{\Gamma(\alpha_i+n+m)}{\Gamma(m)\Gamma(\alpha_i+n)}\cdot\dfrac{(k+\beta_i)^{\alpha_i+n}\,\tilde y^{m-1}}{(\tilde y+k+\beta_i)^{m+\alpha_i+n}}$.

:::dist
= Mixtura (diapositivas) @ \begin{gathered}f(\theta)=\sum_{i=1}^kw_if_i(\theta)\\f(\theta\mid\underline{y})=\sum_{i=1}^kw_i^*f_i(\theta\mid\underline{y})\end{gathered}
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
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from scipy.special import betaln
# Ejemplo 12: mixtura de betas
beta_priori = np.array([[6, 14], [7, 3]])
probs = np.array([1, 3]); s, f = 4, 6             # pesos a priori, éxitos y fracasos
print(beta_priori)
# lo que hace binomial.beta.mix: actualiza cada beta y el peso de cada una
beta_post = beta_priori + [s, f]
w = probs*np.exp(betaln(*beta_post.T) - betaln(*beta_priori.T))
probs_post = w/w.sum()
print(probs_post.round(7))
print(beta_post)

# Probabilidad posterior: la de cada beta, pesada
p = stats.beta.cdf(0.7, *beta_post.T) - stats.beta.cdf(0.3, *beta_post.T)
print(p.round(7))
print((probs_post @ p).round(7))

# Gráficos
theta = np.arange(0, 1.01, 0.01)
plt.plot(theta, 0.25*stats.beta.pdf(theta, 6, 14) + 0.75*stats.beta.pdf(theta, 7, 3), 'r'); plt.show()
plt.plot(theta, 0.4719616*stats.beta.pdf(theta, 10, 20) + 0.5280384*stats.beta.pdf(theta, 11, 9), 'b'); plt.show()

# Otras funciones importantes
# t escalada:  stats.t.cdf(q, nu, mu, sigma)

# Pareto:      stats.pareto.cdf(q, a, scale=b)
# beta prima:  stats.betaprime.cdf(q, shape1, shape2)
# F:           stats.f.cdf(q, df1, df2)

# Ejemplo 10: exponencial con priori gamma
y = [0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007]
n = len(y)
alpha, beta = 45, 5
alpha_n = alpha + n
beta_n = beta + sum(y)
print(alpha_n, round(beta_n, 6))

# Probabilidad posterior: scale = 1/tasa
print(stats.gamma.cdf(10, alpha_n, scale=1/beta_n).round(7))
#> [[ 6 14]
#>  [ 7  3]]
#> [0.4719616 0.5280384]
#> [[10 20]
#>  [11  9]]
#> [0.6359788 0.9055437]
#> 0.7783194
#> 55 6.066
#> 0.7832084
```
:::

> **💡 Pistas**
>
> - Parte de Bayes con la suma en el numerador y en el denominador.
> - En cada término, completa la constante de la posterior conjugada.
> - La constante que sobra es L_i.

**Solución**

**Variable:** $y>0$, $\underline{y}=(y_1,\dots,y_n)$, $\sum y_i=k$. **Parámetro:** $\theta>0$

**Idea:** la mezcla se conserva. Cada componente aporta su posterior, y su peso se corrige con la probabilidad de los datos, $L_i$.

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\theta^ne^{-k\theta}$$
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
? ver que queda otra mezcla (los pesos no están en las diapositivas: se deducen).
+ Partimos de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L}\,\ap{(w_1f_1+w_2f_2)}}{\int\ve{L}\,\ap{(w_1f_1+w_2f_2)}\,d\theta}$$
+ La suma sale de la integral. En cada componente se multiplica y se divide por $L_i^0=\int \ve{L}f_i\,d\theta$: así $\ve{L}f_i/L_i^0$ es la posterior conjugada del componente
$$\po{f(\theta\mid\y)}=\frac{w_1L_1^0\,\po{f_1(\theta\mid\y)}+w_2L_2^0\,\po{f_2(\theta\mid\y)}}{w_1L_1^0+w_2L_2^0}$$
+ La integral de cada componente es un núcleo de Gamma
$$L_i^0=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\int_0^\infty\theta^{\alpha_i+n-1}e^{-(\beta_i+k)\theta}d\theta=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\cdot\frac{\Gamma(\alpha_i+n)}{(\beta_i+k)^{\alpha_i+n}}$$
+ Con $L_i=w_iL_i^0$. Queda
$$\boxed{\po{f(\theta\mid\y)=w_1^*\mathcal G(\alpha_1+n,\,\beta_1+k)+w_2^*\mathcal G(\alpha_2+n,\,\beta_2+k)}},\quad w_i^*=\frac{L_i}{L_1+L_2},\quad L_i=w_iL_i^0$$
:::

:::paso r Paso 5 (b). Predictiva posterior
? la suma de m observaciones. No está en las diapositivas: se deduce.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int\fu{f(\tilde y\mid\theta)}\,\po{\big[w_1^*f_1(\theta\mid\y)+w_2^*f_2(\theta\mid\y)\big]}\,d\theta$$
+ La integral se separa en dos, una por componente
$$=w_1^*\int\fu{f(\tilde y\mid\theta)}\po{f_1(\theta\mid\y)}d\theta+w_2^*\int\fu{f(\tilde y\mid\theta)}\po{f_2(\theta\mid\y)}d\theta$$
+ Lo nuevo: $\tilde y\mid\theta\sim\mathcal G(m,\theta)$
+ Resolvemos la del componente $i$, con Gamma$(a_i=\alpha_i+n,\;b_i=\beta_i+k)$
$$\int_0^\infty\fu{\frac{\theta^{m}\tilde y^{m-1}e^{-\theta\tilde y}}{\Gamma(m)}}\po{\frac{b_i^{a_i}\theta^{a_i-1}e^{-b_i\theta}}{\Gamma(a_i)}}d\theta$$
+ Salen las constantes y queda el núcleo de una Gamma$(a_i+m,\;b_i+\tilde y)$
$$=\frac{b_i^{a_i}\,\tilde y^{m-1}}{\Gamma(m)\Gamma(a_i)}\int_0^\infty\theta^{a_i+m-1}e^{-(b_i+\tilde y)\theta}d\theta=\frac{\Gamma(a_i+m)}{\Gamma(m)\,\Gamma(a_i)}\cdot\frac{b_i^{a_i}\,\tilde y^{m-1}}{(\tilde y+b_i)^{a_i+m}}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\sum_{i=1}^2w_i^*\,\frac{\Gamma(\alpha_i+n+m)}{\Gamma(m)\Gamma(\alpha_i+n)}\cdot\frac{(\beta_i+k)^{\alpha_i+n}\,\tilde y^{m-1}}{(\tilde y+\beta_i+k)^{\alpha_i+n+m}}}}\;\;\blacksquare$$
:::

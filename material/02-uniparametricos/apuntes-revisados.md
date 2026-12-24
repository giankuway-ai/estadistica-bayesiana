# Modelos uniparamétricos: apuntes revisados

## El esquema del capítulo

### 1. Etapas y tabla de modelos conjugados

<!-- en-practica -->

> [!note] Resumen añadido en la revisión.

**Etapas:** Variable (en palabras, $\underline{y}=(y_1,\dots,y_n)$ y dominio) → Dist. fundamental → F.V. → Dist. a priori → Dist. posterior → Dist. predictiva posterior.

| Dist. fundamental | Dist. a priori | Dist. posterior | Predictiva posterior |
|---|---|---|---|
| Bernoulli$(\theta)$ | Beta$(\alpha,\beta)$ | Beta$(\alpha+\sum y_i,\;\beta+n-\sum y_i)$ | Beta-binomial |
| Normal, $\sigma^2$ conocida | $\mathcal N(\mu_0,\tau_0^2)$ | $\mathcal N(\mu_n,\tau_n^2)$ | $\mathcal N(\mu_n,\tau_n^2+\sigma^2)$ |
| Normal, $\theta$ conocida | $\chi^2$-inv$(\nu_0,\sigma_0^2)$ | $\chi^2$-inv$(\nu_n,\sigma_n^2)$ | $\mathcal T_{\nu_n}(\theta,\sigma_n^2)$ |
| Poisson$(\theta)$ | Gamma$(\alpha,\beta)$ | Gamma$(\alpha+\sum y_i,\;\beta+n)$ | Binomial negativa |
| Exponencial$(\theta)$ | Gamma$(\alpha,\beta)$ | Gamma$(\alpha+n,\;\beta+\sum y_i)$ | Pareto |

> [!note] Tabla de **resumen para estudiar**. En el examen no se puede dar por sabida: solo valen las diapositivas, el código del profesor y las distribuciones de Gelman; lo demás se deduce.

**De dónde sale la tabla** (las diapositivas dan estos resultados, menos la t y la Pareto, que se deducen; aquí está el desarrollo, que también va en cada solución)

[[a Priori]] × [[v F.V.]] → [[p Posterior]] → [[r Integrar θ]] → [[r Predictiva]]

:::paso p Bernoulli–Beta: posterior
? juntar priori y verosimilitud.
+ Partimos de
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}\,\ve{\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}$$
+ Se suman exponentes. Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{BE}(\alpha_n=\alpha+\textstyle\sum y_i,\;\beta_n=\beta+n-\sum y_i)}}$$
:::

:::paso r Bernoulli–Beta: predictiva beta-binomial
? los éxitos en $m$ ensayos nuevos.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{\binom{m}{\tilde y}\theta^{\tilde y}(1-\theta)^{m-\tilde y}}\,\po{\frac{\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1}}{B(\alpha_n,\beta_n)}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\binom{m}{\tilde y}\frac{1}{B(\alpha_n,\beta_n)}\int_0^1\theta^{\alpha_n+\tilde y-1}(1-\theta)^{\beta_n+m-\tilde y-1}\,d\theta$$
+ La integral es el núcleo de una Beta y vale $B(\alpha_n+\tilde y,\;\beta_n+m-\tilde y)$. Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\binom{m}{\tilde y}\frac{B(\alpha_n+\tilde y,\;\beta_n+m-\tilde y)}{B(\alpha_n,\beta_n)}}}$$
:::

:::paso p Poisson y exponencial con priori Gamma: posterior
? las dos dan una Gamma.
+ Poisson
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}e^{-\beta\theta}}\,\ve{\theta^{\sum y_i}e^{-n\theta}}\;\Rightarrow\;\po{\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}$$
+ Exponencial
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}e^{-\beta\theta}}\,\ve{\theta^{n}e^{-\theta\sum y_i}}\;\Rightarrow\;\po{\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}$$
:::

:::paso r Poisson–Gamma: predictiva binomial negativa
? una observación nueva.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{\theta^{\tilde y}e^{-\theta}}{\tilde y!}}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\theta^{\alpha_n-1}e^{-\beta_n\theta}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)\,\tilde y!}\int_0^\infty\theta^{\alpha_n+\tilde y-1}e^{-(\beta_n+1)\theta}\,d\theta$$
+ La integral es el núcleo de una Gamma
$$=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)\,\tilde y!}\cdot\frac{\Gamma(\alpha_n+\tilde y)}{(\beta_n+1)^{\alpha_n+\tilde y}}$$
+ Queda, con $\alpha_n$ entero
$$\boxed{\pr{f(\tilde y\mid\y)=\binom{\tilde y+\alpha_n-1}{\alpha_n-1}\left(\frac{\beta_n}{\beta_n+1}\right)^{\alpha_n}\left(\frac{1}{\beta_n+1}\right)^{\tilde y}}}$$
:::

:::paso r Exponencial–Gamma: predictiva (Pareto desplazada)
? una observación nueva. No está en las diapositivas: se deduce.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\theta e^{-\theta\tilde y}}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\theta^{\alpha_n-1}e^{-\beta_n\theta}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\int_0^\infty\theta^{(\alpha_n+1)-1}e^{-(\beta_n+\tilde y)\theta}\,d\theta$$
+ Núcleo de una Gamma$(\alpha_n+1,\beta_n+\tilde y)$: la integral vale
$$\frac{\Gamma(\alpha_n+1)}{(\beta_n+\tilde y)^{\alpha_n+1}}=\frac{\alpha_n\Gamma(\alpha_n)}{(\beta_n+\tilde y)^{\alpha_n+1}}$$
+ Se cancela $\Gamma(\alpha_n)$. Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\frac{\alpha_n\,\beta_n^{\alpha_n}}{(\beta_n+\tilde y)^{\alpha_n+1}}}},\quad\tilde y>0$$
+ $\tilde w=\tilde y+\beta_n$ es Pareto$(\alpha_n,\beta_n)$
:::

## Modelo Bernoulli

### 2. Ejemplo 6: tratamiento para el cáncer

> **Enunciado**
>
> Un médico propone un nuevo tratamiento para una forma de cáncer. Sea $\theta$ la proporción de pacientes con el nuevo tratamiento que sobreviven más de seis meses. Se considera que $\theta\sim\mathcal{BE}(\alpha=3,\beta=7)$.
>
> **1.** Una muestra de 15 pacientes recibió el tratamiento y 9 sobrevivieron más de seis meses. Hallar la distribución posterior.
>
> **2.** Calcular la probabilidad posterior que la proporción de pacientes con el nuevo tratamiento que sobreviven más de seis meses sea mayor del 60 %.

**Variable:** $y=1$ si el paciente sobrevive más de 6 meses, $0$ si no. $\underline{y}=(y_1,\dots,y_{15})$, $\sum y_i=9$

:::dist
Fundamental @ B @ y\mid\theta @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
:::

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
$$\ve{L(\theta\mid\y)}=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}=\theta^{9}(1-\theta)^{6}$$
+ Identificamos los datos: $n=15$, $\sum y_i=9$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{9}(1-\theta)^{6}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos.
+ Partimos de la función completa
$$\ap{f(\theta)=\frac{\Gamma(3+7)}{\Gamma(3)\Gamma(7)}\theta^{3-1}(1-\theta)^{7-1}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \theta^{2}(1-\theta)^{6}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}\;\ve{\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}$$
+ Se juntan las bases iguales: es el núcleo de una Beta
$$\po{=\theta^{(\alpha+\sum y_i)-1}(1-\theta)^{(\beta+n-\sum y_i)-1}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}$$
+ Identificamos las partes: $\ap{\alpha=3,\ \beta=7}$, $\ve{n=15,\ \sum y_i=9}$
+ Reemplazamos
$$\alpha_n=\ap{3}+\ve{9}=12,\qquad\beta_n=\ap{7}+\ve{15-9}=13$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{\Gamma(25)}{\Gamma(12)\Gamma(13)}\theta^{11}(1-\theta)^{12}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? que la proporción supere 0.6.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta>0.6\mid\y)}$$
+ En R
```r
alpha <- 3
beta <- 7
n <- 15
suma.y <- 9
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
1 - pbeta(0.6, shape1 = alpha.n, shape2 = beta.n)
#> [1] 0.1142651
```
```python
from scipy import stats
alpha = 3; beta = 7
n = 15; suma_y = 9
alpha_n = suma_y + alpha
beta_n = n - suma_y + beta
print(stats.beta.sf(0.6, alpha_n, beta_n).round(7))   # sf es 1 - cdf
#> 0.1142651
```
+ Queda
$$\boxed{\po{\Pr(\theta>0.6\mid\y)}=0.1142651}$$
:::

### 3. Ejemplo 6: predictiva posterior

![foto 3](fotos-revisados/16-261210-WA0018.jpg)

> **Enunciado**
>
> **3.** ¿Cuál es la probabilidad que en una nueva muestra de 5 pacientes solo 2 de ellos sobrevivan más de seis meses?

:::dist
Predictiva @ BB @ \tilde y\mid\underline{y} @ m @ \alpha_n @ \beta_n
:::

:::paso r Paso 1. Predictiva posterior
? cuántos éxitos habrá en una **nueva** muestra de 5.
+ Partimos de la fórmula (θ continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ La fundamental de lo nuevo es la suma de 5 Bernoulli
$$\fu{\tilde y=\sum_{i=1}^{5}\tilde y_i\mid\theta\sim\mathcal{BI}(5,\theta)}$$
+ Reemplazamos las dos en la integral
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{\binom{5}{\tilde y}\theta^{\tilde y}(1-\theta)^{5-\tilde y}}\;\po{\frac{\theta^{12-1}(1-\theta)^{13-1}}{B(12,13)}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\binom{5}{\tilde y}\frac{1}{B(12,13)}\int_0^1\theta^{12+\tilde y-1}(1-\theta)^{13+5-\tilde y-1}\,d\theta$$
+ La integral es el núcleo de una Beta
$$=B(12+\tilde y,\;13+5-\tilde y)$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal{BB}(5,\,12,\,13)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\binom{5}{\tilde y}\frac{B(12+\tilde y,\;13+5-\tilde y)}{B(12,\,13)}},\quad\tilde y=0,\dots,5$$
:::

:::paso r Paso 2. Probabilidad predictiva
? que solo 2 de los 5 sobrevivan más de seis meses.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y=2\mid\y)}$$
+ En R, `dbbinom` da la probabilidad de un solo valor
```r
library(extraDistr)
alpha.n <- 12
beta.n <- 13
dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)
#> [1] 0.2988506
```
```python
from scipy import stats
alpha_n = 12; beta_n = 13
print(stats.betabinom.pmf(2, 5, alpha_n, beta_n).round(7))
#> 0.2988506
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y=2\mid\y)}=0.2988506}$$
:::

## Normal con varianza conocida (caso 1)

### 4. Variable, dist. fundamental y F.V.

![foto 4](fotos-revisados/01-261203-WA0122.jpg)

Hay dos casos del modelo normal con un parámetro:

- **Caso 1:** se desconoce la media $\theta$; $\sigma^2$ es conocida.
- **Caso 2:** se desconoce $\sigma^2$; la media $\theta$ es conocida.

**El camino de las demostraciones** (1 a 9):

[[f Normal de una observación]] → [[v F.V. sin lo que no tiene θ]] × [[a Priori normal]] → [[p Completar cuadrados]] → [[r Integrar θ]]

**Variable:** $y$ continua, $\underline{y}=(y_1,y_2,\dots,y_n)$. **Dominio:** $y\in\mathbb{R}$. **Parámetro:** $\theta\in\mathbb R$

:::paso f Demostración 1. Dist. fundamental
? cómo se genera **una** observación.
+ Partimos de la normal
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{1}{2\sigma^2}(y-\theta)^2\right\}}$$
+ Todo lo que no tiene $\theta$ es constante
$$\fu{f(y\mid\theta)\propto\exp\left\{-\frac{1}{2\sigma^2}(y-\theta)^2\right\}}$$
:::

:::paso v Demostración 2. F.V.
? la información de toda la muestra.
+ Partimos del producto (observaciones independientes)
$$\ve{L(\theta\mid\y)}\propto\prod_{i=1}^n\exp\left\{-\frac{1}{2\sigma^2}(y_i-\theta)^2\right\}$$
+ Producto de exponenciales: los exponentes se suman
$$\ve{L(\theta\mid\y)}\propto\exp\left\{-\frac{1}{2\sigma^2}\sum_{i=1}^n(y_i-\theta)^2\right\}$$
:::

### 5. Simplificar la F.V.

![foto 5](fotos-revisados/02-260905-WA0003.jpg)

:::paso v Demostración 3. Dejar solo lo que tiene θ
? llegar a la forma de una normal en $\theta$.
+ Desarrollamos el cuadrado
$$\sum(y_i-\theta)^2=\sum y_i^2-2\theta\sum y_i+n\theta^2$$
+ Tachamos lo que no depende de $\theta$ y usamos $\sum y_i=n\bar y$
$$\sum(y_i-\theta)^2=\cancel{\sum y_i^2}-2\theta n\bar y+n\theta^2$$
+ Factorizamos $n$. Queda
$$\boxed{\ve{L(\theta\mid\y)\propto\exp\left\{-\frac{n}{2\sigma^2}\left(\theta^2-2\theta\bar y\right)\right\}}}$$
:::

### 6. Dist. a priori y planteo de la posterior

![foto 6](fotos-revisados/03-261203-WA0115.jpg)

:::paso a Demostración 4. Dist. a priori conjugada
? escribirla con la misma forma que la F.V.
+ Partimos de $\ap{\theta\sim\mathcal N(\mu_0,\tau_0^2)}$
$$\ap{f(\theta)\propto\exp\left\{-\frac{1}{2\tau_0^2}(\theta-\mu_0)^2\right\}}$$
+ Desarrollamos el cuadrado y tachamos $\mu_0^2$
$$\ap{f(\theta)\propto\exp\left\{-\frac{1}{2\tau_0^2}\left(\theta^2-2\theta\mu_0+\cancel{\mu_0^2}\right)\right\}}$$
:::

### 7. Dist. posterior: completar la normal

![foto 7](fotos-revisados/04-261203-WA0123.jpg)

:::paso p Demostración 5. Dist. posterior
? reconocer qué distribución queda para $\theta$.
+ Partimos de priori × verosimilitud
$$\po{f(\theta\mid\y)}\propto\ve{\exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}}\,\ap{\exp\left\{-\frac{1}{2\tau_0^2}(\theta^2-2\theta\mu_0)\right\}}$$
+ Sumamos exponentes con denominador común $\sigma^2\tau_0^2$
$$\exp\left\{-\frac{1}{2\sigma^2\tau_0^2}\left(n\tau_0^2\theta^2-2\theta n\tau_0^2\bar y+\sigma^2\theta^2-2\theta\sigma^2\mu_0\right)\right\}$$
+ Agrupamos $\theta^2$ y $\theta$
$$\exp\left\{-\frac{1}{2\sigma^2\tau_0^2}\left[\theta^2(n\tau_0^2+\sigma^2)-2\theta(n\tau_0^2\bar y+\sigma^2\mu_0)\right]\right\}$$
+ Sacamos factor común el coeficiente de $\theta^2$
$$\exp\left\{-\frac{n\tau_0^2+\sigma^2}{2\sigma^2\tau_0^2}\left(\theta^2-2\theta\,\frac{n\tau_0^2\bar y+\sigma^2\mu_0}{n\tau_0^2+\sigma^2}\right)\right\}$$
+ Comparamos con $\exp\{-\frac{1}{2\tau_n^2}(\theta^2-2\theta\mu_n)\}$ y dividimos arriba y abajo entre $\sigma^2\tau_0^2$
$$\po{\tau_n^2=\frac{1}{\frac{1}{\tau_0^2}+\frac{n}{\sigma^2}},\qquad\mu_n=\frac{\frac{1}{\tau_0^2}\mu_0+\frac{n}{\sigma^2}\bar y}{\frac{1}{\tau_0^2}+\frac{n}{\sigma^2}}}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal N(\mu_n,\tau_n^2)}}$$
:::

**Qué dice el resultado**

La **precisión** es $1/\text{varianza}$. En la posterior las precisiones **se suman**, y la media es un promedio ponderado por ellas:

$$\po{\frac{1}{\tau_n^2}}=\ap{\frac{1}{\tau_0^2}}+\ve{\frac{n}{\sigma^2}},\qquad\po{\mu_n}=w\,\ap{\mu_0}+(1-w)\,\ve{\bar y},\qquad w=\frac{1/\tau_0^2}{1/\tau_0^2+n/\sigma^2}$$

| Si… | Entonces |
|---|---|
| hay muchos datos ($n$ grande) | $w\to0$: manda la muestra, $\mu_n\to\bar y$ |
| la priori es muy segura ($\tau_0^2$ pequeña) | $w\to1$: manda la priori |
| la priori es muy vaga ($\tau_0^2\to\infty$) | $\theta\mid\y\sim\mathcal N(\bar y,\sigma^2/n)$: la de Jeffreys |

**Con el Ejemplo 7:** $\ap{\mu_0=0,\ \tau_0^2=100}$ y $\ve{\bar y=-3.84,\ n=8,\ \sigma^2=25}$ dan $w=0.03$. La priori es tan ancha que la posterior casi copia a la verosimilitud.

![Diagrama: priori, verosimilitud y posterior del Ejemplo 7](diagramas/normal-posterior.svg)

### 8. Predictiva posterior: planteo

![foto 8](fotos-revisados/05-261203-WA0116.jpg)

**Variable:** $\tilde y$, una nueva observación. **Dominio:** $\tilde y\in\mathbb{R}$

:::paso r Demostración 6. Plantear y juntar en θ
? quitar $\theta$ de $\fu{f(\tilde y\mid\theta)}$ usando la posterior.
+ Partimos de la definición
$$\pr{f(\tilde y\mid\y)}=\int_{-\infty}^{\infty}\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Reemplazamos las dos normales, sin constantes
$$\propto\int_{-\infty}^{\infty}\fu{\exp\left\{-\frac{(\tilde y-\theta)^2}{2\sigma^2}\right\}}\,\po{\exp\left\{-\frac{(\theta-\mu_n)^2}{2\tau_n^2}\right\}}d\theta$$
+ Desarrollamos; lo que tiene solo $\tilde y$ sale de la integral
$$\propto e^{-\tilde y^2/(2\sigma^2)}\int_{-\infty}^{\infty}\exp\left\{-\frac{1}{2\sigma^2}(\theta^2-2\theta\tilde y)-\frac{1}{2\tau_n^2}(\theta^2-2\theta\mu_n)\right\}d\theta$$
+ El exponente se agrupa como en la posterior, con $v^2=\dfrac{\sigma^2\tau_n^2}{\tau_n^2+\sigma^2}$ y $c=\dfrac{\tilde y\tau_n^2+\mu_n\sigma^2}{\tau_n^2+\sigma^2}$
$$\propto e^{-\tilde y^2/(2\sigma^2)}\int_{-\infty}^{\infty}\exp\left\{-\frac{1}{2v^2}\left(\theta^2-2\theta c\right)\right\}d\theta$$
:::

### 9. Predictiva posterior: integrar θ

![foto 9](fotos-revisados/07-261210-WA0006.jpg)

:::paso r Demostración 7. Completar el cuadrado e integrar
? que la integral sea la de una normal completa.
+ Sumamos y restamos $c^2$
$$\theta^2-2\theta c=(\theta-c)^2-c^2$$
+ El término con $c^2$ no tiene $\theta$: sale de la integral ($c$ sí tiene $\tilde y$, no se tacha)
$$\propto e^{-\tilde y^2/(2\sigma^2)}\,e^{c^2/(2v^2)}\int_{-\infty}^{\infty}\exp\left\{-\frac{(\theta-c)^2}{2v^2}\right\}d\theta$$
+ La integral vale $\sqrt{2\pi}\,v$, que no depende de $\tilde y$
$$\propto\exp\left\{-\frac{\tilde y^2}{2\sigma^2}+\frac{(\tilde y\tau_n^2+\mu_n\sigma^2)^2}{2\sigma^2\tau_n^2(\tau_n^2+\sigma^2)}\right\}$$
:::

### 10. Predictiva posterior: resultado

![foto 10](fotos-revisados/06-261203-WA0103.jpg)

:::paso r Demostración 8. Simplificar
? reconocer la distribución de $\tilde y$.
+ Denominador común $2\sigma^2\tau_n^2(\tau_n^2+\sigma^2)$; el numerador es
$$-\tilde y^2\tau_n^2(\tau_n^2+\sigma^2)+\tilde y^2\tau_n^4+2\tilde y\tau_n^2\mu_n\sigma^2+\mu_n^2\sigma^4$$
+ Se cancela $\tilde y^2\tau_n^4$ y se tacha $\mu_n^2\sigma^4$, que no tiene $\tilde y$
$$-\tilde y^2\tau_n^2\sigma^2+2\tilde y\mu_n\tau_n^2\sigma^2$$
+ Se simplifica $\sigma^2\tau_n^2$ con el denominador
$$\pr{f(\tilde y\mid\y)\propto\exp\left\{-\frac{1}{2(\tau_n^2+\sigma^2)}\left(\tilde y^2-2\tilde y\mu_n\right)\right\}}$$
+ Queda
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal N(\mu_n,\;\tau_n^2+\sigma^2)}}$$
:::

:::paso r Demostración 9. Suma y promedio de m nuevas
? la predictiva de $\sum\tilde y_i$ y de $\bar{\tilde y}$. No está en las diapositivas: se deduce.
+ Partimos de la suma de normales independientes, dado $\theta$
$$\fu{\tilde y=\sum_{i=1}^m\tilde y_i\mid\theta\sim\mathcal N(m\theta,\;m\sigma^2)}$$
+ Se escribe como $\tilde y=m\theta+e$, con $e\sim\mathcal N(0,m\sigma^2)$ independiente de $\theta$, y $\po{\theta\mid\y\sim\mathcal N(\mu_n,\tau_n^2)}$
+ Suma de normales independientes: se suman medias y varianzas
$$\boxed{\pr{\sum\tilde y_i\mid\y\sim\mathcal N(m\mu_n,\;m^2\tau_n^2+m\sigma^2)}}$$
+ El promedio es la suma entre $m$: la media se divide entre $m$ y la varianza entre $m^2$
$$\boxed{\pr{\bar{\tilde y}\mid\y\sim\mathcal N\left(\mu_n,\;\tau_n^2+\frac{\sigma^2}{m}\right)}}$$
:::

**Qué dice el resultado**

La varianza de la predictiva tiene **dos fuentes**: lo que todavía no se sabe de $\theta$ ($\tau_n^2$) y la variabilidad propia de una observación ($\sigma^2$). Por eso la predictiva siempre es más ancha que la posterior. Con muchos datos $\tau_n^2\to0$, pero $\sigma^2$ no desaparece.

![Diagrama: posterior frente a las predictivas del Ejemplo 7](diagramas/normal-predictiva.svg)

### 11. Ejemplo 7: presión sanguínea

> **Enunciado**
>
> Un pequeño estudio piloto evaluó la efectividad de una droga experimental en el control de la presión sanguínea de pacientes con moderada hipertensión. El cambio en la presión sanguínea de los pacientes (en mmHg) después de tomar la droga tiene una distribución normal con media desconocida y variancia 25.
>
> El experimento fue llevado a cabo con una muestra de 8 pacientes obteniéndose los siguientes resultados (valores negativos significan que la droga disminuyó la presión sanguínea, valores positivos que la incrementó): 3.7, −6.7, 10.5, −6.1, −17.6, 2.3, −7.9 y −8.9.
>
> **1.** Obtener la distribución posterior para la media a partir de una distribución a priori $\theta\sim\mathcal N(0,100)$.
>
> **2.** Calcular la probabilidad posterior de que el cambio promedio en la presión sanguínea de los pacientes sea menor que cero.
>
> **3.** Hallar la distribución predictiva posterior para el cambio en la presión sanguínea de un nuevo paciente. Calcular la probabilidad que la droga disminuya su presión sanguínea.

**Variable:** $y$: cambio en la presión (mmHg; negativo = bajó), $y\in\mathbb R$. $\underline{y}=(y_1,\dots,y_8)$, $\bar y=-3.8375$. **Parámetro:** $\theta\in\mathbb R$, cambio promedio

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
Posterior @ N @ \theta\mid\underline{y} @ \mu_n @ \tau_n^2
Predictiva (una) @ N @ \tilde y\mid\underline{y} @ \mu_n @ \tau_n^2+\sigma^2
:::

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de la normal con $\sigma^2=25$ conocida
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}\propto\exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}$$
+ Tachamos $\sum y_i^2$ (no depende de $\theta$) e identificamos $n=8$, $\bar y=-3.8375$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos.
+ Partimos de la función completa
$$\ap{f(\theta)=\frac{1}{\sqrt{2\pi\cdot 100}}\exp\left\{-\frac{\theta^2}{2\cdot 100}\right\}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \exp\left\{-\frac{\theta^2}{2\cdot 100}\right\}}}$$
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
+ Identificamos las partes: $\ap{\mu_0=0,\ \tau_0^2=100}$, $\ve{n=8,\ \bar y=-3.8375}$, $\fu{\sigma^2=25}$
+ Reemplazamos
$$\tau_n^2=\left(\frac{1}{\ap{100}}+\frac{\ve{8}}{\fu{25}}\right)^{-1}=3.03030303$$
$$\mu_n=3.03030303\left(\frac{\ap{0}}{\ap{100}}+\frac{\ve{8(-3.8375)}}{\fu{25}}\right)=-3.7212121$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{1}{\sqrt{2\pi\cdot3.03030303}}\exp\left\{-\frac{(\theta+3.7212121)^2}{2\cdot3.03030303}\right\}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? que el cambio promedio sea negativo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta<0\mid\y)}$$
+ En R
```r
y <- c(3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9)
sigma2 <- 25
n <- length(y)
mu.0 <- 0
tau2.0 <- 100
mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n
pnorm(0, mean = mu.n, sd = sqrt(tau2.n))
#> [1] -3.721212
#> [1] 3.030303
#> [1] 0.9837284
```
```python
import numpy as np
from scipy import stats
y = [3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9]
sigma2 = 25; n = len(y)
mu_0 = 0; tau2_0 = 100
mu_n = (mu_0/tau2_0 + n*np.mean(y)/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(round(mu_n, 7), round(tau2_n, 7))
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n)).round(7))
#> -3.7212121 3.030303
#> 0.9837284
```
+ Queda
$$\boxed{\po{\Pr(\theta<0\mid\y)}=0.9837284}$$
:::

:::paso r Paso 6. Predictiva posterior
? el cambio de presión de **un** nuevo paciente.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_{-\infty}^{\infty}\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Fundamental de lo nuevo
$$\fu{\tilde y\mid\theta\sim\mathcal N(\theta,\sigma^2)}$$
+ Reemplazamos las dos normales en la integral (sin constantes)
$$\pr{f(\tilde y\mid\y)}\propto\int_{-\infty}^{\infty}\fu{e^{-(\tilde y-\theta)^2/(2\sigma^2)}}\;\po{e^{-(\theta-\mu_n)^2/(2\tau_n^2)}}\,d\theta$$
+ Se completa el cuadrado en $\theta$, con $\hat\theta=\dfrac{\tilde y/\sigma^2+\mu_n/\tau_n^2}{1/\sigma^2+1/\tau_n^2}$
$$\frac{(\tilde y-\theta)^2}{\sigma^2}+\frac{(\theta-\mu_n)^2}{\tau_n^2}=\left(\tfrac1{\sigma^2}+\tfrac1{\tau_n^2}\right)(\theta-\hat\theta)^2+\frac{(\tilde y-\mu_n)^2}{\sigma^2+\tau_n^2}$$
+ La integral en $\theta$ es una constante (núcleo normal) y se tacha. Queda el núcleo de una normal
$$\pr{f(\tilde y\mid\y)\propto\exp\left\{-\frac{(\tilde y-\mu_n)^2}{2(\sigma^2+\tau_n^2)}\right\}}$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal N(\mu_n,\;\tau_n^2+\sigma^2)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\frac{1}{\sqrt{2\pi\cdot28.030303}}\exp\left\{-\frac{(\tilde y+3.7212121)^2}{2\cdot28.030303}\right\}}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y<0\mid\y)}$$
+ En R, `pnorm` recibe la **desviación**
```r
pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))
#> [1] 0.7589294
```
```python
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n + sigma2)).round(7))
#> 0.7589294
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y<0\mid\y)}=0.7589294}$$
:::

## Normal con media conocida (caso 2)

### 12. F.V., priori y posterior

> [!note] Resumen de la diapositiva "Caso 2: modelo normal con media conocida".

**El camino de las demostraciones** (10 a 15):

[[f Normal de una observación]] → [[v Potencia de σ² por exponencial]] × [[a χ² inversa]] → [[p Juntar bases]] → [[r Integrar σ²: sale una t]]

**Variable:** $y$ continua, $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y\in\mathbb{R}$. **Parámetro:** $\sigma^2>0$

:::paso f Demostración 10. Dist. fundamental
? ahora el desconocido es $\sigma^2$, con $\theta$ conocido.
+ Partimos de la normal; la constante $\frac{1}{\sqrt{2\pi}}$ se tacha, $\sigma$ **no**
$$\fu{f(y\mid\sigma^2)\propto(\sigma^2)^{-1/2}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}}$$
:::

:::paso v Demostración 11. F.V.
? la información de toda la muestra sobre $\sigma^2$.
+ Partimos del producto: se suman los exponentes, $n$ veces $-\frac12$
$$\boxed{\ve{L(\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}}}$$
:::

:::paso a Demostración 12. Dist. a priori
? $\chi^2$ inversa escalada, sin constantes.
+ Partimos de $\ap{\sigma^2\sim\chi^2\text{-inv}(\nu_0,\sigma_0^2)}$
$$\ap{f(\sigma^2)\propto(\sigma^2)^{-(\nu_0/2+1)}\exp\left\{-\frac{\nu_0\sigma_0^2}{2\sigma^2}\right\}}$$
:::

:::paso p Demostración 13. Dist. posterior
? reconocer otra $\chi^2$ inversa escalada.
+ Partimos de priori × verosimilitud
$$\po{f(\sigma^2\mid\y)}\propto\ve{(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}}\,\ap{(\sigma^2)^{-(\nu_0/2+1)}e^{-\nu_0\sigma_0^2/(2\sigma^2)}}$$
+ Juntamos las bases iguales
$$\po{(\sigma^2)^{-\left(\frac{\nu_0+n}{2}+1\right)}\exp\left\{-\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Para que sea $(\sigma^2)^{-(\nu_n/2+1)}e^{-\nu_n\sigma_n^2/(2\sigma^2)}$ se necesita
$$\nu_n=\nu_0+n,\qquad\nu_n\sigma_n^2=\nu_0\sigma_0^2+\sum(y_i-\theta)^2$$
+ Queda
$$\boxed{\po{\sigma^2\mid\y\sim\chi^2\text{-inv}\left(\nu_n,\;\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_n}\right)}}$$
:::

**Qué dice el resultado**

$\ap{\nu_0}$ funciona como el **tamaño de muestra de la priori** y $\po{\sigma_n^2}$ es un promedio ponderado:

$$\po{\sigma_n^2}=\frac{\ap{\nu_0}\,\ap{\sigma_0^2}+\ve{n}\,\ve{s^2}}{\ap{\nu_0}+\ve{n}},\qquad\ve{s^2=\frac{\sum(y_i-\theta)^2}{n}}$$

**Con el Ejemplo 8:** $\ap{\nu_0=4}$ frente a $\ve{n=14}$, así que pesan más los datos.

![Diagrama: priori y posterior de la varianza en el Ejemplo 8](diagramas/varianza-posterior.svg)

### 13. Predictiva posterior con varianza desconocida

![foto 13](fotos-revisados/08-261210-WA0007.jpg)

**Variable:** $\tilde y$, una nueva observación. **Dominio:** $\tilde y\in\mathbb{R}$

:::paso r Demostración 14. Predictiva de una observación
? quitar $\sigma^2$. El resultado **no** está en las diapositivas: se deduce.
+ Partimos de la definición
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{f(\tilde y\mid\sigma^2)}\,\po{f(\sigma^2\mid\y)}\,d\sigma^2$$
+ Reemplazamos
$$\propto\int_0^\infty\fu{(\sigma^2)^{-1/2}e^{-(\tilde y-\theta)^2/(2\sigma^2)}}\,\po{(\sigma^2)^{-(\nu_n/2+1)}e^{-\nu_n\sigma_n^2/(2\sigma^2)}}\,d\sigma^2$$
+ Juntamos las bases iguales
$$\int_0^\infty(\sigma^2)^{-\left(\frac{\nu_n+1}{2}+1\right)}\exp\left\{-\frac{\nu_n\sigma_n^2+(\tilde y-\theta)^2}{2\sigma^2}\right\}d\sigma^2$$
+ Es el núcleo de otra $\chi^2$ inversa (una gamma inversa): la integral vale
$$\Gamma\left(\tfrac{\nu_n+1}{2}\right)\left[\frac{\nu_n\sigma_n^2+(\tilde y-\theta)^2}{2}\right]^{-\frac{\nu_n+1}{2}}$$
+ Sacamos $\nu_n\sigma_n^2$ del corchete y lo tachamos
$$\left[\cancel{\nu_n\sigma_n^2}\left(1+\frac{1}{\nu_n}\left(\frac{\tilde y-\theta}{\sigma_n}\right)^2\right)\right]^{-\frac{\nu_n+1}{2}}$$
+ Es el núcleo de una t de Student. Queda
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal T_{\nu_n}(\theta,\;\sigma_n^2)}}$$
:::

:::paso r Demostración 15. Suma y promedio de m nuevas
? solo cambia la fundamental de lo nuevo. Tampoco está en las diapositivas: se deduce.
+ Para la suma: $\fu{\tilde y=\sum\tilde y_i\mid\sigma^2\sim\mathcal N(m\theta,\;m\sigma^2)}$. Se reemplaza en la integral y se juntan las bases
$$\int_0^\infty(\sigma^2)^{-\left(\frac{\nu_n+1}{2}+1\right)}\exp\left\{-\frac{\nu_n\sigma_n^2+(\tilde y-m\theta)^2/m}{2\sigma^2}\right\}d\sigma^2\propto\left[1+\frac{(\tilde y-m\theta)^2}{\nu_n\,m\sigma_n^2}\right]^{-\frac{\nu_n+1}{2}}$$
+ Queda
$$\boxed{\pr{\sum\tilde y_i\mid\y\sim\mathcal T_{\nu_n}(m\theta,\;m\sigma_n^2)}}$$
+ Para el promedio: $\fu{\bar{\tilde y}\mid\sigma^2\sim\mathcal N(\theta,\;\sigma^2/m)}$. En la integral, el término es $m(\bar{\tilde y}-\theta)^2$
$$\boxed{\pr{\bar{\tilde y}\mid\y\sim\mathcal T_{\nu_n}(\theta,\;\sigma_n^2/m)}}$$
:::

**¿Por qué una t y no una normal?** Si $\sigma^2$ se conociera, la predictiva sería normal. Como hay que promediar sobre todos los valores posibles de $\sigma^2$, quedan **colas más pesadas**: los valores lejanos son más probables. Cuando $\nu_n$ crece, la t se acerca a la normal.

![Diagrama: colas de la t frente a la normal](diagramas/t-colas.svg)

### 14. Ejemplo 8: máquina empaquetadora

![foto 14](fotos-revisados/09-261210-WA0016.jpg)

> **Enunciado**
>
> Una máquina empaqueta un determinado producto de tal manera que el peso de los paquetes se distribuye normalmente con una media igual a 500 gramos. Últimamente se ha recibido un número importante de quejas relacionadas al peso de los paquetes por lo que se considera la posibilidad que el proceso no se encuentre funcionando de forma correcta. El proceso de control de calidad toma en cuenta la variabilidad que es un indicador de confiabilidad del producto. Se considera que el proceso se encuentra bajo control cuando la varianza no supera los 0.05 gramos².
>
> Se elige al azar una muestra de 14 paquetes cuyos pesos (en gramos) son: 499.75 · 500.42 · 500.20 · 500.16 · 500.26 · 500.18 · 500.06 · 500.10 · 500.28 · 499.85 · 500.27 · 499.75 · 499.81 · 499.95.
>
> Suponga que a priori: $\sigma^2\sim\chi^2\text{-inv}(\nu_0=4,\ \sigma_0^2=0.025)$.
>
> **1.** Hallar la distribución posterior.
>
> **2.** Calcular la probabilidad posterior que el proceso se encuentre fuera de control.

**Variable:** $y$: peso de un paquete (g), $y\in\mathbb R$ por el modelo normal. $\underline{y}=(y_1,\dots,y_{14})$. **Parámetro:** $\sigma^2>0$, con $\theta=500$ conocida

:::dist
Fundamental @ N @ y\mid\sigma^2 @ \theta @ \sigma^2
A priori @ CI @ \sigma^2 @ \nu_0 @ \sigma_0^2
Posterior @ CI @ \sigma^2\mid\underline{y} @ \nu_n @ \sigma_n^2
:::

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de la normal con media conocida $\theta=500$
$$\fu{f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y-500)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\sigma^2$.
+ Partimos del producto de las fundamentales (observaciones independientes)
$$\ve{L(\sigma^2\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \sigma^2)}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\sigma^2\mid\y)}\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}$$
+ Identificamos $n=14$ y $\sum(y_i-500)^2=0.693$
+ Queda
$$\boxed{\ve{L(\sigma^2\mid\y)\propto (\sigma^2)^{-14/2}\exp\left\{-\frac{0.693}{2\sigma^2}\right\}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\sigma^2$ antes de ver los datos.
+ Partimos de la función completa
$$\ap{f(\sigma^2)=\frac{(4/2)^{4/2}}{\Gamma(4/2)}(0.025)^{4/2}(\sigma^2)^{-(4/2+1)}e^{-\frac{4\cdot0.025}{2\sigma^2}}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\sigma^2)\propto (\sigma^2)^{-(4/2+1)}\exp\left\{-\frac{4\cdot0.025}{2\sigma^2}\right\}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\sigma^2\mid\y)}$: lo que se sabe de $\sigma^2$ después de los datos.
+ Partimos de priori × verosimilitud
$$\po{f(\sigma^2\mid\y)}\propto\ap{(\sigma^2)^{-(\nu_0/2+1)}e^{-\nu_0\sigma_0^2/(2\sigma^2)}}\;\ve{(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}}$$
+ Se juntan las bases iguales: es el núcleo de una chi-cuadrado inversa
$$\po{=(\sigma^2)^{-\left(\frac{\nu_0+n}{2}+1\right)}\exp\left\{-\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Queda
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}\left(\nu_n=\nu_0+n,\;\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_n}\right)}$$
+ Identificamos las partes: $\ap{\nu_0=4,\ \sigma_0^2=0.025}$, $\ve{n=14,\ \sum(y_i-\theta)^2=0.693}$
+ Reemplazamos
$$\nu_n=\ap{4}+\ve{14}=18,\qquad\sigma_n^2=\frac{\ap{4\cdot0.025}+\ve{0.693}}{18}=0.0440556$$
+ Con su función completa
$$\po{f(\sigma^2\mid\y)=\frac{(18/2)^{18/2}}{\Gamma(18/2)}(0.0440556)^{18/2}(\sigma^2)^{-(18/2+1)}e^{-\frac{18\cdot0.0440556}{2\sigma^2}}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? que la varianza supere 0.05.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\sigma^2>0.05\mid\y)}$$
+ En R, `pinvchisq` da el área a la izquierda: se resta de 1
```r
library(extraDistr)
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
1 - pinvchisq(0.05, nu = vn, tau = sigma2.n)
#> [1] 18
#> [1] 0.04405556
#> [1] 0.3976826
```
```python
import numpy as np
from scipy import stats
y = np.array([499.75, 500.42, 500.20, 500.16, 500.26, 500.18, 500.06, 500.10, 500.28, 499.85,
              500.27, 499.75, 499.81, 499.95])
n = len(y)
theta = 500; v0 = 4; sigma2_0 = 0.025
vn = v0 + n
sigma2_n = (v0*sigma2_0 + ((y - theta)**2).sum())/vn
print(vn, sigma2_n.round(8))
# la chi-cuadrado inversa escalada es una gamma inversa(vn/2, vn*sigma2_n/2)
print(stats.invgamma.sf(0.05, vn/2, scale=vn*sigma2_n/2).round(7))
#> 18 0.04405556
#> 0.3976826
```
+ Queda
$$\boxed{\po{\Pr(\sigma^2>0.05\mid\y)}=0.3976826}$$
:::

## Poisson y exponencial

### 15. Ejemplo 9: incendios semanales

> **Enunciado**
>
> Suponga que el número de incendios semanales ocurridos en una ciudad tiene distribución de Poisson con parámetro $\theta$. Se decide utilizar una distribución a priori $\theta\sim\mathcal G(\alpha=2,\beta=1)$.
>
> **1.** Hallar la distribución posterior si el número total de incendios observados en una muestra de 10 semanas fue 4.
>
> **2.** Calcular la probabilidad posterior que el número promedio de incendios semanales en la ciudad sea menor que uno.
>
> **3.** Calcular la probabilidad que, para la siguiente semana, el número de incendios en la ciudad sea menor que tres.

**Variable:** $y$: incendios por semana, $y=0,1,2,\dots$ $\underline{y}=(y_1,\dots,y_{10})$, $\sum y_i=4$. **Parámetro:** $\theta>0$

:::dist
Fundamental @ P @ y\mid\theta @ \theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
Predictiva @ BN @ \tilde y\mid\underline{y} @ \alpha_n @ \beta_n
:::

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
+ Tachamos $\prod y_i!$ (no depende de $\theta$) e identificamos $n=10$, $\sum y_i=4$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{4}e^{-10\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos.
+ Partimos de la función completa
$$\ap{f(\theta)=\frac{1^{2}}{\Gamma(2)}\theta^{2-1}e^{-1\theta}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \theta^{1}e^{-1\theta}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}e^{-\beta \theta}}\;\ve{\theta^{\sum y_i}e^{-n\theta}}$$
+ Se juntan las bases iguales: es el núcleo de una Gamma
$$\po{=\theta^{(\alpha+\sum y_i)-1}e^{-(\beta+n)\theta}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}$$
+ Identificamos las partes: $\ap{\alpha=2,\ \beta=1}$, $\ve{n=10,\ \sum y_i=4}$
+ Reemplazamos
$$\alpha_n=\ap{2}+\ve{4}=6,\qquad\beta_n=\ap{1}+\ve{10}=11$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{11^{6}}{\Gamma(6)}\theta^{5}e^{-11\theta}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? que la tasa sea menor que 1.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(\theta<1\mid\y)}$$
+ En R
```r
y <- c(1, 0, 2, 0, 0, 0, 1, 0, 0, 0)
n <- length(y)
alpha <- 2
beta <- 1
alpha.n <- alpha + sum(y)
beta.n <- beta + n
pgamma(1, shape = alpha.n, rate = beta.n)
#> [1] 0.9624802
```
```python
from scipy import stats
y = [1, 0, 2, 0, 0, 0, 1, 0, 0, 0]; n = len(y)
alpha_n = 2 + sum(y)
beta_n = 1 + n
print(stats.gamma.cdf(1, alpha_n, scale=1/beta_n).round(7))   # scale = 1/tasa
#> 0.9624802
```
+ Queda
$$\boxed{\po{\Pr(\theta<1\mid\y)}=0.9624802}$$
:::

:::paso r Paso 6. Predictiva posterior
? los incendios de la **próxima** semana.
+ Partimos de la fórmula
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Fundamental de lo nuevo
$$\fu{\tilde y\mid\theta\sim\mathcal P(\theta)}$$
+ Reemplazamos las dos en la integral
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{\theta^{\tilde y}e^{-\theta}}{\tilde y!}}\;\po{\frac{11^{6}}{\Gamma(6)}\theta^{6-1}e^{-11\theta}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\frac{11^{6}}{\Gamma(6)\,\tilde y!}\int_0^\infty \theta^{6+\tilde y-1}e^{-(11+1)\theta}\,d\theta$$
+ Núcleo de una Gamma: la integral vale
$$\frac{\Gamma(6+\tilde y)}{(11+1)^{6+\tilde y}}$$
+ Como $\Gamma(a+\tilde y)/(\Gamma(a)\,\tilde y!)=\binom{\tilde y+a-1}{a-1}$ con $a$ entero, se ordena en dos potencias
$$\pr{f(\tilde y\mid\y)}=\binom{\tilde y+6-1}{6-1}\left(\frac{11}{11+1}\right)^{6}\left(\frac{1}{11+1}\right)^{\tilde y}$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal{BN}(6,\,11)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\binom{\tilde y+6-1}{6-1}\left(\frac{11}{11+1}\right)^{6}\left(\frac{1}{11+1}\right)^{\tilde y}}$$
:::

:::paso r Paso 7. Probabilidad predictiva
? la probabilidad pedida sobre lo nuevo.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y<3\mid\y)}$$
+ En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)
```r
pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))
#> [1] 0.9764601
```
```python
print(stats.nbinom.cdf(2, alpha_n, beta_n/(1 + beta_n)).round(7))
#> 0.9764601
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y<3\mid\y)}=0.9764601}$$
:::

### 16. Ejemplo 10: tiempo de vida de un componente

![foto 16](fotos-revisados/10-261210-WA0004.jpg)

> **Enunciado**
>
> Suponga que el tiempo de vida de un componente eléctrico tiene distribución exponencial con parámetro $\theta$ y que su distribución a priori es $\theta\sim\mathcal G(\alpha=45,\beta=5)$. En una muestra de 10 componentes se encontraron los siguientes resultados (en miles de horas): 0.052 · 0.105 · 0.234 · 0.031 · 0.061 · 0.243 · 0.118 · 0.173 · 0.042 · 0.007.
>
> **1.** Hallar la distribución posterior para $\theta$.
>
> **2.** Calcular la probabilidad posterior que el tiempo medio de vida sea mayor de 100 horas.

**Variable:** $y$: tiempo de vida (miles de horas), $y>0$. $\underline{y}=(y_1,\dots,y_{10})$, $\sum y_i=1.066$. **Parámetro:** $\theta>0$

:::dist
Fundamental @ E @ y\mid\theta @ \theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
:::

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
$$\ve{L(\theta\mid\y)}=\theta^{n}e^{-\theta\sum y_i}$$
+ Identificamos $n=10$, $\sum y_i=1.066$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{10}e^{-1.066\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos.
+ Partimos de la función completa
$$\ap{f(\theta)=\frac{5^{45}}{\Gamma(45)}\theta^{45-1}e^{-5\theta}}$$
+ Tachamos la constante: no depende del parámetro. Queda
$$\boxed{\ap{f(\theta)\propto \theta^{44}e^{-5\theta}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}e^{-\beta \theta}}\;\ve{\theta^{n}e^{-\theta\sum y_i}}$$
+ Se juntan las bases iguales: es el núcleo de una Gamma
$$\po{=\theta^{(\alpha+n)-1}e^{-(\beta+\sum y_i)\theta}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}$$
+ Identificamos las partes: $\ap{\alpha=45,\ \beta=5}$, $\ve{n=10,\ \sum y_i=1.066}$
+ Reemplazamos
$$\alpha_n=\ap{45}+\ve{10}=55,\qquad\beta_n=\ap{5}+\ve{1.066}=6.066$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{6.066^{55}}{\Gamma(55)}\theta^{54}e^{-6.066\theta}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? que el tiempo medio $1/\theta$ supere 0.1 miles de horas.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(1/\theta>0.1\mid\y)=\Pr(\theta<10\mid\y)}$$
+ En R
```r
y <- c(0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007)
n <- length(y)
alpha <- 45
beta <- 5
alpha.n <- alpha + n
beta.n <- beta + sum(y)
pgamma(10, shape = alpha.n, rate = beta.n)
#> [1] 0.7832084
```
```python
from scipy import stats
y = [0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007]
alpha_n = 45 + len(y)
beta_n = 5 + sum(y)
print(stats.gamma.cdf(10, alpha_n, scale=1/beta_n).round(7))   # scale = 1/tasa
#> 0.7832084
```
+ Queda
$$\boxed{\po{\Pr(1/\theta>0.1\mid\y)=\Pr(\theta<10\mid\y)}=0.7832084}$$
:::

### 17. Dato censurado: solo se sabe que y ≥ 100

<!-- en-practica -->

![foto 17](fotos-revisados/12-261210-WA0012.jpg)

**Variable:** $y$: tiempo de espera. **Dominio:** $y>0$

**Dist. fundamental:** $y\mid\theta\sim\text{Exp}(\theta)$, con acumulada $F(y\mid\theta)=1-e^{-\theta y}$

**F.V.** Como no se observó el valor, se usa la probabilidad del suceso:

$$\Pr(y\ge100\mid\theta)=e^{-100\theta}$$

**Dist. a priori:** $\theta\sim\text{Gamma}(\alpha,\beta)$

**a. Dist. posterior**

$$f(\theta\mid y\ge100)\propto e^{-100\theta}\,\theta^{\alpha-1}e^{-\beta\theta}$$

$$\boxed{\theta\mid y\ge100\sim\text{Gamma}(\alpha,\;\beta+100)}$$

$$E[\theta]=\frac{\alpha}{\beta+100},\qquad\text{Var}(\theta)=\frac{\alpha}{(\beta+100)^2}$$

### 18. Si en cambio se observa y = 100

<!-- en-practica -->

![foto 18](fotos-revisados/14-261203-WA0181.jpg)

**F.V.** Ahora se usa la densidad: $f(y=100\mid\theta)=\theta e^{-100\theta}$

**b. Dist. posterior**

$$\boxed{\theta\mid y=100\sim\text{Gamma}(\alpha+1,\;\beta+100)}$$

$$E[\theta]=\frac{\alpha+1}{\beta+100},\qquad\text{Var}(\theta)=\frac{\alpha+1}{(\beta+100)^2}$$

## Priori no informativa de Jeffreys

### 19. La receta

![foto 19](fotos-revisados/11-261203-WA0177.jpg)

**Para qué:** cuando no se tiene información previa y se quiere que hablen los datos.

**¿Por qué no usar siempre una priori plana?** Porque lo «plano» depende de cómo se escriba el parámetro. Si $\theta\sim\mathcal U(0,1)$, el momio $\phi=\theta/(1-\theta)$ tiene densidad $f(\phi)=1/(1+\phi)^2$, que no es plana: sin querer, sí se está diciendo algo sobre $\phi$.

**Principio de invarianza:** la regla para elegir la priori debe dar un resultado equivalente si se aplica al parámetro transformado.

[[f log f(y∣θ)]] → [[n derivar dos veces]] → [[n J(θ) = −E]] → [[a f(θ) ∝ √J(θ)]]

1. $\log f(y\mid\theta)$
2. Derivar dos veces respecto de $\theta$.
3. **Información de Fisher:**

$$J(\theta)=-E\left[\frac{d^2}{d\theta^2}\log f(y\mid\theta)\,\Big|\,\theta\right]=E\left[\left(\frac{d}{d\theta}\log f(y\mid\theta)\right)^2\Big|\,\theta\right]$$

4. **Priori:**

$$\boxed{\ap{f(\theta)\propto[J(\theta)]^{1/2}}}$$

:::paso a Demostración. Por qué √J respeta la invarianza
? que la regla dé lo mismo con $\theta$ o con $\phi=h(\theta)$.
+ Partimos de la regla de la cadena
$$\frac{d\log f}{d\phi}=\frac{d\log f}{d\theta}\,\frac{d\theta}{d\phi}$$
+ Elevamos al cuadrado y tomamos esperanza
$$J(\phi)=J(\theta)\left(\frac{d\theta}{d\phi}\right)^2$$
+ Sacamos raíz. Queda
$$\boxed{\ap{\sqrt{J(\phi)}=\sqrt{J(\theta)}\left|\frac{d\theta}{d\phi}\right|}}$$
+ Es justo la fórmula del cambio de variable de una densidad: aplicar Jeffreys antes o después de transformar da lo mismo. $\blacksquare$
:::

**Todas las Jeffreys del capítulo**

| Modelo | $J$ | Priori de Jeffreys | Equivale a | Posterior |
|---|---|---|---|---|
| Bernoulli $(\theta)$ | $\frac{1}{\theta(1-\theta)}$ | $\ap{\theta^{-1/2}(1-\theta)^{-1/2}}$ | $\mathcal{BE}(\frac12,\frac12)$ | $\po{\mathcal{BE}(\frac12+\sum y_i,\ \frac12+n-\sum y_i)}$ |
| Poisson $(\theta)$ | $\frac1\theta$ | $\ap{\theta^{-1/2}}$ | $\mathcal G(\frac12,0)$ | $\po{\mathcal G(\frac12+\sum y_i,\ n)}$ |
| Exponencial $(\lambda)$ | $\frac1{\lambda^2}$ | $\ap{\lambda^{-1}}$ | $\mathcal G(0,0)$ | $\po{\mathcal G(n,\ \sum y_i)}$ |
| Normal, media $\mu$ | $\frac1{\sigma^2}$ | $\ap{1}$ | $\tau_0^2\to\infty$ | $\po{\mathcal N(\bar y,\ \sigma^2/n)}$ |
| Normal, varianza $\sigma^2$ | $\frac1{2\sigma^4}$ | $\ap{1/\sigma^2}$ | $\nu_0=0$ | $\po{\chi^2\text{-inv}\left(n,\ \sum(y_i-\mu)^2/n\right)}$ |
| Rayleigh $(\theta)$ | $\frac{4}{\theta^2}$ | $\ap{\theta^{-1}}$ | — | $\po{\theta^2\mid\y\sim\mathcal{GI}(n,\ \sum y_i^2/2)}$ |
| Laplace $(\sigma)$ | $\frac{1}{\sigma^2}$ | $\ap{\sigma^{-1}}$ | — | $\po{\mathcal{GI}(n,\ \sum\lvert y_i-\mu\rvert)}$ |
| Maxwell $(\alpha)$ | $\frac{3}{2\alpha^2}$ | $\ap{\alpha^{-1}}$ | $\mathcal G(0,0)$ | $\po{\mathcal G(\frac{3n}{2},\ \sum y_i^2/2)}$ |

> [!note] Tabla de **resumen para estudiar**. En el examen no se puede dar por sabida: solo valen las diapositivas, el código del profesor y las distribuciones de Gelman; lo demás se deduce.

Todas menos la de Bernoulli son **impropias**: su integral es infinita, así que ninguna constante las hace integrar 1. Se pueden usar mientras la posterior sí sea una densidad.

### 20. Práctica 2, ejercicio 16c: media de una normal

<!-- en-practica -->

![foto 20](fotos-revisados/21-261210-WA0008.jpg)

**Variable:** $y$ continua, $y\in\mathbb{R}$. **Dist. fundamental:** $y\mid\mu\sim N(\mu,\sigma^2)$, con $\sigma^2$ conocida.

$$\log f=\text{cte}-\frac{(y-\mu)^2}{2\sigma^2},\qquad\frac{d\log f}{d\mu}=\frac{y-\mu}{\sigma^2},\qquad\frac{d^2\log f}{d\mu^2}=-\frac{1}{\sigma^2}$$

$$J(\mu)=\frac{1}{\sigma^2}$$

**Dist. a priori**

$$f(\mu)\propto\left[\frac{1}{\sigma^2}\right]^{1/2}\propto1,\qquad\mu\in\mathbb{R}$$

Es una distribución **impropia**: $\int_{-\infty}^\infty1\,d\mu=\infty$.

### 21. Escala de una distribución Laplace

![foto 21](fotos-revisados/30-261203-WA0210.jpg)

**Variable:** $y$ continua, $y\in\mathbb{R}$. **Parámetro:** $\sigma>0$, con $\mu$ conocido.

[[f Dist. fundamental]]

$$\fu{f(y\mid\sigma)=\frac{1}{2\sigma}\exp\left\{-\frac{|y-\mu|}{\sigma}\right\}}$$

El logaritmo y sus dos derivadas:

$$\log f=-\cancel{\log2}-\log\sigma-\frac{|y-\mu|}{\sigma},\qquad\frac{d\log f}{d\sigma}=-\frac1\sigma+\frac{|y-\mu|}{\sigma^2}$$

$$\frac{d^2\log f}{d\sigma^2}=\frac{1}{\sigma^2}-\frac{2|y-\mu|}{\sigma^3}$$

**Cambio de variable** $w=|y-\mu|$, con $w>0$: hay dos ramas ($y=\mu+w$ y $y=\mu-w$), ambas con jacobiano en valor absoluto 1. Sumando:

$$f(w\mid\sigma)=\frac1\sigma e^{-w/\sigma}\quad\Rightarrow\quad E[w\mid\sigma]=\sigma$$

$$J(\sigma)=-E\left[\frac{1}{\sigma^2}-\frac{2w}{\sigma^3}\right]=-\frac{1}{\sigma^2}+\frac{2\sigma}{\sigma^3}=\frac{1}{\sigma^2}$$

[[a a. Dist. a priori]] $\ap{f(\sigma)\propto[J(\sigma)]^{1/2}=\sigma^{-1}}$. Es **impropia**: $\int_0^\infty\sigma^{-1}d\sigma=\infty$.

[[p b. Dist. posterior]] priori × verosimilitud:

$$\po{f(\sigma\mid\y)}\propto\ap{\sigma^{-1}}\;\ve{\sigma^{-n}e^{-\sum|y_i-\mu|/\sigma}}=\sigma^{-(n+1)}e^{-\sum|y_i-\mu|/\sigma}$$

Es el núcleo de una Gamma inversa: $\po{\sigma\mid\underline{y}\sim\mathcal{GI}\left(n,\;\sum|y_i-\mu|\right)}$

### 22. Ejemplo 11: tratamiento sin información previa

![foto 22](fotos-revisados/15-261203-WA0167.jpg)

> **Enunciado**
>
> Considerar la información del ejemplo 6 sobre un nuevo tratamiento para una forma de cáncer. Suponga que el médico no tiene información previa sobre $\theta$.
>
> **1.** Hallar la distribución a priori no informativa de Jeffreys para $\theta$.
>
> **2.** Una muestra de 15 pacientes recibió el tratamiento y 9 de ellos sobrevivieron más de seis meses. Hallar la distribución posterior para $\theta$.

**Variable:** $y=1$ si el paciente sobrevive más de 6 meses, $0$ si no. $\underline{y}=(y_1,\dots,y_{15})$, $\sum y_i=9$. **Parámetro:** $\theta\in(0,1)$

:::dist
= Priori de Jeffreys (diapositivas) @ f(\theta)\propto[J(\theta)]^{1/2}
= Información de Fisher (diapositivas) @ J(\theta)=-E\left[\frac{d^2}{d\theta^2}\log f(y\mid\theta)\,\Big|\,\theta\right]
Fundamental+E @ B @ y\mid\theta @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
:::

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
$$\ve{L(\theta\mid\y)}=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}=\theta^{9}(1-\theta)^{6}$$
+ Identificamos los datos: $n=15$, $\sum y_i=9$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^{9}(1-\theta)^{6}}}$$
:::

:::paso a Paso 3. Dist. a priori de Jeffreys
? una priori sin información previa.
+ Partimos del logaritmo de la fundamental
$$\log f=y\log\theta+(1-y)\log(1-\theta)$$
+ Primera derivada
$$\frac{d\log f}{d\theta}=\frac{y}{\theta}-\frac{1-y}{1-\theta}$$
+ Segunda derivada
$$\frac{d^2\log f}{d\theta^2}=-\frac{y}{\theta^2}-\frac{1-y}{(1-\theta)^2}$$
+ Menos la esperanza, con $E[y\mid\theta]=\theta$
$$J(\theta)=\frac{\theta}{\theta^2}+\frac{1-\theta}{(1-\theta)^2}=\frac1\theta+\frac{1}{1-\theta}=\frac{1}{\theta(1-\theta)}$$
+ La raíz de J. Queda (es **propia**: su integral es finita, $B(\frac12,\frac12)=\pi$)
$$\boxed{\ap{f(\theta)\propto\theta^{-1/2}(1-\theta)^{-1/2}}},\quad\ap{\theta\sim\mathcal{BE}(\tfrac12,\tfrac12)}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$: lo que se sabe de $\theta$ después de los datos.
+ Partimos de priori × verosimilitud (sin constantes)
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}\;\ve{\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}$$
+ Se juntan las bases iguales: es el núcleo de una Beta
$$\po{=\theta^{(\alpha+\sum y_i)-1}(1-\theta)^{(\beta+n-\sum y_i)-1}}$$
+ Queda
$$\po{\theta\mid\y\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}$$
+ Identificamos las partes: $\ap{\alpha=0.5,\ \beta=0.5}$, $\ve{n=15,\ \sum y_i=9}$
+ Reemplazamos
$$\alpha_n=\ap{0.5}+\ve{9}=9.5,\qquad\beta_n=\ap{0.5}+\ve{15-9}=6.5$$
+ Con su función completa
$$\po{f(\theta\mid\y)=\frac{\Gamma(16)}{\Gamma(9.5)\Gamma(6.5)}\theta^{8.5}(1-\theta)^{5.5}}$$
:::

**¿Cuánto cambia la respuesta?** Jeffreys y la uniforme casi coinciden después de ver los datos. La priori informativa del Ejemplo 6 sí mueve la posterior.

![Diagrama: prioris informativa, uniforme y de Jeffreys, y sus posteriores](diagramas/jeffreys.svg)

### 23. Ejemplo 11: predictiva posterior

![foto 23](fotos-revisados/18-261203-WA0165.jpg)

> **Enunciado**
>
> **3.** ¿Cuál es la probabilidad que en una nueva muestra de 5 pacientes solo 2 de ellos sobrevivan más de seis meses?

:::dist
Predictiva @ BB @ \tilde y\mid\underline{y} @ m @ \alpha_n @ \beta_n
:::

:::paso r Paso 1. Predictiva posterior
? cuántos éxitos habrá en una **nueva** muestra de 5.
+ Partimos de la fórmula (θ continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ La fundamental de lo nuevo es la suma de 5 Bernoulli
$$\fu{\tilde y=\sum_{i=1}^{5}\tilde y_i\mid\theta\sim\mathcal{BI}(5,\theta)}$$
+ Reemplazamos las dos en la integral
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{\binom{5}{\tilde y}\theta^{\tilde y}(1-\theta)^{5-\tilde y}}\;\po{\frac{\theta^{9.5-1}(1-\theta)^{6.5-1}}{B(9.5,6.5)}}\,d\theta$$
+ Salen las constantes y se juntan las bases iguales
$$=\binom{5}{\tilde y}\frac{1}{B(9.5,6.5)}\int_0^1\theta^{9.5+\tilde y-1}(1-\theta)^{6.5+5-\tilde y-1}\,d\theta$$
+ La integral es el núcleo de una Beta
$$=B(9.5+\tilde y,\;6.5+5-\tilde y)$$
+ Queda
$$\pr{\tilde y\mid\y\sim\mathcal{BB}(5,\,9.5,\,6.5)}$$
+ Con su función completa
$$\pr{f(\tilde y\mid\y)=\binom{5}{\tilde y}\frac{B(9.5+\tilde y,\;6.5+5-\tilde y)}{B(9.5,\,6.5)}},\quad\tilde y=0,\dots,5$$
:::

:::paso r Paso 2. Probabilidad predictiva
? que solo 2 de los 5 sobrevivan.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\pr{\Pr(\tilde y=2\mid\y)}$$
+ En R, `dbbinom` da la probabilidad de un solo valor
```r
library(extraDistr)
alpha.n <- 9 + 1/2
beta.n <- 15 - 9 + 1/2
dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)
#> [1] 0.222168
```
```python
from scipy import stats
alpha_n = 9 + 1/2; beta_n = 15 - 9 + 1/2
print(stats.betabinom.pmf(2, 5, alpha_n, beta_n).round(7))
#> 0.222168
```
+ Queda
$$\boxed{\pr{\Pr(\tilde y=2\mid\y)}=0.222168}$$
:::

## Mixtura de prioris

### 24. La idea

![foto 24](fotos-revisados/17-261203-WA0171.jpg)

Se usa cuando la información previa tiene más de un «pico»: cada componente es una priori conjugada y el peso $w_i$ dice cuánto se cree en ella.

[[a Priori: k componentes]] → [[v Cada uno ve los mismos datos]] → [[p Cada uno se actualiza]] + [[p Cambian los pesos]]

[[a Dist. a priori]]

$$\ap{f(\theta)=w_1f_1(\theta)+w_2f_2(\theta)+\dots+w_kf_k(\theta),\qquad w_i>0,\;\sum w_i=1}$$

:::paso p Demostración. De dónde salen los pesos nuevos
? probar que la posterior también es una mixtura.
+ Partimos de Bayes con toda la mixtura
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta)}\sum_i w_i\,\ap{f_i(\theta)}}{\sum_j w_j\int\ve{L(\theta)}\,\ap{f_j(\theta)}\,d\theta}$$
+ Llamamos $m_i$ a la probabilidad de los datos según el componente $i$
$$m_i=\int\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta$$
+ Cada componente solo tiene su propio Bayes
$$\po{f_i(\theta\mid\y)}=\frac{\ve{L(\theta)}\,\ap{f_i(\theta)}}{m_i}\;\Rightarrow\;\ve{L(\theta)}\,\ap{f_i(\theta)}=m_i\,\po{f_i(\theta\mid\y)}$$
+ Reemplazamos. Queda
$$\boxed{\po{f(\theta\mid\y)=\sum_i w_i^*\,f_i(\theta\mid\y)},\qquad\po{w_i^*=\frac{w_i\,m_i}{\sum_j w_j\,m_j}}}$$
+ Gana peso el componente que **mejor explicaba los datos** ($m_i$ grande). $\blacksquare$
:::

La práctica 2 (preguntas 31 a 33) escribe $L_i=w_i\,m_i$, con el peso ya dentro; así $w_i^*=L_i/\sum_jL_j$. Es lo mismo.

**La $m_i$ de cada modelo** (basta lo que cambia entre componentes), con $s=\sum y_i$:

| Modelo y componente | $m_i$ proporcional a | Componente actualizado |
|---|---|---|
| Bernoulli, $\mathcal{BE}(\alpha_i,\beta_i)$ | $\dfrac{B(\alpha_i+s,\ \beta_i+n-s)}{B(\alpha_i,\beta_i)}$ | $\po{\mathcal{BE}(\alpha_i+s,\ \beta_i+n-s)}$ |
| Poisson, $\mathcal G(\alpha_i,\beta_i)$ | $\dfrac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\dfrac{\Gamma(\alpha_i+s)}{(\beta_i+n)^{\alpha_i+s}}$ | $\po{\mathcal G(\alpha_i+s,\ \beta_i+n)}$ |
| Exponencial, $\mathcal G(\alpha_i,\beta_i)$ | $\dfrac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\dfrac{\Gamma(\alpha_i+n)}{(\beta_i+s)^{\alpha_i+n}}$ | $\po{\mathcal G(\alpha_i+n,\ \beta_i+s)}$ |
| Normal, $\mathcal N(\mu_{0i},\tau_{0i}^2)$ | densidad $\mathcal N\left(\mu_{0i},\ \tau_{0i}^2+\sigma^2/n\right)$ en $\bar y$ | $\po{\mathcal N(\mu_{ni},\tau_{ni}^2)}$ |

> [!note] Tabla de **resumen para estudiar**. En el examen no se puede dar por sabida: solo valen las diapositivas, el código del profesor y las distribuciones de Gelman; lo demás se deduce.

**Predictiva posterior** (no está en las diapositivas: se deduce, porque la integral de una suma es la suma de las integrales): la misma mezcla, con los pesos $w_i^*$: $\pr{f(\tilde y\mid\y)=\sum_i w_i^*\,f_i(\tilde y\mid\y)}$.

### 25. Ejemplo 12: moneda con imperfecciones

> **Enunciado**
>
> Suponga que una moneda se hace girar sobre una mesa y sea $\theta$ la probabilidad de que aparezca cara. Dadas las posibles imperfecciones en el borde de la moneda, se podría pensar que $\theta$ es aproximadamente 0.3 o 0.7. Se considera la siguiente distribución a priori: $f(\theta)=\frac14\mathcal{BE}_1(6,14)+\frac34\mathcal{BE}_2(7,3)$.
>
> **1.** Hallar la distribución posterior asumiendo que en diez lanzamientos de la moneda se observaron 4 caras y 6 sellos.
>
> **2.** Calcular la probabilidad que $\theta$ se encuentre entre 0.3 y 0.7.

**Variable:** $y=1$ cara, $0$ sello. $\underline{y}=(y_1,\dots,y_{10})$, $\sum y_i=4$. **Parámetro:** $\theta\in(0,1)$

:::dist
Fundamental @ B @ y\mid\theta @ \theta
Cada componente a priori @ BE @ \theta @ \alpha_i @ \beta_i
:::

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
$$\ve{L(\theta\mid\y)}=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}$$
+ Identificamos $n=10$, $\sum y_i=4$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto \theta^4(1-\theta)^6}}$$
:::

:::paso a Paso 3. Dist. a priori: la mixtura
? la información previa, con más de un pico.
+ Partimos de la definición
$$\ap{f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1$$
+ Reemplazamos pesos y componentes
$$\ap{f(\theta)=0.2500\;\mathcal{BE}(6,14) + 0.7500\;\mathcal{BE}(7,3)}$$
:::

:::paso p Paso 4. Dist. posterior
? los componentes actualizados y sus **nuevos pesos**.
+ Partimos de
$$\po{f(\theta\mid\y)=\sum_i w_i^*f_i(\theta\mid\y)},\qquad w_i^*=\frac{w_im_i}{\sum_j w_jm_j}$$
+ Cada componente: priori × verosimilitud
$$\po{f_i(\theta\mid\y)}\propto\ap{\theta^{\alpha_i-1}(1-\theta)^{\beta_i-1}}\;\ve{\theta^4(1-\theta)^6}$$
$$\mathcal{BE}(\alpha_i,\beta_i)\;\to\;\mathcal{BE}(\alpha_i+4,\;\beta_i+6)$$
+ $m_i=\int\ve{L(\theta)}\,\ap{f_i(\theta)}\,d\theta$ de cada componente, con $s=4$ y $n-s=6$ (no está en las diapositivas: se deduce)
$$m_1=\frac{B(10,20)}{B(6,14)}=0.000813,\qquad m_2=\frac{B(11,9)}{B(7,3)}=0.000303$$
+ Pesos nuevos: el primero sube de 0.25 a 0.472, porque 4 caras en 10 apuntan más a 0.3
$$w_1^*=\frac{0.25\cdot0.000813}{0.25\cdot0.000813+0.75\cdot0.000303}=0.4720,\qquad w_2^*=0.5280$$
+ El código del profesor confirma los pesos
```r
library(LearnBayes)
priori.1 <- c(6, 14)
priori.2 <- c(7, 3)
beta.priori <- rbind(priori.1, priori.2)
beta.post <- binomial.beta.mix(probs = c(1, 3), betapar = beta.priori,
                               data = c(4, 6))
beta.post$probs
beta.post$betapar
#>  priori.1  priori.2
#> 0.4719616 0.5280384
#>          [,1] [,2]
#> priori.1   10   20
#> priori.2   11    9
```
```python
import numpy as np
from scipy import stats
from scipy.special import betaln
a = np.array([6, 7]); b = np.array([14, 3])   # las dos prioris
w = np.array([1, 3])                          # sus pesos, sin normalizar
s, f = 4, 6                                   # éxitos y fracasos
L = w*np.exp(betaln(a + s, b + f) - betaln(a, b))
probs = L/L.sum()
print(probs.round(7))
print(a + s, b + f)
#> [0.4719616 0.5280384]
#> [10 11] [20  9]
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=0.4720\;\mathcal{BE}(10,20) + 0.5280\;\mathcal{BE}(11,9)}}$$
:::

:::paso p Paso 5. Probabilidad posterior
? que $\theta$ esté entre 0.3 y 0.7.
+ Partimos de la probabilidad como área o suma de la distribución que ya tenemos
$$\po{\Pr(0.3<\theta<0.7\mid\y)}$$
+ Se pondera cada componente
```r
p1 <- pbeta(0.7, shape1 = 10, shape2 = 20) - pbeta(0.3, shape1 = 10, shape2 = 20)
p2 <- pbeta(0.7, shape1 = 11, shape2 = 9) - pbeta(0.3, shape1 = 11, shape2 = 9)
p <- c(p1, p2)
p
beta.post$probs%*%p
#> [1] 0.6359788 0.9055437
#>           [,1]
#> [1,] 0.7783194
```
```python
p = stats.beta.cdf(0.7, a + s, b + f) - stats.beta.cdf(0.3, a + s, b + f)
print(p.round(7))
print((probs @ p).round(7))
#> [0.6359788 0.9055437]
#> 0.7783194
```
+ Queda
$$\boxed{\po{\Pr(0.3<\theta<0.7\mid\y)}=0.7783194}$$
:::

**Cómo se ve**

![Diagrama: la mixtura antes y después de los datos](diagramas/mixtura.svg)

### 26. Ejercicio 26: accidentes de tránsito

<!-- en-practica -->

![foto 26](fotos-revisados/22-261021-WA0042.jpg)

**Variable:** $y$: número de accidentes de tránsito por semana. $n=20$, $\sum y_i=8$.

**Dominio:** $y\in\{0,1,2,\dots\}$

**Dist. fundamental:** $y\mid\theta\sim\text{Poisson}(\theta)$

**Dist. a priori:** $f(\theta)=\tfrac23\,\mathcal G_1(8,2)+\tfrac13\,\mathcal G_2(9,3)$

**a. Dist. posterior:** $f(\theta\mid\underline{y})=0.3786\,\mathcal G_1(16,22)+0.6214\,\mathcal G_2(17,23)$

**b.** $\Pr(\theta<0.6\mid\underline{y})=0.2374$

**c.** $\tilde y=\tilde y_i$. **Dist. predictiva posterior:** $0.3786\,\mathcal{BN}_1(16,22)+0.6214\,\mathcal{BN}_2(17,23)$

$$\Pr(\tilde y<2\mid\underline{y})=0.8301$$

### 27. Ejercicio 27: inspección técnica vehicular

<!-- en-practica -->

![foto 27](fotos-revisados/23-261021-WA0041.jpg)

**Variable:** $y$: número de vehículos atendidos por día. $n=8$, $\sum y_i=40$ (los días 4 y 5 solo se conoce su total, 15).

**Dominio:** $y\in\{0,1,2,\dots\}$

**Dist. fundamental:** $y\mid\theta\sim\text{Poisson}(\theta)$

**Dist. a priori:** $f(\theta)=0.2\,\mathcal G_1(27,3)+0.8\,\mathcal G_2(16,2)$

**a. Dist. posterior:** $f(\theta\mid\underline{y})=0.0638\,\mathcal G_1(67,11)+0.9362\,\mathcal G_2(56,10)$

**b.** $\Pr(3<\theta<6\mid\underline{y})=0.6987$

**c.** $\tilde y=\sum_{i=1}^5\tilde y_i$. **Dist. predictiva posterior:** $0.0638\,\mathcal{BN}_1\left(67,\tfrac{11}{5}\right)+0.9362\,\mathcal{BN}_2\left(56,\tfrac{10}{5}\right)$

$$\Pr(\tilde y>23\mid\underline{y})=0.7549$$

### 28. Ejercicio 30: gastos en Navidad

<!-- en-practica -->

![foto 28](fotos-revisados/24-261021-WA0040.jpg)

**Variable:** $y$: gasto de una persona en Navidad (miles de soles). $n=10$, $\bar y=1.112$.

**Dominio:** $y>0$ (se modela con una normal)

**Dist. fundamental:** $y\mid\theta\sim N(\theta,\,0.3^2)$

**Dist. a priori:** $f(\theta)=0.6\,\mathcal N_1(1.5,\,0.2^2)+0.4\,\mathcal N_2(1.0,\,0.1^2)$

**a. Dist. posterior:** $f(\theta\mid\underline{y})=0.2185\,\mathcal N_1(1.1833,\,0.00735)+0.7815\,\mathcal N_2(1.0589,\,0.00474)$

**b.** $\Pr(\theta>1.1\mid\underline{y})=0.3976$

**c. Dist. predictiva posterior:** $0.2185\,\mathcal N_1(1.1833,\,0.00735+0.09)+0.7815\,\mathcal N_2(1.0589,\,0.00474+0.09)$

$$\Pr(\tilde y<1.008\mid\underline{y})=0.4021$$

### 29. Bacterias resistentes a un antibiótico

![foto 29](fotos-revisados/31-261203-WA0211.jpg)

**Variable**

$$\begin{gathered}y=\begin{cases}1&\text{resistente al antibiótico}\\0&\text{no resistente}\end{cases}\\n=20,\;\;\sum y_i=9\end{gathered}$$

**Dominio:** $y\in\{0,1\}$. [[f Dist. fundamental]] $\fu{y\mid\theta\sim\mathcal B(\theta)}$

[[a Dist. a priori]] $\ap{f(\theta)=0.7\,\mathcal{BE}_1(5,15)+0.3\,\mathcal{BE}_2(12,4)}$

[[v F.V.]] $\ve{L(\theta\mid\y)=\theta^{9}(1-\theta)^{11}}$

Con $m_i=B(\alpha_i+9,\beta_i+11)/B(\alpha_i,\beta_i)$ y $w_i^*=w_im_i/\sum_jw_jm_j$:

[[p a. Dist. posterior]] $\po{f(\theta\mid\underline{y})=0.8515\,\mathcal{BE}_1(14,26)+0.1485\,\mathcal{BE}_2(21,15)}$, con $\po{\Pr(\theta<0.3\mid\underline{y})=0.2217}$

**b.** $\tilde y=\sum_{i=1}^{10}\tilde y_i$. [[r Dist. predictiva posterior]] $\pr{0.8515\,\mathcal{BB}_1(10,14,26)+0.1485\,\mathcal{BB}_2(10,21,15)}$

$$\pr{\Pr(\tilde y>5\mid\underline{y})=0.1886}$$

> [!note] La transcripción decía $\tilde y\ge5$, que daría 0.344. El 0.1886 corresponde a $\tilde y>5$.

## Ejercicios de práctica y examen

### 30. Concentración en muestras de agua

![foto 30](fotos-revisados/29-261203-WA0146.jpg)

**Variable**

$$y=\begin{cases}1&\text{la muestra supera el límite de concentración}\\0&\text{caso contrario}\end{cases},\qquad n=60,\;\;\sum y_i=18$$

**Dominio:** $y\in\{0,1\}$. [[f Dist. fundamental]] $\fu{y\mid\theta\sim\mathcal B(\theta)}$

[[a Dist. a priori]] $\ap{\theta\sim\mathcal{BE}(6,14)}$

[[v F.V.]] $\ve{L(\theta\mid\y)=\theta^{18}(1-\theta)^{42}}$

[[p a. Dist. posterior]] $\po{f(\theta\mid\y)}\propto\ap{\theta^{5}(1-\theta)^{13}}\,\ve{\theta^{18}(1-\theta)^{42}}$, es decir $\po{\theta\mid\underline{y}\sim\mathcal{BE}(24,56)}$

**b.** $\tilde y=\sum_{i=1}^8\tilde y_i$. [[r Dist. predictiva posterior]] $\pr{\tilde y\mid\underline{y}\sim\mathcal{BB}(8,24,56)}$

$$\pr{\Pr(\tilde y=3\mid\underline{y})=0.2430}$$

> [!note] La transcripción decía $\tilde y=2$, que daría 0.285. El 0.2430 corresponde a $\tilde y=3$.

En la misma foto, el problema 2: con $f(y\mid\sigma)=\sqrt{\dfrac{\sigma}{2\pi}}\dfrac{\exp\{-\sigma/[2(y-2)]\}}{(y-2)^{3/2}}$ para $y>2$ y priori Gamma$(\alpha,\beta)$:

$$\sigma\mid\underline{y}\sim\text{Gamma}\left(\alpha+\frac n2,\;\;\beta+\frac12\sum\frac{1}{y_i-2}\right)$$

### 31. Parámetro con tres valores posibles

![foto 31](fotos-revisados/28-261203-WA0147.jpg)

**Variable:** $y$ continua con $y>\mu$. **Parámetro:** $\mu\in\{2,4,6\}$

[[f Dist. fundamental]]

$$\fu{f(y\mid\mu)=\frac{1}{\sqrt\pi}\,\frac{\exp\{-1/(y-\mu)\}}{(y-\mu)^{3/2}}}$$

[[a Dist. a priori]] probabilidades 0.5, 0.3 y 0.2.

**a. Distribución marginal:** $f(y)=0.5f(y\mid2)+0.3f(y\mid4)+0.2f(y\mid6)=f_1(y)+f_2(y)+f_3(y)$

[[p b. Dist. posterior]] $\po{f(\mu\mid y)=f_j(y)/f(y)}$ para cada valor de $\po{\mu}$.

Si $y\le\mu$ la densidad vale 0: ese valor de $\mu$ queda descartado.

**c.** $\Pr(\mu=4\mid y=8)=0.2895$

### 32. Varianza de la posterior frente a la priori

![foto 32](fotos-revisados/25-261203-WA0240.jpg)

**Variable:** $y\in\{0,1\}$, $\underline{y}=(y_1,\dots,y_n)$ con $\sum y_i=k$.

[[f Dist. fundamental]] $\fu{y\mid\theta\sim\text{Bernoulli}(\theta)}$

[[a Dist. a priori]] $\ap{\theta\sim U(0,1)=\text{Beta}(1,1)}$, con $\ap{\text{Var}(\theta)=\frac1{12}}$

[[p Dist. posterior]] $\po{\theta\mid\underline{y}\sim\text{Beta}(\alpha_n=k+1,\;\beta_n=n-k+1)}$

**Demostrar que la varianza disminuye:**

$$\text{Var}(\theta\mid\underline{y})=\frac{\alpha_n\beta_n}{(\alpha_n+\beta_n)^2}\cdot\frac{1}{n+3}$$

El primer factor es como máximo $\frac14$ (media geométrica y aritmética) y, como $n>0$, $\frac1{n+3}<\frac13$. Entonces:

$$\boxed{\text{Var}(\theta\mid\underline{y})<\frac1{12}=\text{Var}(\theta)}$$

La parte de arriba de la foto es la deducción de la predictiva binomial negativa con exposición (ejercicio 14 de la práctica 1).

### 33. Exponencial con media θ y priori Gamma inversa

![foto 33](fotos-revisados/26-261203-WA0086.jpg)

**Variable:** $y>0$, $\underline{y}=(y_1,\dots,y_n)$

[[f Dist. fundamental]] exponencial con media $\fu{\theta}$: $\fu{f(y\mid\theta)=\frac1\theta e^{-y/\theta}}$

[[v F.V.]] $\ve{L(\theta\mid\underline{y})=\theta^{-n}\exp\left\{-\sum y_i/\theta\right\}}$

[[a Dist. a priori]] $\ap{\theta\sim\text{GI}(\alpha,\beta)}$

[[p Dist. posterior]] priori × verosimilitud, y se juntan las bases iguales

$$\po{f(\theta\mid\y)}\propto\ap{\theta^{-(\alpha+1)}e^{-\beta/\theta}}\;\ve{\theta^{-n}e^{-\sum y_i/\theta}}=\theta^{-(\alpha+n+1)}e^{-(\beta+\sum y_i)/\theta}$$

$$\po{\boxed{\theta\mid\underline{y}\sim\text{GI}\left(\alpha+n,\;\;\beta+\sum y_i\right)}}$$

### 34. Laplace con priori Gamma inversa

![foto 34](fotos-revisados/27-261203-WA0133.jpg)

**Variable:** $y\in\mathbb{R}$, $\underline{y}=(y_1,\dots,y_n)$

[[f Dist. fundamental]] $\fu{f(y\mid\theta)=\dfrac{1}{2\theta}\exp\left\{-\dfrac{|y|}{\theta}\right\}}$

[[v F.V.]] $\ve{L(\theta\mid\underline{y})\propto\theta^{-n}\exp\left\{-\sum|y_i|/\theta\right\}}$

[[a Dist. a priori]] $\ap{\theta\sim\text{GI}(\alpha,\beta)}$

[[p Dist. posterior]] priori × verosimilitud, y se juntan las bases iguales

$$\po{f(\theta\mid\y)}\propto\ap{\theta^{-(\alpha+1)}e^{-\beta/\theta}}\;\ve{\theta^{-n}e^{-\sum|y_i|/\theta}}=\theta^{-(\alpha+n+1)}e^{-(\beta+\sum|y_i|)/\theta}$$

$$\po{\boxed{\theta\mid\underline{y}\sim\text{GI}\left(\alpha+n,\;\;\beta+\sum|y_i|\right)}}$$

### 35. Tiempo de respuesta de una API

![foto 35](fotos-revisados/32-261203-WA0208.jpg)

**Variable:** $y$: tiempo de respuesta (segundos) de una API crítica. $n=16$. **Dominio:** $y>0$ (se modela con una normal)

[[f Dist. fundamental]] $\fu{y\mid\sigma^2\sim N(0.2,\;\sigma^2)}$

[[a Dist. a priori]] $\ap{\sigma^2\sim\chi^2\text{-inv}(5,\;0.004)}$

[[p a. Dist. posterior]] $\po{\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}(21,\;0.00095957)}$

**b.** $\Pr(\sigma<0.03\mid\underline{y})=0.3773$

**c.** $\tilde y=\sum_{i=1}^5\tilde y_i$. [[r Dist. predictiva posterior]] $\pr{\tilde y\mid\underline{y}\sim\mathcal T_{21}(1,\;5\times0.00095957)}$

$$\pr{\Pr(\tilde y>1.005\mid\underline{y})=0.4716}$$

### 36. Tiempo activo de un microservicio

![foto 36](fotos-revisados/32-261203-WA0208.jpg)

**Variable:** $y$: tiempo (en horas) que permanece activo un microservicio. $n=10$. **Dominio:** $y>0$

[[f Dist. fundamental]] $\fu{y\mid\lambda\sim\text{Exp}(\lambda)}$

[[a Dist. a priori]] $\ap{\lambda\sim\text{Gamma}(6,\,2)}$

[[p a. Dist. posterior]] $\po{\lambda\mid\underline{y}\sim\text{Gamma}(16,\;42.1)}$

**b.** $\Pr(0.2<\lambda<0.5\mid\underline{y})=0.8781$

**c.** $\tilde y=\sum_{i=1}^5\tilde y_i$. [[r Dist. predictiva posterior]] $\pr{\tilde y/42.1\sim\text{Beta prima}(5,\,16)}$

$$\pr{\Pr(12<\tilde y<25\mid\underline{y})=0.4517}$$

## Del examen

### 37. Latencia alta en un sistema en línea (examen)

> [!abstract] Enunciado
> Se monitorea la proporción $\theta$ de solicitudes con latencia alta. En una muestra aleatoria de 80 solicitudes, 30 presentan latencia alta. La priori de $\theta$ es conjugada con parámetro $\beta=9$ y media 0.4.
>
> a. Hallar la distribución posterior.
> b. Calcular la probabilidad posterior de que la proporción sea mayor que 35 %.
> c. En una nueva muestra de 6 solicitudes, calcular la probabilidad de que menos de la mitad presenten latencia alta.

**Variable:** $y=1$ si la solicitud tiene latencia alta y $0$ si no; $\underline{y}=(y_1,\dots,y_{80})$, $\sum y_i=30$.

**Dist. fundamental:** $\fu{y\mid\theta\sim\text{Bernoulli}(\theta)}$. **F.V.:** $\ve{L(\theta\mid\y)\propto\theta^{30}(1-\theta)^{50}}$

:::paso a A priori: hallar α
? $\alpha$, sabiendo que $\beta=9$ y $E(\theta)=0.4$.
+ Media de la Beta
$$\ap{E(\theta)=\frac{\alpha}{\alpha+\beta}}$$
+ Reemplazamos y despejamos
$$\frac{\alpha}{\alpha+9}=0.4\;\Rightarrow\;0.6\,\alpha=3.6$$
+ Queda
$$\boxed{\ap{\theta\sim\mathcal{BE}(6,\;9)}}$$
:::

:::paso p a. Posterior
? $f(\theta\mid\y)$.
+ Verosimilitud por priori
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{30}(1-\theta)^{50}}\;\ap{\theta^{5}(1-\theta)^{8}}$$
+ Sumamos exponentes y queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{BE}(36,\;59)}}$$
:::

:::paso n b. Probabilidad posterior
? $\Pr(\theta>0.35\mid\y)$.
```r
1 - pbeta(0.35, shape1 = 36, shape2 = 59)
#> [1] 0.7154324
```
```python
from scipy import stats
print(stats.beta.sf(0.35, 36, 59).round(7))
#> 0.7154324
```
+ Queda: $\po{\Pr(\theta>0.35\mid\y)=0.7154}$
:::

:::paso r c. Predictiva posterior
? $\Pr(\tilde y<3\mid\y)$ con $\tilde y=\sum_{i=1}^{6}\tilde y_i$.
+ Lo nuevo: $\fu{\tilde y\mid\theta\sim\mathcal{BI}(6,\theta)}$. Reemplazamos en la integral
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{\binom{6}{\tilde y}\theta^{\tilde y}(1-\theta)^{6-\tilde y}}\;\po{\frac{\theta^{35}(1-\theta)^{58}}{B(36,59)}}\,d\theta$$
+ Se juntan las bases: es el núcleo de una Beta
$$=\binom{6}{\tilde y}\frac{B(36+\tilde y,\;65-\tilde y)}{B(36,59)}$$
+ Queda una beta-binomial
$$\pr{\tilde y\mid\y\sim\mathcal{BB}(6,\,36,\,59)}$$
+ «Menos de la mitad» de 6 es $\tilde y\le2$
```r
library(extraDistr)
pbbinom(2, size = 6, alpha = 36, beta = 59)
#> [1] 0.5868346
```
```python
print(stats.betabinom.cdf(2, 6, 36, 59).round(7))
#> 0.5868346
```
+ Queda: $\pr{\Pr(\tilde y<3\mid\y)=0.5868}$
:::

⚠️ **Ojo con la foto:** la hoja fotografiada está marcada como errada. Usó $E(\theta)=\beta/(\alpha-1)$, que es la media de la gamma inversa, y obtuvo $\mathcal{BE}(53.5,\,59)$, 0.9968 y 0.30385.

### 38. Distribución de Lévy con σ discreto (examen)

> [!abstract] Enunciado
> $y$ tiene distribución de Lévy con locación $\mu=3$ y escala $\sigma$. El parámetro $\sigma$ solo toma los valores 2, 4 y 6, con probabilidades 0.5, 0.3 y 0.2.
>
> a. Hallar la distribución marginal de $y$.
> b. Hallar la distribución posterior de $\sigma$.
> c. Calcular $\Pr(\sigma\ge2\mid y=5)$.

**Variable:** $y>3$, una sola observación.

**Dist. fundamental** (la del enunciado):
$$\fu{f(y\mid\sigma)=\sqrt{\frac{\sigma}{2\pi}}\;\frac{e^{-\sigma/[2(y-3)]}}{(y-3)^{3/2}}},\quad y>3$$

**Dist. a priori:** $\ap{f(\sigma)=0.5,\;0.3,\;0.2}$ para $\sigma=2,4,6$.

:::paso f a. Marginal de y
? $f(y)$. Como $\sigma$ es discreto, se suma.
$$f(y)=\sum_{\sigma}\fu{f(y\mid\sigma)}\,\ap{f(\sigma)}$$
+ Sacamos lo común a los tres términos
$$\begin{gathered}f(y)=\frac{1}{\sqrt{2\pi}\,(y-3)^{3/2}}\Big[0.5\sqrt2\,e^{-1/(y-3)}\\+0.3\sqrt4\,e^{-2/(y-3)}\\+0.2\sqrt6\,e^{-3/(y-3)}\Big],\\y>3\end{gathered}$$
:::

:::paso p b. Posterior
? $f(\sigma\mid y)$.
+ Bayes, para $\sigma=2,4,6$
$$\po{f(\sigma\mid y)=\frac{f(y\mid\sigma)\,f(\sigma)}{f(y)}}$$
+ Con $y=5$
```r
f <- function(y, sigma) sqrt(sigma/(2*pi)) * exp(-sigma/(2*(y-3))) / (y-3)^(3/2)
sigma <- c(2, 4, 6)
priori <- c(0.5, 0.3, 0.2)
post <- f(5, sigma)*priori / sum(f(5, sigma)*priori)
post
#> [1] 0.5651210 0.2908442 0.1440348
```
```python
import numpy as np
f = lambda y, sigma: np.sqrt(sigma/(2*np.pi)) * np.exp(-sigma/(2*(y - 3))) / (y - 3)**(3/2)
sigma = np.array([2, 4, 6])
priori = np.array([0.5, 0.3, 0.2])
post = f(5, sigma)*priori
print((post/post.sum()).round(7))
#> [0.565121  0.2908442 0.1440348]
```
+ Queda: $\po{f(\sigma\mid y=5)=0.5651,\;0.2908,\;0.1440}$
:::

:::paso n c. Probabilidad
? $\Pr(\sigma\ge2\mid y=5)$.
+ Todos los valores posibles son $\ge2$, así que la suma es completa
$$\boxed{\po{\Pr(\sigma\ge2\mid y=5)=1}}$$
+ Si lo que se quería era $\sigma>2$
$$\begin{gathered}\po{\Pr(\sigma>2\mid y=5)}\\=0.2908+0.1440=0.4349\end{gathered}$$
:::

⚠️ **Revisa el enunciado:** el texto impreso dice $\sigma\ge2$, cuya respuesta es 1. Probablemente se quiso pedir $\sigma>2$.

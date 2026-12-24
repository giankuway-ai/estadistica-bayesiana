# Libros · Capítulo 2: Modelos uniparamétricos

## Cómo usar este complemento

### 1. Qué trae y qué se dejó fuera

Ejercicios del capítulo 2 de Gelman y de los capítulos 2, 3 y 7 de Lee, resueltos con las etapas del profesor.

| Si quieres practicar | Ve a |
|---|---|
| Beta con Bernoulli o binomial | moneda, ley de sucesión, juego, proporción de mujeres |
| Normal con varianza conocida | pesos, doce observaciones, juntar dos opiniones |
| Normal con media conocida | variabilidad de un colegio |
| Poisson con gamma | patadas de caballo, accidentes aéreos |
| Predictiva | dado, moneda desconocida, binomial negativa |
| Priori: elegirla y transformarla | beta con media y desviación, Haldane, Pareto |

**No se repiten** porque ya están en la práctica dirigida: Gelman 2.5b (pregunta 21), 2.15 (pregunta 9 de la práctica 3), 2.19c (pregunta 13), 2.20 (pregunta 23) y Lee 3.9 (pregunta 16f). El 2.10 de Gelman es la pregunta 1 de la práctica 6.

Lo que no está en el libro lleva la marca **(añadido)**.

## Bernoulli y binomial con priori beta

### 2. Moneda: solo se sabe que salieron menos de 3 caras

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=67), ejercicio 2.1, p. 57)
>
> La probabilidad $\theta$ de que una moneda salga cara tiene priori beta(4, 4). Se lanza 10 veces y solo te dicen que salieron **menos de 3 caras**. Hallar la posterior de $\theta$.

:::dist
Fundamental @ BI @ y\mid\theta @ n @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
:::

> **💡 Pistas**
>
> - El dato es un evento: $y\in\{0,1,2\}$. Suma sus tres probabilidades.
> - Cada sumando, por la priori, es el núcleo de una beta.

**Solución**

:::paso f Paso 1. Dist. fundamental
? la probabilidad de cada resultado.
+ $y$: número de caras, con $y=0,1,\dots,10$
$$\fu{f(y\mid\theta)=\binom{10}{y}\theta^y(1-\theta)^{10-y}}$$
:::

:::paso v Paso 2. F.V.
? la probabilidad de lo que se sabe: $y<3$.
+ Sumamos los casos 0, 1 y 2
$$\ve{L(\theta)=(1-\theta)^{10}+10\,\theta(1-\theta)^9+45\,\theta^2(1-\theta)^8}$$
:::

:::paso p Paso 3. Posterior
? $\po{f(\theta\mid y<3)}$.
+ Multiplicamos por la priori $\ap{\propto\theta^3(1-\theta)^3}$ y sumamos exponentes en cada término
$$\begin{gathered}\po{f(\theta\mid y<3)}\propto\theta^3(1-\theta)^{13}\\+10\,\theta^4(1-\theta)^{12}+45\,\theta^5(1-\theta)^{11}\end{gathered}$$
+ Son los núcleos de beta(4, 14), beta(5, 13) y beta(6, 12). Cada peso es su coeficiente por su constante: $1\cdot B(4,14)$, $10\cdot B(5,13)$ y $45\cdot B(6,12)$
+ Dividimos entre la suma. Queda una mixtura
$$\boxed{\begin{gathered}\po{f(\theta\mid y<3)}=0.102\,\mathcal{BE}(4,14)\\+0.313\,\mathcal{BE}(5,13)+0.586\,\mathcal{BE}(6,12)\end{gathered}}$$
:::

**Qué significa:** la media baja de 0.5 a 0.305. No saber el número exacto se paga con una mixtura en vez de una sola beta.

```r
w <- choose(10, 0:2)*beta(4:6, 14:12)
w <- w/sum(w)
w
sum(w*(4:6)/18)   # media posterior
#> [1] 0.1015625 0.3125000 0.5859375
#> [1] 0.3046875
```
```python
import numpy as np
from scipy.special import beta, comb
w = comb(10, [0, 1, 2])*beta([4, 5, 6], [14, 13, 12])
w = w/w.sum()
print(w.round(7))
print((w*np.array([4, 5, 6])/18).sum().round(7))   # media posterior
#> [0.1015625 0.3125    0.5859375]
#> 0.3046875
```

### 3. Ley de sucesión de Laplace

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 1; respuesta en su solucionario, p. 9)
>
> Un evento ha ocurrido las $n$ veces que se observó. Laplace afirmó que la probabilidad de que ocurra otra vez es $\frac{n+1}{n+2}$. ¿Qué supuestos llevan a ese resultado?

:::dist
Fundamental @ B @ y_i\mid\theta @ \theta
A priori @ U @ \theta @ 0 @ 1
:::

**Solución**

:::paso v Paso 1. F.V.
? $n$ éxitos en $n$ ensayos independientes.
$$\ve{L(\theta)=\theta^n}$$
:::

:::paso p Paso 2. Posterior
? con priori uniforme $\ap{f(\theta)=1}$.
+ $\theta^n$ es el núcleo de una beta con $\alpha-1=n$ y $\beta-1=0$
$$\po{\theta\mid\y\sim\mathcal{BE}(n+1,\,1)}$$
:::

:::paso r Paso 3. Predictiva
? la probabilidad de un éxito más.
+ Integramos la fundamental contra la posterior $\po{(n+1)\theta^n}$
$$\pr{\Pr(\tilde y=1\mid\y)}=\int_0^1\fu\theta\,\po{(n+1)\theta^n}\,d\theta=(n+1)\left[\frac{\theta^{n+2}}{n+2}\right]_0^1$$
+ Queda
$$\boxed{\pr{\Pr(\tilde y=1\mid\y)=\frac{n+1}{n+2}}}$$
:::

**Qué significa:** supone ensayos independientes, la misma $\theta$ siempre y priori uniforme. Con $n=0$ da 1/2; nunca llega a 1.

### 4. Priori dada por su media y su varianza

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 3; respuesta en su solucionario, p. 9)
>
> La priori de $\theta$ tiene media 1/3 y varianza 1/32. En 20 ensayos hay 8 éxitos. Dar un intervalo de máxima densidad (HPD) del 95 % para $\theta$.

:::dist
Fundamental @ B @ y_i\mid\theta @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
:::

> **💡 Pistas**
>
> - De la media sale $\beta=2\alpha$. Reemplázalo en la varianza.

**Solución**

:::paso a Paso 1. A priori
? hallar $\alpha$ y $\beta$.
+ Media: $\frac{\alpha}{\alpha+\beta}=\frac13$, así que $\beta=2\alpha$ y $\alpha+\beta=3\alpha$
+ Varianza: reemplazamos
$$\frac{\alpha\cdot2\alpha}{(3\alpha)^2(3\alpha+1)}=\frac{2}{9(3\alpha+1)}=\frac1{32}$$
+ Despejamos: $3\alpha+1=\frac{64}{9}$, luego $\alpha=\frac{55}{27}=2.04$ y $\beta=4.07$. Lee redondea a
$$\ap{\theta\sim\mathcal{BE}(2,4)}$$
:::

:::paso p Paso 2. Posterior
? con 8 éxitos y 12 fracasos.
+ F.V. × priori
$$\ve{\theta^8(1-\theta)^{12}}\cdot\ap{\theta(1-\theta)^3}=\theta^9(1-\theta)^{15}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{BE}(10,16)}},\qquad\text{HPD}=(0.206,\;0.568)$$
:::

El solucionario da (0.21, 0.58) con tablas de la F: es un intervalo parecido, con otra convención.

```r
h <- hpd(qbeta, shape1 = 10, shape2 = 16, conf = 0.95)
h
#> [1] 0.2056346 0.5683924
```
```python
from scipy import stats
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
print(hpd(stats.beta(10, 16), 0.95).round(7))
#> [0.2056346 0.5683924]
```

### 5. Priori equivalente a 12 ensayos

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 4; respuesta en su solucionario, p. 9)
>
> Tu priori para la probabilidad $\theta$ de ganar un juego tiene media 0.4 y vale lo mismo que 12 partidas. Juegas 25 y ganas 12. Hallar la posterior.

:::dist
Fundamental @ B @ y_i\mid\theta @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
:::

**Solución**

:::paso a Paso 1. A priori
? traducir «vale por 12 partidas».
+ $\alpha$ y $\beta$ se leen como éxitos y fracasos previos: $\alpha+\beta=12$ y $\frac{\alpha}{12}=0.4$
+ Sale $\alpha=4.8$ y $\beta=7.2$. Lee redondea a $\ap{\mathcal{BE}(5,7)}$
:::

:::paso p Paso 2. Posterior
? con 12 victorias y 13 derrotas.
$$\ve{\theta^{12}(1-\theta)^{13}}\cdot\ap{\theta^4(1-\theta)^6}=\theta^{16}(1-\theta)^{19}$$
$$\boxed{\po{\theta\mid\y\sim\mathcal{BE}(17,20)}},\qquad E(\theta\mid\y)=\tfrac{17}{37}=0.459$$
:::

**Qué significa:** la media queda entre la priori (0.4) y la proporción observada (12/25 = 0.48), más cerca de los datos porque 25 pesa más que 12.

### 6. Proporción de mujeres en una organización

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 5; respuesta en su solucionario, p. 9)
>
> Antes de mirar, crees que un tercio de los socios son mujeres, y esa opinión vale lo que el 25 % de una muestra de 11. En los primeros 11 de la lista hay 3 mujeres.
>
> **a.** Proponer una priori y hallar su desviación estándar.
>
> **b.** Hallar la posterior y un HPD del 50 %.
>
> **c.** Hallar media, mediana y moda. En realidad son 86 de 433: ¿te sorprende?

:::dist
Fundamental @ B @ y_i\mid\theta @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
:::

**Solución**

:::paso a Paso 1 (a). A priori
? media 1/3 y peso $0.25\times11=2.75$.
+ Con enteros: $\alpha=1$, $\beta=2$ (media 1/3, peso 3)
$$\boxed{\ap{\theta\sim\mathcal{BE}(1,2)}},\qquad DE=\sqrt{\frac{1\cdot2}{3^2\cdot4}}=0.236$$
:::

:::paso p Paso 2 (b). Posterior
? con 3 mujeres y 8 hombres.
$$\ve{\theta^3(1-\theta)^8}\cdot\ap{(1-\theta)}=\theta^3(1-\theta)^9$$
$$\boxed{\po{\theta\mid\y\sim\mathcal{BE}(4,10)}},\qquad\text{HPD 50\%}=(0.176,\;0.335)$$
:::

:::paso n Paso 3 (c). Resúmenes
? los tres estimadores.
+ Media $\frac4{14}=0.286$, mediana 0.275 y moda $\frac{4-1}{14-2}=0.25$
+ El valor real es $86/433=0.199$. $\Pr(\theta<0.199\mid\y)=0.248$: no sorprende
:::

El solucionario da (0.21, 0.37) con tablas de la F: es otro intervalo que también acumula cerca del 50 %.

```r
h <- hpd(qbeta, shape1 = 4, shape2 = 10, conf = 0.5)
h
qbeta(0.5, 4, 10)
p <- pbeta(86/433, 4, 10)
p
#> [1] 0.1760361 0.3352764
#> [1] 0.2752758
#> [1] 0.2484316
```
```python
from scipy import stats
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
post = stats.beta(4, 10)
print(hpd(post, 0.5).round(7))
print(post.median().round(7))
print(post.cdf(86/433).round(7))
#> [0.1760361 0.3352764]
#> 0.2752758
#> 0.2484316
```

### 7. ¿Cuánto cambia la posterior según la priori no informativa?

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 2; respuesta en su solucionario, p. 9)
>
> Comparar los HPD del 90 % de las posteriores beta(20, 12), beta(20.5, 12.5) y beta(21, 13). ¿Qué dice esto sobre la elección de una priori de referencia para la binomial?

:::dist
A priori @ BE @ \theta @ \alpha @ \beta
:::

**Solución**

:::paso n Paso 1. De dónde salen
? qué priori hay detrás de cada una.
+ Con 20 éxitos y 12 fracasos, la posterior es beta($20+\alpha$, $12+\beta$)
+ $\alpha=\beta=0$ es Haldane; $\frac12$, Jeffreys; 1, uniforme
:::

| Priori | Posterior | HPD 90 % |
|---|---|---|
| Haldane | beta(20, 12) | (0.487, 0.764) |
| Jeffreys | beta(20.5, 12.5) | (0.485, 0.759) |
| Uniforme | beta(21, 13) | (0.483, 0.753) |

**Qué significa:** con 32 datos, los límites cambian como máximo 0.011. La elección entre prioris de referencia casi no importa, salvo con muestras muy chicas o si $y=0$ o $y=n$.

```r
h1 <- hpd(qbeta, shape1 = 20, shape2 = 12, conf = 0.90)
h2 <- hpd(qbeta, shape1 = 20.5, shape2 = 12.5, conf = 0.90)
h3 <- hpd(qbeta, shape1 = 21, shape2 = 13, conf = 0.90)
rbind(h1, h2, h3)
#>         [,1]      [,2]
#> h1 0.4874300 0.7643371
#> h2 0.4853335 0.7587464
#> h3 0.4834131 0.7534354
```
```python
from scipy import stats
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
for a, b in [(20, 12), (20.5, 12.5), (21, 13)]:
    print(hpd(stats.beta(a, b), 0.90).round(7))
#> [0.48743   0.7643371]
#> [0.4853335 0.7587464]
#> [0.4834131 0.7534354]
```

### 8. Priori beta con media 0.6 y desviación 0.3

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=69), ejercicio 2.9, p. 59)
>
> La priori de una proporción $\theta$ es beta con media 0.6 y desviación estándar 0.3.
>
> **a.** Hallar $\alpha$ y $\beta$.
>
> **b.** En 1000 encuestados, el 65 % está a favor. Hallar la media y la desviación posterior.
>
> **c.** Ver qué pasa con otras prioris.

:::dist
Fundamental @ B @ y_i\mid\theta @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
:::

> **💡 Pistas**
>
> - Escribe la varianza como $\frac{m(1-m)}{\alpha+\beta+1}$, con $m$ la media.

**Solución**

:::paso a Paso 1 (a). A priori
? $\alpha+\beta$ y luego cada uno.
$$\alpha+\beta=\frac{m(1-m)}{V}-1=\frac{0.6(0.4)}{0.3^2}-1=1.667$$
+ $\alpha=0.6(1.667)=1$ y $\beta=0.4(1.667)=0.667$
$$\boxed{\ap{\theta\sim\mathcal{BE}(1,\,0.667)}}$$
:::

:::paso p Paso 2 (b). Posterior
? con 650 a favor y 350 en contra.
$$\boxed{\po{\theta\mid\y\sim\mathcal{BE}(651,\;350.667)}}$$
+ Media 0.6499 y desviación 0.0151
:::

:::paso n Paso 3 (c). Sensibilidad
? cambiar la priori.
+ La tabla de R muestra media y desviación posterior con cinco prioris
+ Para mover la media de forma visible, la priori tiene que valer por cientos de datos
:::

```r
a <- c(1, 1, 0.5, 6, 60)
b <- c(0.667, 1, 0.5, 4, 140)
an <- a + 650
bn <- b + 350
round(cbind(a, b, media = an/(an + bn),
      DE = sqrt(an*bn/((an + bn)^2*(an + bn + 1)))), 4)
#>         a       b  media     DE
#> [1,]  1.0   0.667 0.6499 0.0151
#> [2,]  1.0   1.000 0.6497 0.0151
#> [3,]  0.5   0.500 0.6499 0.0151
#> [4,]  6.0   4.000 0.6495 0.0150
#> [5,] 60.0 140.000 0.5917 0.0142
```
```python
import pandas as pd
from scipy import stats
d = pd.DataFrame({'a': [1, 1, 0.5, 6, 60], 'b': [0.667, 1, 0.5, 4, 140]})
post = stats.beta(d.a + 650, d.b + 350)
print(d.assign(media=post.mean(), DE=post.std()).round(4).to_string(index=False))
#>    a       b  media     DE
#>  1.0   0.667 0.6499 0.0151
#>  1.0   1.000 0.6497 0.0151
#>  0.5   0.500 0.6499 0.0151
#>  6.0   4.000 0.6495 0.0150
#> 60.0 140.000 0.5917 0.0142
```

### 9. Predictiva a priori y varianza posterior

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=68), ejercicio 2.5, p. 58)
>
> $y$ es el número de caras en $n$ lanzamientos con probabilidad $\theta$.
>
> **a.** Con priori uniforme, hallar $\Pr(y=k)$.
>
> **c.** Con priori uniforme, demostrar que la varianza posterior siempre es menor que la varianza a priori.
>
> **d.** Dar un ejemplo de priori beta y datos en que la varianza posterior sea **mayor**.
>
> (El inciso **b** es la pregunta 21 de la práctica.)

:::dist
Fundamental @ BI @ y\mid\theta @ n @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
:::

**Solución**

:::paso n Paso 1 (a). Marginal
? $\Pr(y=k)$ sin conocer $\theta$.
+ Partimos de fundamental × priori e integramos
$$\Pr(y=k)=\int_0^1\fu{\binom nk\theta^k(1-\theta)^{n-k}}\cdot\ap1\,d\theta$$
+ La integral es la función beta: $\frac{k!\,(n-k)!}{(n+1)!}$
$$\Pr(y=k)=\frac{n!}{k!(n-k)!}\cdot\frac{k!(n-k)!}{(n+1)!}$$
+ Tachamos $k!(n-k)!$. Queda
$$\boxed{\Pr(y=k)=\frac1{n+1}},\quad k=0,\dots,n$$
:::

:::paso p Paso 2 (c). Varianza posterior
? comparar con $\frac1{12}$, la varianza de la uniforme.
+ La posterior es beta($y+1$, $n-y+1$), con varianza
$$V(\theta\mid y)=\frac{y+1}{n+2}\cdot\frac{n-y+1}{n+2}\cdot\frac1{n+3}$$
+ Los dos primeros factores suman 1, así que su producto es como máximo $\frac14$
+ Con $n\ge1$, $\frac1{n+3}\le\frac14$
$$\boxed{V(\theta\mid y)\le\tfrac14\cdot\tfrac14=\tfrac1{16}<\tfrac1{12}}$$
:::

:::paso n Paso 3 (d). Contraejemplo
? un dato que contradice a la priori.
+ Priori beta(1, 5) y un éxito en un ensayo: posterior beta(2, 5)
$$V(\theta)=\tfrac{1\cdot5}{6^2\cdot7}=0.0198\quad<\quad V(\theta\mid y)=\tfrac{2\cdot5}{7^2\cdot8}=0.0255$$
:::

**Qué significa:** la varianza baja **en promedio**, no siempre. Un dato sorprendente puede aumentar la duda.

### 10. Priori de Haldane: uniforme en otra escala

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=68), ejercicio 2.7, p. 58)
>
> Para $y\sim$ binomial$(n,\theta)$:
>
> **a.** Demostrar que $f(\theta)\propto\theta^{-1}(1-\theta)^{-1}$ equivale a una priori uniforme para $\phi=\log\frac{\theta}{1-\theta}$.
>
> **b.** Demostrar que si $y=0$ o $y=n$, la posterior es impropia.

:::dist
Fundamental @ BI @ y\mid\theta @ n @ \theta
:::

**Solución**

:::paso a Paso 1 (a). Cambio de variable
? la densidad de $\theta$ si $\ap{f(\phi)\propto1}$.
+ $\phi=\log\theta-\log(1-\theta)$, así que
$$\frac{d\phi}{d\theta}=\frac1\theta+\frac1{1-\theta}=\frac1{\theta(1-\theta)}$$
+ $f(\theta)=f(\phi)\left|\frac{d\phi}{d\theta}\right|$. Queda
$$\boxed{\ap{f(\theta)\propto\theta^{-1}(1-\theta)^{-1}}}$$
:::

:::paso p Paso 2 (b). Posterior
? su integral cuando $y=0$.
$$\po{f(\theta\mid y=0)}\propto\ve{(1-\theta)^n}\cdot\ap{\theta^{-1}(1-\theta)^{-1}}=\theta^{-1}(1-\theta)^{n-1}$$
+ Cerca de 0 se comporta como $\theta^{-1}$, y $\int_0\frac{d\theta}\theta=\infty$. No se puede normalizar
+ Si $y=n$, pasa lo mismo en 1 con $(1-\theta)^{-1}$
$$\boxed{\text{posterior impropia}}$$
:::

**Conexión con el curso:** es la priori de la pregunta 24 de la práctica. Da el estimador de máxima verosimilitud, pero solo sirve si hay al menos un éxito y un fracaso.

### 11. Beta-binomial constante solo con priori uniforme

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=70), ejercicio 2.16, p. 60)
>
> $y\mid\theta\sim$ binomial$(n,\theta)$ y $\theta\sim$ beta$(\alpha,\beta)$.
>
> **a.** Hallar la marginal de $y$.
>
> **b.** Demostrar que si la marginal es constante en $y$, entonces $\alpha=\beta=1$ (para $n\ge2$).

:::dist
Fundamental @ BI @ y\mid\theta @ n @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
:::

**Solución**

:::paso n Paso 1 (a). Marginal
? integrar $\theta$.
$$f(y)=\binom ny\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\int_0^1\theta^{y+\alpha-1}(1-\theta)^{n-y+\beta-1}d\theta$$
+ La integral es una función beta. Queda la **beta-binomial**
$$\boxed{f(y)=\binom ny\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\cdot\frac{\Gamma(y+\alpha)\Gamma(n-y+\beta)}{\Gamma(n+\alpha+\beta)}}$$
:::

:::paso n Paso 2 (b). Dos condiciones
? usar $f(0)=f(1)$ y $f(n)=f(n-1)$.
+ Cociente de vecinos, usando $\Gamma(t+1)=t\,\Gamma(t)$
$$\frac{f(1)}{f(0)}=\frac{n\,\alpha}{n-1+\beta}=1\;\Rightarrow\;n\alpha=n-1+\beta$$
+ Por simetría, $n\beta=n-1+\alpha$
+ Restamos: $n(\alpha-\beta)=-(\alpha-\beta)$, así que $\alpha=\beta$
+ Reemplazamos: $n\alpha-\alpha=n-1$
$$\boxed{\alpha=\beta=1}$$
:::

El solucionario usa $f(0)=f(n)$ para llegar a $\alpha=\beta$; el resultado es el mismo.

### 12. Verosimilitud estandarizada

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 1; respuesta en su solucionario, p. 5)
>
> $k\sim$ binomial$(n,\pi)$. Dividir la verosimilitud entre su integral, para que integre 1 en $\pi$. ¿Qué distribución es?

:::dist
Fundamental @ BI @ k\mid\pi @ n @ \pi
:::

**Solución**

:::paso v Demostración
? normalizar $\ve{L(\pi)\propto\pi^k(1-\pi)^{n-k}}$.
+ Es el núcleo de una beta con $\alpha=k+1$ y $\beta=n-k+1$
$$\boxed{\ve{\frac{L(\pi)}{\int L(\pi)\,d\pi}}=\mathcal{BE}(k+1,\;n-k+1)}$$
:::

**Qué significa:** es la posterior con priori uniforme. Por eso con esa priori «hablan solo los datos».

### 13. Jeffreys depende del diseño del experimento

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 7, ejercicio 9; respuesta en su solucionario, p. 27)
>
> Se hacen $n$ ensayos de Bernoulli y se cuentan $x$ éxitos. Después se sigue hasta lograr otros $n$ éxitos y se cuentan $y$ fracasos: $x\sim$ binomial$(n,\pi)$ e $y\sim$ binomial negativa$(n,\pi)$. Hallar la verosimilitud y la priori de Jeffreys.

:::dist
= Jeffreys @ \ap{f(\pi)\propto\sqrt{I(\pi)}},\quad I(\pi)=-E\left[\frac{d^2\log L}{d\pi^2}\right]
:::

**Solución**

:::paso v Paso 1. F.V.
? juntar las dos etapas.
+ Éxitos: $x+n$. Fracasos: $(n-x)+y$
$$\ve{L(\pi)\propto\pi^{x+n}(1-\pi)^{n-x+y}}$$
:::

:::paso n Paso 2. Derivadas
? $\log L=(x+n)\log\pi+(n-x+y)\log(1-\pi)$.
$$\frac{d\log L}{d\pi}=\frac{x+n}\pi-\frac{n-x+y}{1-\pi}$$
$$\frac{d^2\log L}{d\pi^2}=-\frac{x+n}{\pi^2}-\frac{n-x+y}{(1-\pi)^2}$$
:::

:::paso n Paso 3. Información
? la esperanza, con $E(x)=n\pi$ y $E(y)=\frac{n(1-\pi)}{\pi}$.
$$I(\pi)=\frac{n(1+\pi)}{\pi^2}+\frac{n(1-\pi)+\frac{n(1-\pi)}\pi}{(1-\pi)^2}$$
+ El segundo término es $\frac{n(1+\frac1\pi)}{1-\pi}=\frac{n(1+\pi)}{\pi(1-\pi)}$. Sumamos con denominador común
$$I(\pi)=\frac{n(1+\pi)[(1-\pi)+\pi]}{\pi^2(1-\pi)}=\frac{n(1+\pi)}{\pi^2(1-\pi)}$$
:::

:::paso a Paso 4. A priori
? la raíz.
$$\boxed{\ap{f(\pi)\propto\pi^{-1}(1-\pi)^{-1/2}(1+\pi)^{1/2}}}$$
:::

**Qué significa:** no es la de la binomial sola, $\pi^{-1/2}(1-\pi)^{-1/2}$. Jeffreys depende de cómo se planeó el experimento, aunque la verosimilitud tenga la misma forma.

## Normal con varianza conocida

### 14. Pesos de estudiantes

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=68), ejercicio 2.8, p. 58)
>
> El peso de los estudiantes es normal con media $\theta$ desconocida y desviación 20 libras. La priori de $\theta$ es normal con media 180 y desviación 40. En $n$ estudiantes, el promedio es 150.
>
> **a.** Hallar la posterior de $\theta$, en función de $n$.
>
> **b.** Hallar la predictiva del peso $\tilde y$ de un estudiante nuevo.
>
> **c.** y **d.** Dar intervalos del 95 % para $\theta$ y para $\tilde y$ con $n=10$ y con $n=100$.

:::dist
Fundamental @ N @ y_i\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
:::

> **💡 Pistas**
>
> - Trabaja con precisiones (1/varianza): se suman.
> - La predictiva suma dos varianzas: la de $\theta$ y la de los datos.

**Solución**

:::paso v Paso 1. F.V.
? lo que aporta la muestra sobre $\theta$.
+ Juntando los términos con $\theta$, solo importa el promedio
$$\ve{L(\theta)\propto\exp\left\{-\frac{n(\bar y-\theta)^2}{2(400)}\right\}}$$
:::

:::paso p Paso 2 (a). Posterior
? multiplicar por la priori y completar cuadrados.
+ El exponente es $-\frac12\left[\frac{n(\theta-150)^2}{400}+\frac{(\theta-180)^2}{1600}\right]$
+ Coeficiente de $\theta^2$: la precisión posterior
$$\frac1{\tau_n^2}=\frac1{1600}+\frac n{400}=\frac{1+4n}{1600}$$
+ Coeficiente de $\theta$, entre la precisión: la media
$$\mu_n=\frac{\frac{180}{1600}+\frac{150n}{400}}{\frac{1+4n}{1600}}=\frac{180+600n}{1+4n}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal N\left(\frac{180+600n}{1+4n},\;\frac{1600}{1+4n}\right)}}$$
:::

:::paso r Paso 3 (b). Predictiva
? $\tilde y=\theta+$ error, con error $\mathcal N(0,400)$ independiente.
+ La suma de dos normales independientes es normal: se suman medias y varianzas
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal N\left(\frac{180+600n}{1+4n},\;\frac{1600}{1+4n}+400\right)}}$$
:::

:::paso n Paso 4 (c y d). Intervalos
? media ± 1.96 desviaciones.
+ $n=10$: $\po{\theta}$ en (138.5, 163.0) y $\pr{\tilde y}$ en (109.7, 191.8)
+ $n=100$: $\po{\theta}$ en (146.2, 154.0) y $\pr{\tilde y}$ en (110.7, 189.5)
:::

**Qué significa:** con más datos, el intervalo de $\theta$ se cierra; el de $\tilde y$ casi no cambia, porque la variación entre estudiantes no depende de $n$.

```r
n <- c(10, 100)
m <- (180 + 600*n)/(1 + 4*n)
v <- 1600/(1 + 4*n)
r <- cbind(m, v, m - 1.96*sqrt(v), m + 1.96*sqrt(v),
           m - 1.96*sqrt(v + 400), m + 1.96*sqrt(v + 400))
round(r, 1)
#>          m  v
#> [1,] 150.7 39 138.5 163 109.7 191.8
#> [2,] 150.1  4 146.2 154 110.7 189.5
```
```python
import numpy as np
import pandas as pd
n = np.array([10, 100])
m = (180 + 600*n)/(1 + 4*n)
v = 1600/(1 + 4*n)
e, e2 = 1.96*np.sqrt(v), 1.96*np.sqrt(v + 400)
print(pd.DataFrame(dict(m=m, v=v, li=m - e, ls=m + e, li_nueva=m - e2, ls_nueva=m + e2)).round(1).to_string(index=False))
#>     m    v    li    ls  li_nueva  ls_nueva
#> 150.7 39.0 138.5 163.0     109.7     191.8
#> 150.1  4.0 146.2 154.0     110.7     189.5
```

### 15. Doce observaciones con priori de referencia

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 2; respuesta en su solucionario, p. 5)
>
> 15.644, 16.437, 17.287, 14.448, 15.308, 15.169, 18.123, 17.635, 17.259, 16.311, 15.390 y 17.252 vienen de una normal con varianza 1. Con la priori de referencia usual, hallar un HPD del 90 % para la media.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 3; respuesta en su solucionario, p. 5): hallar la predictiva de una nueva observación.

:::dist
Fundamental @ N @ y_i\mid\theta @ \theta @ 1
= Priori de referencia (Jeffreys) @ \ap{f(\theta)\propto1}
:::

**Solución**

:::paso p Paso 1. Posterior
? con priori constante manda la verosimilitud.
$$\po{f(\theta\mid\y)}\propto\ve{\exp\left\{-\frac{12(\theta-\bar y)^2}{2}\right\}}\cdot\ap1$$
+ Es una normal con media $\bar y=16.355$ y varianza $\frac1{12}$. Es simétrica: el HPD es el central
$$\boxed{\po{\theta\mid\y\sim\mathcal N(16.355,\,\tfrac1{12})},\quad(15.880,\;16.830)}$$
:::

:::paso r Paso 2. Predictiva
? sumar la varianza de una observación.
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal N\left(16.355,\;1+\tfrac1{12}\right)}}$$
:::

```r
y <- c(15.644, 16.437, 17.287, 14.448, 15.308, 15.169,
       18.123, 17.635, 17.259, 16.311, 15.390, 17.252)
i <- mean(y) + c(-1, 1)*qnorm(0.95)*sqrt(1/12)
i
#> [1] 15.88042 16.83008
```
```python
import numpy as np
from scipy import stats
y = [15.644, 16.437, 17.287, 14.448, 15.308, 15.169,
     18.123, 17.635, 17.259, 16.311, 15.390, 17.252]
print(stats.norm.ppf([0.05, 0.95], np.mean(y), np.sqrt(1/12)).round(5))
#> [15.88042 16.83008]
```

### 16. ¿Cuántos datos para reducir la varianza a la k-ésima parte?

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 4; respuesta en su solucionario, p. 5)
>
> Se tomará una muestra de una normal$(\theta,\sigma^2)$ con $\sigma^2$ conocida. ¿De qué tamaño debe ser para reducir la varianza de $\theta$ a $1/k$ de su valor original, con $k>1$?

:::dist
Fundamental @ N @ y_i\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
:::

**Solución**

:::paso p Demostración
? despejar $n$ de la varianza posterior.
+ Queremos $\tau_n^2\le\frac{\tau_0^2}k$, es decir, precisión al menos $\frac k{\tau_0^2}$
$$\frac1{\tau_0^2}+\frac n{\sigma^2}\ge\frac k{\tau_0^2}$$
+ Pasamos $\frac1{\tau_0^2}$ y multiplicamos por $\sigma^2$
$$\boxed{n\ge(k-1)\frac{\sigma^2}{\tau_0^2}}$$
:::

**Qué significa:** si la priori ya es precisa ($\tau_0^2$ chica), hacen falta muchos datos para mejorarla. Con los pesos del ejercicio de Gelman ($\sigma^2/\tau_0^2=0.25$), bajar a la décima parte pide solo $n=3$.

### 17. Priori plana en valores positivos: el intervalo

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 5; respuesta en su solucionario, p. 5)
>
> $\theta$ no puede ser negativa y su priori es constante en $\theta\ge0$. En 25 datos de una normal$(\theta,1)$ el promedio es 0.33. Hallar un HPD del 95 % para $\theta$. (La posterior es la pregunta 25 de la práctica.)

:::dist
Fundamental @ N @ y_i\mid\theta @ \theta @ 1
= Priori del enunciado @ \ap{f(\theta)\propto1},\quad\theta\ge0
:::

**Solución**

:::paso p Paso 1. Posterior
? una normal$(0.33,\frac1{25})$ cortada en 0.
+ Hay que dividir entre lo que queda a la derecha de 0
$$\Pr(X>0)=\Phi\left(\tfrac{0.33}{0.2}\right)=\Phi(1.65)=0.9505$$
:::

:::paso n Paso 2. HPD
? dónde es más alta la densidad.
+ El máximo está en 0.33, pero abajo el corte llega antes de completar el 95 %: el intervalo empieza en 0
+ Buscamos $b$ con $\Pr(0<\theta<b\mid\y)=0.95$
$$\Phi\left(\tfrac{b-0.33}{0.2}\right)=\Phi(-1.65)+0.95\,\Phi(1.65)=0.9525$$
$$\boxed{\text{HPD}=(0,\;0.664)}$$
+ Comprobación: la densidad en $b$ es menor que en 0, así que es de máxima densidad
:::

```r
q <- pnorm(-1.65) + 0.95*pnorm(1.65)
b <- 0.33 + 0.2*qnorm(q)
b
dnorm(c(0, b), 0.33, 0.2)
#> [1] 0.6638651
#> [1] 0.5113246 0.4951846
```
```python
import numpy as np
from scipy import stats
q = stats.norm.cdf(-1.65) + 0.95*stats.norm.cdf(1.65)
b = 0.33 + 0.2*stats.norm.ppf(q)
print(b.round(7))
print(stats.norm.pdf([0, b], 0.33, 0.2).round(7))
#> 0.6638651
#> [0.5113246 0.4951846]
```

### 18. Juntar dos opiniones independientes

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 6; respuesta en su solucionario, p. 6)
>
> Tu opinión sobre $\theta$ es $\mathcal N(\lambda,\phi)$ y la mía es $\mathcal N(\mu,\psi)$, con razones que no se repiten. ¿Qué distribución junta toda la información?

:::dist
A priori @ N @ \theta @ \lambda @ \phi
:::

**Solución**

:::paso p Demostración
? tomar tu opinión como priori y la mía como dato.
+ La mía equivale a observar $\mu$ con varianza $\psi$. Multiplicamos
$$\po{f(\theta)}\propto\ap{e^{-\frac{(\theta-\lambda)^2}{2\phi}}}\cdot\ve{e^{-\frac{(\theta-\mu)^2}{2\psi}}}$$
+ Sumamos precisiones y ponderamos medias
$$\boxed{\po{\theta\sim\mathcal N(\theta_1,\phi_1)},\quad\frac1{\phi_1}=\frac1\phi+\frac1\psi,\quad\theta_1=\phi_1\left(\frac\lambda\phi+\frac\mu\psi\right)}$$
:::

**Qué significa:** pesa más quien está más seguro. Si las razones se repitieran, contaríamos dos veces la misma información.

### 19. Actualizar la normal dato por dato

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=70), ejercicio 2.14, p. 60)
>
> $y_i\mid\theta\sim\mathcal N(\theta,\sigma^2)$ con $\sigma^2$ conocida y $\theta\sim\mathcal N(\mu_0,\tau_0^2)$. Demostrar las fórmulas de $\mu_n$ y $\tau_n^2$ agregando los datos de uno en uno.

:::dist
Fundamental @ N @ y_i\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
:::

**Solución**

:::paso p Paso 1. Un dato
? completar cuadrados con $y_1$.
+ El exponente, sin el $-\frac12$, es $\frac{(y_1-\theta)^2}{\sigma^2}+\frac{(\theta-\mu_0)^2}{\tau_0^2}$. Agrupamos
$$\theta^2\left(\frac1{\sigma^2}+\frac1{\tau_0^2}\right)-2\theta\left(\frac{y_1}{\sigma^2}+\frac{\mu_0}{\tau_0^2}\right)+\text{cte.}$$
+ Queda normal con
$$\frac1{\tau_1^2}=\frac1{\tau_0^2}+\frac1{\sigma^2},\qquad\frac{\mu_1}{\tau_1^2}=\frac{\mu_0}{\tau_0^2}+\frac{y_1}{\sigma^2}$$
:::

:::paso n Paso 2. Repetir
? usar $\mathcal N(\mu_1,\tau_1^2)$ como priori para $y_2$, y seguir.
+ Cada dato suma $\frac1{\sigma^2}$ a la precisión y $\frac{y_i}{\sigma^2}$ al otro término. Después de $n$
$$\boxed{\frac1{\tau_n^2}=\frac1{\tau_0^2}+\frac n{\sigma^2},\qquad\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)}$$
:::

**Qué significa:** el orden no importa y no hay que guardar los datos: bastan $n$ y $\bar y$.

### 20. Mixtura de normales con un solo dato

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 17; respuesta en su solucionario, p. 8)
>
> La priori de $\theta$ es una mixtura 2/3 a 1/3 de $\mathcal N(0,1)$ y $\mathcal N(1,1)$. Se observa $y=2$ de una $\mathcal N(\theta,1)$. Hallar $\Pr(\theta>1\mid y)$.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ 1
= Priori del enunciado @ \ap{f(\theta)=\tfrac23\,\mathcal N(0,1)+\tfrac13\,\mathcal N(1,1)}
:::

> **💡 Pistas**
>
> - La posterior también es mixtura. El peso nuevo es peso × marginal del dato.
> - La marginal de cada componente es $\mathcal N(\mu_j,\,1+1)$.

**Solución**

:::paso p Paso 1. Cada componente
? varianza $\left(\frac11+\frac11\right)^{-1}=\frac12$ y media $\frac{\mu_j+2}{2}$.
$$\po{\mathcal N(1,\tfrac12)}\quad\text{y}\quad\po{\mathcal N(1.5,\tfrac12)}$$
:::

:::paso n Paso 2. Pesos
? peso × marginal en $y=2$, que es proporcional a $e^{-(2-\mu_j)^2/4}$.
$$\tfrac23e^{-1}=0.2453,\qquad\tfrac13e^{-1/4}=0.2596$$
+ Dividimos entre la suma: 0.486 y 0.514
:::

:::paso p Paso 3. Probabilidad
? combinar las dos colas.
$$0.486\left[1-\Phi(0)\right]+0.514\left[1-\Phi\left(\tfrac{1-1.5}{\sqrt{1/2}}\right)\right]$$
$$\boxed{\po{\Pr(\theta>1\mid y=2)=0.634}}$$
:::

⚠️ **El solucionario da 0.058, y es un error.** Usa posteriores $\mathcal N(2,1)$ y $\mathcal N(3,1)$, que no salen de juntar priori y dato, y además toma la cola contraria. No es creíble: el dato (2) y las dos medias posteriores (1 y 1.5) empujan $\theta$ hacia arriba.

```r
w <- c(2/3, 1/3)*dnorm(2, c(0, 1), sqrt(2))
w <- w/sum(w)
r <- sum(w*(1 - pnorm(1, c(1, 1.5), sqrt(1/2))))
r
f <- function(t) dnorm(2, t)*(2/3*dnorm(t, 0) + 1/3*dnorm(t, 1))
integrate(f, 1, Inf)$value/integrate(f, -Inf, Inf)$value   # otra vía
#> [1] 0.633823
#> [1] 0.633823
```
```python
import numpy as np
from scipy import stats
from scipy.integrate import quad
w = np.array([2/3, 1/3])*stats.norm.pdf(2, [0, 1], np.sqrt(2))
w = w/w.sum()
print((w*stats.norm.sf(1, [1, 1.5], np.sqrt(1/2))).sum().round(7))
f = lambda t: stats.norm.pdf(2, t)*(2/3*stats.norm.pdf(t, 0) + 1/3*stats.norm.pdf(t, 1))
print(round(quad(f, 1, np.inf)[0]/quad(f, -np.inf, np.inf)[0], 7))   # otra vía
#> 0.633823
#> 0.633823
```

## Normal con media conocida

### 21. Variabilidad de las notas de un colegio

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 9; respuesta en su solucionario, p. 7)
>
> En 12 colegios parecidos, la desviación estándar de una prueba es cerca de 10. Para un colegio nuevo, la priori de la varianza tiene media 100 y vale por 8 datos. En 30 alumnos, la desviación estándar es 13.2. Hallar la posterior de la varianza y un intervalo del 90 %.

:::dist
A priori @ CI @ \sigma^2 @ \nu_0 @ \sigma_0^2
~ La media no se conoce: con priori plana para ella, la muestra aporta $n-1=29$ grados de libertad. El solucionario usa $n=30$.
:::

**Solución**

:::paso a Paso 1. A priori
? los parámetros con $\nu_0=8$.
+ Media de la chi-cuadrado inversa escalada: $\frac{\nu_0\sigma_0^2}{\nu_0-2}=100$, así que $\nu_0\sigma_0^2=600$
$$\ap{\sigma^2\sim\chi^2\text{-inv}(8,\,75)}$$
:::

:::paso v Paso 2. F.V.
? lo que aporta la muestra.
+ Suma de cuadrados: $(n-1)s^2=29(13.2^2)=5052.96$
$$\ve{L(\sigma^2)\propto(\sigma^2)^{-29/2}e^{-5052.96/(2\sigma^2)}}$$
:::

:::paso p Paso 3. Posterior
? sumar grados y sumas de cuadrados.
+ $\nu_n=8+29=37$ y $\nu_n\sigma_n^2=600+5052.96=5652.96$
$$\boxed{\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(37,\;152.8)},\quad(108,\;235)}$$
:::

⚠️ **Diferencia con el solucionario:** da (104, 223) con 38 grados y un HPD en escala logarítmica. Al estimar la media se pierde uno, por eso aquí son 37; el intervalo es el central.

```r
i <- 5652.96/qchisq(c(0.95, 0.05), 37)
i
5652.96/qchisq(c(0.95, 0.05), 38)   # con 38 grados
#> [1] 108.3102 234.8068
#> [1] 105.8933 227.1734
```
```python
from scipy import stats
print((5652.96/stats.chi2.ppf([0.95, 0.05], 37)).round(5))
print((5652.96/stats.chi2.ppf([0.95, 0.05], 38)).round(5))   # con 38 grados
#> [108.31019 234.80679]
#> [105.89331 227.17335]
```

## Poisson y exponencial con priori gamma

### 22. Soldados muertos por patadas de caballo

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 7; respuesta en su solucionario, p. 10)
>
> Datos de Bortkiewicz: muertes por año en cuerpos del ejército prusiano. Hubo 144 unidades con 0 muertes, 91 con 1, 32 con 2, 11 con 3 y 2 con 4. Hallar un intervalo del 95 % para la media $\lambda$.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 8; respuesta en su solucionario, p. 10): repetir si la priori de $\lambda$ tiene media 0.66 y desviación 0.115.

:::dist
Fundamental @ P @ y_i\mid\lambda @ \lambda
A priori @ G @ \lambda @ \alpha @ \beta
= Jeffreys para Poisson @ \ap{f(\lambda)\propto\lambda^{-1/2}}
:::

**Solución**

:::paso v Paso 1. F.V.
? $n$ y el total.
+ $n=280$ y $\sum y_i=91+64+33+8=196$
$$\ve{L(\lambda)\propto\lambda^{196}e^{-280\lambda}}$$
:::

:::paso p Paso 2. Posterior con Jeffreys
? multiplicar por $\ap{\lambda^{-1/2}}$.
$$\boxed{\po{\lambda\mid\y\sim\mathcal G(196.5,\;280)},\quad(0.607,\;0.803)}$$
:::

:::paso a Paso 3. Priori informativa
? $\alpha$ y $\beta$ de la media y la varianza.
$$\beta=\frac{E}{V}=\frac{0.66}{0.115^2}=49.91,\qquad\alpha=0.66\,\beta=32.94$$
:::

:::paso p Paso 4. Posterior nueva
? sumar.
$$\boxed{\po{\lambda\mid\y\sim\mathcal G(228.94,\;329.91)},\quad(0.607,\;0.787)}$$
:::

**Qué significa:** la priori vale por 50 datos frente a 280 y su media (0.66) es casi la de los datos (0.70): el intervalo apenas se angosta.

```r
i1 <- qgamma(c(0.025, 0.975), 196.5, 280)
b <- 0.66/0.115^2
a <- 0.66*b
i2 <- qgamma(c(0.025, 0.975), a + 196, b + 280)
rbind(i1, i2)
#>         [,1]      [,2]
#> i1 0.6070878 0.8032465
#> i2 0.6069624 0.7866760
```
```python
from scipy import stats
print(stats.gamma.ppf([0.025, 0.975], 196.5, scale=1/280).round(7))
b = 0.66/0.115**2
a = 0.66*b
print(stats.gamma.ppf([0.025, 0.975], a + 196, scale=1/(b + 280)).round(7))
#> [0.6070878 0.8032465]
#> [0.6069624 0.786676 ]
```

### 23. Accidentes aéreos: ¿tasa por año o por kilómetro?

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=69), ejercicio 2.13, p. 59)
>
> La tabla de Gelman (p. 60) da los accidentes fatales, las muertes y la tasa de muertes por cada 100 millones de millas, de 1976 a 1985.
>
> **a.** Con accidentes $y_i\sim\mathcal P(\theta)$, hallar la posterior y un intervalo predictivo del 95 % para 1986.
>
> **b.** Igual, con $y_i\sim\mathcal P(x_i\theta)$, siendo $x_i$ las millas voladas. En 1986 se vuelan $8\times10^{11}$ millas.
>
> **c.** y **d.** Repetir con las muertes.
>
> **e.** ¿Dónde es más razonable el modelo de Poisson?

:::dist
Fundamental @ P @ y_i\mid\theta @ \theta
A priori @ G @ \theta @ \alpha @ \beta
:::

> **💡 Pistas**
>
> - Millas = muertes ÷ tasa. Úsalas en unidades de $10^{11}$.
> - La predictiva de una Poisson con posterior gamma es binomial negativa.

**Solución**

:::paso p Paso 1. Posterior
? con priori no informativa $\ap{\alpha=\beta=0}$ y exposición $x_i$ (en **a**, $x_i=1$).
$$\ve{\prod_i(x_i\theta)^{y_i}e^{-x_i\theta}}\propto\theta^{\sum y_i}e^{-\theta\sum x_i}$$
$$\boxed{\po{\theta\mid\y\sim\mathcal G\left(\textstyle\sum y_i,\;\sum x_i\right)}}$$
+ En **a**: $\mathcal G(238,10)$. En **b**: $\mathcal G(238,\,57.16)$, con $x$ en $10^{11}$ millas
:::

:::paso r Paso 2. Predictiva
? integrar $\theta$, con exposición futura $\tilde x$.
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{(\tilde x\theta)^{\tilde y}e^{-\tilde x\theta}}{\tilde y!}}\,\po{\frac{b^a}{\Gamma(a)}\theta^{a-1}e^{-b\theta}}\,d\theta$$
+ Dentro queda el núcleo de una $\mathcal G(a+\tilde y,\,b+\tilde x)$
$$\boxed{\pr{f(\tilde y\mid\y)=\frac{\Gamma(a+\tilde y)}{\Gamma(a)\,\tilde y!}\left(\frac b{b+\tilde x}\right)^a\left(\frac{\tilde x}{b+\tilde x}\right)^{\tilde y}}}$$
:::

| Inciso | Modelo | Intervalo del 95 % | Real en 1986 |
|---|---|---|---|
| a | accidentes, por año | 14 a 34 | 22 |
| b | accidentes, por milla | 22 a 46 | 22 |
| c | muertes, por año | 638 a 747 | 546 |
| d | muertes, por milla | 904 a 1034 | 546 |

:::paso n Paso 3 (e). ¿Cuál es razonable?
? pensar en los supuestos.
+ Más millas, más accidentes: **b** es más natural que **a**, aunque la seguridad mejora con los años
+ Las muertes no son independientes: vienen en grupos, una por avión. En **c** y **d** la Poisson falla, y se nota: 546 queda fuera de los dos intervalos
:::

```r
acc <- c(24, 25, 31, 31, 22, 21, 26, 20, 16, 22)
mue <- c(734, 516, 754, 877, 814, 362, 764, 809, 223, 1066)
tasa <- c(0.19, 0.12, 0.15, 0.16, 0.14, 0.06, 0.13, 0.13, 0.03, 0.15)
x <- mue/tasa/1000            # millas, en unidades de 10^11
pred <- function(a, b, xn) qnbinom(c(0.025, 0.975), size = a, prob = b/(b + xn))
A <- pred(sum(acc), 10, 1)
B <- pred(sum(acc), sum(x), 8)
C <- pred(sum(mue), 10, 1)
D <- pred(sum(mue), sum(x), 8)
rbind(A, B, C, D)
#>   [,1] [,2]
#> A   14   34
#> B   22   46
#> C  638  747
#> D  904 1034
```
```python
import numpy as np
from scipy import stats
acc = np.array([24, 25, 31, 31, 22, 21, 26, 20, 16, 22])
mue = np.array([734, 516, 754, 877, 814, 362, 764, 809, 223, 1066])
tasa = np.array([0.19, 0.12, 0.15, 0.16, 0.14, 0.06, 0.13, 0.13, 0.03, 0.15])
x = mue/tasa/1000            # millas, en unidades de 10^11
pred = lambda a, b, xn: stats.nbinom.ppf([0.025, 0.975], a, b/(b + xn))
print('A', pred(acc.sum(), 10, 1))
print('B', pred(acc.sum(), x.sum(), 8))
print('C', pred(mue.sum(), 10, 1))
print('D', pred(mue.sum(), x.sum(), 8))
#> A [14. 34.]
#> B [22. 46.]
#> C [638. 747.]
#> D [ 904. 1034.]
```

### 24. Media y varianza de la binomial negativa, sin integrar

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=68), ejercicio 2.6, p. 58)
>
> $y_j\mid\theta_j\sim\mathcal P(10\,n_j\theta_j)$ es el número de muertes en el distrito $j$ en 10 años, con población $n_j$, y $\theta_j\sim\mathcal G(\alpha,\beta)$. Hallar la media y la varianza de $y_j$ con las fórmulas de esperanza y varianza condicional.

:::dist
Fundamental @ P @ y_j\mid\theta_j @ 10n_j\theta_j
A priori @ G @ \theta_j @ \alpha @ \beta
:::

**Solución**

:::paso n Paso 1. Media
? promediar la media condicional.
$$E(y_j)=E[E(y_j\mid\theta_j)]=E(10n_j\theta_j)=\boxed{10\,n_j\frac\alpha\beta}$$
:::

:::paso n Paso 2. Varianza
? las dos partes. En la Poisson, varianza condicional = media condicional.
$$V(y_j)=E(10n_j\theta_j)+V(10n_j\theta_j)$$
$$\boxed{V(y_j)=10\,n_j\frac\alpha\beta+(10\,n_j)^2\frac\alpha{\beta^2}}$$
:::

**Qué significa:** la varianza supera a la media. El exceso, $(10n_j)^2\alpha/\beta^2$, viene de no conocer $\theta_j$.

### 25. Jeffreys para Poisson es casi una gamma

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=69), ejercicio 2.12, p. 59)
>
> $y\mid\theta\sim\mathcal P(\theta)$. Hallar la priori de Jeffreys y decir qué gamma se le parece.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
:::

**Solución**

:::paso a Demostración
? la raíz de la información.
+ $\log f=y\log\theta-\theta-\log y!$. Derivamos: $\frac y\theta-1$, y otra vez: $-\frac y{\theta^2}$
$$I(\theta)=E\left(\frac y{\theta^2}\right)=\frac\theta{\theta^2}=\frac1\theta$$
+ Queda
$$\boxed{\ap{f(\theta)\propto\theta^{-1/2}}=\text{núcleo de }\mathcal G(\tfrac12,\,0)}$$
:::

**Qué significa:** $\beta=0$ no es una gamma propia. Una $\mathcal G(0.5,\,0.001)$ sí lo es y da casi lo mismo.

### 26. Exposición conocida: la posterior con tasas

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=71), ejercicio 2.18, p. 61)
>
> $y_i\mid\theta\sim\mathcal P(x_i\theta)$, con exposición $x_i$ conocida, y $\theta\sim\mathcal G(\alpha,\beta)$. Hallar la posterior.

:::dist
Fundamental @ P @ y_i\mid\theta @ x_i\theta
A priori @ G @ \theta @ \alpha @ \beta
:::

**Solución**

:::paso v Paso 1. F.V.
? separar lo que tiene $\theta$.
$$\ve{L(\theta)=\prod_{i=1}^n\frac{(x_i\theta)^{y_i}e^{-x_i\theta}}{y_i!}\propto\theta^{\sum y_i}e^{-\theta\sum x_i}}$$
:::

:::paso p Paso 2. Posterior
? por la priori $\ap{\theta^{\alpha-1}e^{-\beta\theta}}$.
$$\boxed{\po{\theta\mid\y\sim\mathcal G\left(\alpha+\textstyle\sum y_i,\;\beta+\sum x_i\right)}}$$
:::

**Conexión con el curso:** es la gamma de siempre con $\sum x_i$ en lugar de $n$. En la pregunta 26 de la práctica, `t <- 20` es la exposición.

### 27. Exponencial: priori para la tasa y para la media

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=71), ejercicio 2.19, p. 61)
>
> $y\mid\theta\sim\mathcal E(\theta)$.
>
> **a.** Demostrar que la gamma es conjugada.
>
> **b.** Demostrar que, para la media $\phi=1/\theta$, la priori equivalente es gamma inversa.
>
> **c.** y **d.** Se quiere bajar el coeficiente de variación de 0.5 a 0.1. ¿Cuántos focos hay que probar si se refiere a $\theta$? ¿Y si se refiere a $\phi$?

:::dist
Fundamental @ E @ y_i\mid\theta @ \theta
A priori @ G @ \theta @ \alpha @ \beta
A priori de la media @ GI @ \phi @ \alpha @ \beta
:::

**Solución**

:::paso p Paso 1 (a). Conjugada
? priori × verosimilitud.
$$\ap{\theta^{\alpha-1}e^{-\beta\theta}}\cdot\ve{\theta^ne^{-\theta\sum y_i}}=\theta^{\alpha+n-1}e^{-(\beta+\sum y_i)\theta}$$
$$\boxed{\po{\theta\mid\y\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}}$$
:::

:::paso a Paso 2 (b). La media
? cambio de variable $\theta=1/\phi$, con $\left|\frac{d\theta}{d\phi}\right|=\phi^{-2}$.
$$f(\phi)\propto\phi^{-(\alpha-1)}e^{-\beta/\phi}\cdot\phi^{-2}=\phi^{-(\alpha+1)}e^{-\beta/\phi}$$
$$\boxed{\ap{\phi\sim\mathcal{GI}(\alpha,\beta)}}$$
:::

:::paso n Paso 3 (c). Para la tasa
? el coeficiente de variación (CV) de la gamma.
$$CV=\frac{\sqrt\alpha/\beta}{\alpha/\beta}=\frac1{\sqrt\alpha}$$
+ Priori: $\alpha=\frac1{0.5^2}=4$. Posterior: $\alpha+n=\frac1{0.1^2}=100$
$$\boxed{n=96}$$
:::

:::paso n Paso 4 (d). Para la media
? el CV de la gamma inversa.
+ Varianza entre media al cuadrado: tachamos $\beta^2$ y $(\alpha-1)^2$
$$CV^2=\frac{\beta^2}{(\alpha-1)^2(\alpha-2)}\cdot\frac{(\alpha-1)^2}{\beta^2}=\frac1{\alpha-2}$$
+ Priori: $\alpha-2=4$, luego $\alpha=6$. Posterior: $\alpha+n-2=100$, luego $\alpha+n=102$
$$\boxed{n=96}$$
:::

**Qué significa:** da lo mismo. No depende de los datos: solo cuentan $n$ y $\alpha$. El inciso **c** es la pregunta 13 de la práctica.

## Predictivas

### 28. Moneda desconocida: ¿cuántos lanzamientos más?

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=67), ejercicio 2.2, p. 57)
>
> La moneda $C_1$ da cara con probabilidad 0.6 y la $C_2$ con 0.4. Se elige una al azar y sus dos primeros lanzamientos son sellos. ¿Cuántos lanzamientos más se esperan hasta la primera cara?

:::dist
= Teorema de Bayes @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\sum_\theta\fu{f(y\mid\theta)}\,\ap{f(\theta)}}
:::

**Solución**

:::paso p Paso 1. Posterior
? qué moneda es, después de dos sellos.
$$\po{\Pr(C_1\mid SS)}=\frac{\fu{0.4^2}\cdot\ap{0.5}}{\fu{0.4^2}\cdot\ap{0.5}+\fu{0.6^2}\cdot\ap{0.5}}=\frac{0.16}{0.52}=\frac4{13}$$
+ Y $\po{\Pr(C_2\mid SS)=\frac9{13}}$
:::

:::paso r Paso 2. Espera
? el número de lanzamientos hasta la primera cara es geométrico, con media $1/p$.
$$E(N\mid SS)=\po{\tfrac4{13}}\cdot\fu{\tfrac1{0.6}}+\po{\tfrac9{13}}\cdot\fu{\tfrac1{0.4}}$$
$$\boxed{\pr{E(N\mid SS)=2.244}}$$
:::

**Qué significa:** sin datos serían 2.083. Los dos sellos hacen más creíble la moneda que da menos caras.

### 29. Seises en mil lanzamientos: dado honesto y dado dudoso

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=67), ejercicio 2.3, p. 57)
>
> $y$ es el número de seises en 1000 lanzamientos de un dado honesto. Dar los percentiles 5, 25, 50, 75 y 95 con la aproximación normal.

> **Continuación** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=68), ejercicio 2.4, p. 58): el dado puede no ser honesto. La priori de $\theta$ es 1/12, 1/6 o 1/4 con probabilidades 0.25, 0.50 y 0.25. Dar los mismos percentiles de la predictiva a priori.

:::dist
Fundamental @ BI @ y\mid\theta @ 1000 @ \theta
:::

**Solución**

:::paso f Paso 1. Dado honesto
? la normal que aproxima.
+ Media $\frac{1000}6=166.7$ y desviación $\sqrt{1000\cdot\frac16\cdot\frac56}=11.8$
+ Percentiles: $166.7+11.8\,z$, con $z=\mp1.645,\,\mp0.674,\,0$
$$\boxed{147,\;159,\;167,\;175,\;186}$$
:::

:::paso n Paso 2. Dado dudoso
? la marginal es una mixtura.
$$f(y)=\ap{0.25}\,\fu{f(y\mid\tfrac1{12})}+\ap{0.5}\,\fu{f(y\mid\tfrac16)}+\ap{0.25}\,\fu{f(y\mid\tfrac14)}$$
+ Son tres montes casi separados, en 83, 167 y 250. No es normal
+ El 5 % total es el 20 % del primer monte: $83.3-0.84(8.7)=76$. El 95 % es el 80 % del tercero: $250+0.84(13.7)=262$
+ Los percentiles 25 y 75 caen en los huecos entre montes: ahí cualquier valor cercano sirve
$$\boxed{76,\;120,\;167,\;207,\;261}\;\text{(exactos)}$$
:::

```r
q <- c(0.05, 0.25, 0.50, 0.75, 0.95)
n1 <- qnorm(q, 1000/6, sqrt(1000*5/36))
round(n1)
Fy <- 0.25*pbinom(0:1000, 1000, 1/12) + 0.5*pbinom(0:1000, 1000, 1/6) +
  0.25*pbinom(0:1000, 1000, 1/4)
m <- sapply(q, function(a) min(which(Fy >= a)) - 1)
m
#> [1] 147 159 167 175 186
#> [1]  76 120 167 207 261
```
```python
import numpy as np
from scipy import stats
q = [0.05, 0.25, 0.50, 0.75, 0.95]
print(stats.norm.ppf(q, 1000/6, np.sqrt(1000*5/36)).round())
k = np.arange(1001)
Fy = 0.25*stats.binom.cdf(k, 1000, 1/12) + 0.5*stats.binom.cdf(k, 1000, 1/6) + 0.25*stats.binom.cdf(k, 1000, 1/4)
print(np.searchsorted(Fy, q))   # el primer valor cuya acumulada llega a q
#> [147. 159. 167. 175. 186.]
#> [ 76 120 167 207 261]
```

## Prioris, suficiencia y otros modelos

### 30. Uniforme con potencia y priori Pareto

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 13; respuesta en su solucionario, p. 11)
>
> $x_1,\dots,x_n$ vienen de $f(x\mid\theta)=(c+1)\theta^{-(c+1)}x^c$, con $0<x<\theta$ y $c$ conocida. ¿Cómo se haría la inferencia de $\theta$ con una priori conjugada?

:::dist
A priori @ PA @ \theta @ a @ b
= Fundamental, la del enunciado @ \fu{f(x\mid\theta)=(c+1)\,\theta^{-(c+1)}x^c},\quad0<x<\theta
:::

**Solución**

:::paso v Paso 1. F.V.
? no olvidar el dominio.
+ Todas las $x_i$ deben ser menores que $\theta$: $\theta>x_{(n)}$, el máximo
$$\ve{L(\theta)\propto\theta^{-n(c+1)}},\quad\theta>x_{(n)}$$
:::

:::paso p Paso 2. Posterior
? por la Pareto $\ap{f(\theta)\propto\theta^{-(a+1)}},\;\theta>b$.
+ Sumamos exponentes y cruzamos dominios
$$\boxed{\po{\theta\mid\underline x\sim\text{Pareto}\left(a+n(c+1),\;\max\{b,\,x_{(n)}\}\right)}}$$
:::

**Qué significa:** con $c=0$ es la uniforme$(0,\theta)$, donde también se usa la Pareto. Lee escribe la priori con $d=a+1$.

### 31. Dos tranvías: ¿cuántos hay?

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 14; respuesta en su solucionario, p. 11)
>
> En una ciudad los tranvías están numerados del 1 al $\nu$. Ves dos: el 71 y el 100. ¿Qué concluyes sobre $\nu$?

:::dist
= Fundamental, la del problema @ \fu{f(y\mid\nu)=\frac1\nu},\quad y=1,\dots,\nu
= Priori de referencia para una escala @ \ap{f(\nu)\propto\frac1\nu}
:::

**Solución**

:::paso v Paso 1. F.V.
? dos tranvías, cada uno con probabilidad $1/\nu$.
$$\ve{L(\nu)=\frac1{\nu^2}},\quad\nu\ge100$$
:::

:::paso p Paso 2. Posterior
? multiplicar y aproximar la suma con una integral.
$$\po{f(\nu\mid\y)\propto\nu^{-3}},\quad\nu\ge100$$
$$\po{\Pr(\nu\ge k\mid\y)}\approx\frac{\int_k^\infty\nu^{-3}d\nu}{\int_{100}^\infty\nu^{-3}d\nu}=\left(\frac{100}k\right)^2$$
:::

:::paso n Paso 3. Mediana
? igualar a 1/2.
$$\boxed{k=100\sqrt2\approx141}$$
+ La suma exacta da 141. Y $\Pr(\nu\ge200\mid\y)\approx\frac14$
:::

**Conexión con el curso:** es el problema de los teleféricos (práctica 6, pregunta 1) con dos observaciones y otra priori. El 71 no aporta nada más allá de contar como segundo dato: manda el máximo.

```r
v <- 100:1000000
f <- v^(-3)/sum(v^(-3))
k <- v[min(which(cumsum(f) >= 0.5))]
k
#> [1] 141
```
```python
import numpy as np
v = np.arange(100.0, 1000001)
f = v**-3/(v**-3).sum()
print(v[(f.cumsum() >= 0.5).argmax()])
#> 141.0
```

### 32. Jeffreys para la forma de una Pareto

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 11; respuesta en su solucionario, p. 10)
>
> $f(x\mid\gamma)=\gamma\,\xi^\gamma x^{-\gamma-1}$ para $x>\xi$, con $\xi$ conocido. Hallar la priori de Jeffreys para $\gamma$.

:::dist
Fundamental @ PA @ x\mid\gamma @ \gamma @ \xi
= Jeffreys @ \ap{f(\gamma)\propto\sqrt{I(\gamma)}}
:::

**Solución**

:::paso a Demostración
? log, dos derivadas, raíz.
+ $\log f=\log\gamma+\gamma\log\xi-(\gamma+1)\log x$
+ Primera: $\frac1\gamma+\log\xi-\log x$. Segunda: $-\frac1{\gamma^2}$, que no depende de $x$
$$I(\gamma)=\frac1{\gamma^2}\;\Rightarrow\;\boxed{\ap{f(\gamma)\propto\frac1\gamma}}$$
:::

**Qué significa:** es impropia y equivale a una uniforme en $\log\gamma$. Es la misma que la de la exponencial, porque $\log(x/\xi)\sim\mathcal E(\gamma)$.

### 33. Una transformación que estabiliza la varianza

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 6; respuesta en su solucionario, p. 10)
>
> $x$ es binomial negativa de índice $n$ y parámetro $\pi$, con media $\frac{n(1-\pi)}\pi$ y varianza $\frac{n(1-\pi)}{\pi^2}$. Demostrar que $z=\operatorname{senh}^{-1}\sqrt{x/n}$ tiene varianza aproximada $\frac1{4n}$. ¿Qué priori de referencia sugiere?

:::dist
= Aproximación de primer orden @ V[g(x)]\approx[g'(E(x))]^2\,V(x)
:::

**Solución**

:::paso n Paso 1. Derivada
? $g'(x)$, con $\frac{d}{du}\operatorname{senh}^{-1}u=\frac1{\sqrt{1+u^2}}$ y $u=\sqrt{x/n}$.
$$g'(x)=\frac1{\sqrt{1+x/n}}\cdot\frac1{2n\sqrt{x/n}}=\frac1{2n}\left[\frac xn\left(1+\frac xn\right)\right]^{-1/2}$$
:::

:::paso n Paso 2. Varianza
? evaluar en la media, donde $\frac xn=\frac{1-\pi}\pi$ y $1+\frac xn=\frac1\pi$.
$$[g']^2=\frac1{4n^2}\cdot\frac{\pi^2}{1-\pi}$$
+ Multiplicamos por la varianza y tachamos $\frac{\pi^2}{1-\pi}$
$$\boxed{V(z)\approx\frac1{4n^2}\cdot\frac{\pi^2}{1-\pi}\cdot\frac{n(1-\pi)}{\pi^2}=\frac1{4n}}$$
:::

:::paso a Paso 3. Priori
? uniforme en la escala donde la varianza no depende de $\pi$.
+ Esa escala es $\zeta=\operatorname{senh}^{-1}\sqrt{\frac{1-\pi}\pi}$. Con $w=\frac{1-\pi}\pi$, $\left|\frac{d\zeta}{dw}\right|=\frac1{2\sqrt{w(1+w)}}=\frac{\pi}{2\sqrt{1-\pi}}$ y $\left|\frac{dw}{d\pi}\right|=\frac1{\pi^2}$
$$\boxed{\ap{f(\pi)\propto\pi^{-1}(1-\pi)^{-1/2}}}$$
:::

⚠️ **Diferencia con el solucionario:** allí la uniforme se pone en $\operatorname{senh}^{-1}\sqrt\pi$ y sale otra priori, y después anota que Jeffreys da beta$(0,\frac12)$. Usando la media correcta, $\frac{1-\pi}\pi$, las dos vías coinciden: lo de arriba **es** el núcleo de beta$(0,\frac12)$.

### 34. Tabla de antilogaritmos

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 15; respuesta en su solucionario, p. 11)
>
> Newcomb notó que las primeras páginas de las tablas de logaritmos se ensucian más. ¿Qué páginas se ensuciarían en una tabla de **antilogaritmos**?

**Solución**

:::paso a Demostración
? la distribución de lo que se busca en cada tabla.
+ En la tabla de logaritmos se busca $\theta$, con $f(\theta)\propto\frac1\theta$: más consultas a los valores chicos
+ En la de antilogaritmos se busca $\psi=\log\theta$
$$f(\psi)=f(\theta)\left|\frac{d\theta}{d\psi}\right|\propto\frac1\theta\cdot\theta=1$$
$$\boxed{\psi\text{ es uniforme: todas se ensucian igual}}$$
:::

**Conexión con el curso:** es la priori $1/\theta$ de los parámetros de escala, uniforme en $\log\theta$.

### 35. Estadísticos suficientes

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 11; respuesta en su solucionario, p. 7)
>
> Hallar un estadístico suficiente para $\mu$ con una muestra de la exponencial $f(x\mid\mu)=\frac1\mu e^{-x/\mu}$.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 12; respuesta en su solucionario, p. 7): hallar uno, de dos componentes, para $(\alpha,\beta)$ en la gamma $f(x\mid\alpha,\beta)=\frac{x^{\alpha-1}e^{-x/\beta}}{\beta^\alpha\Gamma(\alpha)}$.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 13; respuesta en su solucionario, p. 7): con $\alpha$ conocida, hallar una familia conjugada para $\beta$.

:::dist
= Criterio de factorización @ \ve{L(\theta)}=g(t(\underline x),\theta)\,h(\underline x)
:::

**Solución**

:::paso v Paso 1. Exponencial
? qué queda de los datos en la F.V.
$$\ve{L(\mu)=\mu^{-n}e^{-\sum x_i/\mu}}\;\Rightarrow\;\boxed{t=\textstyle\sum x_i}$$
:::

:::paso v Paso 2. Gamma
? lo mismo con dos parámetros.
$$\ve{L(\alpha,\beta)=\frac{\left(\prod x_i\right)^{\alpha-1}e^{-\sum x_i/\beta}}{\beta^{n\alpha}\,\Gamma(\alpha)^n}}\;\Rightarrow\;\boxed{\left(\textstyle\sum x_i,\;\prod x_i\right)}$$
:::

:::paso a Paso 3. Conjugada para β
? copiar la forma de la verosimilitud en $\beta$: $\beta^{-n\alpha}e^{-\sum x_i/\beta}$.
+ Potencia negativa por exponencial de $1/\beta$: una gamma inversa
$$\boxed{\ap{\beta\sim\mathcal{GI}(a,b)}\;\Rightarrow\;\po{\beta\mid\underline x\sim\mathcal{GI}(a+n\alpha,\;b+\textstyle\sum x_i)}}$$
:::

**Conexión con el curso:** por eso las posteriores solo necesitan $n$ y $\sum x_i$, no la muestra entera.

### 36. La tangente de un ángulo al azar es Cauchy

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 2, ejercicio 14; respuesta en su solucionario, p. 7)
>
> $\theta$ es uniforme en $(-\frac\pi2,\frac\pi2)$. Demostrar que $x=\tan\theta$ tiene distribución de Cauchy con centro 0 y escala 1.

:::dist
Fundamental @ U @ \theta @ -\tfrac{\pi}{2} @ \tfrac{\pi}{2}
:::

**Solución**

:::paso n Demostración
? cambio de variable $\theta=\arctan x$.
+ $\frac{d\theta}{dx}=\frac1{1+x^2}$ y $f(\theta)=\frac1\pi$
$$\boxed{f(x)=\frac1{\pi(1+x^2)}},\quad x\in\mathbb R$$
:::

**Conexión con el curso:** da una forma de simular la Cauchy que se usa como priori en el capítulo 6: `tan(pi*(runif(1) - 0.5))`.

### 37. El intervalo de máxima densidad cambia al transformar

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=70), ejercicio 2.17, p. 60)
>
> $\frac{nv}{\sigma^2}\mid\sigma\sim\chi^2_n$ y $f(\sigma)\propto\sigma^{-1}$.
>
> **a.** Demostrar que $f(\sigma^2)\propto\sigma^{-2}$.
>
> **b.** Demostrar que el HPD del 95 % de $\sigma^2$ no es el cuadrado del HPD de $\sigma$.

:::dist
= HPD de una densidad con un solo máximo @ f(a)=f(b),\quad\Pr(a<\theta<b)=0.95
:::

**Solución**

:::paso a Paso 1 (a). Cambio de variable
? con $u=\sigma^2$, $\sigma=u^{1/2}$ y $\frac{d\sigma}{du}=\frac12u^{-1/2}$.
$$f(u)\propto u^{-1/2}\cdot\tfrac12u^{-1/2}\propto u^{-1}\;\Rightarrow\;\boxed{\ap{f(\sigma^2)\propto\sigma^{-2}}}$$
:::

:::paso n Paso 2 (b). Suponer que sí y llegar a un absurdo
? escribir las dos condiciones de igual altura, con $c=\frac{nv}2$.
+ Si $(\sqrt a,\sqrt b)$ es el HPD de $\sigma$, con densidad $\propto\sigma^{-n-1}e^{-c/\sigma^2}$
$$-\tfrac{n+1}2\log a-\tfrac ca=-\tfrac{n+1}2\log b-\tfrac cb$$
+ Si $(a,b)$ fuera el HPD de $\sigma^2$, con densidad $\propto(\sigma^2)^{-n/2-1}e^{-c/\sigma^2}$
$$-\tfrac{n+2}2\log a-\tfrac ca=-\tfrac{n+2}2\log b-\tfrac cb$$
+ Restamos: $\frac12\log a=\frac12\log b$, es decir, $a=b$
$$\boxed{\text{absurdo: un intervalo vacío no tiene 95\%}}$$
:::

**Qué significa:** el intervalo central sí se transforma sin problema, porque los cuantiles se conservan. El HPD no.

### 38. Tres prioris para un mismo efecto

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=72), ejercicio 2.22, p. 62)
>
> 100 universitarios lanzan 100 tiros libres, practican 50 tiros diarios durante un mes y vuelven a lanzar 100. Sea $\theta$ la mejora media en la probabilidad de acierto. Proponer una priori no informativa, una subjetiva y una débilmente informativa.

**Solución**

:::paso a Propuesta
? una frase por cada una. No hay respuesta única.
+ **No informativa:** $\theta\sim\mathcal U(-1,1)$. Solo dice que una diferencia de probabilidades está entre −1 y 1
+ **Subjetiva:** $\theta\sim\mathcal N(0.05,\,0.03^2)$. Practicar ayuda algo: casi seguro entre −0.01 y 0.11
+ **Débilmente informativa:** $\theta\sim\mathcal N(0,\,0.1^2)$. No decide si mejora o empeora, pero descarta cambios enormes, de más de 0.3
:::

**Qué significa:** la débilmente informativa pone límites razonables sin meter una opinión. Con pocos datos evita resultados absurdos; con muchos, casi no pesa.

### 39. Observar por partes no cambia la información

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 19)
>
> Demostrar que la información total de dos observaciones es la de la primera más la información media de la segunda dada la primera. Se usa la entropía $H(x)=-E[\log f(x)]$.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 3, ejercicio 20): hallar la entropía de una exponencial con densidad $\beta^{-1}e^{-x/\beta}$.

**Solución**

:::paso n Paso 1. Dos observaciones
? partir de $f(x,y)=f(x)\,f(y\mid x)$.
$$\log f(x,y)=\log f(x)+\log f(y\mid x)$$
+ Tomamos esperanza y cambiamos de signo
$$\boxed{H(x,y)=H(x)+E_x[H(y\mid x)]}$$
:::

:::paso n Paso 2. Exponencial
? $-E\left[-\log\beta-\frac x\beta\right]$, con $E(x)=\beta$.
$$\boxed{H=\log\beta+1}$$
:::

El solucionario no trae estos dos ejercicios (son de la 4.ª edición).

## Fuentes

### 40. Libros citados

Los enunciados son adaptaciones en español; las soluciones se escribieron con las etapas del curso.

- **[Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf).** Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A. y Rubin, D. B. *Bayesian Data Analysis*, 3.ª ed. CRC Press, Taylor & Francis. Las páginas son las de la edición impresa. Los autores ofrecen el PDF gratis para uso no comercial: al hacer clic en la cita se abre en esa página.
- **[Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm).** Lee, P. M. *Bayesian Statistics: An Introduction*, 4.ª ed. John Wiley & Sons. No está gratis en línea: el enlace lleva a la página del autor. Se consultó la edición electrónica, que **no trae número de página**: por eso se cita el capítulo y el ejercicio.
- **Solucionario de Gelman.** Gelman, A., Carlin, J., Stern, H. y Charnigo, R. *Solutions to some exercises from Bayesian Data Analysis, first edition* (3 de enero de 2003). Sigue la numeración de la 1.ª edición.
- **Solucionario de Lee.** Lee, P. M. *Appendix D: Answers to Exercises*, de *Bayesian Statistics: An Introduction*, 3.ª ed. Las páginas citadas son las de ese documento.

Donde el solucionario no coincide con el cálculo, hay un aviso ⚠️ con la explicación.

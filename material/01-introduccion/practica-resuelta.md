# Introducción: práctica resuelta

## Práctica Dirigida 1 resuelta

### 1. Pregunta 1: hemofilia

> **Enunciado**
>
> La hemofilia es heredada mediante un gen recesivo ligado al cromosoma X, lo cual significa que un hombre que hereda el gen en su cromosoma X es afectado por la enfermedad, mientras que una mujer que hereda este gen en solo uno de sus cromosomas X no es afectada. La enfermedad es generalmente fatal para las mujeres que heredan dos de tales genes, aunque esto es muy raro, ya que la ocurrencia de este gen es baja en poblaciones humanas. Suponga que Dolores tiene un hermano enfermo cuyos padres no tienen la enfermedad.
>
> **a.** Se sabe que el primer hijo de Dolores no se encuentra afectado por la enfermedad. ¿Cuál es la probabilidad que Dolores sea portadora de la enfermedad? *Respuesta:* 0.3333
>
> **b.** ¿Cuál es la probabilidad que Dolores sea portadora si se sabe que su segundo hijo tampoco se encuentra afectado por la enfermedad? *Respuesta:* 0.20

:::dist
Fundamental @ B @ y\mid\theta @ p_\theta
A priori @ B @ \theta @ \tfrac12
= Teorema de Bayes con una partición (diapositiva 4) @ \Pr(A_i\mid B)=\frac{\Pr(B\mid A_i)\Pr(A_i)}{\sum_{j}\Pr(B\mid A_j)\Pr(A_j)}
~ El profesor no dio código para este capítulo: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - ¿Qué sabes de Dolores **antes** de mirar a sus hijos? Fíjate en su hermano.
> - Define θ = portadora o no. Cada hijo sano es un dato.
> - Si es portadora, un hijo sale sano con probabilidad ½; si no lo es, siempre.

**Solución**

**Variable:** $y_i=1$ si el hijo $i$ está enfermo y $0$ si está sano. **Dominio:** $y_i\in\{0,1\}$. **Parámetro:** $\theta=1$ si Dolores es portadora y $\theta=0$ si no. **Muestra:** $\underline{y}=(y_1,\dots,y_n)$, los hijos observados.

:::paso f Paso 1. Dist. fundamental
? cómo salen los hijos según Dolores sea o no portadora.
+ Hijo sano, en cada caso
$$\fu{\Pr(y_i=0\mid\theta=1)=\tfrac12},\qquad\fu{\Pr(y_i=0\mid\theta=0)=1}$$
:::

:::paso v Paso 2. Verosimilitud
? la información de los $n$ hijos sanos.
+ Partimos del producto (hijos independientes dado θ)
$$\ve{L(\theta)}=\prod_{i=1}^n\fu{\Pr(y_i=0\mid\theta)}$$
+ Reemplazamos en cada caso
$$\ve{L(1)}=\fu{\tfrac12}\cdot\fu{\tfrac12}\cdots\fu{\tfrac12},\qquad\ve{L(0)}=\fu{1}\cdot\fu{1}\cdots\fu{1}$$
+ Queda
$$\boxed{\ve{L(1)=\left(\tfrac12\right)^n}},\qquad\boxed{\ve{L(0)=1}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de Dolores **antes** de mirar a sus hijos.
+ Partimos del enunciado: el hermano está enfermo, y un hombre recibe su X de la madre. Como ella no tiene la enfermedad, es portadora (un X con el gen y otro sano)
+ El padre está sano, así que le da a Dolores un X sano. Todo depende de cuál X le dio la madre: ½ y ½
$$\ap{\Pr(\theta=1)=\tfrac12},\qquad\ap{\Pr(\theta=0)=\tfrac12}$$
:::

:::paso p Paso 4. Dist. posterior (a): un hijo sano
? $\po{\Pr(\theta=1\mid y_1=0)}$.
+ Partimos de Bayes: verosimilitud × priori, entre la suma de los dos casos
$$\po{\Pr(\theta=1\mid y)}=\frac{\ve{L(1)}\,\ap{\Pr(1)}}{\ve{L(1)}\,\ap{\Pr(1)}+\ve{L(0)}\,\ap{\Pr(0)}}$$
+ Reemplazamos con $n=1$
$$\po{\Pr(\theta=1\mid y)}=\frac{\ve{(\frac12)}\,\ap{(\frac12)}}{\ve{(\frac12)}\,\ap{(\frac12)}+\ve{(1)}\,\ap{(\frac12)}}$$
+ Tachamos la priori ½, que está en todos los términos
$$\po{\Pr(\theta=1\mid y)}=\frac{\ve{(\frac12)}\,\ap{\cancel{(\frac12)}}}{\ve{(\frac12)}\,\ap{\cancel{(\frac12)}}+\ve{(1)}\,\ap{\cancel{(\frac12)}}}$$
+ Queda
$$\boxed{\po{\Pr(\theta=1\mid y_1=0)}=\frac{1/2}{1/2+1}=\frac13=\mathbf{0.3333}}$$
:::

:::paso p Paso 5. Dist. posterior (b): dos hijos sanos
? la misma probabilidad con un dato más.
+ Reemplazamos en la misma fórmula, con $n=2$ (la priori ya se tachó)
$$\po{\Pr(\theta=1\mid y)}=\frac{\ve{(\frac12)^2}}{\ve{(\frac12)^2}+\ve{1^2}}$$
+ Queda
$$\boxed{\po{\Pr(\theta=1\mid y_1=0,y_2=0)}=\frac{1/4}{1/4+1}=\frac15=\mathbf{0.20}}$$
:::

Cada hijo sano hace menos probable que sea portadora.

```python
# Comprobación con fracciones: la solución es la de arriba
from fractions import Fraction as F
priori = {1: F(1, 2), 0: F(1, 2)}   # 1 = portadora, 0 = no
sano = {1: F(1, 2), 0: F(1)}        # Pr(hijo sano) en cada caso
for n in [1, 2]:                    # hijos sanos observados
    peso = {t: sano[t]**n * priori[t] for t in priori}   # verosimilitud x priori
    post = peso[1] / sum(peso.values())
    print(n, post, round(float(post), 4))
#> 1 1/3 0.3333
#> 2 1/5 0.2
```

### 2. Pregunta 2: funciones de verosimilitud

> **Enunciado**
>
> Hallar la función de verosimilitud, considerando una muestra aleatoria de tamaño $n$, obtenida de las siguientes distribuciones:
>
> **a.** Bernoulli$(\theta)$. **b.** Poisson$(\lambda)$. **c.** Exponencial$(\lambda)$.
>
> **d.** Normal$(\mu,\sigma^2)$. Expresar la función de verosimilitud en términos de la media y la varianza muestral.

:::dist
Fundamental a @ B @ y\mid\theta @ \theta
Fundamental b @ P @ y\mid\lambda @ \lambda
Fundamental c @ E @ y\mid\lambda @ \lambda
Fundamental d @ N @ y\mid\mu,\sigma^2 @ \mu @ \sigma^2
~ El profesor no dio código para este capítulo: se desarrolla a mano. La verosimilitud es el producto de las fundamentales de una muestra aleatoria.
:::

> **💡 Pistas**
>
> - La muestra es aleatoria: las observaciones son independientes.
> - Escribe la función de **una** observación y multiplícala n veces.
> - En la normal, suma y resta ȳ dentro del cuadrado.

**Solución**

**Variable:** $y$: una observación. **Muestra:** $\underline{y}=(y_1,\dots,y_n)$, con las $y_i$ independientes.

**Dominio:** a) $y\in\{0,1\}$; b) $y\in\{0,1,2,\dots\}$; c) $y>0$; d) $y\in\mathbb R$. **Parámetro:** a) $0\le\theta\le1$; b) y c) $\lambda>0$; d) $\mu\in\mathbb R$, $\sigma^2>0$.

En los cuatro casos se hace el mismo recorrido: **fundamental** de una observación → producto de las $n$ → juntar → tachar → resultado.

:::paso f a. Paso 1. Dist. fundamental Bernoulli
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y\in\{0,1\}$$
:::

:::paso v a. Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\theta\mid\y)}=\fu{\theta^{y_1}(1-\theta)^{1-y_1}}\cdot\fu{\theta^{y_2}(1-\theta)^{1-y_2}}\cdots\fu{\theta^{y_n}(1-\theta)^{1-y_n}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\theta^{y_1+y_2+\dots+y_n}\,(1-\theta)^{(1-y_1)+(1-y_2)+\dots+(1-y_n)}$$
+ Tachamos: **nada**, todos los términos dependen del parámetro
+ Queda
$$\boxed{\ve{L(\theta\mid\y)=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}}$$
:::

:::paso f b. Paso 1. Dist. fundamental Poisson
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\lambda)=\frac{e^{-\lambda}\lambda^{y}}{y!}},\qquad y=0,1,2,\dots$$
:::

:::paso v b. Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\lambda$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\lambda\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \lambda)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\lambda\mid\y)}=\fu{\frac{e^{-\lambda}\lambda^{y_1}}{y_1!}}\cdot\fu{\frac{e^{-\lambda}\lambda^{y_2}}{y_2!}}\cdots\fu{\frac{e^{-\lambda}\lambda^{y_n}}{y_n!}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\lambda\mid\y)}=\frac{e^{-n\lambda}\,\lambda^{\sum y_i}}{\prod y_i!}$$
+ Tachamos lo que **no depende de** $\lambda$ (el producto de factoriales), y el = pasa a ∝
$$\ve{L(\lambda\mid\y)}=\frac{\ve{e^{-n\lambda}\,\lambda^{\sum y_i}}}{\cancel{\prod y_i!}}$$
+ Queda
$$\boxed{\ve{L(\lambda\mid\y)\propto e^{-n\lambda}\lambda^{\sum y_i}}}$$
:::

:::paso f c. Paso 1. Dist. fundamental exponencial
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\lambda)=\lambda e^{-\lambda y}},\qquad y>0$$
:::

:::paso v c. Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\lambda$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\lambda\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \lambda)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\lambda\mid\y)}=\fu{\lambda e^{-\lambda y_1}}\cdot\fu{\lambda e^{-\lambda y_2}}\cdots\fu{\lambda e^{-\lambda y_n}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\lambda\mid\y)}=\lambda^{n}\,e^{-\lambda y_1-\lambda y_2-\dots-\lambda y_n}$$
+ Tachamos: **nada**, todos los términos dependen del parámetro
+ Queda
$$\boxed{\ve{L(\lambda\mid\y)=\lambda^n e^{-\lambda\sum y_i}}}$$
:::

:::paso f d. Paso 1. Dist. fundamental normal
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\mu,\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y-\mu)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v d. Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\mu,\sigma^2$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\mu,\sigma^2\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \mu,\sigma^2)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\mu,\sigma^2\mid\y)}=\fu{(2\pi\sigma^2)^{-1/2}e^{-(y_1-\mu)^2/(2\sigma^2)}}\cdot\fu{(2\pi\sigma^2)^{-1/2}e^{-(y_2-\mu)^2/(2\sigma^2)}}\cdots\fu{(2\pi\sigma^2)^{-1/2}e^{-(y_n-\mu)^2/(2\sigma^2)}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\mu,\sigma^2\mid\y)}=(2\pi\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\mu)^2}{2\sigma^2}\right\}$$
+ Tachamos lo que **no depende de** $\mu,\sigma^2$ (la constante $(2\pi)^{-n/2}$), y el = pasa a ∝
$$\ve{L}=\cancel{(2\pi)^{-n/2}}\,\ve{(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\mu)^2}{2\sigma^2}\right\}}$$
+ Queda
$$\boxed{\ve{L(\mu,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\mu)^2}{2\sigma^2}\right\}}}$$
:::

:::paso v d. Paso 3. En términos de la media y la varianza muestral
? que aparezcan $\bar y$ y $s^2$ en lugar de cada $y_i$.
+ Partimos de la suma de cuadrados
$$\sum(y_i-\mu)^2$$
+ Sumamos y restamos $\bar y$ dentro del cuadrado
$$\sum\big[(y_i-\bar y)+(\bar y-\mu)\big]^2$$
+ Desarrollamos el cuadrado
$$\sum(y_i-\bar y)^2+2(\bar y-\mu)\sum(y_i-\bar y)+n(\bar y-\mu)^2$$
+ Tachamos el término del medio, porque $\sum(y_i-\bar y)=0$
$$\sum(y_i-\bar y)^2+\cancel{2(\bar y-\mu)\sum(y_i-\bar y)}+n(\bar y-\mu)^2$$
+ Reemplazamos con $s^2=\frac{1}{n-1}\sum(y_i-\bar y)^2$
$$\sum(y_i-\mu)^2=(n-1)s^2+n(\bar y-\mu)^2$$
+ Queda
$$\boxed{\ve{L(\mu,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{(n-1)s^2+n(\bar y-\mu)^2}{2\sigma^2}\right\}}}$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
# El producto de densidades entre el resultado no debe depender del parámetro:
# en cada línea, los dos números (dos valores del parámetro) tienen que ser iguales
def cociente(densidad, resultado, valores):
    print([float(f"{np.prod(densidad(p)) / resultado(p):.6g}") for p in valores])
y = np.array([1, 0, 1, 1, 0]); n = len(y)      # a. Bernoulli
cociente(lambda t: stats.bernoulli.pmf(y, t), lambda t: t**y.sum() * (1 - t)**(n - y.sum()), [0.3, 0.8])
y = np.array([2, 0, 3, 1, 4]); n = len(y)      # b. Poisson
cociente(lambda l: stats.poisson.pmf(y, l), lambda l: l**y.sum() * np.exp(-n * l), [1, 2.5])
y = np.array([0.5, 1.2, 0.3, 2.1]); n = len(y) # c. exponencial (scale = 1/tasa)
cociente(lambda l: stats.expon.pdf(y, scale=1/l), lambda l: l**n * np.exp(-l * y.sum()), [0.7, 2])
y = np.array([4.1, 5.3, 6.0, 4.8]); n = len(y) # d. normal, con la media y la varianza muestral
s2 = y.var(ddof=1)
cociente(lambda p: stats.norm.pdf(y, p[0], np.sqrt(p[1])),
         lambda p: p[1]**(-n/2) * np.exp(-((n - 1) * s2 + n * (y.mean() - p[0])**2) / (2 * p[1])), [(5, 1), (4, 2.5)])
#> [1.0, 1.0]
#> [0.00347222, 0.00347222]
#> [1.0, 1.0]
#> [0.0253303, 0.0253303]
```

### 3. Pregunta 3: mezcla de dos normales

> **Enunciado**
>
> Suponga que si $\theta=1$, entonces $y$ tiene distribución normal con media uno y desviación estándar $\sigma$, y si $\theta=2$ entonces $y$ tiene distribución normal con media 2 y desviación estándar $\sigma$. Además, se sabe que $\Pr(\theta=1)=\Pr(\theta=2)=0.5$.
>
> **a.** Hallar la distribución marginal para $y$ cuando $\sigma=2$.
>
> **b.** Calcular $\Pr(\theta=1\mid y=1)$ considerando nuevamente que $\sigma=2$. *Respuesta:* 0.531
>
> **c.** Describir como la distribución posterior de $\theta\mid y=1$ cambia de forma cuando $\sigma$ aumenta o disminuye. Usar R o Python para el cálculo de las probabilidades.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
= Marginal (diapositiva 7) @ f(y)=\sum_\theta\fu{f(y\mid\theta)}\,\ap{f(\theta)}
= Teorema de Bayes (diapositiva 7) @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{f(y)}
~ El profesor no dio código para este capítulo: se resuelve a mano y los números se comprueban en R.
:::

> **💡 Pistas**
>
> - θ solo toma dos valores: todo es con sumas, sin integrales.
> - La marginal es el denominador de Bayes.
> - Para el apartado c, simplifica las constantes y mira qué pasa con el exponente cuando σ crece.

**Solución**

**Variable:** $y$: observación. **Dominio:** $y\in\mathbb R$. **Parámetro:** $\theta\in\{1,2\}$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera la observación. Hay una sola, así que es también la verosimilitud.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}}$$
:::

:::paso a Paso 2. Dist. a priori
? lo que se sabe de θ antes del dato.
+ Partimos del enunciado
$$\ap{f(\theta=1)=0.5},\qquad\ap{f(\theta=2)=0.5}$$
:::

:::paso n Paso 3 (a). Marginal
? $f(y)$: la probabilidad del dato sin saber $\theta$.
+ Partimos de fundamental × priori, sumando sobre los valores del parámetro
$$f(y)=\sum_{\theta}\fu{f(y\mid \theta)}\,\ap{f(\theta)}$$
+ Reemplazamos
$$f(y)=\fu{\frac{1}{2\sqrt{2\pi}}e^{-(y-1)^2/8}}\,\ap{(0.5)}+\fu{\frac{1}{2\sqrt{2\pi}}e^{-(y-2)^2/8}}\,\ap{(0.5)}$$
+ Queda
$$\boxed{f(y)=\frac{0.5}{2\sqrt{2\pi}}\left[e^{-(y-1)^2/8}+e^{-(y-2)^2/8}\right]}$$
:::

:::paso p Paso 4 (b). Dist. posterior
? $\po{f(\theta\mid y)}$: cuánto vale cada valor de $\theta$ después del dato.
+ Partimos de Bayes: cada sumando de la marginal entre la marginal
$$\po{f(\theta\mid y)}=\frac{\fu{f(y\mid \theta)}\,\ap{f(\theta)}}{f(y)}$$
+ Reemplazamos $y=1$ y ordenamos en una tabla: **× priori** y luego **÷ suma**
:::

| θ | f(y=1∣θ) | × priori | posterior |
|---|---|---|---|
| 1 | 0.19947 | 0.09974 | 0.531 |
| 2 | 0.17603 | 0.08802 | 0.469 |
| Suma | | 0.18775 | 1 |

$$\boxed{\po{\Pr(\theta=1\mid y=1)}=\frac{0.09974}{0.18775}=\mathbf{0.531}}$$

:::paso p Paso 5 (c). La posterior para cualquier σ
? ver cómo cambia la posterior al mover σ.
+ Partimos de la misma fórmula con σ
$$\po{\Pr(\theta=1\mid y=1)}=\frac{\frac{0.5}{\sqrt{2\pi}\sigma}e^{0}}{\frac{0.5}{\sqrt{2\pi}\sigma}e^{0}+\frac{0.5}{\sqrt{2\pi}\sigma}e^{-1/(2\sigma^2)}}$$
+ Tachamos la constante repetida en todos los términos
$$\po{\Pr(\theta=1\mid y=1)}=\frac{\cancel{\frac{0.5}{\sqrt{2\pi}\sigma}}e^{0}}{\cancel{\frac{0.5}{\sqrt{2\pi}\sigma}}e^{0}+\cancel{\frac{0.5}{\sqrt{2\pi}\sigma}}e^{-1/(2\sigma^2)}}$$
+ Queda
$$\boxed{\po{\Pr(\theta=1\mid y=1)=\frac{1}{1+e^{-1/(2\sigma^2)}}}}$$
:::

| σ | 0.25 | 0.5 | 1 | 2 | 4 | 10 |
|---|---|---|---|---|---|---|
| Pr(θ=1 ∣ y=1) | 0.9997 | 0.881 | 0.622 | 0.531 | 0.508 | 0.501 |

Si $\sigma$ es pequeño, el dato casi decide que $\theta=1$. Si $\sigma$ es grande, el dato no informa y la posterior vuelve a la priori (0.5).

En R:

```r
for (s in c(0.25, 0.5, 1, 2, 4, 10)) {
  w <- dnorm(1, mean = c(1, 2), sd = s) * c(0.5, 0.5)   # fundamental x priori
  cat(s, round(w[1] / sum(w), 4), "\n")
}
#> 0.25 0.9997
#> 0.5 0.8808
#> 1 0.6225
#> 2 0.5312
#> 4 0.5078
#> 10 0.5012
```
```python
import numpy as np
from scipy import stats
for s in [0.25, 0.5, 1, 2, 4, 10]:
    w = stats.norm.pdf(1, loc=[1, 2], scale=s) * 0.5   # fundamental x priori
    print(s, round(w[0] / w.sum(), 4))
#> 0.25 0.9997
#> 0.5 0.8808
#> 1 0.6225
#> 2 0.5312
#> 4 0.5078
#> 10 0.5012
```

### 4. Pregunta 4: exponencial con θ discreto

> **Enunciado**
>
> Suponga que $y$ tiene distribución exponencial con parámetro $\theta$. Además, se sabe que $\theta$ solo puede tomar los valores 1, 2 y 3 con probabilidades iguales a 0.2, 0.3 y 0.5 respectivamente.
>
> **a.** Hallar la distribución marginal de $y$.
>
> **b.** Obtener la distribución posterior para $\theta$.
>
> **c.** Calcular $\Pr(\theta>1\mid y=2)$. *Respuesta:* 0.3521
>
> **d.** Hallar la distribución predictiva posterior para $\tilde y=\tilde y_i$ y luego calcular $\Pr(\tilde y\le3\mid y=2)$. *Respuesta:* 0.9670783
>
> **e.** Hallar la distribución predictiva posterior para $\tilde y=\sum_{i=1}^m\tilde y_i$.

:::dist
Fundamental @ E @ y\mid\theta @ \theta
Gamma (forma general) @ G @ x @ a @ b
= Marginal (diapositiva 7) @ f(y)=\sum_\theta\fu{f(y\mid\theta)}\,\ap{f(\theta)}
= Teorema de Bayes (diapositiva 7) @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{f(y)}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid y)}=\sum_\theta\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid y)}
~ El profesor no dio código para este capítulo: se resuelve a mano y los números se comprueban en R.
:::

> **💡 Pistas**
>
> - θ es discreto: marginal y predictiva son **sumatorias**.
> - La posterior se arma en una tabla: fundamental × priori ÷ suma.
> - En el apartado e cambia la fundamental: ¿qué distribución tiene una suma de exponenciales?

**Solución**

**Variable:** $y$: tiempo hasta un evento. **Dominio:** $y>0$. **Parámetro:** $\theta\in\{1,2,3\}$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera la observación. Hay una sola, así que es también la verosimilitud.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0$$
:::

:::paso a Paso 2. Dist. a priori
? lo que se sabe de θ antes del dato.
+ Partimos del enunciado
$$\ap{f(\theta)=0.2,\;0.3,\;0.5}\quad\text{para }\theta=1,2,3$$
:::

:::paso n Paso 3 (a). Marginal
? $f(y)$: la probabilidad del dato sin saber $\theta$.
+ Partimos de fundamental × priori, sumando sobre los valores del parámetro
$$f(y)=\sum_{\theta}\fu{f(y\mid \theta)}\,\ap{f(\theta)}$$
+ Reemplazamos
$$f(y)=\fu{(1e^{-y})}\ap{(0.2)}+\fu{(2e^{-2y})}\ap{(0.3)}+\fu{(3e^{-3y})}\ap{(0.5)}$$
+ Queda
$$\boxed{f(y)=0.2e^{-y}+0.6e^{-2y}+1.5e^{-3y},\quad y>0}$$
:::

:::paso p Paso 4 (b). Dist. posterior
? $\po{f(\theta\mid y)}$: cuánto vale cada valor de $\theta$ después del dato.
+ Partimos de Bayes: cada sumando de la marginal entre la marginal
$$\po{f(\theta\mid y)}=\frac{\fu{f(y\mid \theta)}\,\ap{f(\theta)}}{f(y)}$$
+ Reemplazamos $y=2$ y ordenamos en una tabla: **× priori** y luego **÷ suma**
:::

| θ | f(y=2∣θ) | × priori | posterior |
|---|---|---|---|
| 1 | 0.13534 | 0.02707 | 0.6479 |
| 2 | 0.03663 | 0.01099 | 0.2631 |
| 3 | 0.00744 | 0.00372 | 0.0890 |
| Suma | | 0.04177 | 1 |

**c.** De la tabla:

$$\boxed{\po{\Pr(\theta>1\mid y=2)}=0.2631+0.0890=\mathbf{0.3521}}$$

:::paso r Paso 5 (d). Predictiva: una observación nueva
? cómo será una observación **nueva** $\tilde y$.
+ Partimos de la fórmula (parámetro discreto: sumatoria)
$$\pr{f(\tilde y\mid y)}=\sum_{\theta}\fu{f(\tilde y\mid \theta)}\,\po{f(\theta\mid y)}$$
+ Reemplazamos la fundamental con $\tilde y$
$$\pr{f(\tilde y\mid y)}=\sum_{\theta=1}^3\fu{\theta e^{-\theta\tilde y}}\,\po{f(\theta\mid y=2)}$$
+ Reemplazamos la posterior de la tabla, término por término
$$\pr{f(\tilde y\mid y)}=\fu{e^{-\tilde y}}\po{(0.6479)}+\fu{2e^{-2\tilde y}}\po{(0.2631)}+\fu{3e^{-3\tilde y}}\po{(0.0890)}$$
+ Multiplicamos cada θ por su peso (con los decimales completos: $2\times0.26306=0.5261$ y $3\times0.08900=0.2670$). Queda
$$\boxed{\pr{f(\tilde y\mid y=2)=0.6479\,e^{-\tilde y}+0.5261\,e^{-2\tilde y}+0.2670\,e^{-3\tilde y}},\quad\tilde y>0}$$
:::

:::paso r Paso 6 (d). La probabilidad pedida
? $\Pr(\tilde y\le3\mid y=2)$.
+ Partimos de integrar la predictiva entre 0 y 3, término por término
$$\int_0^3\theta e^{-\theta\tilde y}\,d\tilde y=1-e^{-3\theta}$$
+ Reemplazamos para θ = 1, 2, 3
$$\Pr(\tilde y\le3\mid y)=\po{0.6479}\,(0.95021)+\po{0.2631}\,(0.99752)+\po{0.0890}\,(0.99988)$$
+ Queda
$$\boxed{\pr{\Pr(\tilde y\le3\mid y=2)=\mathbf{0.9670783}}}$$
:::

:::paso f Paso 7 (e). Dist. fundamental de la suma
? la distribución de $\tilde y=\sum_{i=1}^m\tilde y_i$ dado θ. No está en las diapositivas: se deduce.
+ Partimos de una sola: la exponencial es una Gamma con forma 1
$$\fu{f(\tilde y_1\mid\theta)=\theta e^{-\theta\tilde y_1}}\;\Rightarrow\;\fu{\mathcal G(1,\theta)}$$
+ Suponemos que la suma $s$ de $k$ observaciones es $\mathcal G(k,\theta)$ y le agregamos una más. El nuevo total es $x$ si las $k$ primeras suman $s$ y la nueva vale $x-s$
$$f(x\mid\theta)=\int_0^x\fu{\frac{\theta^k}{\Gamma(k)}s^{k-1}e^{-\theta s}}\cdot\fu{\theta e^{-\theta(x-s)}}\,ds$$
+ Juntamos las exponenciales: $e^{-\theta s}\,e^{-\theta(x-s)}=e^{-\theta x}$, que ya no tiene $s$ y sale de la integral
$$f(x\mid\theta)=\frac{\theta^{k+1}}{\Gamma(k)}e^{-\theta x}\int_0^xs^{k-1}\,ds=\frac{\theta^{k+1}}{\Gamma(k)}e^{-\theta x}\cdot\frac{x^k}{k}$$
+ Reemplazamos $k\,\Gamma(k)=\Gamma(k+1)$: es una Gamma con forma $k+1$
$$f(x\mid\theta)=\frac{\theta^{k+1}}{\Gamma(k+1)}x^{(k+1)-1}e^{-\theta x}$$
+ Queda: cada observación suma 1 a la forma, así que con $m$
$$\boxed{\fu{\tilde y\mid\theta\sim\mathcal G(m,\theta)}}$$
:::

:::paso r Paso 8 (e). Predictiva: la suma de m observaciones
? la distribución de $\tilde y=\sum_{i=1}^m\tilde y_i$. **Cambia la fundamental**.
+ Partimos de la fundamental de la suma, la del paso 7
$$\fu{f(\tilde y\mid\theta)=\frac{\theta^m}{\Gamma(m)}\tilde y^{m-1}e^{-\theta\tilde y}},\quad\tilde y>0$$
+ Reemplazamos en la sumatoria
$$\pr{f(\tilde y\mid y)}=\sum_{\theta=1}^3\fu{\frac{\theta^m}{\Gamma(m)}\tilde y^{m-1}e^{-\theta\tilde y}}\,\po{f(\theta\mid y)}$$
+ Sacamos de la suma lo que no depende de θ (no se tacha)
$$\pr{f(\tilde y\mid y)}=\frac{\tilde y^{m-1}}{\Gamma(m)}\sum_{\theta=1}^3\theta^m e^{-\theta\tilde y}\,\po{f(\theta\mid y)}$$
+ Queda
$$\boxed{\pr{\begin{gathered}f(\tilde y\mid y=2)=\frac{\tilde y^{m-1}}{\Gamma(m)}\big[0.6479e^{-\tilde y}\\+0.2631(2^m)e^{-2\tilde y}\\+0.0890(3^m)e^{-3\tilde y}\big]\\\tilde y>0\end{gathered}}}$$
:::

Comprobación en R:

```r
theta <- 1:3
w <- dexp(2, rate = theta) * c(0.2, 0.3, 0.5)   # fundamental x priori
post <- w / sum(w)
round(post, 4)
#> [1] 0.6479 0.2631 0.0890
sum(post[theta > 1])
#> [1] 0.3520685
sum(post * pexp(3, rate = theta))
#> [1] 0.9670783
```
```python
import numpy as np
from scipy import stats
theta = np.array([1, 2, 3])
w = stats.expon.pdf(2, scale=1/theta) * [0.2, 0.3, 0.5]   # fundamental x priori
post = w / w.sum()
print(post.round(4))
print(post[theta > 1].sum().round(7))
print((post * stats.expon.cdf(3, scale=1/theta)).sum().round(7))
#> [0.6479 0.2631 0.089 ]
#> 0.3520685
#> 0.9670783
```

### 5. Pregunta 5: logística con θ discreto

> **Enunciado**
>
> Suponga que $y$ tiene distribución logística con parámetro de locación $\theta$ y parámetro de escala $\sigma=2$. Además, se sabe que $\theta$ solo puede tomar los valores 2, 3 y 4 con probabilidades iguales a 0.4, 0.5 y 0.1 respectivamente.
>
> **a.** Hallar la distribución marginal de $y$.
>
> **b.** Calcular $\Pr(\theta\ge3\mid y=1)$. *Respuesta:* 0.6424
>
> **c.** Hallar la distribución predictiva posterior para $\tilde y=\tilde y_i$.

:::dist
Fundamental @ Lo @ y\mid\theta @ \theta @ 2
= Marginal (diapositiva 7) @ f(y)=\sum_\theta\fu{f(y\mid\theta)}\,\ap{f(\theta)}
= Teorema de Bayes (diapositiva 7) @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{f(y)}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid y)}=\sum_\theta\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid y)}
~ El profesor no dio código para este capítulo: se resuelve a mano y los números se comprueban en R.
:::

> **💡 Pistas**
>
> - Mismo esquema que la pregunta 4, cambiando la fundamental.
> - Calcula f(y=1∣θ) para cada θ antes de multiplicar por la priori.
> - Comprueba el sentido del resultado: con y = 1, ¿qué θ salen favorecidos?

**Solución**

**Variable:** $y$: observación. **Dominio:** $y\in\mathbb R$. **Parámetro:** $\theta\in\{2,3,4\}$

:::paso f Paso 1. Dist. fundamental
? la logística con σ = 2. Hay una sola observación, así que es también la verosimilitud.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac{e^{-(y-\theta)/2}}{2\left(1+e^{-(y-\theta)/2}\right)^2}},\qquad y\in\mathbb R$$
:::

:::paso a Paso 2. Dist. a priori
? lo que se sabe de θ antes del dato.
+ Partimos del enunciado
$$\ap{f(\theta)=0.4,\;0.5,\;0.1}\quad\text{para }\theta=2,3,4$$
:::

:::paso n Paso 3 (a). Marginal
? $f(y)$: la probabilidad del dato sin saber $\theta$.
+ Partimos de fundamental × priori, sumando sobre los valores del parámetro
$$f(y)=\sum_{\theta}\fu{f(y\mid \theta)}\,\ap{f(\theta)}$$
+ Reemplazamos
$$f(y)=\fu{f(y\mid2)}\ap{(0.4)}+\fu{f(y\mid3)}\ap{(0.5)}+\fu{f(y\mid4)}\ap{(0.1)}$$
+ Queda
$$\boxed{\begin{gathered}f(y)=0.4\,\frac{e^{-(y-2)/2}}{2\left(1+e^{-(y-2)/2}\right)^2}\\+0.5\,\frac{e^{-(y-3)/2}}{2\left(1+e^{-(y-3)/2}\right)^2}\\+0.1\,\frac{e^{-(y-4)/2}}{2\left(1+e^{-(y-4)/2}\right)^2},\;\;y\in\mathbb R\end{gathered}}$$
:::

:::paso p Paso 4 (b). Dist. posterior
? $\po{f(\theta\mid y)}$: cuánto vale cada valor de $\theta$ después del dato.
+ Partimos de Bayes: cada sumando de la marginal entre la marginal
$$\po{f(\theta\mid y)}=\frac{\fu{f(y\mid \theta)}\,\ap{f(\theta)}}{f(y)}$$
+ Reemplazamos $y=1$ y ordenamos en una tabla: **× priori** y luego **÷ suma**
:::

| θ | f(y=1∣θ) | × priori | posterior |
|---|---|---|---|
| 2 | 0.11750 | 0.04700 | 0.4536 |
| 3 | 0.09831 | 0.04915 | 0.4744 |
| 4 | 0.07457 | 0.00746 | 0.0720 |
| Suma | | 0.10361 | 1 |

$$\boxed{\po{\Pr(\theta\ge3\mid y=1)}=0.4744+0.0720=\mathbf{0.5464}}$$

> [!note] La hoja dice 0.6424, que no puede ser: $y=1$ está más cerca de $\theta=2$ que de 3 o 4, así que el dato baja la probabilidad de $\theta\ge3$ respecto de la priori (0.6). El 0.6424 sale exacto si se **olvida el cuadrado** del denominador de la logística; con la densidad correcta es 0.5464. Conviene consultarlo con el profesor.

```r
theta <- 2:4
priori <- c(0.4, 0.5, 0.1)
w <- dlogis(1, location = theta, scale = 2) * priori   # fundamental x priori
post <- w / sum(w)
round(post, 4)
#> [1] 0.4536 0.4744 0.0720
sum(post[theta >= 3])
#> [1] 0.5463733
 # sin el cuadrado del denominador sale el valor de la hoja
e <- exp(-(1 - theta) / 2)
mal <- e / (2 * (1 + e)) * priori
sum(mal[theta >= 3]) / sum(mal)
#> [1] 0.6424037
```
```python
import numpy as np
from scipy import stats
theta = np.array([2, 3, 4])
priori = np.array([0.4, 0.5, 0.1])
w = stats.logistic.pdf(1, loc=theta, scale=2) * priori   # fundamental x priori
post = w / w.sum()
print(post.round(4))
print(post[theta >= 3].sum().round(7))
# sin el cuadrado del denominador sale el valor de la hoja
e = np.exp(-(1 - theta) / 2)
mal = e / (2 * (1 + e)) * priori
print((mal[theta >= 3].sum() / mal.sum()).round(7))
#> [0.4536 0.4744 0.072 ]
#> 0.5463733
#> 0.6424037
```

:::paso r Paso 5 (c). Predictiva: una observación nueva
? cómo será una observación **nueva** $\tilde y$.
+ Partimos de la fórmula (parámetro discreto: sumatoria)
$$\pr{f(\tilde y\mid y)}=\sum_{\theta}\fu{f(\tilde y\mid \theta)}\,\po{f(\theta\mid y)}$$
+ Reemplazamos la fundamental con $\tilde y$
$$\pr{f(\tilde y\mid y)}=\sum_{\theta=2}^4\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid y=1)}$$
+ Reemplazamos la posterior de la tabla, término por término
$$\pr{f(\tilde y\mid y)}=\fu{f(\tilde y\mid2)}\po{(0.4536)}+\fu{f(\tilde y\mid3)}\po{(0.4744)}+\fu{f(\tilde y\mid4)}\po{(0.0720)}$$
+ Queda
$$\boxed{\pr{\begin{gathered}f(\tilde y\mid y=1)=0.4536\,\frac{e^{-(\tilde y-2)/2}}{2\left(1+e^{-(\tilde y-2)/2}\right)^2}\\+0.4744\,\frac{e^{-(\tilde y-3)/2}}{2\left(1+e^{-(\tilde y-3)/2}\right)^2}\\+0.0720\,\frac{e^{-(\tilde y-4)/2}}{2\left(1+e^{-(\tilde y-4)/2}\right)^2},\;\;\tilde y\in\mathbb R\end{gathered}}}$$
:::

### 6. Pregunta 6: Laplace con μ discreto

> **Enunciado**
>
> Suponga que $y$ tiene distribución de Laplace con parámetro de locación $\mu$ y parámetro de escala $\sigma=2$. Además, se sabe que $\mu$ solo puede tomar los valores 1, 2 y 3 con probabilidades iguales a 0.5, 0.2 y 0.3 respectivamente.
>
> **a.** Hallar la distribución marginal de $y$.
>
> **b.** Hallar la distribución posterior para $\mu$.
>
> **c.** Calcular $\Pr(\mu\ge2\mid y=3)$. *Respuesta:* 0.69609
>
> **d.** Hallar la distribución predictiva posterior para $\tilde y=\tilde y_i$.

:::dist
Fundamental @ La @ y\mid\mu @ \mu @ 2
= Marginal (diapositiva 7) @ f(y)=\sum_\mu\fu{f(y\mid\mu)}\,\ap{f(\mu)}
= Teorema de Bayes (diapositiva 7) @ \po{f(\mu\mid y)}=\frac{\fu{f(y\mid\mu)}\,\ap{f(\mu)}}{f(y)}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid y)}=\sum_\mu\fu{f(\tilde y\mid\mu)}\,\po{f(\mu\mid y)}
~ El profesor no dio código para este capítulo: se resuelve a mano y los números se comprueban en R.
:::

> **💡 Pistas**
>
> - Mismo esquema que la pregunta 4.
> - Ojo con el valor absoluto en el exponente.
> - Para μ ≥ 2 se suman dos filas de la posterior.

**Solución**

**Variable:** $y$: observación. **Dominio:** $y\in\mathbb R$. **Parámetro:** $\mu\in\{1,2,3\}$

:::paso f Paso 1. Dist. fundamental
? la Laplace con σ = 2. Hay una sola observación, así que es también la verosimilitud.
+ Partimos de
$$\fu{f(y\mid\mu)=\frac14\exp\left\{-\frac{|y-\mu|}{2}\right\}},\qquad y\in\mathbb R$$
:::

:::paso a Paso 2. Dist. a priori
? lo que se sabe de μ antes del dato.
+ Partimos del enunciado
$$\ap{f(\mu)=0.5,\;0.2,\;0.3}\quad\text{para }\mu=1,2,3$$
:::

:::paso n Paso 3 (a). Marginal
? $f(y)$: la probabilidad del dato sin saber $\mu$.
+ Partimos de fundamental × priori, sumando sobre los valores del parámetro
$$f(y)=\sum_{\mu}\fu{f(y\mid \mu)}\,\ap{f(\mu)}$$
+ Reemplazamos
$$f(y)=\fu{\tfrac14e^{-|y-1|/2}}\ap{(0.5)}+\fu{\tfrac14e^{-|y-2|/2}}\ap{(0.2)}+\fu{\tfrac14e^{-|y-3|/2}}\ap{(0.3)}$$
+ Queda
$$\boxed{f(y)=\frac14\left[0.5e^{-|y-1|/2}+0.2e^{-|y-2|/2}+0.3e^{-|y-3|/2}\right]}$$
:::

:::paso p Paso 4 (b). Dist. posterior
? $\po{f(\mu\mid y)}$: cuánto vale cada valor de $\mu$ después del dato.
+ Partimos de Bayes: cada sumando de la marginal entre la marginal
$$\po{f(\mu\mid y)}=\frac{\fu{f(y\mid \mu)}\,\ap{f(\mu)}}{f(y)}$$
+ Reemplazamos $y=3$ y ordenamos en una tabla: **× priori** y luego **÷ suma**
:::

| μ | f(y=3∣μ) | × priori | posterior |
|---|---|---|---|
| 1 | 0.09197 | 0.04598 | 0.3039 |
| 2 | 0.15163 | 0.03033 | 0.2004 |
| 3 | 0.25000 | 0.07500 | 0.4957 |
| Suma | | 0.15131 | 1 |

**c.** De la tabla:

$$\boxed{\po{\Pr(\mu\ge2\mid y=3)}=0.2004+0.4957=\mathbf{0.6961}}$$

:::paso r Paso 5 (d). Predictiva: una observación nueva
? cómo será una observación **nueva** $\tilde y$.
+ Partimos de la fórmula (parámetro discreto: sumatoria)
$$\pr{f(\tilde y\mid y)}=\sum_{\mu}\fu{f(\tilde y\mid \mu)}\,\po{f(\mu\mid y)}$$
+ Reemplazamos la fundamental con $\tilde y$
$$\pr{f(\tilde y\mid y)}=\sum_{\mu=1}^3\fu{\tfrac14e^{-|\tilde y-\mu|/2}}\,\po{f(\mu\mid y=3)}$$
+ Reemplazamos la posterior de la tabla, término por término
$$\pr{f(\tilde y\mid y)}=\fu{\tfrac14e^{-|\tilde y-1|/2}}\po{(0.3039)}+\fu{\tfrac14e^{-|\tilde y-2|/2}}\po{(0.2004)}+\fu{\tfrac14e^{-|\tilde y-3|/2}}\po{(0.4957)}$$
+ Queda
$$\boxed{\pr{\begin{gathered}f(\tilde y\mid y=3)=\frac14\big[0.3039e^{-|\tilde y-1|/2}\\+0.2004e^{-|\tilde y-2|/2}\\+0.4957e^{-|\tilde y-3|/2}\big]\end{gathered}}}$$
:::

Comprobación en R:

```r
mu <- 1:3
w <- exp(-abs(3 - mu) / 2) / 4 * c(0.5, 0.2, 0.3)   # fundamental x priori
post <- w / sum(w)
round(post, 4)
#> [1] 0.3039 0.2004 0.4957
sum(post[mu >= 2])
#> [1] 0.6960909
```
```python
import numpy as np
mu = np.array([1, 2, 3])
w = np.exp(-abs(3 - mu) / 2) / 4 * [0.5, 0.2, 0.3]   # fundamental x priori
post = w / w.sum()
print(post.round(4))
print(post[mu >= 2].sum().round(7))
#> [0.3039 0.2004 0.4957]
#> 0.6960909
```

### 7. Pregunta 7: Weibull con α discreto

> **Enunciado**
>
> Suponga que $y$ tiene distribución de Weibull con parámetro de locación $\alpha$ y parámetro de escala $\beta=2$. Además, se sabe que $\alpha$ solo puede tomar los valores 3, 5 y 7 con probabilidades iguales a 0.1, 0.4 y 0.5 respectivamente.
>
> **a.** Hallar la distribución marginal de $y$.
>
> **b.** Hallar la distribución posterior para $\alpha$.
>
> **c.** Calcular $\Pr(3\le\alpha\le6\mid y=1)$.
>
> **d.** Hallar la distribución predictiva posterior para $\tilde y=\tilde y_i$.

:::dist
Fundamental @ W @ y\mid\alpha @ \alpha @ 2
= Marginal (diapositiva 7) @ f(y)=\sum_\alpha\fu{f(y\mid\alpha)}\,\ap{f(\alpha)}
= Teorema de Bayes (diapositiva 7) @ \po{f(\alpha\mid y)}=\frac{\fu{f(y\mid\alpha)}\,\ap{f(\alpha)}}{f(y)}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid y)}=\sum_\alpha\fu{f(\tilde y\mid\alpha)}\,\po{f(\alpha\mid y)}
~ El profesor no dio código para este capítulo: se resuelve a mano y los números se comprueban en R.
:::

> **💡 Pistas**
>
> - α es la forma de la Weibull, y la escala es 2.
> - Mismo esquema de tabla: fundamental × priori ÷ suma.
> - En el apartado c, ¿qué valores posibles de α caen entre 3 y 6?

**Solución**

> [!note] La hoja llama a $\alpha$ «parámetro de locación», pero en la Weibull es el de **forma**. Se usa la parametrización de Gelman, con escala $\beta=2$.

**Variable:** $y$: tiempo de vida. **Dominio:** $y>0$. **Parámetro:** $\alpha\in\{3,5,7\}$

:::paso f Paso 1. Dist. fundamental
? la Weibull con escala 2. Hay una sola observación, así que es también la verosimilitud.
+ Partimos de
$$\fu{f(y\mid\alpha)=\frac{\alpha}{2^\alpha}y^{\alpha-1}\exp\left\{-\left(\frac y2\right)^\alpha\right\}},\qquad y>0$$
:::

:::paso a Paso 2. Dist. a priori
? lo que se sabe de α antes del dato.
+ Partimos del enunciado
$$\ap{f(\alpha)=0.1,\;0.4,\;0.5}\quad\text{para }\alpha=3,5,7$$
:::

:::paso n Paso 3 (a). Marginal
? $f(y)$: la probabilidad del dato sin saber $\alpha$.
+ Partimos de fundamental × priori, sumando sobre los valores del parámetro
$$f(y)=\sum_{\alpha}\fu{f(y\mid \alpha)}\,\ap{f(\alpha)}$$
+ Reemplazamos
$$f(y)=\fu{f(y\mid3)}\ap{(0.1)}+\fu{f(y\mid5)}\ap{(0.4)}+\fu{f(y\mid7)}\ap{(0.5)}$$
+ Queda
$$\boxed{\begin{gathered}f(y)=0.1\cdot\frac{3}{2^3}y^2e^{-(y/2)^3}\\+0.4\cdot\frac{5}{2^5}y^4e^{-(y/2)^5}\\+0.5\cdot\frac{7}{2^7}y^6e^{-(y/2)^7},\;\;y>0\end{gathered}}$$
:::

:::paso p Paso 4 (b). Dist. posterior
? $\po{f(\alpha\mid y)}$: cuánto vale cada valor de $\alpha$ después del dato.
+ Partimos de Bayes: cada sumando de la marginal entre la marginal
$$\po{f(\alpha\mid y)}=\frac{\fu{f(y\mid \alpha)}\,\ap{f(\alpha)}}{f(y)}$$
+ Reemplazamos $y=1$ y ordenamos en una tabla: **× priori** y luego **÷ suma**
:::

| α | f(y=1∣α) | × priori | posterior |
|---|---|---|---|
| 3 | 0.33094 | 0.03309 | 0.2740 |
| 5 | 0.15144 | 0.06058 | 0.5015 |
| 7 | 0.05426 | 0.02713 | 0.2246 |
| Suma | | 0.12080 | 1 |

**c.** Entre 3 y 6 están los valores 3 y 5:

$$\boxed{\po{\Pr(3\le\alpha\le6\mid y=1)}=0.27395+0.50146=\mathbf{0.7754}}$$

:::paso r Paso 5 (d). Predictiva: una observación nueva
? cómo será una observación **nueva** $\tilde y$.
+ Partimos de la fórmula (parámetro discreto: sumatoria)
$$\pr{f(\tilde y\mid y)}=\sum_{\alpha}\fu{f(\tilde y\mid \alpha)}\,\po{f(\alpha\mid y)}$$
+ Reemplazamos la fundamental con $\tilde y$
$$\pr{f(\tilde y\mid y)}=\sum_{\alpha}\fu{\frac{\alpha}{2^\alpha}\tilde y^{\alpha-1}e^{-(\tilde y/2)^\alpha}}\,\po{f(\alpha\mid y=1)}$$
+ Reemplazamos la posterior de la tabla, término por término
$$\pr{f(\tilde y\mid y)}=\fu{f(\tilde y\mid3)}\po{(0.2740)}+\fu{f(\tilde y\mid5)}\po{(0.5015)}+\fu{f(\tilde y\mid7)}\po{(0.2246)}$$
+ Queda
$$\boxed{\pr{\begin{gathered}f(\tilde y\mid y=1)=0.2740\cdot\frac{3}{2^3}\tilde y^2e^{-(\tilde y/2)^3}\\+0.5015\cdot\frac{5}{2^5}\tilde y^4e^{-(\tilde y/2)^5}\\+0.2246\cdot\frac{7}{2^7}\tilde y^6e^{-(\tilde y/2)^7},\;\;\tilde y>0\end{gathered}}}$$
:::

Comprobación en R (`shape` es la forma α y `scale` la escala β):

```r
alfa <- c(3, 5, 7)
w <- dweibull(1, shape = alfa, scale = 2) * c(0.1, 0.4, 0.5)   # fundamental x priori
post <- w / sum(w)
round(post, 4)
#> [1] 0.2740 0.5015 0.2246
sum(post[alfa >= 3 & alfa <= 6])
#> [1] 0.7754091
```
```python
import numpy as np
from scipy import stats
alfa = np.array([3, 5, 7])
w = stats.weibull_min.pdf(1, alfa, scale=2) * [0.1, 0.4, 0.5]   # fundamental x priori
post = w / w.sum()
print(post.round(4))
print(post[(alfa >= 3) & (alfa <= 6)].sum().round(7))
#> [0.274  0.5015 0.2246]
#> 0.7754091
```

### 8. Pregunta 8: exponencial con priori gamma inversa

> **Enunciado**
>
> Suponga que $f(y\mid\theta)=\frac1\theta\exp\left\{-\frac y\theta\right\}$, para $y>0$, y que la distribución a priori de $\theta$ es gamma inversa $(\alpha,\beta)$.
>
> **a.** Hallar la función de verosimilitud considerando $n$ observaciones obtenidas al azar desde la distribución fundamental.
>
> **b.** Obtener la distribución posterior.
>
> **c.** Hallar la distribución predictiva posterior para $\tilde y=\tilde y_i$.
>
> **d.** Sea $\tilde w=\tilde y+\beta_n$. Probar que $\tilde w\mid\underline{y}$ tiene distribución de Pareto$(\alpha_n,\beta_n)$.

:::dist
Fundamental (aquí la tasa es 1/θ) @ E @ y\mid\theta @ \frac{1}{\theta}
A priori @ GI @ \theta @ \alpha @ \beta
Posterior @ GI @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
= Posterior (diapositiva 8) @ \po{f(\theta\mid\underline{y})}\propto\ve{L(\theta\mid\underline{y})}\,\ap{f(\theta)}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid\underline{y})}=\int\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\underline{y})}\,d\theta
~ El profesor no dio código para este capítulo: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - La fundamental es una exponencial escrita con la **media** θ.
> - En la posterior, junta potencias de θ con potencias de θ y exponenciales con exponenciales.
> - En la predictiva, lo que queda dentro de la integral es otra gamma inversa.
> - El cambio de variable es solo un desplazamiento.
> - La densidad Pareto$(a,b)$ no está en las diapositivas ni en Gelman: la da el enunciado de la pregunta 17, $ab^a/x^{a+1}$ para $x>b$.

**Solución**

**Variable:** $y$: tiempo hasta un evento. $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y>0$. **Parámetro:** $\theta>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac1\theta e^{-y/\theta}},\qquad y>0$$
:::

:::paso v Paso 2 (a). Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\theta\mid\y)}=\fu{\frac1\theta e^{-y_1/\theta}}\cdot\fu{\frac1\theta e^{-y_2/\theta}}\cdots\fu{\frac1\theta e^{-y_n/\theta}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\underbrace{\frac1\theta\cdot\frac1\theta\cdots\frac1\theta}_{n\text{ veces}}\cdot e^{-y_1/\theta-y_2/\theta-\dots-y_n/\theta}$$
+ Tachamos: **nada**, todos los términos dependen del parámetro
+ Queda
$$\boxed{\ve{L(\theta\mid\y)=\theta^{-n}e^{-\sum y_i/\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos. Solo importa la parte que tiene $\theta$.
+ Partimos de la gamma inversa completa
$$\ap{f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\theta^{-(\alpha+1)}e^{-\beta/\theta}}\qquad \theta>0$$
+ Tachamos la constante: **no depende de** $\theta$
$$\ap{f(\theta)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;\ap{\theta^{-(\alpha+1)}e^{-\beta/\theta}}$$
+ Queda (al quitar la constante, el = pasa a ∝)
$$\boxed{\ap{f(\theta)\propto \theta^{-(\alpha+1)}e^{-\beta/\theta}}}$$
:::

:::paso p Paso 4 (b). Dist. posterior
? $\po{f(\theta\mid\y)}$, que todavía no conocemos: lo que se sabe de $\theta$ después de ver los datos.
+ Partimos del teorema de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{f(\y)}$$
+ Tachamos el denominador: **no depende de** $\theta$
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{\cancel{f(\y)}}$$
$$\po{f(\theta\mid\y)}\propto\ve{L(\theta\mid\y)}\cdot\ap{f(\theta)}$$
+ Reemplazamos con lo que salió de los pasos 2 y 3
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{-n}e^{-\sum y_i/\theta}}\cdot\ap{\theta^{-(\alpha+1)}e^{-\beta/\theta}}$$
+ Juntamos los términos de la misma base (se suman los exponentes)
$$\po{f(\theta\mid\y)}\propto \theta^{-\ve{n}-(\ap{\alpha}+1)}\,e^{-\ve{\sum y_i}/\theta-\ap{\beta}/\theta}$$
$$\po{f(\theta\mid\y)}\propto \theta^{-(\ap{\alpha}+\ve{n}+1)}\exp\left\{-\frac{\ap{\beta}+\ve{\sum y_i}}{\theta}\right\}$$
+ Queda: se compara con la forma de la gamma inversa, $\theta^{-(a+1)}e^{-b/\theta}$, y se lee $a$ y $b$
$$\boxed{\po{\theta\mid\y\sim \mathcal{GI}(\alpha_n=\ap{\alpha}+\ve{n},\;\beta_n=\ap{\beta}+\ve{\textstyle\sum y_i})}}$$
$$\po{f(\theta\mid\y)=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}$$
:::

:::paso r Paso 5 (c). Predictiva: una observación nueva
? cómo se comportará algo **nuevo**, sin que aparezca el parámetro.
+ Partimos de la fórmula (parámetro continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{f(\tilde y\mid \theta)}\;\po{f(\theta\mid\y)}\;d\theta$$
+ Reemplazamos: la fundamental de $\tilde y$ y la posterior
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{\frac1\theta e^{-\tilde y/\theta}}\cdot\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}\,d\theta$$
+ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**
$$\pr{f(\tilde y\mid\y)}=\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\fu{\theta^{-1}e^{-\tilde y/\theta}}\,\po{\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}\,d\theta$$
+ Juntamos lo que quedó adentro
$$\pr{f(\tilde y\mid\y)}=\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\theta^{-(\alpha_n+2)}\,e^{-(\fu{\tilde y}+\po{\beta_n})/\theta}\,d\theta$$
+ La integral: adentro quedó la forma de una gamma inversa, $\theta^{-(a+1)}e^{-b/\theta}$, con $a=\alpha_n+1$ y $b=\tilde y+\beta_n$, y se sabe que
$$\int_0^\infty \theta^{-(a+1)}e^{-b/\theta}\,d\theta=\frac{\Gamma(a)}{b^a}$$
$$\pr{f(\tilde y\mid\y)}=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+1)}{(\tilde y+\beta_n)^{\alpha_n+1}}$$
+ Reemplazamos $\Gamma(\alpha_n+1)=\alpha_n\,\Gamma(\alpha_n)$
$$\pr{f(\tilde y\mid\y)}=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\alpha_n\Gamma(\alpha_n)}{(\tilde y+\beta_n)^{\alpha_n+1}}$$
+ Tachamos lo que está **arriba y abajo** (se simplifica, el = se mantiene)
$$\pr{f(\tilde y\mid\y)}=\frac{\beta_n^{\alpha_n}}{\cancel{\Gamma(\alpha_n)}}\cdot\frac{\alpha_n\,\cancel{\Gamma(\alpha_n)}}{(\tilde y+\beta_n)^{\alpha_n+1}}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\frac{\alpha_n\,\beta_n^{\alpha_n}}{(\tilde y+\beta_n)^{\alpha_n+1}}}},\quad\tilde y>0$$
:::

:::paso r Paso 6 (d). Cambio de variable
? la distribución de $\tilde w$, una transformación de $\tilde y$. No está en las diapositivas: se deduce.
+ Partimos de la fórmula del cambio de variable
$$f(\tilde w\mid\y)=\pr{f_{\tilde y}\big(\tilde y(\tilde w)\mid\y\big)}\left|\frac{d\tilde y}{d\tilde w}\right|$$
+ Reemplazamos: primero se despeja $\tilde y$ y se deriva
$$\tilde y=\tilde w-\beta_n,\qquad \frac{d\tilde y}{d\tilde w}=1$$
$$f(\tilde w\mid\y)=\pr{\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde w-\beta_n+\beta_n)^{\alpha_n+1}}}\cdot1$$
+ Tachamos lo que se anula o se simplifica
$$f(\tilde w\mid\y)=\pr{\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde w\,\cancel{-\beta_n}\,\cancel{+\beta_n})^{\alpha_n+1}}}$$
+ Queda. Como $\tilde y>0$, entonces $\tilde w>\beta_n$
$$\boxed{\pr{f(\tilde w\mid\y)=\frac{\alpha_n\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}}}},\;\tilde w>\beta_n\;\Rightarrow\;\pr{\tilde w\mid\y\sim\text{Pareto}(\alpha_n,\beta_n)}\;\;\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
y = np.array([1.2, 0.7, 3.1, 2.0]); n = len(y)   # datos inventados
a, b = 3, 4
fund = lambda y, t: np.exp(-y / t) / t
priori = stats.invgamma(a, scale=b)
an, bn = a + n, b + y.sum()
post = stats.invgamma(an, scale=bn)
# b. posterior en 2: verosimilitud x priori entre su integral, y la fórmula
nucleo = lambda t: np.prod(fund(y, t)) * priori.pdf(t)
print(round(nucleo(2) / quad(nucleo, 0, np.inf)[0], 5), round(post.pdf(2), 5))
# c. predictiva en 1.5: la integral, y la fórmula
pred = lambda v: an * bn**an / (v + bn)**(an + 1)
print(round(quad(lambda t: fund(1.5, t) * post.pdf(t), 0, np.inf)[0], 5), round(pred(1.5), 5))
# d. Pr(w <= 14), con w = y + bn: integrando la predictiva, y con la Pareto
print(round(quad(pred, 0, 14 - bn)[0], 5), round(stats.pareto.cdf(14, an, scale=bn), 5))
#> 0.43207 0.43207
#> 0.22886 0.22886
#> 0.81514 0.81514
```

### 9. Pregunta 9: modelo Erlang

> **Enunciado**
>
> Sea la distribución de Erlang definida por:
>
> $$f(y\mid\theta)=\theta\exp\{-\theta y\}\frac{(\theta y)^{k-1}}{(k-1)!}$$
>
> para $y>0$ y $k$ conocido. Suponga que la distribución a priori de $\theta$ es gamma$(\alpha,\beta)$.
>
> **a.** Hallar la función de verosimilitud considerando $n$ observaciones obtenidas al azar desde la distribución fundamental.
>
> **b.** Obtener la distribución posterior.
>
> **c.** Hallar la distribución predictiva posterior para $\tilde y=\tilde y_i$.
>
> **d.** Sea $\tilde w=\frac{\alpha_n}{k\beta_n}\tilde y$. Probar que $\tilde w\mid\underline{y}$ tiene distribución de Fisher$(2k,2\alpha_n)$.

:::dist
Fundamental (Erlang es una Gamma con forma entera) @ G @ y\mid\theta @ k @ \theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
= Posterior (diapositiva 8) @ \po{f(\theta\mid\underline{y})}\propto\ve{L(\theta\mid\underline{y})}\,\ap{f(\theta)}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid\underline{y})}=\int\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\underline{y})}\,d\theta
~ El profesor no dio código para este capítulo: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - Como k es conocido, los factoriales y las potencias de y no dependen de θ.
> - La posterior es de la misma familia que la priori.
> - En la predictiva, busca un núcleo Gamma dentro de la integral.
> - En el apartado d, los βₙ deben desaparecer.
> - La densidad de Fisher no está en las diapositivas ni en Gelman (se deduce en el último paso). Al final hay que reconocer la forma $x^{\nu_1/2-1}\left(1+\frac{\nu_1}{\nu_2}x\right)^{-(\nu_1+\nu_2)/2}$.

**Solución**

**Variable:** $y$: tiempo hasta el evento número $k$. $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y>0$. **Parámetro:** $\theta>0$, con $k$ conocido

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta\,e^{-\theta y}\frac{(\theta y)^{k-1}}{(k-1)!}},\qquad y>0$$
+ Juntamos las potencias de $\theta$: $\theta\cdot\theta^{k-1}=\theta^k$
$$\fu{f(y\mid\theta)=\frac{\theta^k y^{k-1}e^{-\theta y}}{(k-1)!}}$$
:::

:::paso v Paso 2 (a). Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\theta\mid\y)}=\fu{\frac{\theta^k y_1^{k-1}e^{-\theta y_1}}{(k-1)!}}\cdot\fu{\frac{\theta^k y_2^{k-1}e^{-\theta y_2}}{(k-1)!}}\cdots\fu{\frac{\theta^k y_n^{k-1}e^{-\theta y_n}}{(k-1)!}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\frac{\theta^{nk}\left(\prod y_i\right)^{k-1}e^{-\theta\sum y_i}}{[(k-1)!]^n}$$
+ Tachamos lo que **no depende de** $\theta$ (los datos y factoriales), y el = pasa a ∝
$$\ve{L(\theta\mid\y)}=\frac{\ve{\theta^{nk}}\,\cancel{\left(\prod y_i\right)^{k-1}}\,\ve{e^{-\theta\sum y_i}}}{\cancel{[(k-1)!]^n}}$$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto\theta^{nk}e^{-\theta\sum y_i}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos. Solo importa la parte que tiene $\theta$.
+ Partimos de la Gamma completa
$$\ap{f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\theta}}\qquad \theta>0$$
+ Tachamos la constante: **no depende de** $\theta$
$$\ap{f(\theta)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;\ap{\theta^{\alpha-1}e^{-\beta\theta}}$$
+ Queda (al quitar la constante, el = pasa a ∝)
$$\boxed{\ap{f(\theta)\propto \theta^{\alpha-1}e^{-\beta\theta}}}$$
:::

:::paso p Paso 4 (b). Dist. posterior
? $\po{f(\theta\mid\y)}$, que todavía no conocemos: lo que se sabe de $\theta$ después de ver los datos.
+ Partimos del teorema de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{f(\y)}$$
+ Tachamos el denominador: **no depende de** $\theta$
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{\cancel{f(\y)}}$$
$$\po{f(\theta\mid\y)}\propto\ve{L(\theta\mid\y)}\cdot\ap{f(\theta)}$$
+ Reemplazamos con lo que salió de los pasos 2 y 3
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{nk}e^{-\theta\sum y_i}}\cdot\ap{\theta^{\alpha-1}e^{-\beta\theta}}$$
+ Juntamos los términos de la misma base (se suman los exponentes)
$$\po{f(\theta\mid\y)}\propto \theta^{\ve{nk}+\ap{\alpha}-1}\,e^{-\ve{\sum y_i}\,\theta-\ap{\beta}\theta}$$
$$\po{f(\theta\mid\y)}\propto \theta^{(\ap{\alpha}+\ve{nk})-1}\,e^{-(\ap{\beta}+\ve{\sum y_i})\theta}$$
+ Queda: se compara con la forma de la Gamma, $\theta^{a-1}e^{-b\theta}$, y se lee $a$ y $b$
$$\boxed{\po{\theta\mid\y\sim \mathcal G(\alpha_n=\ap{\alpha}+\ve{nk},\;\beta_n=\ap{\beta}+\ve{\textstyle\sum y_i})}}$$
$$\po{f(\theta\mid\y)=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}$$
:::

:::paso r Paso 5 (c). Predictiva: una observación nueva
? cómo se comportará algo **nuevo**, sin que aparezca el parámetro.
+ Partimos de la fórmula (parámetro continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{f(\tilde y\mid \theta)}\;\po{f(\theta\mid\y)}\;d\theta$$
+ Reemplazamos: la fundamental de $\tilde y$ y la posterior, con $(k-1)!=\Gamma(k)$
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{\frac{\theta^k\tilde y^{k-1}e^{-\theta\tilde y}}{\Gamma(k)}}\cdot\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}\,d\theta$$
+ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**
$$\pr{f(\tilde y\mid\y)}=\frac{\fu{\tilde y^{k-1}}}{\fu{\Gamma(k)}}\cdot\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\fu{\theta^{k}e^{-\theta\tilde y}}\,\po{\theta^{\alpha_n-1}e^{-\beta_n\theta}}\,d\theta$$
+ Juntamos lo que quedó adentro
$$\pr{f(\tilde y\mid\y)}=\frac{\fu{\tilde y^{k-1}}}{\fu{\Gamma(k)}}\cdot\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\theta^{(\alpha_n+k)-1}\,e^{-(\fu{\tilde y}+\po{\beta_n})\theta}\,d\theta$$
+ La integral: adentro quedó la forma de una Gamma, $\theta^{a-1}e^{-b\theta}$, con $a=\alpha_n+k$ y $b=\tilde y+\beta_n$, y se sabe que
$$\int_0^\infty \theta^{a-1}e^{-b\theta}\,d\theta=\frac{\Gamma(a)}{b^a}$$
$$\pr{f(\tilde y\mid\y)}=\frac{\tilde y^{k-1}\beta_n^{\alpha_n}}{\Gamma(k)\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+k)}{(\tilde y+\beta_n)^{\alpha_n+k}}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\frac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\tilde y^{k-1}}{(\tilde y+\beta_n)^{\alpha_n+k}}}},\quad\tilde y>0$$
:::

:::paso r Paso 6 (d). Cambio de variable
? la distribución de $\tilde w$, una transformación de $\tilde y$. No está en las diapositivas: se deduce.
+ Partimos de la fórmula del cambio de variable
$$f(\tilde w\mid\y)=\pr{f_{\tilde y}\big(\tilde y(\tilde w)\mid\y\big)}\left|\frac{d\tilde y}{d\tilde w}\right|$$
+ Reemplazamos: primero se despeja $\tilde y$ y se deriva
$$\tilde y=\frac{k\beta_n}{\alpha_n}\tilde w,\qquad \frac{d\tilde y}{d\tilde w}=\frac{k\beta_n}{\alpha_n}$$
$$\tilde y+\beta_n=\frac{k\beta_n}{\alpha_n}\tilde w+\beta_n=\beta_n\left(1+\frac{k}{\alpha_n}\tilde w\right)$$
$$f(\tilde w\mid\y)=\frac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\left(\frac{k\beta_n}{\alpha_n}\tilde w\right)^{k-1}}{\beta_n^{\alpha_n+k}\left(1+\frac{k}{\alpha_n}\tilde w\right)^{\alpha_n+k}}\cdot\frac{k\beta_n}{\alpha_n}$$
+ Tachamos las potencias de $\beta_n$ que están arriba y abajo
$$f(\tilde w\mid\y)=\frac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\cdot\frac{\cancel{\beta_n^{\alpha_n}}\,\cancel{\beta_n^{k-1}}\left(\frac{k}{\alpha_n}\right)^{k-1}\tilde w^{k-1}}{\cancel{\beta_n^{\alpha_n+k}}\left(1+\frac{k}{\alpha_n}\tilde w\right)^{\alpha_n+k}}\cdot\frac{k\,\cancel{\beta_n}}{\alpha_n}$$
+ Juntamos las potencias de $\frac{k}{\alpha_n}$ (son $k-1$ y una más) y multiplicamos arriba y abajo por 2
$$f(\tilde w\mid\y)=\frac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\left(\frac{2k}{2\alpha_n}\right)^{k}\tilde w^{k-1}\left(1+\frac{2k}{2\alpha_n}\tilde w\right)^{-(\alpha_n+k)}$$
+ Queda, con $\nu_1=2k$ y $\nu_2=2\alpha_n$ (así $k=\frac{\nu_1}{2}$ y $\alpha_n+k=\frac{\nu_1+\nu_2}{2}$)
$$\boxed{\begin{gathered}f(\tilde w\mid\y)=\frac{\Gamma\left(\frac{\nu_1+\nu_2}{2}\right)}{\Gamma\left(\frac{\nu_1}{2}\right)\Gamma\left(\frac{\nu_2}{2}\right)}\left(\frac{\nu_1}{\nu_2}\right)^{\nu_1/2}\\\times\tilde w^{\nu_1/2-1}\left(1+\frac{\nu_1}{\nu_2}\tilde w\right)^{-(\nu_1+\nu_2)/2}\\\tilde w>0\end{gathered}}$$
:::

:::paso n Paso 7 (d). Por qué esa densidad es la de Fisher
? la densidad $F(\nu_1,\nu_2)$. No está en las diapositivas ni en Gelman: se deduce de su definición.
+ Partimos de la definición: con $u\sim\chi^2_{\nu_1}$ y $v\sim\chi^2_{\nu_2}$ independientes
$$x=\frac{u/\nu_1}{v/\nu_2}\sim F(\nu_1,\nu_2)$$
+ La chi-cuadrado es una Gamma, $\chi^2_\nu=\mathcal G\left(\frac\nu2,\frac12\right)$. Con $v$ fijo se despeja $u$ y se deriva
$$u=\frac{\nu_1}{\nu_2}vx,\qquad\frac{du}{dx}=\frac{\nu_1}{\nu_2}v$$
+ Reemplazamos: densidad de $u$ × jacobiano × densidad de $v$, y se integra $v$
$$\begin{gathered}f(x)=\int_0^\infty\frac{(1/2)^{\nu_1/2}}{\Gamma\left(\frac{\nu_1}{2}\right)}\left(\frac{\nu_1}{\nu_2}vx\right)^{\nu_1/2-1}e^{-\frac{\nu_1}{2\nu_2}vx}\\\times\frac{\nu_1}{\nu_2}v\cdot\frac{(1/2)^{\nu_2/2}}{\Gamma\left(\frac{\nu_2}{2}\right)}v^{\nu_2/2-1}e^{-v/2}\,dv\end{gathered}$$
+ Sacamos de la integral lo que no tiene $v$ y juntamos sus potencias: $\left(\frac{\nu_1}2-1\right)+1+\left(\frac{\nu_2}2-1\right)=\frac{\nu_1+\nu_2}2-1$
$$\begin{gathered}f(x)=\frac{(1/2)^{(\nu_1+\nu_2)/2}}{\Gamma\left(\frac{\nu_1}{2}\right)\Gamma\left(\frac{\nu_2}{2}\right)}\left(\frac{\nu_1}{\nu_2}\right)^{\nu_1/2}x^{\nu_1/2-1}\\\times\int_0^\infty v^{\frac{\nu_1+\nu_2}{2}-1}e^{-\frac12\left(1+\frac{\nu_1}{\nu_2}x\right)v}\,dv\end{gathered}$$
+ La integral es otra forma de Gamma, con $a=\frac{\nu_1+\nu_2}{2}$ y $b=\frac12\left(1+\frac{\nu_1}{\nu_2}x\right)$
$$\int_0^\infty v^{a-1}e^{-bv}\,dv=\frac{\Gamma(a)}{b^a}=\frac{\Gamma\left(\frac{\nu_1+\nu_2}{2}\right)}{(1/2)^{(\nu_1+\nu_2)/2}\left(1+\frac{\nu_1}{\nu_2}x\right)^{(\nu_1+\nu_2)/2}}$$
+ Tachamos $(1/2)^{(\nu_1+\nu_2)/2}$, que está arriba y abajo. Queda
$$\begin{gathered}f(x)=\frac{\Gamma\left(\frac{\nu_1+\nu_2}{2}\right)}{\Gamma\left(\frac{\nu_1}{2}\right)\Gamma\left(\frac{\nu_2}{2}\right)}\left(\frac{\nu_1}{\nu_2}\right)^{\nu_1/2}\\\times x^{\nu_1/2-1}\left(1+\frac{\nu_1}{\nu_2}x\right)^{-(\nu_1+\nu_2)/2}\\x>0\end{gathered}$$
+ Es la misma función del paso 6, con $\nu_1=2k$ y $\nu_2=2\alpha_n$
$$\boxed{\tilde w\mid\y\sim F(2k,\,2\alpha_n)}\qquad\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
from scipy.special import gamma
y = np.array([1.2, 0.7, 3.1, 2.0]); n = len(y)   # datos inventados
a, b = 3, 4; k = 2
fund = lambda y, t: t * np.exp(-t * y) * (t * y)**(k - 1) / gamma(k)   # gamma(k) = (k-1)!
priori = stats.gamma(a, scale=1/b)   # scale = 1/tasa
an, bn = a + n * k, b + y.sum()
post = stats.gamma(an, scale=1/bn)
# b. posterior en 2: verosimilitud x priori entre su integral, y la fórmula
nucleo = lambda t: np.prod(fund(y, t)) * priori.pdf(t)
print(round(nucleo(2) / quad(nucleo, 0, np.inf)[0], 5), round(post.pdf(2), 5))
# c. predictiva en 1.5: la integral, y la fórmula
pred = lambda v: gamma(an + k) / (gamma(k) * gamma(an)) * bn**an * v**(k - 1) / (v + bn)**(an + k)
print(round(quad(lambda t: fund(1.5, t) * post.pdf(t), 0, np.inf)[0], 5), round(pred(1.5), 5))
# d. Pr(w <= 1.2), con w = an y / (k bn): integrando la predictiva, y con la F
print(round(quad(pred, 0, 1.2 * k * bn / an)[0], 5), round(stats.f.cdf(1.2, 2 * k, 2 * an), 5))
#> 0.02246 0.02246
#> 0.31057 0.31057
#> 0.6612 0.6612
```

### 10. Pregunta 10: modelo de Maxwell

> **Enunciado**
>
> Suponga que se toma una muestra aleatoria de tamaño $n$ desde la distribución de Maxwell:
>
> $$f(y\mid\theta)=\sqrt{\frac2\pi}\,\theta^{3/2}y^2\exp\left\{-\frac\theta2y^2\right\}$$
>
> para $y>0$ y que la distribución a priori de $\theta$ es gamma$(\alpha,\beta)$.
>
> **a.** Hallar la función de verosimilitud.
>
> **b.** Obtener la distribución posterior.
>
> **c.** Hallar la distribución predictiva posterior para $\tilde y=\tilde y_i$.
>
> **d.** Sea $\tilde w=\frac{\alpha_n}{3\beta_n}\tilde y^2$. Probar que $\tilde w\mid\underline{y}$ tiene distribución de Fisher$(3,2\alpha_n)$. *Ayuda:* considerar que $\Gamma\left(\frac32\right)=\frac{\sqrt\pi}2$.

:::dist
= Fundamental, la del enunciado (Maxwell) @ \begin{gathered}\fu{f(y\mid\theta)=\sqrt{\frac2\pi}\,\theta^{3/2}y^2\exp\left\{-\frac\theta2y^2\right\}}\\y>0\end{gathered}
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
= Posterior (diapositiva 8) @ \po{f(\theta\mid\underline{y})}\propto\ve{L(\theta\mid\underline{y})}\,\ap{f(\theta)}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid\underline{y})}=\int\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\underline{y})}\,d\theta
~ El profesor no dio código para este capítulo: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - En la verosimilitud importa la potencia de θ: cada observación aporta 3/2.
> - La priori es Gamma: compara con esa forma.
> - Para la F usa la ayuda: Γ(3/2) = √π/2.
> - La densidad de Fisher no está en las diapositivas ni en Gelman (se deduce en la pregunta 9). Al final hay que reconocer la forma $x^{\nu_1/2-1}\left(1+\frac{\nu_1}{\nu_2}x\right)^{-(\nu_1+\nu_2)/2}$.

**Solución**

**Variable:** $y$: rapidez de una partícula. $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y>0$. **Parámetro:** $\theta>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\sqrt{\frac2\pi}\,\theta^{3/2}y^2e^{-\theta y^2/2}},\qquad y>0$$
:::

:::paso v Paso 2 (a). Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\theta\mid\y)}=\fu{\sqrt{\tfrac2\pi}\,\theta^{3/2}y_1^2e^{-\theta y_1^2/2}}\cdot\fu{\sqrt{\tfrac2\pi}\,\theta^{3/2}y_2^2e^{-\theta y_2^2/2}}\cdots\fu{\sqrt{\tfrac2\pi}\,\theta^{3/2}y_n^2e^{-\theta y_n^2/2}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\left(\tfrac2\pi\right)^{n/2}\theta^{3n/2}\prod y_i^2\;e^{-\theta\sum y_i^2/2}$$
+ Tachamos lo que **no depende de** $\theta$ (la constante y los datos sueltos), y el = pasa a ∝
$$\ve{L(\theta\mid\y)}=\cancel{\left(\tfrac2\pi\right)^{n/2}}\,\ve{\theta^{3n/2}}\,\cancel{\prod y_i^2}\;\ve{e^{-\theta\sum y_i^2/2}}$$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto\theta^{3n/2}e^{-\theta\sum y_i^2/2}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos. Solo importa la parte que tiene $\theta$.
+ Partimos de la Gamma completa
$$\ap{f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\theta}}\qquad \theta>0$$
+ Tachamos la constante: **no depende de** $\theta$
$$\ap{f(\theta)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;\ap{\theta^{\alpha-1}e^{-\beta\theta}}$$
+ Queda (al quitar la constante, el = pasa a ∝)
$$\boxed{\ap{f(\theta)\propto \theta^{\alpha-1}e^{-\beta\theta}}}$$
:::

:::paso p Paso 4 (b). Dist. posterior
? $\po{f(\theta\mid\y)}$, que todavía no conocemos: lo que se sabe de $\theta$ después de ver los datos.
+ Partimos del teorema de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{f(\y)}$$
+ Tachamos el denominador: **no depende de** $\theta$
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{\cancel{f(\y)}}$$
$$\po{f(\theta\mid\y)}\propto\ve{L(\theta\mid\y)}\cdot\ap{f(\theta)}$$
+ Reemplazamos con lo que salió de los pasos 2 y 3
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{3n/2}e^{-\theta\sum y_i^2/2}}\cdot\ap{\theta^{\alpha-1}e^{-\beta\theta}}$$
+ Juntamos los términos de la misma base (se suman los exponentes)
$$\po{f(\theta\mid\y)}\propto \theta^{\ve{3n/2}+\ap{\alpha}-1}\,e^{-\ve{\sum y_i^2/2}\,\theta-\ap{\beta}\theta}$$
$$\po{f(\theta\mid\y)}\propto \theta^{(\ap{\alpha}+\ve{3n/2})-1}\,e^{-(\ap{\beta}+\ve{\sum y_i^2/2})\theta}$$
+ Queda: se compara con la forma de la Gamma, $\theta^{a-1}e^{-b\theta}$, y se lee $a$ y $b$
$$\boxed{\po{\theta\mid\y\sim \mathcal G(\alpha_n=\ap{\alpha}+\ve{\tfrac{3n}{2}},\;\beta_n=\ap{\beta}+\ve{\tfrac12\textstyle\sum y_i^2})}}$$
$$\po{f(\theta\mid\y)=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}$$
:::

:::paso r Paso 5 (c). Predictiva: una observación nueva
? cómo se comportará algo **nuevo**, sin que aparezca el parámetro.
+ Partimos de la fórmula (parámetro continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{f(\tilde y\mid \theta)}\;\po{f(\theta\mid\y)}\;d\theta$$
+ Reemplazamos: la fundamental de $\tilde y$ y la posterior
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{\sqrt{\tfrac2\pi}\,\theta^{3/2}\tilde y^2e^{-\theta\tilde y^2/2}}\cdot\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}\,d\theta$$
+ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**
$$\pr{f(\tilde y\mid\y)}=\fu{\sqrt{\tfrac2\pi}\,\tilde y^2}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\fu{\theta^{3/2}e^{-\theta\tilde y^2/2}}\,\po{\theta^{\alpha_n-1}e^{-\beta_n\theta}}\,d\theta$$
+ Juntamos lo que quedó adentro
$$\pr{f(\tilde y\mid\y)}=\fu{\sqrt{\tfrac2\pi}\,\tilde y^2}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\theta^{(\alpha_n+\frac32)-1}\,e^{-(\po{\beta_n}+\fu{\tilde y^2/2})\theta}\,d\theta$$
+ La integral: adentro quedó la forma de una Gamma, $\theta^{a-1}e^{-b\theta}$, con $a=\alpha_n+\tfrac32$ y $b=\beta_n+\tilde y^2/2$, y se sabe que
$$\int_0^\infty \theta^{a-1}e^{-b\theta}\,d\theta=\frac{\Gamma(a)}{b^a}$$
$$\pr{f(\tilde y\mid\y)}=\sqrt{\tfrac2\pi}\,\tilde y^2\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+\frac32)}{(\beta_n+\tilde y^2/2)^{\alpha_n+3/2}}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\sqrt{\tfrac2\pi}\,\tilde y^2\frac{\Gamma(\alpha_n+\frac32)}{\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}}{(\beta_n+\tilde y^2/2)^{\alpha_n+3/2}}}},\quad\tilde y>0$$
:::

:::paso r Paso 6 (d). Cambio de variable
? la distribución de $\tilde w$, una transformación de $\tilde y$. No está en las diapositivas: se deduce.
+ Partimos de la fórmula del cambio de variable
$$f(\tilde w\mid\y)=\pr{f_{\tilde y}\big(\tilde y(\tilde w)\mid\y\big)}\left|\frac{d\tilde y}{d\tilde w}\right|$$
+ Reemplazamos: primero se despeja $\tilde y$ y se deriva
$$\tilde y=\sqrt{3\beta_n\tilde w/\alpha_n},\qquad \frac{d\tilde y}{d\tilde w}=\frac{3\beta_n}{2\alpha_n\tilde y}$$
$$\beta_n+\frac{\tilde y^2}{2}=\beta_n+\frac{3\beta_n\tilde w}{2\alpha_n}=\beta_n\left(1+\frac{3\tilde w}{2\alpha_n}\right)$$
$$f(\tilde w\mid\y)=\sqrt{\tfrac2\pi}\,\frac{\Gamma(\alpha_n+\frac32)}{\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}}{\beta_n^{\alpha_n+3/2}\left(1+\frac{3\tilde w}{2\alpha_n}\right)^{\alpha_n+3/2}}\cdot\tilde y^2\,\frac{3\beta_n}{2\alpha_n\tilde y}$$
+ Tachamos lo que está arriba y abajo
$$f(\tilde w\mid\y)=\sqrt{\tfrac2\pi}\,\frac{\Gamma(\alpha_n+\frac32)}{\Gamma(\alpha_n)}\cdot\frac{\cancel{\beta_n^{\alpha_n}}}{\cancel{\beta_n^{\alpha_n}}\,\beta_n^{3/2}\left(1+\frac{3\tilde w}{2\alpha_n}\right)^{\alpha_n+3/2}}\cdot\tilde y^{\cancel2}\,\frac{3\beta_n}{2\alpha_n\cancel{\tilde y}}$$
+ Reemplazamos la $\tilde y$ que quedó y simplificamos lo que está fuera del paréntesis
$$\begin{gathered}\sqrt{\tfrac2\pi}\,\frac{1}{\beta_n^{3/2}}\,\underbrace{\left(\frac{3\beta_n\tilde w}{\alpha_n}\right)^{1/2}}_{\tilde y}\,\frac{3\beta_n}{2\alpha_n}\\=\sqrt{\tfrac2\pi}\cdot\frac12\left(\frac{3}{\alpha_n}\right)^{3/2}\frac{\cancel{\beta_n^{3/2}}}{\cancel{\beta_n^{3/2}}}\,\tilde w^{1/2}\end{gathered}$$
+ Juntamos, con $\sqrt{\frac2\pi}\cdot\frac12=\frac1{\sqrt{2\pi}}$
$$f(\tilde w\mid\y)=\frac{1}{\sqrt{2\pi}}\,\frac{\Gamma(\alpha_n+\frac32)}{\Gamma(\alpha_n)}\left(\frac{3}{\alpha_n}\right)^{3/2}\tilde w^{1/2}\left(1+\frac{3\tilde w}{2\alpha_n}\right)^{-(\alpha_n+3/2)}$$
+ Usamos la ayuda, $\Gamma(\frac32)=\frac{\sqrt\pi}{2}$, para reescribir la constante
$$\frac{1}{\sqrt{2\pi}}\left(\frac{3}{\alpha_n}\right)^{3/2}=\frac{2^{3/2}}{\sqrt{2\pi}}\left(\frac{3}{2\alpha_n}\right)^{3/2}=\frac{2}{\sqrt\pi}\left(\frac{3}{2\alpha_n}\right)^{3/2}=\frac{1}{\Gamma(\frac32)}\left(\frac{3}{2\alpha_n}\right)^{3/2}$$
$$\begin{gathered}f(\tilde w\mid\y)=\frac{\Gamma(\alpha_n+\frac32)}{\Gamma(\frac32)\Gamma(\alpha_n)}\left(\frac{3}{2\alpha_n}\right)^{3/2}\\\times\tilde w^{1/2}\left(1+\frac{3\tilde w}{2\alpha_n}\right)^{-(\alpha_n+3/2)}\end{gathered}$$
+ Queda: es la densidad de Fisher deducida en la pregunta 9, con $\nu_1=3$ y $\nu_2=2\alpha_n$, para $\tilde w>0$
$$\boxed{\tilde w\mid\y\sim F(3,\,2\alpha_n)}\qquad\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
from scipy.special import gamma
y = np.array([1.2, 0.7, 2.1, 1.6]); n = len(y)   # datos inventados
a, b = 3, 4
fund = lambda y, t: np.sqrt(2 / np.pi) * t**1.5 * y**2 * np.exp(-t * y**2 / 2)
priori = stats.gamma(a, scale=1/b)   # scale = 1/tasa
an, bn = a + 3 * n / 2, b + (y**2).sum() / 2
post = stats.gamma(an, scale=1/bn)
# b. posterior en 2: verosimilitud x priori entre su integral, y la fórmula
nucleo = lambda t: np.prod(fund(y, t)) * priori.pdf(t)
print(round(nucleo(2) / quad(nucleo, 0, np.inf)[0], 5), round(post.pdf(2), 5))
# c. predictiva en 1.5: la integral, y la fórmula
pred = lambda v: np.sqrt(2 / np.pi) * v**2 * gamma(an + 1.5) / gamma(an) * bn**an / (bn + v**2 / 2)**(an + 1.5)
print(round(quad(lambda t: fund(1.5, t) * post.pdf(t), 0, np.inf)[0], 5), round(pred(1.5), 5))
# d. Pr(w <= 1.2), con w = an y^2 / (3 bn): integrando la predictiva, y con la F
print(round(quad(pred, 0, np.sqrt(1.2 * 3 * bn / an))[0], 5), round(stats.f.cdf(1.2, 3, 2 * an), 5))
#> 0.0638 0.0638
#> 0.55296 0.55296
#> 0.66192 0.66192
```

### 11. Pregunta 11: modelo Laplace centrado en cero

> **Enunciado**
>
> Suponga que se toma una muestra aleatoria de tamaño $n$ desde la distribución:
>
> $$f(y\mid\theta)=\frac1{2\theta}\exp\left\{-\frac{|y|}\theta\right\},\quad y\in\mathbb R$$
>
> y que la distribución a priori de $\theta$ es gamma inversa$(\alpha,\beta)$.
>
> **a.** Hallar la función de verosimilitud.
>
> **b.** Obtener la distribución posterior.
>
> **c.** Hallar la distribución predictiva posterior para $\tilde y=\tilde y_i$.
>
> **d.** Sea $\tilde w=|\tilde y|+\beta_n$. Probar que $\tilde w\mid\underline{y}$ tiene distribución de Pareto$(\alpha_n,\beta_n)$.

:::dist
Fundamental @ La @ y\mid\theta @ 0 @ \theta
A priori @ GI @ \theta @ \alpha @ \beta
Posterior @ GI @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
= Posterior (diapositiva 8) @ \po{f(\theta\mid\underline{y})}\propto\ve{L(\theta\mid\underline{y})}\,\ap{f(\theta)}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid\underline{y})}=\int\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\underline{y})}\,d\theta
~ El profesor no dio código para este capítulo: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - Solo aparece el valor absoluto de cada dato.
> - La predictiva se parece a la de la pregunta 8, con un factor ½.
> - En el apartado d, dos valores de ỹ dan el mismo w̃.
> - La densidad Pareto$(a,b)$ no está en las diapositivas ni en Gelman: la da el enunciado de la pregunta 17, $ab^a/x^{a+1}$ para $x>b$.

**Solución**

**Variable:** $y$: desviación alrededor de cero. $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y\in\mathbb R$. **Parámetro:** $\theta>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac{1}{2\theta}e^{-|y|/\theta}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2 (a). Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\theta\mid\y)}=\fu{\frac{1}{2\theta}e^{-|y_1|/\theta}}\cdot\fu{\frac{1}{2\theta}e^{-|y_2|/\theta}}\cdots\fu{\frac{1}{2\theta}e^{-|y_n|/\theta}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=2^{-n}\,\theta^{-n}e^{-\sum|y_i|/\theta}$$
+ Tachamos lo que **no depende de** $\theta$ (la constante $2^{-n}$), y el = pasa a ∝
$$\ve{L(\theta\mid\y)}=\cancel{2^{-n}}\,\ve{\theta^{-n}e^{-\sum|y_i|/\theta}}$$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto\theta^{-n}e^{-\sum|y_i|/\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos. Solo importa la parte que tiene $\theta$.
+ Partimos de la gamma inversa completa
$$\ap{f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\theta^{-(\alpha+1)}e^{-\beta/\theta}}\qquad \theta>0$$
+ Tachamos la constante: **no depende de** $\theta$
$$\ap{f(\theta)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;\ap{\theta^{-(\alpha+1)}e^{-\beta/\theta}}$$
+ Queda (al quitar la constante, el = pasa a ∝)
$$\boxed{\ap{f(\theta)\propto \theta^{-(\alpha+1)}e^{-\beta/\theta}}}$$
:::

:::paso p Paso 4 (b). Dist. posterior
? $\po{f(\theta\mid\y)}$, que todavía no conocemos: lo que se sabe de $\theta$ después de ver los datos.
+ Partimos del teorema de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{f(\y)}$$
+ Tachamos el denominador: **no depende de** $\theta$
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{\cancel{f(\y)}}$$
$$\po{f(\theta\mid\y)}\propto\ve{L(\theta\mid\y)}\cdot\ap{f(\theta)}$$
+ Reemplazamos con lo que salió de los pasos 2 y 3
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{-n}e^{-\sum|y_i|/\theta}}\cdot\ap{\theta^{-(\alpha+1)}e^{-\beta/\theta}}$$
+ Juntamos los términos de la misma base (se suman los exponentes)
$$\po{f(\theta\mid\y)}\propto \theta^{-\ve{n}-(\ap{\alpha}+1)}\,e^{-\ve{\sum|y_i|}/\theta-\ap{\beta}/\theta}$$
$$\po{f(\theta\mid\y)}\propto \theta^{-(\ap{\alpha}+\ve{n}+1)}\exp\left\{-\frac{\ap{\beta}+\ve{\sum|y_i|}}{\theta}\right\}$$
+ Queda: se compara con la forma de la gamma inversa, $\theta^{-(a+1)}e^{-b/\theta}$, y se lee $a$ y $b$
$$\boxed{\po{\theta\mid\y\sim \mathcal{GI}(\alpha_n=\ap{\alpha}+\ve{n},\;\beta_n=\ap{\beta}+\ve{\textstyle\sum|y_i|})}}$$
$$\po{f(\theta\mid\y)=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}$$
:::

:::paso r Paso 5 (c). Predictiva: una observación nueva
? cómo se comportará algo **nuevo**, sin que aparezca el parámetro.
+ Partimos de la fórmula (parámetro continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{f(\tilde y\mid \theta)}\;\po{f(\theta\mid\y)}\;d\theta$$
+ Reemplazamos: la fundamental de $\tilde y$ y la posterior
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{\frac{1}{2\theta}e^{-|\tilde y|/\theta}}\cdot\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}\,d\theta$$
+ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**
$$\pr{f(\tilde y\mid\y)}=\fu{\tfrac12}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\fu{\theta^{-1}e^{-|\tilde y|/\theta}}\,\po{\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}\,d\theta$$
+ Juntamos lo que quedó adentro
$$\pr{f(\tilde y\mid\y)}=\fu{\tfrac12}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\theta^{-(\alpha_n+2)}\,e^{-(\fu{|\tilde y|}+\po{\beta_n})/\theta}\,d\theta$$
+ La integral: adentro quedó la forma de una gamma inversa, $\theta^{-(a+1)}e^{-b/\theta}$, con $a=\alpha_n+1$ y $b=|\tilde y|+\beta_n$, y se sabe que
$$\int_0^\infty \theta^{-(a+1)}e^{-b/\theta}\,d\theta=\frac{\Gamma(a)}{b^a}$$
$$\pr{f(\tilde y\mid\y)}=\frac12\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+1)}{(|\tilde y|+\beta_n)^{\alpha_n+1}}$$
+ Reemplazamos $\Gamma(\alpha_n+1)=\alpha_n\,\Gamma(\alpha_n)$
$$\pr{f(\tilde y\mid\y)}=\frac{\beta_n^{\alpha_n}}{2\Gamma(\alpha_n)}\cdot\frac{\alpha_n\Gamma(\alpha_n)}{(|\tilde y|+\beta_n)^{\alpha_n+1}}$$
+ Tachamos lo que está **arriba y abajo** (se simplifica, el = se mantiene)
$$\pr{f(\tilde y\mid\y)}=\frac{\beta_n^{\alpha_n}}{2\cancel{\Gamma(\alpha_n)}}\cdot\frac{\alpha_n\cancel{\Gamma(\alpha_n)}}{(|\tilde y|+\beta_n)^{\alpha_n+1}}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\frac{\alpha_n\beta_n^{\alpha_n}}{2(|\tilde y|+\beta_n)^{\alpha_n+1}}}},\quad\tilde y\in\mathbb R$$
:::

:::paso r Paso 6 (d). Cambio de variable
? la distribución de $\tilde w=|\tilde y|+\beta_n$. No está en las diapositivas: se deduce.
+ Partimos de que **no es uno a uno**: $\tilde y$ y $-\tilde y$ dan el mismo $\tilde w$, así que se suman las dos ramas
$$f(\tilde w\mid\y)=f_{\tilde y}(\tilde w-\beta_n)\cdot|1|+f_{\tilde y}\big(-(\tilde w-\beta_n)\big)\cdot|-1|$$
+ Reemplazamos: las dos ramas valen lo mismo
$$f(\tilde w\mid\y)=2\cdot\pr{\frac{\alpha_n\beta_n^{\alpha_n}}{2\,\tilde w^{\alpha_n+1}}}$$
+ Tachamos el 2 con el 2
$$f(\tilde w\mid\y)=\cancel2\cdot\pr{\frac{\alpha_n\beta_n^{\alpha_n}}{\cancel2\,\tilde w^{\alpha_n+1}}}$$
+ Queda
$$\boxed{\pr{f(\tilde w\mid\y)=\frac{\alpha_n\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}}}},\;\tilde w>\beta_n\;\Rightarrow\;\pr{\tilde w\mid\y\sim\text{Pareto}(\alpha_n,\beta_n)}\;\;\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
y = np.array([1.2, -0.7, -3.1, 2.0]); n = len(y)   # datos inventados
a, b = 3, 4
fund = lambda y, t: np.exp(-abs(y) / t) / (2 * t)
priori = stats.invgamma(a, scale=b)
an, bn = a + n, b + abs(y).sum()
post = stats.invgamma(an, scale=bn)
# b. posterior en 2: verosimilitud x priori entre su integral, y la fórmula
nucleo = lambda t: np.prod(fund(y, t)) * priori.pdf(t)
print(round(nucleo(2) / quad(nucleo, 0, np.inf)[0], 5), round(post.pdf(2), 5))
# c. predictiva en -1.5: la integral, y la fórmula
pred = lambda v: an * bn**an / (2 * (abs(v) + bn)**(an + 1))
print(round(quad(lambda t: fund(-1.5, t) * post.pdf(t), 0, np.inf)[0], 5), round(pred(-1.5), 5))
# d. Pr(w <= 14), con w = |y| + bn: las dos ramas de la predictiva, y con la Pareto
print(round(quad(pred, -(14 - bn), 0)[0] + quad(pred, 0, 14 - bn)[0], 5), round(stats.pareto.cdf(14, an, scale=bn), 5))
#> 0.43207 0.43207
#> 0.11443 0.11443
#> 0.81514 0.81514
```

### 12. Pregunta 12: modelo de Rayleigh

> **Enunciado**
>
> Suponga que se toma una muestra aleatoria de tamaño $n$ desde la distribución:
>
> $$f(y\mid\sigma)=\frac y\sigma\exp\left\{-\frac{y^2}{2\sigma}\right\},\quad y>0$$
>
> y que la distribución a priori de $\sigma$ es gamma inversa$(\alpha,\beta)$.
>
> **a.** Hallar la función de verosimilitud.
>
> **b.** Obtener la distribución posterior.
>
> **c.** Hallar la distribución predictiva posterior para $\tilde y=\tilde y_i$.
>
> **d.** Sea $\tilde w=\frac{\tilde y^2}2+\beta_n$. Probar que $\tilde w\mid\underline{y}$ tiene distribución de Pareto$(\alpha_n,\beta_n)$.
>
> **e.** Sea $\tilde z=\frac{\alpha_n}{2\beta_n}\tilde y^2$. Probar que $\tilde z\mid\underline{y}$ tiene distribución de Fisher$(2,2\alpha_n)$.

:::dist
Fundamental (es la de Rayleigh) @ W @ y\mid\sigma @ 2 @ \sqrt{2\sigma}
A priori @ GI @ \sigma @ \alpha @ \beta
Posterior @ GI @ \sigma\mid\underline{y} @ \alpha_n @ \beta_n
= Posterior (diapositiva 8) @ \po{f(\sigma\mid\underline{y})}\propto\ve{L(\sigma\mid\underline{y})}\,\ap{f(\sigma)}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid\underline{y})}=\int\fu{f(\tilde y\mid\sigma)}\,\po{f(\sigma\mid\underline{y})}\,d\sigma
~ El profesor no dio código para este capítulo: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - La y suelta de la fundamental no depende de σ.
> - Compara con la gamma inversa para leer αₙ y βₙ.
> - En el cambio de variable, la ỹ del numerador se cancela.
> - La densidad Pareto$(a,b)$ no está en las diapositivas ni en Gelman: la da el enunciado de la pregunta 17, $ab^a/x^{a+1}$ para $x>b$.
> - La densidad de Fisher no está en las diapositivas ni en Gelman (se deduce en la pregunta 9). Al final hay que reconocer la forma $x^{\nu_1/2-1}\left(1+\frac{\nu_1}{\nu_2}x\right)^{-(\nu_1+\nu_2)/2}$.

**Solución**

**Variable:** $y$: magnitud positiva. $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y>0$. **Parámetro:** $\sigma>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\sigma)=\frac y\sigma e^{-y^2/(2\sigma)}},\qquad y>0$$
:::

:::paso v Paso 2 (a). Verosimilitud
? la información de **toda** la muestra sobre $\sigma$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\sigma\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \sigma)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\sigma\mid\y)}=\fu{\frac{y_1}{\sigma}e^{-y_1^2/(2\sigma)}}\cdot\fu{\frac{y_2}{\sigma}e^{-y_2^2/(2\sigma)}}\cdots\fu{\frac{y_n}{\sigma}e^{-y_n^2/(2\sigma)}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\sigma\mid\y)}=\prod y_i\;\sigma^{-n}\,e^{-\sum y_i^2/(2\sigma)}$$
+ Tachamos lo que **no depende de** $\sigma$ (los datos sueltos), y el = pasa a ∝
$$\ve{L(\sigma\mid\y)}=\cancel{\prod y_i}\;\ve{\sigma^{-n}e^{-\sum y_i^2/(2\sigma)}}$$
+ Queda
$$\boxed{\ve{L(\sigma\mid\y)\propto\sigma^{-n}e^{-\sum y_i^2/(2\sigma)}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\sigma$ antes de ver los datos. Solo importa la parte que tiene $\sigma$.
+ Partimos de la gamma inversa completa
$$\ap{f(\sigma)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\sigma^{-(\alpha+1)}e^{-\beta/\sigma}}\qquad \sigma>0$$
+ Tachamos la constante: **no depende de** $\sigma$
$$\ap{f(\sigma)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;\ap{\sigma^{-(\alpha+1)}e^{-\beta/\sigma}}$$
+ Queda (al quitar la constante, el = pasa a ∝)
$$\boxed{\ap{f(\sigma)\propto \sigma^{-(\alpha+1)}e^{-\beta/\sigma}}}$$
:::

:::paso p Paso 4 (b). Dist. posterior
? $\po{f(\sigma\mid\y)}$, que todavía no conocemos: lo que se sabe de $\sigma$ después de ver los datos.
+ Partimos del teorema de Bayes
$$\po{f(\sigma\mid\y)}=\frac{\ve{L(\sigma\mid\y)}\;\ap{f(\sigma)}}{f(\y)}$$
+ Tachamos el denominador: **no depende de** $\sigma$
$$\po{f(\sigma\mid\y)}=\frac{\ve{L(\sigma\mid\y)}\;\ap{f(\sigma)}}{\cancel{f(\y)}}$$
$$\po{f(\sigma\mid\y)}\propto\ve{L(\sigma\mid\y)}\cdot\ap{f(\sigma)}$$
+ Reemplazamos con lo que salió de los pasos 2 y 3
$$\po{f(\sigma\mid\y)}\propto\ve{\sigma^{-n}e^{-\sum y_i^2/(2\sigma)}}\cdot\ap{\sigma^{-(\alpha+1)}e^{-\beta/\sigma}}$$
+ Juntamos los términos de la misma base (se suman los exponentes)
$$\po{f(\sigma\mid\y)}\propto \sigma^{-\ve{n}-(\ap{\alpha}+1)}\,e^{-\ve{\frac12\sum y_i^2}/\sigma-\ap{\beta}/\sigma}$$
$$\po{f(\sigma\mid\y)}\propto \sigma^{-(\ap{\alpha}+\ve{n}+1)}\exp\left\{-\frac{\ap{\beta}+\ve{\sum y_i^2/2}}{\sigma}\right\}$$
+ Queda: se compara con la forma de la gamma inversa, $\sigma^{-(a+1)}e^{-b/\sigma}$, y se lee $a$ y $b$
$$\boxed{\po{\sigma\mid\y\sim \mathcal{GI}(\alpha_n=\ap{\alpha}+\ve{n},\;\beta_n=\ap{\beta}+\ve{\tfrac12\textstyle\sum y_i^2})}}$$
$$\po{f(\sigma\mid\y)=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\sigma^{-(\alpha_n+1)}e^{-\beta_n/\sigma}}$$
:::

:::paso r Paso 5 (c). Predictiva: una observación nueva
? cómo se comportará algo **nuevo**, sin que aparezca el parámetro.
+ Partimos de la fórmula (parámetro continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{f(\tilde y\mid \sigma)}\;\po{f(\sigma\mid\y)}\;d\sigma$$
+ Reemplazamos: la fundamental de $\tilde y$ y la posterior
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{\frac{\tilde y}{\sigma}e^{-\tilde y^2/(2\sigma)}}\cdot\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\sigma^{-(\alpha_n+1)}e^{-\beta_n/\sigma}}\,d\sigma$$
+ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**
$$\pr{f(\tilde y\mid\y)}=\fu{\tilde y}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\fu{\sigma^{-1}e^{-\tilde y^2/(2\sigma)}}\,\po{\sigma^{-(\alpha_n+1)}e^{-\beta_n/\sigma}}\,d\sigma$$
+ Juntamos lo que quedó adentro
$$\pr{f(\tilde y\mid\y)}=\fu{\tilde y}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\sigma^{-(\alpha_n+2)}\,e^{-(\fu{\tilde y^2/2}+\po{\beta_n})/\sigma}\,d\sigma$$
+ La integral: adentro quedó la forma de una gamma inversa, $\sigma^{-(a+1)}e^{-b/\sigma}$, con $a=\alpha_n+1$ y $b=\tilde y^2/2+\beta_n$, y se sabe que
$$\int_0^\infty \sigma^{-(a+1)}e^{-b/\sigma}\,d\sigma=\frac{\Gamma(a)}{b^a}$$
$$\pr{f(\tilde y\mid\y)}=\tilde y\,\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+1)}{(\tilde y^2/2+\beta_n)^{\alpha_n+1}}$$
+ Reemplazamos $\Gamma(\alpha_n+1)=\alpha_n\,\Gamma(\alpha_n)$
$$\pr{f(\tilde y\mid\y)}=\tilde y\,\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\alpha_n\Gamma(\alpha_n)}{(\tilde y^2/2+\beta_n)^{\alpha_n+1}}$$
+ Tachamos lo que está **arriba y abajo** (se simplifica, el = se mantiene)
$$\pr{f(\tilde y\mid\y)}=\tilde y\,\frac{\beta_n^{\alpha_n}}{\cancel{\Gamma(\alpha_n)}}\cdot\frac{\alpha_n\cancel{\Gamma(\alpha_n)}}{(\tilde y^2/2+\beta_n)^{\alpha_n+1}}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\frac{\alpha_n\beta_n^{\alpha_n}\tilde y}{(\tilde y^2/2+\beta_n)^{\alpha_n+1}}}},\quad\tilde y>0$$
:::

:::paso r Paso 6 (d). Cambio de variable
? la distribución de $\tilde w$, una transformación de $\tilde y$. No está en las diapositivas: se deduce.
+ Partimos de la fórmula del cambio de variable
$$f(\tilde w\mid\y)=\pr{f_{\tilde y}\big(\tilde y(\tilde w)\mid\y\big)}\left|\frac{d\tilde y}{d\tilde w}\right|$$
+ Reemplazamos: primero se despeja $\tilde y$ y se deriva
$$\tilde y=\sqrt{2(\tilde w-\beta_n)},\qquad \frac{d\tilde y}{d\tilde w}=\frac1{\sqrt{2(\tilde w-\beta_n)}}=\frac1{\tilde y}$$
+ En la predictiva el paréntesis $\tilde y^2/2+\beta_n$ es justo $\tilde w$
$$f(\tilde w\mid\y)=\pr{\frac{\alpha_n\beta_n^{\alpha_n}\,\tilde y}{\tilde w^{\alpha_n+1}}}\cdot\frac{1}{\tilde y}$$
+ Tachamos $\tilde y$ con $\tilde y$
$$f(\tilde w\mid\y)=\pr{\frac{\alpha_n\beta_n^{\alpha_n}\,\cancel{\tilde y}}{\tilde w^{\alpha_n+1}}}\cdot\frac{1}{\cancel{\tilde y}}$$
+ Queda
$$\boxed{\pr{f(\tilde w\mid\y)=\frac{\alpha_n\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}}}},\;\tilde w>\beta_n\;\Rightarrow\;\pr{\tilde w\mid\y\sim\text{Pareto}(\alpha_n,\beta_n)}\;\;\blacksquare$$
:::

:::paso r Paso 7 (e). Segundo cambio de variable
? la distribución de $\tilde z$, una transformación de $\tilde y$. No está en las diapositivas: se deduce.
+ Partimos de la fórmula del cambio de variable
$$f(\tilde z\mid\y)=\pr{f_{\tilde y}\big(\tilde y(\tilde z)\mid\y\big)}\left|\frac{d\tilde y}{d\tilde z}\right|$$
+ Reemplazamos: primero se despeja $\tilde y$ y se deriva
$$\frac{\tilde y^2}{2}=\frac{\beta_n\tilde z}{\alpha_n},\qquad \frac{d\tilde y}{d\tilde z}=\frac{\beta_n}{\alpha_n\tilde y}$$
$$\frac{\tilde y^2}{2}+\beta_n=\beta_n\left(1+\frac{\tilde z}{\alpha_n}\right)$$
$$f(\tilde z\mid\y)=\frac{\alpha_n\beta_n^{\alpha_n}\,\tilde y}{\beta_n^{\alpha_n+1}(1+\tilde z/\alpha_n)^{\alpha_n+1}}\cdot\frac{\beta_n}{\alpha_n\tilde y}$$
+ Tachamos todo lo que está arriba y abajo
$$f(\tilde z\mid\y)=\frac{\cancel{\alpha_n}\,\cancel{\beta_n^{\alpha_n}}\,\cancel{\tilde y}}{\cancel{\beta_n^{\alpha_n+1}}(1+\tilde z/\alpha_n)^{\alpha_n+1}}\cdot\frac{\cancel{\beta_n}}{\cancel{\alpha_n}\,\cancel{\tilde y}}$$
+ Juntamos
$$f(\tilde z\mid\y)=\left(1+\frac{2}{2\alpha_n}\tilde z\right)^{-(\alpha_n+1)}$$
+ Comparamos con la Fisher de la pregunta 9, con $\nu_1=2$ y $\nu_2=2\alpha_n$: su constante vale 1 y la potencia de $\tilde z$ es cero
$$\frac{\Gamma(\alpha_n+1)}{\Gamma(1)\,\Gamma(\alpha_n)}\left(\frac{2}{2\alpha_n}\right)^{1}=\alpha_n\cdot\frac1{\alpha_n}=1,\qquad\tilde z^{\,2/2-1}=1$$
+ Queda: es la misma densidad, para $\tilde z>0$
$$\boxed{\tilde z\mid\y\sim F(2,\,2\alpha_n)}\qquad\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
y = np.array([1.2, 0.7, 3.1, 2.0]); n = len(y)   # datos inventados
a, b = 3, 4
fund = lambda y, t: y / t * np.exp(-y**2 / (2 * t))   # t es sigma
priori = stats.invgamma(a, scale=b)
an, bn = a + n, b + (y**2).sum() / 2
post = stats.invgamma(an, scale=bn)
# b. posterior en 2: verosimilitud x priori entre su integral, y la fórmula
nucleo = lambda t: np.prod(fund(y, t)) * priori.pdf(t)
print(round(nucleo(2) / quad(nucleo, 0, np.inf)[0], 5), round(post.pdf(2), 5))
# c. predictiva en 1.5: la integral, y la fórmula
pred = lambda v: an * bn**an * v / (v**2 / 2 + bn)**(an + 1)
print(round(quad(lambda t: fund(1.5, t) * post.pdf(t), 0, np.inf)[0], 5), round(pred(1.5), 5))
# d. Pr(w <= 14), con w = y^2/2 + bn: integrando la predictiva, y con la Pareto
print(round(quad(pred, 0, np.sqrt(2 * (14 - bn)))[0], 5), round(stats.pareto.cdf(14, an, scale=bn), 5))
# e. Pr(z <= 1.2), con z = an y^2 / (2 bn): integrando la predictiva, y con la F
print(round(quad(pred, 0, np.sqrt(1.2 * 2 * bn / an))[0], 5), round(stats.f.cdf(1.2, 2, 2 * an), 5))
#> 0.47211 0.47211
#> 0.42979 0.42979
#> 0.70315 0.70315
#> 0.66964 0.66964
```

### 13. Pregunta 13: modelo de Nakagami

> **Enunciado**
>
> Sea la distribución de Nakagami definida por:
>
> $$f(y\mid\theta)=\frac{2m^m}{\Gamma(m)\theta^m}y^{2m-1}\exp\left\{-\frac{my^2}\theta\right\}$$
>
> para $y>0$, $\theta>0$ y $m>1/2$ es conocido. Suponga que la distribución a priori de $\theta$ es gamma inversa$(\alpha,\beta)$.
>
> **a.** Hallar la función de verosimilitud considerando $n$ observaciones obtenidas al azar desde la distribución fundamental.
>
> **b.** Obtener la distribución posterior.
>
> **c.** Hallar la distribución predictiva posterior para $\tilde y=\tilde y_i$.
>
> **d.** Sea $\tilde w=\frac{\alpha_n}{\beta_n}\tilde y^2$. Probar que $\tilde w\mid\underline{y}$ tiene distribución de Fisher$(2m,2\alpha_n)$.

:::dist
= Fundamental, la del enunciado (Nakagami) @ \begin{gathered}\fu{f(y\mid\theta)=\frac{2m^m}{\Gamma(m)\theta^m}y^{2m-1}\exp\left\{-\frac{my^2}{\theta}\right\}}\\y>0,\;\;m>\tfrac12\end{gathered}
A priori @ GI @ \theta @ \alpha @ \beta
Posterior @ GI @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
= Posterior (diapositiva 8) @ \po{f(\theta\mid\underline{y})}\propto\ve{L(\theta\mid\underline{y})}\,\ap{f(\theta)}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid\underline{y})}=\int\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\underline{y})}\,d\theta
~ El profesor no dio código para este capítulo: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - Es el mismo camino que la pregunta 8; ahora aparece m.
> - Cada observación aporta θ^(−m).
> - Para la F, despeja mỹ² en función de w̃.
> - La densidad de Fisher no está en las diapositivas ni en Gelman (se deduce en la pregunta 9). Al final hay que reconocer la forma $x^{\nu_1/2-1}\left(1+\frac{\nu_1}{\nu_2}x\right)^{-(\nu_1+\nu_2)/2}$.

**Solución**

**Variable:** $y$: amplitud de una señal. $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y>0$. **Parámetro:** $\theta>0$, con $m>\tfrac12$ conocido

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac{2m^m}{\Gamma(m)\theta^m}y^{2m-1}e^{-my^2/\theta}},\qquad y>0$$
:::

:::paso v Paso 2 (a). Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\theta\mid\y)}=\fu{\frac{2m^m}{\Gamma(m)\theta^m}y_1^{2m-1}e^{-my_1^2/\theta}}\cdot\fu{\frac{2m^m}{\Gamma(m)\theta^m}y_2^{2m-1}e^{-my_2^2/\theta}}\cdots\fu{\frac{2m^m}{\Gamma(m)\theta^m}y_n^{2m-1}e^{-my_n^2/\theta}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\left(\frac{2m^m}{\Gamma(m)}\right)^{n}\prod y_i^{2m-1}\;\theta^{-nm}e^{-m\sum y_i^2/\theta}$$
+ Tachamos lo que **no depende de** $\theta$ (las constantes y los datos sueltos), y el = pasa a ∝
$$\ve{L(\theta\mid\y)}=\cancel{\left(\tfrac{2m^m}{\Gamma(m)}\right)^{n}\prod y_i^{2m-1}}\;\ve{\theta^{-nm}e^{-m\sum y_i^2/\theta}}$$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto\theta^{-nm}e^{-m\sum y_i^2/\theta}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos. Solo importa la parte que tiene $\theta$.
+ Partimos de la gamma inversa completa
$$\ap{f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\theta^{-(\alpha+1)}e^{-\beta/\theta}}\qquad \theta>0$$
+ Tachamos la constante: **no depende de** $\theta$
$$\ap{f(\theta)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;\ap{\theta^{-(\alpha+1)}e^{-\beta/\theta}}$$
+ Queda (al quitar la constante, el = pasa a ∝)
$$\boxed{\ap{f(\theta)\propto \theta^{-(\alpha+1)}e^{-\beta/\theta}}}$$
:::

:::paso p Paso 4 (b). Dist. posterior
? $\po{f(\theta\mid\y)}$, que todavía no conocemos: lo que se sabe de $\theta$ después de ver los datos.
+ Partimos del teorema de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{f(\y)}$$
+ Tachamos el denominador: **no depende de** $\theta$
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{\cancel{f(\y)}}$$
$$\po{f(\theta\mid\y)}\propto\ve{L(\theta\mid\y)}\cdot\ap{f(\theta)}$$
+ Reemplazamos con lo que salió de los pasos 2 y 3
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{-nm}e^{-m\sum y_i^2/\theta}}\cdot\ap{\theta^{-(\alpha+1)}e^{-\beta/\theta}}$$
+ Juntamos los términos de la misma base (se suman los exponentes)
$$\po{f(\theta\mid\y)}\propto \theta^{-\ve{nm}-(\ap{\alpha}+1)}\,e^{-\ve{m\sum y_i^2}/\theta-\ap{\beta}/\theta}$$
$$\po{f(\theta\mid\y)}\propto \theta^{-(\ap{\alpha}+\ve{nm}+1)}\exp\left\{-\frac{\ap{\beta}+\ve{m\sum y_i^2}}{\theta}\right\}$$
+ Queda: se compara con la forma de la gamma inversa, $\theta^{-(a+1)}e^{-b/\theta}$, y se lee $a$ y $b$
$$\boxed{\po{\theta\mid\y\sim \mathcal{GI}(\alpha_n=\ap{\alpha}+\ve{nm},\;\beta_n=\ap{\beta}+\ve{m\textstyle\sum y_i^2})}}$$
$$\po{f(\theta\mid\y)=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}$$
:::

:::paso r Paso 5 (c). Predictiva: una observación nueva
? cómo se comportará algo **nuevo**, sin que aparezca el parámetro.
+ Partimos de la fórmula (parámetro continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{f(\tilde y\mid \theta)}\;\po{f(\theta\mid\y)}\;d\theta$$
+ Reemplazamos: la fundamental de $\tilde y$ y la posterior
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{\frac{2m^m}{\Gamma(m)\theta^m}\tilde y^{2m-1}e^{-m\tilde y^2/\theta}}\cdot\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}\,d\theta$$
+ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**
$$\pr{f(\tilde y\mid\y)}=\fu{\frac{2m^m\tilde y^{2m-1}}{\Gamma(m)}}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\fu{\theta^{-m}e^{-m\tilde y^2/\theta}}\,\po{\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}\,d\theta$$
+ Juntamos lo que quedó adentro
$$\pr{f(\tilde y\mid\y)}=\fu{\frac{2m^m\tilde y^{2m-1}}{\Gamma(m)}}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\theta^{-(\alpha_n+m+1)}\,e^{-(\fu{m\tilde y^2}+\po{\beta_n})/\theta}\,d\theta$$
+ La integral: adentro quedó la forma de una gamma inversa, $\theta^{-(a+1)}e^{-b/\theta}$, con $a=\alpha_n+m$ y $b=m\tilde y^2+\beta_n$, y se sabe que
$$\int_0^\infty \theta^{-(a+1)}e^{-b/\theta}\,d\theta=\frac{\Gamma(a)}{b^a}$$
$$\pr{f(\tilde y\mid\y)}=\frac{2m^m\tilde y^{2m-1}}{\Gamma(m)}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+m)}{(m\tilde y^2+\beta_n)^{\alpha_n+m}}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\frac{2m^m\Gamma(\alpha_n+m)}{\Gamma(m)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\tilde y^{2m-1}}{(m\tilde y^2+\beta_n)^{\alpha_n+m}}}},\quad\tilde y>0$$
:::

:::paso r Paso 6 (d). Cambio de variable
? la distribución de $\tilde w$, una transformación de $\tilde y$. No está en las diapositivas: se deduce.
+ Partimos de la fórmula del cambio de variable
$$f(\tilde w\mid\y)=\pr{f_{\tilde y}\big(\tilde y(\tilde w)\mid\y\big)}\left|\frac{d\tilde y}{d\tilde w}\right|$$
+ Reemplazamos: primero se despeja $\tilde y$ y se deriva
$$m\tilde y^2=\frac{m\beta_n\tilde w}{\alpha_n},\qquad \frac{d\tilde y}{d\tilde w}=\frac{\beta_n}{2\alpha_n\tilde y}$$
$$m\tilde y^2+\beta_n=\beta_n\left(1+\frac{m\tilde w}{\alpha_n}\right)$$
$$f(\tilde w\mid\y)=\frac{2m^m\Gamma(\alpha_n+m)}{\Gamma(m)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\,\tilde y^{2m-1}}{\beta_n^{\alpha_n+m}\left(1+\frac{m\tilde w}{\alpha_n}\right)^{\alpha_n+m}}\cdot\frac{\beta_n}{2\alpha_n\tilde y}=\frac{2m^m\Gamma(\alpha_n+m)}{\Gamma(m)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\,\tilde y^{2m-2}}{\beta_n^{\alpha_n+m}\left(1+\frac{m\tilde w}{\alpha_n}\right)^{\alpha_n+m}}\cdot\frac{\beta_n}{2\alpha_n}$$
+ Tachamos lo que está arriba y abajo
$$f(\tilde w\mid\y)=\frac{\cancel2 m^m\Gamma(\alpha_n+m)}{\Gamma(m)\Gamma(\alpha_n)}\cdot\frac{\cancel{\beta_n^{\alpha_n}}\,\tilde y^{2m-2}}{\cancel{\beta_n^{\alpha_n}}\,\beta_n^{m}\left(1+\frac{m\tilde w}{\alpha_n}\right)^{\alpha_n+m}}\cdot\frac{\beta_n}{\cancel2\alpha_n}$$
+ Reemplazamos $\tilde y^{2m-2}=(\tilde y^2)^{m-1}=\left(\frac{\beta_n\tilde w}{\alpha_n}\right)^{m-1}$ y tachamos las potencias de $\beta_n$ que quedan
$$m^m\,\frac{1}{\cancel{\beta_n^m}}\cdot\frac{\cancel{\beta_n^{m-1}}\,\tilde w^{m-1}}{\alpha_n^{m-1}}\cdot\frac{\cancel{\beta_n}}{\alpha_n}=\left(\frac{m}{\alpha_n}\right)^m\tilde w^{m-1}$$
+ Juntamos y multiplicamos arriba y abajo por 2
$$\begin{gathered}f(\tilde w\mid\y)=\frac{\Gamma(\alpha_n+m)}{\Gamma(m)\Gamma(\alpha_n)}\left(\frac{2m}{2\alpha_n}\right)^m\\\times\tilde w^{m-1}\left(1+\frac{2m}{2\alpha_n}\tilde w\right)^{-(\alpha_n+m)}\end{gathered}$$
+ Queda: es la densidad de Fisher deducida en la pregunta 9, con $\nu_1=2m$ y $\nu_2=2\alpha_n$, para $\tilde w>0$
$$\boxed{\tilde w\mid\y\sim F(2m,\,2\alpha_n)}\qquad\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
from scipy.special import gamma
y = np.array([1.2, 0.7, 2.1, 1.6]); n = len(y)   # datos inventados
a, b = 3, 4; m = 1.5
fund = lambda y, t: 2 * m**m / (gamma(m) * t**m) * y**(2*m - 1) * np.exp(-m * y**2 / t)
priori = stats.invgamma(a, scale=b)
an, bn = a + n * m, b + m * (y**2).sum()
post = stats.invgamma(an, scale=bn)
# b. posterior en 2: verosimilitud x priori entre su integral, y la fórmula
nucleo = lambda t: np.prod(fund(y, t)) * priori.pdf(t)
print(round(nucleo(2) / quad(nucleo, 0, np.inf)[0], 5), round(post.pdf(2), 5))
# c. predictiva en 1.5: la integral, y la fórmula
pred = lambda v: 2 * m**m * gamma(an + m) / (gamma(m) * gamma(an)) * bn**an * v**(2*m - 1) / (m * v**2 + bn)**(an + m)
print(round(quad(lambda t: fund(1.5, t) * post.pdf(t), 0, np.inf)[0], 5), round(pred(1.5), 5))
# d. Pr(w <= 1.2), con w = an y^2 / bn: integrando la predictiva, y con la F
print(round(quad(pred, 0, np.sqrt(1.2 * bn / an))[0], 5), round(stats.f.cdf(1.2, 2 * m, 2 * an), 5))
#> 0.58935 0.58935
#> 0.56121 0.56121
#> 0.66192 0.66192
```

### 14. Pregunta 14: Poisson con exposición

> **Enunciado**
>
> Sean $y_1,y_2,\dots,y_n$ observaciones independientes tales que $y_i\mid\theta\sim\mathcal P(t_i\theta)$, donde los $t_i$ son valores positivos y conocidos de una variable explicativa $t$ y $\theta$ es el parámetro desconocido de interés. En epidemiología, el parámetro $\theta$ es llamado tasa y $t_i$ es llamado la exposición de la $i$-ésima unidad. Hallar la distribución posterior para $\theta$, considerando que su distribución a priori es $\mathcal G(\alpha,\beta)$.

:::dist
Fundamental @ P @ y_i\mid\theta @ t_i\theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
= Posterior (diapositiva 8) @ \po{f(\theta\mid\underline{y})}\propto\ve{L(\theta\mid\underline{y})}\,\ap{f(\theta)}
~ El profesor no dio código para este capítulo: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - Cada unidad tiene su propia media: tᵢθ.
> - Lo que no tiene θ, incluidos los tᵢ sueltos, se descarta.

**Solución**

**Variable:** $y_i$: número de eventos en la unidad $i$, con exposición $t_i$. $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y_i\in\{0,1,2,\dots\}$. **Parámetro:** $\theta>0$, tasa

:::paso f Paso 1. Dist. fundamental
? cómo se genera cada unidad: Poisson con media propia $t_i\theta$.
+ Partimos de
$$\fu{f(y_i\mid\theta)=\frac{(t_i\theta)^{y_i}e^{-t_i\theta}}{y_i!}},\qquad y_i=0,1,2,\dots$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\theta\mid\y)}=\fu{\frac{(t_1\theta)^{y_1}e^{-t_1\theta}}{y_1!}}\cdot\fu{\frac{(t_2\theta)^{y_2}e^{-t_2\theta}}{y_2!}}\cdots\fu{\frac{(t_n\theta)^{y_n}e^{-t_n\theta}}{y_n!}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\frac{\prod t_i^{y_i}\;\theta^{\sum y_i}\,e^{-\theta\sum t_i}}{\prod y_i!}$$
+ Tachamos lo que **no depende de** $\theta$ (los $t_i$ sueltos y los factoriales), y el = pasa a ∝
$$\ve{L(\theta\mid\y)}=\frac{\cancel{\prod t_i^{y_i}}\;\ve{\theta^{\sum y_i}\,e^{-\theta\sum t_i}}}{\cancel{\prod y_i!}}$$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto\theta^{\sum y_i}e^{-\theta\sum t_i}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos. Solo importa la parte que tiene $\theta$.
+ Partimos de la Gamma completa
$$\ap{f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\theta}}\qquad \theta>0$$
+ Tachamos la constante: **no depende de** $\theta$
$$\ap{f(\theta)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;\ap{\theta^{\alpha-1}e^{-\beta\theta}}$$
+ Queda (al quitar la constante, el = pasa a ∝)
$$\boxed{\ap{f(\theta)\propto \theta^{\alpha-1}e^{-\beta\theta}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$, que todavía no conocemos: lo que se sabe de $\theta$ después de ver los datos.
+ Partimos del teorema de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{f(\y)}$$
+ Tachamos el denominador: **no depende de** $\theta$
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{\cancel{f(\y)}}$$
$$\po{f(\theta\mid\y)}\propto\ve{L(\theta\mid\y)}\cdot\ap{f(\theta)}$$
+ Reemplazamos con lo que salió de los pasos 2 y 3
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{\sum y_i}e^{-\theta\sum t_i}}\cdot\ap{\theta^{\alpha-1}e^{-\beta\theta}}$$
+ Juntamos los términos de la misma base (se suman los exponentes)
$$\po{f(\theta\mid\y)}\propto \theta^{(\ap{\alpha}+\ve{\sum y_i})-1}\,e^{-(\ap{\beta}+\ve{\sum t_i})\theta}$$
+ Queda: se compara con la forma de la Gamma, $\theta^{a-1}e^{-b\theta}$, y se lee $a$ y $b$
$$\boxed{\po{\theta\mid\y\sim \mathcal G(\alpha_n=\ap{\alpha}+\ve{\textstyle\sum y_i},\;\beta_n=\ap{\beta}+\ve{\textstyle\sum t_i})}}$$
$$\po{f(\theta\mid\y)=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
y = np.array([3, 1, 4, 2]); t = np.array([1.5, 0.8, 2.0, 1.1])   # datos inventados: eventos y exposición
a, b = 3, 2
nucleo = lambda th: np.prod(stats.poisson.pmf(y, t * th)) * stats.gamma.pdf(th, a, scale=1/b)   # scale = 1/tasa
k = quad(nucleo, 0, np.inf)[0]
post = stats.gamma(a + y.sum(), scale=1 / (b + t.sum()))
for th in [1, 2]:   # verosimilitud x priori entre su integral, y la fórmula
    print(th, round(nucleo(th) / k, 5), round(post.pdf(th), 5))
#> 1 0.25462 0.25462
#> 2 0.6375 0.6375
```

### 15. Pregunta 15: binomial con tamaños distintos

> **Enunciado**
>
> Sean $y_1,y_2,\dots,y_n$ observaciones independientes tales que $y_i\mid\theta\sim\mathcal{BI}(N_i,\theta)$, donde los $N_i$ son valores conocidos y $\theta$ es el parámetro desconocido de interés. Hallar la distribución posterior para $\theta$, considerando que su distribución a priori es $\mathcal{BE}(\alpha,\beta)$.

:::dist
Fundamental @ BI @ y_i\mid\theta @ N_i @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
= Posterior (diapositiva 8) @ \po{f(\theta\mid\underline{y})}\propto\ve{L(\theta\mid\underline{y})}\,\ap{f(\theta)}
~ El profesor no dio código para este capítulo: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - Los Nᵢ son distintos, así que no puedes usar un solo n: suma.
> - Compara con la forma de la Beta.

**Solución**

**Variable:** $y_i$: número de éxitos en $N_i$ ensayos. $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y_i\in\{0,1,\dots,N_i\}$. **Parámetro:** $0\le\theta\le1$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y_i\mid\theta)=\binom{N_i}{y_i}\theta^{y_i}(1-\theta)^{N_i-y_i}},\qquad y_i=0,1,\dots,N_i$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\theta\mid\y)}=\fu{\binom{N_1}{y_1}\theta^{y_1}(1-\theta)^{N_1-y_1}}\cdot\fu{\binom{N_2}{y_2}\theta^{y_2}(1-\theta)^{N_2-y_2}}\cdots\fu{\binom{N_n}{y_n}\theta^{y_n}(1-\theta)^{N_n-y_n}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\prod\binom{N_i}{y_i}\;\theta^{\sum y_i}(1-\theta)^{\sum(N_i-y_i)}$$
+ Tachamos lo que **no depende de** $\theta$ (los combinatorios), y el = pasa a ∝
$$\ve{L(\theta\mid\y)}=\cancel{\prod\binom{N_i}{y_i}}\;\ve{\theta^{\sum y_i}(1-\theta)^{\sum(N_i-y_i)}}$$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)\propto\theta^{\sum y_i}(1-\theta)^{\sum(N_i-y_i)}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos. Solo importa la parte que tiene $\theta$.
+ Partimos de la Beta completa
$$\ap{f(\theta)=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\,\theta^{\alpha-1}(1-\theta)^{\beta-1}}\qquad 0\le\theta\le1$$
+ Tachamos la constante: **no depende de** $\theta$
$$\ap{f(\theta)}=\cancel{\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}}\;\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}$$
+ Queda (al quitar la constante, el = pasa a ∝)
$$\boxed{\ap{f(\theta)\propto \theta^{\alpha-1}(1-\theta)^{\beta-1}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$, que todavía no conocemos: lo que se sabe de $\theta$ después de ver los datos.
+ Partimos del teorema de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{f(\y)}$$
+ Tachamos el denominador: **no depende de** $\theta$
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{\cancel{f(\y)}}$$
$$\po{f(\theta\mid\y)}\propto\ve{L(\theta\mid\y)}\cdot\ap{f(\theta)}$$
+ Reemplazamos con lo que salió de los pasos 2 y 3
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{\sum y_i}(1-\theta)^{\sum(N_i-y_i)}}\cdot\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}$$
+ Juntamos los términos de la misma base (se suman los exponentes)
$$\po{f(\theta\mid\y)}\propto \theta^{(\ap{\alpha}+\ve{\sum y_i})-1}(1-\theta)^{(\ap{\beta}+\ve{\sum(N_i-y_i)})-1}$$
+ Queda: se compara con la forma de la Beta, $\theta^{a-1}(1-\theta)^{b-1}$, y se lee $a$ y $b$
$$\boxed{\po{\theta\mid\y\sim \mathcal{BE}(\alpha_n=\ap{\alpha}+\ve{\textstyle\sum y_i},\;\beta_n=\ap{\beta}+\ve{\textstyle\sum(N_i-y_i)})}}$$
$$\po{f(\theta\mid\y)=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1}}$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
y = np.array([3, 5, 2]); N = np.array([10, 12, 6])   # datos inventados: éxitos y ensayos
a, b = 2, 3
nucleo = lambda th: np.prod(stats.binom.pmf(y, N, th)) * stats.beta.pdf(th, a, b)
k = quad(nucleo, 0, 1)[0]
post = stats.beta(a + y.sum(), b + (N - y).sum())
for th in [0.3, 0.5]:   # verosimilitud x priori entre su integral, y la fórmula
    print(th, round(nucleo(th) / k, 5), round(post.pdf(th), 5))
#> 0.3 3.82989 3.82989
#> 0.5 1.26172 1.26172
```

### 16. Pregunta 16: normal con media conocida

> **Enunciado**
>
> Suponga que $\underline{y}=(y_1,\dots,y_n)$ es una muestra aleatoria de la distribución normal$(\theta,\sigma^2)$, donde $\theta$ es un valor conocido, y que $\sigma^2\sim\mathcal{GI}(\alpha,\beta)$.
>
> **a.** Probar que la distribución posterior es $\mathcal{GI}\left(\alpha_n=\frac n2+\alpha,\;\beta_n=\beta+\frac12\sum_{i=1}^n(y_i-\theta)^2\right)$.
>
> **b.** Probar que la distribución predictiva posterior para $\tilde y=\tilde y_i$ es $\mathcal T_{2\alpha_n}\left(\theta,\frac{\beta_n}{\alpha_n}\right)$.
>
> **c.** Probar que la distribución predictiva posterior para $\tilde y=\sum_{i=1}^m\tilde y_i$ es $\mathcal T_{2\alpha_n}\left(m\theta,\frac{m\beta_n}{\alpha_n}\right)$.

:::dist
Fundamental @ N @ y\mid\sigma^2 @ \theta @ \sigma^2
A priori @ GI @ \sigma^2 @ \alpha @ \beta
Posterior @ GI @ \sigma^2\mid\underline{y} @ \alpha_n @ \beta_n
= Posterior (diapositiva 8) @ \po{f(\sigma^2\mid\underline{y})}\propto\ve{L(\sigma^2\mid\underline{y})}\,\ap{f(\sigma^2)}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid\underline{y})}=\int\fu{f(\tilde y\mid\sigma^2)}\,\po{f(\sigma^2\mid\underline{y})}\,d\sigma^2
~ El profesor no dio código para este capítulo: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - El parámetro es σ², no θ: trátalo como una sola variable.
> - La priori es gamma inversa; lee αₙ y βₙ en los exponentes.
> - Para la t, al final hay que sacar βₙ del paréntesis.
> - Para la suma cambia la media y la varianza de la fundamental.
> - Al final reconoce la forma $\left[1+\frac{1}{\nu}\left(\frac{x-\mu}{\sigma}\right)^2\right]^{-(\nu+1)/2}$: es una t de Student con $\nu$ grados de libertad, centro $\mu$ y escala $\sigma^2$.

**Solución**

**Variable:** $y$: medición. $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y\in\mathbb R$. **Parámetro:** $\sigma^2>0$, con la media $\theta$ conocida

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}e^{-(y-\theta)^2/(2\sigma^2)}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\sigma^2$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\sigma^2\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \sigma^2)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\sigma^2\mid\y)}=\fu{(2\pi\sigma^2)^{-1/2}e^{-(y_1-\theta)^2/(2\sigma^2)}}\cdot\fu{(2\pi\sigma^2)^{-1/2}e^{-(y_2-\theta)^2/(2\sigma^2)}}\cdots\fu{(2\pi\sigma^2)^{-1/2}e^{-(y_n-\theta)^2/(2\sigma^2)}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\sigma^2\mid\y)}=(2\pi)^{-n/2}(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}$$
+ Tachamos lo que **no depende de** $\sigma^2$ (la constante $(2\pi)^{-n/2}$), y el = pasa a ∝
$$\ve{L(\sigma^2\mid\y)}=\cancel{(2\pi)^{-n/2}}\,\ve{(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}}$$
+ Queda
$$\boxed{\ve{L(\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\sigma^2$ antes de ver los datos. Solo importa la parte que tiene $\sigma^2$.
+ Partimos de la gamma inversa completa
$$\ap{f(\sigma^2)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,(\sigma^2)^{-(\alpha+1)}e^{-\beta/\sigma^2}}\qquad \sigma^2>0$$
+ Tachamos la constante: **no depende de** $\sigma^2$
$$\ap{f(\sigma^2)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;\ap{(\sigma^2)^{-(\alpha+1)}e^{-\beta/\sigma^2}}$$
+ Queda (al quitar la constante, el = pasa a ∝)
$$\boxed{\ap{f(\sigma^2)\propto (\sigma^2)^{-(\alpha+1)}e^{-\beta/\sigma^2}}}$$
:::

:::paso p Paso 4 (a). Dist. posterior
? $\po{f(\sigma^2\mid\y)}$, que todavía no conocemos: lo que se sabe de $\sigma^2$ después de ver los datos.
+ Partimos del teorema de Bayes
$$\po{f(\sigma^2\mid\y)}=\frac{\ve{L(\sigma^2\mid\y)}\;\ap{f(\sigma^2)}}{f(\y)}$$
+ Tachamos el denominador: **no depende de** $\sigma^2$
$$\po{f(\sigma^2\mid\y)}=\frac{\ve{L(\sigma^2\mid\y)}\;\ap{f(\sigma^2)}}{\cancel{f(\y)}}$$
$$\po{f(\sigma^2\mid\y)}\propto\ve{L(\sigma^2\mid\y)}\cdot\ap{f(\sigma^2)}$$
+ Reemplazamos con lo que salió de los pasos 2 y 3
$$\po{f(\sigma^2\mid\y)}\propto\ve{(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}}\cdot\ap{(\sigma^2)^{-(\alpha+1)}e^{-\beta/\sigma^2}}$$
+ Juntamos los términos de la misma base (se suman los exponentes)
$$\po{f(\sigma^2\mid\y)}\propto (\sigma^2)^{-\ve{n/2}-(\ap{\alpha}+1)}\,e^{-\ve{\frac12\sum(y_i-\theta)^2}/\sigma^2-\ap{\beta}/\sigma^2}$$
$$\po{f(\sigma^2\mid\y)}\propto (\sigma^2)^{-(\ap{\alpha}+\ve{n/2}+1)}\exp\left\{-\frac{\ap{\beta}+\ve{\frac12\sum(y_i-\theta)^2}}{\sigma^2}\right\}$$
+ Queda: se compara con la forma de la gamma inversa, $(\sigma^2)^{-(a+1)}e^{-b/(\sigma^2)}$, y se lee $a$ y $b$
$$\boxed{\po{\sigma^2\mid\y\sim \mathcal{GI}(\alpha_n=\ap{\alpha}+\ve{\tfrac n2},\;\beta_n=\ap{\beta}+\ve{\tfrac12\textstyle\sum(y_i-\theta)^2})}}$$
$$\po{f(\sigma^2\mid\y)=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}(\sigma^2)^{-(\alpha_n+1)}e^{-\beta_n/\sigma^2}}$$
:::

:::paso r Paso 5 (b). Predictiva: una observación nueva
? cómo se comportará algo **nuevo**, sin que aparezca el parámetro. La t no está en las diapositivas de este capítulo: se deduce.
+ Partimos de la fórmula (parámetro continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{f(\tilde y\mid \sigma^2)}\;\po{f(\sigma^2\mid\y)}\;d\sigma^2$$
+ Reemplazamos: la fundamental de $\tilde y$ y la posterior
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{\frac{1}{\sqrt{2\pi\sigma^2}}e^{-(\tilde y-\theta)^2/(2\sigma^2)}}\cdot\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}(\sigma^2)^{-(\alpha_n+1)}e^{-\beta_n/\sigma^2}}\,d\sigma^2$$
+ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**
$$\begin{gathered}\pr{f(\tilde y\mid\y)}=\fu{\frac{1}{\sqrt{2\pi}}}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\\\times\int_{0}^\infty\fu{(\sigma^2)^{-1/2}e^{-(\tilde y-\theta)^2/(2\sigma^2)}}\\\times\po{(\sigma^2)^{-(\alpha_n+1)}e^{-\beta_n/\sigma^2}}\,d\sigma^2\end{gathered}$$
+ Juntamos lo que quedó adentro
$$\begin{gathered}\pr{f(\tilde y\mid\y)}=\fu{\frac{1}{\sqrt{2\pi}}}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\\\times\int_{0}^\infty(\sigma^2)^{-(\alpha_n+\frac12+1)}\\\times\exp\left\{-\frac{\po{\beta_n}+\fu{(\tilde y-\theta)^2/2}}{\sigma^2}\right\}\,d\sigma^2\end{gathered}$$
+ La integral: adentro quedó la forma de una gamma inversa, $(\sigma^2)^{-(a+1)}e^{-b/(\sigma^2)}$, con $a=\alpha_n+\tfrac12$ y $b=\beta_n+(\tilde y-\theta)^2/2$, y se sabe que
$$\int_0^\infty (\sigma^2)^{-(a+1)}e^{-b/(\sigma^2)}\,d(\sigma^2)=\frac{\Gamma(a)}{b^a}$$
$$\pr{f(\tilde y\mid\y)}=\frac{1}{\sqrt{2\pi}}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+\frac12)}{(\beta_n+(\tilde y-\theta)^2/2)^{\alpha_n+1/2}}$$
+ Para darle forma de $t$, llamamos $\nu=2\alpha_n$ y $s^2=\beta_n/\alpha_n$ (así $\beta_n=\nu s^2/2$) y sacamos $\beta_n$ del paréntesis
$$\beta_n+\frac{(\tilde y-\theta)^2}{2}=\beta_n\left(1+\frac{(\tilde y-\theta)^2}{2\beta_n}\right)=\beta_n\left(1+\frac{(\tilde y-\theta)^2}{\nu s^2}\right)$$
$$\pr{f(\tilde y\mid\y)}=\frac{\Gamma(\frac{\nu+1}{2})}{\sqrt{2\pi}\,\Gamma(\frac\nu2)}\cdot\frac{\beta_n^{\nu/2}}{\beta_n^{(\nu+1)/2}}\left(1+\frac{(\tilde y-\theta)^2}{\nu s^2}\right)^{-(\nu+1)/2}$$
+ Tachamos la potencia de $\beta_n$ repetida
$$\frac{\cancel{\beta_n^{\nu/2}}}{\cancel{\beta_n^{\nu/2}}\,\beta_n^{1/2}}=\frac{1}{\sqrt{\beta_n}}=\frac{\sqrt2}{\sqrt\nu\,s}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\frac{\Gamma(\frac{\nu+1}{2})}{\Gamma(\frac\nu2)\sqrt{\nu\pi}\,s}\left(1+\frac{(\tilde y-\theta)^2}{\nu s^2}\right)^{-(\nu+1)/2}}}$$
:::

$$\boxed{\pr{\tilde y\mid\y\sim\mathcal T_{2\alpha_n}\left(\theta,\;\frac{\beta_n}{\alpha_n}\right)}}\qquad\blacksquare$$

:::paso r Paso 6 (c). Predictiva: la suma de m observaciones
? la distribución de $\tilde y=\sum_{i=1}^m\tilde y_i$. **Cambia la fundamental**. No está en las diapositivas: se deduce.
+ Partimos de la fundamental de la suma: dado $\sigma^2$, las $\tilde y_i$ son normales independientes, y su suma es normal con la suma de las medias y de las varianzas
$$\fu{\tilde y\mid\sigma^2\sim\mathcal N(m\theta,\;m\sigma^2)}$$
+ Reemplazamos en la misma integral, con media $m\theta$ y varianza $m\sigma^2$
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{e^{-(\tilde y-m\theta)^2/(2m\sigma^2)}}{\sqrt{2\pi m\sigma^2}}}\,\po{f(\sigma^2\mid\y)}\,d\sigma^2$$
+ Sacamos lo que no tiene $\sigma^2$ y juntamos lo que quedó adentro
$$\begin{gathered}\pr{f(\tilde y\mid\y)}=\fu{\frac{1}{\sqrt{2\pi m}}}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\\\times\int_0^\infty(\sigma^2)^{-(\alpha_n+\frac12+1)}\\\times\exp\left\{-\frac{\po{\beta_n}+\fu{(\tilde y-m\theta)^2/(2m)}}{\sigma^2}\right\}\,d\sigma^2\end{gathered}$$
+ La integral: gamma inversa con $a=\alpha_n+\frac12$ y $b=\beta_n+\frac{(\tilde y-m\theta)^2}{2m}$, que vale $\Gamma(a)/b^a$
$$\pr{f(\tilde y\mid\y)}=\frac{1}{\sqrt{2\pi m}}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+\frac12)}{\left(\beta_n+\frac{(\tilde y-m\theta)^2}{2m}\right)^{\alpha_n+1/2}}$$
+ Llamamos $\nu=2\alpha_n$ y $s_m^2=\frac{m\beta_n}{\alpha_n}$ (así $2m\beta_n=\nu s_m^2$) y sacamos $\beta_n$ del paréntesis
$$\beta_n+\frac{(\tilde y-m\theta)^2}{2m}=\beta_n\left(1+\frac{(\tilde y-m\theta)^2}{\nu s_m^2}\right)$$
+ Tachamos la potencia de $\beta_n$ repetida, y la constante queda
$$\frac{1}{\sqrt{2\pi m}}\cdot\frac{\cancel{\beta_n^{\nu/2}}}{\cancel{\beta_n^{\nu/2}}\,\beta_n^{1/2}}=\frac{1}{\sqrt{\pi\cdot2m\beta_n}}=\frac{1}{\sqrt{\nu\pi}\,s_m}$$
+ Queda: otra vez la forma de la t, con centro $m\theta$ y escala $s_m^2$
$$\pr{f(\tilde y\mid\y)=\frac{\Gamma(\frac{\nu+1}{2})}{\Gamma(\frac\nu2)\sqrt{\nu\pi}\,s_m}\left(1+\frac{(\tilde y-m\theta)^2}{\nu s_m^2}\right)^{-(\nu+1)/2}}$$
$$\boxed{\pr{\tilde y\mid\y\sim\mathcal T_{2\alpha_n}\left(m\theta,\;\frac{m\beta_n}{\alpha_n}\right)}}\qquad\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
y = np.array([4.1, 5.3, 6.0, 4.8]); n = len(y)   # datos inventados
theta, a, b = 5, 3, 4                            # theta: media conocida
an, bn = n / 2 + a, b + ((y - theta)**2).sum() / 2
post = stats.invgamma(an, scale=bn)
# a. posterior de sigma2 en 2: verosimilitud x priori entre su integral, y la fórmula
nucleo = lambda v: np.prod(stats.norm.pdf(y, theta, np.sqrt(v))) * stats.invgamma.pdf(v, a, scale=b)
print(round(nucleo(2) / quad(nucleo, 0, np.inf)[0], 5), round(post.pdf(2), 5))
# b. una observación en 6 y c. suma de m = 3 en 17: la integral, y la t (scale es la raíz de la escala)
for m, x in [(1, 6), (3, 17)]:
    integral = quad(lambda v: stats.norm.pdf(x, m * theta, np.sqrt(m * v)) * post.pdf(v), 0, np.inf)[0]
    print(m, round(integral, 5), round(stats.t.pdf(x, 2 * an, m * theta, np.sqrt(m * bn / an)), 5))
#> 0.1645 0.1645
#> 1 0.23036 0.23036
#> 3 0.11276 0.11276
```

### 17. Pregunta 17: uniforme con priori Pareto

> **Enunciado**
>
> Suponga que $\underline{y}=(y_1,\dots,y_n)$ es una muestra aleatoria de la distribución uniforme$(0,\theta)$ y que $\theta$ tiene distribución de Pareto$(\alpha,\beta)$, cuya función de densidad es:
>
> $$f(\theta)=\frac{\alpha\beta^\alpha}{\theta^{\alpha+1}}\quad\text{para }\theta>\beta$$
>
> **a.** Probar que la distribución posterior es Pareto$(\alpha_n=\alpha+n,\;\beta_n=\max\{\beta,\omega_n\})$, donde $\omega_n=\max\{y_1,\dots,y_n\}$.
>
> **b.** Probar que la distribución predictiva posterior para $\tilde y=\tilde y_i$ es:
>
> $$\begin{gathered}f(\tilde y\mid\underline{y})=\frac{\alpha_n}{(\alpha_n+1)\beta_n}I_{(0,\beta_n)}(\tilde y)\\ {}+\frac{\alpha_n\beta_n^{\alpha_n}}{(\alpha_n+1)\tilde y^{\alpha_n+1}}I_{(\beta_n,\infty)}(\tilde y)\end{gathered}$$
>
> **c.** Probar que la distribución marginal para $y$ es:
>
> $$\begin{gathered}f(y)=\frac{\alpha}{(\alpha+1)\beta}I_{(0,\beta)}(y)\\ {}+\frac{\alpha\beta^\alpha}{(\alpha+1)y^{\alpha+1}}I_{(\beta,\infty)}(y)\end{gathered}$$

:::dist
Fundamental @ U @ y\mid\theta @ 0 @ \theta
A priori (la del enunciado) @ PA @ \theta @ \alpha @ \beta
= Posterior (diapositiva 8) @ \po{f(\theta\mid\underline{y})}\propto\ve{L(\theta\mid\underline{y})}\,\ap{f(\theta)}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid\underline{y})}=\int\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\underline{y})}\,d\theta
= Marginal (diapositiva 7) @ f(y)=\int\fu{f(y\mid\theta)}\,\ap{f(\theta)}\,d\theta
~ El profesor no dio código para este capítulo: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - El soporte depende de θ: escribe los indicadores.
> - Todos los datos son menores que θ, así que importa el máximo.
> - En la predictiva hay dos casos según ỹ sea menor o mayor que βₙ.

**Solución**

**Variable:** $y$: valor entre cero y un máximo desconocido. $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $0<y<\theta$. **Parámetro:** $\theta>0$

:::paso f Paso 1. Dist. fundamental
? una observación. El indicador $I$ vale 1 si $0<y<\theta$ y 0 si no.
+ Partimos de
$$\fu{f(y\mid\theta)=\frac1\theta\,I_{(0,\theta)}(y)}$$
:::

:::paso v Paso 2. Verosimilitud
? la información de toda la muestra sobre θ.
+ Partimos del producto
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{\frac1\theta I_{(0,\theta)}(y_i)}$$
+ Reemplazamos una vez por observación
$$\ve{L}=\fu{\frac1\theta I(y_1<\theta)}\cdot\fu{\frac1\theta I(y_2<\theta)}\cdots\fu{\frac1\theta I(y_n<\theta)}$$
+ Juntamos: todos los indicadores valen 1 solo si **todas** las observaciones son menores que θ, o sea si el máximo $\omega_n$ lo es
$$\ve{L}=\theta^{-n}\,I(\omega_n<\theta),\qquad\omega_n=\max\{y_1,\dots,y_n\}$$
+ Queda
$$\boxed{\ve{L(\theta\mid\y)=\theta^{-n}I_{(\omega_n,\infty)}(\theta)}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de θ antes de ver los datos.
+ Partimos de la Pareto completa
$$\ap{f(\theta)=\frac{\alpha\beta^\alpha}{\theta^{\alpha+1}}I_{(\beta,\infty)}(\theta)}$$
+ Tachamos la constante: **no depende de** θ
$$\ap{f(\theta)}=\cancel{\alpha\beta^\alpha}\;\ap{\theta^{-(\alpha+1)}I_{(\beta,\infty)}(\theta)}$$
+ Queda
$$\boxed{\ap{f(\theta)\propto\theta^{-(\alpha+1)}I_{(\beta,\infty)}(\theta)}}$$
:::

:::paso p Paso 4 (a). Dist. posterior
? $\po{f(\theta\mid\y)}$, que todavía no conocemos: lo que se sabe de $\theta$ después de ver los datos.
+ Partimos del teorema de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{f(\y)}$$
+ Tachamos el denominador: **no depende de** $\theta$
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{\cancel{f(\y)}}$$
$$\po{f(\theta\mid\y)}\propto\ve{L(\theta\mid\y)}\cdot\ap{f(\theta)}$$
+ Reemplazamos con lo que salió de los pasos 2 y 3
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{-n}I_{(\omega_n,\infty)}(\theta)}\cdot\ap{\theta^{-(\alpha+1)}I_{(\beta,\infty)}(\theta)}$$
+ Juntamos los términos de la misma base (se suman los exponentes)
$$\po{f(\theta\mid\y)}\propto \theta^{-(\ap{\alpha}+\ve{n}+1)}\,\ve{I(\theta>\omega_n)}\,\ap{I(\theta>\beta)}$$
$$\po{f(\theta\mid\y)}\propto \theta^{-(\ap{\alpha}+\ve{n}+1)}\,I(\theta>\max\{\ap{\beta},\ve{\omega_n}\})$$
+ Queda: es la forma de una Pareto
$$\boxed{\po{\theta\mid\y\sim \text{Pareto}(\alpha_n=\ap{\alpha}+\ve{n},\;\beta_n=\max\{\ap{\beta},\ve{\omega_n}\})}}$$
$$\po{f(\theta\mid\y)=\frac{\alpha_n\beta_n^{\alpha_n}}{\theta^{\alpha_n+1}}I_{(\beta_n,\infty)}(\theta)}$$
:::

:::paso r Paso 5 (b). Predictiva: una observación nueva
? $\pr{f(\tilde y\mid\y)}$, sin θ.
+ Partimos de la fórmula
$$\pr{f(\tilde y\mid\y)}=\int\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Reemplazamos las dos, **con sus indicadores**
$$\pr{f(\tilde y\mid\y)}=\int\fu{\frac1\theta I(\theta>\tilde y)}\cdot\po{\frac{\alpha_n\beta_n^{\alpha_n}}{\theta^{\alpha_n+1}}I(\theta>\beta_n)}\,d\theta$$
+ Juntamos: las potencias, y los dos indicadores dan el límite inferior de la integral
$$\pr{f(\tilde y\mid\y)}=\alpha_n\beta_n^{\alpha_n}\int_{\max\{\beta_n,\tilde y\}}^\infty\theta^{-(\alpha_n+2)}\,d\theta$$
+ La integral de una potencia, evaluada entre sus límites (en infinito vale 0)
$$\int_c^\infty\theta^{-(\alpha_n+2)}\,d\theta=\left[-\frac{\theta^{-(\alpha_n+1)}}{\alpha_n+1}\right]_c^\infty=\frac{c^{-(\alpha_n+1)}}{\alpha_n+1},\qquad c=\max\{\beta_n,\tilde y\}$$
$$\pr{f(\tilde y\mid\y)}=\alpha_n\beta_n^{\alpha_n}\cdot\frac{\max\{\beta_n,\tilde y\}^{-(\alpha_n+1)}}{\alpha_n+1}$$
+ Caso $\tilde y<\beta_n$: el máximo es $\beta_n$. Tachamos las potencias repetidas
$$\frac{\alpha_n\,\cancel{\beta_n^{\alpha_n}}}{(\alpha_n+1)\,\cancel{\beta_n^{\alpha_n}}\,\beta_n}=\frac{\alpha_n}{(\alpha_n+1)\beta_n}$$
+ Caso $\tilde y>\beta_n$: el máximo es $\tilde y$, y no se cancela nada
$$\frac{\alpha_n\beta_n^{\alpha_n}}{(\alpha_n+1)\,\tilde y^{\alpha_n+1}}$$
+ Queda juntando los dos casos
$$\boxed{\pr{\begin{gathered}f(\tilde y\mid\y)=\frac{\alpha_n}{(\alpha_n+1)\beta_n}I_{(0,\beta_n)}(\tilde y)\\ {}+\frac{\alpha_n\beta_n^{\alpha_n}}{(\alpha_n+1)\tilde y^{\alpha_n+1}}I_{(\beta_n,\infty)}(\tilde y)\end{gathered}}}\qquad\blacksquare$$
:::

:::paso n Paso 6 (c). Marginal
? $f(y)$: la distribución del dato **antes** de tener muestra.
+ Partimos de la misma integral, con la priori en lugar de la posterior
$$f(y)=\int\fu{f(y\mid\theta)}\,\ap{f(\theta)}\,d\theta$$
+ Reemplazamos las dos, con sus indicadores
$$f(y)=\int\fu{\frac1\theta I(\theta>y)}\cdot\ap{\frac{\alpha\beta^\alpha}{\theta^{\alpha+1}}I(\theta>\beta)}\,d\theta$$
+ Juntamos: los dos indicadores dan el límite inferior
$$f(y)=\alpha\beta^\alpha\int_{\max\{\beta,y\}}^\infty\theta^{-(\alpha+2)}\,d\theta=\alpha\beta^\alpha\cdot\frac{\max\{\beta,y\}^{-(\alpha+1)}}{\alpha+1}$$
+ Caso $y<\beta$: el máximo es $\beta$. Tachamos las potencias repetidas
$$\frac{\alpha\,\cancel{\beta^\alpha}}{(\alpha+1)\,\cancel{\beta^\alpha}\,\beta}=\frac{\alpha}{(\alpha+1)\beta}$$
+ Caso $y>\beta$: el máximo es $y$, y no se cancela nada
$$\frac{\alpha\beta^\alpha}{(\alpha+1)\,y^{\alpha+1}}$$
+ Queda juntando los dos casos: es la predictiva del paso 5 con $\alpha,\beta$ en lugar de $\alpha_n,\beta_n$
$$\boxed{\begin{gathered}f(y)=\frac{\alpha}{(\alpha+1)\beta}I_{(0,\beta)}(y)\\ {}+\frac{\alpha\beta^\alpha}{(\alpha+1)y^{\alpha+1}}I_{(\beta,\infty)}(y)\end{gathered}}\qquad\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
y = np.array([1.2, 0.7, 3.1, 2.0]); n = len(y)   # datos inventados
a, b = 3, 2.5
an, bn = a + n, max(b, y.max())
priori, post = stats.pareto(a, scale=b), stats.pareto(an, scale=bn)
# a. posterior en 3.5: verosimilitud (theta mayor que el máximo) x priori entre su integral, y la fórmula
nucleo = lambda t: t**-n * priori.pdf(t)
print(round(nucleo(3.5) / quad(nucleo, bn, np.inf)[0], 5), round(post.pdf(3.5), 5))
# b y c. un valor antes y otro después del corte: la integral, y la fórmula por tramos
def tramos(v, a, b):
    return a / ((a + 1) * b) if v < b else a * b**a / ((a + 1) * v**(a + 1))
for nombre, dist, p, q in [("predictiva", post, an, bn), ("marginal", priori, a, b)]:
    for v in [1, 4]:
        integral = quad(lambda t: dist.pdf(t) / t, max(q, v), np.inf)[0]
        print(nombre, v, round(integral, 5), round(tramos(v, p, q), 5))
#> 0.85524 0.85524
#> predictiva 1 0.28226 0.28226
#> predictiva 4 0.03673 0.03673
#> marginal 1 0.3 0.3
#> marginal 4 0.04578 0.04578
```

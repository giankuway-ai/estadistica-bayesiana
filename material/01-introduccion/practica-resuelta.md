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
:::

**Solución**

**Paso 1. Qué buscamos.** $\theta=1$ si Dolores es portadora y $\theta=0$ si no. **Variable:** $y_i=1$ si el hijo $i$ está enfermo y $0$ si está sano.

**Paso 2. Dist. a priori**, con lo que se sabe *antes* de mirar a los hijos. Su hermano está enfermo y sus padres no, así que la madre es portadora y le pasó el gen a Dolores con probabilidad $\tfrac12$:

$$\Pr(\theta=1)=\Pr(\theta=0)=\tfrac12$$

**Paso 3. Dist. fundamental**, cómo salen los hijos según sea o no portadora:

$$\Pr(y_i=0\mid\theta=1)=\tfrac12,\qquad\Pr(y_i=0\mid\theta=0)=1$$

**Paso 4. De la fundamental a la verosimilitud.** Los hijos son independientes dado $\theta$, así que se multiplica una fundamental por cada hijo sano:

$$L(\theta=1)=\left(\tfrac12\right)^n,\qquad L(\theta=0)=1^n$$

**Paso 5. Dist. posterior** = verosimilitud × priori, dividido entre la suma de los dos casos.

**a.** Un hijo sano, $n=1$:

$$\Pr(\theta=1\mid y_1=0)=\frac{(\tfrac12)(\tfrac12)}{(\tfrac12)(\tfrac12)+(1)(\tfrac12)}=\frac13=\mathbf{0.3333}$$

**b.** Dos hijos sanos, $n=2$:

$$\Pr(\theta=1\mid y_1=0,y_2=0)=\frac{(\tfrac12)^2(\tfrac12)}{(\tfrac12)^2(\tfrac12)+(1)^2(\tfrac12)}=\frac15=\mathbf{0.20}$$

Cada hijo sano hace menos probable que sea portadora.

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
:::

**Solución**

La pregunta pide solo el paso **fundamental → verosimilitud**. La receta es la misma en los cuatro casos:

1. Escribir la fundamental de **una** observación.
2. Como $\underline{y}=(y_1,\dots,y_n)$ es una muestra aleatoria (independientes), multiplicar las $n$:

$$L(\text{parámetro}\mid\underline{y})=\prod_{i=1}^n f(y_i\mid\text{parámetro})$$

3. Juntar bases iguales sumando exponentes, y quitar lo que no dependa del parámetro.

**a. Bernoulli.** Fundamental: $f(y\mid\theta)=\theta^y(1-\theta)^{1-y}$

$$L(\theta\mid\underline{y})=\theta^{y_1}(1-\theta)^{1-y_1}\cdot\theta^{y_2}(1-\theta)^{1-y_2}\cdots\theta^{y_n}(1-\theta)^{1-y_n}$$

$$=\theta^{y_1+\dots+y_n}(1-\theta)^{(1-y_1)+\dots+(1-y_n)}=\boxed{\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}$$

**b. Poisson.** Fundamental: $f(y\mid\lambda)=e^{-\lambda}\lambda^y/y!$

$$L(\lambda\mid\underline{y})=\frac{e^{-\lambda}\lambda^{y_1}}{y_1!}\cdot\frac{e^{-\lambda}\lambda^{y_2}}{y_2!}\cdots\frac{e^{-\lambda}\lambda^{y_n}}{y_n!}=\frac{e^{-n\lambda}\lambda^{\sum y_i}}{\prod y_i!}\propto\boxed{e^{-n\lambda}\lambda^{\sum y_i}}$$

**c. Exponencial.** Fundamental: $f(y\mid\lambda)=\lambda e^{-\lambda y}$

$$L(\lambda\mid\underline{y})=\lambda e^{-\lambda y_1}\cdot\lambda e^{-\lambda y_2}\cdots\lambda e^{-\lambda y_n}=\boxed{\lambda^n e^{-\lambda\sum y_i}}$$

**d. Normal.** Fundamental: $f(y\mid\mu,\sigma^2)=\dfrac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\dfrac{(y-\mu)^2}{2\sigma^2}\right\}$

$$L(\mu,\sigma^2\mid\underline{y})=(2\pi\sigma^2)^{-n/2}\exp\left\{-\frac{1}{2\sigma^2}\sum(y_i-\mu)^2\right\}$$

Piden la media y la varianza muestral, así que se suma y resta $\bar y$ dentro del cuadrado:

$$\sum(y_i-\mu)^2=\sum\big[(y_i-\bar y)+(\bar y-\mu)\big]^2$$

$$=\sum(y_i-\bar y)^2+2(\bar y-\mu)\sum(y_i-\bar y)+n(\bar y-\mu)^2$$

El término del medio es cero porque $\sum(y_i-\bar y)=0$. Y como $s^2=\frac{1}{n-1}\sum(y_i-\bar y)^2$, el primero es $(n-1)s^2$:

$$\boxed{L(\mu,\sigma^2\mid\underline{y})\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{(n-1)s^2+n(\bar y-\mu)^2}{2\sigma^2}\right\}}$$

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
:::

**Solución**

**Variable:** $y$: observación, $y\in\mathbb R$. **Parámetro:** $\theta\in\{1,2\}$

**Paso 1. Dist. fundamental:** $y\mid\theta\sim\mathcal N(\theta,\sigma^2)$. Hay una sola observación, así que la verosimilitud es la misma fundamental.

**Paso 2. Dist. a priori:** $\Pr(\theta=1)=\Pr(\theta=2)=0.5$

**Paso 3 (a). Marginal.** Como $\theta$ es discreto, se multiplica fundamental × priori y se **suma** sobre θ:

$$f(y)=\sum_\theta f(y\mid\theta)f(\theta)=\frac{0.5}{2\sqrt{2\pi}}\left[e^{-(y-1)^2/8}+e^{-(y-2)^2/8}\right]$$

**Paso 4 (b). Dist. posterior** = cada sumando dividido entre la suma. En $y=1$:

| θ | f(y=1∣θ) | × priori | posterior |
|---|---|---|---|
| 1 | 0.19947 | 0.09974 | 0.531 |
| 2 | 0.17603 | 0.08802 | 0.469 |
| Suma | | 0.18775 | 1 |

$$\Pr(\theta=1\mid y=1)=\frac{0.09974}{0.18775}=\mathbf{0.531}$$

**Paso 5 (c). Para cualquier σ.** Las constantes se cancelan y queda:

$$\Pr(\theta=1\mid y=1)=\frac{e^0}{e^0+e^{-1/(2\sigma^2)}}=\frac{1}{1+e^{-1/(2\sigma^2)}}$$

| σ | 0.25 | 0.5 | 1 | 2 | 4 | 10 |
|---|---|---|---|---|---|---|
| Pr(θ=1 ∣ y=1) | 0.9997 | 0.881 | 0.622 | 0.531 | 0.508 | 0.501 |

Si $\sigma$ es pequeño, el dato casi decide que $\theta=1$. Si $\sigma$ es grande, el dato no informa y la posterior vuelve a la priori (0.5).

```python
import numpy as np
from scipy.stats import norm
for s in [0.25, 0.5, 1, 2, 4, 10]:
    f = norm.pdf(1, [1, 2], s) * 0.5
    print(s, f[0] / f.sum())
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
Suma de m exponenciales @ G @ \tilde y\mid\theta @ m @ \theta
:::

**Solución**

**Variable:** $y$: tiempo hasta un evento, $y>0$. **Parámetro:** $\theta\in\{1,2,3\}$

**Paso 1. Dist. fundamental:** $f(y\mid\theta)=\theta e^{-\theta y}$. Hay una sola observación, así que la verosimilitud es la misma fundamental.

**Paso 2. Dist. a priori:** $f(\theta)=0.2,\;0.3,\;0.5$

**Paso 3 (a). Marginal:** fundamental × priori, sumando sobre θ.

$$f(y)=\sum_{\theta=1}^3 f(y\mid\theta)f(\theta)=(1e^{-y})(0.2)+(2e^{-2y})(0.3)+(3e^{-3y})(0.5)$$

$$f(y)=0.2e^{-y}+0.6e^{-2y}+1.5e^{-3y},\qquad y>0$$

**Paso 4 (b). Dist. posterior:** cada sumando entre la marginal.

$$f(\theta\mid y)=\frac{f(y\mid\theta)f(\theta)}{f(y)}=\frac{\theta e^{-\theta y}f(\theta)}{f(y)}$$

**Paso 5 (c).** Se reemplaza $y=2$:

| θ | f(y=2∣θ) | × priori | posterior |
|---|---|---|---|
| 1 | 0.13534 | 0.02707 | 0.6479 |
| 2 | 0.03663 | 0.01099 | 0.2631 |
| 3 | 0.00744 | 0.00372 | 0.0890 |
| Suma | | 0.04177 | 1 |

$$\Pr(\theta>1\mid y=2)=0.2631+0.0890=\mathbf{0.3521}$$

**Paso 6 (d). Predictiva, escenario: una observación nueva** $\tilde y=\tilde y_i$. La fundamental de $\tilde y$ es la misma exponencial. Como θ es discreto, la fórmula es una **sumatoria**:

$$f(\tilde y\mid y)=\sum_\theta f(\tilde y\mid\theta)\,f(\theta\mid y)$$

$$f(\tilde y\mid y=2)=0.6479\,e^{-\tilde y}+0.2631\,(2e^{-2\tilde y})+0.0890\,(3e^{-3\tilde y}),\qquad\tilde y>0$$

Para la probabilidad se integra cada término, con $\int_0^3\theta e^{-\theta\tilde y}d\tilde y=1-e^{-3\theta}$:

$$\Pr(\tilde y\le3\mid y=2)=0.6479(0.95021)+0.2631(0.99752)+0.0890(0.99988)=\mathbf{0.9671}$$

**Paso 7 (e). Predictiva, escenario: la suma** $\tilde y=\sum_{i=1}^m\tilde y_i$. **Cambia la fundamental:** la suma de $m$ exponenciales independientes es una Gamma.

$$\tilde y\mid\theta\sim\mathcal G(m,\theta)$$

Lo demás es igual: se suma contra la posterior.

$$\boxed{f(\tilde y\mid y)=\sum_{\theta=1}^3\frac{\theta^m}{\Gamma(m)}\tilde y^{m-1}e^{-\theta\tilde y}\,f(\theta\mid y),\qquad\tilde y>0}$$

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
:::

**Solución**

**Variable:** $y$: observación, $y\in\mathbb R$. **Parámetro:** $\theta\in\{2,3,4\}$

**Paso 1. Dist. fundamental** con $\sigma=2$ (una observación, así que es también la verosimilitud):

$$f(y\mid\theta)=\frac{e^{-(y-\theta)/2}}{2\left(1+e^{-(y-\theta)/2}\right)^2}$$

**Paso 2. Dist. a priori:** $f(\theta)=0.4,\;0.5,\;0.1$

**Paso 3 (a). Marginal:** fundamental × priori, sumando.

$$f(y)=0.4f(y\mid2)+0.5f(y\mid3)+0.1f(y\mid4)$$

**Paso 4 (b). Dist. posterior** en $y=1$: cada sumando entre la marginal.

| θ | f(y=1∣θ) | × priori | posterior |
|---|---|---|---|
| 2 | 0.11750 | 0.04700 | 0.4536 |
| 3 | 0.09831 | 0.04915 | 0.4744 |
| 4 | 0.07457 | 0.00746 | 0.0720 |
| Suma | | 0.10361 | 1 |

$$\Pr(\theta\ge3\mid y=1)=0.4744+0.0720=\mathbf{0.5464}$$

> [!note] La hoja dice 0.6424, que no puede ser: $y=1$ está más cerca de $\theta=2$ que de 3 o 4, así que los datos bajan la probabilidad de $\theta\ge3$ respecto de la priori (0.6). Conviene consultarlo con el profesor.

**Paso 5 (c). Predictiva, escenario: una observación nueva.** Misma fundamental, con $\tilde y$, sumada contra la posterior:

$$f(\tilde y\mid y=1)=\sum_{\theta=2}^4 f(\tilde y\mid\theta)\,f(\theta\mid y=1)$$

$$\boxed{f(\tilde y\mid y=1)=0.4536f(\tilde y\mid2)+0.4744f(\tilde y\mid3)+0.0720f(\tilde y\mid4)}$$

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
:::

**Solución**

**Variable:** $y$: observación, $y\in\mathbb R$. **Parámetro:** $\mu\in\{1,2,3\}$

**Paso 1. Dist. fundamental** con $\sigma=2$ (una observación, así que es también la verosimilitud):

$$f(y\mid\mu)=\frac{1}{4}\exp\left\{-\frac{|y-\mu|}{2}\right\}$$

**Paso 2. Dist. a priori:** $f(\mu)=0.5,\;0.2,\;0.3$

**Paso 3 (a). Marginal:** fundamental × priori, sumando.

$$f(y)=\frac14\left[0.5e^{-|y-1|/2}+0.2e^{-|y-2|/2}+0.3e^{-|y-3|/2}\right]$$

**Paso 4 (b). Dist. posterior:** cada sumando entre la marginal.

$$f(\mu\mid y)=\frac{f(y\mid\mu)f(\mu)}{f(y)},\qquad\mu=1,2,3$$

**Paso 5 (c).** En $y=3$:

| μ | f(y=3∣μ) | × priori | posterior |
|---|---|---|---|
| 1 | 0.09197 | 0.04598 | 0.3039 |
| 2 | 0.15163 | 0.03033 | 0.2004 |
| 3 | 0.25000 | 0.07500 | 0.4957 |
| Suma | | 0.15131 | 1 |

$$\Pr(\mu\ge2\mid y=3)=0.2004+0.4957=\mathbf{0.6961}$$

**Paso 6 (d). Predictiva, escenario: una observación nueva.** Misma fundamental, con $\tilde y$, sumada contra la posterior:

$$\boxed{f(\tilde y\mid y)=\sum_{\mu=1}^3\frac14 e^{-|\tilde y-\mu|/2}\,f(\mu\mid y)}$$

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
:::

**Solución**

> [!note] La hoja llama a $\alpha$ «parámetro de locación», pero en la Weibull es el de **forma**. Se usa la parametrización de Gelman, con escala $\beta=2$.

**Variable:** $y$: tiempo de vida, $y>0$. **Parámetro:** $\alpha\in\{3,5,7\}$

**Paso 1. Dist. fundamental** (una observación, así que es también la verosimilitud):

$$f(y\mid\alpha)=\frac{\alpha}{2^\alpha}y^{\alpha-1}\exp\left\{-\left(\frac y2\right)^\alpha\right\}$$

**Paso 2. Dist. a priori:** $f(\alpha)=0.1,\;0.4,\;0.5$

**Paso 3 (a). Marginal:** fundamental × priori, sumando.

$$f(y)=0.1f(y\mid3)+0.4f(y\mid5)+0.5f(y\mid7)$$

**Paso 4 (b). Dist. posterior:** cada sumando entre la marginal. En $y=1$:

| α | f(y=1∣α) | × priori | posterior |
|---|---|---|---|
| 3 | 0.33094 | 0.03309 | 0.2740 |
| 5 | 0.15144 | 0.06058 | 0.5015 |
| 7 | 0.05426 | 0.02713 | 0.2246 |
| Suma | | 0.12080 | 1 |

**Paso 5 (c).** De los valores de α, entre 3 y 6 están 3 y 5:

$$\Pr(3\le\alpha\le6\mid y=1)=0.2740+0.5015=\mathbf{0.7754}$$

**Paso 6 (d). Predictiva, escenario: una observación nueva.** Misma fundamental, con $\tilde y$, sumada contra la posterior:

$$\boxed{f(\tilde y\mid y)=\sum_{\alpha\in\{3,5,7\}}f(\tilde y\mid\alpha)\,f(\alpha\mid y)}$$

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
Resultado a probar @ PA @ \tilde w\mid\underline{y} @ \alpha_n @ \beta_n
:::

**Solución**

**Variable:** $y$: tiempo hasta un evento, $y>0$. $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\theta>0$

**Paso 1. Dist. fundamental** de una observación:

$$f(y\mid\theta)=\dfrac1\theta e^{-y/\theta}$$

**Paso 2 (a). De la fundamental a la verosimilitud.** Las observaciones son independientes: se multiplican las $n$.

$$L(\theta\mid\underline{y})=\frac1\theta e^{-y_1/\theta}\cdot\frac1\theta e^{-y_2/\theta}\cdots\frac1\theta e^{-y_n/\theta}$$

Hay $n$ veces $\frac1\theta$, y en las exponenciales se suman los exponentes:

$$L(\theta\mid\underline{y})=\theta^{-n}\exp\left\{-\frac{\sum y_i}{\theta}\right\}$$

**Paso 3. Dist. a priori:** $\theta\sim\mathcal{GI}(\alpha,\beta)$

$$f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\theta^{-(\alpha+1)}e^{-\beta/\theta}\propto\theta^{-(\alpha+1)}e^{-\beta/\theta}$$

**Paso 4 (b). Posterior = verosimilitud × priori.**

$$f(\theta\mid\underline{y})\propto L(\theta\mid\underline{y})\,f(\theta)=\theta^{-n}e^{-\sum y_i/\theta}\cdot\theta^{-(\alpha+1)}e^{-\beta/\theta}$$

Se juntan las potencias de θ y las exponenciales:

$$f(\theta\mid\underline{y})\propto\theta^{-(\alpha+n+1)}\exp\left\{-\frac{\beta+\sum y_i}{\theta}\right\}$$

Tiene la forma $\theta^{-(a+1)}e^{-b/\theta}$: es el núcleo de una gamma inversa. Se lee $a$ y $b$:

$$\boxed{\theta\mid\underline{y}\sim\mathcal{GI}\left(\alpha_n=\alpha+n,\;\;\beta_n=\beta+\sum y_i\right)}$$

**Paso 5 (c). Predictiva, escenario: una observación nueva** $\tilde y=\tilde y_i$. Su fundamental es la misma, y como θ es continuo la fórmula es una **integral**:

$$f(\tilde y\mid\underline{y})=\int f(\tilde y\mid\theta)\,f(\theta\mid\underline{y})\,d\theta$$

Se reemplazan las dos distribuciones:

$$f(\tilde y\mid\underline{y})=\int_0^\infty\frac1\theta e^{-\tilde y/\theta}\cdot\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}\,d\theta$$

Sale de la integral lo que no tiene θ, y adentro se juntan bases:

$$f(\tilde y\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\int_0^\infty\theta^{-(\alpha_n+2)}e^{-(\tilde y+\beta_n)/\theta}\,d\theta$$

Adentro quedó el núcleo de una $\mathcal{GI}(\alpha_n+1,\;\tilde y+\beta_n)$. Un núcleo integra el inverso de su constante, $\Gamma(\alpha_n+1)/(\tilde y+\beta_n)^{\alpha_n+1}$. Con $\Gamma(\alpha_n+1)=\alpha_n\Gamma(\alpha_n)$:

$$\boxed{f(\tilde y\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde y+\beta_n)^{\alpha_n+1}},\qquad\tilde y>0}$$

**Paso 6 (d). Cambio de variable.** Con $\tilde w=\tilde y+\beta_n$ se tiene $\tilde y=\tilde w-\beta_n$ y $d\tilde y/d\tilde w=1$. Como $\tilde y>0$, entonces $\tilde w>\beta_n$:

$$f(\tilde w\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}}\qquad\Rightarrow\qquad\tilde w\mid\underline{y}\sim\text{Pareto}(\alpha_n,\beta_n)\qquad\blacksquare$$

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
Resultado a probar @ F @ \tilde w\mid\underline{y} @ 2k @ 2\alpha_n
:::

**Solución**

**Variable:** $y$: tiempo hasta el evento número $k$, $y>0$. $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\theta>0$, con $k$ conocido

**Paso 1. Dist. fundamental** de una observación:

$$f(y\mid\theta)=\dfrac{\theta^k y^{k-1}e^{-\theta y}}{(k-1)!}$$

**Paso 2 (a). De la fundamental a la verosimilitud.** Se multiplican las $n$:

$$L(\theta\mid\underline{y})=\frac{\theta^k y_1^{k-1}e^{-\theta y_1}}{(k-1)!}\cdots\frac{\theta^k y_n^{k-1}e^{-\theta y_n}}{(k-1)!}=\frac{\theta^{nk}\left(\prod y_i\right)^{k-1}e^{-\theta\sum y_i}}{[(k-1)!]^n}$$

Se quita lo que no tiene θ:

$$L(\theta\mid\underline{y})\propto\theta^{nk}e^{-\theta\sum y_i}$$

**Paso 3. Dist. a priori:** $\theta\sim\mathcal G(\alpha,\beta)$, con núcleo $\theta^{\alpha-1}e^{-\beta\theta}$

**Paso 4 (b). Posterior = verosimilitud × priori.**

$$f(\theta\mid\underline{y})\propto\theta^{nk}e^{-\theta\sum y_i}\cdot\theta^{\alpha-1}e^{-\beta\theta}=\theta^{\alpha+nk-1}e^{-(\beta+\sum y_i)\theta}$$

Es el núcleo de una Gamma:

$$\boxed{\theta\mid\underline{y}\sim\mathcal G\left(\alpha_n=\alpha+nk,\;\;\beta_n=\beta+\sum y_i\right)}$$

**Paso 5 (c). Predictiva, escenario: una observación nueva** $\tilde y=\tilde y_i$, θ continuo:

$$f(\tilde y\mid\underline{y})=\int_0^\infty\frac{\theta^k\tilde y^{k-1}e^{-\theta\tilde y}}{\Gamma(k)}\cdot\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\theta^{\alpha_n-1}e^{-\beta_n\theta}\,d\theta$$

Fuera lo que no tiene θ:

$$f(\tilde y\mid\underline{y})=\frac{\tilde y^{k-1}\beta_n^{\alpha_n}}{\Gamma(k)\Gamma(\alpha_n)}\int_0^\infty\theta^{\alpha_n+k-1}e^{-(\tilde y+\beta_n)\theta}\,d\theta$$

Adentro hay un núcleo $\mathcal G(\alpha_n+k,\;\tilde y+\beta_n)$, que integra $\Gamma(\alpha_n+k)/(\tilde y+\beta_n)^{\alpha_n+k}$:

$$\boxed{f(\tilde y\mid\underline{y})=\frac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\,\tilde y^{k-1}}{(\tilde y+\beta_n)^{\alpha_n+k}},\qquad\tilde y>0}$$

**Paso 6 (d). Cambio de variable.** Con $\tilde w=\dfrac{\alpha_n}{k\beta_n}\tilde y$ se despeja $\tilde y=\dfrac{k\beta_n}{\alpha_n}\tilde w$ y $\dfrac{d\tilde y}{d\tilde w}=\dfrac{k\beta_n}{\alpha_n}$. Se reemplaza y se multiplica por la derivada:

$$f(\tilde w\mid\underline{y})=\frac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\left(\frac{k\beta_n}{\alpha_n}\tilde w\right)^{k-1}}{\beta_n^{\alpha_n+k}\left(1+\frac{k}{\alpha_n}\tilde w\right)^{\alpha_n+k}}\cdot\frac{k\beta_n}{\alpha_n}$$

Los $\beta_n$ se cancelan y $\frac{k}{\alpha_n}=\frac{2k}{2\alpha_n}$:

$$f(\tilde w\mid\underline{y})=\frac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\left(\frac{2k}{2\alpha_n}\right)^{k}\tilde w^{k-1}\left(1+\frac{2k}{2\alpha_n}\tilde w\right)^{-(\alpha_n+k)}$$

Es la densidad $\boxed{\tilde w\mid\underline{y}\sim F(2k,\,2\alpha_n)}\qquad\blacksquare$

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
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
Resultado a probar @ F @ \tilde w\mid\underline{y} @ 3 @ 2\alpha_n
:::

**Solución**

**Variable:** $y$: rapidez de una partícula, $y>0$. $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\theta>0$

**Paso 1. Dist. fundamental:** $f(y\mid\theta)=\sqrt{2/\pi}\;\theta^{3/2}y^2e^{-\theta y^2/2}$

**Paso 2 (a). Verosimilitud:** se multiplican las $n$ y se quita lo que no tiene θ.

$$L(\theta\mid\underline{y})=\prod_{i=1}^n\sqrt{\tfrac2\pi}\,\theta^{3/2}y_i^2e^{-\theta y_i^2/2}\propto\theta^{3n/2}\exp\left\{-\frac\theta2\sum y_i^2\right\}$$

**Paso 3. Dist. a priori:** $\theta\sim\mathcal G(\alpha,\beta)$, con núcleo $\theta^{\alpha-1}e^{-\beta\theta}$

**Paso 4 (b). Posterior = verosimilitud × priori.**

$$f(\theta\mid\underline{y})\propto\theta^{3n/2}e^{-\theta\sum y_i^2/2}\cdot\theta^{\alpha-1}e^{-\beta\theta}=\theta^{\alpha+3n/2-1}\exp\left\{-\left(\beta+\tfrac12\sum y_i^2\right)\theta\right\}$$

Es el núcleo de una Gamma:

$$\boxed{\theta\mid\underline{y}\sim\mathcal G\left(\alpha_n=\alpha+\tfrac{3n}{2},\;\;\beta_n=\beta+\tfrac12\sum y_i^2\right)}$$

**Paso 5 (c). Predictiva, escenario: una observación nueva**, θ continuo:

$$f(\tilde y\mid\underline{y})=\int_0^\infty\sqrt{\tfrac2\pi}\,\theta^{3/2}\tilde y^2e^{-\theta\tilde y^2/2}\cdot\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\theta^{\alpha_n-1}e^{-\beta_n\theta}\,d\theta$$

$$=\sqrt{\tfrac2\pi}\,\tilde y^2\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\int_0^\infty\theta^{\alpha_n+3/2-1}e^{-(\beta_n+\tilde y^2/2)\theta}\,d\theta$$

Adentro hay un núcleo $\mathcal G(\alpha_n+\tfrac32,\;\beta_n+\tilde y^2/2)$:

$$\boxed{f(\tilde y\mid\underline{y})=\sqrt{\tfrac2\pi}\,\tilde y^2\,\frac{\Gamma(\alpha_n+\frac32)}{\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}}{(\beta_n+\tilde y^2/2)^{\alpha_n+3/2}},\qquad\tilde y>0}$$

**Paso 6 (d). Cambio de variable.** Con $\tilde w=\dfrac{\alpha_n}{3\beta_n}\tilde y^2$: $\;\tilde y=\sqrt{3\beta_n\tilde w/\alpha_n}$ y $\dfrac{d\tilde y}{d\tilde w}=\dfrac{3\beta_n}{2\alpha_n\tilde y}$. Entonces:

$$\tilde y^2\,\frac{d\tilde y}{d\tilde w}=\frac12\left(\frac{3\beta_n}{\alpha_n}\right)^{3/2}\tilde w^{1/2},\qquad\beta_n+\frac{\tilde y^2}{2}=\beta_n\left(1+\frac{3\tilde w}{2\alpha_n}\right)$$

Se reemplaza, se cancelan los $\beta_n$ y se usa $\Gamma(\tfrac32)=\sqrt\pi/2$, con lo que $\dfrac{3^{3/2}}{\sqrt{2\pi}}=\dfrac{(3/2)^{3/2}}{\Gamma(3/2)}$:

$$f(\tilde w\mid\underline{y})=\frac{\Gamma(\alpha_n+\frac32)}{\Gamma(\frac32)\Gamma(\alpha_n)}\left(\frac{3}{2\alpha_n}\right)^{3/2}\tilde w^{1/2}\left(1+\frac{3\tilde w}{2\alpha_n}\right)^{-(\alpha_n+3/2)}$$

$$\boxed{\tilde w\mid\underline{y}\sim F(3,\,2\alpha_n)}\qquad\blacksquare$$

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
Resultado a probar @ PA @ \tilde w\mid\underline{y} @ \alpha_n @ \beta_n
:::

**Solución**

**Variable:** $y$: desviación alrededor de cero, $y\in\mathbb R$. $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\theta>0$

**Paso 1. Dist. fundamental:** $f(y\mid\theta)=\dfrac{1}{2\theta}e^{-|y|/\theta}$

**Paso 2 (a). Verosimilitud:** se multiplican las $n$, se suman los exponentes y se quita el $2^{-n}$.

$$L(\theta\mid\underline{y})=\prod_{i=1}^n\frac{1}{2\theta}e^{-|y_i|/\theta}\propto\theta^{-n}\exp\left\{-\frac{\sum|y_i|}{\theta}\right\}$$

**Paso 3. Dist. a priori:** $\theta\sim\mathcal{GI}(\alpha,\beta)$, con núcleo $\theta^{-(\alpha+1)}e^{-\beta/\theta}$

**Paso 4 (b). Posterior = verosimilitud × priori.**

$$f(\theta\mid\underline{y})\propto\theta^{-n}e^{-\sum|y_i|/\theta}\cdot\theta^{-(\alpha+1)}e^{-\beta/\theta}=\theta^{-(\alpha+n+1)}e^{-(\beta+\sum|y_i|)/\theta}$$

$$\boxed{\theta\mid\underline{y}\sim\mathcal{GI}\left(\alpha_n=\alpha+n,\;\;\beta_n=\beta+\sum|y_i|\right)}$$

**Paso 5 (c). Predictiva, escenario: una observación nueva**, θ continuo:

$$f(\tilde y\mid\underline{y})=\int_0^\infty\frac{1}{2\theta}e^{-|\tilde y|/\theta}\cdot\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}\,d\theta$$

$$=\frac{\beta_n^{\alpha_n}}{2\,\Gamma(\alpha_n)}\int_0^\infty\theta^{-(\alpha_n+2)}e^{-(|\tilde y|+\beta_n)/\theta}\,d\theta$$

Adentro hay un núcleo $\mathcal{GI}(\alpha_n+1,\;|\tilde y|+\beta_n)$:

$$\boxed{f(\tilde y\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}}{2\,(|\tilde y|+\beta_n)^{\alpha_n+1}},\qquad\tilde y\in\mathbb R}$$

**Paso 6 (d). Cambio de variable.** $\tilde w=|\tilde y|+\beta_n$ **no es uno a uno**: $\tilde y$ y $-\tilde y$ dan el mismo $\tilde w$. Se suman las dos ramas, cada una con jacobiano 1, y eso cancela el 2:

$$f(\tilde w\mid\underline{y})=2\cdot\frac{\alpha_n\beta_n^{\alpha_n}}{2\,\tilde w^{\alpha_n+1}}=\frac{\alpha_n\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}},\qquad\tilde w>\beta_n$$

$$\boxed{\tilde w\mid\underline{y}\sim\text{Pareto}(\alpha_n,\beta_n)}\qquad\blacksquare$$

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
Resultado a probar @ PA @ \tilde w\mid\underline{y} @ \alpha_n @ \beta_n
Resultado a probar @ F @ \tilde z\mid\underline{y} @ 2 @ 2\alpha_n
:::

**Solución**

**Variable:** $y$: magnitud positiva, $y>0$. $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\sigma>0$

**Paso 1. Dist. fundamental:** $f(y\mid\sigma)=\dfrac y\sigma e^{-y^2/(2\sigma)}$

**Paso 2 (a). Verosimilitud:** se multiplican las $n$ y se quita $\prod y_i$, que no tiene σ.

$$L(\sigma\mid\underline{y})=\prod_{i=1}^n\frac{y_i}{\sigma}e^{-y_i^2/(2\sigma)}\propto\sigma^{-n}\exp\left\{-\frac{\sum y_i^2}{2\sigma}\right\}$$

**Paso 3. Dist. a priori:** $\sigma\sim\mathcal{GI}(\alpha,\beta)$, con núcleo $\sigma^{-(\alpha+1)}e^{-\beta/\sigma}$

**Paso 4 (b). Posterior = verosimilitud × priori.**

$$f(\sigma\mid\underline{y})\propto\sigma^{-(\alpha+n+1)}\exp\left\{-\frac{\beta+\frac12\sum y_i^2}{\sigma}\right\}$$

$$\boxed{\sigma\mid\underline{y}\sim\mathcal{GI}\left(\alpha_n=\alpha+n,\;\;\beta_n=\beta+\tfrac12\sum y_i^2\right)}$$

**Paso 5 (c). Predictiva, escenario: una observación nueva**, σ continuo:

$$f(\tilde y\mid\underline{y})=\int_0^\infty\frac{\tilde y}{\sigma}e^{-\tilde y^2/(2\sigma)}\cdot\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\sigma^{-(\alpha_n+1)}e^{-\beta_n/\sigma}\,d\sigma$$

$$=\tilde y\,\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\int_0^\infty\sigma^{-(\alpha_n+2)}e^{-(\tilde y^2/2+\beta_n)/\sigma}\,d\sigma$$

Adentro hay un núcleo gamma inversa:

$$\boxed{f(\tilde y\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}\,\tilde y}{(\tilde y^2/2+\beta_n)^{\alpha_n+1}},\qquad\tilde y>0}$$

**Paso 6 (d). Primer cambio de variable.** Con $\tilde w=\tilde y^2/2+\beta_n$ se tiene $d\tilde w=\tilde y\,d\tilde y$, así que $\dfrac{d\tilde y}{d\tilde w}=\dfrac1{\tilde y}$, y la $\tilde y$ se cancela:

$$f(\tilde w\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}},\qquad\tilde w>\beta_n\qquad\Rightarrow\qquad\tilde w\mid\underline{y}\sim\text{Pareto}(\alpha_n,\beta_n)\qquad\blacksquare$$

**Paso 7 (e). Segundo cambio de variable.** Con $\tilde z=\dfrac{\alpha_n}{2\beta_n}\tilde y^2$ se tiene $\tilde y^2/2=\beta_n\tilde z/\alpha_n$, y $\dfrac{d\tilde y}{d\tilde z}=\dfrac{\beta_n}{\alpha_n\tilde y}$:

$$f(\tilde z\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}}{\beta_n^{\alpha_n+1}(1+\tilde z/\alpha_n)^{\alpha_n+1}}\cdot\frac{\beta_n}{\alpha_n}=\left(1+\frac{2\tilde z}{2\alpha_n}\right)^{-(\alpha_n+1)}$$

Es la densidad $\boxed{\tilde z\mid\underline{y}\sim F(2,\,2\alpha_n)}\qquad\blacksquare$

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
A priori @ GI @ \theta @ \alpha @ \beta
Posterior @ GI @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
Resultado a probar @ F @ \tilde w\mid\underline{y} @ 2m @ 2\alpha_n
:::

**Solución**

**Variable:** $y$: amplitud de una señal, $y>0$. $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\theta>0$, con $m>\tfrac12$ conocido

**Paso 1. Dist. fundamental:** $f(y\mid\theta)=\dfrac{2m^m}{\Gamma(m)\theta^m}y^{2m-1}e^{-my^2/\theta}$

**Paso 2 (a). Verosimilitud:** se multiplican las $n$ y se quitan las constantes.

$$L(\theta\mid\underline{y})=\prod_{i=1}^n\frac{2m^m}{\Gamma(m)\theta^m}y_i^{2m-1}e^{-my_i^2/\theta}\propto\theta^{-nm}\exp\left\{-\frac{m\sum y_i^2}{\theta}\right\}$$

**Paso 3. Dist. a priori:** $\theta\sim\mathcal{GI}(\alpha,\beta)$, con núcleo $\theta^{-(\alpha+1)}e^{-\beta/\theta}$

**Paso 4 (b). Posterior = verosimilitud × priori.**

$$f(\theta\mid\underline{y})\propto\theta^{-(\alpha+nm+1)}\exp\left\{-\frac{\beta+m\sum y_i^2}{\theta}\right\}$$

$$\boxed{\theta\mid\underline{y}\sim\mathcal{GI}\left(\alpha_n=\alpha+nm,\;\;\beta_n=\beta+m\sum y_i^2\right)}$$

**Paso 5 (c). Predictiva, escenario: una observación nueva**, θ continuo:

$$f(\tilde y\mid\underline{y})=\frac{2m^m\tilde y^{2m-1}}{\Gamma(m)}\cdot\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\int_0^\infty\theta^{-(\alpha_n+m+1)}e^{-(m\tilde y^2+\beta_n)/\theta}\,d\theta$$

Adentro hay un núcleo $\mathcal{GI}(\alpha_n+m,\;m\tilde y^2+\beta_n)$:

$$\boxed{f(\tilde y\mid\underline{y})=\frac{2m^m\,\Gamma(\alpha_n+m)}{\Gamma(m)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\,\tilde y^{2m-1}}{(m\tilde y^2+\beta_n)^{\alpha_n+m}},\qquad\tilde y>0}$$

**Paso 6 (d). Cambio de variable.** Con $\tilde w=\dfrac{\alpha_n}{\beta_n}\tilde y^2$: $\;m\tilde y^2=m\beta_n\tilde w/\alpha_n$, $\dfrac{d\tilde y}{d\tilde w}=\dfrac{\beta_n}{2\alpha_n\tilde y}$ y $\tilde y^{2m-1}\dfrac{d\tilde y}{d\tilde w}=\dfrac12\left(\dfrac{\beta_n}{\alpha_n}\right)^m\tilde w^{m-1}$. Al reemplazar, los $\beta_n$ y el 2 se cancelan:

$$f(\tilde w\mid\underline{y})=\frac{\Gamma(\alpha_n+m)}{\Gamma(m)\Gamma(\alpha_n)}\left(\frac{2m}{2\alpha_n}\right)^m\tilde w^{m-1}\left(1+\frac{2m}{2\alpha_n}\tilde w\right)^{-(\alpha_n+m)}$$

$$\boxed{\tilde w\mid\underline{y}\sim F(2m,\,2\alpha_n)}\qquad\blacksquare$$

### 14. Pregunta 14: Poisson con exposición

> **Enunciado**
>
> Sean $y_1,y_2,\dots,y_n$ observaciones independientes tales que $y_i\mid\theta\sim\mathcal P(t_i\theta)$, donde los $t_i$ son valores positivos y conocidos de una variable explicativa $t$ y $\theta$ es el parámetro desconocido de interés. En epidemiología, el parámetro $\theta$ es llamado tasa y $t_i$ es llamado la exposición de la $i$-ésima unidad. Hallar la distribución posterior para $\theta$, considerando que su distribución a priori es $\mathcal G(\alpha,\beta)$.

:::dist
Fundamental @ P @ y_i\mid\theta @ t_i\theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha+\sum y_i @ \beta+\sum t_i
:::

**Solución**

**Variable:** $y_i$: número de eventos en la unidad $i$, con exposición $t_i$; $y_i\in\{0,1,2,\dots\}$. **Parámetro:** $\theta>0$, tasa

**Paso 1. Dist. fundamental:** $y_i\mid\theta\sim\mathcal P(t_i\theta)$. Cada unidad tiene su propia media $t_i\theta$.

$$f(y_i\mid\theta)=\frac{(t_i\theta)^{y_i}e^{-t_i\theta}}{y_i!}$$

**Paso 2. Verosimilitud:** se multiplican las $n$; se suman los exponentes y se quita lo que no tiene θ.

$$L(\theta\mid\underline{y})=\prod_{i=1}^n\frac{(t_i\theta)^{y_i}e^{-t_i\theta}}{y_i!}\propto\theta^{\sum y_i}e^{-\theta\sum t_i}$$

**Paso 3. Dist. a priori:** $\theta\sim\mathcal G(\alpha,\beta)$, con núcleo $\theta^{\alpha-1}e^{-\beta\theta}$

**Paso 4. Posterior = verosimilitud × priori.**

$$f(\theta\mid\underline{y})\propto\theta^{\sum y_i}e^{-\theta\sum t_i}\cdot\theta^{\alpha-1}e^{-\beta\theta}=\theta^{\alpha+\sum y_i-1}e^{-(\beta+\sum t_i)\theta}$$

$$\boxed{\theta\mid\underline{y}\sim\mathcal G\left(\alpha+\sum y_i,\;\;\beta+\sum t_i\right)}$$

### 15. Pregunta 15: binomial con tamaños distintos

> **Enunciado**
>
> Sean $y_1,y_2,\dots,y_n$ observaciones independientes tales que $y_i\mid\theta\sim\mathcal{BI}(N_i,\theta)$, donde los $N_i$ son valores conocidos y $\theta$ es el parámetro desconocido de interés. Hallar la distribución posterior para $\theta$, considerando que su distribución a priori es $\mathcal{BE}(\alpha,\beta)$.

:::dist
Fundamental @ BI @ y_i\mid\theta @ N_i @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
:::

**Solución**

**Variable:** $y_i$: número de éxitos en $N_i$ ensayos; $y_i\in\{0,1,\dots,N_i\}$. **Parámetro:** $0\le\theta\le1$

**Paso 1. Dist. fundamental:** $y_i\mid\theta\sim\mathcal{BI}(N_i,\theta)$

$$f(y_i\mid\theta)=\binom{N_i}{y_i}\theta^{y_i}(1-\theta)^{N_i-y_i}$$

**Paso 2. Verosimilitud:** se multiplican las $n$ y se quitan los combinatorios.

$$L(\theta\mid\underline{y})=\prod_{i=1}^n\binom{N_i}{y_i}\theta^{y_i}(1-\theta)^{N_i-y_i}\propto\theta^{\sum y_i}(1-\theta)^{\sum(N_i-y_i)}$$

**Paso 3. Dist. a priori:** $\theta\sim\mathcal{BE}(\alpha,\beta)$, con núcleo $\theta^{\alpha-1}(1-\theta)^{\beta-1}$

**Paso 4. Posterior = verosimilitud × priori.**

$$f(\theta\mid\underline{y})\propto\theta^{\alpha+\sum y_i-1}(1-\theta)^{\beta+\sum(N_i-y_i)-1}$$

$$\boxed{\theta\mid\underline{y}\sim\mathcal{BE}\left(\alpha+\sum y_i,\;\;\beta+\sum(N_i-y_i)\right)}$$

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
Resultado a probar @ T @ \tilde y\mid\underline{y} @ 2\alpha_n @ \theta @ \sqrt{\beta_n/\alpha_n}
:::

**Solución**

**Variable:** $y$: medición, $y\in\mathbb R$. $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\sigma^2>0$, con la media $\theta$ conocida

**Paso 1. Dist. fundamental:** $y\mid\sigma^2\sim\mathcal N(\theta,\sigma^2)$

$$f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}e^{-(y-\theta)^2/(2\sigma^2)}$$

**Paso 2. Verosimilitud:** se multiplican las $n$.

$$L(\sigma^2\mid\underline{y})=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}e^{-(y_i-\theta)^2/(2\sigma^2)}\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}$$

**Paso 3. Dist. a priori:** $\sigma^2\sim\mathcal{GI}(\alpha,\beta)$, con núcleo $(\sigma^2)^{-(\alpha+1)}e^{-\beta/\sigma^2}$

**Paso 4 (a). Posterior = verosimilitud × priori.**

$$f(\sigma^2\mid\underline{y})\propto(\sigma^2)^{-(\alpha+n/2+1)}\exp\left\{-\frac{\beta+\frac12\sum(y_i-\theta)^2}{\sigma^2}\right\}$$

$$\boxed{\sigma^2\mid\underline{y}\sim\mathcal{GI}\left(\alpha_n=\alpha+\tfrac n2,\;\;\beta_n=\beta+\tfrac12\sum(y_i-\theta)^2\right)}\qquad\blacksquare$$

**Paso 5 (b). Predictiva, escenario: una observación nueva** $\tilde y=\tilde y_i$:

$$f(\tilde y\mid\underline{y})=\int_0^\infty\frac{e^{-(\tilde y-\theta)^2/(2\sigma^2)}}{\sqrt{2\pi\sigma^2}}\cdot\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}(\sigma^2)^{-(\alpha_n+1)}e^{-\beta_n/\sigma^2}\,d\sigma^2$$

Fuera las constantes, y adentro se juntan bases:

$$=\frac{\beta_n^{\alpha_n}}{\sqrt{2\pi}\,\Gamma(\alpha_n)}\int_0^\infty(\sigma^2)^{-(\alpha_n+\frac12+1)}\exp\left\{-\frac{\beta_n+(\tilde y-\theta)^2/2}{\sigma^2}\right\}d\sigma^2$$

Adentro hay un núcleo gamma inversa:

$$f(\tilde y\mid\underline{y})=\frac{\Gamma(\alpha_n+\frac12)}{\sqrt{2\pi}\,\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}}{\left(\beta_n+(\tilde y-\theta)^2/2\right)^{\alpha_n+1/2}}$$

Falta darle forma de $t$. Se saca $\beta_n$ del paréntesis y se llama $\nu=2\alpha_n$, $s^2=\beta_n/\alpha_n$ (así $2\beta_n=\nu s^2$):

$$f(\tilde y\mid\underline{y})=\frac{\Gamma(\frac{\nu+1}{2})}{\Gamma(\frac\nu2)\sqrt{\nu\pi}\,s}\left(1+\frac{(\tilde y-\theta)^2}{\nu s^2}\right)^{-(\nu+1)/2}$$

$$\boxed{\tilde y\mid\underline{y}\sim\mathcal T_{2\alpha_n}\left(\theta,\;\frac{\beta_n}{\alpha_n}\right)}\qquad\blacksquare$$

**Paso 6 (c). Predictiva, escenario: la suma** $\tilde y=\sum_{i=1}^m\tilde y_i$. **Cambia la fundamental:** la suma de $m$ normales independientes es normal, con medias y varianzas sumadas.

$$\tilde y\mid\sigma^2\sim\mathcal N(m\theta,\;m\sigma^2)$$

Se repite el paso 5 con media $m\theta$ y varianza $m\sigma^2$:

$$\boxed{\tilde y\mid\underline{y}\sim\mathcal T_{2\alpha_n}\left(m\theta,\;\frac{m\beta_n}{\alpha_n}\right)}\qquad\blacksquare$$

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
> $$f(\tilde y\mid\underline{y})=\frac{\alpha_n}{(\alpha_n+1)\beta_n}I_{(0,\beta_n)}(\tilde y)+\frac{\alpha_n\beta_n^{\alpha_n}}{(\alpha_n+1)\tilde y^{\alpha_n+1}}I_{(\beta_n,\infty)}(\tilde y)$$
>
> **c.** Probar que la distribución marginal para $y$ es:
>
> $$f(y)=\frac{\alpha}{(\alpha+1)\beta}I_{(0,\beta)}(y)+\frac{\alpha\beta^\alpha}{(\alpha+1)y^{\alpha+1}}I_{(\beta,\infty)}(y)$$

:::dist
Fundamental @ U @ y\mid\theta @ 0 @ \theta
A priori @ PA @ \theta @ \alpha @ \beta
Posterior @ PA @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
:::

**Solución**

**Variable:** $y$: valor entre cero y un máximo desconocido, $0<y<\theta$. $\underline{y}=(y_1,\dots,y_n)$. **Parámetro:** $\theta>0$

**Paso 1. Dist. fundamental:** $f(y\mid\theta)=\dfrac1\theta\,I_{(0,\theta)}(y)$. El indicador vale 1 si $0<y<\theta$ y 0 si no.

**Paso 2. Verosimilitud:** se multiplican las $n$. Todos los indicadores valen 1 solo si **todas** las observaciones son menores que θ, o sea si el máximo $\omega_n$ lo es:

$$L(\theta\mid\underline{y})=\theta^{-n}\,I_{(\omega_n,\infty)}(\theta),\qquad\omega_n=\max\{y_1,\dots,y_n\}$$

**Paso 3. Dist. a priori:** $f(\theta)=\dfrac{\alpha\beta^\alpha}{\theta^{\alpha+1}}\,I_{(\beta,\infty)}(\theta)$

**Paso 4 (a). Posterior = verosimilitud × priori.**

$$f(\theta\mid\underline{y})\propto\theta^{-(\alpha+n+1)}\,I_{(\omega_n,\infty)}(\theta)\,I_{(\beta,\infty)}(\theta)$$

Los dos indicadores juntos exigen $\theta>\max\{\beta,\omega_n\}$. Es el núcleo de una Pareto:

$$\boxed{\theta\mid\underline{y}\sim\text{Pareto}\left(\alpha_n=\alpha+n,\;\beta_n=\max\{\beta,\omega_n\}\right)}\qquad\blacksquare$$

**Paso 5 (b). Predictiva, escenario: una observación nueva**, θ continuo:

$$f(\tilde y\mid\underline{y})=\int f(\tilde y\mid\theta)\,f(\theta\mid\underline{y})\,d\theta$$

Hay que integrar solo donde las dos densidades no son cero: $\theta>\beta_n$ (posterior) **y** $\theta>\tilde y$ (fundamental).

$$f(\tilde y\mid\underline{y})=\int_{\max\{\beta_n,\tilde y\}}^\infty\frac1\theta\cdot\frac{\alpha_n\beta_n^{\alpha_n}}{\theta^{\alpha_n+1}}\,d\theta=\frac{\alpha_n\beta_n^{\alpha_n}}{(\alpha_n+1)\,\max\{\beta_n,\tilde y\}^{\alpha_n+1}}$$

El límite inferior depende de cuál sea mayor:

- Si $0<\tilde y<\beta_n$, el límite es $\beta_n$ y queda $\dfrac{\alpha_n}{(\alpha_n+1)\beta_n}$
- Si $\tilde y>\beta_n$, el límite es $\tilde y$ y queda $\dfrac{\alpha_n\beta_n^{\alpha_n}}{(\alpha_n+1)\,\tilde y^{\alpha_n+1}}$

$$\boxed{f(\tilde y\mid\underline{y})=\frac{\alpha_n}{(\alpha_n+1)\beta_n}I_{(0,\beta_n)}(\tilde y)+\frac{\alpha_n\beta_n^{\alpha_n}}{(\alpha_n+1)\tilde y^{\alpha_n+1}}I_{(\beta_n,\infty)}(\tilde y)}\qquad\blacksquare$$

**Paso 6 (c). Marginal.** Es la misma integral, pero antes de ver datos: se usa la priori en lugar de la posterior, es decir $\alpha$ y $\beta$.

$$\boxed{f(y)=\frac{\alpha}{(\alpha+1)\beta}I_{(0,\beta)}(y)+\frac{\alpha\beta^\alpha}{(\alpha+1)y^{\alpha+1}}I_{(\beta,\infty)}(y)}\qquad\blacksquare$$

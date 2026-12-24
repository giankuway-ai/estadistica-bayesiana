# Modelos multiparamétricos: práctica resuelta

## Práctica Dirigida 3 resuelta

### 1. Pregunta 1: funciones gamma, digamma y trigamma

> **Enunciado**
>
> Con $\Gamma(\alpha)=\int_0^\infty t^{\alpha-1}e^{-t}dt$, $\text{digamma}(\alpha)=\dfrac{d\log\Gamma(\alpha)}{d\alpha}$ y $\text{trigamma}(\alpha)=\dfrac{d^2\log\Gamma(\alpha)}{d\alpha^2}$, calcular en R: **a.** $\Gamma(3.2)$ **b.** $\Gamma'(3.2)$ **c.** $\Gamma''(3.2)$

:::dist
= Del enunciado @ \Gamma(\alpha)=\int_0^\infty t^{\alpha-1}e^{-t}dt,\quad\text{digamma}=\frac{d\log\Gamma}{d\alpha},\quad\text{trigamma}=\frac{d^2\log\Gamma}{d\alpha^2}
~ El profesor no dio código para este tema: las funciones las nombra el enunciado de la práctica.
:::

> **💡 Pistas**
>
> - R trae gamma, digamma y trigamma, pero no las derivadas de Γ.
> - Despeja Γ′ de la definición de digamma.
> - Despeja Γ″ de la definición de trigamma.

**Solución**

**Variable:** no hay muestra; son funciones que aparecen en las prioris de Jeffreys (preguntas 2 y 3).

:::paso n Paso (a). Γ
? el valor de la función.
```r
gamma(3.2)
#> [1] 2.423965
```
```python
from scipy.special import gamma, digamma, polygamma
print(gamma(3.2).round(6))
#> 2.423965
```
:::

:::paso n Paso (b). Primera derivada
? llegar a $\Gamma'$ con lo que R sí calcula.
+ Partimos de la definición
$$\text{digamma}(\alpha)=\frac{\Gamma'(\alpha)}{\Gamma(\alpha)}$$
+ Despejamos
$$\boxed{\Gamma'(\alpha)=\Gamma(\alpha)\,\text{digamma}(\alpha)}$$
```r
gamma(3.2)*digamma(3.2)
#> [1] 2.421151
```
```python
print((gamma(3.2)*digamma(3.2)).round(6))
#> 2.421151
```
:::

:::paso n Paso (c). Segunda derivada
? llegar a $\Gamma''$.
+ Partimos de la definición
$$\text{trigamma}(\alpha)=\frac{\Gamma''(\alpha)\Gamma(\alpha)-\Gamma'(\alpha)^2}{\Gamma(\alpha)^2}=\frac{\Gamma''(\alpha)}{\Gamma(\alpha)}-\text{digamma}(\alpha)^2$$
+ Despejamos
$$\boxed{\Gamma''(\alpha)=\Gamma(\alpha)\left[\text{trigamma}(\alpha)+\text{digamma}(\alpha)^2\right]}$$
```r
gamma(3.2)*(trigamma(3.2) + digamma(3.2)^2)
#> [1] 3.30629
```
```python
print((gamma(3.2)*(polygamma(1, 3.2) + digamma(3.2)**2)).round(6))   # polygamma(1, ·) es la trigamma
#> 3.30629
```
:::

### 2. Pregunta 2: Jeffreys considerando independencia

> **Enunciado**
>
> Determinar la priori no informativa de Jeffreys para el vector de parámetros, **considerando independencia**:
>
> **a.** Normal$(\mu,\sigma^2)$ **b.** Gamma$(\alpha,\beta)$ **c.** Gamma inversa$(\alpha,\beta)$

:::dist
= Con independencia @ f(\underline\theta)=\prod_i f_i(\theta_i),\quad f_i(\theta_i)\propto J(\theta_i)^{1/2}
Fundamental @ N @ y\mid\mu,\sigma^2 @ \mu @ \sigma^2
Fundamental @ G @ y\mid\alpha,\beta @ \alpha @ \beta
Fundamental @ GI @ y\mid\alpha,\beta @ \alpha @ \beta
~ El profesor no dio código para este tema: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - Con independencia no hay matriz: una Jeffreys por parámetro, con los demás fijos.
> - Al final se multiplican.
> - En Gamma aparece trigamma(α).

**Solución**

**Variable:** $y$ continua: $y\in\mathbb R$ en la normal, $y>0$ en las gamma.

:::paso f (a) Normal. Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f=\frac{1}{\sqrt{2\pi\phi}}e^{-(y-\mu)^2/(2\phi)}}$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=\text{cte}-\tfrac12\log\phi-\frac{(y-\mu)^2}{2\phi}}$$
+ $\phi=\sigma^2$
:::

:::paso a (a) Normal. Jeffreys de $\mu$, con $\phi$ fijo
? $\ap{f(\mu)\propto J(\mu)^{1/2}}$.
+ Primera y segunda derivada
$$\frac{\partial\log f}{\partial\mu}=\frac{y-\mu}{\phi},\qquad\frac{\partial^2\log f}{\partial\mu^2}=-\frac1\phi$$
+ Menos la esperanza (no hay $y$)
$$J(\mu)=\frac1\phi$$
+ $\phi$ es constante para $\mu$: se tacha
$$\ap{f(\mu)\propto1}$$
:::

:::paso a (a) Normal. Jeffreys de $\phi$, con $\mu$ fijo
? $\ap{f(\phi)\propto J(\phi)^{1/2}}$.
+ Primera y segunda derivada
$$\frac{\partial\log f}{\partial\phi}=-\frac1{2\phi}+\frac{(y-\mu)^2}{2\phi^2},\qquad\frac{\partial^2\log f}{\partial\phi^2}=\frac1{2\phi^2}-\frac{(y-\mu)^2}{\phi^3}$$
+ Menos la esperanza, con $E[(y-\mu)^2]=\phi$
$$J(\phi)=-\frac1{2\phi^2}+\frac{\phi}{\phi^3}=\frac1{2\phi^2}$$
+ Raíz, sin la constante
$$\ap{f(\phi)\propto\phi^{-1}}$$
:::

:::paso a (a) Normal. Juntar
? el producto de las dos.
+ Con independencia. Queda
$$\boxed{\ap{f(\mu,\sigma^2)\propto1\cdot\frac{1}{\sigma^2}=\sigma^{-2}}}$$
+ **Impropia.** No coincide con la de la matriz ($\sigma^{-3}$, pregunta 3)
:::

:::paso f (b) Gamma. Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f(y\mid\alpha,\beta)=\frac{\beta^\alpha}{\Gamma(\alpha)}y^{\alpha-1}e^{-\beta y}}$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=\alpha\log\beta-\log\Gamma(\alpha)+(\alpha-1)\log y-\beta y}$$
+ Dominio: $y>0$, $\alpha>0$, $\beta>0$
:::

:::paso a (b) Gamma. Jeffreys de $\alpha$, con $\beta$ fijo
? $\ap{f(\alpha)\propto J(\alpha)^{1/2}}$.
+ Primera y segunda derivada
$$\frac{\partial\log f}{\partial\alpha}=\log\beta-\text{digamma}(\alpha)+\log y,\qquad\frac{\partial^2\log f}{\partial\alpha^2}=-\text{trigamma}(\alpha)$$
+ Menos la esperanza (no hay $y$). Queda
$$J(\alpha)=\text{trigamma}(\alpha)\;\Rightarrow\;\ap{f(\alpha)\propto\text{trigamma}(\alpha)^{1/2}}$$
:::

:::paso a (b) Gamma. Jeffreys de $\beta$, con $\alpha$ fijo
? $\ap{f(\beta)\propto J(\beta)^{1/2}}$.
+ Primera y segunda derivada
$$\frac{\partial\log f}{\partial\beta}=\frac{\alpha}{\beta}-y,\qquad\frac{\partial^2\log f}{\partial\beta^2}=-\frac{\alpha}{\beta^2}$$
+ Menos la esperanza
$$J(\beta)=\frac{\alpha}{\beta^2}$$
+ $\alpha$ es constante para $\beta$: se tacha
$$\ap{f(\beta)\propto\beta^{-1}}$$
:::

:::paso a (b) Gamma. Juntar
? el producto de las dos.
+ Con independencia. Queda
$$\boxed{\ap{f(\alpha,\beta)\propto\text{trigamma}(\alpha)^{1/2}\,\beta^{-1}}}$$
+ **Impropia**, por el factor $\beta^{-1}$
:::

:::paso f (c) Gamma inversa. Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f(y\mid\alpha,\beta)=\frac{\beta^\alpha}{\Gamma(\alpha)}y^{-(\alpha+1)}e^{-\beta/y}}$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=\alpha\log\beta-\log\Gamma(\alpha)-(\alpha+1)\log y-\frac{\beta}{y}}$$
+ Dominio: $y>0$, $\alpha>0$, $\beta>0$
:::

:::paso a (c) Gamma inversa. Jeffreys de $\alpha$, con $\beta$ fijo
? $\ap{f(\alpha)\propto J(\alpha)^{1/2}}$.
+ Primera y segunda derivada
$$\frac{\partial\log f}{\partial\alpha}=\log\beta-\text{digamma}(\alpha)-\log y,\qquad\frac{\partial^2\log f}{\partial\alpha^2}=-\text{trigamma}(\alpha)$$
+ Menos la esperanza (no hay $y$). Queda
$$J(\alpha)=\text{trigamma}(\alpha)\;\Rightarrow\;\ap{f(\alpha)\propto\text{trigamma}(\alpha)^{1/2}}$$
:::

:::paso a (c) Gamma inversa. Jeffreys de $\beta$, con $\alpha$ fijo
? $\ap{f(\beta)\propto J(\beta)^{1/2}}$.
+ Primera y segunda derivada
$$\frac{\partial\log f}{\partial\beta}=\frac{\alpha}{\beta}-\frac1y,\qquad\frac{\partial^2\log f}{\partial\beta^2}=-\frac{\alpha}{\beta^2}$$
+ Menos la esperanza
$$J(\beta)=\frac{\alpha}{\beta^2}$$
+ $\alpha$ es constante para $\beta$: se tacha
$$\ap{f(\beta)\propto\beta^{-1}}$$
:::

:::paso a (c) Gamma inversa. Juntar
? el producto de las dos.
+ Con independencia. Queda
$$\boxed{\ap{f(\alpha,\beta)\propto\text{trigamma}(\alpha)^{1/2}\,\beta^{-1}}}$$
+ **Impropia**, por el factor $\beta^{-1}$
:::

```python
# Comprobación con álgebra: la solución es la de arriba
import sympy as sp
y, a, b, f = sp.symbols("y alpha beta phi", positive=True)   # f = sigma2
mu, x = sp.symbols("mu x", real=True)
# J de un parámetro = menos la esperanza de la segunda derivada (el otro parámetro queda fijo)
def J(dens, p, var, inf):
    d2 = sp.expand(sp.diff(sp.expand_log(sp.log(dens), force=True), p, 2))
    return sp.simplify(-sp.integrate(sp.expand(d2 * dens), (var, inf, sp.oo)))
normal = sp.exp(-(x - mu)**2 / (2*f)) / sp.sqrt(2*sp.pi*f)
gama = b**a / sp.gamma(a) * y**(a - 1) * sp.exp(-b*y)
ginv = b**a / sp.gamma(a) * y**(-a - 1) * sp.exp(-b/y)
# la priori es la raíz del producto de las dos J; polygamma(1, alpha) es trigamma(alpha)
print("a.", J(normal, mu, x, -sp.oo), "y", J(normal, f, x, -sp.oo))
print("b.", J(gama, a, y, 0), "y", J(gama, b, y, 0))
print("c.", J(ginv, a, y, 0), "y", J(ginv, b, y, 0))
#> a. 1/phi y 1/(2*phi**2)
#> b. polygamma(1, alpha) y alpha/beta**2
#> c. polygamma(1, alpha) y alpha/beta**2
```

### 3. Pregunta 3: Jeffreys multiparamétrica (matriz de información)

> **Enunciado**
>
> Determinar la priori no informativa de Jeffreys para el vector de parámetros:
>
> **a.** Normal$(\mu,\sigma^2)$ **b.** Gamma$(\alpha,\beta)$ **c.** Gamma inversa$(\alpha,\beta)$ **d.** Lognormal$(\mu,\sigma^2)$. Sugerencia: si $w=\log y-\mu$, entonces $w\mid\sigma^2\sim\mathcal N(0,\sigma^2)$.

:::dist
= Jeffreys multiparamétrica @ f(\underline\theta)\propto|\det J(\underline\theta)|^{1/2},\qquad J_{ij}=-E\left[\frac{\partial^2\log f(y\mid\underline\theta)}{\partial\theta_i\,\partial\theta_j}\,\Big|\,\underline\theta\right]
Fundamental @ N @ y\mid\mu,\sigma^2 @ \mu @ \sigma^2
Fundamental @ G @ y\mid\alpha,\beta @ \alpha @ \beta
Fundamental @ GI @ y\mid\alpha,\beta @ \alpha @ \beta
= Lognormal (tabla de Gelman) @ \begin{gathered}f(y\mid\mu,\sigma^2)=\frac{1}{y\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(\log y-\mu)^2}{2\sigma^2}\right\}\\y>0\end{gathered}
~ El profesor no dio código para este tema: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - Ahora sí se arma la matriz J y se usa su determinante.
> - J12 es la derivada cruzada: en la normal su esperanza es cero.
> - La lognormal se reduce a la normal con el cambio w.

**Solución**

**Variable:** $y$ continua: $y\in\mathbb R$ (normal), $y>0$ (las demás). **Receta:** $\fu{f(y\mid\underline\theta)}\to\log f\to$ derivadas $\to J_{ij}=-E[\cdot]\to\ap{f(\underline\theta)\propto|\det J|^{1/2}}$

:::paso f (a) Normal. Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f(y\mid\mu,\phi)=\frac{1}{\sqrt{2\pi\phi}}\exp\left\{-\frac{(y-\mu)^2}{2\phi}\right\}}$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=-\tfrac12\log(2\pi)-\tfrac12\log\phi-\frac{(y-\mu)^2}{2\phi}}$$
+ Dominio: $y\in\mathbb R$, $\mu\in\mathbb R$, $\phi=\sigma^2>0$. Se usa $\phi$ para derivar sin confundirse con el cuadrado
:::

:::paso a (a) Normal. Derivadas
? las primeras y las segundas, incluida la cruzada.
+ Primera respecto de $\mu$ (regla de la cadena: baja el 2 y sale un $-1$)
$$\frac{\partial\log f}{\partial\mu}=-\frac{2(y-\mu)(-1)}{2\phi}=\frac{(y-\mu)}{\phi}$$
+ Primera respecto de $\phi$ (la derivada de $1/\phi$ es $-1/\phi^2$)
$$\frac{\partial\log f}{\partial\phi}=-\frac{1}{2\phi}+\frac{(y-\mu)^2}{2\phi^2}$$
+ Segunda respecto de $\mu$
$$\frac{\partial^2\log f}{\partial\mu^2}=-\frac1\phi$$
+ Segunda respecto de $\phi$
$$\frac{\partial^2\log f}{\partial\phi^2}=\frac{1}{2\phi^2}-\frac{(y-\mu)^2}{\phi^3}$$
+ Cruzada: se deriva la de $\mu$ respecto de $\phi$
$$\frac{\partial^2\log f}{\partial\mu\,\partial\phi}=-\frac{(y-\mu)}{\phi^2}$$
:::

:::paso a (a) Normal. Información: menos la esperanza
? cada elemento de $J$. Los datos se promedian; los parámetros son constantes.
+ Esperanzas que hacen falta: $E[(y-\mu)]=0$ y $E[(y-\mu)^2]=\text{Var}={\phi}$
+ $J_{11}$: no hay $y$, la esperanza no cambia nada
$$J_{11}=-E\left[-\tfrac1\phi\right]=\frac1\phi$$
+ $J_{22}$
$$J_{22}=-\frac{1}{2\phi^2}+\frac{E[(y-\mu)^2]}{\phi^3}=-\frac{1}{2\phi^2}+\frac{\cancel{\phi}}{\phi^{\cancel{3}\,2}}=\frac{1}{2\phi^2}$$
+ $J_{12}=J_{21}$
$$J_{12}=\frac{E[(y-\mu)]}{\phi^2}=0$$
:::

:::paso a (a) Normal. Matriz, determinante y priori
? $\ap{f\propto|\det J|^{1/2}}$.
+ Armamos la matriz
$$J=\begin{bmatrix}1/\phi&0\\0&1/(2\phi^2)\end{bmatrix}$$
+ Determinante de una diagonal: el producto
$$\det J=\frac1\phi\cdot\frac{1}{2\phi^2}=\frac{1}{2\phi^3}$$
+ Raíz, y se tacha la constante $\sqrt{2}$
$$\boxed{\ap{f(\mu,\sigma^2)\propto(\sigma^2)^{-3/2}=\sigma^{-3}}}$$
+ **Impropia:** $\int_{-\infty}^{\infty}d\mu=\infty$, no integra a una constante
:::

:::paso f (b) Gamma. Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f(y\mid\alpha,\beta)=\frac{\beta^\alpha}{\Gamma(\alpha)}y^{\alpha-1}e^{-\beta y}}$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=\alpha\log\beta-\log\Gamma(\alpha)+(\alpha-1)\log y-\beta y}$$
+ Dominio: $y>0$, $\alpha>0$, $\beta>0$
:::

:::paso a (b) Gamma. Derivadas
? las primeras y las segundas, incluida la cruzada.
+ Primera respecto de $\alpha$. La derivada de $\log\Gamma(\alpha)$ es, por definición, $\text{digamma}(\alpha)$
$$\frac{\partial\log f}{\partial\alpha}=\log\beta-\text{digamma}(\alpha)+\log y$$
+ Primera respecto de $\beta$
$$\frac{\partial\log f}{\partial\beta}=\frac{\alpha}{\beta}-y$$
+ Segunda respecto de $\alpha$. La derivada de digamma es trigamma
$$\frac{\partial^2\log f}{\partial\alpha^2}=-\text{trigamma}(\alpha)$$
+ Segunda respecto de $\beta$
$$\frac{\partial^2\log f}{\partial\beta^2}=-\frac{\alpha}{\beta^2}$$
+ Cruzada: la de $\alpha$ se deriva respecto de $\beta$
$$\frac{\partial^2\log f}{\partial\alpha\,\partial\beta}=\frac1\beta$$
:::

:::paso a (b) Gamma. Información: menos la esperanza
? cada elemento de $J$.
+ Ninguna segunda derivada tiene $y$: la esperanza de una constante es la misma constante. Solo cambia el signo
+ Queda
$$J_{11}=\text{trigamma}(\alpha),\qquad J_{22}=\frac{\alpha}{\beta^2},\qquad J_{12}=J_{21}=-\frac1\beta$$
:::

:::paso a (b) Gamma. Matriz, determinante y priori
? $\ap{f\propto|\det J|^{1/2}}$.
+ Armamos la matriz
$$J=\begin{bmatrix}\text{trigamma}(\alpha)&-1/\beta\\-1/\beta&\alpha/\beta^2\end{bmatrix}$$
+ Determinante $2\times2$: diagonal principal menos la otra
$$\det J=\text{trigamma}(\alpha)\frac{\alpha}{\beta^2}-\left(-\frac1\beta\right)^2=\frac{\alpha\,\text{trigamma}(\alpha)-1}{\beta^2}$$
+ Raíz. Existe porque $\alpha\,\text{trigamma}(\alpha)>1$: $\text{trigamma}(\alpha)=\sum_{k\ge0}\frac{1}{(\alpha+k)^2}>\int_\alpha^\infty\frac{dx}{x^2}=\frac1\alpha$
$$\boxed{\ap{f(\alpha,\beta)\propto\left[\alpha\,\text{trigamma}(\alpha)-1\right]^{1/2}\beta^{-1}}}$$
+ **Impropia:** $\int_0^\infty\beta^{-1}d\beta=\infty$
:::

:::paso f (c) Gamma inversa. Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f(y\mid\alpha,\beta)=\frac{\beta^\alpha}{\Gamma(\alpha)}y^{-(\alpha+1)}e^{-\beta/y}}$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=\alpha\log\beta-\log\Gamma(\alpha)-(\alpha+1)\log y-\frac{\beta}{y}}$$
+ Dominio: $y>0$, $\alpha>0$, $\beta>0$
:::

:::paso a (c) Gamma inversa. Derivadas
? las primeras y las segundas, incluida la cruzada.
+ Primera respecto de $\alpha$. La derivada de $\log\Gamma(\alpha)$ es, por definición, $\text{digamma}(\alpha)$
$$\frac{\partial\log f}{\partial\alpha}=\log\beta-\text{digamma}(\alpha)-\log y$$
+ Primera respecto de $\beta$
$$\frac{\partial\log f}{\partial\beta}=\frac{\alpha}{\beta}-\frac1y$$
+ Segunda respecto de $\alpha$. La derivada de digamma es trigamma
$$\frac{\partial^2\log f}{\partial\alpha^2}=-\text{trigamma}(\alpha)$$
+ Segunda respecto de $\beta$
$$\frac{\partial^2\log f}{\partial\beta^2}=-\frac{\alpha}{\beta^2}$$
+ Cruzada: la de $\alpha$ se deriva respecto de $\beta$
$$\frac{\partial^2\log f}{\partial\alpha\,\partial\beta}=\frac1\beta$$
:::

:::paso a (c) Gamma inversa. Información: menos la esperanza
? cada elemento de $J$.
+ Ninguna segunda derivada tiene $y$: la esperanza de una constante es la misma constante. Solo cambia el signo
+ Queda
$$J_{11}=\text{trigamma}(\alpha),\qquad J_{22}=\frac{\alpha}{\beta^2},\qquad J_{12}=J_{21}=-\frac1\beta$$
:::

:::paso a (c) Gamma inversa. Matriz, determinante y priori
? $\ap{f\propto|\det J|^{1/2}}$.
+ Armamos la matriz
$$J=\begin{bmatrix}\text{trigamma}(\alpha)&-1/\beta\\-1/\beta&\alpha/\beta^2\end{bmatrix}$$
+ Determinante $2\times2$: diagonal principal menos la otra
$$\det J=\text{trigamma}(\alpha)\frac{\alpha}{\beta^2}-\left(-\frac1\beta\right)^2=\frac{\alpha\,\text{trigamma}(\alpha)-1}{\beta^2}$$
+ Raíz. Existe porque $\alpha\,\text{trigamma}(\alpha)>1$: $\text{trigamma}(\alpha)=\sum_{k\ge0}\frac{1}{(\alpha+k)^2}>\int_\alpha^\infty\frac{dx}{x^2}=\frac1\alpha$
$$\boxed{\ap{f(\alpha,\beta)\propto\left[\alpha\,\text{trigamma}(\alpha)-1\right]^{1/2}\beta^{-1}}}$$
+ **Impropia:** $\int_0^\infty\beta^{-1}d\beta=\infty$
:::

:::paso f (d) Lognormal. Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f(y\mid\mu,\phi)=\frac{1}{y\sqrt{2\pi\phi}}\exp\left\{-\frac{(\log y-\mu)^2}{2\phi}\right\}}$$
+ Para las esperanzas usamos $w=\log y-\mu$. Se despeja $y=e^{w+\mu}$; el jacobiano es $e^{w+\mu}=y$ y se cancela con $\tfrac1y$
$$\fu{f(w\mid\phi)=\frac{1}{\sqrt{2\pi\phi}}e^{-w^2/(2\phi)}}\;\Rightarrow\;w\sim\mathcal N(0,\phi)$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=-\tfrac12\log(2\pi)-\log y-\tfrac12\log\phi-\frac{(\log y-\mu)^2}{2\phi}}$$
+ Dominio: $y>0$ y $\mu\in\mathbb R$, $\phi=\sigma^2>0$
:::

:::paso a (d) Lognormal. Derivadas
? las primeras y las segundas, incluida la cruzada.
+ Primera respecto de $\mu$ (regla de la cadena: baja el 2 y sale un $-1$)
$$\frac{\partial\log f}{\partial\mu}=-\frac{2(\log y-\mu)(-1)}{2\phi}=\frac{(\log y-\mu)}{\phi}$$
+ Primera respecto de $\phi$ (la derivada de $1/\phi$ es $-1/\phi^2$)
$$\frac{\partial\log f}{\partial\phi}=-\frac{1}{2\phi}+\frac{(\log y-\mu)^2}{2\phi^2}$$
+ Segunda respecto de $\mu$
$$\frac{\partial^2\log f}{\partial\mu^2}=-\frac1\phi$$
+ Segunda respecto de $\phi$
$$\frac{\partial^2\log f}{\partial\phi^2}=\frac{1}{2\phi^2}-\frac{(\log y-\mu)^2}{\phi^3}$$
+ Cruzada: se deriva la de $\mu$ respecto de $\phi$
$$\frac{\partial^2\log f}{\partial\mu\,\partial\phi}=-\frac{(\log y-\mu)}{\phi^2}$$
:::

:::paso a (d) Lognormal. Información: menos la esperanza
? cada elemento de $J$. Los datos se promedian; los parámetros son constantes.
+ Esperanzas que hacen falta: $E[w]=0$ y $E[w^2]=\text{Var}={\phi}$
+ $J_{11}$: no hay $y$, la esperanza no cambia nada
$$J_{11}=-E\left[-\tfrac1\phi\right]=\frac1\phi$$
+ $J_{22}$
$$J_{22}=-\frac{1}{2\phi^2}+\frac{E[w^2]}{\phi^3}=-\frac{1}{2\phi^2}+\frac{\cancel{\phi}}{\phi^{\cancel{3}\,2}}=\frac{1}{2\phi^2}$$
+ $J_{12}=J_{21}$
$$J_{12}=\frac{E[w]}{\phi^2}=0$$
:::

:::paso a (d) Lognormal. Matriz, determinante y priori
? $\ap{f\propto|\det J|^{1/2}}$.
+ Armamos la matriz
$$J=\begin{bmatrix}1/\phi&0\\0&1/(2\phi^2)\end{bmatrix}$$
+ Determinante de una diagonal: el producto
$$\det J=\frac1\phi\cdot\frac{1}{2\phi^2}=\frac{1}{2\phi^3}$$
+ Raíz, y se tacha la constante $\sqrt{2}$
$$\boxed{\ap{f(\mu,\sigma^2)\propto(\sigma^2)^{-3/2}=\sigma^{-3}}}$$
+ **Impropia:** $\int_{-\infty}^{\infty}d\mu=\infty$, no integra a una constante
:::

```python
# Comprobación con álgebra: la solución es la de arriba
import sympy as sp
y, a, b, f = sp.symbols("y alpha beta phi", positive=True)   # f = sigma2
mu, x = sp.symbols("mu x", real=True)
# det J, con J = menos la esperanza de la matriz de segundas derivadas; la priori es su raíz
def detJ(logf, dens, p, var, inf):
    H = sp.hessian(sp.expand_log(logf, force=True), p)
    J = H.applyfunc(lambda h: -sp.integrate(sp.expand(sp.expand(h) * dens), (var, inf, sp.oo)))
    return sp.factor(sp.simplify(J.det()))
normal = sp.exp(-(x - mu)**2 / (2*f)) / sp.sqrt(2*sp.pi*f)
gama = b**a / sp.gamma(a) * y**(a - 1) * sp.exp(-b*y)
ginv = b**a / sp.gamma(a) * y**(-a - 1) * sp.exp(-b/y)
print("a.", detJ(sp.log(normal), normal, (mu, f), x, -sp.oo))
print("b.", detJ(sp.log(gama), gama, (a, b), y, 0))   # polygamma(1, alpha) es trigamma(alpha)
print("c.", detJ(sp.log(ginv), ginv, (a, b), y, 0))
# d. lognormal: con x = log y, su logaritmo es el de la normal menos x, y x es normal (la sugerencia)
print("d.", detJ(sp.log(normal) - x, normal, (mu, f), x, -sp.oo))
#> a. 1/(2*phi**3)
#> b. (alpha*polygamma(1, alpha) - 1)/beta**2
#> c. (alpha*polygamma(1, alpha) - 1)/beta**2
#> d. 1/(2*phi**3)
```

### 4. Pregunta 4: cloro en sedimentos

> **Enunciado**
>
> Uno de los métodos para estimar la edad de los sedimentos glaciales mide el cloro acumulado en ellos. En una muestra de tamaño nueve, tomada del sedimento Older Tahoe (Bloody Canyon, California), se obtuvo $\bar y=77.6$ y $s=13.7$. La cantidad de cloro tiene distribución normal.
>
> **a.** Intervalo de credibilidad posterior del 98 % para $\mu$ y para $\sigma^2$, con una priori no informativa.
>
> **b.** Intervalo de credibilidad posterior del 94 % para $\mu$ y para $\sigma^2$, con una priori normal chi-cuadrado inversa escalada $\left(\mu_0=75,\ \frac{\sigma^2}{k_0}=\frac{\sigma^2}{4},\ \nu_0=2,\ \sigma_0^2=8\right)$.

:::dist
Fundamental @ N @ y\mid\mu,\sigma^2 @ \mu @ \sigma^2
Marginal de μ, con $\nu=n-1$ @ T @ \mu\mid\underline{y} @ \nu @ \bar y @ \sqrt{s^2/n}
Marginal de σ², con $\nu=n-1$ @ CI @ \sigma^2\mid\underline{y} @ \nu @ s^2
A priori conjunta @ NX @ \mu,\sigma^2 @ 0
Posterior conjunta @ NX @ \mu,\sigma^2\mid\underline{y} @ n
Marginal de μ @ T @ \mu\mid\underline{y} @ \nu_n @ \mu_n @ \sqrt{\sigma_n^2/k_n}
Marginal de σ² @ CI @ \sigma^2\mid\underline{y} @ \nu_n @ \sigma_n^2
```r
 # código del profesor (Ejemplos 15, 16)
y <- c(28, 29, 24, 37, 36, 26, 29, 26, 22, 20, 25, 23, 32, 27, 33, 24,
       36, 28, 27, 32, 28, 24, 21, 32, 26, 27, 24, 29, 34, 25, 36, 30,
       28, 39, 16, 30, 28, 32, 27, 28, 23, 27, 23, 25, 36, 31, 24, 16,
       29, 21, 26, 27, 25, 40, 31, 28, 30, 26, 32, 19, 29, 22, 33, 25)

n <- length(y)
y.mean <- mean(y)
s2 <- var(y)

hist(y, freq = FALSE)

 # Pregunta 1: Intervalo de credibilidad central al 95% para la media

y.mean + c(-1, 1)*qt(0.975, df = n - 1)*sqrt(s2/n)

library(LaplacesDemon)
q1 <- qst(0.025, mu = y.mean, sigma = sqrt(s2/n), nu = n - 1)
q1
q2 <- qst(0.975, mu = y.mean, sigma = sqrt(s2/n), nu = n - 1)
q2

 # Pregunta 2: Intervalo de credibilidad central al 95% para la varianza

library(extraDistr)
q1 <- qinvchisq(0.025, nu = n - 1, tau = s2)
q1
q2 <- qinvchisq(0.975, nu = n - 1, tau = s2)
q2

 # Pregunta 3: Intervalo de credibilidad central al 95% para una nueva observacion

y.mean + c(-1, 1)*qt(0.975, df = n - 1)*sqrt((1 + 1/n)*s2)

q1 <- qst(0.025, mu = y.mean, sigma = sqrt((1 + 1/n)*s2), nu = n - 1)
q1
q2 <- qst(0.975, mu = y.mean, sigma = sqrt((1 + 1/n)*s2), nu = n - 1)
q2

n <- 20
y.mean <- 11.5
s2 <- 0.3567^2

mu.0 <- 12
k0 <- 2
v0 <- 3
sigma2.0 <- 4

mu.n <- (k0/(k0 + n))*mu.0 + (n/(k0 + n))*y.mean
kn <- k0 + n
vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + (n - 1)*s2 + (k0*n/(k0 + n))*(y.mean - mu.0)^2)/vn

mu.n
kn
vn
sigma2.n

 # Pregunta 1: Intervalo de credibilidad al 95% para la media

mu.n + c(-1, 1)*qt(0.975, df = vn)* sqrt(sigma2.n/kn)

q1 <- qst(0.025, mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
q1
q2 <- qst(0.975, mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
q2

 # Pregunta 2: Intervalo de credibilidad al 95% para la varianza

q1 <- qinvchisq(0.025, nu = vn, tau = sigma2.n)
q1
q2 <- qinvchisq(0.975, nu = vn, tau = sigma2.n)
q2

 # Pregunta 3: Simulacion

set.seed(200)
RNGkind(sample.kind = "Rejection")
sigma2 <- rinvchisq(1000, nu = vn, tau = sigma2.n)
mu <- rnorm(1000, mean = mu.n, sd = sqrt(sigma2/kn))

 # Pregunta 4:

hist(mu, freq = FALSE)
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
# Ejemplo 15: normal con priori no informativa
y = np.array([28, 29, 24, 37, 36, 26, 29, 26, 22, 20, 25, 23, 32, 27, 33, 24,
              36, 28, 27, 32, 28, 24, 21, 32, 26, 27, 24, 29, 34, 25, 36, 30,
              28, 39, 16, 30, 28, 32, 27, 28, 23, 27, 23, 25, 36, 31, 24, 16,
              29, 21, 26, 27, 25, 40, 31, 28, 30, 26, 32, 19, 29, 22, 33, 25])
n = len(y); y_mean = y.mean(); s2 = y.var(ddof=1)   # ddof=1: divide entre n - 1
plt.hist(y, density=True); plt.show()
c = [0.025, 0.975]
print(stats.t.ppf(c, n - 1, y_mean, np.sqrt(s2/n)).round(5))             # Pregunta 1: la media
print(chi2inv(n - 1, s2).ppf(c).round(5))                                # Pregunta 2: la varianza
print(stats.t.ppf(c, n - 1, y_mean, np.sqrt((1 + 1/n)*s2)).round(5))     # Pregunta 3: una nueva observación

# Ejemplo 16: normal con priori conjugada
n, y_mean, s2 = 20, 11.5, 0.3567**2
mu_0, k0, v0, sigma2_0 = 12, 2, 3, 4
mu_n = k0/(k0 + n)*mu_0 + n/(k0 + n)*y_mean
kn, vn = k0 + n, v0 + n
sigma2_n = (v0*sigma2_0 + (n - 1)*s2 + k0*n/(k0 + n)*(y_mean - mu_0)**2)/vn
print(round(mu_n, 5), kn, vn, round(sigma2_n, 7))
c = [0.025, 0.975]
print(stats.t.ppf(c, vn, mu_n, np.sqrt(sigma2_n/kn)).round(5))   # Pregunta 1: la media
print(chi2inv(vn, sigma2_n).ppf(c).round(7))                     # Pregunta 2: la varianza
# Preguntas 3 y 4: simular la varianza y, con ella, la media
rng = np.random.default_rng(200)
sigma2 = chi2inv(vn, sigma2_n).rvs(1000, random_state=rng)
mu = rng.normal(mu_n, np.sqrt(sigma2/kn))
plt.hist(mu, density=True); plt.show()
#> [26.4802 29.0198]
#> [18.74937 37.9043 ]
#> [17.51252 37.98748]
#> 11.54545 22 23 0.6466091
#> [11.19081 11.9001 ]
#> [0.3905913 1.2723568]
```
:::

> **💡 Pistas**
>
> - Las marginales son una t para μ y una chi-cuadrado inversa para σ².
> - En b primero se calculan μn, kn, νn y σn².
> - 98 % deja 0.01 en cada cola; 94 % deja 0.03.

**Solución**

**Variable:** $y$: cantidad de cloro en el sedimento. $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y>0$; se modela con una normal, que va en $\mathbb R$. **Parámetros:** $\mu\in\mathbb R$, $\sigma^2>0$

:::paso f Paso 1. Dist. fundamental
? cómo se genera **una** observación.
+ Partimos de
$$\fu{y\mid\mu,\sigma^2\sim\mathcal N(\mu,\sigma^2)}$$
:::

:::paso v Paso 2. Verosimilitud
? la información de toda la muestra.
+ Partimos del producto de las $n$ normales
$$\ve{L(\mu,\sigma^2\mid\y)\propto\prod_{i=1}^n\frac1\sigma e^{-\frac{(y_i-\mu)^2}{2\sigma^2}}=\sigma^{-n}\exp\left\{-\frac{\sum(y_i-\mu)^2}{2\sigma^2}\right\}}$$
+ Sumamos y restamos $\bar y$; el término cruzado se anula porque $\sum(y_i-\bar y)=0$
$$\sum(y_i-\mu)^2=\underbrace{\sum(y_i-\bar y)^2}_{(n-1)s^2}+n(\mu-\bar y)^2$$
+ Queda
$$\ve{L(\mu,\sigma^2\mid\y)\propto\sigma^{-n}\exp\left\{-\frac{(n-1)s^2+n(\mu-\bar y)^2}{2\sigma^2}\right\}}$$
:::

:::paso a Paso 3. Dist. a priori (a)
? sin información previa.
+ Partimos de la priori no informativa (independencia)
$$\ap{f(\mu,\sigma^2)\propto\sigma^{-2}}$$
:::

:::paso p Paso 4. Posterior y marginales (a)
? quedarnos con cada parámetro por separado.
+ Partimos de priori × verosimilitud
$$\po{f(\mu,\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac n2+1\right)}\exp\left\{-\frac{(n-1)s^2+n(\mu-\bar y)^2}{2\sigma^2}\right\}}$$
+ Para $\sigma^2$ se integra $\mu$: es un núcleo normal
$$\int_{-\infty}^\infty e^{-\frac{n(\mu-\bar y)^2}{2\sigma^2}}d\mu=\sqrt{\frac{2\pi\sigma^2}{n}}\propto(\sigma^2)^{1/2}$$
+ Ese $\frac12$ se suma al exponente. Queda el núcleo de una $\chi^2$-inv
$$\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac{n-1}{2}+1\right)}e^{-\frac{(n-1)s^2}{2\sigma^2}}}$$
+ Para $\mu$ se integra $\sigma^2$, con $A=(n-1)s^2+n(\mu-\bar y)^2$: es un núcleo gamma inversa
$$\int_0^\infty(\sigma^2)^{-\left(\frac n2+1\right)}e^{-\frac{A}{2\sigma^2}}d\sigma^2=\Gamma\left(\tfrac n2\right)\left(\frac A2\right)^{-n/2}\propto A^{-n/2}$$
+ Sacamos $(n-1)s^2$, que es constante. Queda el núcleo de una $t_{n-1}$
$$\po{f(\mu\mid\y)\propto\left[1+\frac{1}{n-1}\,\frac{(\mu-\bar y)^2}{s^2/n}\right]^{-\frac{(n-1)+1}{2}}}$$
+ Reemplazamos $n=9$, $\bar y=77.6$, $s^2=13.7^2=187.69$
$$\boxed{\po{\begin{gathered}\mu\mid\y\sim t_{8}\left(77.6,\;\tfrac{187.69}{9}\right)\\\sigma^2\mid\y\sim\chi^2\text{-inv}(8,\;187.69)\end{gathered}}}$$
:::

:::paso p Paso 5. Intervalos (a)
? 98 % para $\mu$ y 98 % para $\sigma^2$.
+ Central: se deja 0.01 en cada cola para $\mu$ y 0.01 para $\sigma^2$
```r
library(LaplacesDemon)   # qst
library(extraDistr)      # qinvchisq
n <- 9; y.mean <- 77.6; s2 <- 13.7^2     # cambia: datos resumidos
qst(c(0.01, 1 - 0.01), mu = y.mean, sigma = sqrt(s2/n), nu = n - 1)
qinvchisq(c(0.01, 1 - 0.01), nu = n - 1, tau = s2)
#> [1] 64.37284 90.82716
#> [1]  74.7388 911.9480
```
```python
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
n = 9; y_mean = 77.6; s2 = 13.7**2   # datos resumidos
print(stats.t.ppf([0.01, 0.99], n - 1, y_mean, np.sqrt(s2/n)))
print(chi2inv(n - 1, s2).ppf([0.01, 0.99]))
#> [64.37283519 90.82716481]
#> [ 74.73879712 911.94800848]
```
:::

:::paso a Paso 6. Dist. a priori (b)
? lo que se sabe antes de los datos.
+ Partimos de la conjugada
$$\ap{\mu\mid\sigma^2\sim\mathcal N\left(75,\frac{\sigma^2}{4}\right),\qquad\sigma^2\sim\chi^2\text{-inv}(2,\;8)}$$
+ Identificamos $\ap{\mu_0=75,\ k_0=4,\ \nu_0=2,\ \sigma_0^2=8}$ y $\ve{n=9,\ \bar y=77.6,\ s^2=187.69}$
:::

:::paso p Paso 7. Dist. posterior (b)
? las dos marginales y sus cuatro parámetros.
+ Partimos de priori × verosimilitud
$$\po{\begin{gathered}f(\mu,\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac{\nu_0+n+1}{2}+1\right)}\\\times\exp\left\{-\frac{\begin{gathered}\nu_0\sigma_0^2+(n-1)s^2\\+n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2\end{gathered}}{2\sigma^2}\right\}\end{gathered}}$$
+ Se completa el cuadrado en $\mu$ (álgebra en la demostración 10)
$$n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2=k_n(\mu-\mu_n)^2+\frac{k_0n}{k_n}(\bar y-\mu_0)^2$$
+ con
$$\mu_n=\frac{k_0\mu_0+n\bar y}{k_0+n},\qquad k_n=k_0+n,\qquad\nu_n=\nu_0+n$$
+ Lo que no tiene $\mu$ se junta y se llama $\nu_n\sigma_n^2$
$$\nu_n\sigma_n^2=\nu_0\sigma_0^2+(n-1)s^2+\frac{k_0n}{k_n}(\bar y-\mu_0)^2$$
+ Para $\sigma^2$ se integra $\mu$: el núcleo normal vale $\sqrt{2\pi\sigma^2/k_n}\propto(\sigma^2)^{1/2}$ y se suma al exponente
$$\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac{\nu_n}{2}+1\right)}e^{-\frac{\nu_n\sigma_n^2}{2\sigma^2}}}$$
+ Para $\mu$ se integra $\sigma^2$: núcleo gamma inversa con $a=\frac{\nu_n+1}{2}$ y $b=\frac{\nu_n\sigma_n^2+k_n(\mu-\mu_n)^2}{2}$, que vale $\Gamma(a)\,b^{-a}$
$$\po{f(\mu\mid\y)\propto\left[\nu_n\sigma_n^2+k_n(\mu-\mu_n)^2\right]^{-\frac{\nu_n+1}{2}}}$$
+ Sacamos $\nu_n\sigma_n^2$, que es constante. Queda el núcleo de una $t_{\nu_n}$
$$\po{f(\mu\mid\y)\propto\left[1+\frac{1}{\nu_n}\,\frac{(\mu-\mu_n)^2}{\sigma_n^2/k_n}\right]^{-\frac{\nu_n+1}{2}}}$$
+ Reemplazamos: media y tamaños
$$\mu_n=\frac{\ap{4\cdot75}+\ve{9\cdot77.6}}{\ap{4}+\ve{9}}=76.8,\qquad k_n=4+9=13,\qquad\nu_n=2+9=11$$
+ Suma de cuadrados: priori + muestra + distancia entre medias
$$\nu_n\sigma_n^2=\ap{2\cdot8}+\ve{8\cdot187.69}+\frac{4\cdot9}{13}(77.6-75)^2=1536.24$$
+ Dividimos entre $\nu_n=11$
$$\po{\sigma_n^2=139.658}$$
+ Queda
$$\boxed{\po{\begin{gathered}\mu\mid\y\sim t_{11}\left(76.8,\;\frac{139.658}{13}\right)\\\sigma^2\mid\y\sim\chi^2\text{-inv}(11,\;139.658)\end{gathered}}}$$
:::

:::paso p Paso 8. Intervalos (b)
? 94 % para $\mu$ y 94 % para $\sigma^2$.
+ Central: se deja 0.03 en cada cola para $\mu$ y 0.03 para $\sigma^2$
```r
y.mean <- 77.6; s2 <- 13.7^2; n <- 9      # cambia: datos resumidos
mu.0 <- 75; k0 <- 4; v0 <- 2; sigma2.0 <- 8     # cambia: la priori
mu.n <- (k0/(k0 + n))*mu.0 + (n/(k0 + n))*y.mean
kn <- k0 + n; vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + (n - 1)*s2 + (k0*n/(k0 + n))*(y.mean - mu.0)^2)/vn
c(mu.n, kn, vn, sigma2.n)
qst(c(0.03, 1 - 0.03), mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
qinvchisq(c(0.03, 1 - 0.03), nu = vn, tau = sigma2.n)
#> [1]  76.8000  13.0000  11.0000 139.6582
#> [1] 69.92961 83.67039
#> [1]  71.98341 384.33279
```
```python
mu_0 = 75; k0 = 4; v0 = 2; sigma2_0 = 8   # la priori
mu_n = (k0*mu_0 + n*y_mean)/(k0 + n)
kn = k0 + n; vn = v0 + n
sigma2_n = (v0*sigma2_0 + (n - 1)*s2 + k0*n/(k0 + n)*(y_mean - mu_0)**2)/vn
print(round(mu_n, 6), kn, vn, round(sigma2_n, 7))
print(stats.t.ppf([0.03, 0.97], vn, mu_n, np.sqrt(sigma2_n/kn)))
print(chi2inv(vn, sigma2_n).ppf([0.03, 0.97]))
#> 76.8 13 11 139.6581818
#> [69.92960731 83.67039269]
#> [ 71.98341362 384.33278893]
```
:::

### 5. Pregunta 5: ventas de recarga de tinta, dos marcas

> **Enunciado**
>
> A nueve distribuidores de equipos de cómputo e impresoras, elegidos al azar, se les preguntó por el monto semanal de las ventas (en soles) en recarga de tintas para dos marcas de impresora:
>
> | Distribuidor | A | B |
> |---|---|---|
> | 1 | 550 | 370 |
> | 2 | 599 | 425 |
> | 3 | 385 | 369 |
> | 4 | 396 | 375 |
> | 5 | 475 | 389 |
> | 6 | 395 | 385 |
> | 7 | 389 | 395 |
> | 8 | 419 | 425 |
> | 9 | 605 | 400 |
>
> El monto semanal es normal en ambas marcas. La priori para $\mu,\sigma^2$ es **no informativa para A** y normal chi-cuadrado inversa escalada $\left(\mu_0=390,\ \frac{\sigma^2}{k_0}=\frac{\sigma^2}{6},\ \nu_0=3,\ \sigma_0^2=7\right)$ **para B**.
>
> **a.** Intervalo de credibilidad posterior del 92 % para el monto semanal promedio de A y de B.
>
> **b.** Intervalo de credibilidad posterior del 96 % para la varianza del monto semanal de A y de B.
>
> **c.** ¿Cuál de las impresoras tiene el monto semanal promedio más homogéneo?

:::dist
Fundamental @ N @ y\mid\mu,\sigma^2 @ \mu @ \sigma^2
Marginal de μ, con $\nu=n-1$ @ T @ \mu\mid\underline{y} @ \nu @ \bar y @ \sqrt{s^2/n}
Marginal de σ², con $\nu=n-1$ @ CI @ \sigma^2\mid\underline{y} @ \nu @ s^2
A priori conjunta @ NX @ \mu,\sigma^2 @ 0
Posterior conjunta @ NX @ \mu,\sigma^2\mid\underline{y} @ n
Marginal de μ @ T @ \mu\mid\underline{y} @ \nu_n @ \mu_n @ \sqrt{\sigma_n^2/k_n}
Marginal de σ² @ CI @ \sigma^2\mid\underline{y} @ \nu_n @ \sigma_n^2
```r
 # código del profesor (Ejemplos 15, 16)
y <- c(28, 29, 24, 37, 36, 26, 29, 26, 22, 20, 25, 23, 32, 27, 33, 24,
       36, 28, 27, 32, 28, 24, 21, 32, 26, 27, 24, 29, 34, 25, 36, 30,
       28, 39, 16, 30, 28, 32, 27, 28, 23, 27, 23, 25, 36, 31, 24, 16,
       29, 21, 26, 27, 25, 40, 31, 28, 30, 26, 32, 19, 29, 22, 33, 25)

n <- length(y)
y.mean <- mean(y)
s2 <- var(y)

hist(y, freq = FALSE)

 # Pregunta 1: Intervalo de credibilidad central al 95% para la media

y.mean + c(-1, 1)*qt(0.975, df = n - 1)*sqrt(s2/n)

library(LaplacesDemon)
q1 <- qst(0.025, mu = y.mean, sigma = sqrt(s2/n), nu = n - 1)
q1
q2 <- qst(0.975, mu = y.mean, sigma = sqrt(s2/n), nu = n - 1)
q2

 # Pregunta 2: Intervalo de credibilidad central al 95% para la varianza

library(extraDistr)
q1 <- qinvchisq(0.025, nu = n - 1, tau = s2)
q1
q2 <- qinvchisq(0.975, nu = n - 1, tau = s2)
q2

 # Pregunta 3: Intervalo de credibilidad central al 95% para una nueva observacion

y.mean + c(-1, 1)*qt(0.975, df = n - 1)*sqrt((1 + 1/n)*s2)

q1 <- qst(0.025, mu = y.mean, sigma = sqrt((1 + 1/n)*s2), nu = n - 1)
q1
q2 <- qst(0.975, mu = y.mean, sigma = sqrt((1 + 1/n)*s2), nu = n - 1)
q2

n <- 20
y.mean <- 11.5
s2 <- 0.3567^2

mu.0 <- 12
k0 <- 2
v0 <- 3
sigma2.0 <- 4

mu.n <- (k0/(k0 + n))*mu.0 + (n/(k0 + n))*y.mean
kn <- k0 + n
vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + (n - 1)*s2 + (k0*n/(k0 + n))*(y.mean - mu.0)^2)/vn

mu.n
kn
vn
sigma2.n

 # Pregunta 1: Intervalo de credibilidad al 95% para la media

mu.n + c(-1, 1)*qt(0.975, df = vn)* sqrt(sigma2.n/kn)

q1 <- qst(0.025, mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
q1
q2 <- qst(0.975, mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
q2

 # Pregunta 2: Intervalo de credibilidad al 95% para la varianza

q1 <- qinvchisq(0.025, nu = vn, tau = sigma2.n)
q1
q2 <- qinvchisq(0.975, nu = vn, tau = sigma2.n)
q2

 # Pregunta 3: Simulacion

set.seed(200)
RNGkind(sample.kind = "Rejection")
sigma2 <- rinvchisq(1000, nu = vn, tau = sigma2.n)
mu <- rnorm(1000, mean = mu.n, sd = sqrt(sigma2/kn))

 # Pregunta 4:

hist(mu, freq = FALSE)
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
# Ejemplo 15: normal con priori no informativa
y = np.array([28, 29, 24, 37, 36, 26, 29, 26, 22, 20, 25, 23, 32, 27, 33, 24,
              36, 28, 27, 32, 28, 24, 21, 32, 26, 27, 24, 29, 34, 25, 36, 30,
              28, 39, 16, 30, 28, 32, 27, 28, 23, 27, 23, 25, 36, 31, 24, 16,
              29, 21, 26, 27, 25, 40, 31, 28, 30, 26, 32, 19, 29, 22, 33, 25])
n = len(y); y_mean = y.mean(); s2 = y.var(ddof=1)   # ddof=1: divide entre n - 1
plt.hist(y, density=True); plt.show()
c = [0.025, 0.975]
print(stats.t.ppf(c, n - 1, y_mean, np.sqrt(s2/n)).round(5))             # Pregunta 1: la media
print(chi2inv(n - 1, s2).ppf(c).round(5))                                # Pregunta 2: la varianza
print(stats.t.ppf(c, n - 1, y_mean, np.sqrt((1 + 1/n)*s2)).round(5))     # Pregunta 3: una nueva observación

# Ejemplo 16: normal con priori conjugada
n, y_mean, s2 = 20, 11.5, 0.3567**2
mu_0, k0, v0, sigma2_0 = 12, 2, 3, 4
mu_n = k0/(k0 + n)*mu_0 + n/(k0 + n)*y_mean
kn, vn = k0 + n, v0 + n
sigma2_n = (v0*sigma2_0 + (n - 1)*s2 + k0*n/(k0 + n)*(y_mean - mu_0)**2)/vn
print(round(mu_n, 5), kn, vn, round(sigma2_n, 7))
c = [0.025, 0.975]
print(stats.t.ppf(c, vn, mu_n, np.sqrt(sigma2_n/kn)).round(5))   # Pregunta 1: la media
print(chi2inv(vn, sigma2_n).ppf(c).round(7))                     # Pregunta 2: la varianza
# Preguntas 3 y 4: simular la varianza y, con ella, la media
rng = np.random.default_rng(200)
sigma2 = chi2inv(vn, sigma2_n).rvs(1000, random_state=rng)
mu = rng.normal(mu_n, np.sqrt(sigma2/kn))
plt.hist(mu, density=True); plt.show()
#> [26.4802 29.0198]
#> [18.74937 37.9043 ]
#> [17.51252 37.98748]
#> 11.54545 22 23 0.6466091
#> [11.19081 11.9001 ]
#> [0.3905913 1.2723568]
```
:::

> **💡 Pistas**
>
> - Se resuelve cada marca por separado.
> - A usa n−1 grados de libertad; B usa ν0+n.
> - Homogeneidad: coeficiente de variación de la posterior de μ.

**Solución**

**Variable:** $y$: ventas semanales de una marca. $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y>0$; se modela con una normal, que va en $\mathbb R$. **Parámetros:** $\mu\in\mathbb R$, $\sigma^2>0$

:::paso f Paso 1. Dist. fundamental
? cómo se genera **una** observación.
+ Partimos de
$$\fu{y\mid\mu,\sigma^2\sim\mathcal N(\mu,\sigma^2)}$$
:::

:::paso v Paso 2. Verosimilitud
? la información de toda la muestra.
+ Partimos del producto de las $n$ normales
$$\ve{L(\mu,\sigma^2\mid\y)\propto\prod_{i=1}^n\frac1\sigma e^{-\frac{(y_i-\mu)^2}{2\sigma^2}}=\sigma^{-n}\exp\left\{-\frac{\sum(y_i-\mu)^2}{2\sigma^2}\right\}}$$
+ Sumamos y restamos $\bar y$; el término cruzado se anula porque $\sum(y_i-\bar y)=0$
$$\sum(y_i-\mu)^2=\underbrace{\sum(y_i-\bar y)^2}_{(n-1)s^2}+n(\mu-\bar y)^2$$
+ Queda
$$\ve{L(\mu,\sigma^2\mid\y)\propto\sigma^{-n}\exp\left\{-\frac{(n-1)s^2+n(\mu-\bar y)^2}{2\sigma^2}\right\}}$$
:::

:::paso a Paso 3. Dist. a priori (A)
? sin información previa.
+ Partimos de
$$\ap{f(\mu,\sigma^2)\propto\sigma^{-2}}$$
:::

:::paso p Paso 4. Marca A: marginales e intervalos
? 92 % para $\mu$ y 96 % para $\sigma^2$.
+ Partimos de priori × verosimilitud
$$\po{f(\mu,\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac n2+1\right)}\exp\left\{-\frac{(n-1)s^2+n(\mu-\bar y)^2}{2\sigma^2}\right\}}$$
+ Para $\sigma^2$ se integra $\mu$: es un núcleo normal
$$\int_{-\infty}^\infty e^{-\frac{n(\mu-\bar y)^2}{2\sigma^2}}d\mu=\sqrt{\frac{2\pi\sigma^2}{n}}\propto(\sigma^2)^{1/2}$$
+ Ese $\frac12$ se suma al exponente. Queda el núcleo de una $\chi^2$-inv
$$\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac{n-1}{2}+1\right)}e^{-\frac{(n-1)s^2}{2\sigma^2}}}$$
+ Para $\mu$ se integra $\sigma^2$, con $A=(n-1)s^2+n(\mu-\bar y)^2$: es un núcleo gamma inversa
$$\int_0^\infty(\sigma^2)^{-\left(\frac n2+1\right)}e^{-\frac{A}{2\sigma^2}}d\sigma^2=\Gamma\left(\tfrac n2\right)\left(\frac A2\right)^{-n/2}\propto A^{-n/2}$$
+ Sacamos $(n-1)s^2$, que es constante. Queda el núcleo de una $t_{n-1}$
$$\po{f(\mu\mid\y)\propto\left[1+\frac{1}{n-1}\,\frac{(\mu-\bar y)^2}{s^2/n}\right]^{-\frac{(n-1)+1}{2}}}$$
+ Con $n=9$, $\bar y_A=468.1111$, $s_A^2=8593.361$
$$\po{\mu\mid\y\sim t_8\left(468.11,\frac{8593.36}{9}\right),\qquad\sigma^2\mid\y\sim\chi^2\text{-inv}(8,\;8593.36)}$$
```r
library(LaplacesDemon)   # qst
library(extraDistr)      # qinvchisq
y <- c(550,599,385,396,475,395,389,419,605)     # cambia: datos de A
n <- length(y); y.mean <- mean(y); s2 <- var(y)
c(y.mean, s2)
qst(c(0.04, 0.96), mu = y.mean, sigma = sqrt(s2/n), nu = n - 1)
qinvchisq(c(0.02, 0.98), nu = n - 1, tau = s2)
cv.A <- sqrt((n-1)/(n-3) * s2/n) / y.mean
#> [1]  468.1111 8593.3611
#> [1] 406.1826 530.0396
#> [1]  3783.907 33824.192
```
```python
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
y = np.array([550,599,385,396,475,395,389,419,605])
n = len(y); y_mean = y.mean(); s2 = y.var(ddof=1)   # ddof=1: divide entre n - 1
print(y_mean.round(4), s2.round(4))
print(stats.t.ppf([0.04, 0.96], n - 1, y_mean, np.sqrt(s2/n)))
print(chi2inv(n - 1, s2).ppf([0.02, 0.98]))
cv_A = np.sqrt((n - 1)/(n - 3) * s2/n) / y_mean
#> 468.1111 8593.3611
#> [406.18257225 530.03964998]
#> [ 3783.90663234 33824.19169304]
```
:::

:::paso a Paso 5. Dist. a priori (B)
? lo que se sabe antes de los datos.
+ Partimos de la conjugada
$$\ap{\mu\mid\sigma^2\sim\mathcal N\left(390,\frac{\sigma^2}{6}\right),\qquad\sigma^2\sim\chi^2\text{-inv}(3,\;7)}$$
+ Identificamos $\ap{\mu_0=390,\ k_0=6,\ \nu_0=3,\ \sigma_0^2=7}$ y $\ve{n=9,\ \bar y=392.5556,\ s^2=451.0278}$
:::

:::paso p Paso 6. Dist. posterior (B)
? las dos marginales y sus cuatro parámetros.
+ Partimos de priori × verosimilitud
$$\po{\begin{gathered}f(\mu,\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac{\nu_0+n+1}{2}+1\right)}\\\times\exp\left\{-\frac{\begin{gathered}\nu_0\sigma_0^2+(n-1)s^2\\+n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2\end{gathered}}{2\sigma^2}\right\}\end{gathered}}$$
+ Se completa el cuadrado en $\mu$ (álgebra en la demostración 10)
$$n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2=k_n(\mu-\mu_n)^2+\frac{k_0n}{k_n}(\bar y-\mu_0)^2$$
+ con
$$\mu_n=\frac{k_0\mu_0+n\bar y}{k_0+n},\qquad k_n=k_0+n,\qquad\nu_n=\nu_0+n$$
+ Lo que no tiene $\mu$ se junta y se llama $\nu_n\sigma_n^2$
$$\nu_n\sigma_n^2=\nu_0\sigma_0^2+(n-1)s^2+\frac{k_0n}{k_n}(\bar y-\mu_0)^2$$
+ Para $\sigma^2$ se integra $\mu$: el núcleo normal vale $\sqrt{2\pi\sigma^2/k_n}\propto(\sigma^2)^{1/2}$ y se suma al exponente
$$\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac{\nu_n}{2}+1\right)}e^{-\frac{\nu_n\sigma_n^2}{2\sigma^2}}}$$
+ Para $\mu$ se integra $\sigma^2$: núcleo gamma inversa con $a=\frac{\nu_n+1}{2}$ y $b=\frac{\nu_n\sigma_n^2+k_n(\mu-\mu_n)^2}{2}$, que vale $\Gamma(a)\,b^{-a}$
$$\po{f(\mu\mid\y)\propto\left[\nu_n\sigma_n^2+k_n(\mu-\mu_n)^2\right]^{-\frac{\nu_n+1}{2}}}$$
+ Sacamos $\nu_n\sigma_n^2$, que es constante. Queda el núcleo de una $t_{\nu_n}$
$$\po{f(\mu\mid\y)\propto\left[1+\frac{1}{\nu_n}\,\frac{(\mu-\mu_n)^2}{\sigma_n^2/k_n}\right]^{-\frac{\nu_n+1}{2}}}$$
+ Reemplazamos: media y tamaños
$$\mu_n=\frac{\ap{6\cdot390}+\ve{9\cdot392.5556}}{\ap{6}+\ve{9}}=391.5333,\qquad k_n=6+9=15,\qquad\nu_n=3+9=12$$
+ Suma de cuadrados: priori + muestra + distancia entre medias
$$\nu_n\sigma_n^2=\ap{3\cdot7}+\ve{8\cdot451.0278}+\frac{6\cdot9}{15}(392.5556-390)^2=3652.733$$
+ Dividimos entre $\nu_n=12$
$$\po{\sigma_n^2=304.3944}$$
+ Queda
$$\boxed{\po{\begin{gathered}\mu\mid\y\sim t_{12}\left(391.5333,\;\frac{304.3944}{15}\right)\\\sigma^2\mid\y\sim\chi^2\text{-inv}(12,\;304.3944)\end{gathered}}}$$
:::

:::paso p Paso 7. Intervalos (B)
? 92 % para $\mu$ y 96 % para $\sigma^2$.
+ Central: se deja 0.04 en cada cola para $\mu$ y 0.02 para $\sigma^2$
```r
y <- c(370,425,369,375,389,385,395,425,400)     # cambia: datos de B
n <- length(y); y.mean <- mean(y); s2 <- var(y)
mu.0 <- 390; k0 <- 6; v0 <- 3; sigma2.0 <- 7     # cambia: la priori
mu.n <- (k0/(k0 + n))*mu.0 + (n/(k0 + n))*y.mean
kn <- k0 + n; vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + (n - 1)*s2 + (k0*n/(k0 + n))*(y.mean - mu.0)^2)/vn
c(mu.n, kn, vn, sigma2.n)
qst(c(0.04, 1 - 0.04), mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
qinvchisq(c(0.02, 1 - 0.02), nu = vn, tau = sigma2.n)
#> [1] 391.5333  15.0000  12.0000 304.3944
#> [1] 382.9188 400.1479
#> [1] 151.8558 874.2179
```
```python
y = np.array([370,425,369,375,389,385,395,425,400])
n = len(y); y_mean = y.mean(); s2 = y.var(ddof=1)   # ddof=1: divide entre n - 1
mu_0 = 390; k0 = 6; v0 = 3; sigma2_0 = 7   # la priori
mu_n = (k0*mu_0 + n*y_mean)/(k0 + n)
kn = k0 + n; vn = v0 + n
sigma2_n = (v0*sigma2_0 + (n - 1)*s2 + k0*n/(k0 + n)*(y_mean - mu_0)**2)/vn
print(round(mu_n, 6), kn, vn, round(sigma2_n, 7))
print(stats.t.ppf([0.04, 0.96], vn, mu_n, np.sqrt(sigma2_n/kn)))
print(chi2inv(vn, sigma2_n).ppf([0.02, 0.98]))
#> 391.533333 15 12 304.3944444
#> [382.91879947 400.1478672 ]
#> [151.85582066 874.21789303]
```
:::

:::paso p Paso 8 (c). ¿Cuál es más homogénea?
? comparar la dispersión relativa de $\mu$.
+ Una t con $\nu$ grados de libertad y escala $\tau^2$ tiene media en su centro y varianza
$$\po{\text{Var}(\mu\mid\y)=\frac{\nu}{\nu-2}\,\tau^2}$$
+ No está en las diapositivas: se deduce. La t es $\mu\mid\sigma^2\sim\mathcal N(\mu_n,\sigma^2/k_n)$ con $\sigma^2$ chi-cuadrado inversa. Como $E[\mu\mid\sigma^2,\underline y]=\mu_n$ no depende de $\sigma^2$, solo queda el promedio de la varianza (en A, $k_n$ es $n$)
$$\text{Var}(\mu\mid\y)=\frac{E[\sigma^2\mid\y]}{k_n}$$
+ Con $a=\nu/2$, $b=\nu\sigma^2_{\nu}/2$ (gamma inversa)
$$E[\sigma^2]=\frac{b^a}{\Gamma(a)}\int_0^\infty x\,x^{-(a+1)}e^{-b/x}dx=\frac{b^a}{\Gamma(a)}\cdot\frac{\Gamma(a-1)}{b^{a-1}}=\frac{b}{a-1}$$
+ Queda, y por eso la varianza es $\frac{\nu}{\nu-2}\tau^2$
$$E[\sigma^2]=\frac{\nu\,\sigma_\nu^2}{\nu-2}$$
+ Coeficiente de variación
$$CV=\frac{\sqrt{\text{Var}(\mu\mid\y)}}{E[\mu\mid\y]}$$
+ Marca A, con $\nu=8$ y $\tau^2=8593.36/9$
$$CV_A=\frac{\sqrt{\frac86\cdot\frac{8593.36}{9}}}{468.11}=\frac{35.68}{468.11}=0.0762$$
+ Marca B, con $\nu=12$ y $\tau^2=304.3944/15$
$$CV_B=\frac{\sqrt{\frac{12}{10}\cdot\frac{304.3944}{15}}}{391.5333}=\frac{4.935}{391.5333}=0.0126$$
```r
cv.B <- sqrt(vn/(vn-2) * sigma2.n/kn) / mu.n
100*c(cv.A, cv.B)
#> [1] 7.622206 1.260360
```
```python
cv_B = np.sqrt(vn/(vn - 2) * sigma2_n/kn) / mu_n
print(100*np.array([cv_A, cv_B]))
#> [7.62220623 1.26036   ]
```
+ Queda: **B** es mucho más homogénea ($1.26\,\%$ frente a $7.62\,\%$)
:::

### 6. Pregunta 6: esporas de Amanita phalloides

> **Enunciado**
>
> Una de las claves para identificar hongos venenosos es el depósito de esporas, que en *Amanita phalloides* es incoloro, casi esférico y suave. Las mediciones de 14 esporas (en micras) son:
>
> 7.96, 6.73, 8.52, 8.68, 7.25, 9.59, 9.58, 8.36, 8.72, 8.57, 8.21, 9.12, 7.81, 10.58
>
> Las mediciones son aproximadamente normales, con media y varianza desconocidas. La priori conjunta es normal chi-cuadrado inversa de escala con $\mu_0=8.2$, $k_0=10$, $\nu_0=5$ y $\sigma_0^2=1.6$.
>
> **a.** Intervalo de credibilidad posterior del 96 % para la media. **b.** Intervalo de credibilidad posterior del 94 % para la varianza.

:::dist
Fundamental @ N @ y\mid\mu,\sigma^2 @ \mu @ \sigma^2
A priori conjunta @ NX @ \mu,\sigma^2 @ 0
Posterior conjunta @ NX @ \mu,\sigma^2\mid\underline{y} @ n
Marginal de μ @ T @ \mu\mid\underline{y} @ \nu_n @ \mu_n @ \sqrt{\sigma_n^2/k_n}
Marginal de σ² @ CI @ \sigma^2\mid\underline{y} @ \nu_n @ \sigma_n^2
```r
 # código del profesor (Ejemplo 16)
n <- 20
y.mean <- 11.5
s2 <- 0.3567^2

mu.0 <- 12
k0 <- 2
v0 <- 3
sigma2.0 <- 4

mu.n <- (k0/(k0 + n))*mu.0 + (n/(k0 + n))*y.mean
kn <- k0 + n
vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + (n - 1)*s2 + (k0*n/(k0 + n))*(y.mean - mu.0)^2)/vn

mu.n
kn
vn
sigma2.n

 # Pregunta 1: Intervalo de credibilidad al 95% para la media

mu.n + c(-1, 1)*qt(0.975, df = vn)* sqrt(sigma2.n/kn)

q1 <- qst(0.025, mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
q1
q2 <- qst(0.975, mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
q2

 # Pregunta 2: Intervalo de credibilidad al 95% para la varianza

q1 <- qinvchisq(0.025, nu = vn, tau = sigma2.n)
q1
q2 <- qinvchisq(0.975, nu = vn, tau = sigma2.n)
q2

 # Pregunta 3: Simulacion

set.seed(200)
RNGkind(sample.kind = "Rejection")
sigma2 <- rinvchisq(1000, nu = vn, tau = sigma2.n)
mu <- rnorm(1000, mean = mu.n, sd = sqrt(sigma2/kn))

 # Pregunta 4:

hist(mu, freq = FALSE)
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
# Ejemplo 16: normal con priori conjugada
n, y_mean, s2 = 20, 11.5, 0.3567**2
mu_0, k0, v0, sigma2_0 = 12, 2, 3, 4
mu_n = k0/(k0 + n)*mu_0 + n/(k0 + n)*y_mean
kn, vn = k0 + n, v0 + n
sigma2_n = (v0*sigma2_0 + (n - 1)*s2 + k0*n/(k0 + n)*(y_mean - mu_0)**2)/vn
print(round(mu_n, 5), kn, vn, round(sigma2_n, 7))
c = [0.025, 0.975]
print(stats.t.ppf(c, vn, mu_n, np.sqrt(sigma2_n/kn)).round(5))   # Pregunta 1: la media
print(chi2inv(vn, sigma2_n).ppf(c).round(7))                     # Pregunta 2: la varianza
# Preguntas 3 y 4: simular la varianza y, con ella, la media
rng = np.random.default_rng(200)
sigma2 = chi2inv(vn, sigma2_n).rvs(1000, random_state=rng)
mu = rng.normal(mu_n, np.sqrt(sigma2/kn))
plt.hist(mu, density=True); plt.show()
#> 11.54545 22 23 0.6466091
#> [11.19081 11.9001 ]
#> [0.3905913 1.2723568]
```
:::

> **💡 Pistas**
>
> - Calcula primero ȳ y s² de las 14 mediciones.
> - Priori conjugada: actualiza los cuatro parámetros.
> - 96 % deja 0.02 por cola; 94 % deja 0.03.

**Solución**

**Variable:** $y$: medida de una espora (micras). $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y>0$; se modela con una normal, que va en $\mathbb R$. **Parámetros:** $\mu\in\mathbb R$, $\sigma^2>0$

:::paso f Paso 1. Dist. fundamental
? cómo se genera **una** observación.
+ Partimos de
$$\fu{y\mid\mu,\sigma^2\sim\mathcal N(\mu,\sigma^2)}$$
:::

:::paso v Paso 2. Verosimilitud
? la información de toda la muestra.
+ Partimos del producto de las $n$ normales
$$\ve{L(\mu,\sigma^2\mid\y)\propto\prod_{i=1}^n\frac1\sigma e^{-\frac{(y_i-\mu)^2}{2\sigma^2}}=\sigma^{-n}\exp\left\{-\frac{\sum(y_i-\mu)^2}{2\sigma^2}\right\}}$$
+ Sumamos y restamos $\bar y$; el término cruzado se anula porque $\sum(y_i-\bar y)=0$
$$\sum(y_i-\mu)^2=\underbrace{\sum(y_i-\bar y)^2}_{(n-1)s^2}+n(\mu-\bar y)^2$$
+ Queda
$$\ve{L(\mu,\sigma^2\mid\y)\propto\sigma^{-n}\exp\left\{-\frac{(n-1)s^2+n(\mu-\bar y)^2}{2\sigma^2}\right\}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe antes de los datos.
+ Partimos de la conjugada
$$\ap{\mu\mid\sigma^2\sim\mathcal N\left(8.2,\frac{\sigma^2}{10}\right),\qquad\sigma^2\sim\chi^2\text{-inv}(5,\;1.6)}$$
+ Identificamos $\ap{\mu_0=8.2,\ k_0=10,\ \nu_0=5,\ \sigma_0^2=1.6}$ y $\ve{n=14,\ \bar y=8.548571,\ s^2=0.975782}$
:::

:::paso p Paso 4. Dist. posterior
? las dos marginales y sus cuatro parámetros.
+ Partimos de priori × verosimilitud
$$\po{\begin{gathered}f(\mu,\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac{\nu_0+n+1}{2}+1\right)}\\\times\exp\left\{-\frac{\begin{gathered}\nu_0\sigma_0^2+(n-1)s^2\\+n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2\end{gathered}}{2\sigma^2}\right\}\end{gathered}}$$
+ Se completa el cuadrado en $\mu$ (álgebra en la demostración 10)
$$n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2=k_n(\mu-\mu_n)^2+\frac{k_0n}{k_n}(\bar y-\mu_0)^2$$
+ con
$$\mu_n=\frac{k_0\mu_0+n\bar y}{k_0+n},\qquad k_n=k_0+n,\qquad\nu_n=\nu_0+n$$
+ Lo que no tiene $\mu$ se junta y se llama $\nu_n\sigma_n^2$
$$\nu_n\sigma_n^2=\nu_0\sigma_0^2+(n-1)s^2+\frac{k_0n}{k_n}(\bar y-\mu_0)^2$$
+ Para $\sigma^2$ se integra $\mu$: el núcleo normal vale $\sqrt{2\pi\sigma^2/k_n}\propto(\sigma^2)^{1/2}$ y se suma al exponente
$$\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac{\nu_n}{2}+1\right)}e^{-\frac{\nu_n\sigma_n^2}{2\sigma^2}}}$$
+ Para $\mu$ se integra $\sigma^2$: núcleo gamma inversa con $a=\frac{\nu_n+1}{2}$ y $b=\frac{\nu_n\sigma_n^2+k_n(\mu-\mu_n)^2}{2}$, que vale $\Gamma(a)\,b^{-a}$
$$\po{f(\mu\mid\y)\propto\left[\nu_n\sigma_n^2+k_n(\mu-\mu_n)^2\right]^{-\frac{\nu_n+1}{2}}}$$
+ Sacamos $\nu_n\sigma_n^2$, que es constante. Queda el núcleo de una $t_{\nu_n}$
$$\po{f(\mu\mid\y)\propto\left[1+\frac{1}{\nu_n}\,\frac{(\mu-\mu_n)^2}{\sigma_n^2/k_n}\right]^{-\frac{\nu_n+1}{2}}}$$
+ Reemplazamos: media y tamaños
$$\mu_n=\frac{\ap{10\cdot8.2}+\ve{14\cdot8.548571}}{\ap{10}+\ve{14}}=8.403333,\qquad k_n=10+14=24,\qquad\nu_n=5+14=19$$
+ Suma de cuadrados: priori + muestra + distancia entre medias
$$\nu_n\sigma_n^2=\ap{5\cdot1.6}+\ve{13\cdot0.975782}+\frac{10\cdot14}{24}(8.548571-8.2)^2=21.39393$$
+ Dividimos entre $\nu_n=19$
$$\po{\sigma_n^2=1.125996}$$
+ Queda
$$\boxed{\po{\begin{gathered}\mu\mid\y\sim t_{19}\left(8.403333,\;\frac{1.125996}{24}\right)\\\sigma^2\mid\y\sim\chi^2\text{-inv}(19,\;1.125996)\end{gathered}}}$$
:::

:::paso p Paso 5. Intervalos
? 96 % para $\mu$ y 94 % para $\sigma^2$.
+ Central: se deja 0.02 en cada cola para $\mu$ y 0.03 para $\sigma^2$
```r
library(LaplacesDemon)   # qst
library(extraDistr)      # qinvchisq
y <- c(7.96,6.73,8.52,8.68,7.25,9.59,9.58,8.36,8.72,8.57,8.21,9.12,7.81,10.58)   # cambia: datos
n <- length(y); y.mean <- mean(y); s2 <- var(y)
mu.0 <- 8.2; k0 <- 10; v0 <- 5; sigma2.0 <- 1.6     # cambia: la priori
mu.n <- (k0/(k0 + n))*mu.0 + (n/(k0 + n))*y.mean
kn <- k0 + n; vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + (n - 1)*s2 + (k0*n/(k0 + n))*(y.mean - mu.0)^2)/vn
c(mu.n, kn, vn, sigma2.n)
qst(c(0.02, 1 - 0.02), mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
qinvchisq(c(0.03, 1 - 0.03), nu = vn, tau = sigma2.n)
#> [1]  8.403333 24.000000 19.000000  1.125996
#> [1] 7.925790 8.880877
#> [1] 0.6652814 2.3253161
```
```python
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
y = np.array([7.96,6.73,8.52,8.68,7.25,9.59,9.58,8.36,8.72,8.57,8.21,9.12,7.81,10.58])
n = len(y); y_mean = y.mean(); s2 = y.var(ddof=1)   # ddof=1: divide entre n - 1
mu_0 = 8.2; k0 = 10; v0 = 5; sigma2_0 = 1.6   # la priori
mu_n = (k0*mu_0 + n*y_mean)/(k0 + n)
kn = k0 + n; vn = v0 + n
sigma2_n = (v0*sigma2_0 + (n - 1)*s2 + k0*n/(k0 + n)*(y_mean - mu_0)**2)/vn
print(round(mu_n, 6), kn, vn, round(sigma2_n, 7))
print(stats.t.ppf([0.02, 0.98], vn, mu_n, np.sqrt(sigma2_n/kn)))
print(chi2inv(vn, sigma2_n).ppf([0.03, 0.97]))
#> 8.403333 24 19 1.1259965
#> [7.92579013 8.88087653]
#> [0.6652814  2.32531615]
```
:::

### 7. Pregunta 7: contaminación de un río

> **Enunciado**
>
> El nivel medio de contaminación de un río por cierto químico es de 8 partes por millón (ppm), pero se han registrado niveles mayores. Para determinar si hubo un aumento significativo se toma una muestra de 30 mediciones, con media 8.5 ppm y desviación estándar 0.75 ppm. La concentración es normal y la priori es normal chi-cuadrado inversa escalada $\left(\mu_0=8,\ \frac{\sigma^2}{k_0}=\frac{\sigma^2}{2},\ \nu_0=2,\ \sigma_0^2=5\right)$.
>
> **a.** Intervalo de credibilidad posterior del 90 % para el nivel medio. **b.** Intervalo de credibilidad posterior del 97 % para la varianza.

:::dist
Fundamental @ N @ y\mid\mu,\sigma^2 @ \mu @ \sigma^2
A priori conjunta @ NX @ \mu,\sigma^2 @ 0
Posterior conjunta @ NX @ \mu,\sigma^2\mid\underline{y} @ n
Marginal de μ @ T @ \mu\mid\underline{y} @ \nu_n @ \mu_n @ \sqrt{\sigma_n^2/k_n}
Marginal de σ² @ CI @ \sigma^2\mid\underline{y} @ \nu_n @ \sigma_n^2
```r
 # código del profesor (Ejemplo 16)
n <- 20
y.mean <- 11.5
s2 <- 0.3567^2

mu.0 <- 12
k0 <- 2
v0 <- 3
sigma2.0 <- 4

mu.n <- (k0/(k0 + n))*mu.0 + (n/(k0 + n))*y.mean
kn <- k0 + n
vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + (n - 1)*s2 + (k0*n/(k0 + n))*(y.mean - mu.0)^2)/vn

mu.n
kn
vn
sigma2.n

 # Pregunta 1: Intervalo de credibilidad al 95% para la media

mu.n + c(-1, 1)*qt(0.975, df = vn)* sqrt(sigma2.n/kn)

q1 <- qst(0.025, mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
q1
q2 <- qst(0.975, mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
q2

 # Pregunta 2: Intervalo de credibilidad al 95% para la varianza

q1 <- qinvchisq(0.025, nu = vn, tau = sigma2.n)
q1
q2 <- qinvchisq(0.975, nu = vn, tau = sigma2.n)
q2

 # Pregunta 3: Simulacion

set.seed(200)
RNGkind(sample.kind = "Rejection")
sigma2 <- rinvchisq(1000, nu = vn, tau = sigma2.n)
mu <- rnorm(1000, mean = mu.n, sd = sqrt(sigma2/kn))

 # Pregunta 4:

hist(mu, freq = FALSE)
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
# Ejemplo 16: normal con priori conjugada
n, y_mean, s2 = 20, 11.5, 0.3567**2
mu_0, k0, v0, sigma2_0 = 12, 2, 3, 4
mu_n = k0/(k0 + n)*mu_0 + n/(k0 + n)*y_mean
kn, vn = k0 + n, v0 + n
sigma2_n = (v0*sigma2_0 + (n - 1)*s2 + k0*n/(k0 + n)*(y_mean - mu_0)**2)/vn
print(round(mu_n, 5), kn, vn, round(sigma2_n, 7))
c = [0.025, 0.975]
print(stats.t.ppf(c, vn, mu_n, np.sqrt(sigma2_n/kn)).round(5))   # Pregunta 1: la media
print(chi2inv(vn, sigma2_n).ppf(c).round(7))                     # Pregunta 2: la varianza
# Preguntas 3 y 4: simular la varianza y, con ella, la media
rng = np.random.default_rng(200)
sigma2 = chi2inv(vn, sigma2_n).rvs(1000, random_state=rng)
mu = rng.normal(mu_n, np.sqrt(sigma2/kn))
plt.hist(mu, density=True); plt.show()
#> 11.54545 22 23 0.6466091
#> [11.19081 11.9001 ]
#> [0.3905913 1.2723568]
```
:::

> **💡 Pistas**
>
> - Los datos ya vienen resumidos.
> - 90 % deja 0.05 por cola; 97 % deja 0.015.
> - Mira si el intervalo de la media queda por encima de 8.

**Solución**

**Variable:** $y$: concentración del químico (ppm). $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y>0$; se modela con una normal, que va en $\mathbb R$. **Parámetros:** $\mu\in\mathbb R$, $\sigma^2>0$

:::paso f Paso 1. Dist. fundamental
? cómo se genera **una** observación.
+ Partimos de
$$\fu{y\mid\mu,\sigma^2\sim\mathcal N(\mu,\sigma^2)}$$
:::

:::paso v Paso 2. Verosimilitud
? la información de toda la muestra.
+ Partimos del producto de las $n$ normales
$$\ve{L(\mu,\sigma^2\mid\y)\propto\prod_{i=1}^n\frac1\sigma e^{-\frac{(y_i-\mu)^2}{2\sigma^2}}=\sigma^{-n}\exp\left\{-\frac{\sum(y_i-\mu)^2}{2\sigma^2}\right\}}$$
+ Sumamos y restamos $\bar y$; el término cruzado se anula porque $\sum(y_i-\bar y)=0$
$$\sum(y_i-\mu)^2=\underbrace{\sum(y_i-\bar y)^2}_{(n-1)s^2}+n(\mu-\bar y)^2$$
+ Queda
$$\ve{L(\mu,\sigma^2\mid\y)\propto\sigma^{-n}\exp\left\{-\frac{(n-1)s^2+n(\mu-\bar y)^2}{2\sigma^2}\right\}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe antes de los datos.
+ Partimos de la conjugada
$$\ap{\mu\mid\sigma^2\sim\mathcal N\left(8,\frac{\sigma^2}{2}\right),\qquad\sigma^2\sim\chi^2\text{-inv}(2,\;5)}$$
+ Identificamos $\ap{\mu_0=8,\ k_0=2,\ \nu_0=2,\ \sigma_0^2=5}$ y $\ve{n=30,\ \bar y=8.5,\ s^2=0.5625}$
:::

:::paso p Paso 4. Dist. posterior
? las dos marginales y sus cuatro parámetros.
+ Partimos de priori × verosimilitud
$$\po{\begin{gathered}f(\mu,\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac{\nu_0+n+1}{2}+1\right)}\\\times\exp\left\{-\frac{\begin{gathered}\nu_0\sigma_0^2+(n-1)s^2\\+n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2\end{gathered}}{2\sigma^2}\right\}\end{gathered}}$$
+ Se completa el cuadrado en $\mu$ (álgebra en la demostración 10)
$$n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2=k_n(\mu-\mu_n)^2+\frac{k_0n}{k_n}(\bar y-\mu_0)^2$$
+ con
$$\mu_n=\frac{k_0\mu_0+n\bar y}{k_0+n},\qquad k_n=k_0+n,\qquad\nu_n=\nu_0+n$$
+ Lo que no tiene $\mu$ se junta y se llama $\nu_n\sigma_n^2$
$$\nu_n\sigma_n^2=\nu_0\sigma_0^2+(n-1)s^2+\frac{k_0n}{k_n}(\bar y-\mu_0)^2$$
+ Para $\sigma^2$ se integra $\mu$: el núcleo normal vale $\sqrt{2\pi\sigma^2/k_n}\propto(\sigma^2)^{1/2}$ y se suma al exponente
$$\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac{\nu_n}{2}+1\right)}e^{-\frac{\nu_n\sigma_n^2}{2\sigma^2}}}$$
+ Para $\mu$ se integra $\sigma^2$: núcleo gamma inversa con $a=\frac{\nu_n+1}{2}$ y $b=\frac{\nu_n\sigma_n^2+k_n(\mu-\mu_n)^2}{2}$, que vale $\Gamma(a)\,b^{-a}$
$$\po{f(\mu\mid\y)\propto\left[\nu_n\sigma_n^2+k_n(\mu-\mu_n)^2\right]^{-\frac{\nu_n+1}{2}}}$$
+ Sacamos $\nu_n\sigma_n^2$, que es constante. Queda el núcleo de una $t_{\nu_n}$
$$\po{f(\mu\mid\y)\propto\left[1+\frac{1}{\nu_n}\,\frac{(\mu-\mu_n)^2}{\sigma_n^2/k_n}\right]^{-\frac{\nu_n+1}{2}}}$$
+ Reemplazamos: media y tamaños
$$\mu_n=\frac{\ap{2\cdot8}+\ve{30\cdot8.5}}{\ap{2}+\ve{30}}=8.46875,\qquad k_n=2+30=32,\qquad\nu_n=2+30=32$$
+ Suma de cuadrados: priori + muestra + distancia entre medias
$$\nu_n\sigma_n^2=\ap{2\cdot5}+\ve{29\cdot0.5625}+\frac{2\cdot30}{32}(8.5-8)^2=26.78125$$
+ Dividimos entre $\nu_n=32$
$$\po{\sigma_n^2=0.836914}$$
+ Queda
$$\boxed{\po{\begin{gathered}\mu\mid\y\sim t_{32}\left(8.46875,\;\frac{0.836914}{32}\right)\\\sigma^2\mid\y\sim\chi^2\text{-inv}(32,\;0.836914)\end{gathered}}}$$
:::

:::paso p Paso 5. Intervalos
? 90 % para $\mu$ y 97 % para $\sigma^2$.
+ Central: se deja 0.05 en cada cola para $\mu$ y 0.015 para $\sigma^2$
```r
library(LaplacesDemon)   # qst
library(extraDistr)      # qinvchisq
y.mean <- 8.5; s2 <- 0.75^2; n <- 30      # cambia: datos resumidos
mu.0 <- 8; k0 <- 2; v0 <- 2; sigma2.0 <- 5     # cambia: la priori
mu.n <- (k0/(k0 + n))*mu.0 + (n/(k0 + n))*y.mean
kn <- k0 + n; vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + (n - 1)*s2 + (k0*n/(k0 + n))*(y.mean - mu.0)^2)/vn
c(mu.n, kn, vn, sigma2.n)
qst(c(0.05, 1 - 0.05), mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
qinvchisq(c(0.015, 1 - 0.015), nu = vn, tau = sigma2.n)
#> [1]  8.4687500 32.0000000 32.0000000  0.8369141
#> [1] 8.194813 8.742687
#> [1] 0.5174809 1.5601063
```
```python
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
y_mean = 8.5; s2 = 0.75**2; n = 30   # datos resumidos
mu_0 = 8; k0 = 2; v0 = 2; sigma2_0 = 5   # la priori
mu_n = (k0*mu_0 + n*y_mean)/(k0 + n)
kn = k0 + n; vn = v0 + n
sigma2_n = (v0*sigma2_0 + (n - 1)*s2 + k0*n/(k0 + n)*(y_mean - mu_0)**2)/vn
print(round(mu_n, 6), kn, vn, round(sigma2_n, 7))
print(stats.t.ppf([0.05, 0.95], vn, mu_n, np.sqrt(sigma2_n/kn)))
print(chi2inv(vn, sigma2_n).ppf([0.015, 0.985]))
#> 8.46875 32 32 0.8369141
#> [8.19481323 8.74268677]
#> [0.51748091 1.5601063 ]
```
:::

Todo el intervalo de $\mu$ está por encima de 8, así que **hay evidencia de un aumento**.

### 8. Pregunta 8: cruce de conejos

> **Enunciado**
>
> Un cruce da descendencia blanca, negra o gris. En 8 conejos: 5 blancos, 2 negros, 1 gris. Calcular $\Pr(\theta_1>\theta_2+\theta_3\mid\underline y)$ simulando 5000 valores, con:
>
> **a.** Priori $D(1,1,1)$ y `set.seed(4813)`. **b.** Priori $D(8,4,4)$ y `set.seed(7902)`.

:::dist
Fundamental @ M @ \underline{y}\mid\underline{\theta} @ n
A priori @ D @ \underline{\theta} @ \alpha_j
Posterior @ D @ \underline{\theta}\mid\underline{y} @ \alpha_j^*
~ `rdirichlet` está en los dos paquetes y simulan distinto. En el script del profesor `extraDistr` ya está cargado (Ejemplo 15) y es el que se usa: con él salen las respuestas de la hoja.
```r
 # código del profesor (Ejemplo 17)
 # Pregunta 1: Parametros de la distribucion posterior

y1 <- 660
y2 <- 581
y3 <- 329
alpha.1 <- 2
alpha.2 <- 2
alpha.3 <- 2

alpha.post.1 <- alpha.1 + y1
alpha.post.2 <- alpha.2 + y2
alpha.post.3 <- alpha.3 + y3

alpha.post.1
alpha.post.2
alpha.post.3

 # Pregunta 2: Simulacion de valores a partir de la distribucion posterior

library(LaplacesDemon)
RNGkind(sample.kind = "Rejection")
set.seed(300)
theta <- rdirichlet(1000, alpha = c(alpha.post.1, alpha.post.2, alpha.post.3))
head(theta)

hist(theta[, 1] - theta[, 2], freq = FALSE, xlab = "theta1 - theta2",
     main = "Histograma de theta1 - theta2")

mean(theta[, 1] - theta[, 2] > 0)
```
```python
import matplotlib.pyplot as plt
import numpy as np
# Ejemplo 17: multinomial con priori Dirichlet
y = np.array([660, 581, 329])
alpha = np.array([2, 2, 2])
alpha_post = alpha + y
print(alpha_post)

# Simulación de la posterior
rng = np.random.default_rng(300)
theta = rng.dirichlet(alpha_post, 1000)
print(theta[:6].round(7))
dif = theta[:, 0] - theta[:, 1]                   # Python cuenta desde 0
plt.hist(dif, density=True); plt.title('theta1 - theta2'); plt.show()
print((dif > 0).mean())
#> [662 583 331]
#> [[0.4181079 0.3715002 0.2103919]
#>  [0.4126034 0.3813229 0.2060737]
#>  [0.4152985 0.3799246 0.204777 ]
#>  [0.4190928 0.3726783 0.208229 ]
#>  [0.3940241 0.390333  0.2156429]
#>  [0.4362141 0.3617626 0.2020233]]
#> 0.987
```
:::

> **💡 Pistas**
>
> - Multinomial con priori Dirichlet: se suman los conteos.
> - Se simulan vectores θ de la posterior.
> - θ1 > θ2 + θ3 equivale a θ1 > 0.5.

**Solución**

**Variable:** $\underline y=(y_1,y_2,y_3)$: conejos blancos, negros y grises; $y_j\in\{0,\dots,8\}$, $\sum y_j=8$. $\underline y=(5,2,1)$

:::paso f Paso 1. Dist. fundamental
? cómo se reparten las observaciones en categorías.
+ Partimos de
$$\fu{\underline y\mid\underline\theta\sim M(8,\underline\theta)},\qquad\textstyle\sum\theta_j=1$$
:::

:::paso v Paso 2. Verosimilitud
? solo lo que tiene $\theta$.
+ Partimos de la multinomial. El coeficiente no depende de $\theta$: se tacha
$$\ve{L=\cancel{\frac{8!}{y_1!\,y_2!\,y_3!}}\,\theta_1^{y_1}\theta_2^{y_2}\theta_3^{y_3}}$$
+ Queda
$$\ve{L(\underline\theta\mid\y)\propto\prod_j\theta_j^{y_j}}$$
:::

:::paso a Paso 3. Dist. a priori
? las dos prioris Dirichlet.
+ Partimos de
$$\ap{f(\underline\theta)\propto\prod_j\theta_j^{\alpha_j-1}}$$
+ a) $\ap{D(1,1,1)}$  b) $\ap{D(8,4,4)}$
:::

:::paso p Paso 4. Dist. posterior
? priori × verosimilitud.
+ Se suman los exponentes
$$\po{f(\underline\theta\mid\y)\propto\prod_j\theta_j^{\alpha_j+y_j-1}}$$
+ Queda
$$\boxed{\po{\text{a) }D(6,3,2),\qquad\text{b) }D(13,6,5)}}$$
:::

:::paso p Paso 5 (a). Simulación
? la proporción de simulaciones que cumplen.
```r
library(extraDistr)                                            # cambia: el rdirichlet de este paquete
RNGkind(sample.kind = "Rejection")
set.seed(4813)                                                 # cambia: semilla
theta <- rdirichlet(5000, alpha = c(1, 1, 1) + c(5, 2, 1))     # cambia: parámetros posteriores
mean(theta[, 1] > theta[, 2] + theta[, 3])                     # cambia: el evento pedido
#> [1] 0.6326
```
```python
import numpy as np
rng = np.random.default_rng(4813)
theta = rng.dirichlet([1 + 5, 1 + 2, 1 + 1], 5000)   # priori más conteos
print((theta[:, 0] > theta[:, 1] + theta[:, 2]).mean().round(4))   # Python cuenta desde 0
#> 0.6258
```
+ 📝 Si solo se carga `LaplacesDemon`, con la misma semilla sale 0.616 (y 0.6574 en b): también son correctas, pero no son las de la hoja
:::

:::paso p Paso 6 (b). Con la otra priori
? lo mismo.
```r
set.seed(7902)
theta <- rdirichlet(5000, alpha = c(8, 4, 4) + c(5, 2, 1))     # cambia: priori y semilla
mean(theta[, 1] > theta[, 2] + theta[, 3])
#> [1] 0.6464
```
```python
theta = rng.dirichlet([8 + 5, 4 + 2, 4 + 1], 5000)
print((theta[:, 0] > theta[:, 1] + theta[:, 2]).mean().round(4))
#> 0.6668
```
:::

:::paso p Paso 7. Comprobación exacta
? saber cuánto es error de simulación. No está en las diapositivas: se deduce la marginal de la Dirichlet.
+ Como $\sum\theta_j=1$, el evento es $\theta_1>0.5$. Falta la marginal de $\theta_1$: se integra $\theta_2$, con $\theta_3=1-\theta_1-\theta_2$
$$\po{f(\theta_1\mid\y)\propto\theta_1^{\alpha_1^*-1}\int_0^{1-\theta_1}\theta_2^{\alpha_2^*-1}(1-\theta_1-\theta_2)^{\alpha_3^*-1}d\theta_2}$$
+ Con $b=1-\theta_1$ y
$$\int_0^b t^{p-1}(b-t)^{q-1}dt=\frac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}\,b^{p+q-1}$$
+ Queda el núcleo de una Beta
$$\po{f(\theta_1\mid\y)\propto\theta_1^{\alpha_1^*-1}(1-\theta_1)^{\alpha_2^*+\alpha_3^*-1}\;\Rightarrow\;\theta_1\mid\y\sim\mathcal{BE}(\alpha_1^*,\;\alpha_2^*+\alpha_3^*)}$$
```r
1 - pbeta(0.5, 6, 5)
1 - pbeta(0.5, 13, 11)
#> [1] 0.6230469
#> [1] 0.6611803
```
```python
from scipy import stats
print(stats.beta.sf(0.5, 6, 5).round(7))     # el valor exacto
print(stats.beta.sf(0.5, 13, 11).round(7))
#> 0.6230469
#> 0.6611803
```
:::

### 9. Pregunta 9: momentos de la beta

> **Enunciado**
>
> Con $\int_0^1u^{\alpha-1}(1-u)^{\beta-1}du=\dfrac{\Gamma(\alpha)\Gamma(\beta)}{\Gamma(\alpha+\beta)}$ y $Z\sim$ beta$(\alpha,\beta)$:
>
> **a.** Hallar $E[Z^m(1-Z)^n]$ para $m,n$ enteros no negativos. **b.** Obtener la media y la varianza de $Z$.

:::dist
Distribución de Z @ BE @ z @ \alpha @ \beta
= Del enunciado @ \int_0^1u^{\alpha-1}(1-u)^{\beta-1}du=\frac{\Gamma(\alpha)\Gamma(\beta)}{\Gamma(\alpha+\beta)}
~ El profesor no dio código para este tema: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - La esperanza es la integral de la función por la densidad.
> - Al juntar bases queda otra integral beta.
> - Usa Γ(a+1) = aΓ(a).

**Solución**

**Variable:** $Z\in(0,1)$, con parámetros $\alpha,\beta>0$

:::paso f Paso 1 (a). Plantear y reconocer la integral
? $E[Z^m(1-Z)^n]$.
+ Partimos de la definición
$$E=\int_0^1z^m(1-z)^n\;\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}z^{\alpha-1}(1-z)^{\beta-1}dz$$
+ Sale la constante y se juntan bases
$$=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\int_0^1z^{\alpha+m-1}(1-z)^{\beta+n-1}dz$$
+ Es la integral dada con $\alpha+m$ y $\beta+n$. Queda
$$\boxed{E[Z^m(1-Z)^n]=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\cdot\frac{\Gamma(\alpha+m)\Gamma(\beta+n)}{\Gamma(\alpha+\beta+m+n)}}$$
:::

:::paso n Paso 2 (b). Media
? el caso $m=1$, $n=0$.
+ Reemplazamos y usamos $\Gamma(a+1)=a\,\Gamma(a)$
$$E[Z]=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\cancel{\Gamma(\beta)}}\cdot\frac{\Gamma(\alpha+1)\cancel{\Gamma(\beta)}}{\Gamma(\alpha+\beta+1)}=\frac{\cancel{\Gamma(\alpha+\beta)}}{\cancel{\Gamma(\alpha)}}\cdot\frac{\alpha\,\cancel{\Gamma(\alpha)}}{(\alpha+\beta)\cancel{\Gamma(\alpha+\beta)}}$$
+ Queda
$$\boxed{E[Z]=\frac{\alpha}{\alpha+\beta}}$$
:::

:::paso n Paso 3 (b). Varianza
? $E[Z^2]-E[Z]^2$.
+ Con $m=2$, $n=0$, y usando dos veces $\Gamma(a+1)=a\,\Gamma(a)$
$$E[Z^2]=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)}\cdot\frac{\Gamma(\alpha+2)}{\Gamma(\alpha+\beta+2)},\qquad\Gamma(\alpha+2)=(\alpha+1)\,\alpha\,\Gamma(\alpha)$$
+ Se tachan $\Gamma(\alpha)$ y $\Gamma(\alpha+\beta)$
$$E[Z^2]=\frac{\alpha(\alpha+1)}{(\alpha+\beta)(\alpha+\beta+1)}$$
+ Restamos el cuadrado de la media
$$\text{Var}(Z)=\frac{\alpha(\alpha+1)}{(\alpha+\beta)(\alpha+\beta+1)}-\frac{\alpha^2}{(\alpha+\beta)^2}$$
+ Común denominador $(\alpha+\beta)^2(\alpha+\beta+1)$; el numerador es
$$\alpha\big[(\alpha+1)(\alpha+\beta)-\alpha(\alpha+\beta+1)\big]=\alpha\big[\cancel{\alpha^2}+\cancel{\alpha\beta}+\cancel{\alpha}+\beta-\cancel{\alpha^2}-\cancel{\alpha\beta}-\cancel{\alpha}\big]=\alpha\beta$$
+ Queda
$$\boxed{\text{Var}(Z)=\frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}}$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
from scipy.special import gamma
a, b, m, n = 2.5, 4, 2, 3   # valores inventados
z = stats.beta(a, b)
# a. la integral, y la fórmula
print(round(quad(lambda u: u**m * (1 - u)**n * z.pdf(u), 0, 1)[0], 6),
      round(gamma(a + b) / (gamma(a) * gamma(b)) * gamma(a + m) * gamma(b + n) / gamma(a + b + m + n), 6))
# b. media y varianza: con integrales, y con las fórmulas
media = quad(lambda u: u * z.pdf(u), 0, 1)[0]
print(round(media, 5), round(a / (a + b), 5))
print(round(quad(lambda u: (u - media)**2 * z.pdf(u), 0, 1)[0], 5), round(a * b / ((a + b)**2 * (a + b + 1)), 5))
#> 0.025403 0.025403
#> 0.38462 0.38462
#> 0.03156 0.03156
```

### 10. Pregunta 10: marginales de la Dirichlet

> **Enunciado**
>
> Sea $\underline\theta=(\theta_1,\dots,\theta_k)\sim D(\alpha_1,\dots,\alpha_k)$ y $\alpha_0=\sum\alpha_i$.
>
> **a.** Demostrar que $\theta_j\sim\mathcal{BE}(\alpha_j,\alpha_0-\alpha_j)$. Sugerencia: $\int_0^b\theta^{p-1}(b-\theta)^{q-1}d\theta=\dfrac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}b^{p+q-1}$.
>
> **b.** Demostrar que $(\theta_i,\theta_j,1-\theta_i-\theta_j)\sim D(\alpha_i,\alpha_j,\alpha_0-\alpha_i-\alpha_j)$.

:::dist
Distribución conjunta @ D @ \underline{\theta} @ \alpha_j
= Del enunciado @ \int_0^b\theta^{p-1}(b-\theta)^{q-1}d\theta=\frac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}\,b^{p+q-1}
~ Es una demostración: se desarrolla a mano. El código del profesor para la Dirichlet (Ejemplo 17) está en la pregunta 8.
:::

> **💡 Pistas**
>
> - No integres todo de golpe: integra una componente y mira qué queda.
> - La última componente es 1 menos las demás.
> - Al integrar una, sus α se suman.

**Solución**

**Variable:** $\theta_j\in(0,1)$, $\sum\theta_j=1$

:::paso f Paso 1. La densidad
? dejar explícita la restricción.
+ Partimos de la Dirichlet, con $\theta_k=1-\theta_1-\dots-\theta_{k-1}$
$$f\propto\theta_1^{\alpha_1-1}\cdots\theta_{k-2}^{\alpha_{k-2}-1}\;\theta_{k-1}^{\alpha_{k-1}-1}(b-\theta_{k-1})^{\alpha_k-1},\qquad b=1-\theta_1-\dots-\theta_{k-2}$$
:::

:::paso p Paso 2. Integrar una componente
? eliminar $\theta_{k-1}$.
+ Partimos de la sugerencia con $p=\alpha_{k-1}$ y $q=\alpha_k$
$$\int_0^b\theta_{k-1}^{\alpha_{k-1}-1}(b-\theta_{k-1})^{\alpha_k-1}d\theta_{k-1}\propto b^{\alpha_{k-1}+\alpha_k-1}$$
+ Queda una Dirichlet con una categoría menos: las dos últimas se **juntan**
$$\boxed{(\theta_1,\dots,\theta_{k-2},\,b)\sim D(\alpha_1,\dots,\alpha_{k-2},\;\alpha_{k-1}+\alpha_k)}$$
+ El orden de las categorías es arbitrario, así que se puede juntar cualquier par
:::

:::paso p Paso 3 (a). Repetir hasta dos categorías
? dejar solo $\theta_j$ y el resto.
+ Se juntan todas las categorías distintas de $j$; sus parámetros suman $\alpha_0-\alpha_j$
+ Una Dirichlet de dos categorías es una Beta. Queda
$$\boxed{\theta_j\sim\mathcal{BE}(\alpha_j,\;\alpha_0-\alpha_j)}\;\;\blacksquare$$
:::

:::paso p Paso 4 (b). Parar en tres categorías
? conservar $\theta_i$ y $\theta_j$.
+ Se juntan todas las que no son $i$ ni $j$
+ Queda
$$\boxed{(\theta_i,\theta_j,1-\theta_i-\theta_j)\sim D(\alpha_i,\;\alpha_j,\;\alpha_0-\alpha_i-\alpha_j)}\;\;\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad, dblquad
al = np.array([2, 3, 1.5, 2.5]); a0 = al.sum()   # k = 4, valores inventados
f = lambda t1, t2, t3: stats.dirichlet.pdf([t1, t2, t3, 1 - t1 - t2 - t3], al)
# a. densidad de theta1 en 0.3: integrando theta2 y theta3, y con la beta
marg = dblquad(lambda t3, t2: f(0.3, t2, t3), 0, 0.7, 0, lambda t2: 0.7 - t2)[0]
print(round(marg, 4), round(stats.beta.pdf(0.3, al[0], a0 - al[0]), 4))
# b. densidad de (theta1, theta2) en (0.3, 0.4): integrando theta3, y con la Dirichlet de tres categorías
marg = quad(lambda t3: f(0.3, 0.4, t3), 0, 0.3)[0]
print(round(marg, 4), round(stats.dirichlet.pdf([0.3, 0.4, 0.3], [al[0], al[1], a0 - al[0] - al[1]]), 4))
#> 1.9765 1.9765
#> 4.3546 4.3546
```

### 11. Pregunta 11: haplotipos en vacas Holstein

> **Enunciado**
>
> Un haplotipo es una combinación de alelos en diferentes loci que se heredan juntos. Se han descrito 5 haplotipos con efecto sobre la fertilidad de las vacas Holstein. Número de vacas portadoras de cada uno, sobre un total de 29474 animales genotipados:
>
> | Haplotipo | Portadores |
> |---|---|
> | HH1 | 1135 |
> | HH2 | 255 |
> | HH3 | 841 |
> | HH4 | 827 |
> | HH5 | 533 |
>
> **a.** Hallar la distribución posterior con una priori conjugada de parámetros todos iguales a 4.
>
> **b.** Probabilidad posterior de que la proporción del haplotipo HH3 supere el 23 %.
>
> **c.** Calcular aproximadamente $\Pr\left(\dfrac{\theta_1}{\theta_2}-\dfrac{\theta_3}{\theta_4}\le3.5\mid\underline y\right)$ simulando 3000 valores con `set.seed(5834)`.

:::dist
Fundamental @ M @ \underline{y}\mid\underline{\theta} @ n
A priori @ D @ \underline{\theta} @ \alpha_j
Posterior @ D @ \underline{\theta}\mid\underline{y} @ \alpha_j^*
~ `rdirichlet` está en los dos paquetes y simulan distinto. En el script del profesor `extraDistr` ya está cargado (Ejemplo 15) y es el que se usa: con él salen las respuestas de la hoja.
```r
 # código del profesor (Ejemplo 17)
 # Pregunta 1: Parametros de la distribucion posterior

y1 <- 660
y2 <- 581
y3 <- 329
alpha.1 <- 2
alpha.2 <- 2
alpha.3 <- 2

alpha.post.1 <- alpha.1 + y1
alpha.post.2 <- alpha.2 + y2
alpha.post.3 <- alpha.3 + y3

alpha.post.1
alpha.post.2
alpha.post.3

 # Pregunta 2: Simulacion de valores a partir de la distribucion posterior

library(LaplacesDemon)
RNGkind(sample.kind = "Rejection")
set.seed(300)
theta <- rdirichlet(1000, alpha = c(alpha.post.1, alpha.post.2, alpha.post.3))
head(theta)

hist(theta[, 1] - theta[, 2], freq = FALSE, xlab = "theta1 - theta2",
     main = "Histograma de theta1 - theta2")

mean(theta[, 1] - theta[, 2] > 0)
```
```python
import matplotlib.pyplot as plt
import numpy as np
# Ejemplo 17: multinomial con priori Dirichlet
y = np.array([660, 581, 329])
alpha = np.array([2, 2, 2])
alpha_post = alpha + y
print(alpha_post)

# Simulación de la posterior
rng = np.random.default_rng(300)
theta = rng.dirichlet(alpha_post, 1000)
print(theta[:6].round(7))
dif = theta[:, 0] - theta[:, 1]                   # Python cuenta desde 0
plt.hist(dif, density=True); plt.title('theta1 - theta2'); plt.show()
print((dif > 0).mean())
#> [662 583 331]
#> [[0.4181079 0.3715002 0.2103919]
#>  [0.4126034 0.3813229 0.2060737]
#>  [0.4152985 0.3799246 0.204777 ]
#>  [0.4190928 0.3726783 0.208229 ]
#>  [0.3940241 0.390333  0.2156429]
#>  [0.4362141 0.3617626 0.2020233]]
#> 0.987
```
:::

> **💡 Pistas**
>
> - La respuesta usa solo a los portadores: n es la suma de los cinco.
> - θ3 sola tiene distribución Beta.
> - La diferencia de razones no tiene fórmula: se simula.

**Solución**

📝 El enunciado da 29474 animales, pero sus respuestas salen usando **solo los 3591 portadores**. En la pizarra la priori figura como $D(1,4,4,1,1)$ y $n=28174$; la posterior anotada corresponde a todos iguales a 4.

**Variable:** $\underline y=(y_1,\dots,y_5)$: portadores de cada haplotipo; $\sum y_j=3591$. $\theta_j$: proporción de HH$j$ **entre los portadores**

:::paso f Paso 1. Dist. fundamental
? cómo se reparten las observaciones en categorías.
+ Partimos de
$$\fu{\underline y\mid\underline\theta\sim M(3591,\underline\theta)},\qquad\textstyle\sum\theta_j=1$$
:::

:::paso v Paso 2. Verosimilitud
? solo lo que tiene $\theta$.
+ Partimos de la multinomial. El coeficiente no depende de $\theta$: se tacha
$$\ve{L=\cancel{\frac{3591!}{y_1!\cdots y_5!}}\,\theta_1^{y_1}\cdots\theta_5^{y_5}}$$
+ Queda
$$\ve{L(\underline\theta\mid\y)\propto\prod_j\theta_j^{y_j}}$$
:::

:::paso a Paso 3. Dist. a priori
? conjugada con todos iguales.
+ Partimos de
$$\ap{\underline\theta\sim D(4,4,4,4,4),\qquad f(\underline\theta)\propto\prod_{j=1}^5\theta_j^{4-1}}$$
:::

:::paso p Paso 4 (a). Dist. posterior
? sumar los conteos.
+ Partimos de priori × verosimilitud y sumamos exponentes
$$\po{f(\underline\theta\mid\y)\propto\prod_j\theta_j^{4-1}\,\theta_j^{y_j}=\prod_j\theta_j^{(4+y_j)-1}}$$
+ Es el núcleo de una Dirichlet con $\alpha_j^*=4+y_j$
+ Queda
$$\boxed{\po{\underline\theta\mid\y\sim D(1139,\,259,\,845,\,831,\,537)}},\qquad\alpha_0^*=3611$$
:::

:::paso p Paso 5 (b). Probabilidad sobre θ3
? usar su marginal.
+ No está en las diapositivas: se deduce la marginal de $\theta_3$. Se integran las demás, una por vez, con
$$\int_0^b t^{p-1}(b-t)^{q-1}dt=\frac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}\,b^{p+q-1}$$
+ Se integra $\theta_4$ (con $\theta_5$ como lo que sobra): los parámetros de las dos se suman: $831+537=1368$
$$\po{f\propto\theta_1^{1138}\theta_2^{258}\theta_3^{844}(1-\theta_1-\theta_2-\theta_3)^{1368-1}}$$
+ Igual con $\theta_2$: $259+1368=1627$
$$\po{f\propto\theta_1^{1138}\theta_3^{844}(1-\theta_1-\theta_3)^{1627-1}}$$
+ Igual con $\theta_1$: $1139+1627=2766$
$$\po{f(\theta_3\mid\y)\propto\theta_3^{845-1}(1-\theta_3)^{2766-1}}$$
+ Es el núcleo de una Beta. Queda
$$\po{\theta_3\mid\y\sim\mathcal{BE}(845,\;2766)}$$
```r
1 - pbeta(0.23, shape1 = 845, shape2 = 2766)
#> [1] 0.7136314
```
```python
from scipy import stats
print(stats.beta.sf(0.23, 845, 2766).round(7))
#> 0.7136314
```
:::

:::paso p Paso 6 (c). Simulación
? la proporción que cumple.
```r
library(extraDistr)                                                 # cambia: el rdirichlet de este paquete
RNGkind(sample.kind = "Rejection")
set.seed(5834)                                                      # cambia: semilla
theta <- rdirichlet(3000, alpha = c(1139, 259, 845, 831, 537))      # cambia: cinco parámetros
mean(theta[, 1]/theta[, 2] - theta[, 3]/theta[, 4] <= 3.5)          # cambia: el evento pedido
#> [1] 0.6446667
```
```python
import numpy as np
rng = np.random.default_rng(5834)
theta = rng.dirichlet([1139, 259, 845, 831, 537], 3000)
print((theta[:, 0]/theta[:, 1] - theta[:, 2]/theta[:, 3] <= 3.5).mean().round(7))
#> 0.658
```
+ 📝 Si solo se carga `LaplacesDemon`, con la misma semilla sale 0.6333
:::

### 12. Pregunta 12: transformación de la Dirichlet

> **Enunciado**
>
> $\underline y$ es multinomial y $\underline\theta\sim D(\alpha_1,\dots,\alpha_k)$. Sobre la marginal posterior de $(\theta_1,\theta_2,1-\theta_1-\theta_2)$ se definen $(\alpha,\beta)=\left(\dfrac{\theta_1}{\theta_1+\theta_2},\ \theta_1+\theta_2\right)$.
>
> **a.** Demostrar que $\alpha$ y $\beta$ son independientes.
>
> **b.** Demostrar que $\alpha\mid\underline y\sim\mathcal{BE}(y_1+\alpha_1,\ y_2+\alpha_2)$ y $\beta\mid\underline y\sim\mathcal{BE}(y_1+y_2+\alpha_1+\alpha_2,\ y^*+\alpha^*)$, con $y^*=y_3+\dots+y_k$ y $\alpha^*=\alpha_3+\dots+\alpha_k$.

:::dist
Fundamental @ M @ \underline{y}\mid\underline{\theta} @ n
A priori @ D @ \underline{\theta} @ \alpha_j
Posterior @ D @ \underline{\theta}\mid\underline{y} @ \alpha_j^*
~ Es una demostración: se desarrolla a mano. El código del profesor para la Dirichlet (Ejemplo 17) está en la pregunta 8.
:::

> **💡 Pistas**
>
> - Primero escribe la marginal posterior de las tres categorías (pregunta 10).
> - Despeja θ1 y θ2 en función de α y β, y halla el jacobiano.
> - Si la densidad se separa en un factor de α por uno de β, son independientes.

**Solución**

**Variable:** $\underline y=(y_1,\dots,y_k)$, conteos en $k$ categorías; $y_j\in\{0,\dots,n\}$, $\sum y_j=n$. **Parámetros:** $\theta_j>0$, $\sum\theta_j=1$; de ellos salen $\alpha\in(0,1)$ y $\beta\in(0,1)$

:::paso f Paso 1. Dist. fundamental y F.V.
? lo que dicen los datos sobre $\underline\theta$.
+ Partimos de la multinomial; el coeficiente no tiene $\underline\theta$ y se tacha
$$\fu{\underline y\mid\underline\theta\sim M(n,\underline\theta)}\;\Rightarrow\;\ve{L(\underline\theta\mid\y)\propto\theta_1^{y_1}\cdots\theta_k^{y_k}}$$
:::

:::paso a Paso 2. Dist. a priori
? la del enunciado.
+ Sin constantes
$$\ap{f(\underline\theta)\propto\theta_1^{\alpha_1-1}\cdots\theta_k^{\alpha_k-1}}$$
:::

:::paso p Paso 3. Dist. posterior y marginal de partida
? quedarnos con tres categorías: 1, 2 y el resto.
+ Priori × verosimilitud: se suman los exponentes
$$\po{f(\underline\theta\mid\y)\propto\prod_{j=1}^k\theta_j^{y_j+\alpha_j-1}\;\Rightarrow\;\underline\theta\mid\y\sim D(y_1+\alpha_1,\dots,y_k+\alpha_k)}$$
+ No está en las diapositivas: se deduce la marginal de la Dirichlet. Se integran las categorías 3 a $k$ de a dos, con
$$\int_0^b t^{p-1}(b-t)^{q-1}dt=\frac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}\,b^{p+q-1}$$
+ Cada integral deja una Dirichlet con una categoría menos y suma los dos parámetros. Al final, con $a=y_1+\alpha_1$, $b=y_2+\alpha_2$, $c=y^*+\alpha^*$
$$\po{f(\theta_1,\theta_2\mid\y)\propto\theta_1^{a-1}\theta_2^{b-1}(1-\theta_1-\theta_2)^{c-1}}$$
:::

:::paso p Paso 4. Cambio de variable
? pasar a $\alpha$ y $\beta$.
+ Despejamos
$$\theta_1=\alpha\beta,\qquad\theta_2=(1-\alpha)\beta$$
+ Jacobiano
$$\left|\det\begin{bmatrix}\beta&\alpha\\-\beta&1-\alpha\end{bmatrix}\right|=\beta(1-\alpha)+\alpha\beta=\beta$$
+ Reemplazamos, con $1-\theta_1-\theta_2=1-\beta$
$$\po{f(\alpha,\beta\mid\y)\propto(\alpha\beta)^{a-1}\big((1-\alpha)\beta\big)^{b-1}(1-\beta)^{c-1}\,\beta}$$
:::

:::paso p Paso 5 (a y b). Separar factores
? ver que se factoriza.
+ Juntamos las potencias de $\beta$: $(a-1)+(b-1)+1=a+b-1$
$$\po{f(\alpha,\beta\mid\y)\propto\left[\alpha^{a-1}(1-\alpha)^{b-1}\right]\left[\beta^{a+b-1}(1-\beta)^{c-1}\right]}$$
+ El dominio es el cuadrado $(0,1)\times(0,1)$ y la densidad es un producto: **son independientes** $\blacksquare$
+ Cada factor es el núcleo de una Beta. Queda
$$\boxed{\po{\alpha\mid\y\sim\mathcal{BE}(a,\,b),\qquad\beta\mid\y\sim\mathcal{BE}(a+b,\,c)}}\;\;\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
y = np.array([4, 6, 3, 2]); al = np.array([1, 2, 1, 1])   # k = 4, datos inventados
a, b, c = y[0] + al[0], y[1] + al[1], (y[2:] + al[2:]).sum()
post = lambda t1, t2: stats.dirichlet.pdf([t1, t2, 1 - t1 - t2], [a, b, c])
# densidad de (alfa, beta): la de los theta por el jacobiano (beta), y el producto de las dos betas
for alfa, beta in [(0.3, 0.6), (0.5, 0.8)]:
    cambio = post(alfa * beta, (1 - alfa) * beta) * beta
    print(round(cambio, 4), round(stats.beta.pdf(alfa, a, b) * stats.beta.pdf(beta, a + b, c), 4))
#> 8.3074 8.3074
#> 2.9995 2.9995
```

### 13. Pregunta 13: normal con priori normal–gamma inversa

> **Enunciado**
>
> $\underline y$ es una muestra de normal$(\theta,\sigma^2)$, ambos desconocidos. A priori $\theta\mid\sigma^2\sim$ normal$(\mu,\tau\sigma^2)$ y $\sigma^2\sim$ gamma inversa$(\alpha,\beta)$.
>
> **a.** Demostrar que $f(\theta,\sigma^2\mid\underline y)=f_1(\theta\mid\sigma^2,\underline y)f_2(\sigma^2\mid\underline y)$, con $f_1$ normal y $f_2$ gamma inversa, y hallar sus parámetros.
>
> **b.** Demostrar que $f(\theta\mid\underline y)$ es $t$ de Student y hallar sus parámetros.

:::dist
Fundamental @ N @ y\mid\theta,\sigma^2 @ \theta @ \sigma^2
A priori de θ dado σ² @ N @ \theta\mid\sigma^2 @ \mu @ \tau\sigma^2
A priori de σ² @ GI @ \sigma^2 @ \alpha @ \beta
~ Es una demostración: se desarrolla a mano. El código del profesor para la normal con priori conjugada (Ejemplo 16) está en la pregunta 6.
:::

> **💡 Pistas**
>
> - Escribe verosimilitud y priori solo con lo que tiene θ o σ².
> - Completa el cuadrado en θ.
> - Para la marginal, integra σ²: queda una gamma inversa.
> - Al final reconoce la forma $\left[1+\frac{1}{\nu}\left(\frac{x-\mu}{\sigma}\right)^2\right]^{-(\nu+1)/2}$: es una t de Student con $\nu$ grados de libertad, centro $\mu$ y escala $\sigma^2$.

**Solución**

**Variable:** $y\in\mathbb R$, $\underline y=(y_1,\dots,y_n)$. **Parámetros:** $\theta\in\mathbb R$, $\sigma^2>0$

:::paso f Paso 1. Dist. fundamental
? cómo se genera **una** observación.
+ Partimos de
$$\fu{y\mid\theta,\sigma^2\sim\mathcal N(\theta,\sigma^2)}$$
:::

:::paso v Paso 2. Verosimilitud
? la información de la muestra.
+ Partimos del producto de normales
$$\ve{L\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}}$$
+ Sumamos y restamos $\bar y$: $\sum(y_i-\theta)^2=(n-1)s^2+n(\theta-\bar y)^2$. Queda
$$\ve{L\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{(n-1)s^2+n(\theta-\bar y)^2}{2\sigma^2}\right\}}$$
:::

:::paso a Paso 3. Dist. a priori
? el producto de las dos.
+ Partimos de
$$\ap{f(\theta,\sigma^2)\propto(\sigma^2)^{-1/2}e^{-\frac{(\theta-\mu)^2}{2\tau\sigma^2}}\;(\sigma^2)^{-(\alpha+1)}e^{-\beta/\sigma^2}}$$
:::

:::paso p Paso 4 (a). Juntar y completar el cuadrado
? separar lo que tiene $\theta$.
+ Juntamos bases y exponentes
$$\po{\begin{gathered}f\propto(\sigma^2)^{-1/2}(\sigma^2)^{-\left(\alpha+\frac n2+1\right)}\\\times\exp\Big\{-\frac{1}{\sigma^2}\Big[\beta+\frac{(n-1)s^2}{2}\\+\frac{n(\theta-\bar y)^2+(\theta-\mu)^2/\tau}{2}\Big]\Big\}\end{gathered}}$$
+ Desarrollamos lo que tiene $\theta$
$$\begin{gathered}n(\theta-\bar y)^2+\frac{(\theta-\mu)^2}{\tau}\\=\left(n+\tfrac1\tau\right)\theta^2-2\theta\left(n\bar y+\tfrac\mu\tau\right)+n\bar y^2+\tfrac{\mu^2}{\tau}\end{gathered}$$
+ Completamos el cuadrado en $\theta$
$$n(\theta-\bar y)^2+\frac{(\theta-\mu)^2}{\tau}=\left(n+\tfrac1\tau\right)(\theta-\mu^*)^2+\frac{n}{1+n\tau}(\bar y-\mu)^2$$
+ donde
$$\mu^*=\frac{n\bar y+\mu/\tau}{n+1/\tau}=\frac{\mu+n\tau\bar y}{1+n\tau},\qquad\tau^*=\left(n+\tfrac1\tau\right)^{-1}=\frac{\tau}{1+n\tau}$$
:::

:::paso p Paso 5 (a). Factorizar
? reconocer las dos densidades.
+ Un factor tiene $\theta$ (normal) y el otro no (gamma inversa)
$$\po{f\propto\underbrace{(\sigma^2)^{-1/2}e^{-\frac{(\theta-\mu^*)^2}{2\tau^*\sigma^2}}}_{f_1}\;\underbrace{(\sigma^2)^{-(\alpha^*+1)}e^{-\beta^*/\sigma^2}}_{f_2}}$$
+ Queda
$$\boxed{\po{\theta\mid\sigma^2,\y\sim\mathcal N(\mu^*,\;\tau^*\sigma^2),\qquad\sigma^2\mid\y\sim\mathcal{GI}(\alpha^*,\beta^*)}}$$
+ con
$$\alpha^*=\alpha+\frac n2,\qquad\beta^*=\beta+\frac{(n-1)s^2}{2}+\frac{n(\bar y-\mu)^2}{2(1+n\tau)}\;\;\blacksquare$$
:::

:::paso p Paso 6 (b). Marginal de θ
? integrar $\sigma^2$.
+ Partimos de
$$\po{f(\theta\mid\y)\propto\int_0^\infty(\sigma^2)^{-\left(\alpha^*+\frac12+1\right)}\exp\left\{-\frac{\beta^*+\frac{(\theta-\mu^*)^2}{2\tau^*}}{\sigma^2}\right\}d\sigma^2}$$
+ Núcleo de una gamma inversa: $\int_0^\infty x^{-(a+1)}e^{-b/x}dx=\Gamma(a)\,b^{-a}$
$$\propto\left[\beta^*+\frac{(\theta-\mu^*)^2}{2\tau^*}\right]^{-\left(\alpha^*+\frac12\right)}$$
+ Sacamos $\beta^*$ y ordenamos como una t
$$\po{f(\theta\mid\y)\propto\left[1+\frac{1}{2\alpha^*}\,\frac{(\theta-\mu^*)^2}{\beta^*\tau^*/\alpha^*}\right]^{-\frac{2\alpha^*+1}{2}}}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal T_{2\alpha^*}\left(\mu^*,\;\frac{\beta^*\tau^*}{\alpha^*}\right)}}\;\;\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad, dblquad
y = np.array([4.1, 5.3, 6.0, 4.8]); n, m, s2 = len(y), y.mean(), y.var(ddof=1)   # datos inventados
mu, tau, a, b = 4, 2, 3, 2
mu1, tau1 = (mu + n*tau*m) / (1 + n*tau), tau / (1 + n*tau)
a1, b1 = a + n/2, b + (n - 1)*s2/2 + n*(m - mu)**2 / (2*(1 + n*tau))
nucleo = lambda t, v: np.prod(stats.norm.pdf(y, t, np.sqrt(v))) * stats.norm.pdf(t, mu, np.sqrt(tau * v)) * stats.invgamma.pdf(v, a, scale=b)
k = dblquad(nucleo, 0, np.inf, -20, 30)[0]   # la integral doble hace de f(y)
# a. la conjunta en dos puntos: verosimilitud x priori entre k, y normal x gamma inversa
for t, v in [(4.5, 1), (5, 0.6)]:
    print(round(nucleo(t, v) / k, 4), round(stats.norm.pdf(t, mu1, np.sqrt(tau1 * v)) * stats.invgamma.pdf(v, a1, scale=b1), 4))
# b. la marginal de theta en 4.5: integrando sigma2, y con la t (scale es la raíz de la escala)
print(round(quad(lambda v: nucleo(4.5, v), 0, np.inf)[0] / k, 4),
      round(stats.t.pdf(4.5, 2*a1, mu1, np.sqrt(b1 * tau1 / a1)), 4))
#> 0.3179 0.3179
#> 1.5529 1.5529
#> 0.5219 0.5219
```

### 14. Pregunta 14: normal con precisión y priori normal–gamma

> **Enunciado**
>
> $\underline y=(y_1,\dots,y_n)$ es una muestra de normal$(\theta,\phi^{-1})$, ambos desconocidos. A priori $f(\theta,\phi)=f_1(\theta\mid\phi)f_2(\phi)$, con $\theta\mid\phi\sim$ normal$(\mu,(\tau\phi)^{-1})$ y $\phi\sim$ gamma$\left(\frac\alpha2,\frac\beta2\right)$.
>
> **a.** Demostrar que $f(\theta,\phi\mid\underline y)=f_1(\theta\mid\phi,\underline y)f_2(\phi\mid\underline y)$, con $f_1$ normal y $f_2$ gamma, y hallar sus parámetros.
>
> **b.** Demostrar que $f(\theta\mid\underline y)$ es $t$ de Student y hallar sus parámetros.

:::dist
Fundamental @ N @ y\mid\theta,\phi @ \theta @ \phi^{-1}
A priori de θ dado φ @ N @ \theta\mid\phi @ \mu @ (\tau\phi)^{-1}
A priori de φ @ G @ \phi @ \alpha/2 @ \beta/2
~ Es una demostración: se desarrolla a mano. El código del profesor para la normal con priori conjugada (Ejemplo 16) está en la pregunta 6.
:::

> **💡 Pistas**
>
> - Es la pregunta 13 escrita con la precisión φ = 1/σ².
> - Ahora τ multiplica a la precisión, y la gamma lleva α/2 y β/2.
> - Para la marginal, integra φ: queda una gamma.
> - Al final reconoce la forma $\left[1+\frac{1}{\nu}\left(\frac{x-\mu}{\sigma}\right)^2\right]^{-(\nu+1)/2}$: es una t de Student con $\nu$ grados de libertad, centro $\mu$ y escala $\sigma^2$.

**Solución**

**Variable:** $y\in\mathbb R$, $\underline y=(y_1,\dots,y_n)$. **Parámetros:** $\theta\in\mathbb R$, $\phi>0$ (precisión)

:::paso f Paso 1. Dist. fundamental
? cómo se genera **una** observación.
+ Partimos de la normal con varianza $1/\phi$
$$\fu{f(y\mid\theta,\phi)=\frac{\phi^{1/2}}{\sqrt{2\pi}}\,e^{-\frac\phi2(y-\theta)^2}}$$
:::

:::paso v Paso 2. Verosimilitud
? en función de la precisión.
+ Partimos del producto de las $n$ normales
$$\ve{L\propto\phi^{n/2}\exp\left\{-\frac\phi2\sum(y_i-\theta)^2\right\}}$$
+ Sumamos y restamos $\bar y$: $\sum(y_i-\theta)^2=(n-1)s^2+n(\theta-\bar y)^2$. Queda
$$\ve{L\propto\phi^{n/2}\exp\left\{-\frac\phi2\left[(n-1)s^2+n(\theta-\bar y)^2\right]\right\}}$$
:::

:::paso a Paso 3. Dist. a priori
? normal por gamma.
+ Partimos de $\mathcal N(\mu,(\tau\phi)^{-1})$ y $\mathcal G\left(\frac\alpha2,\frac\beta2\right)$, sin constantes
$$\ap{f(\theta,\phi)\propto\phi^{1/2}e^{-\frac{\tau\phi}{2}(\theta-\mu)^2}\;\phi^{\frac\alpha2-1}e^{-\frac\beta2\phi}}$$
:::

:::paso p Paso 4 (a). Juntar y completar el cuadrado
? separar lo que tiene $\theta$.
+ Juntamos bases y exponentes
$$\po{\begin{gathered}f\propto\phi^{1/2}\,\phi^{\frac{\alpha+n}{2}-1}\\\times\exp\Big\{-\frac\phi2\Big[\beta+(n-1)s^2\\+n(\theta-\bar y)^2+\tau(\theta-\mu)^2\Big]\Big\}\end{gathered}}$$
+ Desarrollamos lo que tiene $\theta$
$$\begin{gathered}n(\theta-\bar y)^2+\tau(\theta-\mu)^2\\=(\tau+n)\theta^2-2\theta(\tau\mu+n\bar y)+n\bar y^2+\tau\mu^2\end{gathered}$$
+ Completamos el cuadrado
$$=(\tau+n)(\theta-\mu^*)^2+\frac{\tau n}{\tau+n}(\mu-\bar y)^2$$
+ donde
$$\mu^*=\frac{\tau\mu+n\bar y}{\tau+n},\qquad\tau^*=\tau+n$$
:::

:::paso p Paso 5 (a). Factorizar
? reconocer las dos densidades.
+ Un factor tiene $\theta$ (normal) y el otro no (gamma)
$$\po{f\propto\underbrace{\phi^{1/2}e^{-\frac{\tau^*\phi}{2}(\theta-\mu^*)^2}}_{f_1}\;\underbrace{\phi^{\frac{\alpha^*}{2}-1}e^{-\frac{\beta^*}{2}\phi}}_{f_2}}$$
+ Queda
$$\boxed{\po{\begin{gathered}\theta\mid\phi,\y\sim\mathcal N(\mu^*,(\tau^*\phi)^{-1})\\\phi\mid\y\sim\mathcal G\left(\tfrac{\alpha^*}{2},\tfrac{\beta^*}{2}\right)\end{gathered}}}$$
+ con
$$\begin{gathered}\alpha^*=\alpha+n\\\beta^*=\beta+(n-1)s^2+\frac{\tau n}{\tau+n}(\mu-\bar y)^2\;\;\blacksquare\end{gathered}$$
+ 📝 La respuesta de la hoja escribe $\mathcal{GI}\left(\frac{\alpha^*}{2},\frac{\beta^*}{2}\right)$ para $\phi$. Los parámetros son esos, pero la distribución es **Gamma**: $\phi$ aparece como $e^{-\frac{\beta^*}{2}\phi}$, no como $e^{-\frac{\beta^*}{2\phi}}$, y el propio enunciado pide una gamma
:::

:::paso p Paso 6 (b). Marginal de θ
? integrar $\phi$.
+ Partimos de
$$\po{f(\theta\mid\y)\propto\int_0^\infty\phi^{\frac{\alpha^*+1}{2}-1}\exp\left\{-\frac\phi2\left[\beta^*+\tau^*(\theta-\mu^*)^2\right]\right\}d\phi}$$
+ Núcleo de una gamma: $\int_0^\infty x^{a-1}e^{-bx}dx=\Gamma(a)\,b^{-a}$
$$\propto\left[\beta^*+\tau^*(\theta-\mu^*)^2\right]^{-\frac{\alpha^*+1}{2}}$$
+ Sacamos $\beta^*$, que es constante, y ordenamos como una t
$$\po{f(\theta\mid\y)\propto\left[1+\frac{1}{\alpha^*}\,\frac{(\theta-\mu^*)^2}{\beta^*/(\alpha^*\tau^*)}\right]^{-\frac{\alpha^*+1}{2}}}$$
+ Queda, igual que en la hoja
$$\boxed{\po{\theta\mid\y\sim\mathcal T_{\alpha^*}\left(\mu^*,\;\frac{\beta^*}{\alpha^*\tau^*}\right)}}\;\;\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad, dblquad
y = np.array([4.1, 5.3, 6.0, 4.8]); n, m, s2 = len(y), y.mean(), y.var(ddof=1)   # datos inventados
mu, tau, a, b = 4, 2, 6, 4   # v es la precisión phi
mu1, tau1 = (tau*mu + n*m) / (tau + n), tau + n
a1, b1 = a + n, b + (n - 1)*s2 + tau*n*(mu - m)**2 / (tau + n)
nucleo = lambda t, v: np.prod(stats.norm.pdf(y, t, 1/np.sqrt(v))) * stats.norm.pdf(t, mu, 1/np.sqrt(tau * v)) * stats.gamma.pdf(v, a/2, scale=2/b)
k = dblquad(nucleo, 0, np.inf, -20, 30)[0]   # la integral doble hace de f(y)
# a. la conjunta en dos puntos: verosimilitud x priori entre k, y normal x gamma
for t, v in [(4.5, 1), (5, 0.6)]:
    print(round(nucleo(t, v) / k, 4), round(stats.norm.pdf(t, mu1, 1/np.sqrt(tau1 * v)) * stats.gamma.pdf(v, a1/2, scale=2/b1), 4))
# b. la marginal de theta en 4.5: integrando phi, y con la t (scale es la raíz de la escala)
print(round(quad(lambda v: nucleo(4.5, v), 0, np.inf)[0] / k, 4),
      round(stats.t.pdf(4.5, a1, mu1, np.sqrt(b1 / (a1 * tau1))), 4))
#> 0.6191 0.6191
#> 0.2618 0.2618
#> 0.9296 0.9296
```

### 15. Pregunta 15: marginal de varios Poisson

> **Enunciado**
>
> $y_i\mid\theta_i\sim\mathcal P(\theta_i)$, independientes, $i=1,\dots,p$. Hallar la distribución marginal de $\underline y$ si $\theta_i\sim\mathcal G(\alpha,\beta)$ independientes.

:::dist
Fundamental @ P @ y_i\mid\theta_i @ \theta_i
A priori @ G @ \theta_i @ \alpha @ \beta
```r
 # código del profesor (Ejemplo 9, capítulo 2)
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
> - Halla la marginal de un solo y_i integrando θ_i.
> - Queda un núcleo gamma dentro de la integral.
> - Por independencia, la conjunta es el producto.

**Solución**

**Variable:** $y_i\in\{0,1,2,\dots\}$, $\theta_i>0$

:::paso f Paso 1. Dist. fundamental
? cómo se genera cada $y_i$.
+ Partimos de la Poisson
$$\fu{f(y_i\mid\theta_i)=\frac{\theta_i^{y_i}e^{-\theta_i}}{y_i!}}$$
:::

:::paso a Paso 2. Dist. a priori
? cómo varía cada $\theta_i$.
+ Partimos de la gamma, la misma para todos
$$\ap{f(\theta_i)=\frac{\beta^\alpha}{\Gamma(\alpha)}\theta_i^{\alpha-1}e^{-\beta\theta_i}}$$
:::

:::paso r Paso 3. Marginal de una sola componente
? quitar $\theta_i$. No está en las diapositivas: se deduce.
+ Partimos de la marginal: fundamental × priori, integrando $\theta_i$
$$f(y_i)=\int_0^\infty\fu{\frac{\theta_i^{y_i}e^{-\theta_i}}{y_i!}}\,\ap{\frac{\beta^\alpha}{\Gamma(\alpha)}\theta_i^{\alpha-1}e^{-\beta\theta_i}}\,d\theta_i$$
+ Salen las constantes y se juntan bases
$$=\frac{\beta^\alpha}{\Gamma(\alpha)\,y_i!}\int_0^\infty\theta_i^{y_i+\alpha-1}e^{-(\beta+1)\theta_i}d\theta_i$$
+ Núcleo de una gamma: $\int_0^\infty x^{a-1}e^{-bx}dx=\Gamma(a)\,b^{-a}$
$$=\frac{\beta^\alpha}{\Gamma(\alpha)\,y_i!}\cdot\frac{\Gamma(y_i+\alpha)}{(\beta+1)^{y_i+\alpha}}$$
+ Repartimos el denominador: $(\beta+1)^{y_i+\alpha}=(\beta+1)^{\alpha}(\beta+1)^{y_i}$. Queda
$$\boxed{\pr{f(y_i)=\frac{\Gamma(y_i+\alpha)}{\Gamma(\alpha)\,y_i!}\left(\frac{\beta}{\beta+1}\right)^{\alpha}\left(\frac{1}{\beta+1}\right)^{y_i}}}$$
+ Es la binomial negativa de la tabla de Gelman, con $y_i=0,1,2,\dots$
$$\pr{y_i\sim\mathcal{BN}(\alpha,\beta)}$$
:::

:::paso r Paso 4. Todo el vector
? juntar las $p$ componentes.
+ Los pares $(y_i,\theta_i)$ son independientes entre sí: la integral múltiple se separa en $p$ integrales
$$\pr{f(\underline y)=\prod_{i=1}^p\int_0^\infty f(y_i\mid\theta_i)f(\theta_i)\,d\theta_i=\prod_{i=1}^pf(y_i)}$$
+ Queda
$$\boxed{\pr{f(\underline y)=\prod_{i=1}^p\frac{\Gamma(y_i+\alpha)}{\Gamma(\alpha)\,y_i!}\left(\frac{\beta}{\beta+1}\right)^{\alpha}\left(\frac{1}{\beta+1}\right)^{y_i}}}\;\;\blacksquare$$
:::

### 16. Pregunta 16: Jeffreys con modelos independientes

> **Enunciado**
>
> $y_i\mid\theta_i\sim f_i(y_i\mid\theta_i)$, $i=1,\dots,p$, independientes, y $f_i(\theta_i)$ es la Jeffreys de cada uno. Demostrar que la Jeffreys de $\underline\theta=(\theta_1,\dots,\theta_p)$ es $\prod_{i=1}^pf_i(\theta_i)$.

:::dist
= Jeffreys multiparamétrica @ f(\underline\theta)\propto|\det J(\underline\theta)|^{1/2},\qquad J_{ij}=-E\left[\frac{\partial^2\log f(y\mid\underline\theta)}{\partial\theta_i\,\partial\theta_j}\,\Big|\,\underline\theta\right]
= Con independencia @ f(\underline\theta)=\prod_i f_i(\theta_i),\quad f_i(\theta_i)\propto J(\theta_i)^{1/2}
~ El profesor no dio código para este tema: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - El logaritmo de un producto es una suma.
> - Cada término depende de un solo θ: las cruzadas se anulan.
> - El determinante de una diagonal es el producto.

**Solución**

📝 La hoja escribe el producto hasta $n$ $\left(\prod_{i=1}^{n}\right)$; el número de parámetros es $p$, así que va hasta $p$.

**Variable:** $\underline y=(y_1,\dots,y_p)$, con $\underline\theta=(\theta_1,\dots,\theta_p)$

:::paso f Paso 1. La fundamental conjunta y su logaritmo
? aprovechar que son independientes.
+ Por independencia, la conjunta es el producto
$$\fu{f(\underline y\mid\underline\theta)=\prod_{k=1}^pf_k(y_k\mid\theta_k)}$$
+ Logaritmo: el producto pasa a suma
$$\fu{\log f(\underline y\mid\underline\theta)=\sum_{k=1}^p\log f_k(y_k\mid\theta_k)}$$
:::

:::paso a Paso 2. Qué es cada Jeffreys por separado
? dejar escrito a qué hay que llegar.
+ Con un solo parámetro
$$J_i(\theta_i)=-E\left[\frac{d^2\log f_i(y_i\mid\theta_i)}{d\theta_i^2}\right],\qquad\ap{f_i(\theta_i)\propto J_i(\theta_i)^{1/2}}$$
:::

:::paso a Paso 3. Derivadas de la suma
? ver qué sobrevive.
+ Primera respecto de $\theta_i$: los sumandos con $k\ne i$ son constantes
$$\frac{\partial\log f(\underline y\mid\underline\theta)}{\partial\theta_i}=\frac{\partial\log f_i(y_i\mid\theta_i)}{\partial\theta_i}$$
+ Segunda respecto de $\theta_i$
$$\frac{\partial^2\log f}{\partial\theta_i^2}=\frac{\partial^2\log f_i(y_i\mid\theta_i)}{\partial\theta_i^2}$$
+ Cruzada: lo que quedó no tiene $\theta_j$
$$\frac{\partial^2\log f}{\partial\theta_i\,\partial\theta_j}=0,\qquad i\ne j$$
:::

:::paso a Paso 4. Matriz de información
? los elementos de $J$.
+ Menos la esperanza. La diagonal solo depende de $y_i$
$$J_{ii}=J_i(\theta_i),\qquad J_{ij}=0$$
+ Queda una matriz diagonal
$$J(\underline\theta)=\begin{bmatrix}J_1(\theta_1)&&0\\&\ddots&\\0&&J_p(\theta_p)\end{bmatrix}$$
:::

:::paso a Paso 5. Determinante y raíz
? llegar a la priori.
+ El determinante de una diagonal es el producto
$$\det J(\underline\theta)=\prod_{i=1}^pJ_i(\theta_i)$$
+ La raíz de un producto es el producto de las raíces. Queda
$$\boxed{\ap{f(\underline\theta)\propto\prod_{i=1}^pJ_i(\theta_i)^{1/2}=\prod_{i=1}^pf_i(\theta_i)}}\;\;\blacksquare$$
+ **Cuándo vale:** cuando cada $y_i$ depende solo de su $\theta_i$. En la normal $(\mu,\sigma^2)$ los dos parámetros están en la misma observación: por eso la matriz da $\sigma^{-3}$ y el producto $\sigma^{-2}$
:::

```python
# Comprobación con álgebra: la solución es la de arriba
import sympy as sp
# un ejemplo con p = 2: y1 es Poisson(t1), y2 es exponencial(t2), independientes
t1, t2, y2 = sp.symbols("theta1 theta2 y2", positive=True)
y1 = sp.symbols("y1", integer=True, nonnegative=True)
f1, f2 = t1**y1 * sp.exp(-t1) / sp.factorial(y1), t2 * sp.exp(-t2 * y2)
E = lambda g: sp.simplify(sp.summation(sp.integrate(sp.expand(g * f1 * f2), (y2, 0, sp.oo)), (y1, 0, sp.oo)))
logf = sp.expand_log(sp.log(f1), force=True) + sp.expand_log(sp.log(f2), force=True)
J = sp.hessian(logf, (t1, t2)).applyfunc(lambda h: -E(h))
print(J)                                         # diagonal: las cruzadas son 0
print(sp.sqrt(J.det()), "=", sp.sqrt(J[0, 0]) * sp.sqrt(J[1, 1]))   # la conjunta = el producto de las dos Jeffreys
#> Matrix([[1/theta1, 0], [0, theta2**(-2)]])
#> 1/(sqrt(theta1)*theta2) = 1/(sqrt(theta1)*theta2)
```


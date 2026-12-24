# Modelos multiparamétricos: apuntes revisados

## El esquema del capítulo

### 1. Las etapas con varios parámetros

![foto 1](fotos-revisados/01-261203-WA0183.jpg)

1. **Variable:** qué es $y$ en palabras, la muestra $\underline{y}=(y_1,y_2,\dots,y_n)$ y su dominio.
2. **Dist. fundamental:** $y\mid\underline{\theta}$, con $\underline{\theta}=(\theta_1,\theta_2,\theta_3)$.
3. **F.V.:** $L(\underline{\theta}\mid\underline{y})$
4. **Dist. a priori:** $f(\underline{\theta})=f(\theta_1,\theta_2,\theta_3)$
5. **Dist. posterior conjunta:** $f(\underline{\theta}\mid\underline{y})\propto L(\underline{\theta}\mid\underline{y})\,f(\underline{\theta})$
6. **Dist. posterior marginal:** se integran los parámetros que no interesan (*parámetros de ruido*).

$$f(\theta_1\mid\underline{y})=\int_{\theta_2}\int_{\theta_3}f(\theta_1,\theta_2,\theta_3\mid\underline{y})\,d\theta_3\,d\theta_2$$

$$f(\theta_1,\theta_2\mid\underline{y})=\int_{\theta_3}f(\theta_1,\theta_2,\theta_3\mid\underline{y})\,d\theta_3$$

7. **Dist. predictiva posterior**, si la piden.

## Priori de Jeffreys multiparamétrica

### 2. La receta de Jeffreys

**El camino** (es una demostración: se escribe completo)

[[f Fundamental]] → [[f log f]] → [[a Primeras derivadas]] → [[a Segundas y cruzadas]] → [[a J = −E]] → [[a |det J|^½]] → [[a ¿Propia?]]

**Qué es $J$.** La segunda derivada de $\log f$ mide la **curvatura**: si al mover un poco el parámetro $\log f$ cae rápido, una observación dice mucho sobre él. $J$ es esa curvatura promediada sobre todos los datos posibles. Jeffreys pone más peso a priori donde los datos distinguen mejor.

![Diagrama: la curvatura de log f respecto de μ con varianza chica y grande](diagramas/curvatura.svg)

| Con varios parámetros | Qué significa |
|---|---|
| $J_{ii}$ | cuánto informa $y$ sobre $\theta_i$ |
| $J_{ij}$ | cuánto se confunden $\theta_i$ y $\theta_j$; si es 0 se llaman **ortogonales** |
| $\det J$ | la información conjunta |

$$J_{ii}=-E\left[\frac{\partial^2\log f}{\partial\theta_i^2}\right],\qquad J_{ij}=-E\left[\frac{\partial^2\log f}{\partial\theta_i\,\partial\theta_j}\right],\qquad\boxed{\ap{f(\underline\theta)\propto|\det J(\underline\theta)|^{1/2}}}$$

:::paso a Demostración. Por qué la raíz del determinante
? que la regla dé lo mismo si se cambia de parámetros.
+ Sea $\underline\theta=h(\underline\phi)$ y $A$ la matriz de derivadas $A_{ki}=\partial\theta_k/\partial\phi_i$. Por la regla de la cadena
$$\frac{\partial^2\log f}{\partial\phi_i\,\partial\phi_j}=\sum_k\sum_lA_{ki}A_{lj}\frac{\partial^2\log f}{\partial\theta_k\,\partial\theta_l}+\sum_k\frac{\partial\log f}{\partial\theta_k}\,\frac{\partial^2\theta_k}{\partial\phi_i\,\partial\phi_j}$$
+ Al tomar esperanza el último término se anula, porque $E\left[\frac{\partial\log f}{\partial\theta_k}\right]=\int\frac{\partial f}{\partial\theta_k}dy=\frac{\partial}{\partial\theta_k}\int f\,dy=\frac{\partial}{\partial\theta_k}1=0$. Queda
$$J_\phi=A^{T}J_\theta\,A$$
+ El determinante de un producto es el producto de determinantes
$$\det J_\phi=(\det A)^2\,\det J_\theta$$
+ Sacamos raíz
$$|\det J_\phi|^{1/2}=|\det J_\theta|^{1/2}\;|\det A|$$
+ $|\det A|$ es el jacobiano del cambio de variable. Queda
$$\boxed{\ap{f_\phi(\underline\phi)=f_\theta(h(\underline\phi))\,|\det A|}}\;\;\blacksquare$$
+ Por eso no importa si se trabaja con $\sigma$ o con $\sigma^2$
:::

**La alternativa: asumir independencia.** Una Jeffreys por parámetro, con los demás fijos, y se multiplican. En general **no** da lo mismo:

| Modelo | Con la matriz | Con independencia | ¿Propia? |
|---|---|---|---|
| Normal $(\mu,\sigma^2)$ | $\sigma^{-3}$ | $\sigma^{-2}$ | no |
| Lognormal $(\mu,\sigma^2)$ | $\sigma^{-3}$ | $\sigma^{-2}$ | no |
| Gamma y Gamma inversa | $[\alpha\,\text{trigamma}(\alpha)-1]^{1/2}\beta^{-1}$ | $\text{trigamma}(\alpha)^{1/2}\beta^{-1}$ | no |
| Multinomial | $D(\tfrac12,\dots,\tfrac12)$ | — | sí |

> [!note] Tabla de **resumen para estudiar**. En el examen no se puede dar por sabida: solo valen las diapositivas, el código del profesor y las distribuciones de Gelman; lo demás se deduce.

> [!note] Si el enunciado no dice «considerando independencia», se usa la matriz.

### 3. Ejemplo 13: normal, elementos de la matriz

![foto 3](fotos-revisados/03-261203-WA0184.jpg)

> **Enunciado**
>
> Sea la distribución fundamental $y\mid\underline\theta\sim\mathcal N(\mu,\sigma^2)$. Hallar la distribución a priori no informativa de Jeffreys para $\underline\theta=(\mu,\sigma^2)$.

**Variable:** $y$ continua, $y\in\mathbb R$. **Parámetros:** $(\mu,\phi)$ con $\phi=\sigma^2$

:::paso f Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f(y\mid\mu,\phi)=\frac{1}{\sqrt{2\pi\phi}}\exp\left\{-\frac{(y-\mu)^2}{2\phi}\right\}}$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=-\tfrac12\log(2\pi)-\tfrac12\log\phi-\frac{(y-\mu)^2}{2\phi}}$$
+ Dominio: $y\in\mathbb R$, $\mu\in\mathbb R$, $\phi=\sigma^2>0$. Se usa $\phi$ para derivar sin confundirse con el cuadrado
:::

:::paso a Derivadas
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

### 4. Ejemplo 13: normal, priori final

![foto 4](fotos-revisados/02-261203-WA0186.jpg)

:::paso a Información: menos la esperanza
? cada elemento de $J$. Los datos se promedian; los parámetros son constantes.
+ Esperanzas que hacen falta: $E[(y-\mu)]=0$ y $E[(y-\mu)^2]=\text{Var}={\phi}$
+ $J_{11}$: no hay $y$, la esperanza no cambia nada
$$J_{11}=-E\left[-\tfrac1\phi\right]=\frac1\phi$$
+ $J_{22}$
$$J_{22}=-\frac{1}{2\phi^2}+\frac{E[(y-\mu)^2]}{\phi^3}=-\frac{1}{2\phi^2}+\frac{\cancel{\phi}}{\phi^{\cancel{3}\,2}}=\frac{1}{2\phi^2}$$
+ $J_{12}=J_{21}$
$$J_{12}=\frac{E[(y-\mu)]}{\phi^2}=0$$
:::

:::paso a Matriz, determinante y priori
? $\ap{f\propto|\det J|^{1/2}}$.
+ Armamos la matriz
$$J=\begin{bmatrix}1/\phi&0\\0&1/(2\phi^2)\end{bmatrix}$$
+ Determinante de una diagonal: el producto
$$\det J=\frac1\phi\cdot\frac{1}{2\phi^2}=\frac{1}{2\phi^3}$$
+ Raíz, y se tacha la constante $\sqrt{2}$
$$\boxed{\ap{f(\mu,\sigma^2)\propto(\sigma^2)^{-3/2}=\sigma^{-3}}}$$
+ **Impropia:** $\int_{-\infty}^{\infty}d\mu=\infty$, no integra a una constante
:::

> [!note] Asumiendo independencia sale $f(\mu,\sigma^2)\propto\sigma^{-2}$ (práctica 3, ejercicio 2a). Esa es la que se usa en el Caso 1 del modelo normal.

### 5. Práctica 3, ejercicio 3b: Gamma

<!-- en-practica -->

![foto 5](fotos-revisados/04-261203-WA0213.jpg)

:::paso f Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f(y\mid\alpha,\beta)=\frac{\beta^\alpha}{\Gamma(\alpha)}y^{\alpha-1}e^{-\beta y}}$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=\alpha\log\beta-\log\Gamma(\alpha)+(\alpha-1)\log y-\beta y}$$
+ Dominio: $y>0$, $\alpha>0$, $\beta>0$
:::

:::paso a Derivadas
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

:::paso a Información: menos la esperanza
? cada elemento de $J$.
+ Ninguna segunda derivada tiene $y$: la esperanza de una constante es la misma constante. Solo cambia el signo
+ Queda
$$J_{11}=\text{trigamma}(\alpha),\qquad J_{22}=\frac{\alpha}{\beta^2},\qquad J_{12}=J_{21}=-\frac1\beta$$
:::

:::paso a Matriz, determinante y priori
? $\ap{f\propto|\det J|^{1/2}}$.
+ Armamos la matriz
$$J=\begin{bmatrix}\text{trigamma}(\alpha)&-1/\beta\\-1/\beta&\alpha/\beta^2\end{bmatrix}$$
+ Determinante $2\times2$: diagonal principal menos la otra
$$\det J=\text{trigamma}(\alpha)\frac{\alpha}{\beta^2}-\left(-\frac1\beta\right)^2=\frac{\alpha\,\text{trigamma}(\alpha)-1}{\beta^2}$$
+ Raíz. $\alpha\,\text{trigamma}(\alpha)>1$, así que existe
$$\boxed{\ap{f(\alpha,\beta)\propto\left[\alpha\,\text{trigamma}(\alpha)-1\right]^{1/2}\beta^{-1}}}$$
+ **Impropia:** $\int_0^\infty\beta^{-1}d\beta=\infty$
:::

### 6. Práctica 3, ejercicio 3c: Gamma inversa

<!-- en-practica -->

![foto 6](fotos-revisados/05-261203-WA0212.jpg)

:::paso f Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f(y\mid\alpha,\beta)=\frac{\beta^\alpha}{\Gamma(\alpha)}y^{-(\alpha+1)}e^{-\beta/y}}$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=\alpha\log\beta-\log\Gamma(\alpha)-(\alpha+1)\log y-\frac{\beta}{y}}$$
+ Dominio: $y>0$, $\alpha>0$, $\beta>0$
:::

:::paso a Derivadas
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

:::paso a Información: menos la esperanza
? cada elemento de $J$.
+ Ninguna segunda derivada tiene $y$: la esperanza de una constante es la misma constante. Solo cambia el signo
+ Queda
$$J_{11}=\text{trigamma}(\alpha),\qquad J_{22}=\frac{\alpha}{\beta^2},\qquad J_{12}=J_{21}=-\frac1\beta$$
:::

:::paso a Matriz, determinante y priori
? $\ap{f\propto|\det J|^{1/2}}$.
+ Armamos la matriz
$$J=\begin{bmatrix}\text{trigamma}(\alpha)&-1/\beta\\-1/\beta&\alpha/\beta^2\end{bmatrix}$$
+ Determinante $2\times2$: diagonal principal menos la otra
$$\det J=\text{trigamma}(\alpha)\frac{\alpha}{\beta^2}-\left(-\frac1\beta\right)^2=\frac{\alpha\,\text{trigamma}(\alpha)-1}{\beta^2}$$
+ Raíz. $\alpha\,\text{trigamma}(\alpha)>1$, así que existe
$$\boxed{\ap{f(\alpha,\beta)\propto\left[\alpha\,\text{trigamma}(\alpha)-1\right]^{1/2}\beta^{-1}}}$$
+ **Impropia:** $\int_0^\infty\beta^{-1}d\beta=\infty$
:::

### 7. Práctica 3, ejercicio 3d: Lognormal

<!-- en-practica -->

![foto 7](fotos-revisados/07-261203-WA0216.jpg)

:::paso f Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f(y\mid\mu,\phi)=\frac{1}{y\sqrt{2\pi\phi}}\exp\left\{-\frac{(\log y-\mu)^2}{2\phi}\right\}}$$
+ Para las esperanzas usamos $w=\log y-\mu$. Se despeja $y=e^{w+\mu}$; el jacobiano es $e^{w+\mu}=y$ y se cancela con $\tfrac1y$
$$\fu{f(w\mid\phi)=\frac{1}{\sqrt{2\pi\phi}}e^{-w^2/(2\phi)}}\;\Rightarrow\;w\sim\mathcal N(0,\phi)$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=-\tfrac12\log(2\pi)-\log y-\tfrac12\log\phi-\frac{(\log y-\mu)^2}{2\phi}}$$
+ Dominio: $y>0$ y $\mu\in\mathbb R$, $\phi=\sigma^2>0$
:::

:::paso a Derivadas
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

:::paso a Información: menos la esperanza
? cada elemento de $J$. Los datos se promedian; los parámetros son constantes.
+ Esperanzas que hacen falta: $E[w]=0$ y $E[w^2]=\text{Var}={\phi}$
+ $J_{11}$: no hay $y$, la esperanza no cambia nada
$$J_{11}=-E\left[-\tfrac1\phi\right]=\frac1\phi$$
+ $J_{22}$
$$J_{22}=-\frac{1}{2\phi^2}+\frac{E[w^2]}{\phi^3}=-\frac{1}{2\phi^2}+\frac{\cancel{\phi}}{\phi^{\cancel{3}\,2}}=\frac{1}{2\phi^2}$$
+ $J_{12}=J_{21}$
$$J_{12}=\frac{E[w]}{\phi^2}=0$$
:::

:::paso a Matriz, determinante y priori
? $\ap{f\propto|\det J|^{1/2}}$.
+ Armamos la matriz
$$J=\begin{bmatrix}1/\phi&0\\0&1/(2\phi^2)\end{bmatrix}$$
+ Determinante de una diagonal: el producto
$$\det J=\frac1\phi\cdot\frac{1}{2\phi^2}=\frac{1}{2\phi^3}$$
+ Raíz, y se tacha la constante $\sqrt{2}$
$$\boxed{\ap{f(\mu,\sigma^2)\propto(\sigma^2)^{-3/2}=\sigma^{-3}}}$$
+ **Impropia:** $\int_{-\infty}^{\infty}d\mu=\infty$, no integra a una constante
:::

### 8. Ejercicio con dos parámetros m y φ

![foto 8](fotos-revisados/08-261203-WA0261.jpg)

> [!note] El enunciado no sale en la foto. Por las derivadas es una distribución Nakagami; la densidad se reconstruyó en la revisión.

:::paso f Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f(y\mid m,\varphi)=\frac{2m^m}{\Gamma(m)\,\varphi^m}y^{2m-1}e^{-my^2/\varphi}}$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=\log2+m\log m-\log\Gamma(m)-m\log\varphi+(2m-1)\log y-\frac{my^2}{\varphi}}$$
+ Dominio: $y>0$, $m>0$, $\varphi>0$
:::

:::paso a Derivadas
? las primeras y las segundas.
+ Primera respecto de $m$ ($m\log m$ es un producto)
$$\frac{\partial\log f}{\partial m}=\log m+1-\text{digamma}(m)-\log\varphi+2\log y-\frac{y^2}{\varphi}$$
+ Primera respecto de $\varphi$
$$\frac{\partial\log f}{\partial\varphi}=-\frac m\varphi+\frac{my^2}{\varphi^2}$$
+ Segundas
$$\frac{\partial^2\log f}{\partial m^2}=\frac1m-\text{trigamma}(m),\qquad\frac{\partial^2\log f}{\partial\varphi^2}=\frac{m}{\varphi^2}-\frac{2my^2}{\varphi^3}$$
+ Cruzada
$$\frac{\partial^2\log f}{\partial m\,\partial\varphi}=-\frac1\varphi+\frac{y^2}{\varphi^2}$$
:::

:::paso a Información: menos la esperanza
? cada elemento de $J$. Hace falta $E[y^2]$.
+ Con $w=my^2/\varphi$: $dw=\frac{2my}{\varphi}dy$ y la densidad pasa a ser
$$f(w)=\frac{1}{\Gamma(m)}w^{m-1}e^{-w}\;\Rightarrow\;w\sim\mathcal G(m,1),\quad E[w]=m$$
+ Como $y^2=\varphi w/m$
$$E[y^2]=\frac{\varphi}{m}\cdot m=\varphi$$
+ $J_{11}$ no tiene $y$
$$J_{11}=\text{trigamma}(m)-\frac1m$$
+ $J_{22}$
$$J_{22}=-\frac{m}{\varphi^2}+\frac{2m\,E[y^2]}{\varphi^3}=\frac{m}{\varphi^2}$$
+ $J_{12}$
$$J_{12}=\frac1\varphi-\frac{E[y^2]}{\varphi^2}=0$$
:::

:::paso a Determinante y priori
? $\ap{f\propto|\det J|^{1/2}}$.
+ Matriz diagonal
$$\det J=\left(\text{trigamma}(m)-\frac1m\right)\frac{m}{\varphi^2}=\frac{m\,\text{trigamma}(m)-1}{\varphi^2}$$
+ Queda
$$\boxed{\ap{f(m,\varphi)\propto\left[m\,\text{trigamma}(m)-1\right]^{1/2}\varphi^{-1}}}$$
+ **Impropia:** $\int_0^\infty\varphi^{-1}d\varphi=\infty$
:::

## Normal, caso 1: priori no informativa

### 9. Variable, dist. fundamental y F.V.

![foto 9](fotos-revisados/09-261203-WA0192.jpg)

**El camino de las demostraciones** (1 a 7):

[[f Normal con μ y σ² desconocidos]] → [[v Sumar y restar ȳ]] × [[a Priori σ⁻²]] → [[p Factorizar]] → [[p Integrar lo que estorba]] → [[r Predictiva: integrar dos veces]]

**Variable:** $y$ continua, $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y\in\mathbb{R}$. **Parámetros:** $\mu\in\mathbb{R}$, $\sigma^2>0$

:::paso v Demostración 1. F.V.
? separar lo que informa sobre $\mu$ y sobre $\sigma^2$.
+ Partimos del producto de normales
$$\ve{L(\mu,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{1}{2\sigma^2}\sum(y_i-\mu)^2\right\}}$$
+ Sumamos y restamos $\bar y$
$$\sum(y_i-\mu)^2=\sum\big[(y_i-\bar y)-(\mu-\bar y)\big]^2$$
+ Desarrollamos; el término cruzado se anula porque $\sum(y_i-\bar y)=0$
$$=\sum(y_i-\bar y)^2-\cancel{2(\mu-\bar y)\sum(y_i-\bar y)}+n(\mu-\bar y)^2$$
+ Con $(n-1)s^2=\sum(y_i-\bar y)^2$. Queda
$$\boxed{\ve{L\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{(n-1)s^2+n(\mu-\bar y)^2}{2\sigma^2}\right\}}}$$
:::

### 10. Priori, posterior conjunta y su factorización

![foto 10](fotos-revisados/10-261203-WA0194.jpg)

:::paso p Demostración 2. Posterior conjunta y su factorización
? escribirla como $f(\mu\mid\sigma^2,\underline y)\,f(\sigma^2\mid\underline y)$.
+ Partimos de priori × verosimilitud, con $\ap{f\propto\sigma^{-2}}$
$$\po{f(\mu,\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac n2+1\right)}\exp\left\{-\frac{(n-1)s^2+n(\mu-\bar y)^2}{2\sigma^2}\right\}}$$
+ Partimos la potencia en $-\frac12$ (para la normal) y el resto
$$-\left(\tfrac n2+1\right)=-\tfrac12-\left(\tfrac{n-1}{2}+1\right)$$
+ Agrupamos
$$\po{f\propto\underbrace{(\sigma^2)^{-1/2}e^{-\frac{n(\mu-\bar y)^2}{2\sigma^2}}}_{\text{normal en }\mu}\;\underbrace{(\sigma^2)^{-\left(\frac{n-1}{2}+1\right)}e^{-\frac{(n-1)s^2}{2\sigma^2}}}_{\chi^2\text{-inv en }\sigma^2}}$$
+ Queda
$$\boxed{\po{\mu\mid\sigma^2,\y\sim\mathcal N\left(\bar y,\tfrac{\sigma^2}{n}\right),\qquad\sigma^2\mid\y\sim\chi^2\text{-inv}(n-1,\;s^2)}}$$
:::

**Qué dice el resultado:** la posterior conjunta es una superficie sobre $(\mu,\sigma^2)$. Integrar un parámetro es aplastarla sobre el eje del otro: eso es la **marginal**, y el parámetro que se elimina es el **de ruido**.

![Diagrama: posterior conjunta del Ejemplo 15 y marginal de μ](diagramas/conjunta.svg)

### 11. Dist. posterior marginal de μ

![foto 11](fotos-revisados/11-261203-WA0195.jpg)

:::paso p Demostración 3. Marginal de μ
? eliminar $\sigma^2=\phi$.
+ Partimos de la integral, con $A=(n-1)s^2+n(\mu-\bar y)^2$
$$\po{f(\mu\mid\y)}\propto\int_0^\infty\phi^{-\left(\frac n2+1\right)}e^{-A/(2\phi)}\,d\phi$$
+ Es el núcleo de una gamma inversa
$$=\Gamma\left(\tfrac n2\right)\left(\frac A2\right)^{-n/2}\propto A^{-n/2}$$
+ Sacamos $(n-1)s^2$ y lo tachamos
$$\po{f(\mu\mid\y)\propto\left[1+\frac{1}{n-1}\,\frac{(\mu-\bar y)^2}{s^2/n}\right]^{-\frac{(n-1)+1}{2}}}$$
+ Queda
$$\boxed{\po{\mu\mid\y\sim t_{n-1}\left(\bar y,\;\tfrac{s^2}{n}\right)}}$$
:::

:::paso p Demostración 4. Intervalo de credibilidad
? dos límites que encierren $1-\alpha$.
+ Estandarizamos la marginal
$$\frac{\mu-\bar y}{s/\sqrt n}\,\Big|\,\y\sim t_{n-1}$$
+ Se despeja $\mu$. Queda
$$\boxed{\po{\bar y\pm t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt n}}}$$
:::

Numéricamente coincide con el intervalo de confianza clásico, pero aquí sí es una probabilidad sobre $\mu$.

### 12. Dist. predictiva posterior: planteamiento

![foto 12](fotos-revisados/12-261203-WA0196.jpg)

**Variable:** $\tilde y$, una nueva observación. **Dominio:** $\tilde y\in\mathbb{R}$

:::paso r Demostración 5. Predictiva: integrar σ²
? quitar los dos parámetros, uno por vez.
+ Partimos de la definición
$$\pr{f(\tilde y\mid\y)}=\int_{-\infty}^\infty\int_0^\infty\fu{f(\tilde y\mid\mu,\phi)}\,\po{f(\mu,\phi\mid\y)}\,d\phi\,d\mu$$
+ Juntamos las bases
$$\int\int\phi^{-\left(\frac{n+1}{2}+1\right)}\exp\left\{-\frac{(\tilde y-\mu)^2+(n-1)s^2+n(\mu-\bar y)^2}{2\phi}\right\}d\phi\,d\mu$$
+ Integramos $\phi$ (gamma inversa). Queda
$$\pr{f(\tilde y\mid\y)\propto\int_{-\infty}^{\infty}\left[(\tilde y-\mu)^2+(n-1)s^2+n(\mu-\bar y)^2\right]^{-\frac{n+1}{2}}d\mu}$$
:::

### 13. Predictiva: completar cuadrados en μ

![foto 13](fotos-revisados/14-261203-WA0199.jpg)

:::paso r Demostración 6. Completar cuadrados en μ
? juntar todo lo que tiene $\mu$.
+ Agrupamos
$$(\tilde y-\mu)^2+n(\mu-\bar y)^2=(n+1)\left[\mu^2-2\mu\,\frac{\tilde y+n\bar y}{n+1}+\frac{\tilde y^2+n\bar y^2}{n+1}\right]$$
+ Sumamos y restamos el cuadrado de $m=\frac{\tilde y+n\bar y}{n+1}$. Lo que sobra, sin $\mu$, es
$$\begin{gathered}\tilde y^2+n\bar y^2-\frac{(\tilde y+n\bar y)^2}{n+1}\\=\frac{n\tilde y^2-2n\tilde y\bar y+n\bar y^2}{n+1}=\frac{n(\tilde y-\bar y)^2}{n+1}\end{gathered}$$
+ Queda
$$=(n+1)\left(\mu-\frac{\tilde y+n\bar y}{n+1}\right)^2+\frac{n(\tilde y-\bar y)^2}{n+1}$$
:::

### 14. Predictiva: resultado

![foto 14](fotos-revisados/13-261203-WA0202.jpg)

:::paso r Demostración 7. Integrar μ y reconocer la t
? terminar la predictiva.
+ Llamamos $B=(n-1)s^2+\frac{n(\tilde y-\bar y)^2}{n+1}$. Sacamos $B$ de la integral
$$B^{-\frac{n+1}{2}}\int_{-\infty}^\infty\left[1+\frac{(n+1)(\mu-m)^2}{B}\right]^{-\frac{n+1}{2}}d\mu$$
+ Con $u=\sqrt{\frac{n+1}{B}}\,(\mu-m)$, $d\mu\propto B^{1/2}du$ y la integral en $u$ es una constante. Queda
$$\int_{-\infty}^\infty\left[B+(n+1)(\mu-m)^2\right]^{-\frac{n+1}{2}}d\mu\;\propto\;B^{-n/2}$$
+ Sacamos $(n-1)s^2$, y $\frac{n}{n+1}=\frac{1}{1+1/n}$
$$\pr{f(\tilde y\mid\y)\propto\left[1+\frac{1}{n-1}\,\frac{(\tilde y-\bar y)^2}{\left(1+\frac1n\right)s^2}\right]^{-n/2}}$$
+ Queda
$$\boxed{\pr{\tilde y\mid\y\sim t_{n-1}\left(\bar y,\;\left(1+\tfrac1n\right)s^2\right)}}$$
:::

**Qué dice el resultado:** la escala $\left(1+\frac1n\right)s^2$ es la variabilidad de una observación ($s^2$) más lo que no se sabe de $\mu$ ($s^2/n$).

> [!note] El exponente es $-n/2$, es decir $-\frac{(n-1)+1}{2}$. La transcripción de la foto muestra otro, que no corresponde a una $t_{n-1}$; el resultado coincide con la diapositiva.

![Diagrama: marginal de μ frente a la predictiva del Ejemplo 15](diagramas/predictiva.svg)

### 15. Ejemplo 15: velocidad de la luz

> **Enunciado**
>
> Se midió el tiempo que requiere la luz para viajar 7442 metros. Las medidas son desviaciones respecto de 24 800 nanosegundos. Con un modelo normal y una priori no informativa, hallar un intervalo de credibilidad central del 95 % para:
>
> **1.** $\mu$, con su posterior marginal. **2.** $\sigma^2$, con su posterior marginal. **3.** $\tilde y$, con su predictiva posterior.

**Variable:** $y$: tiempo que tarda la luz en recorrer 7442 m, como desviación respecto de 24 800 ns. $\underline y=(y_1,\dots,y_{64})$, $y\in\mathbb R$. $n=64$, $\bar y=27.75$, $s^2=25.84$

**Dist. fundamental:** $\fu{y\mid\mu,\sigma^2\sim\mathcal N(\mu,\sigma^2)}$

**F.V.** (demostración 1): $\ve{L\propto(\sigma^2)^{-32}\exp\left\{-\frac{63\cdot25.84+64(\mu-27.75)^2}{2\sigma^2}\right\}}$

**Dist. a priori:** $\ap{f(\mu,\sigma^2)\propto\sigma^{-2}}$

**Dist. posterior** (demostraciones 2 y 3):

$$\po{\mu\mid\y\sim t_{63}\left(27.75,\;\tfrac{25.84}{64}\right),\qquad\sigma^2\mid\y\sim\chi^2\text{-inv}(63,\,25.84)}$$

**Dist. predictiva posterior** (demostraciones 5 a 7):

$$\pr{\tilde y\mid\y\sim t_{63}\left(27.75,\;\left(1+\tfrac1{64}\right)25.84\right)}$$

**Código del profesor** (Ejemplo 15)

```r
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
#> [1] 26.4802 29.0198
#> [1] 26.4802
#> [1] 29.0198
#> [1] 18.74937
#> [1] 37.9043
#> [1] 17.51252 37.98748
#> [1] 17.51252
#> [1] 37.98748
```
```python
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
y = np.array([28, 29, 24, 37, 36, 26, 29, 26, 22, 20, 25, 23, 32, 27, 33, 24,
              36, 28, 27, 32, 28, 24, 21, 32, 26, 27, 24, 29, 34, 25, 36, 30,
              28, 39, 16, 30, 28, 32, 27, 28, 23, 27, 23, 25, 36, 31, 24, 16,
              29, 21, 26, 27, 25, 40, 31, 28, 30, 26, 32, 19, 29, 22, 33, 25])
n = len(y); y_mean = y.mean(); s2 = y.var(ddof=1)   # ddof=1: divide entre n - 1
c = [0.025, 0.975]
print(stats.t.ppf(c, n - 1, y_mean, np.sqrt(s2/n)))             # Pregunta 1: la media
print(chi2inv(n - 1, s2).ppf(c))                                # Pregunta 2: la varianza
print(stats.t.ppf(c, n - 1, y_mean, np.sqrt((1 + 1/n)*s2)))     # Pregunta 3: una nueva observación
import matplotlib.pyplot as plt
plt.hist(y, density=True); plt.show()
#> [26.48019674 29.01980326]
#> [18.74936861 37.90429758]
#> [17.51251882 37.98748118]
```

| Intervalo del 95 % | Inferior | Superior |
|---|---|---|
| $\mu$ | 26.48 | 29.02 |
| $\sigma^2$ | 18.75 | 37.90 |
| $\tilde y$ | 17.51 | 37.99 |

El de $\tilde y$ es mucho más ancho que el de $\mu$: suma la variabilidad de una medida.

## Normal, caso 2: priori conjugada

### 16. Variable, F.V. y dist. a priori

![foto 16](fotos-revisados/15-261203-WA0203.jpg)

**El camino de las demostraciones** (8 a 11):

[[f Normal]] × [[a Normal χ² inversa]] → [[p Completar cuadrados]] → [[p Marginales]] → [[r Predictiva]]

**Variable:** $y$ continua, $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y\in\mathbb{R}$. **Parámetros:** $\mu\in\mathbb{R}$, $\sigma^2>0$

:::paso a Demostración 8. Dist. a priori conjugada
? una priori con la misma forma que la F.V.
+ Partimos de $\ap{f(\mu,\sigma^2)=f(\mu\mid\sigma^2)\,f(\sigma^2)}$
$$\ap{\mu\mid\sigma^2\sim\mathcal N\left(\mu_0,\tfrac{\sigma^2}{k_0}\right),\qquad\sigma^2\sim\chi^2\text{-inv}(\nu_0,\sigma_0^2)}$$
+ Sin constantes. Queda
$$\ap{f\propto(\sigma^2)^{-1/2}e^{-\frac{k_0(\mu-\mu_0)^2}{2\sigma^2}}\;(\sigma^2)^{-\left(\frac{\nu_0}{2}+1\right)}e^{-\frac{\nu_0\sigma_0^2}{2\sigma^2}}}$$
:::

$\ap{k_0}$ son las observaciones «de la priori» sobre la media, y $\ap{\nu_0}$ las de la varianza.

### 17. Dist. posterior conjunta

![foto 17](fotos-revisados/16-261203-WA0205.jpg)

:::paso p Demostración 9. Posterior conjunta
? juntar y agrupar lo que tiene $\mu$.
+ Partimos de priori × verosimilitud
$$\po{\begin{gathered}f(\mu,\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac n2+\frac12+\frac{\nu_0}{2}+1\right)}\\\times\exp\left\{-\frac{\begin{gathered}(n-1)s^2+\nu_0\sigma_0^2\\+n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2\end{gathered}}{2\sigma^2}\right\}\end{gathered}}$$
+ Desarrollamos los dos cuadrados
$$n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2=(n+k_0)\mu^2-2\mu(n\bar y+k_0\mu_0)+n\bar y^2+k_0\mu_0^2$$
+ Sacamos $n+k_0$
$$=(n+k_0)\left[\mu^2-2\mu\,\mu_n\right]+n\bar y^2+k_0\mu_0^2,\qquad\mu_n=\frac{k_0\mu_0+n\bar y}{k_0+n}$$
:::

### 18. Completar cuadrados y parámetros posteriores

![foto 18](fotos-revisados/17-261203-WA0206.jpg)

:::paso p Demostración 10. Parámetros posteriores y marginales
? reconocer otra normal χ² inversa.
+ Sumamos y restamos $(n+k_0)\mu_n^2$
$$=(n+k_0)(\mu-\mu_n)^2+n\bar y^2+k_0\mu_0^2-(n+k_0)\mu_n^2$$
+ Lo que sobra, con $(n+k_0)\mu_n^2=\frac{(n\bar y+k_0\mu_0)^2}{n+k_0}$, es
$$\begin{gathered}\frac{(n+k_0)(n\bar y^2+k_0\mu_0^2)-(n\bar y+k_0\mu_0)^2}{n+k_0}\\=\frac{nk_0\bar y^2-2nk_0\bar y\mu_0+nk_0\mu_0^2}{n+k_0}=\frac{nk_0}{n+k_0}(\bar y-\mu_0)^2\end{gathered}$$
+ Queda
$$\boxed{\po{\mu,\sigma^2\mid\y\sim N\chi^2\left(\mu_n,\tfrac{\sigma^2}{k_n},\nu_n,\sigma_n^2\right)}}$$
+ con
$$k_n=k_0+n,\quad\nu_n=\nu_0+n,\quad\nu_n\sigma_n^2=\nu_0\sigma_0^2+(n-1)s^2+\frac{k_0n}{k_0+n}(\bar y-\mu_0)^2$$
+ Marginal de $\sigma^2$: se integra la normal en $\mu$, que se lleva el $(\sigma^2)^{-1/2}$
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(\nu_n,\;\sigma_n^2)}$$
+ Marginal de $\mu$: se integra $\sigma^2$ como en la demostración 3
$$\po{f(\mu\mid\y)\propto\left[1+\frac{k_n(\mu-\mu_n)^2}{\nu_n\sigma_n^2}\right]^{-\frac{\nu_n+1}{2}}\Rightarrow\;\mu\mid\y\sim t_{\nu_n}\left(\mu_n,\tfrac{\sigma_n^2}{k_n}\right)}$$
:::

**Qué dice el resultado**

| Término de $\nu_n\sigma_n^2$ | Qué representa |
|---|---|
| $\ap{\nu_0\sigma_0^2}$ | la variabilidad que se suponía |
| $\ve{(n-1)s^2}$ | la variabilidad de la muestra |
| $\frac{k_0n}{k_0+n}(\bar y-\mu_0)^2$ | **castigo** si la media de la muestra contradice a la priori |

:::paso r Demostración 11. Predictiva con priori conjugada
? una observación nueva. No está en las diapositivas: se deduce.
+ Partimos de integrar primero $\mu$. Dado $\sigma^2$, $\tilde y=\mu+e$ con $\mu\sim\mathcal N(\mu_n,\sigma^2/k_n)$ y $e\sim\mathcal N(0,\sigma^2)$ independientes: se suman medias y varianzas
$$\fu{\tilde y\mid\sigma^2,\y\sim\mathcal N\left(\mu_n,\;\sigma^2\left(1+\tfrac1{k_n}\right)\right)}$$
+ Ahora integramos $\sigma^2$
$$\pr{f(\tilde y\mid\y)}\propto\int_0^\infty(\sigma^2)^{-\left(\frac{\nu_n+1}{2}+1\right)}\exp\left\{-\frac{\nu_n\sigma_n^2+\frac{(\tilde y-\mu_n)^2}{1+1/k_n}}{2\sigma^2}\right\}d\sigma^2$$
+ Es un núcleo gamma inversa
$$\pr{f(\tilde y\mid\y)\propto\left[1+\frac{1}{\nu_n}\,\frac{(\tilde y-\mu_n)^2}{\sigma_n^2(1+1/k_n)}\right]^{-\frac{\nu_n+1}{2}}}$$
+ Queda
$$\boxed{\pr{\tilde y\mid\y\sim t_{\nu_n}\left(\mu_n,\;\sigma_n^2\left(1+\tfrac1{k_n}\right)\right)}}$$
+ Para la suma de $m$ observaciones, la primera línea es $\mathcal N\left(m\mu_n,\sigma^2(m+m^2/k_n)\right)$
$$\boxed{\pr{\sum\tilde y_i\mid\y\sim t_{\nu_n}\left(m\mu_n,\;\sigma_n^2\left(m+\tfrac{m^2}{k_n}\right)\right)}}$$
:::

### 19. Ejemplo 16: rendimiento de un proceso químico

> **Enunciado**
>
> El rendimiento porcentual promedio de un proceso químico es aproximadamente 12 %, pero se han observado rendimientos menores. En una muestra de tamaño 20 la media es 11.5 y la desviación estándar 0.3567. El rendimiento es normal y la priori conjunta es $N\chi^2\left(\mu_0=12,\ \frac{\sigma^2}{k_0}=\frac{\sigma^2}{2},\ \nu_0=3,\ \sigma_0^2=4\right)$.
>
> **1.** Intervalo de credibilidad central del 95 % para $\mu$. **2.** Lo mismo para $\sigma^2$. **3.** Simular 1000 valores de $(\mu,\sigma^2)$ de la posterior conjunta con `set.seed(200)`. **4.** Graficar los valores de $\mu$. ¿Es posible afirmar que el rendimiento promedio ha disminuido?

**Variable:** $y$: rendimiento porcentual de un proceso químico. $\underline y=(y_1,\dots,y_{20})$, $y\in(0,100)$, que se modela con una normal. $n=20$, $\bar y=11.5$, $s=0.3567$

**Dist. fundamental:** $\fu{y\mid\mu,\sigma^2\sim\mathcal N(\mu,\sigma^2)}$

**F.V.** (demostración 1): $\ve{L\propto(\sigma^2)^{-10}\exp\left\{-\frac{19\cdot0.3567^2+20(\mu-11.5)^2}{2\sigma^2}\right\}}$

**Dist. a priori:** $\ap{\mu,\sigma^2\sim N\chi^2\left(12,\tfrac{\sigma^2}{2},3,4\right)}$

**Dist. posterior** (demostraciones 9 y 10):

$$\mu_{20}=\frac{2\cdot12+20\cdot11.5}{22}=11.5455,\qquad k_{20}=22,\qquad\nu_{20}=23$$

$$\nu_{20}\sigma_{20}^2=3\cdot4+19\cdot0.3567^2+\frac{2\cdot20}{22}(11.5-12)^2=14.872\;\Rightarrow\;\sigma_{20}^2=0.6466$$

$$\po{\mu\mid\y\sim t_{23}\left(11.5455,\;\tfrac{0.6466}{22}\right),\qquad\sigma^2\mid\y\sim\chi^2\text{-inv}(23,\;0.6466)}$$

**Código del profesor** (Ejemplo 16)

```r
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
#> [1] 11.54545
#> [1] 22
#> [1] 23
#> [1] 0.6466091
#> [1] 11.19081 11.90010
#> [1] 11.19081
#> [1] 11.9001
#> [1] 0.3905913
#> [1] 1.272357
```
```python
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
n = 20; y_mean = 11.5; s2 = 0.3567**2
mu_0 = 12; k0 = 2; v0 = 3; sigma2_0 = 4   # la priori
mu_n = (k0*mu_0 + n*y_mean)/(k0 + n)
kn = k0 + n; vn = v0 + n
sigma2_n = (v0*sigma2_0 + (n - 1)*s2 + k0*n/(k0 + n)*(y_mean - mu_0)**2)/vn
print(round(mu_n, 6), kn, vn, round(sigma2_n, 7))
c = [0.025, 0.975]
print(stats.t.ppf(c, vn, mu_n, np.sqrt(sigma2_n/kn)))   # Pregunta 1: la media
print(chi2inv(vn, sigma2_n).ppf(c))                     # Pregunta 2: la varianza
# Preguntas 3 y 4: simular la varianza y, con ella, la media
rng = np.random.default_rng(200)
sigma2 = chi2inv(vn, sigma2_n).rvs(1000, random_state=rng)
mu = rng.normal(mu_n, np.sqrt(sigma2/kn))
print(np.quantile(mu, c))                               # parecido al de la Pregunta 1
import matplotlib.pyplot as plt
plt.hist(mu, density=True); plt.show()
#> 11.545455 22 23 0.6466091
#> [11.19080601 11.90010308]
#> [0.39059129 1.27235679]
#> [11.20204496 11.86645587]
```

**¿Disminuyó el rendimiento?** Sí: todo el intervalo de $\mu$, de 11.19 a 11.90, está por debajo de 12.

![Diagrama: marginal de μ antes y después de los datos del Ejemplo 16](diagramas/rendimiento.svg)

## Modelo multinomial

### 20. Multinomial con priori conjugada Dirichlet

> [!note] Resumen de la diapositiva "Distribución a priori conjugada".

**El camino:** [[f Multinomial]] × [[a Dirichlet]] → [[p Dirichlet]] → [[p Marginal Beta o simulación]]

**Variable:** $\underline{y}=(y_1,\dots,y_k)$, observaciones en cada categoría; $y_j\in\{0,\dots,n\}$, $\sum y_j=n$. **Parámetros:** $\theta_j>0$, $\sum\theta_j=1$

:::paso p Demostración 12. Posterior Dirichlet
? priori × verosimilitud.
+ Partimos de las dos, sin constantes
$$\ve{L\propto\prod_j\theta_j^{y_j}},\qquad\ap{f(\underline\theta)\propto\prod_j\theta_j^{\alpha_j-1}}$$
+ Se suman los exponentes. Queda
$$\boxed{\po{\underline\theta\mid\y\sim D(\alpha_1+y_1,\dots,\alpha_k+y_k)}}$$
:::

:::paso p Demostración 13. Marginal de una proporción
? no está en las diapositivas: se deduce (caso general en la Pregunta 10).
+ Con tres categorías y $\theta_3=1-\theta_1-\theta_2$
$$\po{f(\theta_1\mid\y)\propto\theta_1^{\alpha_1^*-1}\int_0^{1-\theta_1}\theta_2^{\alpha_2^*-1}(1-\theta_1-\theta_2)^{\alpha_3^*-1}d\theta_2}$$
+ Con $\int_0^bt^{p-1}(b-t)^{q-1}dt\propto b^{p+q-1}$, $b=1-\theta_1$, $p=\alpha_2^*$ y $q=\alpha_3^*$
$$\po{f(\theta_1\mid\y)\propto\theta_1^{\alpha_1^*-1}(1-\theta_1)^{\alpha_2^*+\alpha_3^*-1}}$$
+ Es el núcleo de una Beta, con $\alpha_2^*+\alpha_3^*=\alpha_0^*-\alpha_1^*$. Queda
$$\boxed{\po{\theta_1\mid\y\sim\mathcal{BE}(\alpha_1^*,\;\alpha_0^*-\alpha_1^*)}}$$
:::

### 21. Ejemplo 14: Jeffreys para la multinomial

![foto 21](fotos-revisados/18-261203-WA0187.jpg)

> **Enunciado**
>
> Sea la distribución fundamental $\underline y\mid\underline\pi\sim M(n,\pi_1,\pi_2,\pi_3)$. Hallar la distribución a priori no informativa de Jeffreys para $\underline\pi=(\pi_1,\pi_2,\pi_3)$.

**Variable:** $\underline y=(y_1,y_2,y_3)$, conteos en tres categorías, $\sum y_i=n$. **Parámetros:** $\pi_i\ge0$, $\sum\pi_i=1$

:::paso f Fundamental y logaritmo
? la función de **una** observación y su logaritmo.
+ Partimos de
$$\fu{f(\underline y\mid\underline\pi)=\frac{n!}{y_1!y_2!y_3!}\pi_1^{y_1}\pi_2^{y_2}\pi_3^{y_3}}$$
+ Logaritmo: el producto pasa a suma y los exponentes bajan
$$\fu{\log f=\text{cte}+y_1\log\pi_1+y_2\log\pi_2+y_3\log\pi_3}$$
+ Se derivará como en la pizarra, tratando cada $\pi_i$ por separado
:::

:::paso a Derivadas e información
? los elementos de $J$.
+ Primera y segunda derivada
$$\frac{\partial\log f}{\partial\pi_i}=\frac{y_i}{\pi_i},\qquad\frac{\partial^2\log f}{\partial\pi_i^2}=-\frac{y_i}{\pi_i^2}$$
+ Las cruzadas no tienen nada que derivar
$$\frac{\partial^2\log f}{\partial\pi_i\,\partial\pi_j}=0$$
+ Cada $y_i$ es binomial: $E[y_i]=n\pi_i$
$$J_{ii}=\frac{E[y_i]}{\pi_i^2}=\frac{n}{\pi_i},\qquad J_{ij}=0$$
:::

### 22. Ejemplo 14: priori final

![foto 22](fotos-revisados/19-261203-WA0190.jpg)

:::paso a Matriz, determinante y priori
? $\ap{f\propto|\det J|^{1/2}}$.
+ Matriz diagonal
$$J=\begin{bmatrix}n/\pi_1&0&0\\0&n/\pi_2&0\\0&0&n/\pi_3\end{bmatrix},\qquad\det J=\frac{n^3}{\pi_1\pi_2\pi_3}$$
+ Raíz, sin constantes. Queda
$$\boxed{\ap{f(\underline\pi)\propto\pi_1^{-1/2}\pi_2^{-1/2}\pi_3^{-1/2}}}$$
+ Es una $D\left(\tfrac12,\tfrac12,\tfrac12\right)$: **propia**
:::

:::paso a Comprobación: con la restricción
? las tres proporciones suman 1, así que solo hay **dos** libres.
+ Con $\pi_3=1-\pi_1-\pi_2$
$$\log f=\text{cte}+y_1\log\pi_1+y_2\log\pi_2+y_3\log(1-\pi_1-\pi_2)$$
+ Segundas derivadas: $\pi_3$ también cambia con $\pi_1$ y $\pi_2$
$$\frac{\partial^2\log f}{\partial\pi_1^2}=-\frac{y_1}{\pi_1^2}-\frac{y_3}{\pi_3^2},\qquad\frac{\partial^2\log f}{\partial\pi_1\,\partial\pi_2}=-\frac{y_3}{\pi_3^2}$$
+ Menos la esperanza, con $E[y_i]=n\pi_i$
$$J_{11}=\frac{n}{\pi_1}+\frac{n}{\pi_3},\qquad J_{22}=\frac{n}{\pi_2}+\frac{n}{\pi_3},\qquad J_{12}=\frac{n}{\pi_3}$$
+ Determinante $2\times2$, usando $\pi_1+\pi_2+\pi_3=1$
$$\det J=n^2\left[\frac{1}{\pi_1\pi_2}+\frac{1}{\pi_1\pi_3}+\frac{1}{\pi_2\pi_3}\right]=\frac{n^2}{\pi_1\pi_2\pi_3}$$
+ Cambia la potencia de $n$, que es constante: **la priori es la misma**
:::

### 23. Ejemplo 17: intención de voto

> **Enunciado**
>
> En una encuesta a 1570 personas, 660 apoyaron al candidato A, 581 al candidato B y 329 votarían en blanco o anularían su voto. Se asume $\underline y\mid\underline\theta\sim M(1570,\theta_1,\theta_2,\theta_3)$ y a priori $\underline\theta\sim D(2,2,2)$.
>
> **1.** Calcular los parámetros de la posterior. **2.** Estimar por simulación la diferencia $\theta_1-\theta_2$, con 1000 valores y `set.seed(300)`.

**Variable:** $y_1$: apoyan a A; $y_2$: apoyan a B; $y_3$: blanco o nulo. $\underline{y}=(660,581,329)$, $n=1570$

**Dist. fundamental y F.V.:** $\fu{\underline y\mid\underline\theta\sim M(1570,\underline\theta)}$, $\ve{L\propto\theta_1^{660}\theta_2^{581}\theta_3^{329}}$

**Dist. a priori:** $\ap{\underline\theta\sim D(2,2,2)}$, $\ap{f(\underline\theta)\propto\theta_1\theta_2\theta_3}$

**Dist. posterior:** se suman los exponentes, $\po{f(\underline\theta\mid\y)\propto\theta_1^{661}\theta_2^{582}\theta_3^{330}}$, así que $\po{\underline\theta\mid\y\sim D(662,583,331)}$

**Código del profesor** (Ejemplo 17)

```r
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
#> [1] 662
#> [1] 583
#> [1] 331
#>           [,1]      [,2]      [,3]
#> [1,] 0.4251960 0.3679919 0.2068121
#> [2,] 0.4295830 0.3668766 0.2035404
#> [3,] 0.4144163 0.3776718 0.2079119
#> [4,] 0.4514475 0.3640013 0.1845512
#> [5,] 0.4174944 0.3611694 0.2213362
#> [6,] 0.3998218 0.3812830 0.2188952
#> [1] 0.986
```
```python
import numpy as np
y = np.array([660, 581, 329])
alpha = np.array([2, 2, 2])
alpha_n = alpha + y   # Pregunta 1
print(*alpha_n)
rng = np.random.default_rng(300)
theta = rng.dirichlet(alpha_n, 1000)   # Pregunta 2
print(theta[:3])
dif = theta[:, 0] - theta[:, 1]        # Python cuenta desde 0
print((dif > 0).mean())
import matplotlib.pyplot as plt
plt.hist(dif, density=True); plt.title('theta1 - theta2'); plt.show()
#> 662 583 331
#> [[0.41810786 0.37150023 0.21039191]
#>  [0.41260341 0.38132291 0.20607368]
#>  [0.41529847 0.37992458 0.20477695]]
#> 0.987
```

```r
mean(theta[, 1] - theta[, 2])     # cambia: la diferencia pedida en la pregunta 2
#> [1] 0.05004952
```
```python
print(dif.mean().round(7))
#> 0.0493362
```

> [!note] `rdirichlet` está en `LaplacesDemon` y en `extraDistr`, y simulan distinto con la misma semilla. En el script del profesor `extraDistr` ya está cargado (Ejemplo 15) y es el que se usa: 0.986. Si solo se carga `LaplacesDemon` sale 0.989.

La diferencia $\theta_1-\theta_2$ tiene media cercana a 0.050 y $\Pr(\theta_1>\theta_2\mid\underline{y})\approx0.99$.

![Diagrama: posteriores de las tres proporciones y de la diferencia](diagramas/voto.svg)

### 24. Fallas en un centro de datos (examen, pregunta 2)

![foto 24](fotos-revisados/20-261203-WA0263.jpg)

> **Enunciado**
>
> Un centro de datos clasificó 3000 fallas críticas de sus servidores, registradas en 6 meses, según el componente involucrado: disco 520, memoria 310, red 870, energía 640 y software 660.
>
> **a.** Hallar la posterior con una priori conjugada de parámetros 5, 3, 8, 6 y 7. **b.** Probabilidad posterior de que la proporción de fallas de red sea mayor del 30 %. **c.** Una probabilidad sobre $\theta_5$, por simulación (hay dos versiones, abajo).

**Variable**

$y_1,\dots,y_5$: número de fallas críticas en disco, memoria, red, energía y software.

$$\underline{y}=(520,\;310,\;870,\;640,\;660),\qquad\underline{\theta}=(\theta_1,\dots,\theta_5)$$

**Dominio:** $y_j\in\{0,\dots,3000\}$, $\sum y_j=3000$

**Dist. fundamental:** $\underline{y}\mid\underline{\theta}\sim M(3000,\underline{\theta})$

**F.V.:** $\ve{L\propto\theta_1^{520}\theta_2^{310}\theta_3^{870}\theta_4^{640}\theta_5^{660}}$

**Dist. a priori:** $\underline{\theta}\sim D(5,3,8,6,7)$, es decir $\ap{f(\underline\theta)\propto\theta_1^{4}\theta_2^{2}\theta_3^{7}\theta_4^{5}\theta_5^{6}}$

**a. Dist. posterior:** $\underline{\theta}\mid\underline{y}\sim D(525,\,313,\,878,\,646,\,667)$, sumando exponentes

**b. Dist. posterior marginal:** $\theta_3\mid\underline{y}\sim\text{Beta}(878,\,2151)$, con $2151=525+313+646+667$ (demostración 13)

$$\Pr(\theta_3>0.30\mid\underline{y})=0.1100$$

```r
1 - pbeta(0.30, shape1 = 878, shape2 = 2151)
#> [1] 0.1099588
```
```python
from scipy import stats
print(stats.beta.sf(0.30, 878, 2151).round(7))
#> 0.1099588
```

**c.** $\Pr(\text{logit}(\theta_5)>-1.25\mid\underline{y})\approx0.36$, por simulación.

> [!note] En la pizarra sale 0.3604. El valor exacto es 0.367; la diferencia es el error normal de simular.

**c (versión del examen).** Con `set.seed(2763)` y 5000 simulaciones, calcular $\Pr\left(\dfrac{\theta_5}{1-\theta_5}>0.28\right)$.

```r
library(extraDistr)     # el rdirichlet de este paquete
RNGkind(sample.kind = "Rejection")
set.seed(2763)
theta <- rdirichlet(5000, alpha = c(525, 313, 878, 646, 667))
mean(theta[,5] / (1 - theta[,5]) > 0.28)
#> [1] 0.5708
```
```python
import numpy as np
rng = np.random.default_rng(2763)
theta = rng.dirichlet([525, 313, 878, 646, 667], 5000)
print((theta[:, 4]/(1 - theta[:, 4]) > 0.28).mean().round(4))
#> 0.5742
```

> [!note] Coincide con la hoja (0.5708, con puntaje completo). Si solo se carga `LaplacesDemon`, su `rdirichlet` da 0.5744 con la misma semilla. El valor exacto es 0.5735: las dos son buenas aproximaciones.

### 25. Práctica 3, ejercicio 8: conejos

<!-- en-practica -->

![foto 25](fotos-revisados/21-261203-WA0239.jpg)

**Variable:** $\underline{y}=(y_1,y_2,y_3)$, número de descendientes blancos, negros y grises. Se observó $(5,2,1)$.

**Dominio:** $y_j\in\{0,\dots,8\}$, $\sum y_j=8$

**Dist. fundamental:** $\underline{y}\mid\underline{\theta}\sim M(8,\underline{\theta})$

Se pide $\Pr(\theta_1>\theta_2+\theta_3\mid\underline{y})$ simulando 5000 valores.

| | Dist. a priori | Dist. posterior | Respuesta |
|---|---|---|---|
| a | $D(1,1,1)$ | $D(6,3,2)$ | 0.6326 |
| b | $D(8,4,4)$ | $D(13,6,5)$ | 0.6464 |

## Del examen

### 26. Diámetro de un eje metálico (examen, pregunta 1)

![foto 26](fotos-revisados/26-260615-WA0109.jpg)

> **Enunciado**
>
> Se mide el diámetro (en mm) de 14 ejes metálicos elegidos al azar:
>
> 12.45, 12.62, 12.38, 12.71, 12.56, 12.80, 12.67, 12.59, 12.74, 12.41, 12.69, 12.53, 12.77, 12.88
>
> Las mediciones son aproximadamente normales, con media y varianza desconocidas. La priori conjunta es normal chi-cuadrado inversa de escala con $\mu_0=12.6$, $k_0=8$, $\nu_0=6$ y $\sigma_0^2=0.04$.
>
> **a.** Marginales posteriores con sus parámetros. **b.** Intervalo del 97 % para la media. **c.** Intervalo del 93 % para la varianza. **d.** Probabilidad posterior de que la desviación estándar sea mayor de 0.15 mm. **e.** Probabilidad posterior de que el diámetro promedio sea mayor de 12.6 mm.

**Variable**

$y$: diámetro (en mm) de un tipo de eje metálico.

$$\underline{y}=(y_1,y_2,\dots,y_{14})$$

**Dominio:** $y>0$ (se modela con una normal)

**Dist. fundamental:** $y\mid\mu,\sigma^2\sim N(\mu,\sigma^2)$

**Dist. a priori:** $\mu,\sigma^2\sim N\chi^2\left(\mu_0=12.6,\;\frac{\sigma^2}{8},\;\nu_0=6,\;\sigma_0^2=0.04\right)$

**F.V.** (demostración 1): $\ve{L\propto(\sigma^2)^{-7}\exp\left\{-\frac{13s^2+14(\mu-\bar y)^2}{2\sigma^2}\right\}}$, con $\bar y=12.62857$ y $s^2=0.02265934$

**Dist. posterior** (demostraciones 9 y 10):

$$\mu_{14}=\frac{8\cdot12.6+14\cdot12.62857}{22}=12.61818,\qquad k_{14}=22,\qquad\nu_{14}=20$$

$$\sigma_{14}^2=\frac{6\cdot0.04+13s^2+\frac{8\cdot14}{22}(\bar y-12.6)^2}{20}=0.02693636$$

**a. Dist. posteriores marginales**

$$\mu\mid\underline{y}\sim t_{20}(12.61818,\;0.00122438),\qquad\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}(20,\;0.02693636)$$

**b.** $\Pr(12.53643\le\mu\le12.69993\mid\underline{y})=0.97$

**c.** $\Pr(0.01640\le\sigma^2\le0.05298\mid\underline{y})=0.93$

**d.** $\Pr(\sigma>0.15\mid\underline{y})=1-\Pr(\sigma^2\le0.0225\mid\underline{y})=0.7551$

**e.** $\Pr(\mu>12.6\mid\underline{y})=0.6955$

```r
library(LaplacesDemon)
library(extraDistr)
y <- c(12.45, 12.62, 12.38, 12.71, 12.56, 12.80, 12.67,
       12.59, 12.74, 12.41, 12.69, 12.53, 12.77, 12.88)     # cambia: datos
n <- length(y); y.mean <- mean(y); s2 <- var(y)
mu.0 <- 12.6; k0 <- 8; v0 <- 6; sigma2.0 <- 0.04            # cambia: la priori
mu.n <- (k0/(k0 + n))*mu.0 + (n/(k0 + n))*y.mean
kn <- k0 + n; vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + (n - 1)*s2 + (k0*n/(k0 + n))*(y.mean - mu.0)^2)/vn
c(y.mean, s2)
c(mu.n, kn, vn, sigma2.n)
qst(c(0.015, 0.985), mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
qinvchisq(c(0.035, 0.965), nu = vn, tau = sigma2.n)
1 - pinvchisq(0.15^2, nu = vn, tau = sigma2.n)
1 - pst(12.6, mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
#> [1] 12.62857143  0.02265934
#> [1] 12.61818182 22.00000000 20.00000000  0.02693636
#> [1] 12.53643 12.69993
#> [1] 0.01639726 0.05297662
#> [1] 0.7551282
#> [1] 0.6954813
```
```python
import numpy as np
from scipy import stats
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
y = np.array([12.45, 12.62, 12.38, 12.71, 12.56, 12.80, 12.67,
              12.59, 12.74, 12.41, 12.69, 12.53, 12.77, 12.88])
n = len(y); y_mean = y.mean(); s2 = y.var(ddof=1)   # ddof=1: divide entre n - 1
mu_0 = 12.6; k0 = 8; v0 = 6; sigma2_0 = 0.04   # la priori
print(y_mean.round(7), s2.round(8))
mu_n = (k0*mu_0 + n*y_mean)/(k0 + n)
kn = k0 + n; vn = v0 + n
sigma2_n = (v0*sigma2_0 + (n - 1)*s2 + k0*n/(k0 + n)*(y_mean - mu_0)**2)/vn
print(round(mu_n, 6), kn, vn, round(sigma2_n, 8))
print(stats.t.ppf([0.015, 0.985], vn, mu_n, np.sqrt(sigma2_n/kn)))
print(chi2inv(vn, sigma2_n).ppf([0.035, 0.965]))
print(chi2inv(vn, sigma2_n).sf(0.15**2).round(7))
print(stats.t.sf(12.6, vn, mu_n, np.sqrt(sigma2_n/kn)).round(7))
#> 12.6285714 0.02265934
#> 12.618182 22 20 0.02693636
#> [12.53643403 12.6999296 ]
#> [0.01639726 0.05297662]
#> 0.7551282
#> 0.6954813
```

> [!note] ✅ Examen calificado con puntaje completo en las partes a hasta e.

## Ejercicios de práctica

### 27. Práctica 3, ejercicio 4: cloro en sedimentos

![foto 27](fotos-revisados/23-261203-WA0234.jpg)

> [!note] Resumen de la pizarra. El enunciado y el desarrollo completo están en la práctica resuelta, pregunta 4.

**Variable**

$y$: cantidad de cloro en el sedimento, $\underline{y}=(y_1,\dots,y_9)$. **Dominio:** $y>0$

**Dist. fundamental:** $y\mid\mu,\sigma^2\sim N(\mu,\sigma^2)$, con $\bar y=77.6$, $s=13.7$

**a. Priori no informativa:** $f(\mu,\sigma^2)\propto\sigma^{-2}$

$$\mu\mid\underline{y}\sim t_8\left(77.6,\tfrac{13.7^2}{9}\right),\qquad\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}(8,13.7^2)$$

| Intervalo del 98 % | Inferior | Superior |
|---|---|---|
| $\mu$ | 64.373 | 90.827 |
| $\sigma^2$ | 74.739 | 911.948 |

**b. Priori conjugada:** $\mu_0=75$, $k_0=4$, $\nu_0=2$, $\sigma_0^2=8$

**Dist. posterior:** $\mu_9=76.8$, $k_9=13$, $\nu_9=11$, $\sigma_9^2=139.658$

| Intervalo del **94 %** | Inferior | Superior |
|---|---|---|
| $\mu$ | 69.930 | 83.670 |
| $\sigma^2$ | 71.983 | 384.333 |

> [!note] La transcripción decía 98 % en la parte b; el enunciado y el cálculo confirman que es 94 %.

### 28. Práctica 3, ejercicio 5: ventas de dos impresoras

![foto 28](fotos-revisados/25-261203-WA0233.jpg)

> [!note] Resumen de la pizarra. El enunciado y el desarrollo completo están en la práctica resuelta, pregunta 5.

**Variable**

$y_A$: monto semanal de las ventas (soles) en recarga de tinta, marca A.
$y_B$: lo mismo para la marca B. Cada muestra tiene $n=9$. **Dominio:** $y_A,y_B>0$

**Dist. fundamental:** $y\mid\mu,\sigma^2\sim N(\mu,\sigma^2)$ para cada marca

| | Impresora A | Impresora B |
|---|---|---|
| Dist. a priori | $f(\mu,\sigma^2)\propto\sigma^{-2}$ | $N\chi^2(390,\ \sigma^2/6,\ 3,\ 7)$ |
| Dist. posterior de $\mu$ | $t_8(468.11,\ 8593.36/9)$ | $t_{12}(391.53,\ 304.39/15)$ |
| IC 92 % para $\mu$ | 406.18 a 530.04 | 382.92 a 400.15 |
| IC 96 % para $\sigma^2$ | 3783.9 a 33824.2 | 151.86 a 874.22 |

> [!note] En la transcripción había dos cifras mal leídas (el límite superior de la varianza de A y el inferior de la media de B). Las de la tabla se recalcularon y coinciden con las respuestas de la práctica.

### 29. Práctica 3, ejercicio 6: esporas

![foto 29](fotos-revisados/24-261203-WA0238.jpg)

> [!note] Resumen de la pizarra. El enunciado y el desarrollo completo están en la práctica resuelta, pregunta 6.

**Variable**

$y$: medición de una espora de *Amanita phalloides* (micras), $\underline{y}=(y_1,\dots,y_{14})$. **Dominio:** $y>0$

**Dist. fundamental:** $y\mid\mu,\sigma^2\sim N(\mu,\sigma^2)$

**Dist. a priori:** $\mu,\sigma^2\sim N\chi^2\left(\mu_0=8.2,\;\frac{\sigma^2}{10},\;\nu_0=5,\;\sigma_0^2=1.6\right)$

**Dist. posterior:** $\mu_{14}=8.4033$, $k_{14}=24$, $\nu_{14}=19$, $\sigma_{14}^2=1.1260$

**a.** $\Pr(7.9258\le\mu\le8.8809\mid\underline{y})=0.96$

**b.** $\Pr(0.6653\le\sigma^2\le2.3253\mid\underline{y})=0.94$

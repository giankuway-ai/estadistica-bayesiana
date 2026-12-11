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

> [!note] Resumen añadido en la revisión a partir de la diapositiva "Distribución a priori de Jeffreys".

1. Escribir $f(y\mid\underline{\theta})$ y su dominio.
2. Sacar $\log f$.
3. Derivar dos veces y tomar esperanza para cada elemento de la **matriz de información de Fisher**:

$$J_{ii}=-E\left[\frac{\partial^2\log f}{\partial\theta_i^2}\,\Big|\,\underline{\theta}\right],\qquad J_{ij}=-E\left[\frac{\partial^2\log f}{\partial\theta_i\,\partial\theta_j}\,\Big|\,\underline{\theta}\right]$$

4. Calcular la priori:

$$\boxed{f(\underline{\theta})\propto\left|\det J(\underline{\theta})\right|^{1/2}}$$

La alternativa es **asumir independencia**: multiplicar las prioris de Jeffreys de cada parámetro por separado.

### 3. Ejemplo 13: normal, elementos de la matriz

![foto 3](fotos-revisados/03-261203-WA0184.jpg)

**Variable**

$y$: observación continua con distribución normal. **Dominio:** $y\in\mathbb{R}$

**Parámetros:** $\underline{\theta}=(\mu,\phi)$ con $\phi=\sigma^2$; $\mu\in\mathbb{R}$, $\phi>0$

**Dist. fundamental**

$$f(y\mid\underline{\theta})=\frac{1}{\sqrt{2\pi}\,\phi^{1/2}}\exp\left\{-\frac{1}{2\phi}(y-\mu)^2\right\}$$

$$\log f\propto-\frac12\log\phi-\frac{1}{2\phi}(y-\mu)^2$$

**$J_{11}$**

$$\frac{\partial\log f}{\partial\mu}=\frac{y-\mu}{\phi},\qquad\frac{\partial^2\log f}{\partial\mu^2}=-\frac1\phi\quad\Rightarrow\quad J_{11}=\frac1\phi$$

**$J_{22}$**

$$\frac{\partial\log f}{\partial\phi}=-\frac{1}{2\phi}+\frac{(y-\mu)^2}{2\phi^2},\qquad\frac{\partial^2\log f}{\partial\phi^2}=\frac{1}{2\phi^2}-\frac{(y-\mu)^2}{\phi^3}$$

Como $E[(y-\mu)^2\mid\underline{\theta}]=\text{Var}(y\mid\underline{\theta})=\phi$:

$$J_{22}=-\frac{1}{2\phi^2}+\frac{\phi}{\phi^3}=\frac{1}{2\phi^2}$$

### 4. Ejemplo 13: normal, priori final

![foto 4](fotos-revisados/02-261203-WA0186.jpg)

**$J_{12}=J_{21}$**

$$\frac{\partial^2\log f}{\partial\mu\,\partial\phi}=-\frac{y-\mu}{\phi^2}\quad\Rightarrow\quad J_{12}=\frac{1}{\phi^2}E[y-\mu\mid\underline{\theta}]=0$$

**Matriz de información**

$$J(\underline{\theta})=\begin{bmatrix}\dfrac1\phi&0\\[4pt]0&\dfrac{1}{2\phi^2}\end{bmatrix},\qquad\det J=\frac{1}{2\phi^3}$$

**Dist. a priori**

$$\boxed{f(\mu,\sigma^2)\propto(\sigma^2)^{-3/2}=\sigma^{-3},\qquad\mu\in\mathbb{R},\;\sigma>0}$$

> [!note] Asumiendo independencia (práctica 3, ejercicio 2a) el resultado es otro: $f(\mu,\sigma^2)\propto\sigma^{-2}$. Esa es la que se usa en el Caso 1 del modelo normal.

### 5. Práctica 3, ejercicio 3b: Gamma

![foto 5](fotos-revisados/04-261203-WA0213.jpg)

**Variable**

$y$: observación continua positiva. **Dominio:** $y>0$

**Parámetros:** $\underline{\theta}=(\alpha,\beta)$; $\alpha>0$, $\beta>0$

**Dist. fundamental**

$$f(y\mid\underline{\theta})=\frac{\beta^\alpha}{\Gamma(\alpha)}y^{\alpha-1}e^{-\beta y}$$

$$\log f=\alpha\log\beta-\log\Gamma(\alpha)+(\alpha-1)\log y-\beta y$$

**$J_{11}$**

$$\frac{\partial\log f}{\partial\alpha}=\log\beta-\text{digamma}(\alpha)+\log y,\qquad J_{11}=\text{trigamma}(\alpha)$$

**$J_{12}=J_{21}$**

$$\frac{\partial^2\log f}{\partial\alpha\,\partial\beta}=\frac1\beta,\qquad J_{12}=-\frac1\beta$$

**$J_{22}$**

$$\frac{\partial\log f}{\partial\beta}=\frac\alpha\beta-y,\qquad J_{22}=\frac{\alpha}{\beta^2}$$

**Matriz de información**

$$J(\underline{\theta})=\begin{bmatrix}\text{trigamma}(\alpha)&-1/\beta\\-1/\beta&\alpha/\beta^2\end{bmatrix}$$

**Dist. a priori**

$$\boxed{f(\alpha,\beta)\propto\beta^{-1}\left[\alpha\,\text{trigamma}(\alpha)-1\right]^{1/2}}$$

### 6. Práctica 3, ejercicio 3c: Gamma inversa

![foto 6](fotos-revisados/05-261203-WA0212.jpg)

**Variable**

$y$: observación continua positiva. **Dominio:** $y>0$

**Parámetros:** $\underline{\theta}=(\alpha,\beta)$

**Dist. fundamental**

$$f(y\mid\underline{\theta})=\frac{\beta^\alpha}{\Gamma(\alpha)}y^{-(\alpha+1)}e^{-\beta/y}$$

$$\log f=\alpha\log\beta-\log\Gamma(\alpha)-(\alpha+1)\log y-\frac\beta y$$

**$J_{11}$**

$$\frac{\partial\log f}{\partial\alpha}=\log\beta-\text{digamma}(\alpha)-\log y,\qquad J_{11}=\text{trigamma}(\alpha)$$

**$J_{12}=J_{21}$**

$$\frac{\partial^2\log f}{\partial\alpha\,\partial\beta}=\frac1\beta,\qquad J_{12}=-\frac1\beta$$

**$J_{22}$**

$$\frac{\partial\log f}{\partial\beta}=\frac\alpha\beta-\frac1y,\qquad J_{22}=\frac{\alpha}{\beta^2}$$

**Dist. a priori:** la misma que en la Gamma.

$$\boxed{f(\alpha,\beta)\propto\beta^{-1}\left[\alpha\,\text{trigamma}(\alpha)-1\right]^{1/2}}$$

### 7. Práctica 3, ejercicio 3d: Lognormal

![foto 7](fotos-revisados/07-261203-WA0216.jpg)

**Variable**

$y$: observación positiva cuyo logaritmo es normal. **Dominio:** $y>0$

**Parámetros:** $\underline{\theta}=(\mu,\phi)$ con $\phi=\sigma^2$

**Dist. fundamental**

$$f(y\mid\underline{\theta})=\frac{1}{\sqrt{2\pi\phi}}\,\frac1y\exp\left\{-\frac{(\log y-\mu)^2}{2\phi}\right\}$$

**Cambio de variable** $w=\log y-\mu$: 1) se despeja $y=e^{w+\mu}$; 2) el jacobiano es $e^{w+\mu}$; 3) la densidad queda

$$f(w\mid\underline{\theta})=\frac{1}{\sqrt{2\pi\phi}}\exp\left\{-\frac{w^2}{2\phi}\right\}\quad\Rightarrow\quad w\mid\underline{\theta}\sim N(0,\phi),\;\;E[w]=0,\;E[w^2]=\phi$$

**Elementos de la matriz**

$$J_{11}=\frac1\phi,\qquad J_{12}=\frac{1}{\phi^2}E[w]=0,\qquad J_{22}=-\frac{1}{2\phi^2}+\frac{E[w^2]}{\phi^3}=\frac{1}{2\phi^2}$$

**Dist. a priori**

$$\boxed{f(\mu,\sigma^2)\propto\sigma^{-3}}$$

### 8. Ejercicio con dos parámetros m y φ

![foto 8](fotos-revisados/08-261203-WA0261.jpg)

**Variable**

$y$: observación continua positiva. **Dominio:** $y>0$

**Parámetros:** $\underline{\theta}=(m,\varphi)$

> [!note] El enunciado no sale en la foto. Por las derivadas es una distribución Nakagami; la densidad de abajo se reconstruyó en la revisión.

**Dist. fundamental**

$$f(y\mid\underline{\theta})=\frac{2m^m}{\Gamma(m)\,\varphi^m}\,y^{2m-1}\exp\left\{-\frac{my^2}{\varphi}\right\}$$

**$J_{11}$**

$$\frac{\partial\log f}{\partial m}=\log m+1-\text{digamma}(m)-\log\varphi+2\log y-\frac{y^2}{\varphi},\qquad J_{11}=\text{trigamma}(m)-\frac1m$$

**$J_{22}$.** Con $w=my^2/\varphi$ se tiene $w\mid\underline{\theta}\sim\text{Gamma}(m,1)$, así que $E[w]=m$:

$$J_{22}=-\frac{m}{\varphi^2}+\frac{2}{\varphi^2}E[w]=\frac{m}{\varphi^2}$$

**$J_{12}=J_{21}$**

$$J_{12}=\frac1\varphi-\frac{1}{m\varphi}E[w]=0$$

**Dist. a priori**

$$\boxed{f(m,\varphi)\propto\varphi^{-1}\left[m\,\text{trigamma}(m)-1\right]^{1/2}}$$

> [!note] La transcripción automática terminaba con exponente $-1/2$ en el corchete. Al recalcular el determinante el exponente es $+1/2$.

## Normal, caso 1: priori no informativa

### 9. Variable, dist. fundamental y F.V.

![foto 9](fotos-revisados/09-261203-WA0192.jpg)

**Variable**

$y$: observación continua con distribución normal.

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

**Dominio:** $y\in\mathbb{R}$. **Parámetros:** $\mu\in\mathbb{R}$, $\sigma^2>0$, ambos desconocidos.

**Dist. fundamental:** $y\mid\mu,\sigma^2\sim N(\mu,\sigma^2)$

**F.V.**

$$L(\mu,\sigma^2\mid\underline{y})\propto\sigma^{-n}\exp\left\{-\frac{1}{2\sigma^2}\sum_{i=1}^n(y_i-\mu)^2\right\}$$

El truco es sumar y restar $\bar y$ (el término cruzado se anula):

$$\sum(y_i-\mu)^2=\sum\big[(y_i-\bar y)-(\mu-\bar y)\big]^2=(n-1)s^2+n(\mu-\bar y)^2$$

$$\boxed{L(\mu,\sigma^2\mid\underline{y})\propto\sigma^{-n}\exp\left\{-\frac{1}{2\sigma^2}\left[(n-1)s^2+n(\mu-\bar y)^2\right]\right\}}$$

### 10. Priori, posterior conjunta y su factorización

![foto 10](fotos-revisados/10-261203-WA0194.jpg)

**Dist. a priori** (no informativa, con independencia):

$$f(\mu,\sigma^2)\propto\sigma^{-2}$$

**Dist. posterior conjunta**

$$f(\mu,\sigma^2\mid\underline{y})\propto\sigma^{-n-2}\exp\left\{-\frac{1}{2\sigma^2}\left[(n-1)s^2+n(\mu-\bar y)^2\right]\right\}$$

**Objetivo:** obtener $f(\mu\mid\underline{y})$ y $f(\sigma^2\mid\underline{y})$. Se factoriza como $f(\mu\mid\sigma^2,\underline{y})\,f(\sigma^2\mid\underline{y})$:

$$f(\mu,\sigma^2\mid\underline{y})\propto\underbrace{(\sigma^2)^{-1/2}\exp\left\{-\frac{n(\mu-\bar y)^2}{2\sigma^2}\right\}}_{\text{Normal}}\;\underbrace{(\sigma^2)^{-\left(\frac{n-1}{2}+1\right)}\exp\left\{-\frac{(n-1)s^2}{2\sigma^2}\right\}}_{\chi^2\text{ inversa}}$$

$$\boxed{\mu\mid\sigma^2,\underline{y}\sim N\left(\bar y,\frac{\sigma^2}{n}\right)}$$

$$\boxed{\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}\left(n-1,\;s^2\right)}$$

### 11. Dist. posterior marginal de μ

![foto 11](fotos-revisados/11-261203-WA0195.jpg)

Con $\phi=\sigma^2$ y $A=(n-1)s^2+n(\mu-\bar y)^2$:

$$f(\mu\mid\underline{y})\propto\int_0^\infty\phi^{-\left(\frac n2+1\right)}\exp\left\{-\frac{A}{2\phi}\right\}d\phi$$

Es el núcleo de una $\chi^2$ inversa, así que la integral vale una constante por $A^{-n/2}$:

$$f(\mu\mid\underline{y})\propto\left[1+\frac{n(\mu-\bar y)^2}{(n-1)s^2}\right]^{-\frac{(n-1)+1}{2}}$$

$$\boxed{\mu\mid\underline{y}\sim t_{n-1}\left(\bar y,\;\frac{s^2}{n}\right)}$$

Intervalo de credibilidad: $\bar y\pm t_{n-1,\,1-\alpha/2}\,\dfrac{s}{\sqrt n}$

### 12. Dist. predictiva posterior: planteamiento

![foto 12](fotos-revisados/12-261203-WA0196.jpg)

**Variable:** $\tilde y$, una nueva observación. **Dominio:** $\tilde y\in\mathbb{R}$

**Dist. fundamental:** $\tilde y\mid\mu,\sigma^2\sim N(\mu,\sigma^2)$

**Dist. predictiva posterior**

$$f(\tilde y\mid\underline{y})=\int_0^\infty\int_{-\infty}^{\infty}f(\tilde y\mid\mu,\phi)\,f(\mu,\phi\mid\underline{y})\,d\mu\,d\phi$$

Primero se integra $\phi$ (núcleo de $\chi^2$ inversa):

$$f(\tilde y\mid\underline{y})\propto\int_{-\infty}^{\infty}\left[(\tilde y-\mu)^2+(n-1)s^2+n(\mu-\bar y)^2\right]^{-\frac{n+1}{2}}d\mu$$

### 13. Predictiva: completar cuadrados en μ

![foto 13](fotos-revisados/14-261203-WA0199.jpg)

$$(\tilde y-\mu)^2+n(\mu-\bar y)^2=(n+1)\left[\mu^2-2\mu\,\frac{\tilde y+n\bar y}{n+1}+\frac{\tilde y^2+n\bar y^2}{n+1}\right]$$

Se suma y resta $\left(\dfrac{\tilde y+n\bar y}{n+1}\right)^2$:

$$=(n+1)\left(\mu-\frac{\tilde y+n\bar y}{n+1}\right)^2+\frac{n(\tilde y-\bar y)^2}{n+1}$$

### 14. Predictiva: resultado

![foto 14](fotos-revisados/13-261203-WA0202.jpg)

Al integrar $\mu$ (núcleo de una $t$) queda:

$$f(\tilde y\mid\underline{y})\propto\left[(n-1)s^2+\frac{n(\tilde y-\bar y)^2}{n+1}\right]^{-n/2}$$

$$\boxed{\tilde y\mid\underline{y}\sim t_{n-1}\left(\bar y,\;\left(1+\frac1n\right)s^2\right)}$$

> [!note] El exponente es $-n/2$, es decir $-\frac{(n-1)+1}{2}$. La transcripción de la foto muestra $-\frac{(n+1)+1}{2}$, que no corresponde a una $t_{n-1}$. El resultado final coincide con la diapositiva.

### 15. Ejemplo 15: velocidad de la luz

> [!note] Resuelto en la revisión con los datos del código R del profesor; no apareció en las fotos transcritas.

**Variable**

$y$: tiempo que tarda la luz en recorrer 7442 m, medido como desviación respecto de 24 800 nanosegundos.

$$\underline{y}=(y_1,\dots,y_{64})$$

**Dominio:** $y\in\mathbb{R}$

**Dist. fundamental:** $y\mid\mu,\sigma^2\sim N(\mu,\sigma^2)$, con $n=64$, $\bar y=27.75$, $s^2=25.84$

**Dist. a priori:** $f(\mu,\sigma^2)\propto\sigma^{-2}$

**Dist. posteriores marginales**

$$\mu\mid\underline{y}\sim t_{63}\left(27.75,\;\tfrac{25.84}{64}\right),\qquad\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}(63,\,25.84)$$

| Intervalo del 95 % | Inferior | Superior |
|---|---|---|
| $\mu$ | 26.48 | 29.02 |
| $\sigma^2$ | 18.75 | 37.90 |
| $\tilde y$ (nueva observación) | 17.51 | 37.99 |

## Normal, caso 2: priori conjugada

### 16. Variable, F.V. y dist. a priori

![foto 16](fotos-revisados/15-261203-WA0203.jpg)

**Variable**

$y$: observación continua con distribución normal, $\underline{y}=(y_1,y_2,\dots,y_n)$. **Dominio:** $y\in\mathbb{R}$

**Dist. fundamental:** $y\mid\mu,\sigma^2\sim N(\mu,\sigma^2)$

**F.V.**

$$L(\mu,\sigma^2\mid\underline{y})\propto\sigma^{-n}\exp\left\{-\frac{1}{2\sigma^2}\left[(n-1)s^2+n(\mu-\bar y)^2\right]\right\}$$

**Dist. a priori:** $f(\mu,\sigma^2)=f(\mu\mid\sigma^2)\,f(\sigma^2)$

$$\mu\mid\sigma^2\sim N\left(\mu_0,\frac{\sigma^2}{k_0}\right),\qquad\sigma^2\sim\chi^2\text{-inv}(\nu_0,\sigma_0^2)$$

El producto es la **normal chi-cuadrado inversa de escala**:

$$\mu,\sigma^2\sim N\chi^2\left(\mu_0,\frac{\sigma^2}{k_0},\nu_0,\sigma_0^2\right)$$

$$f(\mu,\sigma^2)\propto\sigma^{-1}\exp\left\{-\frac{k_0}{2\sigma^2}(\mu-\mu_0)^2\right\}(\sigma^2)^{-\left(\frac{\nu_0}{2}+1\right)}\exp\left\{-\frac{\nu_0\sigma_0^2}{2\sigma^2}\right\}$$

### 17. Dist. posterior conjunta

![foto 17](fotos-revisados/16-261203-WA0205.jpg)

$$f(\mu,\sigma^2\mid\underline{y})\propto(\sigma^2)^{-\left(\frac n2+\frac12+\frac{\nu_0}{2}+1\right)}\exp\left\{-\frac{1}{2\sigma^2}\left[(n-1)s^2+\nu_0\sigma_0^2+n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2\right]\right\}$$

**Objetivo:** llevarla a la forma $\underbrace{f(\mu\mid\sigma^2,\underline{y})}_{\text{Normal}}\;\underbrace{f(\sigma^2\mid\underline{y})}_{\chi^2\text{ inversa}}$. Para eso se agrupan los términos en $\mu$:

$$n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2=(n+k_0)\left[\mu^2-2\mu\,\frac{n\bar y+k_0\mu_0}{n+k_0}+\frac{n\bar y^2+k_0\mu_0^2}{n+k_0}\right]$$

### 18. Completar cuadrados y parámetros posteriores

![foto 18](fotos-revisados/17-261203-WA0206.jpg)

Con $\mu_n=\dfrac{k_0\mu_0+n\bar y}{k_0+n}$:

$$n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2=(n+k_0)(\mu-\mu_n)^2+\frac{nk_0}{n+k_0}(\bar y-\mu_0)^2$$

**Dist. posterior**

$$\boxed{\mu,\sigma^2\mid\underline{y}\sim N\chi^2\left(\mu_n,\frac{\sigma^2}{k_n},\nu_n,\sigma_n^2\right)}$$

| Parámetro | Fórmula |
|---|---|
| $\mu_n$ | $\dfrac{k_0}{k_0+n}\mu_0+\dfrac{n}{k_0+n}\bar y$ |
| $k_n$ | $k_0+n$ |
| $\nu_n$ | $\nu_0+n$ |
| $\nu_n\sigma_n^2$ | $\nu_0\sigma_0^2+(n-1)s^2+\dfrac{k_0n}{k_0+n}(\bar y-\mu_0)^2$ |

**Dist. posteriores marginales**

$$\mu\mid\underline{y}\sim t_{\nu_n}\left(\mu_n,\frac{\sigma_n^2}{k_n}\right),\qquad\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}(\nu_n,\sigma_n^2)$$

### 19. Ejemplo 16: rendimiento de un proceso químico

> [!note] Resuelto en la revisión con los datos de la diapositiva; no apareció en las fotos transcritas.

**Variable**

$y$: rendimiento porcentual de un proceso químico, $\underline{y}=(y_1,\dots,y_{20})$. **Dominio:** $y\in\mathbb{R}$ (modelo normal)

**Dist. fundamental:** $y\mid\mu,\sigma^2\sim N(\mu,\sigma^2)$, con $\bar y=11.5$, $s=0.3567$

**Dist. a priori:** $\mu,\sigma^2\sim N\chi^2\left(\mu_0=12,\;\frac{\sigma^2}{2},\;\nu_0=3,\;\sigma_0^2=4\right)$

**Dist. posterior:** $\mu_{20}=11.5455$, $k_{20}=22$, $\nu_{20}=23$, $\sigma_{20}^2=0.6466$

| Intervalo del 95 % | Inferior | Superior |
|---|---|---|
| $\mu$ | 11.19 | 11.90 |
| $\sigma^2$ | 0.391 | 1.272 |

Todo el intervalo para $\mu$ está por debajo de 12, así que hay evidencia de que el rendimiento promedio disminuyó.

## Modelo multinomial

### 20. Multinomial con priori conjugada Dirichlet

> [!note] Resumen de la diapositiva "Distribución a priori conjugada".

**Variable:** $\underline{y}=(y_1,\dots,y_k)$, número de observaciones en cada una de $k$ categorías.

**Dominio:** $y_j\in\{0,1,\dots,n\}$ con $\sum y_j=n$

**Dist. fundamental:** $\underline{y}\mid\underline{\theta}\sim M(n,\underline{\theta})$, con $\sum\theta_j=1$

**Dist. a priori:** $\underline{\theta}\sim D(\alpha_1,\dots,\alpha_k)$

**Dist. posterior**

$$\boxed{\underline{\theta}\mid\underline{y}\sim D(\alpha_1+y_1,\;\dots,\;\alpha_k+y_k)}$$

**Dist. posterior marginal**

$$\theta_j\mid\underline{y}\sim\text{Beta}\left(\alpha_j^*,\;\alpha_0^*-\alpha_j^*\right),\qquad\alpha_j^*=\alpha_j+y_j,\;\;\alpha_0^*=\sum\alpha_j^*$$

### 21. Ejemplo 14: Jeffreys para la multinomial

![foto 21](fotos-revisados/18-261203-WA0187.jpg)

**Variable:** $\underline{y}=(y_1,y_2,y_3)$, conteos en tres categorías.

**Dominio:** $0\le y_i\le n$, $y_1+y_2+y_3=n$. **Parámetros:** $0\le\pi_i\le1$, $\pi_1+\pi_2+\pi_3=1$

**Dist. fundamental:** $\underline{y}\mid\underline{\pi}\sim M(n,\underline{\pi})$

$$f(\underline{y}\mid\underline{\pi})=\frac{n!}{y_1!\,y_2!\,y_3!}\pi_1^{y_1}\pi_2^{y_2}\pi_3^{y_3}$$

$$\log f\propto y_1\log\pi_1+y_2\log\pi_2+y_3\log\pi_3$$

Cada $y_i\mid\underline{\pi}\sim\text{Binomial}(n,\pi_i)$, así que $E[y_i]=n\pi_i$:

$$J_{ii}=\frac{E[y_i\mid\underline{\pi}]}{\pi_i^2}=\frac{n}{\pi_i},\qquad J_{ij}=0$$

### 22. Ejemplo 14: priori final

![foto 22](fotos-revisados/19-261203-WA0190.jpg)

$$J(\underline{\pi})=\begin{bmatrix}n/\pi_1&0&0\\0&n/\pi_2&0\\0&0&n/\pi_3\end{bmatrix},\qquad\det J=\frac{n^3}{\pi_1\pi_2\pi_3}$$

**Dist. a priori**

$$\boxed{f(\underline{\pi})\propto\pi_1^{-1/2}\,\pi_2^{-1/2}\,\pi_3^{-1/2}}$$

Es una $D\left(\tfrac12,\tfrac12,\tfrac12\right)$.

### 23. Ejemplo 17: intención de voto

> [!note] Resuelto en la revisión con los datos de la diapositiva; no apareció en las fotos transcritas.

**Variable:** $y_1$: apoyan al candidato A; $y_2$: apoyan al candidato B; $y_3$: votan en blanco o anulan.

$$\underline{y}=(660,\;581,\;329),\qquad n=1570$$

**Dominio:** $y_j\in\{0,\dots,1570\}$, $\sum y_j=1570$

**Dist. fundamental:** $\underline{y}\mid\underline{\theta}\sim M(1570,\underline{\theta})$

**Dist. a priori:** $\underline{\theta}\sim D(2,2,2)$

**Dist. posterior:** $\underline{\theta}\mid\underline{y}\sim D(662,\;583,\;331)$

La diferencia $\theta_1-\theta_2$ se estima por simulación: su media es cercana a 0.050 y $\Pr(\theta_1>\theta_2\mid\underline{y})\approx0.988$.

### 24. Fallas en un centro de datos (examen, pregunta 2)

![foto 24](fotos-revisados/20-261203-WA0263.jpg)

**Variable**

$y_1,\dots,y_5$: número de fallas críticas en disco, memoria, red, energía y software.

$$\underline{y}=(520,\;310,\;870,\;640,\;660),\qquad\underline{\theta}=(\theta_1,\dots,\theta_5)$$

**Dominio:** $y_j\in\{0,\dots,3000\}$, $\sum y_j=3000$

**Dist. fundamental:** $\underline{y}\mid\underline{\theta}\sim M(3000,\underline{\theta})$

**Dist. a priori:** $\underline{\theta}\sim D(5,3,8,6,7)$

**a. Dist. posterior:** $\underline{\theta}\mid\underline{y}\sim D(525,\,313,\,878,\,646,\,667)$

**b. Dist. posterior marginal:** $\theta_3\mid\underline{y}\sim\text{Beta}(878,\,2151)$

$$\Pr(\theta_3>0.30\mid\underline{y})=0.1100$$

**c.** $\Pr(\text{logit}(\theta_5)>-1.25\mid\underline{y})\approx0.36$, por simulación.

> [!note] En la pizarra sale 0.3604. El valor exacto es 0.367; la diferencia es el error normal de simular.

### 25. Práctica 3, ejercicio 8: conejos

![foto 25](fotos-revisados/21-261203-WA0239.jpg)

**Variable:** $\underline{y}=(y_1,y_2,y_3)$, número de descendientes blancos, negros y grises. Se observó $(5,2,1)$.

**Dominio:** $y_j\in\{0,\dots,8\}$, $\sum y_j=8$

**Dist. fundamental:** $\underline{y}\mid\underline{\theta}\sim M(8,\underline{\theta})$

Se pide $\Pr(\theta_1>\theta_2+\theta_3\mid\underline{y})$ simulando 5000 valores.

| | Dist. a priori | Dist. posterior | Respuesta |
|---|---|---|---|
| a | $D(1,1,1)$ | $D(6,3,2)$ | 0.6326 |
| b | $D(8,4,4)$ | $D(13,6,5)$ | 0.6464 |

## Ejercicios con la normal

### 26. Diámetro de un eje metálico (examen, pregunta 1)

![foto 26](fotos-revisados/26-260615-WA0109.jpg)

**Variable**

$y$: diámetro (en mm) de un tipo de eje metálico.

$$\underline{y}=(y_1,y_2,\dots,y_{14})$$

**Dominio:** $y>0$ (se modela con una normal)

**Dist. fundamental:** $y\mid\mu,\sigma^2\sim N(\mu,\sigma^2)$

**Dist. a priori:** $\mu,\sigma^2\sim N\chi^2\left(\mu_0=12.6,\;\frac{\sigma^2}{8},\;\nu_0=6,\;\sigma_0^2=0.04\right)$

**Dist. posterior:** $\mu_{14}=12.61818$, $k_{14}=22$, $\nu_{14}=20$, $\sigma_{14}^2=0.02693636$

**a. Dist. posteriores marginales**

$$\mu\mid\underline{y}\sim t_{20}(12.61818,\;0.00122438),\qquad\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}(20,\;0.02693636)$$

**b.** $\Pr(12.53643\le\mu\le12.69993\mid\underline{y})=0.97$

**c.** $\Pr(0.01640\le\sigma^2\le0.05298\mid\underline{y})=0.93$

**d.** $\Pr(\sigma>0.15\mid\underline{y})=1-\Pr(\sigma^2\le0.0225\mid\underline{y})=0.7551$

**e.** $\Pr(\mu>12.6\mid\underline{y})=0.6955$

> [!note] ✅ Examen calificado con puntaje completo en las partes a hasta e.

### 27. Práctica 3, ejercicio 4: cloro en sedimentos

![foto 27](fotos-revisados/23-261203-WA0234.jpg)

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

**Variable**

$y$: medición de una espora de *Amanita phalloides* (micras), $\underline{y}=(y_1,\dots,y_{14})$. **Dominio:** $y>0$

**Dist. fundamental:** $y\mid\mu,\sigma^2\sim N(\mu,\sigma^2)$

**Dist. a priori:** $\mu,\sigma^2\sim N\chi^2\left(\mu_0=8.2,\;\frac{\sigma^2}{10},\;\nu_0=5,\;\sigma_0^2=1.6\right)$

**Dist. posterior:** $\mu_{14}=8.4033$, $k_{14}=24$, $\nu_{14}=19$, $\sigma_{14}^2=1.1260$

**a.** $\Pr(7.9258\le\mu\le8.8809\mid\underline{y})=0.96$

**b.** $\Pr(0.6653\le\sigma^2\le2.3253\mid\underline{y})=0.94$

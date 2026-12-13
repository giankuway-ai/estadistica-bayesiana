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

<!-- en-practica -->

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

<!-- en-practica -->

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

<!-- en-practica -->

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

**El camino de las demostraciones** (1 a 6):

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
+ Sumamos y restamos el cuadrado. Queda
$$=(n+1)\left(\mu-\frac{\tilde y+n\bar y}{n+1}\right)^2+\frac{n(\tilde y-\bar y)^2}{n+1}$$
:::

### 14. Predictiva: resultado

![foto 14](fotos-revisados/13-261203-WA0202.jpg)

:::paso r Demostración 7. Integrar μ y reconocer la t
? terminar la predictiva.
+ Llamamos $B=(n-1)s^2+\frac{n(\tilde y-\bar y)^2}{n+1}$. La integral es el núcleo de una t en $\mu$, y vale
$$\int_{-\infty}^\infty\left[B+(n+1)(\mu-m)^2\right]^{-\frac{n+1}{2}}d\mu\;\propto\;B^{-n/2}$$
+ Sacamos $(n-1)s^2$
$$\pr{f(\tilde y\mid\y)\propto\left[1+\frac{1}{n-1}\,\frac{(\tilde y-\bar y)^2}{\left(1+\frac1n\right)s^2}\right]^{-n/2}}$$
+ Queda
$$\boxed{\pr{\tilde y\mid\y\sim t_{n-1}\left(\bar y,\;\left(1+\tfrac1n\right)s^2\right)}}$$
:::

**Qué dice el resultado:** la escala $\left(1+\frac1n\right)s^2$ es la variabilidad de una observación ($s^2$) más lo que no se sabe de $\mu$ ($s^2/n$).

> [!note] El exponente es $-n/2$, es decir $-\frac{(n-1)+1}{2}$. La transcripción de la foto muestra otro, que no corresponde a una $t_{n-1}$; el resultado coincide con la diapositiva.

![Diagrama: marginal de μ frente a la predictiva del Ejemplo 15](diagramas/predictiva.svg)

### 15. Ejemplo 15: velocidad de la luz

**Variable:** $y$: tiempo que tarda la luz en recorrer 7442 m, como desviación respecto de 24 800 ns. $n=64$, $\bar y=27.75$, $s^2=25.84$

**Dist. a priori:** $\ap{f(\mu,\sigma^2)\propto\sigma^{-2}}$

$$\po{\mu\mid\y\sim t_{63}\left(27.75,\;\tfrac{25.84}{64}\right),\qquad\sigma^2\mid\y\sim\chi^2\text{-inv}(63,\,25.84)}$$

**Código del profesor** (Ejemplo 15)

```r
y <- c(28, 29, 24, 37, 36, 26, 29, 26, 22, 20, 25, 23, 32, 27, 33, 24,
       36, 28, 27, 32, 28, 24, 21, 32, 26, 27, 24, 29, 34, 25, 36, 30,
       28, 39, 16, 30, 28, 32, 27, 28, 23, 27, 23, 25, 36, 31, 24, 16,
       29, 21, 26, 27, 25, 40, 31, 28, 30, 26, 32, 19, 29, 22, 33, 25)

n <- length(y)
y.mean <- mean(y)
s2 <- var(y)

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
$$\po{f(\mu,\sigma^2\mid\y)\propto(\sigma^2)^{-\left(\frac n2+\frac12+\frac{\nu_0}{2}+1\right)}\exp\left\{-\frac{(n-1)s^2+\nu_0\sigma_0^2+n(\mu-\bar y)^2+k_0(\mu-\mu_0)^2}{2\sigma^2}\right\}}$$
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
$$=(n+k_0)(\mu-\mu_n)^2+\underbrace{n\bar y^2+k_0\mu_0^2-(n+k_0)\mu_n^2}_{\frac{nk_0}{n+k_0}(\bar y-\mu_0)^2}$$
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
+ Partimos de integrar primero $\mu$: suma de normales independientes
$$\fu{\tilde y\mid\sigma^2,\y\sim\mathcal N\left(\mu_n,\;\sigma^2\left(1+\tfrac1{k_n}\right)\right)}$$
+ Ahora integramos $\sigma^2$
$$\pr{f(\tilde y\mid\y)}\propto\int_0^\infty(\sigma^2)^{-\left(\frac{\nu_n+1}{2}+1\right)}\exp\left\{-\frac{\nu_n\sigma_n^2+\frac{(\tilde y-\mu_n)^2}{1+1/k_n}}{2\sigma^2}\right\}d\sigma^2$$
+ Es una gamma inversa. Queda
$$\boxed{\pr{\tilde y\mid\y\sim t_{\nu_n}\left(\mu_n,\;\sigma_n^2\left(1+\tfrac1{k_n}\right)\right)}}$$
+ Para la suma de $m$ observaciones, la primera línea es $\mathcal N\left(m\mu_n,\sigma^2(m+m^2/k_n)\right)$
$$\boxed{\pr{\sum\tilde y_i\mid\y\sim t_{\nu_n}\left(m\mu_n,\;\sigma_n^2\left(m+\tfrac{m^2}{k_n}\right)\right)}}$$
:::

### 19. Ejemplo 16: rendimiento de un proceso químico

**Variable:** $y$: rendimiento porcentual de un proceso químico. $n=20$, $\bar y=11.5$, $s=0.3567$

**Dist. a priori:** $\ap{\mu,\sigma^2\sim N\chi^2\left(12,\tfrac{\sigma^2}{2},3,4\right)}$. **Posterior:** $\po{\mu_{20}=11.5455,\ k_{20}=22,\ \nu_{20}=23,\ \sigma_{20}^2=0.6466}$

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

**¿Disminuyó el rendimiento?** Todo el intervalo de $\mu$ está por debajo de 12.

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
+ Con $\int_0^bt^{p-1}(b-t)^{q-1}dt\propto b^{p+q-1}$. Queda
$$\boxed{\po{\theta_1\mid\y\sim\mathcal{BE}(\alpha_1^*,\;\alpha_0^*-\alpha_1^*)}}$$
:::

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

**Variable:** $y_1$: apoyan a A; $y_2$: apoyan a B; $y_3$: blanco o nulo. $\underline{y}=(660,581,329)$, $n=1570$

**Dist. a priori:** $\ap{\underline\theta\sim D(2,2,2)}$. **Posterior:** $\po{\underline\theta\mid\y\sim D(662,583,331)}$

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

mean(theta[, 1] - theta[, 2] > 0)
#> [1] 662
#> [1] 583
#> [1] 331
#> [1] 0.986
```

La diferencia $\theta_1-\theta_2$ tiene media cercana a 0.050 y $\Pr(\theta_1>\theta_2\mid\underline{y})\approx0.99$.

![Diagrama: posteriores de las tres proporciones y de la diferencia](diagramas/voto.svg)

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

## Ejercicios de práctica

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

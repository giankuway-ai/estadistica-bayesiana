# Métodos computacionales: apuntes revisados

## Los patrones del capítulo

### 1. Cuando la priori no es conjugada

> [!note] Resumen añadido en la revisión.

La posterior no es una distribución conocida, así que aparece una etapa nueva: **hallar la constante $k$**.

1. **Variable** (en palabras, muestra y dominio) → Dist. fundamental → F.V. → Dist. a priori.
2. **Dist. posterior** con la constante: $f(\theta\mid\underline{y})=k\,L(\theta\mid\underline{y})f(\theta)$
3. **Hallar $k$:** que la posterior integre 1 (o sume 1 si el parámetro es discreto).
4. **Resumir numéricamente:** media y varianza, luego mediana y moda, intervalo y estimador según la pérdida.

| | Parámetro continuo | Parámetro discreto |
|---|---|---|
| Constante | $k=1/\int L\,f\,d\theta$ | $k=1/\sum L\,f$ |
| En R | `integrate`, `uniroot`, `optimize` | un `for` que acumula |

## Parámetro discreto

### 2. Ejemplo 22: componentes con falla

> [!note] Resuelto en la revisión con los datos de la diapositiva y el código R.

> **Enunciado**
>
> Una planta industrial produce un componente electrónico que tiene probabilidad 0.50 de presentar una falla menor detectable en inspección. En cada turno se producen $n$ componentes, cuyo valor es aleatorio, ya que la producción se detiene cuando ocurre una falla crítica en la maquinaria. Sea $y$ el número de componentes con falla menor en el turno. Se sabe por experiencia histórica que $n\sim\mathcal{GE}(0.25)$.
>
> **1.** Hallar la distribución posterior para $n$ si $y=5$. **2.** Calcular el valor esperado y la variancia posterior de $n$. **3.** Calcular la mediana y moda posterior de $n$.

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro discreto @ k=\frac{1}{\sum_\theta f(\y\mid\theta)\,f(\theta)}
Fundamental @ BI @ y\mid n @ n @ 0.5
= Geométrica (es la binomial negativa con α = 1, contando desde 1) @ \begin{gathered}\ap{f(n)=p(1-p)^{n-1}}\\\ap{n\ge1}\end{gathered}
~ Su código de este ejemplo es el que aparece en la solución.
:::

**Variable:** $y$: número de componentes con falla menor en un turno; $n$: total de componentes producidos (desconocido).

**Dominio:** $y\in\{0,1,\dots,n\}$

**Dist. fundamental:** $y\mid n\sim\text{Binomial}(n,0.5)$. **Dist. a priori:** $n\sim\text{Geométrica}(0.25)$

**1. Dist. posterior** con $y=5$:

$$\begin{gathered}f(n\mid y=5)=k\,\frac{n!}{(n-5)!}(0.375)^n\\n=5,6,7,\dots\\k=\frac{1}{14.92992}\end{gathered}$$

**2.** $E[n\mid y]=8.6$, $\text{Var}(n\mid y)=5.76$

**3.** Mediana 8. Hay **dos modas**: 7 y 8, con la misma probabilidad (0.1760).

**Desarrollo completo**

:::paso f Ejemplo 22. Fundamental y verosimilitud
? y componentes con falla de un total n.
+ Cada componente falla con probabilidad 0.5
$$\fu{f(y\mid n)=\binom{n}{y}(0.5)^y(0.5)^{n-y}}$$
+ Con $y=5$
$$\begin{gathered}\ve{L(n\mid y=5)=\frac{n!}{5!\,(n-5)!}(0.5)^n}\\\ve{n\ge5}\end{gathered}$$
:::

:::paso a Ejemplo 22. A priori
? geométrica(0.25).
+ Para $n=1,2,\dots$
$$\ap{f(n)=0.25\,(0.75)^{n-1}}$$
:::

:::paso p Ejemplo 22. Posterior
? producto y constante.
+ Multiplicamos la verosimilitud por la priori
$$\begin{gathered}\po{f(n\mid y=5)}\\=k\;\ve{\frac{n!}{5!\,(n-5)!}(0.5)^n}\;\ap{0.25\,(0.75)^{n-1}}\end{gathered}$$
+ $5!$, $0.25$ y $0.75^{-1}$ no tienen n: entran en k. Juntamos las potencias, $0.5\times0.75=0.375$
$$\boxed{\begin{gathered}\po{f(n\mid y=5)=k\,\frac{n!}{(n-5)!}(0.375)^n}\\n=5,6,\dots\end{gathered}}$$
```r
suma <- 0
for (n in 5:50){
  p <- (factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
}
k <- 1/suma
k
#> [1] 0.0669796
```
```python
import numpy as np
from scipy.special import factorial
N = np.arange(5, 51)   # el último valor hace de "infinito"
nucleo = factorial(N)/factorial(N - 5)*0.375**N
k = 1/nucleo.sum()
print(k.round(7))
#> 0.0669796
```
+ Queda
$$k=1/14.92992=0.066980$$
:::

:::paso n Ejemplo 22. Media, varianza, mediana y moda
? las sumas sobre n.
```r
suma <- 0
for (n in 5:50){
  p <- (factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
}
k <- 1/suma
n <- 5:50
f.post <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
E <- sum(n*f.post)
E
sum(n^2*f.post) - E^2
n[which(cumsum(f.post) >= 0.5)[1]]
round(f.post[n %in% 6:9], 4)
n[abs(f.post - max(f.post)) < 1e-10]
#> [1] 8.6
#> [1] 5.76
#> [1] 8
#> [1] 0.1341 0.1760 0.1760 0.1485
#> [1] 7 8
```
```python
f_post = k*nucleo   # todas las probabilidades juntas
E = (N*f_post).sum()
print(E.round(6))
print(((N**2*f_post).sum() - E**2).round(5))
print(N[(f_post.cumsum() >= 0.5).argmax()])   # mediana
print(f_post[(N >= 6) & (N <= 9)].round(4))
print(N[np.isclose(f_post, f_post.max())])    # dos modas
#> 8.6
#> 5.76
#> 8
#> [0.1341 0.176  0.176  0.1485]
#> [7 8]
```
+ La moda también se ve a mano, comparando dos valores seguidos
$$\frac{f(n+1\mid y)}{f(n\mid y)}=\frac{0.375\,(n+1)}{n-4}$$
+ En $n=7$ vale $0.375\times8/3=1$: $f(7\mid y)=f(8\mid y)$. Antes de 7 la posterior sube y después de 8 baja, así que hay dos modas. `which.max` solo muestra una.
+ Queda
$$\boxed{\begin{gathered}E=8.6,\qquad Var=5.76\\\text{mediana}=8,\qquad\text{modas}=7\ \text{y}\ 8\end{gathered}}$$
:::

### 3. Práctica 6, ejercicio 1: número telefónico
<!-- en-practica -->

![foto 3](fotos-revisados/10-261210-WA0010.jpg)

> [!note] En la hoja vigente (2026-2) son **teleféricos**, no teléfonos: $y$ es el número del teleférico observado. El modelo y los resultados son los mismos.

**Variable:** $y$: número telefónico observado. **Dominio:** $y\in\{1,2,\dots,N\}$

**Dist. fundamental:** $y\mid N\sim\text{Uniforme discreta}(N)$, $f(y\mid N)=1/N$

**Dist. a priori:** $N\sim\text{Geométrica}(0.01)$, $f(N)=0.01(0.99)^{N-1}$

**a. Dist. posterior** con $y=203$:

$$\begin{gathered}f(N\mid y=203)=21.47\,\frac{(0.99)^N}{N}\\N=203,204,\dots\end{gathered}$$

**b.** $E[N\mid y]=279.09$, $\text{Var}(N\mid y)=6394.3$

**c.** Mediana 254, moda 203.

### 4. Práctica 6, ejercicio 2: errores de un programa
<!-- en-practica -->

![foto 4](fotos-revisados/11-261210-WA0011.jpg)

> [!note] La hoja vigente (2026-2) no dice «al 80 % de la ejecución»: solo que durante la ejecución se observaron 5 errores.

**Variable:** $y$: número de errores observados al 80 % de la ejecución del programa. **Dominio:** $y\in\{0,1,\dots,N\}$

**Dist. fundamental:** $y\mid N\sim\text{Uniforme discreta}$, $f(y\mid N)=\dfrac{1}{N+1}$

**Dist. a priori:** $N\sim\text{BN}(8,2)$

**a. Dist. posterior** con $y=5$:

$$\begin{gathered}f(N\mid y=5)=k\,\frac{(N+7)!}{(N+1)!}\,\frac{1}{3^N}\\N\ge5\end{gathered}$$

**b.** Con pérdida valor absoluto, el estimador es la mediana: $\hat N=6$.

### 5. Práctica 6, ejercicio 3: transacciones fallidas
<!-- en-practica -->

![foto 5](fotos-revisados/12-261210-WA0005.jpg)

> [!note] La hoja vigente (2026-2) no dice «hasta el mediodía»: $y$ son las fallidas que el sistema registró en el día.

**Variable:** $y$: transacciones fallidas ocurridas hasta el mediodía; $N$: total del día. **Dominio:** $y\in\{0,1,\dots,N\}$

**Dist. fundamental:** $y\mid N\sim\text{Binomial}(N,0.4)$. **Dist. a priori:** $N\sim\text{Poisson}(3)$

**a. Dist. posterior**

$$f(N\mid y)\propto\binom{N}{y}(0.4)^y(0.6)^{N-y}\,\frac{3^N}{N!}\propto\frac{(1.8)^N}{(N-y)!}$$

$$\boxed{\begin{gathered}f(N\mid y=2)=k\,\frac{(1.8)^N}{(N-2)!}\\N\ge2\end{gathered}}$$

## Parámetro continuo

### 6. Ejemplo 23: tiempo de respuesta de un servidor

![foto 6](fotos-revisados/04-260615-WA0060.jpg)

> **Enunciado**
>
> Un ingeniero de sistemas está evaluando el tiempo de respuesta de un servidor que atiende solicitudes de consulta. Se asume que el tiempo de respuesta tiene distribución exponencial con parámetro $\theta$ que representa la tasa de atención del servidor. Se decide utilizar la distribución a priori $f(\theta)=\frac{2}{\pi(1+\theta^2)}$, $\theta\ge0$. Se registraron los tiempos de respuesta (en segundos) en una muestra de 5 solicitudes: 1.61, 3.72, 2.00, 1.53 y 0.43.
>
> **1.** Hallar la distribución posterior. **2.** Calcular el valor esperado y la variancia posterior. **3.** Calcular la mediana y moda posterior. **4.** Obtener un intervalo de credibilidad central posterior del 92 % para $\theta$. **5.** Encontrar el estimador para $\theta$ cuando la función pérdida es $L(\theta,a)=\frac{(\theta-a)^2}{\theta}$.

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ E @ y\mid\theta @ \theta
= La del enunciado @ \begin{gathered}\ap{f(\theta)=\frac{2}{\pi(1+\theta^2)}}\\\ap{\theta\ge0}\end{gathered}
~ Su código de este ejemplo es el que aparece en la solución.
:::

**Variable**

$y$: tiempo de respuesta (segundos) de un servidor.

$$\underline{y}=(1.61,\;3.72,\;2.00,\;1.53,\;0.43)$$

**Dominio:** $y>0$

**Dist. fundamental:** $y\mid\theta\sim\text{Exp}(\theta)$, $f(y\mid\theta)=\theta e^{-\theta y}$

**F.V.:** $L(\theta\mid\underline{y})=\theta^n\exp\left\{-\theta\sum y_i\right\}$

**Dist. a priori:** $f(\theta)=\dfrac{2}{\pi(1+\theta^2)}$, $\theta\ge0$

**1. Dist. posterior**

$$f(\theta\mid\underline{y})=k\,\frac{\theta^5e^{-9.29\theta}}{1+\theta^2}$$

**Hallar $k$:** $\displaystyle k\int_0^\infty\frac{\theta^5e^{-9.29\theta}}{1+\theta^2}d\theta=1$

$$\boxed{\begin{gathered}f(\theta\mid\underline{y})=7527.968\,\frac{\theta^5e^{-9.29\theta}}{1+\theta^2}\\\theta\ge0\end{gathered}}$$

### 7. Ejemplo 23: media, varianza, mediana y moda

![foto 7](fotos-revisados/06-260615-WA0061.jpg)

**2.**

$$E[\theta\mid\underline{y}]=\int_0^\infty\theta\,f(\theta\mid\underline{y})\,d\theta=0.5906$$

$$\begin{gathered}\text{Var}(\theta\mid\underline{y})\\=E[\theta^2\mid\underline{y}]-(E[\theta\mid\underline{y}])^2=0.0565\end{gathered}$$

**3.** La **mediana** resuelve una ecuación $f(x)=0$:

$$\begin{gathered}\int_0^{\theta_0}f(\theta\mid\underline{y})\,d\theta-0.5=0\\\Rightarrow\quad\theta_0=0.5590\end{gathered}$$

La **moda** es el máximo de la posterior: $0.4957$.

### 8. Ejemplo 23: intervalo y función pérdida

![foto 8](fotos-revisados/08-260615-WA0062.jpg)

**4.** Intervalo central del 92 % (cuantiles 4 y 96):

$$\Pr(0.2469\le\theta\le1.0646\mid\underline{y})=0.92$$

**5.** Con $L(\theta,a)=\dfrac{(\theta-a)^2}{\theta}$:

$$\rho(a,\underline{y})=\int_0^\infty\frac{(\theta-a)^2}{\theta}\,f(\theta\mid\underline{y})\,d\theta$$

El mínimo se alcanza en $\hat\theta=0.495$.

**Desarrollo completo**

:::paso f Ejemplo 23. Fundamental y verosimilitud
? tiempos exponenciales.
+ Cada tiempo
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}}$$
+ Las 5 observaciones; $\sum y_i=9.29$
$$\ve{L(\theta\mid\y)=\theta^5e^{-9.29\,\theta}}$$
:::

:::paso a Ejemplo 23. A priori
? la de la diapositiva.
+ Es la mitad de una Cauchy(0, 1): solo los valores positivos
$$\begin{gathered}\ap{f(\theta)=\frac{2}{\pi(1+\theta^2)}}\\\ap{\theta\ge0}\end{gathered}$$
:::

:::paso p Ejemplo 23, pregunta 1. Posterior
? producto y constante.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{\theta^5e^{-9.29\,\theta}}\;\ap{\frac{2}{\pi(1+\theta^2)}}}$$
+ $2/\pi$ no tiene θ: entra en k
$$\boxed{\begin{gathered}\po{f(\theta\mid\y)=k\,\frac{\theta^5e^{-9.29\theta}}{1+\theta^2}}\\\po{\theta\ge0}\end{gathered}}$$
```r
y <- c(1.61, 3.72, 2.00, 1.53, 0.43)
f <- function(theta){   # cambia: el núcleo de la posterior
  (theta^5)*exp(-theta*sum(y))/(1 + theta^2)
}
k <- 1/integrate(f, lower = 0, upper = Inf)$value
k
posterior <- function(theta) k*f(theta)
#> [1] 7527.968
```
```python
import numpy as np
from scipy.integrate import quad
y = [1.61, 3.72, 2.00, 1.53, 0.43]
f = lambda t: t**5*np.exp(-t*sum(y))/(1 + t**2)   # el núcleo de la posterior
k = 1/quad(f, 0, np.inf)[0]
print(round(k, 3))
posterior = lambda t: k*f(t)
#> 7527.968
```
+ Queda
$$k=7527.968$$
:::

:::paso n Ejemplo 23, preguntas 2 y 3. Media, varianza, mediana y moda
? resúmenes de la posterior.
```r
y <- c(1.61, 3.72, 2.00, 1.53, 0.43)
f <- function(theta){   # cambia: el núcleo de la posterior
  (theta^5)*exp(-theta*sum(y))/(1 + theta^2)
}
k <- 1/integrate(f, lower = 0, upper = Inf)$value
posterior <- function(theta) k*f(theta)
E <- integrate(function(theta) theta*posterior(theta), lower = 0, upper = Inf)$value
print(E, digits = 7)
E.2 <- integrate(function(theta) (theta^2)*posterior(theta), lower = 0, upper = Inf)$value
E.2 - E^2
cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}
mediana <- uniroot(cuantiles, interval = c(0.1, 2), q = 0.5, tol = 1e-10)$root
mediana
optimize(posterior, interval = c(0, 4), maximum = TRUE, tol = 1e-10)$maximum
#> [1] 0.5905763
#> [1] 0.05650573
#> [1] 0.5590199
#> [1] 0.4957422
```
```python
E = quad(lambda t: t*posterior(t), 0, np.inf)[0]
print(round(E, 7))                                               # media
print(round(quad(lambda t: t**2*posterior(t), 0, np.inf)[0] - E**2, 8))   # varianza
from scipy.optimize import brentq
cuantil = lambda q: brentq(lambda t: quad(posterior, 0, t)[0] - q, 0.01, 3)
print(round(cuantil(0.5), 7))   # mediana
from scipy.optimize import minimize_scalar
r = minimize_scalar(lambda t: -posterior(t), bounds=(0, 4), method='bounded', options={'xatol': 1e-10})
print(round(r.x, 7))            # moda
#> 0.5905763
#> 0.05650573
#> 0.5590199
#> 0.4957422
```
+ Queda
$$\boxed{\begin{gathered}E=0.5906,\qquad Var=0.0565\\\text{mediana}=0.5590,\qquad\text{moda}=0.4957\end{gathered}}$$
:::

:::paso n Ejemplo 23, pregunta 4. Intervalo central del 92 %
? 0.04 en cada cola.
```r
y <- c(1.61, 3.72, 2.00, 1.53, 0.43)
f <- function(theta){   # cambia: el núcleo de la posterior
  (theta^5)*exp(-theta*sum(y))/(1 + theta^2)
}
k <- 1/integrate(f, lower = 0, upper = Inf)$value
posterior <- function(theta) k*f(theta)
cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}
uniroot(cuantiles, interval = c(0, 0.5), q = 0.04, tol = 1e-10)$root
uniroot(cuantiles, interval = c(0.5, 3), q = 0.96, tol = 1e-10)$root
#> [1] 0.2469224
#> [1] 1.064617
```
```python
print(round(cuantil(0.04), 7))
print(round(cuantil(0.96), 6))
#> 0.2469224
#> 1.064617
```
+ Queda
$$\boxed{(0.2469,\;1.0646)}$$
:::

:::paso n Ejemplo 23, pregunta 5. Estimador con pérdida (θ − a)²/θ
? minimizar la pérdida esperada.
+ Partimos de
$$\rho(a)=\int_0^\infty\frac{(\theta-a)^2}{\theta}\,\po{f(\theta\mid\y)}\,d\theta$$
+ Derivamos respecto de a e igualamos a cero. No está en las diapositivas: se deduce
$$-2\int_0^\infty\frac{\theta-a}{\theta}f(\theta\mid\y)\,d\theta=0$$
+ Se separa la fracción, $\frac{\theta-a}{\theta}=1-\frac a\theta$, y la posterior integra 1
$$1-a\,E\left[\frac1\theta\,\Big|\,\y\right]=0$$
+ Es un mínimo: la segunda derivada es positiva
$$\rho''(a)=2\,E\left[\frac1\theta\,\Big|\,\y\right]>0$$
+ Queda
$$\boxed{\hat\theta=\frac{1}{E[1/\theta\mid\y]}}$$
```r
y <- c(1.61, 3.72, 2.00, 1.53, 0.43)
f <- function(theta){   # cambia: el núcleo de la posterior
  (theta^5)*exp(-theta*sum(y))/(1 + theta^2)
}
k <- 1/integrate(f, lower = 0, upper = Inf)$value
posterior <- function(theta) k*f(theta)
1/integrate(function(theta) posterior(theta)/theta, lower = 0, upper = Inf)$value
#> [1] 0.4949404
```
```python
print(round(1/quad(lambda t: posterior(t)/t, 0, np.inf)[0], 7))
#> 0.4949404
```
+ Queda
$$\hat\theta=0.4949$$
+ Su código llega a lo mismo probando muchos valores de a y quedándose con el de menor ρ.
:::

### 9. Práctica 6, ejercicio 4: Gamma con forma desconocida
<!-- en-practica -->

![foto 9](fotos-revisados/13-261203-WA0249.jpg)

> [!note] En la hoja vigente (2026-2) es la **pregunta 5**. Allí el 0.5 figura como «escala», pero en la pizarra entra como tasa (escala inversa), y así salen sus respuestas.

**Variable:** $y$: tiempo de respuesta (segundos) de un microservicio crítico, $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y>0$

**Dist. fundamental:** $y\mid\theta\sim\text{Gamma}(\theta,\;0.5)$

$$f(y\mid\theta)=\frac{(0.5)^\theta}{\Gamma(\theta)}y^{\theta-1}e^{-0.5y}$$

**F.V.:** $L(\theta\mid\underline{y})\propto\dfrac{(0.5)^{n\theta}}{[\Gamma(\theta)]^n}\left[\prod y_i\right]^{\theta-1}$

**Dist. a priori:** $\theta\sim\text{Weibull}(2,3)$, $f(\theta)\propto\theta\,e^{-(\theta/3)^2}$

**Dist. posterior**

$$\begin{gathered}f(\theta\mid\underline{y})=k\,\frac{(0.5)^{n\theta}}{[\Gamma(\theta)]^n}\left[\prod y_i\right]^{\theta-1}\theta\,e^{-(\theta/3)^2}\\\theta>0\end{gathered}$$

### 10. Práctica 6, ejercicio 5: normal con priori Cauchy
<!-- en-practica -->

![foto 10](fotos-revisados/14-261210-WA0019.jpg)

> [!note] En la hoja vigente (2026-2) es la **pregunta 6**.

**Variable:** $y$: resistencia a la compresión (MPa) de un nuevo concreto, $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y\in\mathbb{R}$

**Dist. fundamental:** $y\mid\theta\sim N(\theta,4)$

**F.V.:** $L(\theta\mid\underline{y})\propto\exp\left\{-\dfrac n8(\theta-\bar y)^2\right\}$

**Dist. a priori:** $\theta\sim\text{Cauchy}(0,1)$, $f(\theta)\propto\dfrac{1}{1+\theta^2}$

> [!note] La foto termina en la priori. El paso siguiente sería $f(\theta\mid\underline{y})=k\,\exp\{-\frac n8(\theta-\bar y)^2\}/(1+\theta^2)$.

## Método de Monte Carlo

### 11. La idea

![foto 11](fotos-revisados/01-261210-WA0014.jpg)

**Dist. fundamental** → **Dist. a priori** → **Dist. posterior** → **Objetivo:** estimar $h(\theta)$.

$$E[h(\theta)\mid\underline{y}]=\int_\Theta h(\theta)\,f(\theta\mid\underline{y})\,d\theta$$

Se simula $\theta^{(1)},\dots,\theta^{(m)}$ de la posterior y se promedia:

$$\boxed{\bar h=\frac1m\sum_{j=1}^m h(\theta^{(j)})}$$

Error estándar:

$$EE_h=\sqrt{\frac{1}{m(m-1)}\sum_{j=1}^m\left(h(\theta^{(j)})-\bar h\right)^2}$$

### 12. Ejemplo 24: reacción a un antibiótico

![foto 12](fotos-revisados/09-261203-WA0253.jpg)

> **Enunciado**
>
> Se desea estudiar la proporción de pacientes que presentan una reacción negativa frente a un nuevo antibiótico. Se llevó a cabo un estudio administrando una dosis del antibiótico a una muestra de 16 pacientes de los cuales 7 presentaron una reacción negativa. Luego de consultar con algunos especialistas se decide usar a priori una distribución $\theta\sim\mathcal{BE}(\alpha=2,\beta=4)$. Usar el método de Monte Carlo para estimar el logaritmo de la probabilidad que tiene un paciente de presentar una reacción negativa usando una muestra de 1000 valores simulados sobre la distribución posterior con `set.seed(500)`.

:::dist
Fundamental @ B @ y\mid\theta @ \theta
A priori @ BE @ \theta @ 2 @ 4
= Monte Carlo @ \begin{gathered}\bar h=\frac1m\sum_{j=1}^m h(\theta^{(j)})\\EE_h=\sqrt{\frac{1}{m(m-1)}\sum_{j=1}^m\big(h(\theta^{(j)})-\bar h\big)^2}\end{gathered}
~ Su código de este ejemplo es el que aparece en la solución.
:::

**Variable**

$$y=\begin{cases}1&\text{reacción negativa}\\0&\text{reacción positiva}\end{cases}$$

$$\underline{y}=(y_1,\dots,y_{16}),\;\;\sum y_i=7$$

**Dominio:** $y\in\{0,1\}$

**Dist. fundamental:** $y\mid\theta\sim\text{Bernoulli}(\theta)$

**Dist. a priori:** $\theta\sim\text{Beta}(2,4)$

**Dist. posterior:** $\theta\mid\underline{y}\sim\text{Beta}(9,13)$

**Objetivo:** estimar $h(\theta)=\log\theta$ con 1000 simulaciones, `set.seed(500)`.

$$\boxed{\bar h=-0.9300}$$

> [!note] El valor exacto es $-0.9275$; la diferencia es el error de simulación.

> [!note] En la foto la variable aparece codificada con 0 = positiva y 1 = negativa.

**Desarrollo completo**

:::paso f Ejemplo 24. Fundamental y verosimilitud
? Bernoulli, 7 de 16.
+ Cada paciente
$$\fu{f(y\mid\theta)=\theta^y(1-\theta)^{1-y}}$$
+ Multiplicamos los 16; $\sum y_i=7$ y $16-7=9$
$$\ve{L(\theta\mid\y)=\theta^7(1-\theta)^9}$$
:::

:::paso a Ejemplo 24. A priori
? Beta(2, 4).
+ $\theta^{2-1}(1-\theta)^{4-1}$, sin la constante
$$\ap{f(\theta)\propto\theta^{1}(1-\theta)^{3}}$$
:::

:::paso p Ejemplo 24. Posterior
? multiplicar y reconocer el núcleo.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)\propto\ve{\theta^7(1-\theta)^9}\;\ap{\theta^{1}(1-\theta)^{3}}}$$
+ Se suman exponentes
$$\po{f(\theta\mid\y)\propto\theta^{8}(1-\theta)^{12}}$$
+ Es el núcleo de una beta: $\alpha-1=8$ y $\beta-1=12$. Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{BE}(9,\,13)}}$$
:::

:::paso r Ejemplo 24. Monte Carlo para log θ
? promedio de 1000 simulaciones.
```r
RNGkind(sample.kind = "Rejection")
set.seed(500)
theta <- rbeta(1000, shape1 = 9, shape2 = 13)
h <- mean(log(theta))
h
ee.h <- sqrt(var(log(theta))/1000)
ee.h
#> [1] -0.930016
#> [1] 0.00857684
```
```python
import numpy as np
rng = np.random.default_rng(500)
theta = rng.beta(9, 13, 1000)
h = np.log(theta)
print(h.mean().round(7))
print((h.std(ddof=1)/np.sqrt(1000)).round(9))   # error estándar
#> -0.9223179
#> 0.008628011
```
+ Queda
$$\boxed{\bar h=-0.9300,\qquad EE_h=0.0086}$$
:::

## Muestreo de rechazo

### 13. El algoritmo

> [!note] De las diapositivas. Sirve cuando la posterior no es una distribución conocida.

1. Elegir una **función envolvente** $g(\theta)$ fácil de simular y una constante $m$ con $f(\theta\mid\underline{y})<m\,g(\theta)$.
2. Simular $\theta^{(j)}\sim g$.
3. Calcular $R=\dfrac{f(\theta^{(j)}\mid\underline{y})}{m\,g(\theta^{(j)})}$
4. Simular $u\sim U(0,1)$ y **aceptar** $\theta^{(j)}$ si $u<R$.

### 14. Ejemplo 25: incendios con priori Rayleigh

> [!note] Resuelto en la revisión con los datos de la diapositiva y el código R.

> **Enunciado**
>
> El número de incendios semanales ocurridos en una ciudad tiene distribución de Poisson con parámetro $\theta$, cuya distribución a priori es Rayleigh con parámetro $\sigma=2$.
>
> **1.** Hallar la distribución posterior si en una muestra de cinco semanas se observaron en total dos incendios. **2.** Implementar el muestreo de rechazo con `set.seed(4572)` usando 5000 valores simulados desde una función envolvente gamma(shape = 2, scale = 0.5) para estimar $h(\theta)=\sqrt\theta$.

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ P @ y\mid\theta @ \theta
= Rayleigh(σ): es la Weibull(2, σ√2) @ \begin{gathered}\ap{f(\theta)=\frac{\theta}{\sigma^2}\,e^{-\theta^2/(2\sigma^2)}}\\\ap{\theta>0}\end{gathered}
Envolvente (escala 0.5 = tasa 2) @ G @ \theta @ 2 @ 2
= Muestreo de rechazo @ \begin{gathered}f(\theta\mid\y)<m\,g(\theta),\qquad\theta^{(j)}\sim g\\R=\frac{f(\theta^{(j)}\mid\y)}{m\,g(\theta^{(j)})},\qquad u\sim\mathcal U(0,1)\\\text{se acepta si }u<R\end{gathered}
~ Su código de este ejemplo es el que aparece en la solución.
:::

**Variable:** $y$: número de incendios por semana, $n=5$, $\sum y_i=2$. **Dominio:** $y\in\{0,1,2,\dots\}$

**Dist. fundamental:** $y\mid\theta\sim\text{Poisson}(\theta)$. **Dist. a priori:** $\theta\sim\text{Rayleigh}(2)$

**1. Dist. posterior**

$$\begin{gathered}f(\theta\mid\underline{y})=114.5456\;\theta^3\exp\left\{-5\theta-\frac{\theta^2}{8}\right\}\\\theta>0\end{gathered}$$

**2.** Envolvente $\text{Gamma}(\text{shape}=2,\;\text{scale}=0.5)$ con $m=2$, 5000 valores, `set.seed(4572)`, para estimar $h(\theta)=\sqrt\theta$. El valor exacto es 0.848.

Con $m=1$ la envolvente no cubre la posterior; se necesita $m\ge1.64$.

**Desarrollo completo**

:::paso f Ejemplo 25. Fundamental y verosimilitud
? Poisson, 2 incendios en 5 semanas.
+ Cada semana
$$\fu{f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}}$$
+ Multiplicamos las 5 semanas; $\sum y_i=2$ y los factoriales no tienen θ
$$\ve{L(\theta\mid\y)\propto\theta^2e^{-5\theta}}$$
:::

:::paso a Ejemplo 25. A priori
? Rayleigh(2).
+ Con $\sigma^2=4$
$$\ap{f(\theta)=\frac{\theta}{4}\,e^{-\theta^2/8}}$$
+ $1/4$ no tiene θ: se tacha
$$\ap{f(\theta)\propto\theta\,e^{-\theta^2/8}}$$
:::

:::paso p Ejemplo 25, pregunta 1. Posterior
? producto y constante.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{\theta^2e^{-5\theta}}\;\ap{\theta\,e^{-\theta^2/8}}}$$
+ Sumamos exponentes. Queda
$$\boxed{\begin{gathered}\po{f(\theta\mid\y)=k\,\theta^3e^{-5\theta-\theta^2/8}}\\\po{\theta>0}\end{gathered}}$$
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  (theta^3)*exp(-5*theta - (theta^2)/8)
}
k <- 1/integrate(f, lower = 0, upper = Inf)$value
k
posterior <- function(theta) k*f(theta)
#> [1] 114.5456
```
```python
import numpy as np
from scipy.integrate import quad
f = lambda t: t**3*np.exp(-5*t - t**2/8)   # el núcleo de la posterior
k = 1/quad(f, 0, np.inf)[0]
print(round(k, 7))
posterior = lambda t: k*f(t)
#> 114.5456234
```
+ Queda
$$k=114.5456$$
:::

:::paso r Ejemplo 25, pregunta 2. Muestreo de rechazo
? 5000 valores de la Gamma(2, 0.5) y m = 2.
+ Antes de simular comprobamos que $m\,g$ cubra la posterior: el máximo de $f/g$
```r
posterior <- function(x){
  114.5456*(x^3)*exp(-5*x - (x^2)/8)
}
theta <- seq(0.001, 15, 0.001)
max(posterior(theta)/dgamma(theta, shape = 2, scale = 0.5))
#> [1] 1.633987
```
```python
from scipy import stats
envolvente = stats.gamma(2, scale=0.5)
theta = np.arange(0.001, 15, 0.001)
print((posterior(theta)/envolvente.pdf(theta)).max().round(6))
#> 1.633987
```
+ Con $m=1$ no cubre; con $m=2$ sí
```r
posterior <- function(x){
  114.5456*(x^3)*exp(-5*x - (x^2)/8)
}
m <- 2
RNGkind(sample.kind = "Rejection")
set.seed(4572)
theta <- rgamma(5000, shape = 2, scale = 0.5)
aceptacion <- c()
for (i in 1:5000){
  R <- posterior(theta[i])/(m*dgamma(theta[i], shape = 2, scale = 0.5))
  u <- runif(1, min = 0, max = 1)
  ifelse (u < R, aceptacion[i] <- 1, aceptacion[i] <- 0)
}
muestra.si <- theta[aceptacion == 1]
length(muestra.si)
mean(sqrt(muestra.si))
sqrt(var(sqrt(muestra.si))/length(muestra.si))
#> [1] 2490
#> [1] 0.8461398
#> [1] 0.004112814
```
```python
m = 2
rng = np.random.default_rng(4572)
theta = rng.gamma(2, 0.5, 5000)      # de la envolvente
R = posterior(theta)/(m*envolvente.pdf(theta))
muestra = theta[rng.uniform(size=5000) < R]   # se aceptan todos a la vez, sin for
print(len(muestra))
h = np.sqrt(muestra)
print(h.mean().round(7))
print((h.std(ddof=1)/np.sqrt(len(h))).round(9))
#> 2503
#> 0.849509
#> 0.004239202
```
+ Queda
$$\boxed{\begin{gathered}2490\ \text{aceptados}\\\bar h=0.8461,\qquad EE_h=0.0041\end{gathered}}$$
+ El valor exacto de $E[\sqrt\theta\mid\y]$, con `integrate`, es 0.848. Se aceptó $2490/5000=0.498$, cerca de $1/m=0.5$.
:::

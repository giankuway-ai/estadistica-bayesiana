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

**Variable:** $y$: número de componentes con falla menor en un turno; $n$: total de componentes producidos (desconocido).

**Dominio:** $y\in\{0,1,\dots,n\}$

**Dist. fundamental:** $y\mid n\sim\text{Binomial}(n,0.5)$. **Dist. a priori:** $n\sim\text{Geométrica}(0.25)$

**1. Dist. posterior** con $y=5$:

$$f(n\mid y=5)=k\,\frac{n!}{(n-5)!}(0.375)^n,\qquad n=5,6,7,\dots,\qquad k=\frac{1}{14.92992}$$

**2.** $E[n\mid y]=8.6$, $\text{Var}(n\mid y)=5.76$

**3.** Mediana 8, moda 8.

### 3. Práctica 6, ejercicio 1: número telefónico

![foto 3](fotos-revisados/10-261210-WA0010.jpg)

**Variable:** $y$: número telefónico observado. **Dominio:** $y\in\{1,2,\dots,N\}$

**Dist. fundamental:** $y\mid N\sim\text{Uniforme discreta}(N)$, $f(y\mid N)=1/N$

**Dist. a priori:** $N\sim\text{Geométrica}(0.01)$, $f(N)=0.01(0.99)^{N-1}$

**a. Dist. posterior** con $y=203$:

$$f(N\mid y=203)=21.47\,\frac{(0.99)^N}{N},\qquad N=203,204,\dots$$

**b.** $E[N\mid y]=279.09$, $\text{Var}(N\mid y)=6394.3$

**c.** Mediana 254, moda 203.

### 4. Práctica 6, ejercicio 2: errores de un programa

![foto 4](fotos-revisados/11-261210-WA0011.jpg)

**Variable:** $y$: número de errores observados al 80 % de la ejecución del programa. **Dominio:** $y\in\{0,1,\dots,N\}$

**Dist. fundamental:** $y\mid N\sim\text{Uniforme discreta}$, $f(y\mid N)=\dfrac{1}{N+1}$

**Dist. a priori:** $N\sim\text{BN}(8,2)$

**a. Dist. posterior** con $y=5$:

$$f(N\mid y=5)=k\,\frac{(N+7)!}{(N+1)!}\,\frac{1}{3^N},\qquad N\ge5$$

**b.** Con pérdida valor absoluto, el estimador es la mediana: $\hat N=6$.

### 5. Práctica 6, ejercicio 3: transacciones fallidas

![foto 5](fotos-revisados/12-261210-WA0005.jpg)

**Variable:** $y$: transacciones fallidas ocurridas hasta el mediodía; $N$: total del día. **Dominio:** $y\in\{0,1,\dots,N\}$

**Dist. fundamental:** $y\mid N\sim\text{Binomial}(N,0.4)$. **Dist. a priori:** $N\sim\text{Poisson}(3)$

**a. Dist. posterior**

$$f(N\mid y)\propto\binom{N}{y}(0.4)^y(0.6)^{N-y}\,\frac{3^N}{N!}\propto\frac{(1.8)^N}{(N-y)!}$$

$$\boxed{f(N\mid y=2)=k\,\frac{(1.8)^N}{(N-2)!},\qquad N\ge2}$$

## Parámetro continuo

### 6. Ejemplo 23: tiempo de respuesta de un servidor

![foto 6](fotos-revisados/04-260615-WA0060.jpg)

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

$$\boxed{f(\theta\mid\underline{y})=7527.968\,\frac{\theta^5e^{-9.29\theta}}{1+\theta^2},\qquad\theta\ge0}$$

### 7. Ejemplo 23: media, varianza, mediana y moda

![foto 7](fotos-revisados/06-260615-WA0061.jpg)

**2.**

$$E[\theta\mid\underline{y}]=\int_0^\infty\theta\,f(\theta\mid\underline{y})\,d\theta=0.5906$$

$$\text{Var}(\theta\mid\underline{y})=E[\theta^2\mid\underline{y}]-(E[\theta\mid\underline{y}])^2=0.0565$$

**3.** La **mediana** resuelve una ecuación $f(x)=0$:

$$\int_0^{\theta_0}f(\theta\mid\underline{y})\,d\theta-0.5=0\quad\Rightarrow\quad\theta_0=0.5590$$

La **moda** es el máximo de la posterior: $0.4957$.

### 8. Ejemplo 23: intervalo y función pérdida

![foto 8](fotos-revisados/08-260615-WA0062.jpg)

**4.** Intervalo central del 92 % (cuantiles 4 y 96):

$$\Pr(0.2469\le\theta\le1.0646\mid\underline{y})=0.92$$

**5.** Con $L(\theta,a)=\dfrac{(\theta-a)^2}{\theta}$:

$$\rho(a,\underline{y})=\int_0^\infty\frac{(\theta-a)^2}{\theta}\,f(\theta\mid\underline{y})\,d\theta$$

El mínimo se alcanza en $\hat\theta=0.495$.

### 9. Práctica 6, ejercicio 4: Gamma con forma desconocida

![foto 9](fotos-revisados/13-261203-WA0249.jpg)

**Variable:** $y$: tiempo de respuesta (segundos) de un microservicio crítico, $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y>0$

**Dist. fundamental:** $y\mid\theta\sim\text{Gamma}(\theta,\;0.5)$

$$f(y\mid\theta)=\frac{(0.5)^\theta}{\Gamma(\theta)}y^{\theta-1}e^{-0.5y}$$

**F.V.:** $L(\theta\mid\underline{y})\propto\dfrac{(0.5)^{n\theta}}{[\Gamma(\theta)]^n}\left[\prod y_i\right]^{\theta-1}$

**Dist. a priori:** $\theta\sim\text{Weibull}(2,3)$, $f(\theta)\propto\theta\,e^{-(\theta/3)^2}$

**Dist. posterior**

$$f(\theta\mid\underline{y})=k\,\frac{(0.5)^{n\theta}}{[\Gamma(\theta)]^n}\left[\prod y_i\right]^{\theta-1}\theta\,e^{-(\theta/3)^2},\qquad\theta>0$$

### 10. Práctica 6, ejercicio 5: normal con priori Cauchy

![foto 10](fotos-revisados/14-261210-WA0019.jpg)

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

**Variable**

$$y=\begin{cases}1&\text{reacción negativa}\\0&\text{reacción positiva}\end{cases},\qquad\underline{y}=(y_1,\dots,y_{16}),\;\;\sum y_i=7$$

**Dominio:** $y\in\{0,1\}$

**Dist. fundamental:** $y\mid\theta\sim\text{Bernoulli}(\theta)$

**Dist. a priori:** $\theta\sim\text{Beta}(2,4)$

**Dist. posterior:** $\theta\mid\underline{y}\sim\text{Beta}(9,13)$

**Objetivo:** estimar $h(\theta)=\log\theta$ con 1000 simulaciones, `set.seed(500)`.

$$\boxed{\bar h=-0.9300}$$

> [!note] El valor exacto es $-0.9275$; la diferencia es el error de simulación.

> [!note] En la foto la variable aparece codificada con 0 = positiva y 1 = negativa.

## Muestreo de rechazo

### 13. El algoritmo

> [!note] De las diapositivas. Sirve cuando la posterior no es una distribución conocida.

1. Elegir una **función envolvente** $g(\theta)$ fácil de simular y una constante $m$ con $f(\theta\mid\underline{y})<m\,g(\theta)$.
2. Simular $\theta^{(j)}\sim g$.
3. Calcular $R=\dfrac{f(\theta^{(j)}\mid\underline{y})}{m\,g(\theta^{(j)})}$
4. Simular $u\sim U(0,1)$ y **aceptar** $\theta^{(j)}$ si $u<R$.

### 14. Ejemplo 25: incendios con priori Rayleigh

> [!note] Resuelto en la revisión con los datos de la diapositiva y el código R.

**Variable:** $y$: número de incendios por semana, $n=5$, $\sum y_i=2$. **Dominio:** $y\in\{0,1,2,\dots\}$

**Dist. fundamental:** $y\mid\theta\sim\text{Poisson}(\theta)$. **Dist. a priori:** $\theta\sim\text{Rayleigh}(2)$

**1. Dist. posterior**

$$f(\theta\mid\underline{y})=114.5456\;\theta^3\exp\left\{-5\theta-\frac{\theta^2}{8}\right\},\qquad\theta>0$$

**2.** Envolvente $\text{Gamma}(\text{shape}=2,\;\text{scale}=0.5)$ con $m=2$, 5000 valores, `set.seed(4572)`, para estimar $h(\theta)=\sqrt\theta$. El valor exacto es 0.848.

Con $m=1$ la envolvente no cubre la posterior; se necesita $m\ge1.64$.

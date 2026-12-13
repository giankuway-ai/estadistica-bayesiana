# Inferencia bayesiana: apuntes revisados

## Los patrones del capítulo

### 1. Tres tipos de ejercicio, tres recetas

> [!note] Resumen añadido en la revisión, para estudiar. Toda la inferencia se hace sobre la distribución posterior.

**A. Decisión**

[[n Estados, observaciones y acciones]] → [[f f(y∣θ)]] → [[a f(θ)]] → [[p f(θ∣y)]] → [[n ρ(a,y)]] → [[n d(y)]] → [[r RB]]

**B. Estimación**

[[f Fundamental]] → [[v F.V.]] → [[a Priori]] → [[p Posterior]] → [[n estimador según la pérdida]] → [[n intervalo]]

| Función pérdida | Estimador |
|---|---|
| Cuadrática $(\theta-a)^2$ | Media posterior |
| Valor absoluto $\lvert\theta-a\rvert$ | Mediana posterior |
| 0-1 | Moda posterior |

**C. Pruebas de hipótesis**

[[n Hipótesis]] → [[a odds a priori]] → [[p odds posterior]] → [[n factor de Bayes]] → [[n interpretación]]

### 2. De dónde sale cada estimador

En los tres casos se minimiza la **pérdida esperada posterior** $\rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta$. Son las demostraciones de la pizarra.

:::paso p Pérdida cuadrática: la media
? el $a$ que minimiza $\rho$ con $L=(\theta-a)^2$.
+ Partimos de
$$\rho(a,y)=\int(\theta-a)^2\,\po{f(\theta\mid y)}\,d\theta$$
+ Derivamos respecto de $a$ (dentro de la integral) e igualamos a cero
$$\int-2(\theta-a)f(\theta\mid y)\,d\theta=0$$
+ Cancelamos el $-2$ y separamos
$$\int\theta f(\theta\mid y)\,d\theta-a\int f(\theta\mid y)\,d\theta=0$$
+ La primera integral es la media y la segunda vale 1. Queda
$$\boxed{\hat\theta=E[\theta\mid y]}$$
+ La segunda derivada es $2>0$: es un mínimo
$$\frac{d^2\rho}{da^2}=2$$
:::

:::paso p Pérdida valor absoluto: la mediana
? el $a$ que minimiza $\rho$ con $L=|\theta-a|$.
+ El valor absoluto cambia de fórmula en $\theta=a$: se parte la integral
$$\rho=\int_{-\infty}^{a}(a-\theta)f(\theta\mid y)\,d\theta+\int_a^{\infty}(\theta-a)f(\theta\mid y)\,d\theta$$
+ Derivamos; en el borde $(a-a)=0$, así que solo cuenta lo de adentro
$$\frac{d\rho}{da}=\int_{-\infty}^{a}f(\theta\mid y)\,d\theta-\int_a^{\infty}f(\theta\mid y)\,d\theta$$
+ Son las dos colas de la posterior
$$F(a)-[1-F(a)]=0$$
+ Queda
$$\boxed{F(\hat\theta)=\tfrac12\;\Rightarrow\;\hat\theta=\text{Med}[\theta\mid y]}$$
:::

:::paso p Pérdida 0-1: la moda
? el $a$ que minimiza $\rho$ cuando solo importa acertar.
+ Pérdida: 0 cerca y 1 lejos
$$L=0\text{ si }|\theta-a|\le\epsilon,\qquad L=1\text{ si no}$$
+ Solo suma la zona lejana
$$\rho(a,y)=\int_{|\theta-a|>\epsilon}f(\theta\mid y)\,d\theta=1-\Pr(a-\epsilon\le\theta\le a+\epsilon\mid y)$$
+ Para que $\rho$ sea mínima, el intervalo de ancho $2\epsilon$ debe atrapar la mayor probabilidad posible.
+ Con $\epsilon$ pequeño eso ocurre donde la densidad es más alta. Queda
$$\boxed{\hat\theta=\text{Moda}[\theta\mid y]}$$
:::

## Teoría de decisión

### 3. Ejemplo 18: política de vacunación

![foto 3](fotos-revisados/13-261210-WA0039.jpg)

**Estados:** $\theta_1$ = inmune, $\theta_2$ = vulnerable. **Observación:** $y$ = reacción a la prueba. **Acciones:** $a_1$ = vacunar, $a_2$ = no vacunar.

| $f(y\mid\theta)$ | Insignificante | Suave | Moderada | Fuerte |
|---|---|---|---|---|
| $\theta_1$ | 0.35 | 0.30 | 0.21 | 0.14 |
| $\theta_2$ | 0.09 | 0.17 | 0.25 | 0.49 |

:::paso a Priori y pérdida
? los datos del problema.
+ A priori
$$\ap{f(\theta_1)=0.6,\qquad f(\theta_2)=0.4}$$
+ Pérdidas: vacunar a un inmune cuesta 8 y no vacunar a un vulnerable 20
$$L(\theta_1,a_1)=8,\qquad L(\theta_2,a_2)=20$$
:::

:::paso p Posterior
? $f(\theta\mid y)$ para cada reacción.
+ Partimos de Bayes
$$\po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{f(y)}$$
+ Marginal: se suman las dos conjuntas de cada columna
$$f(y)=0.6\,(0.35,0.30,0.21,0.14)+0.4\,(0.09,0.17,0.25,0.49)=(0.246,\;0.248,\;0.226,\;0.280)$$
+ Dividimos
$$\po{f(\theta_1\mid y)=(0.854,\;0.726,\;0.558,\;0.300)}$$
+ Lo que falta para 1. Queda
$$\po{f(\theta_2\mid y)=(0.146,\;0.274,\;0.442,\;0.700)}$$
:::

:::paso n Pérdidas y regla
? la acción más barata para cada reacción.
+ En cada acción sobrevive un solo término
$$\rho(a_1,y)=8f(\theta_1\mid y),\qquad\rho(a_2,y)=20f(\theta_2\mid y)$$
+ Calculamos
$$\rho(a_1)=(6.83,\,5.81,\,4.46,\,2.40),\qquad\rho(a_2)=(2.93,\,5.48,\,8.85,\,14.00)$$
+ Queda
$$\boxed{d(y)=(a_2,\;a_2,\;a_1,\;a_1)}$$
:::

:::paso r Riesgo de Bayes
? el costo promedio de la regla.
+ Ponderamos la pérdida elegida con $f(y)$
$$RB=2.93(0.246)+5.48(0.248)+4.46(0.226)+2.40(0.280)$$
+ Queda
$$\boxed{RB(d)=3.76\text{ soles}}$$
:::

### 4. Ejemplo 19: clasificación de un material

![foto 4](fotos-revisados/15-261210-WA0062.jpg)

**Variable:** $y$: resultado de someter el material a una prueba. **Dominio:** $y>\theta$

:::paso p Posterior
? $f(\theta\mid y)$.
+ Fundamental y F.V. (una observación)
$$\fu{f(y\mid\theta)=e^{-(y-\theta)}},\quad y>\theta$$
+ A priori $E(1)$
$$\ap{f(\theta)=e^{-\theta}},\quad\theta>0$$
+ Multiplicamos: los exponentes de θ se cancelan
$$\po{f(\theta\mid y)}\propto e^{-y+\theta}\,e^{-\theta}=e^{-y}$$
+ No depende de θ, pero θ debe cumplir $0<\theta<y$
$$f(\theta\mid y)=c,\quad0<\theta<y$$
+ La constante es el inverso del largo. Queda
$$\boxed{\po{\theta\mid y\sim U(0,\;y)}}$$
:::

### 5. Ejemplo 19: decisión con $y=4$

![foto 5](fotos-revisados/16-261210-WA0058.jpg)

**Estados:** $\theta_1$ = tipo A $(0<\theta\le1)$, $\theta_2$ = tipo B $(1<\theta\le2)$, $\theta_3$ = tipo C $(\theta>2)$. **Acciones:** clasificarlo como A, B o C.

| $L(\theta,a)$ | $a_1$ | $a_2$ | $a_3$ |
|---|---|---|---|
| $\theta_1$ | 0 | 2 | 4 |
| $\theta_2$ | 1 | 0 | 1 |
| $\theta_3$ | 2 | 1 | 0 |

:::paso n Decidir con y = 4
? la clasificación más barata.
+ Posterior $U(0,4)$: cada estado vale el largo de su tramo entre 4
$$\po{\Pr(\theta_1,\theta_2,\theta_3\mid y)=(\tfrac14,\;\tfrac14,\;\tfrac12)}$$
+ Columna A
$$\rho(a_1,4)=0(\tfrac14)+1(\tfrac14)+2(\tfrac12)=1.25$$
+ Columna B
$$\rho(a_2,4)=2(\tfrac14)+0(\tfrac14)+1(\tfrac12)=1.00$$
+ Columna C
$$\rho(a_3,4)=4(\tfrac14)+1(\tfrac14)+0(\tfrac12)=1.25$$
+ Queda: se clasifica como **tipo B**. ✅ Recalculado.
:::

### 6. Práctica 4, ejercicio 1: polvo atmosférico

![foto 6](fotos-revisados/01-261203-WA0218.jpg)

**Estados:** $\theta_1$ = el distrito supera el estándar, $\theta_2$ = no lo supera. **Observación:** concentración baja ($y_1$), media ($y_2$) o alta ($y_3$). **Acciones:** $a_1$ = invertir en la campaña, $a_2$ = no invertir.

**Dist. a priori:** $\Pr(\theta_1)=0.3$. **Pérdidas:** invertir si no supera, 25; no invertir si supera, 60.

| | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| $f(y)$ | 0.403 | 0.186 | 0.411 |
| $\rho(a_1,y)$ | 22.58 | **16.94** | **12.77** |
| $\rho(a_2,y)$ | **5.81** | 19.35 | 29.34 |
| Regla $d(y)$ | $a_2$ | $a_1$ | $a_1$ |

$$RB(d)=5.81(0.403)+16.94(0.186)+12.77(0.411)=10.74\text{ soles}$$

> [!note] La columna $y_2$ estaba mal transcrita. La tabla se recalculó y reproduce el riesgo 10.74 de la práctica.

<!-- en-practica -->

### 7. Práctica 4, ejercicio 4: concentración de linfocitos

![foto 7](fotos-revisados/18-261210-WA0057.jpg)

**Variable:** $y$: concentración de linfocitos por microlitro. **Dominio:** $y>0$

**Dist. fundamental:** $y\mid\theta\sim E(\theta)$. **Dist. a priori:** $\theta\sim G(1,\;0.004)$

**Dist. posterior:** $\theta\mid y\sim G(\alpha+1,\;\beta+y)=G(2,\;0.009)$, con $y=0.005$.

**Estados:** crítica $(\theta\le200)$, moderada $(200<\theta\le400)$, inicial $(\theta>400)$.

| $L(\theta,a)$ | crítica | moderada | inicial |
|---|---|---|---|
| $\theta_1$ | 0 | 1 | 2 |
| $\theta_2$ | 1 | 0 | 2 |
| $\theta_3$ | 3 | 2 | 0 |

$$\rho(a_1,y)=0.714,\qquad\rho(a_2,y)=0.789,\qquad\rho(a_3,y)=1.749$$

Se clasifica en etapa **crítica**. ✅ Recalculado (la foto muestra $\rho(a_1,y)=0.7142151$).

<!-- en-practica -->

### 8. Desgaste de máquinas (examen)

![foto 8](fotos-revisados/12-260615-WA0107.jpg)

**Estados:** $\theta$ = desgaste alto, medio o bajo. **Observación:** antigüedad menor de 5 años ($y_1$), de 5 a 10 ($y_2$), más de 10 ($y_3$). **Acciones:** $a_1$ = no hacer mantenimiento, $a_2$ = hacerlo.

**Dist. a priori:** 0.40, 0.35, 0.25

**a. Dist. posterior.** Para $y_1$: conjuntas $0.15(0.40)=0.06$, $0.30(0.35)=0.105$, $0.45(0.25)=0.1125$; suman $f(y_1)=0.2775$.

| $f(\theta\mid y)$ | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| Alto | 0.2162 | 0.4088 | 0.5263 |
| Medio | 0.3784 | 0.4088 | 0.2763 |
| Bajo | 0.4054 | 0.1825 | 0.1974 |

**Pérdidas esperadas posteriores**

| | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| $\rho(a_1,y)$ | **5.892** | 8.993 | 9.829 |
| $\rho(a_2,y)$ | 6.216 | **4.686** | **4.658** |
| Regla $d(y)$ | $a_1$ | $a_2$ | $a_2$ |

> [!note] ✅ Puntaje completo (3.0 de 3.0).

### 9. Desgaste de máquinas: riesgo de Bayes

![foto 9](fotos-revisados/11-260615-WA0106.jpg)

**b.** Distribución marginal: $f(y)=(0.2775,\;0.3425,\;0.38)$

$$RB(d)=5.892(0.2775)+4.686(0.3425)+4.658(0.38)=5.01\text{ soles}$$

> [!note] ✅ Puntaje completo (2.0 de 2.0).

### 10. Problema con tres estados (examen)

![foto 10](fotos-revisados/02-261203-WA0267.jpg)

**Estados:** $\theta_1$ óptimo, $\theta_2$ degradado, $\theta_3$ crítico. **Observación:** $y_1$ normal, $y_2$ restringido, $y_3$ bloqueado. **Acciones:** $a_1$ implementar, $a_2$ no implementar.

| $\rho(a,y)$ | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| $a_1$ | **9** | **10.5** | **10.5** |
| $a_2$ | 16 | 23 | 31 |
| Regla $d(y)$ | $a_1$ | $a_1$ | $a_1$ |

$$RB(d)=9.9\text{ soles}$$

> [!note] No verificado: el enunciado no está en el material.

### 11. Clasificación de pacientes: parámetro continuo

![foto 11](fotos-revisados/08-260615-WA0099.jpg)

**Variable:** $y$: lectura del dispositivo de filtración glomerular; $\theta$: valor verdadero. **Dominio:** $y,\theta\in\mathbb{R}$

**Dist. fundamental:** $y\mid\theta\sim N(\theta,25)$. **Dist. a priori:** $\theta\sim N(60,100)$

**Estados:** crítica ($\theta<40$), moderada ($40\le\theta<50$), inicial ($\theta\ge50$).

**Dist. posterior** con $y=40$: $\theta\mid y\sim N(44,\,20)$

**Pérdidas esperadas posteriores:** cada una es la suma de las pérdidas por la probabilidad de cada tramo.

| Clasificar como | $\rho(a,y=40)$ |
|---|---|
| Crítica | 0.9942 |
| **Moderada** | **0.5508** |
| Inicial | 1.2812 |

Se clasifica como **moderada**.

> [!note] ✅ Las tres pérdidas y la decisión coinciden con el recálculo (3.5 de 4.0). ❌ En la parte superior de la misma foto, el intervalo de la pregunta 1c está mal.

<!-- en-practica -->

## Estimación puntual e intervalos

### 12. Ejemplo 20: incendios semanales

![foto 12](fotos-revisados/17-261210-WA0048.jpg)

**Variable:** $y$: número de incendios por semana, $\y=(y_1,\dots,y_{10})$, $\sum y_i=4$. **Dominio:** $y\in\{0,1,2,\dots\}$

:::dist
Fundamental @ P @ y\mid\theta @ \theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20: estimadores, intervalos)
 # Distribucion posterior

y <- c(0, 2, 0, 0, 0, 1, 0, 0, 0, 1)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n

 # Funcion perdida cuadratica

theta.est.1 <- alpha.n/beta.n
theta.est.1

 # Funcion perdida valor absoluto

theta.est.2 <- qgamma(0.5, shape = alpha.n, rate = beta.n)
theta.est.2

 # Funcion perdida 0-1

theta.est.3 <- (alpha.n - 1)/beta.n
theta.est.3

 # Intervalo de credibilidad central posterior al 98% para el parametro

q1 <- qgamma(0.01, shape = alpha.n, rate = beta.n)
q1
q2 <- qgamma(0.99, shape = alpha.n, rate = beta.n)
q2

 # Intervalo de maxima densidad posterior al 98% para el parametro

library(TeachingDemos)
hpd(qgamma, shape = alpha.n, rate = beta.n, conf = 0.98)

 # Graficos de los intervalos de credibilidad

library(fastGraph)
shadeDist(c(0.1622986, 1.19168), "dgamma", parm1 = alpha.n, parm2 = beta.n,
          lower.tail = FALSE, col = c("black", "lightblue"))

shadeDist(c(0.1262341, 1.1174434), "dgamma", parm1 = alpha.n, parm2 = beta.n,
          lower.tail = FALSE, col = c("black", "lightblue"))
```
:::

:::paso p Posterior
? $f(\theta\mid\y)$.
+ F.V. (lo que tiene θ)
$$\ve{L(\theta\mid\y)\propto\theta^{\sum y_i}e^{-n\theta}=\theta^{4}e^{-10\theta}}$$
+ A priori $G(2,1)$
$$\ap{f(\theta)\propto\theta^{2-1}e^{-\theta}}$$
+ Multiplicamos
$$\po{f(\theta\mid\y)\propto\theta^{6-1}e^{-11\theta}}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim G(6,\;11)}}$$
:::

:::paso p Estimadores
? las tres pérdidas.
+ Media y moda de la Gamma; la mediana se pide a R
$$E=\frac{6}{11}=0.5455,\qquad\text{Moda}=\frac{5}{11}=0.4545$$
```r
y <- c(0,2,0,0,0,1,0,0,0,1)
alpha.n <- 2 + sum(y); beta.n <- 1 + length(y)
alpha.n/beta.n
qgamma(0.5, shape = alpha.n, rate = beta.n)
(alpha.n - 1)/beta.n
#> [1] 0.5454545
#> [1] 0.5154692
#> [1] 0.4545455
```
:::

:::paso p Intervalos del 98 %
? el central y el de máxima densidad posterior.
+ **Central:** deja la misma probabilidad en cada cola (0.01). **HPD:** contiene los valores con mayor densidad y es el más corto.
```r
c(qgamma(0.01, alpha.n, beta.n), qgamma(0.99, alpha.n, beta.n))
library(TeachingDemos)
hpd(qgamma, shape = alpha.n, rate = beta.n, conf = 0.98)
#> [1] 0.1622986 1.1916803
#> [1] 0.1262341 1.1174434
```
+ Queda: central **(0.162, 1.192)** y HPD **(0.126, 1.117)**.
:::

![Diagrama: intervalo central y de máxima densidad del 98 % del Ejemplo 20](diagramas/intervalos.svg)

### 13. Calidad con priori gamma inversa (examen)

![foto 13](fotos-revisados/07-260615-WA0098.jpg)

**Variable:** $y$: medida de calidad, $\y=(1.31,\,2.16,\,1.82,\,3.21,\,2.81)$. **Dominio:** $y>0$. **Fundamental:** $\fu{f(y\mid\theta)=\dfrac{y}{\theta}\exp\left\{-\dfrac{y^2}{2\theta}\right\}}$.

:::paso a La priori: media 3 y varianza 9
? $\alpha$ y $\beta$ de la $\mathcal{GI}$.
+ Media y varianza de la tabla de Gelman
$$\frac{\beta}{\alpha-1}=3,\qquad\frac{\beta^2}{(\alpha-1)^2(\alpha-2)}=9$$
+ La varianza es la media al cuadrado entre $\alpha-2$
$$\frac{3^2}{\alpha-2}=9\;\Rightarrow\;\alpha=3$$
+ Queda
$$\ap{\beta=3(\alpha-1)=6,\qquad\theta\sim\mathcal{GI}(3,6)}$$
:::

:::paso p Posterior
? $f(\theta\mid\y)$.
+ F.V.: $\prod y_i$ no tiene θ
$$\ve{L(\theta\mid\y)\propto\theta^{-5}e^{-\sum y_i^2/(2\theta)}}$$
+ Multiplicamos con la priori
$$\po{f(\theta\mid\y)\propto\theta^{-(8+1)}e^{-(6+27.8943/2)/\theta}}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{GI}(8,\;19.947)}}$$
:::

:::paso p Estimadores e intervalo
? mediana, moda y HPD del 90 %.
+ Moda de la Gamma inversa
$$\text{Moda}=\frac{19.947}{9}=2.216$$
```r
library(extraDistr); library(TeachingDemos)
qinvgamma(0.5, 8, 19.94715)
hpd(qinvgamma, alpha = 8, beta = 19.94715, conf = 0.90)
#> [1] 2.600926
#> [1] 1.265984 4.410840
```
+ Queda: mediana **2.601**, moda **2.216**, HPD **(1.266, 4.411)**.
:::

> [!note] ✅ Las partes a y b de este examen tienen puntaje completo. ❌ La parte c (en la página siguiente) está mal: dio (0.036, 0.074), tachado por el corrector. El intervalo de arriba se calculó en la revisión.

### 14. Tiempo de respuesta de un microservicio (práctica 4, ejercicio 15)

![foto 14](fotos-revisados/05-261210-WA0003.jpg)

**Variable:** $y$: tiempo de respuesta (segundos), $n=5$, $\sum y_i^2=28.50$. **Dominio:** $y>0$

**Dist. fundamental:** $f(y\mid\theta)=\sqrt{\dfrac{2}{\pi\theta}}\exp\left\{-\dfrac{y^2}{2\theta}\right\}$

**F.V.:** $L(\theta\mid\underline{y})\propto\theta^{-n/2}\exp\left\{-\dfrac{\sum y_i^2}{2\theta}\right\}$

**Dist. a priori:** $\theta\sim\text{GI}(\alpha,\beta)$ con media 4 y moda 2, así que $\alpha=3$, $\beta=8$.

**a. Dist. posterior:** $\theta\mid\underline{y}\sim\text{GI}\left(\alpha+\frac n2,\;\beta+\frac{\sum y_i^2}{2}\right)=\text{GI}(5.5,\;22.2514)$

**b.** Media 4.945, mediana 4.304, moda 3.423.

**c.** Intervalo central del 90 %: (2.262, 9.728). Máxima densidad posterior: (1.743, 8.171).

**d.** $H_0:\theta\le2$ contra $H_1:2<\theta\le4$. Odds posterior 18.24, factor de Bayes 9.90: evidencia moderada a favor de $H_1$.

> [!note] La transcripción tenía $\beta_n=\beta+\sum y_i^2$ (falta dividir entre 2) y $\beta_5=27.25$. La práctica y el cálculo dan 22.25.

<!-- en-practica -->

### 15. Función pérdida lineal (práctica 4, ejercicio 8)

![foto 15](fotos-revisados/09-260615-WA0100.jpg)

$$L(\theta,a)=\begin{cases}k_0(\theta-a)&\theta\ge a\\k_1(a-\theta)&\theta<a\end{cases}$$

**Pérdida esperada posterior**

$$\rho(a,y)=\int_{-\infty}^{a}k_1(a-\theta)f(\theta\mid y)\,d\theta+\int_a^{\infty}k_0(\theta-a)f(\theta\mid y)\,d\theta$$

**Derivar e igualar a cero**

$$k_1F_{\theta\mid y}(a)=k_0\left(1-F_{\theta\mid y}(a)\right)$$

$$\boxed{\hat\theta=F_{\theta\mid y}^{-1}\left(\frac{k_0}{k_0+k_1}\right)}$$

Es un cuantil de la posterior. Con $k_0=k_1$ sale la mediana.

> [!note] ✅ Puntaje completo (3.0 de 3.0). ❌ **Ojo:** el modelo de regresión de la parte superior de esta foto (pregunta 4) tiene 0 puntos; no lo uses.

<!-- en-practica -->

## Pruebas de hipótesis

### 16. Odds y factor de Bayes

![foto 16](fotos-revisados/03-261203-WA0268.jpg)

$$H_0:\theta\in\Omega_0,\qquad H_1:\theta\in\Omega_1$$

| | A favor de $H_0$ | A favor de $H_1$ | Odds |
|---|---|---|---|
| A priori | $\pi_0$ | $\pi_1$ | $\pi_1/\pi_0$ |
| Posterior | $\alpha_0$ | $\alpha_1$ | $\alpha_1/\alpha_0$ |

$$\boxed{B=\frac{\text{odds posterior}}{\text{odds a priori}}}$$

| Factor de Bayes | Evidencia a favor de $H_1$ |
|---|---|
| Más de 100 | Extrema |
| 30 a 100 | Muy fuerte |
| 10 a 30 | Fuerte |
| 3 a 10 | Moderada |
| 1 a 3 | Débil |

Por debajo de 1 la evidencia favorece a $H_0$, con la escala invertida (0.3, 0.1, 0.03, 0.01).

**Ejemplo 20: ¿el número medio de incendios es menor que 1?** $H_0:\theta\ge1$, $H_1:\theta<1$

Odds a priori 0.359, odds posterior 25.65, $B=71.43$: evidencia **muy fuerte** a favor de $H_1$.

### 17. Lubricante: hipótesis y estimador (examen)

![foto 17](fotos-revisados/10-260615-WA0101.jpg)

**Variable:** $y_i$ = 1 si el vehículo rinde por encima del promedio, 0 si no; $n=20$, $\sum y_i=12$. **Fundamental:** $\fu{y\mid\theta\sim\mathcal B(\theta)}$.

:::paso a La priori: media 1/3 y moda 4/13
? $\alpha$ y $\beta$ de la Beta.
+ Media y moda
$$\frac{\alpha}{\alpha+\beta}=\frac13,\qquad\frac{\alpha-1}{\alpha+\beta-2}=\frac4{13}$$
+ De la primera $\beta=2\alpha$; se reemplaza
$$13(\alpha-1)=4(3\alpha-2)$$
+ Queda
$$\ap{\alpha=5,\;\beta=10}$$
:::

:::paso p Posterior
? $f(\theta\mid\y)$.
+ Multiplicamos
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{12}(1-\theta)^{8}}\,\ap{\theta^{4}(1-\theta)^{9}}=\theta^{16}(1-\theta)^{17}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{BE}(17,\;18)}}$$
:::

:::paso n Parte a: hipótesis
? $H_0:\theta\le0.45$ contra $H_1:\theta>0.45$.
```r
o0 <- pbeta(0.45, 5, 10, lower.tail = FALSE)/pbeta(0.45, 5, 10)
o1 <- pbeta(0.45, 17, 18, lower.tail = FALSE)/pbeta(0.45, 17, 18)
o0
o1
o1/o0
#> [1] 0.2007485
#> [1] 1.957599
#> [1] 9.751501
```
+ Queda: odds a priori 0.201, odds posterior 1.958, $B=9.75$: evidencia moderada a favor de $H_1$.
:::

:::paso n Parte b: estimador
? minimizar $\rho$ con $L=\theta^{-4}+a(a-2\theta)\theta^{-6}$.
+ Derivamos respecto de $a$
$$E[(2a-2\theta)\theta^{-6}]=0\;\Rightarrow\;\hat\theta=\frac{E[\theta^{-5}\mid\y]}{E[\theta^{-6}\mid\y]}$$
+ En la Beta, $E[\theta^{-k}]=B(\alpha-k,\beta)/B(\alpha,\beta)$; al dividir se cancela casi todo
$$\hat\theta=\frac{\alpha-6}{\alpha-6+\beta}$$
+ Queda
$$\boxed{\hat\theta=\frac{11}{29}=0.3793}$$
:::

> [!note] ❌ **La parte a de la foto está mal resuelta** (calificada con 1.0 de 3.0): los odds y el B = 208.8 aparecen tachados. Los valores de arriba son los recalculados. La parte b tiene puntaje completo.

### 18. Desempeño de un sistema automatizado (examen)

![foto 18](fotos-revisados/19-261211-WA0017.jpg)

**Variable:** $y$: horas de operación continua, $n=10$, con $\fu{f(y\mid\theta)=\dfrac{2m^m}{\Gamma(m)\theta^m}y^{2m-1}e^{-my^2/\theta}}$ (Nakagami, $m=2$), $\ap{\theta\sim\mathcal{GI}(8,700)}$ y datos 7.4, 8.2, 7.8, 6.9, 8.1, 7.3, 8.4, 7.6, 7.9, 8.0.

:::paso p Posterior (viene del capítulo 2)
? $f(\theta\mid\y)$.
+ F.V.: con $m=2$ cada dato aporta $\theta^{-2}$
$$\ve{L(\theta\mid\y)\propto\theta^{-20}e^{-2\sum y_i^2/\theta}},\qquad\sum y_i^2=604.08$$
+ Multiplicamos con la priori
$$\po{f(\theta\mid\y)\propto\theta^{-(28+1)}e^{-(700+2(604.08))/\theta}}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{GI}(28,\;1908.16)}}$$
:::

:::paso n Hipótesis
? $H_0:\theta\le50$ (insuficiente) contra $H_1:50<\theta<80$ (adecuado).
```r
library(extraDistr)
a0 <- pinvgamma(50, 28, 1908.16)
a1 <- pinvgamma(80, 28, 1908.16) - a0
a0
a1
a1/a0
#> [1] 0.03680263
#> [1] 0.7403111
#> [1] 20.11571
```
+ Queda: odds posterior **20.12**: el desempeño adecuado es unas 20 veces más probable que el insuficiente.
:::

✅ Recalculado; la foto deja la conclusión sin escribir.

### 19. Riesgo de infección posoperatoria (examen)

![foto 19](fotos-revisados/20-261211-WA0019.jpg)

**Variable:** $y$: resultados positivos en 10 pruebas, $y\in\{0,\dots,10\}$. **Fundamental:** $\fu{y\mid\theta\sim\mathcal{BI}(10,\theta)}$. **A priori:** $\ap{\theta\sim\mathcal{BE}(5,2)}$.

:::paso p Parte a: posterior con y = 4
? $f(\theta\mid y)$.
+ Multiplicamos
$$\po{f(\theta\mid y)}\propto\ve{\theta^4(1-\theta)^6}\,\ap{\theta^{4}(1-\theta)^{1}}=\theta^{8}(1-\theta)^{7}$$
+ Queda
$$\boxed{\po{\theta\mid y\sim\mathcal{BE}(9,\;8)}}$$
:::

**Estados:** bajo $(\theta<0.30)$, moderado $(0.30\le\theta<0.50)$, alto $(\theta\ge0.50)$.

| Verdadero \ clasificado como | Bajo | Moderado | Alto |
|---|---|---|---|
| Bajo | 0 | 2 | 3 |
| Moderado | 1 | 0 | 1 |
| Alto | 3 | 4 | 0 |

:::paso n Parte b: decisión
? la clasificación de menor pérdida.
```r
p <- diff(c(0, pbeta(c(0.3, 0.5), 9, 8), 1)); p
as.vector(p %*% rbind(c(0,2,3), c(1,0,1), c(3,4,0)))
#> [1] 0.02567353 0.37613616 0.59819031
#> [1] 2.1707071 2.4441083 0.4531568
```
+ Queda: se clasifica como **riesgo alto** (menor pérdida, 0.453). ✅ Recalculado.
:::

### 20. Transacciones fallidas: parámetro discreto (examen)

**Variable:** $y$: transacciones fallidas registradas; $N$: total del día (es el parámetro, y es discreto). $\fu{y\mid N\sim\mathcal{BI}(N,0.6)}$, $\ap{N\sim\mathcal P(5)}$.

:::paso p Posterior (está en la misma foto anterior)
? $f(N\mid y)$.
+ Multiplicamos F.V. y priori
$$\po{f(N\mid y)}\propto\ve{\frac{N!}{y!\,(N-y)!}0.6^y\,0.4^{N-y}}\cdot\ap{\frac{5^N e^{-5}}{N!}}$$
+ Se cancela $N!$ y se va lo que no tiene $N$; $0.4\times5=2$
$$\po{f(N\mid y)\propto\frac{2^N}{(N-y)!}},\qquad N\ge y$$
+ La constante es una serie: con $k=N-y$
$$\sum_{N\ge y}\frac{2^N}{(N-y)!}=2^y\sum_{k\ge0}\frac{2^k}{k!}=2^ye^2$$
+ Con $y=3$: $2^3e^2=59.11245$. Queda
$$\boxed{\po{f(N\mid y=3)=0.016917\,\frac{2^N}{(N-3)!}}},\quad N\ge3$$
:::

✅ Recalculado. Equivale a que $N-3\sim\text{Poisson}(2)$.

### 21. Intervalo en el modelo uniforme (examen)

![foto 21](fotos-revisados/21-261211-WA0008.jpg)

**Pregunta:** probar que $\Pr(\theta\in C\mid\underline{y})=(1+y_{(1)}-y_{(n)})^{-1}\int_C I_A(\theta)\,d\theta$, con $A=\left(y_{(n)}-\tfrac12,\;y_{(1)}+\tfrac12\right)$.

> [!note] Demostración añadida en la revisión; la foto solo trae el enunciado. La posterior es $U(A)$ (ver capítulo 5, donde está la parte a), y $A$ mide $\left(y_{(1)}+\tfrac12\right)-\left(y_{(n)}-\tfrac12\right)=1+y_{(1)}-y_{(n)}$. Entonces $f(\theta\mid\underline{y})=(1+y_{(1)}-y_{(n)})^{-1}I_A(\theta)$, y basta integrar sobre $C$.

<!-- en-practica -->

## Ejercicios con modelo normal

### 22. Bolsas de arroz (práctica 4, ejercicio 14)

![foto 22](fotos-revisados/04-261203-WA0150.jpg)

**Variable:** $y$: peso de una bolsa de arroz (gramos), $\underline{y}=(y_1,\dots,y_{10})$. **Dominio:** $y>0$ (se modela con una normal)

**Dist. fundamental:** $y\mid\theta\sim N(\theta,10^2)$. **Dist. a priori:** $\theta\sim N(1000,10^2)$

**a. Dist. posterior:** $\theta\mid\underline{y}\sim N(1006.18,\;9.09)$

**b.** $\Pr(\theta<1008\mid\underline{y})=0.7268$

**c.** $\tilde y=\sum_{i=1}^5\tilde y_i$. **Dist. predictiva posterior:** $N(5\mu_{10},\;25\tau_{10}^2+5(100))$

$$\Pr\left(\tfrac15\tilde y>1005\right)=\Pr(\tilde y>5025\mid\underline{y})=0.5867$$

### 23. Longitud de tornillos

![foto 23](fotos-revisados/06-261210-WA0015.jpg)

**Variable:** $y$: longitud de un tornillo (cm), $\underline{y}=(y_1,\dots,y_{12})$. **Dominio:** $y>0$

**Dist. fundamental:** $y\mid\sigma^2\sim N(5,\sigma^2)$ (media conocida)

**Dist. a priori:** $\sigma^2\sim\chi^2\text{-inv}(2,\;0.065)$

**a. Dist. posterior:** $\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}(14,\;0.009464)$, con $\Pr(\sigma^2\le0.1^2\mid\underline{y})=0.5070$

**b. Dist. predictiva posterior:** $\tilde y\mid\underline{y}\sim t_{14}(5,\;0.009464)$, con $\Pr(\tilde y>5.05\mid\underline{y})=0.3076$

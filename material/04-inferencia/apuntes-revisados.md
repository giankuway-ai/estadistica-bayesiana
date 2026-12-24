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
+ La segunda derivada es $2f(a\mid y)\ge0$: es un mínimo. Queda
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

:::paso f Dist. fundamental
? la probabilidad de cada reacción en cada estado.
+ Son las filas de la tabla (cada una suma 1). Con una persona, la F.V. es la misma tabla leída por columnas.
:::

:::paso a Dist. a priori
? la probabilidad de cada estado antes de la prueba.
+ El 60 % ya está inmunizado
$$\ap{f(\theta_1)=0.6,\qquad f(\theta_2)=0.4}$$
:::

:::paso n Función pérdida
? cuánto cuesta cada error.
+ Vacunar a un inmune cuesta 8 y no vacunar a un vulnerable 20; acertar no cuesta
$$L(\theta_1,a_1)=8,\quad L(\theta_2,a_2)=20,\quad L(\theta_2,a_1)=L(\theta_1,a_2)=0$$
:::

:::paso p Posterior
? $f(\theta\mid y)$ para cada reacción.
+ Partimos de Bayes
$$\po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}$$
+ Marginal: se suman las dos conjuntas de cada columna
$$0.6\,(0.35,\,0.30,\,0.21,\,0.14)+0.4\,(0.09,\,0.17,\,0.25,\,0.49)$$
$$\pr{f(y)=(0.246,\;0.248,\;0.226,\;0.280)}$$
+ Dividimos la conjunta de inmune (0.210, 0.180, 0.126, 0.084) entre la marginal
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

:::paso f Dist. fundamental
? cómo se genera el resultado de la prueba.
+ Exponencial que empieza en θ
$$\fu{f(y\mid\theta)=e^{-(y-\theta)}},\qquad y>\theta$$
:::

:::paso v F.V.
? lo que el dato dice de θ.
+ Con una observación es la misma función vista en θ; la condición $y>\theta$ ahora limita a θ por arriba
$$\ve{L(\theta\mid y)=e^{-y+\theta}},\qquad\theta<y$$
:::

:::paso a Dist. a priori
? la $E(1)$.
+ Función completa
$$\ap{f(\theta)=e^{-\theta}},\qquad\theta>0$$
:::

:::paso p Dist. posterior
? $f(\theta\mid y)$.
+ Partimos de verosimilitud × priori: los exponentes de θ se cancelan
$$\po{f(\theta\mid y)}\propto\ve{e^{-y+\theta}}\;\ap{e^{-\theta}}=e^{-y}$$
+ $e^{-y}$ no depende de θ (es una constante), pero θ debe cumplir las dos condiciones
$$\po{f(\theta\mid y)=c},\qquad0<\theta<y$$
+ El área debe ser 1
$$\int_0^yc\,d\theta=c\,y=1\;\Rightarrow\;c=\frac1y$$
+ Es la densidad de una uniforme. Queda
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

**Pérdidas** (deducidas en la revisión a partir de las tablas de abajo): no hacer mantenimiento cuesta 15 si el desgaste es alto, 7 si es medio y 0 si es bajo; hacerlo cuesta 3, 4 y 10.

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
Posterior+E @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20, capítulo 4: posterior)
 # Distribucion posterior

y <- c(0, 2, 0, 0, 0, 1, 0, 0, 0, 1)
sum(y)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

 # código del profesor (Ejemplo 20, capítulo 4: estimadores)
 # Funcion perdida cuadratica

theta.est.1 <- alpha.n/beta.n
theta.est.1

 # Funcion perdida valor absoluto

theta.est.2 <- qgamma(0.5, shape = alpha.n, rate = beta.n)
theta.est.2

 # Funcion perdida 0-1

theta.est.3 <- (alpha.n - 1)/beta.n
theta.est.3

 # código del profesor (Ejemplo 20, capítulo 4: intervalos)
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
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from scipy.optimize import minimize_scalar
# Ejemplo 20: Poisson con priori gamma
y = [0, 2, 0, 0, 0, 1, 0, 0, 0, 1]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(sum(y), alpha_n, beta_n)
post = stats.gamma(alpha_n, scale=1/beta_n)       # scale = 1/tasa

# Ejemplo 20: un estimador por función de pérdida
print(post.mean().round(7))                       # cuadrática: la media
print(post.median().round(7))                     # valor absoluto: la mediana
print(round((alpha_n - 1)/beta_n, 7))             # 0-1: la moda

# Ejemplo 20: intervalo central y de máxima densidad, al 98 %
print(post.ppf([0.01, 0.99]).round(7))
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
print(hpd(post, 0.98).round(6))

# Gráficos de los dos intervalos
t = np.linspace(0, 2, 500)
for li, ls in [(0.1622986, 1.19168), (0.1262341, 1.1174434)]:
    dentro = (t >= li) & (t <= ls)
    plt.plot(t, post.pdf(t), 'k'); plt.fill_between(t[dentro], post.pdf(t[dentro]), color='lightblue'); plt.show()
#> 4 6 11
#> 0.5454545
#> 0.5154692
#> 0.4545455
#> [0.1622986 1.1916803]
#> [0.126234 1.117443]
```
:::

:::paso f Dist. fundamental
? cómo se genera el número de incendios de **una** semana.
+ Poisson con media θ
$$\fu{f(y\mid\theta)=\frac{\theta^{y}e^{-\theta}}{y!}},\qquad y=0,1,2,\dots$$
:::

:::paso v F.V.
? la información de las 10 semanas.
+ Partimos del producto y juntamos las bases iguales
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^{10}\fu{\frac{\theta^{y_i}e^{-\theta}}{y_i!}}=\frac{\theta^{\sum y_i}e^{-10\theta}}{\prod y_i!}$$
+ Tachamos $\prod y_i!$ (no depende de θ) y reemplazamos $\sum y_i=4$. Queda
$$\ve{L(\theta\mid\y)\propto\theta^{4}e^{-10\theta}}$$
:::

:::paso a Dist. a priori
? la $G(2,1)$ sin su constante.
+ Tachamos $1^2/\Gamma(2)$
$$\ap{f(\theta)\propto\theta^{2-1}e^{-\theta}}$$
:::

:::paso p Dist. posterior
? $f(\theta\mid\y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{4}e^{-10\theta}}\;\ap{\theta^{2-1}e^{-\theta}}$$
+ Sumamos exponentes: es el núcleo de una Gamma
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
alpha.n <- 2 + sum(y)
beta.n <- 1 + length(y)
alpha.n/beta.n
qgamma(0.5, shape = alpha.n, rate = beta.n)
(alpha.n - 1)/beta.n
#> [1] 0.5454545
#> [1] 0.5154692
#> [1] 0.4545455
```
```python
from scipy import stats
y = [0, 2, 0, 0, 0, 1, 0, 0, 0, 1]
alpha_n = 2 + sum(y)
beta_n = 1 + len(y)
post = stats.gamma(alpha_n, scale=1/beta_n)   # scale = 1/tasa
print(post.mean().round(7))
print(post.median().round(7))
print(round((alpha_n - 1)/beta_n, 7))
#> 0.5454545
#> 0.5154692
#> 0.4545455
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
```python
print(post.ppf([0.01, 0.99]))   # central
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
print(hpd(post, 0.98))
#> [0.16229859 1.19168033]
#> [0.12623413 1.11744336]
```
+ Los gráficos de `shadeDist` del código del profesor usan estos mismos límites.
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

:::paso v F.V.
? la información de los cinco datos.
+ Producto de las fundamentales; $\prod y_i$ no tiene θ y se tacha
$$\ve{L(\theta\mid\y)\propto\theta^{-5}\exp\left\{-\frac{27.8943}{2\theta}\right\}},\qquad\sum y_i^2=27.8943$$
:::

:::paso p Dist. posterior
? $f(\theta\mid\y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{-5}e^{-27.8943/(2\theta)}}\;\ap{\theta^{-(3+1)}e^{-6/\theta}}$$
+ Sumamos exponentes: $5+3+1=8+1$ y $6+13.9472=19.9472$
$$\po{f(\theta\mid\y)\propto\theta^{-(8+1)}e^{-19.9472/\theta}}$$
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
```python
from scipy import stats
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
post = stats.invgamma(8, scale=19.94715)
print(post.median().round(6))
print(hpd(post, 0.90))
#> 2.600926
#> [1.2659842 4.4108397]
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

**d.** $H_0:\theta\le2$ contra $H_1:2<\theta\le4$. Odds posterior 18.24, factor de Bayes 9.90: evidencia moderada a favor de $H_1$. (Las hipótesis no cubren $\theta>4$, que tiene probabilidad 0.567.)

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

:::dist
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20, capítulo 4: pruebas de hipótesis)
 # Odds a priori

pi.1 <- pgamma(1, shape = alpha, rate = beta)
pi.1
pi.0 <- 1 - pi.1
pi.0
odds.priori <- pi.1/pi.0
odds.priori

 # Odds posterior

alpha.1 <- pgamma(1, shape = alpha.n, rate = beta.n)
alpha.1
alpha.0 <- 1 - alpha.1
alpha.0
odds.posterior <- alpha.1/alpha.0
odds.posterior

 # Factor de Bayes

B <- odds.posterior/odds.priori
B
```
```python
from scipy import stats
# (posterior del Ejemplo 20, para que lo siguiente corra)
alpha, beta = 2, 1; alpha_n, beta_n = 6, 11
post = stats.gamma(alpha_n, scale=1/beta_n)       # scale = 1/tasa

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
```
:::

:::paso a Odds a priori
? cuántas veces más probable era $H_1$ antes de los datos, con $\theta\sim G(2,1)$.
+ Partimos de
$$\ap{\pi_1=\Pr(\theta<1)},\qquad\ap{\pi_0=1-\pi_1},\qquad\text{odds a priori}=\frac{\pi_1}{\pi_0}$$
```r
alpha <- 2
beta <- 1
pi.1 <- pgamma(1, shape = alpha, rate = beta)
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
c(pi.0, pi.1)
odds.priori
#> [1] 0.7357589 0.2642411
#> [1] 0.3591409
```
```python
from scipy import stats
priori = stats.gamma(2, scale=1/1)
pi_1 = priori.cdf(1); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(round(pi_0, 9), round(pi_1, 9))
print(round(odds_priori, 10))
#> 0.735758882 0.264241118
#> 0.3591409142
```
:::

:::paso p Odds posterior
? lo mismo después de los datos, con $\theta\mid\y\sim G(6,11)$.
+ Partimos de
$$\po{\alpha_1=\Pr(\theta<1\mid\y)},\qquad\po{\alpha_0=1-\alpha_1},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}$$
```r
alpha.n <- 6
beta.n <- 11
alpha.1 <- pgamma(1, shape = alpha.n, rate = beta.n)
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
c(alpha.0, alpha.1)
odds.posterior
#> [1] 0.03751981 0.96248019
#> [1] 25.65258
```
```python
post = stats.gamma(6, scale=1/11)
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(round(alpha_0, 9), round(alpha_1, 9))
print(round(odds_posterior, 7))
#> 0.037519814 0.962480186
#> 25.6525841
```
:::

:::paso n Factor de Bayes y decisión
? cuánto cambiaron los datos la creencia.
+ Partimos de
$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
B <- odds.posterior/odds.priori
B
#> [1] 71.42763
```
```python
B = odds_posterior/odds_priori
print(round(B, 8))
#> 71.42762928
```
+ Queda: odds a priori **0.359**, odds posterior **25.65**, $B=$ **71.43**.
+ **Decisión:** $H_1$, con probabilidad posterior 0.962 y evidencia **muy fuerte** a su favor: sí se puede afirmar que el número medio es menor que 1.
:::

### 17. Lubricante: hipótesis y estimador (examen)

![foto 17](fotos-revisados/10-260615-WA0101.jpg)

**Variable:** $y_i$ = 1 si el vehículo rinde por encima del promedio, 0 si no; $n=20$, $\sum y_i=12$. **Fundamental:** $\fu{y\mid\theta\sim\mathcal B(\theta)}$.

:::paso a La priori: media 1/3 y moda 4/13
? $\alpha$ y $\beta$ de la Beta.
+ Media y moda
$$\frac{\alpha}{\alpha+\beta}=\frac13,\qquad\frac{\alpha-1}{\alpha+\beta-2}=\frac4{13}$$
+ De la primera $\alpha+\beta=3\alpha$, o sea $\beta=2\alpha$; se reemplaza en la segunda
$$13(\alpha-1)=4(3\alpha-2)$$
+ Abrimos y despejamos
$$13\alpha-13=12\alpha-8\;\Rightarrow\;\alpha=5$$
+ Queda
$$\ap{\alpha=5,\;\beta=10}$$
:::

:::paso v F.V.
? la información de los 20 vehículos.
+ Producto de Bernoulli: 12 éxitos y 8 fracasos
$$\ve{L(\theta\mid\y)=\prod_{i=1}^{20}\theta^{y_i}(1-\theta)^{1-y_i}=\theta^{12}(1-\theta)^{8}}$$
:::

:::paso p Dist. posterior
? $f(\theta\mid\y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{12}(1-\theta)^{8}}\;\ap{\theta^{5-1}(1-\theta)^{10-1}}$$
+ Sumamos exponentes
$$\po{f(\theta\mid\y)\propto\theta^{17-1}(1-\theta)^{18-1}}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{BE}(17,\;18)}}$$
:::

:::paso n Parte a: hipótesis
? $H_0:\theta\le0.45$ contra $H_1:\theta>0.45$.
+ Cociente de probabilidades con la priori, con la posterior, y $B$
```r
pi.1 <- pbeta(0.45, 5, 10, lower.tail = FALSE)      # cambia: Beta y H1 es theta > 0.45
odds.priori <- pi.1/(1 - pi.1)
alpha.1 <- pbeta(0.45, 17, 18, lower.tail = FALSE)  # cambia: Beta y H1 es theta > 0.45
odds.posterior <- alpha.1/(1 - alpha.1)
B <- odds.posterior/odds.priori
odds.priori
odds.posterior
B
#> [1] 0.2007485
#> [1] 1.957599
#> [1] 9.751501
```
```python
from scipy import stats
pi_1 = stats.beta.sf(0.45, 5, 10)      # H1 es theta > 0.45
odds_priori = pi_1/(1 - pi_1)
alpha_1 = stats.beta.sf(0.45, 17, 18)
odds_posterior = alpha_1/(1 - alpha_1)
B = odds_posterior/odds_priori
print(round(odds_priori, 10))
print(round(odds_posterior, 7))
print(round(B, 8))
#> 0.2007484882
#> 1.9575991
#> 9.75150097
```
+ Queda: odds a priori 0.201, odds posterior 1.958, $B=9.75$: se elige $H_1$, con evidencia moderada.
:::

:::paso n Parte b: estimador
? minimizar $\rho$ con $L=\theta^{-4}+a(a-2\theta)\theta^{-6}$. No está en las diapositivas: se deduce.
+ Derivamos respecto de $a$
$$E[(2a-2\theta)\theta^{-6}]=0\;\Rightarrow\;\hat\theta=\frac{E[\theta^{-5}\mid\y]}{E[\theta^{-6}\mid\y]}$$
+ Con la $\mathcal{BE}(17,18)$; la constante se cancela
$$\hat\theta=\frac{\int_0^1\theta^{12-1}(1-\theta)^{18-1}d\theta}{\int_0^1\theta^{11-1}(1-\theta)^{18-1}d\theta}$$
+ Cada integral es $\Gamma(a)\Gamma(b)/\Gamma(a+b)$; se cancela $\Gamma(18)$
$$\hat\theta=\frac{\Gamma(12)}{\Gamma(11)}\cdot\frac{\Gamma(29)}{\Gamma(30)}$$
+ Queda
$$\boxed{\hat\theta=\frac{11}{29}=0.3793}$$
:::

> [!note] ❌ **La parte a de la foto está mal resuelta** (calificada con 1.0 de 3.0): los odds y el B = 208.8 aparecen tachados. Los valores de arriba son los recalculados. La parte b tiene puntaje completo.

### 18. Desempeño de un sistema automatizado (examen)

![foto 18](fotos-revisados/19-261211-WA0017.jpg)

**Variable:** $y$: horas de operación continua, $n=10$, con $\fu{f(y\mid\theta)=\dfrac{2m^m}{\Gamma(m)\theta^m}y^{2m-1}e^{-my^2/\theta}}$ (Nakagami, $m=2$), $\ap{\theta\sim\mathcal{GI}(8,700)}$ y datos 7.4, 8.2, 7.8, 6.9, 8.1, 7.3, 8.4, 7.6, 7.9, 8.0.

:::paso v F.V.
? la información de los 10 datos.
+ Con $m=2$ cada dato aporta $\theta^{-2}$; lo que no tiene θ se tacha
$$\ve{L(\theta\mid\y)\propto\prod_{i=1}^{10}\theta^{-2}e^{-2y_i^2/\theta}=\theta^{-20}e^{-2(604.08)/\theta}},\qquad\sum y_i^2=604.08$$
:::

:::paso p Dist. posterior (viene del capítulo 2)
? $f(\theta\mid\y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{-20}e^{-1208.16/\theta}}\;\ap{\theta^{-(8+1)}e^{-700/\theta}}$$
+ Sumamos exponentes
$$\po{f(\theta\mid\y)\propto\theta^{-(28+1)}e^{-1908.16/\theta}}$$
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
```python
from scipy import stats
post = stats.invgamma(28, scale=1908.16)
a0 = post.cdf(50)
a1 = post.cdf(80) - a0
print(a0.round(8))
print(a1.round(7))
print((a1/a0).round(5))
#> 0.03680263
#> 0.7403111
#> 20.11571
```
+ Queda: odds posterior **20.12**: el desempeño adecuado es unas 20 veces más probable que el insuficiente.
+ Las hipótesis no cubren $\theta\ge80$, que tiene probabilidad $1-0.0368-0.7403=0.223$.
:::

✅ Recalculado; la foto deja la conclusión sin escribir.

### 19. Riesgo de infección posoperatoria (examen)

![foto 19](fotos-revisados/20-261211-WA0019.jpg)

**Variable:** $y$: resultados positivos en 10 pruebas, $y\in\{0,\dots,10\}$. **Fundamental:** $\fu{y\mid\theta\sim\mathcal{BI}(10,\theta)}$. **A priori:** $\ap{\theta\sim\mathcal{BE}(5,2)}$.

:::paso v Parte a: F.V. con y = 4
? lo que el dato dice de θ.
+ Tachamos $\binom{10}{4}$
$$\ve{L(\theta\mid y)\propto\theta^{4}(1-\theta)^{6}}$$
:::

:::paso p Parte a: posterior con y = 4
? $f(\theta\mid y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid y)}\propto\ve{\theta^{4}(1-\theta)^{6}}\;\ap{\theta^{5-1}(1-\theta)^{2-1}}$$
+ Sumamos exponentes
$$\po{f(\theta\mid y)\propto\theta^{9-1}(1-\theta)^{8-1}}$$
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
+ Probabilidad de cada tramo con la posterior, y luego $\rho(a,y)=\sum_iL(\theta_i,a)\,\po{\Pr(\theta_i\mid y)}$ por columnas
```r
p <- diff(c(0, pbeta(c(0.3, 0.5), 9, 8), 1)); p
as.vector(p %*% rbind(c(0,2,3), c(1,0,1), c(3,4,0)))
#> [1] 0.02567353 0.37613616 0.59819031
#> [1] 2.1707071 2.4441083 0.4531568
```
```python
import numpy as np
from scipy import stats
p = np.diff([0, *stats.beta.cdf([0.3, 0.5], 9, 8), 1]); print(p)
print(p @ np.array([[0, 2, 3], [1, 0, 1], [3, 4, 0]]))
#> [0.02567353 0.37613616 0.59819031]
#> [2.17070709 2.44410829 0.45315675]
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

# Regresión bayesiana: apuntes revisados

## El patrón del capítulo

### 1. Etapas de un ejercicio de regresión

> [!note] Resumen añadido en la revisión a partir de las fotos, el código R y la práctica 5.

1. **Variables:** definir en palabras $y$ y cada $x_j$, con sus unidades.
2. **Modelo:** $y_i=\beta_0+\beta_1x_{i1}+\dots+\beta_kx_{ik}+\varepsilon_i$, con $\varepsilon_i\sim N(0,\sigma^2)$ independientes.
3. **Mínimos cuadrados (OLS):** `lm(..., x = TRUE, y = TRUE)`
4. **Dist. a priori** no informativa y **simulación de la posterior:** `blinreg`
5. **Modelo estimado:** mediana de los valores simulados.
6. **Valor promedio**, $E(y\mid x)$: `blinregexpected`
7. **Predicción de una observación**, $\tilde y$: `blinregpred`
8. **Validación:** predictiva posterior y probabilidad de outlier con `bayesresiduals`.

> [!note] Semillas. El resultado solo coincide si se respeta el orden: `set.seed` antes de `blinreg`, y el segundo `set.seed` antes de `blinregpred`. Todos los números de este capítulo se volvieron a calcular en R con el paquete `LearnBayes` y los datos del curso.

## Teoría

### 2. Distribución a priori y posterior

![foto 2](fotos-revisados/01-261210-WA0023.jpg)

**Dist. a priori**

$$f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}$$

**Dist. posterior** $f(\boldsymbol\beta,\sigma^2\mid\underline{y})$, que se separa en dos:

Condicional:

$$\begin{gathered}\boldsymbol\beta\mid\sigma^2,\underline{y}\sim N\left(\hat{\boldsymbol\beta},\;\sigma^2V_\beta\right)\\\hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\underline{y}\\V_\beta=(X^TX)^{-1}\end{gathered}$$

Marginal:

$$\begin{gathered}\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}\left(n-k-1,\;s^2\right)\\s^2=\frac{(\underline{y}-X\hat{\boldsymbol\beta})^T(\underline{y}-X\hat{\boldsymbol\beta})}{n-k-1}\end{gathered}$$

**Valores ajustados** (matriz sombrero $H$):

$$\hat{\underline{y}}=X\hat{\boldsymbol\beta}=\underbrace{X(X^TX)^{-1}X^T}_{H}\,\underline{y}$$

**Dist. predictiva posterior**

$$\begin{gathered}f(\tilde y\mid\underline{y})=\\\iint f(\tilde y\mid\boldsymbol\beta,\sigma^2)\,f(\boldsymbol\beta,\sigma^2\mid\underline{y})\,d\boldsymbol\beta\,d\sigma^2\end{gathered}$$

En la práctica no se integra: se simula.

### 3. Validación del modelo

![foto 3](fotos-revisados/03-261210-WA0077.jpg)

- **Con la predictiva posterior:** para cada observación se simulan 5000 valores $\tilde y_i$ y se toman los percentiles 5 y 95. Si el $y_i$ observado cae fuera o en un extremo, es un posible outlier.
- **Con los residuales bayesianos:** la probabilidad a priori de ser outlier es $\Pr(|\varepsilon_i|>k\sigma)=2\Phi(-k)$, con $\Phi(z)=\Pr(Z\le z)$ y $Z\sim N(0,1)$. Se compara con la posterior $p_i=\Pr(|\varepsilon_i|>k\sigma\mid\underline{y})$.

> [!warning] La diapositiva 7 escribe $z_1=(k-\hat\varepsilon_i/\sigma)/\sqrt{1-h_{ii}}$. La deducción da $\sqrt{h_{ii}}$ en el denominador, que es lo que calcula `bayesresiduals`. Conviene consultarlo con el profesor.

## Ejercicios

### 4. Ejemplo 21: precio de departamentos

![foto 4](fotos-revisados/02-261210-WA0009.jpg)

> **Enunciado**
>
> Una empresa inmobiliaria desea hallar un modelo de regresión para $Y$ = precio de un departamento (miles de dólares) en función de: $X_1$ = área construida (m²), $X_2$ = distancia al centro comercial (cientos de metros) y $X_3$ = antigüedad (años). La empresa quiere estimar el precio de los departamentos para las combinaciones A (200, 8, 0), B (150, 8, 0), C (200, 10, 1) y D (150, 10, 1) de área, distancia y antigüedad.
>
> Se pide:
>
> 1. Hallar el modelo de regresión lineal múltiple usando el método de mínimos cuadrados ordinarios.
> 2. Realizar el proceso de simulación de los coeficientes de regresión del modelo, considerando una distribución a priori no informativa. Usar 5000 números pseudoaleatorios y `set.seed(500)`.
> 3. Estimar los coeficientes de regresión del modelo usando los valores simulados obtenidos en la pregunta anterior.
> 4. Estimar el precio promedio de los departamentos en las combinaciones A, B, C y D usando los valores simulados obtenidos en la pregunta 2.
> 5. Realizar el proceso de simulación del precio de los departamentos en las combinaciones A, B, C y D a partir de la distribución predictiva posterior usando `set.seed(600)`.
> 6. Estimar el precio de los departamentos en las combinaciones A, B, C y D usando los valores simulados obtenidos en la pregunta anterior.
> 7. Validar el modelo de regresión estimado usando la distribución predictiva posterior y los residuales Bayesianos. Usar `set.seed(700)`.

**Variables:** $y$ = precio de un departamento (miles de dólares); $x_1$ = área construida (m²); $x_2$ = distancia al centro comercial (cientos de metros); $x_3$ = antigüedad (años). Datos `AlfaroSolano` ($n=21$).

**Mínimos cuadrados**

$$\hat y=75.7293+0.2847x_1+0.9182x_2-3.3766x_3$$

**Modelo bayesiano** (5000 simulaciones, `set.seed(500)`) ✅

$$\hat y=75.9718+0.2840x_1+0.9127x_2-3.3746x_3$$

**Precio promedio y predicción** (`set.seed(600)`) ✅

| Combinación | Área | Distancia | Antigüedad | Precio promedio | Precio de un departamento |
|---|---|---|---|---|---|
| A | 200 | 8 | 0 | 140.10 | 139.90 |
| B | 150 | 8 | 0 | 125.94 | 125.25 |
| C | 200 | 10 | 1 | 138.46 | 137.87 |
| D | 150 | 10 | 1 | 124.33 | 123.77 |

La columna del promedio sale de la posterior y la última, de la predictiva posterior.

> [!note] Validación con $k=2$, calculada en la revisión: la probabilidad a priori es $2\Phi(-2)=0.0455$. Las mayores probabilidades posteriores son las observaciones 17 (0.145), 2 (0.144) y 16 (0.097).

**Desarrollo completo**

:::paso n Ejemplo 21, pregunta 1. Mínimos cuadrados
? el modelo sin priori.
```r
AlfaroSolano <- read.table("AlfaroSolano.txt", header = TRUE)   # cambia: se leen los datos (su código los supone ya cargados)
modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
modelo
#> Call:
#> lm(formula = Precio ~ Area + Distancia + Antiguedad, data = AlfaroSolano,
#>     x = TRUE, y = TRUE)
#> Coefficients:
#> (Intercept)         Area    Distancia   Antiguedad
#>     75.7293       0.2847       0.9182      -3.3766
```
```python
import numpy as np
import pandas as pd
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))
#> [75.7293  0.2847  0.9182 -3.3766]
```
+ Queda
$$\begin{gathered}\hat y=75.7293+0.2847x_1\\+0.9182x_2-3.3766x_3\end{gathered}$$
:::

:::paso f Ejemplo 21. Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Ejemplo 21. Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Ejemplo 21. A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Ejemplo 21. Distribución posterior conjunta
? f(β, σ² | y) y sus dos piezas. No está desarrollada en las diapositivas: se deduce.
+ Priori por verosimilitud; las potencias de $\sigma^2$ se juntan: $(\sigma^2)^{-1}(\sigma^2)^{-n/2}=(\sigma^2)^{-(n/2+1)}$
$$\begin{gathered}\po{f(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}}\\\po{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
+ Sumamos y restamos $X\hat{\boldsymbol\beta}$
$$\y-X\boldsymbol\beta=(\y-X\hat{\boldsymbol\beta})-X(\boldsymbol\beta-\hat{\boldsymbol\beta})$$
+ Al elevar al cuadrado, el término cruzado se tacha porque $X^T(\y-X\hat{\boldsymbol\beta})=X^T\y-X^TX\hat{\boldsymbol\beta}=0$; el primer cuadrado es $(n-k-1)s^2$ por la definición de $s^2$
$$\begin{gathered}(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)\\=(n-k-1)s^2+(\boldsymbol\beta-\hat{\boldsymbol\beta})^TX^TX(\boldsymbol\beta-\hat{\boldsymbol\beta})\end{gathered}$$
+ **Condicional:** con $\sigma^2$ fijo solo importa lo que tiene β; es el núcleo de una normal multivariada
$$\begin{gathered}\po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}\\ V_\beta=(X^TX)^{-1}\end{gathered}$$
+ **Marginal:** integramos β. La integral del núcleo normal vale $(2\pi)^{(k+1)/2}(\sigma^2)^{(k+1)/2}|V_\beta|^{1/2}$
$$\begin{gathered}\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}(\sigma^2)^{(k+1)/2}}\\\po{\times\exp\left\{-\frac{(n-k-1)s^2}{2\sigma^2}\right\}}\end{gathered}$$
+ Juntamos los exponentes
$$-\left(\frac n2+1\right)+\frac{k+1}{2}=-\left(\frac{n-k-1}{2}+1\right)$$
+ Queda el núcleo de una ji-cuadrado inversa escalada con $\nu=n-k-1$ y escala $s^2$
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}$$
+ Con los datos: $n=21$, $k=3$, así que $n-k-1=17$ y $s^2=230.1381$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(75.73,\;0.2847,\;0.9182,\;-3.377)$.
:::

:::paso p Ejemplo 21, pregunta 2. Posterior
? 5000 valores de (β, σ²).
```r
RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
head(theta$beta, 3)   # cambia: solo 3 filas
head(theta$sigma, 3)   # cambia: solo 3 valores
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)
#>      X(Intercept)     XArea XDistancia XAntiguedad
#> [1,]     86.27431 0.2533167  2.1974678   -5.149997
#> [2,]     88.09458 0.2894669 -1.0108714   -3.957766
#> [3,]     97.79612 0.2770048 -0.7966778   -4.430134
#> [1] 13.35135 11.60519 13.51902
```
```python
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(500)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 5000)
print(beta[:3])                       # tres simulaciones
print(sigma[:3])
import matplotlib.pyplot as plt
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, [*beta[:, 1:].T, sigma**2], ['Area', 'Distancia', 'Antiguedad', 'Varianza']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()
#> [[53.69736328  0.3368986   0.57730079 -1.19578629]
#>  [79.88585014  0.26716755  1.60576938 -4.03399503]
#>  [75.10983384  0.27192695  2.01719008 -3.96364123]]
#> [13.76247261 16.29100345 11.39190251]
```
+ Cada fila de `theta$beta` es un vector β completo, y va con su `theta$sigma`.
:::

:::paso n Ejemplo 21, pregunta 3. Modelo bayesiano
? un número por coeficiente.
```r
apply(theta$beta, 2, median)
#> X(Intercept)        XArea   XDistancia  XAntiguedad
#>   75.9717525    0.2839617    0.9126838   -3.3746104
```
```python
print(np.median(beta, axis=0).round(7))
#> [75.9967209  0.2842545  0.903829  -3.3878979]
```
+ Queda
$$\begin{gathered}\hat y=75.9718+0.2840x_1\\+0.9127x_2-3.3746x_3\end{gathered}$$
+ Cada metro cuadrado más suma unos 284 dólares; cada año de antigüedad resta unos 3 375.
:::

:::paso p Ejemplo 21, pregunta 4. Posterior de la media
? el precio promedio por combinación.
```r
xA <- c(1, 200, 8, 0)
xB <- c(1, 150, 8, 0)
xC <- c(1, 200, 10, 1)
xD <- c(1, 150, 10, 1)
X <- rbind(xA, xB, xC, xD)
media.precio <- blinregexpected(X, theta)
apply(media.precio, 2, median)
#> [1] 140.1029 125.9378 138.4646 124.3300
```
```python
casos = np.array([[1, 200, 8, 0], [1, 150, 8, 0], [1, 200, 10, 1], [1, 150, 10, 1]])
media = beta @ casos.T
print(np.median(media, axis=0).round(4))
#> [140.0717 125.9694 138.5849 124.4037]
```
+ Queda (miles de dólares)
$$\begin{gathered}A=140.10,\;\;B=125.94\\C=138.46,\;\;D=124.33\end{gathered}$$
:::

:::paso r Ejemplo 21, preguntas 5 y 6. Predictiva posterior
? el precio de un departamento concreto.
```r
set.seed(600)
pred.precio <- blinregpred(X, theta)
head(pred.precio, 3)   # cambia: solo 3 filas
apply(pred.precio, 2, median)
#>          [,1]     [,2]     [,3]     [,4]
#> [1,] 139.5620 146.9822 140.7152 156.3659
#> [2,] 140.2020 117.0133 122.2157 114.7217
#> [3,] 155.5457 126.0234 114.8433 144.0657
#> [1] 139.9031 125.2517 137.8712 123.7724
```
```python
pred = beta @ casos.T + sigma[:, None]*rng.standard_normal((5000, 4))   # se suma el error de cada departamento
print(np.median(pred, axis=0).round(4))
#> [139.8514 125.5633 138.6016 124.3138]
```
+ Queda (miles de dólares)
$$\begin{gathered}A=139.90,\;\;B=125.25\\C=137.87,\;\;D=123.77\end{gathered}$$
+ ![Simulaciones del precio promedio y del precio de un departamento de la combinación A](diagramas/media-prediccion.svg)
:::

:::paso r Ejemplo 21, pregunta 7 (a). Validar con la predictiva
? ¿cada precio observado cae donde el modelo lo esperaba?
```r
set.seed(700)
pred.precio.X <- blinregpred(modelo$x, theta)
cuantil.pred.precio.X <- apply(pred.precio.X, 2, quantile, c(0.05, 0.95))
obsv <- 1:length(AlfaroSolano$Precio)
matplot(rbind(obsv, obsv), cuantil.pred.precio.X, type = "l", lty = 1, col = 1,
        xlab = "Observaciones", ylab = "Precio")
points(obsv, AlfaroSolano$Precio, pch = 19, col = "blue")
# cambia: se añade esta línea para ver quién sale del intervalo
which(AlfaroSolano$Precio < cuantil.pred.precio.X[1,] | AlfaroSolano$Precio > cuantil.pred.precio.X[2,])
#> integer(0)
```
```python
pred_X = beta @ X.T + sigma[:, None]*rng.standard_normal((5000, len(y)))
abajo, arriba = np.quantile(pred_X, [0.05, 0.95], axis=0)
print(np.flatnonzero((y < abajo) | (y > arriba)) + 1)   # quién sale de su intervalo: nadie
import matplotlib.pyplot as plt
obsv = np.arange(1, len(y) + 1)
plt.vlines(obsv, abajo, arriba); plt.plot(obsv, y, 'bo')
plt.xlabel('Observaciones'); plt.ylabel('Precio'); plt.show()
#> []
```
+ ![Intervalos predictivos del 5 al 95 % y precio observado de los 21 departamentos](diagramas/intervalos-ej21.svg)
+ Queda: ningún precio observado sale de su intervalo (R devuelve un vector vacío).
:::

:::paso n Paso (Ej. 21, 7b). De dónde sale pᵢ
? la probabilidad posterior de que el error sea grande. La deducción de las z no está en las diapositivas: se deduce.
+ El error de la observación i es $\varepsilon_i=y_i-\mathbf x_i\boldsymbol\beta$. Ya observado $y_i$, lo único aleatorio es $\boldsymbol\beta$, que dado $\sigma^2$ es normal; por eso la varianza es la de $\mathbf x_i\boldsymbol\beta$
$$\begin{gathered}\varepsilon_i\mid\sigma^2,\y\sim N\big(\hat\varepsilon_i,\;\sigma^2h_{ii}\big)\\\hat\varepsilon_i=y_i-\mathbf x_i\hat{\boldsymbol\beta},\quad h_{ii}=\mathbf x_iV_\beta\mathbf x_i^T\end{gathered}$$
+ Es outlier si cae a más de $k\sigma$ de cero: son dos colas
$$\begin{gathered}\Pr(|\varepsilon_i|>k\sigma\mid\sigma^2,\y)\\=\Pr(\varepsilon_i>k\sigma\mid\sigma^2,\y)+\Pr(\varepsilon_i<-k\sigma\mid\sigma^2,\y)\end{gathered}$$
+ Estandarizamos restando $\hat\varepsilon_i$ y dividiendo entre $\sigma\sqrt{h_{ii}}$; la $\sigma$ se simplifica: $\frac{k\sigma-\hat\varepsilon_i}{\sigma\sqrt{h_{ii}}}=\frac{k-\hat\varepsilon_i/\sigma}{\sqrt{h_{ii}}}$
$$\Pr(|\varepsilon_i|>k\sigma\mid\sigma^2,\y)=1-\Phi(z_1)+\Phi(z_2)$$
+ Donde
$$z_1=\frac{k-\hat\varepsilon_i/\sigma}{\sqrt{h_{ii}}},\qquad z_2=\frac{-k-\hat\varepsilon_i/\sigma}{\sqrt{h_{ii}}}$$
+ Falta promediar sobre $\sigma^2$, y eso se hace con los valores simulados
$$p_i=\int\big(1-\Phi(z_1)+\Phi(z_2)\big)f(\sigma^2\mid\y)\,d\sigma^2$$
+ **Ojo:** la diapositiva escribe $\sqrt{1-h_{ii}}$ en el denominador. La deducción da $\sqrt{h_{ii}}$, y así lo calcula `bayesresiduals`, la función que usa en su código. Conviene consultarlo con el profesor.
:::

:::paso r Ejemplo 21, pregunta 7 (b). Residuales bayesianos
? la probabilidad posterior de outlier, con k = 2.
```r
prob.outlier <- bayesresiduals(modelo, theta, k = 2)
round(prob.outlier, 4)
2*pnorm(-2)
plot(AlfaroSolano$Area, prob.outlier)
text(AlfaroSolano$Area, prob.outlier, labels = 1:21, pos = 1)
plot(AlfaroSolano$Distancia, prob.outlier)
text(AlfaroSolano$Distancia, prob.outlier, labels = 1:21, pos = 1)
plot(AlfaroSolano$Antiguedad, prob.outlier)
text(AlfaroSolano$Antiguedad, prob.outlier, labels = 1:21, pos = 1)
#>      1      2      3      4      5      6      7      8      9     10     11
#> 0.0154 0.1440 0.0654 0.0196 0.0000 0.0000 0.0002 0.0130 0.0000 0.0000 0.0000
#>     12     13     14     15     16     17     18     19     20     21
#> 0.0000 0.0058 0.0373 0.0014 0.0972 0.1447 0.0002 0.0000 0.0093 0.0749
#> [1] 0.04550026
```
```python
from scipy import stats
# lo que hace bayesresiduals: probabilidad de que el error pase de k desviaciones
def outlier(k):
    e = (y - X @ b)[:, None]/sigma
    h = np.sqrt((X @ V * X).sum(axis=1))[:, None]
    return (stats.norm.sf((k - e)/h) + stats.norm.cdf((-k - e)/h)).mean(axis=1)
np.set_printoptions(suppress=True)   # sin notación científica
print(outlier(2).round(4))
print((2*stats.norm.cdf(-2)).round(8))
import matplotlib.pyplot as plt
for nombre in ['Area', 'Distancia', 'Antiguedad']:
    plt.scatter(d[nombre], outlier(2)); plt.xlabel(nombre)
    for i, q in enumerate(outlier(2)): plt.annotate(i + 1, (d[nombre][i], q))
    plt.show()
#> [0.0152 0.141  0.0641 0.019  0.     0.     0.0002 0.0128 0.     0.
#>  0.     0.     0.0056 0.0363 0.0013 0.0948 0.1429 0.0002 0.     0.0091
#>  0.074 ]
#> 0.04550026
```
+ Queda: las mayores son las observaciones 17 (0.145), 2 (0.144) y 16 (0.097), contra 0.0455 a priori. Son candidatas a mirar, no outliers seguros.
:::

### 5. Práctica 5, ejercicio 1: peso de un recién nacido

![foto 5](fotos-revisados/04-260615-WA0059.jpg)

**Variables:** $y$ = peso al nacer (gramos); $x_1$ = tiempo de gestación (semanas); $x_2$ = género (0 masculino, 1 femenino).

**a. Mínimos cuadrados:** $\hat y=-1610.3+120.9x_1-163.0x_2$ ✅

**b. Modelo bayesiano** (5000 simulaciones, `set.seed(5971)`): ✅

$$\hat y=-1603.1038+120.6177x_1-165.4259x_2$$

**c. Peso promedio:** niño de 36 semanas, 2743.448 g; niña de 40 semanas, 3063.292 g. ✅

**d. Predicción de un bebé** (`set.seed(4987)`): niño de 35 semanas, 2615.231 g; niña de 39 semanas, 2942.815 g. ✅

**e.** Con $k=1.5$, la mayor probabilidad de ser outlier es la de la observación 4 ($x_1=35$, $x_2=0$, $y=2925$): $p_4=0.638$. ✅

> [!note] En una de las fotos el coeficiente de $x_2$ aparece como $-165.4251$. El valor correcto es $-165.4259$.

### 6. Práctica 5, ejercicio 2: consumo de cerveza

> [!note] No hay foto de este ejercicio; se resolvió en la revisión. La respuesta de b coincide con la que trae la práctica.

**Variables:** $y$ = consumo (litros por persona por semana); $x_1$ = precio (soles por litro); $x_2$ = ingreso mensual (soles); $x_3$ = temperatura (°F).

**a.** 8000 simulaciones, `set.seed(9302)`:

$$\hat y=0.6409370-0.3426141x_1+0.0000181x_2+0.0021453x_3$$

**b.** Precio 1.35, ingreso 3500 y temperatura 60, con `set.seed(6471)`: $\tilde y=0.3685159$ litros ✅

### 7. Práctica 5, ejercicio 3: resistencia de un cable (salió en examen)

![foto 7](fotos-revisados/05-261211-WA0016.jpg)

**Variables:** $y$ = resistencia del cable; $x_1$ = fuerza (g); $x_2$ = potencia (mW); $x_3$ = temperatura (°C); $x_4$ = tiempo (años). Datos `ResistenciaCable`.

**a.** 8000 simulaciones, `set.seed(7543)`:

$$\hat y=-37.4929370+0.2107123x_1+0.4973679x_2+0.1293623x_3+0.2559043x_4$$

**b.** $x=(32,\,70,\,200,\,18)$, con `set.seed(8291)`: $\tilde y=34.67779$

> [!note] ❌ La solución de la foto está mal: el profesor le puso 0.0 en la parte a ($-37.2775931+0.2067827x_1+\dots$) y la parte b quedó en blanco. Los valores de arriba se calcularon en R con los datos del curso.

### 8. Examen: resistencia de un adhesivo

![foto 8](fotos-revisados/06-261211-WA0009.jpg)

> **Enunciado** (según la transcripción de la foto)
>
> Una empresa dedicada a la fabricación de adhesivos industriales desea optimizar la resistencia al corte de un nuevo tipo de pegamento utilizado para ensamblaje de componentes plásticos. Dado que la resistencia mecánica del pegamento depende de varios factores durante su formulación y proceso de curado, el equipo de ingeniería decidió realizar un experimento controlado para evaluar cómo influyen ciertas variables de proceso en la calidad final del producto. En particular, se sospecha que la fuerza aplicada durante la unión ($X_1$) en gramos-fuerza, la potencia del equipo de curado ($X_2$) en miliwatts, la temperatura del proceso ($X_3$) en grados Celsius y el tiempo de envejecimiento del pegamento antes de la prueba ($X_4$) en años, pueden modificar significativamente la resistencia al corte ($Y$) medida en gramos-fuerza. Los datos se encuentran en **ResistenciaBayes**. Para las siguientes preguntas usar donde sea necesario `set.seed(4796)`.
>
> **a.** Presentar el modelo de regresión lineal estimado, con seis decimales, usando una muestra de tamaño 7000 a partir de la distribución posterior conjunta de $(\boldsymbol\beta,\sigma^2)$ considerando una distribución a priori no informativa.
>
> **b.** Estimar la resistencia al corte cuando la fuerza aplicada durante la unión es 32 gramos-fuerza, la potencia del equipo de curado es 70 miliwatts, la temperatura del proceso es 200 grados y el tiempo de envejecimiento es de 18 años.

**Variables:** $y$ = resistencia al corte (gramos-fuerza); $x_1$ = fuerza de unión (gf); $x_2$ = potencia de curado (mW); $x_3$ = temperatura (°C); $x_4$ = envejecimiento (años).

**a.** 7000 simulaciones, `set.seed(4796)`: ✅

$$\hat y=-37.5919280+0.2077662x_1+0.4972081x_2+0.1312372x_3+0.2597371x_4$$

**b.** $x=(32,\,70,\,200,\,18)$: $\tilde y=34.76214$ ✅

> [!note] El examen nombra los datos `ResistenciaBayes`, que no están en la carpeta del curso. Con `ResistenciaCable` salen exactamente las dos respuestas de la foto. La deducción de la posterior y de la predictiva es la de la práctica 5, ejercicio 3.

> [!note] Para obtener 34.76214 hay que volver a poner `set.seed(4796)` antes de `blinregpred` (el enunciado dice “usar donde sea necesario”). Sin reiniciar la semilla sale 34.64283.

```r
ResistenciaCable <- read.table("ResistenciaCable.txt", header = TRUE)   # cambia: se leen los datos
modelo <- lm(Resistencia ~ Fuerza + Potencia + Temperatura + Tiempo, x = TRUE, y = TRUE, data = ResistenciaCable)
RNGkind(sample.kind = "Rejection")
set.seed(4796)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 7000)
apply(theta$beta, 2, median)
X <- rbind(c(1, 32, 70, 200, 18))
set.seed(4796)
apply(blinregpred(X, theta), 2, median)
#> X(Intercept)      XFuerza    XPotencia XTemperatura      XTiempo
#>  -37.5919280    0.2077662    0.4972081    0.1312372    0.2597371
#> [1] 34.76214
```
```python
import numpy as np
import pandas as pd
d = pd.read_csv('ResistenciaCable.txt', sep=r'\s+')
y = d['Resistencia'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Fuerza', 'Potencia', 'Temperatura', 'Tiempo']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(4796)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 7000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 7000)
print(np.median(beta, axis=0).round(7))
caso = np.array([1, 32, 70, 200, 18])
print(np.median(beta @ caso + sigma*rng.standard_normal(7000)).round(5))
#> [-37.0039468   0.2065121   0.4973425   0.1286463   0.2580221]
#> 34.80351
```

### 9. Pregunta de la misma hoja: muestra uniforme

> [!note] No es de regresión; aparece en la foto anterior. Se revisó el desarrollo y es correcto. ✅

> **Enunciado** (según la transcripción de la foto)
>
> Se tiene una muestra aleatoria $y_1,y_2,\dots,y_n$ desde la distribución $U\left(\theta-\tfrac12,\;\theta+\tfrac12\right)$. Hallar la distribución posterior y sus parámetros considerando una distribución a priori no informativa $f(\theta)\propto1$.

**Dist. fundamental:** $y\mid\theta\sim U\left(\theta-\tfrac12,\;\theta+\tfrac12\right)$, así que $f(y\mid\theta)=1$ en ese intervalo.

**F.V.:** $L(\theta\mid\underline{y})=\prod_{i=1}^n I\left(\theta-\tfrac12<y_i<\theta+\tfrac12\right)$. Todas las indicadoras valen 1 solo si $\theta<y_{(1)}+\tfrac12$ y $\theta>y_{(n)}-\tfrac12$.

**Dist. a priori:** $f(\theta)\propto 1$

**Dist. posterior:** priori por verosimilitud es $1\times1$ dentro de ese intervalo y 0 fuera; una densidad constante en un intervalo es una uniforme:

$$\theta\mid\underline{y}\sim U\left(y_{(n)}-\tfrac12,\;y_{(1)}+\tfrac12\right)$$

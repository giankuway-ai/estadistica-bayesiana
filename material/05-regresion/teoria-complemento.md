# Teoría complementaria

## La secuencia para resolver

### 0. Cómo se conecta todo el capítulo

![Mapa del capítulo: del modelo y la priori sale la posterior; simulándola se estiman coeficientes, medias y predicciones, y se valida el modelo](diagramas/mapa.svg)

**La idea que une el capítulo:** se simula **una sola vez** la posterior de $(\boldsymbol\beta,\sigma^2)$ y de esos valores salen todas las respuestas. Cambia solo **qué se calcula con cada simulación**.

| Te piden | Qué se calcula | Función |
|---|---|---|
| el modelo estimado | mediana de cada columna de β | `apply(theta$beta, 2, median)` |
| el valor **promedio** para unas x | $\mathbf x\boldsymbol\beta$ | `blinregexpected` |
| el valor de **una** observación nueva | $\mathbf x\boldsymbol\beta+\varepsilon$ | `blinregpred` |
| validar el modelo | $\tilde y$ en los datos, o $\Pr(\lvert\varepsilon_i\rvert>k\sigma)$ | `blinregpred`, `bayesresiduals` |

*Resumen para estudiar; en el examen no se puede dar por sabido.*

### 0. De dónde viene: la normal del capítulo 3

[[f Fundamental]] → [[v F.V.]] × [[a A priori]] → [[p Posterior]] → [[r Predictiva]]

En la normal con media y varianza desconocidas, todas las observaciones tenían la **misma** media μ. En regresión cada una tiene la suya, $\mathbf x_i\boldsymbol\beta$. Lo demás se repite:

| | Normal ($\mu,\sigma^2$) | Regresión ($\boldsymbol\beta,\sigma^2$) |
|---|---|---|
| media de $y_i$ | $\mu$ | $\mathbf x_i\boldsymbol\beta$ |
| condicional | $\mu\mid\sigma^2,\underline y\sim N(\bar y,\;\sigma^2/n)$ | $\boldsymbol\beta\mid\sigma^2,\underline y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)$ |
| marginal | $\sigma^2\mid\underline y\sim\chi^2\text{-inv}(n-1,\;s^2)$ | $\sigma^2\mid\underline y\sim\chi^2\text{-inv}(n-k-1,\;s^2)$ |

Si el modelo no tiene predictoras ($k=0$), $X$ es una columna de unos, $\hat\beta=\bar y$ y $V_\beta=1/n$: es exactamente la normal.

## El modelo de regresión explicado

### 0. Las piezas del modelo

[[f Fundamental]] $\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$

- $\mathbf x_i=(1,x_{i1},\dots,x_{ik})$ es la fila i de la matriz $X$; el 1 es del intercepto $\beta_0$.
- $\boldsymbol\beta=(\beta_0,\dots,\beta_k)^T$: cuánto cambia la media de $y$ cuando $x_j$ sube una unidad y las demás no se mueven.
- $\sigma^2$: cuánto se dispersan las observaciones alrededor de la recta.

[[a A priori]] $\ap{f(\boldsymbol\beta,\sigma^2)\propto 1/\sigma^2}$: no informativa. Por eso los resultados se parecen mucho a mínimos cuadrados.


### 0. La posterior, paso a paso (con el Ejemplo 21)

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

:::paso p Distribución posterior conjunta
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

### 0. Cómo se simula

La posterior conjunta se parte en dos: $f(\boldsymbol\beta,\sigma^2\mid\underline y)=f(\boldsymbol\beta\mid\sigma^2,\underline y)\,f(\sigma^2\mid\underline y)$. Por eso cada simulación tiene dos pasos, y eso es lo que hace `blinreg(y, X, m)`:

1. se genera $\sigma^2$ de la ji-cuadrado inversa escalada;
2. con **ese** $\sigma^2$, se genera $\boldsymbol\beta$ de la normal.

Se repite m veces. `theta$beta` tiene m filas y $k+1$ columnas; `theta$sigma` tiene las m **desviaciones estándar** (para la varianza se eleva al cuadrado, como en su histograma `theta$sigma^2`).

La semilla fija los números aleatorios: para repetir un resultado hacen falta la misma semilla, la misma cantidad de simulaciones y el mismo orden de instrucciones.

### 0. Promedio frente a una observación

Es la confusión más cara del capítulo.

| | Precio **promedio** de los departamentos así | Precio de **un** departamento así |
|---|---|---|
| Qué es | $\mathbf x\boldsymbol\beta$ | $\mathbf x\boldsymbol\beta+\varepsilon$ |
| Varianza dado $\sigma^2$ | $\sigma^2\,\mathbf xV_\beta\mathbf x^T$ | $\sigma^2(1+\mathbf xV_\beta\mathbf x^T)$ |
| Con muchísimos datos | tiende a un solo valor | sigue variando con $\sigma^2$ |
| Función | `blinregexpected` | `blinregpred` |

El «1 +» es el error de la observación nueva. La estimación puntual de ambos es parecida; lo que cambia mucho es la dispersión, como muestra el diagrama del Ejemplo 21 más abajo.

No están en las diapositivas estas dos varianzas: se deducen porque $\boldsymbol\beta\mid\sigma^2,\underline y$ es normal y $\varepsilon$ es independiente.

:::paso r De la condicional a las dos varianzas
? la distribución de cada una dado $\sigma^2$. No está en las diapositivas: se deduce.
+ El promedio es una combinación lineal de la normal $\boldsymbol\beta\mid\sigma^2,\y$
$$\po{\mathbf x\boldsymbol\beta\mid\sigma^2,\y\sim N(\mathbf x\hat{\boldsymbol\beta},\;\sigma^2\,\mathbf xV_\beta\mathbf x^T)}$$
+ A la observación nueva se le suma $\tilde\varepsilon\sim N(0,\sigma^2)$, independiente: las medias y las varianzas se suman
$$\pr{\tilde y\mid\sigma^2,\y\sim N\big(\tilde{\mathbf x}\hat{\boldsymbol\beta},\;\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)}$$
:::

:::paso r La predictiva exacta (con el Ejemplo 21)
? la predictiva exacta, para comprobar la simulación. No está en las diapositivas: se deduce.
+ Llamamos $\nu=n-k-1$, $c=1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T$ y $u=\tilde y-\tilde{\mathbf x}\hat{\boldsymbol\beta}$. Normal por marginal de $\sigma^2$, sin las constantes
$$\begin{gathered}\pr{f(\tilde y\mid\y)\propto\int_0^\infty(\sigma^2)^{-1/2}e^{-u^2/(2c\sigma^2)}}\\\pr{\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu s^2/(2\sigma^2)}\,d\sigma^2}\end{gathered}$$
+ Juntamos las potencias, $-\frac12-\left(\frac\nu2+1\right)=-\left(\frac{\nu+1}2+1\right)$, y los exponentes
$$\begin{gathered}\pr{f(\tilde y\mid\y)\propto\int_0^\infty(\sigma^2)^{-\left(\frac{\nu+1}2+1\right)}e^{-A/\sigma^2}\,d\sigma^2}\\A=\frac12\left(\nu s^2+\frac{u^2}{c}\right)\end{gathered}$$
+ Adentro está el núcleo de una $\mathcal{GI}\left(\frac{\nu+1}2,A\right)$. Como esa densidad integra 1, su núcleo integra $\Gamma\left(\frac{\nu+1}2\right)A^{-(\nu+1)/2}$; la Γ se tacha porque no tiene $\tilde y$
$$\pr{f(\tilde y\mid\y)\propto\left(\nu s^2+\frac{u^2}{c}\right)^{-(\nu+1)/2}}$$
+ Sacamos $\nu s^2$ como factor, que también es constante
$$\pr{f(\tilde y\mid\y)\propto\left[1+\frac1\nu\,\frac{(\tilde y-\tilde{\mathbf x}\hat{\boldsymbol\beta})^2}{s^2c}\right]^{-(\nu+1)/2}}$$
+ Es el núcleo de una t de Student (el último parámetro es la escala al cuadrado)
$$\pr{\tilde y\mid\y\sim\mathcal T_{n-k-1}\big(\tilde{\mathbf x}\hat{\boldsymbol\beta},\;s^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)}$$
+ Con los datos, para la combinación A: $\mathcal T_{17}(140.01,\;19.19^2)$. La mediana exacta es el centro, 140.01; la simulación de la pregunta 6 da 139.90.
:::

### 0. Validar el modelo

Dos preguntas distintas sobre la misma observación:

- **Predictiva:** se simulan muchos $\tilde y_i$ con las x de la observación y se mira si el $y_i$ real cae entre los percentiles 5 y 95.
- **Residuales bayesianos:** la probabilidad de que su error sea mayor que $k$ desviaciones estándar. Antes de ver los datos es $2\Phi(-k)$ (0.134 con $k=1.5$; 0.0455 con $k=2$); después, $p_i$. Se sospecha cuando $p_i$ es claramente mayor que ese valor.

$h_{ii}$ (leverage) mide qué tan lejos están las x de esa observación del resto: es el elemento i de la diagonal de $H=X(X^TX)^{-1}X^T$.


## El Ejemplo 21 de punta a punta


### 0. El problema

Una inmobiliaria quiere un modelo para $y$ = precio de un departamento (miles de dólares) en función de $x_1$ = área (m²), $x_2$ = distancia al centro comercial (cientos de metros) y $x_3$ = antigüedad (años), con 21 datos. Quiere estimar el precio de cuatro combinaciones:

| Combinación | Área | Distancia | Antigüedad |
|---|---|---|---|
| A | 200 | 8 | 0 |
| B | 150 | 8 | 0 |
| C | 200 | 10 | 1 |
| D | 150 | 10 | 1 |

Se pide:

1. Hallar el modelo de regresión lineal múltiple usando el método de mínimos cuadrados ordinarios.
2. Realizar el proceso de simulación de los coeficientes de regresión del modelo, considerando una distribución a priori no informativa. Usar 5000 números pseudoaleatorios y `set.seed(500)`.
3. Estimar los coeficientes de regresión del modelo usando los valores simulados obtenidos en la pregunta anterior.
4. Estimar el precio promedio de los departamentos en las combinaciones A, B, C y D usando los valores simulados obtenidos en la pregunta 2.
5. Realizar el proceso de simulación del precio de los departamentos en las combinaciones A, B, C y D a partir de la distribución predictiva posterior usando `set.seed(600)`.
6. Estimar el precio de los departamentos en las combinaciones A, B, C y D usando los valores simulados obtenidos en la pregunta anterior.
7. Validar el modelo de regresión estimado usando la distribución predictiva posterior y los residuales Bayesianos. Usar `set.seed(700)`.


### 0. 1. Mínimos cuadrados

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


### 0. 2. Simular los coeficientes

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


### 0. 3. Estimar los coeficientes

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


### 0. 4. Precio promedio de A, B, C y D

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


### 0. 5 y 6. Precio de un departamento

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


### 0. 7. Validar el modelo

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

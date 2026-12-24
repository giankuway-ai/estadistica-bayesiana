# Regresión bayesiana: práctica resuelta

## Práctica Dirigida 5 resuelta

### 1. Pregunta 1a: mínimos cuadrados del peso al nacer

> **Enunciado**
>
> Se realiza un experimento para predecir el peso de un recién nacido (gramos) en función del tiempo de gestación (en semanas) y el género (0 = masculino y 1 = femenino). El conjunto de datos **PesoBebe** se encuentra en el aula virtual del curso. Se asume que el modelo de regresión es:
>
> $$y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$$
>
> donde $y$ = Peso, $x_1$ = Tiempo y $x_2$ = Género. Se asume que los $\varepsilon_i$ son independientes, tienen distribución normal con media cero y variancia $\sigma^2$.
>
> **a.** Estimar el modelo usando los mínimos cuadrados ordinarios.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
```r
 # código del profesor (Ejemplo 21, pregunta 1)
 # Pregunta 1: Distribucion posterior

modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
modelo
```
```python
import numpy as np
import pandas as pd
# Ejemplo 21: mínimos cuadrados
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))
#> [75.7293  0.2847  0.9182 -3.3766]
```
:::

> **💡 Pistas**
>
> - Es el `lm` de su código, con `x = TRUE, y = TRUE` porque `blinreg` usará `modelo$x` y `modelo$y`.
> - Género ya viene como 0 y 1: entra como una variable más.

**Solución**

**Variable:** $y$: peso al nacer (g), $y\in\mathbb R$ en el modelo normal; $x_1$: semanas de gestación; $x_2$: género (0 niño, 1 niña). Muestra $\y=(y_1,\dots,y_{24})$. El enunciado llama **PesoBebe** a los datos, pero el archivo se llama `PasoBebe.txt`.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$$

:::paso n Paso (a). Qué minimiza
? los β que dejan la menor suma de errores al cuadrado.
+ El criterio
$$S(\boldsymbol\beta)=(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)$$
+ Derivamos respecto de β e igualamos a cero
$$-2X^T(\y-X\boldsymbol\beta)=0\;\Rightarrow\;X^TX\boldsymbol\beta=X^T\y$$
+ Es un mínimo porque la segunda derivada, $2X^TX$, es definida positiva. Despejamos
$$\hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y$$
:::

:::paso n Paso (a). En R
? el modelo estimado.
```r
PasoBebe <- read.table("PasoBebe.txt", header = TRUE)   # cambia: se leen los datos
modelo <- lm(Peso ~ Tiempo + Genero, x = TRUE, y = TRUE, data = PasoBebe)   # cambia: el archivo y las variables
modelo
#> Call:
#> lm(formula = Peso ~ Tiempo + Genero, data = PasoBebe, x = TRUE,
#>     y = TRUE)
#> Coefficients:
#> (Intercept)       Tiempo       Genero
#>     -1610.3        120.9       -163.0
```
```python
import numpy as np
import pandas as pd
d = pd.read_csv('PasoBebe.txt', sep=r'\s+')
y = d['Peso'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Tiempo', 'Genero']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))
#> [-1610.2825   120.8943  -163.0393]
```
+ Queda
$$\boxed{\hat y=-1610.3+120.9\,x_1-163.0\,x_2}$$
+ Cada semana más suma cerca de 121 g; a igual tiempo, las niñas pesan unos 163 g menos.
:::


### 2. Pregunta 1b: posterior simulada y modelo bayesiano del peso

> **Enunciado**
>
> Se realiza un experimento para predecir el peso de un recién nacido (gramos) en función del tiempo de gestación (en semanas) y el género (0 = masculino y 1 = femenino). El conjunto de datos **PesoBebe** se encuentra en el aula virtual del curso. Se asume que el modelo de regresión es:
>
> $$y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$$
>
> donde $y$ = Peso, $x_1$ = Tiempo y $x_2$ = Género. Se asume que los $\varepsilon_i$ son independientes, tienen distribución normal con media cero y variancia $\sigma^2$.
>
> **b.** Simular una muestra de tamaño 5000 de la distribución posterior conjunta de $(\boldsymbol\beta,\sigma^2)$ considerando una distribución a priori conjunta proporcional a $\sigma^{-2}$ usando `set.seed(5971)`. Presentar el modelo de regresión estimado usando los valores simulados.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Normal multivariada (Gelman), en dimensión d @ \begin{gathered}f(\boldsymbol\beta)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\\\times\exp\left\{-\tfrac12(\boldsymbol\beta-\boldsymbol\mu)^T\Sigma^{-1}(\boldsymbol\beta-\boldsymbol\mu)\right\}\\\boldsymbol\beta\in\mathbb R^d\end{gathered}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\\\sigma^2>0\end{gathered}
= Posterior condicional @ \po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}
= Posterior marginal @ \begin{gathered}\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}\\ s^2=\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{n-k-1}\end{gathered}
```r
 # código del profesor (Ejemplo 21, preguntas 1, 2, 3)
 # Pregunta 1: Distribucion posterior

modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
modelo

 # Pregunta 2: Simulacion del vector de coeficientes de regresion

RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
attributes(theta)
head(theta$beta)
head(theta$sigma)
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)

 # Pregunta 3: Estimacion de los coeficientes de regresion

apply(theta$beta, 2, median)
```
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# Ejemplo 21: mínimos cuadrados
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))

# Pregunta 2. Lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(500)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(4), V, 5000)
print(beta[:6].round(4))
print(sigma[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, [*beta[:, 1:].T, sigma**2], ['Area', 'Distancia', 'Antiguedad', 'Varianza']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()

# Pregunta 3: un número por coeficiente
print(np.median(beta, axis=0).round(4))
#> [75.7293  0.2847  0.9182 -3.3766]
#> [[53.6974  0.3369  0.5773 -1.1958]
#>  [79.8859  0.2672  1.6058 -4.034 ]
#>  [75.1098  0.2719  2.0172 -3.9636]
#>  [96.6307  0.2565  2.2931 -6.6238]
#>  [66.4015  0.2969 -1.3974 -0.8591]
#>  [56.4455  0.3014 -0.2594 -0.1585]]
#> [13.7625 16.291  11.3919 19.2064 19.5817 13.4377]
#> [75.9967  0.2843  0.9038 -3.3879]
```
:::

> **💡 Pistas**
>
> - La posterior se separa en $\sigma^2\mid\underline y$ y $\boldsymbol\beta\mid\sigma^2,\underline y$.
> - `blinreg` simula las dos; `theta$sigma` es la desviación estándar, no la varianza.
> - El modelo estimado sale de la **mediana** de cada columna de `theta$beta`.

**Solución**

**Variable:** $y$: peso al nacer (g), $y\in\mathbb R$ en el modelo normal; $x_1$: semanas de gestación; $x_2$: género (0 niño, 1 niña). Muestra $\y=(y_1,\dots,y_{24})$. El enunciado llama **PesoBebe** a los datos, pero el archivo se llama `PasoBebe.txt`.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$$

:::paso f Paso (b). Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Paso (b). Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Paso (b). A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Paso (b). Distribución posterior conjunta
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
+ Con los datos: $n=24$, $k=2$, así que $n-k-1=21$ y $s^2=31370.04$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(-1610.28,\;120.89,\;-163.04)$.
:::

:::paso p Paso (b). Simular la posterior
? 5000 valores de (β, σ²).
+ Se simula por composición: primero $\sigma^2$ de su marginal y, con ese valor, β de la condicional. Eso hace `blinreg`.
```r
PasoBebe <- read.table("PasoBebe.txt", header = TRUE)   # cambia: se leen los datos
modelo <- lm(Peso ~ Tiempo + Genero, x = TRUE, y = TRUE, data = PasoBebe)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(5971)   # cambia: la semilla
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)   # cambia: el número de simulaciones
head(theta$beta, 3)   # cambia: solo 3 filas
head(theta$sigma, 3)   # cambia: solo 3 valores
#> Call:
#> lm(formula = Peso ~ Tiempo + Genero, data = PasoBebe, x = TRUE,
#>     y = TRUE)
#> Coefficients:
#> (Intercept)       Tiempo       Genero
#>     -1610.3        120.9       -163.0
#>      X(Intercept)  XTiempo    XGenero
#> [1,]    -1951.579 130.3480  -88.51757
#> [2,]    -2176.126 133.6905  -90.74258
#> [3,]    -1215.901 112.0710 -149.75054
#> [1] 183.2494 223.4410 154.6454
```
```python
import numpy as np
import pandas as pd
d = pd.read_csv('PasoBebe.txt', sep=r'\s+')
y = d['Peso'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Tiempo', 'Genero']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(5971)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 5000)
print(beta[:3].round(3))              # tres simulaciones
print(sigma[:3].round(4))
#> [-1610.2825   120.8943  -163.0393]
#> [[ -175.784    83.611   -51.178]
#>  [-1647.514   124.72   -234.861]
#>  [ -872.409   101.815  -124.048]]
#> [239.8921 227.6827 189.4322]
```
:::

:::paso n Paso (b). Modelo estimado
? un número para cada coeficiente.
```r
apply(theta$beta, 2, median)
#> X(Intercept)      XTiempo      XGenero
#>   -1603.1038     120.6177    -165.4259
```
```python
print(np.median(beta, axis=0).round(4))
#> [-1571.992    119.9     -162.9569]
```
+ Queda
$$\boxed{\begin{gathered}\hat y=-1603.1038+120.6177\,x_1\\-165.4259\,x_2\end{gathered}}$$
+ Se parece a mínimos cuadrados porque la priori no informativa no agrega información.
:::


### 3. Pregunta 1c: peso promedio de niños y niñas

> **Enunciado**
>
> Se realiza un experimento para predecir el peso de un recién nacido (gramos) en función del tiempo de gestación (en semanas) y el género (0 = masculino y 1 = femenino). El conjunto de datos **PesoBebe** se encuentra en el aula virtual del curso. Se asume que el modelo de regresión es:
>
> $$y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$$
>
> donde $y$ = Peso, $x_1$ = Tiempo y $x_2$ = Género. Se asume que los $\varepsilon_i$ son independientes, tienen distribución normal con media cero y variancia $\sigma^2$.
>
> **c.** Estimar el peso promedio al nacer de los niños que tuvieron 36 semanas de gestación y el peso promedio al nacer de las niñas que tuvieron 40 semanas de gestación.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Normal multivariada (Gelman), en dimensión d @ \begin{gathered}f(\boldsymbol\beta)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\\\times\exp\left\{-\tfrac12(\boldsymbol\beta-\boldsymbol\mu)^T\Sigma^{-1}(\boldsymbol\beta-\boldsymbol\mu)\right\}\\\boldsymbol\beta\in\mathbb R^d\end{gathered}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\\\sigma^2>0\end{gathered}
= Posterior condicional @ \po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}
= Posterior marginal @ \begin{gathered}\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}\\ s^2=\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{n-k-1}\end{gathered}
```r
 # código del profesor (Ejemplo 21, preguntas 2, 4)
 # Pregunta 2: Simulacion del vector de coeficientes de regresion

RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
attributes(theta)
head(theta$beta)
head(theta$sigma)
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)

 # Pregunta 4: Estimacion del precio promedio de los departamentos a partir de la distribucion posterior

xA <- c(1, 200, 8, 0)
xB <- c(1, 150, 8, 0)
xC <- c(1, 200, 10, 1)
xD <- c(1, 150, 10, 1)
X <- rbind(xA, xB, xC, xD)
media.precio <- blinregexpected(X, theta)
dim(media.precio)
head(media.precio)
par(mfrow = c(2, 2))
hist(media.precio[,1], main = "xA", xlab = "Precio promedio", freq = FALSE)
hist(media.precio[,2], main = "xB", xlab = "Precio promedio", freq = FALSE)
hist(media.precio[,3], main = "xC", xlab = "Precio promedio", freq = FALSE)
hist(media.precio[,4], main = "xD", xlab = "Precio promedio", freq = FALSE)

 # Estimacion puntual

apply(media.precio, 2, median)
```
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# (Ejemplo 21, pregunta 1: el modelo)
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl

# Pregunta 2. Lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(500)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(4), V, 5000)
print(beta[:6].round(4))
print(sigma[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, [*beta[:, 1:].T, sigma**2], ['Area', 'Distancia', 'Antiguedad', 'Varianza']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()

# Pregunta 4: el precio promedio de cada combinación
casos = np.array([[1, 200, 8, 0], [1, 150, 8, 0], [1, 200, 10, 1], [1, 150, 10, 1]])
media = beta @ casos.T
print(media.shape)
print(media[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, media.T, ['xA', 'xB', 'xC', 'xD']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()
print(np.median(media, axis=0).round(4))
#> [[53.6974  0.3369  0.5773 -1.1958]
#>  [79.8859  0.2672  1.6058 -4.034 ]
#>  [75.1098  0.2719  2.0172 -3.9636]
#>  [96.6307  0.2565  2.2931 -6.6238]
#>  [66.4015  0.2969 -1.3974 -0.8591]
#>  [56.4455  0.3014 -0.2594 -0.1585]]
#> [13.7625 16.291  11.3919 19.2064 19.5817 13.4377]
#> (5000, 4)
#> [[125.6955 108.8506 125.6543 108.8094]
#>  [146.1655 132.8071 145.3431 131.9847]
#>  [145.6327 132.0364 145.7035 132.1071]
#>  [166.2752 153.4503 164.2376 151.4126]
#>  [114.6052  99.7594 110.9513  96.1054]
#>  [114.6545  99.5834 113.9771  98.906 ]]
#> [140.0717 125.9694 138.5849 124.4037]
```
:::

> **💡 Pistas**
>
> - Se usan las simulaciones de la parte b (semilla 5971); no hace falta otra semilla.
> - Promedio = $E(y\mid x)=\mathbf x\boldsymbol\beta$: no lleva error. La función es `blinregexpected`.
> - Cada vector empieza con 1 (el intercepto) y sigue el orden del modelo: (1, Tiempo, Género).

**Solución**

**Variable:** $y$: peso al nacer (g), $y\in\mathbb R$ en el modelo normal; $x_1$: semanas de gestación; $x_2$: género (0 niño, 1 niña). Muestra $\y=(y_1,\dots,y_{24})$. El enunciado llama **PesoBebe** a los datos, pero el archivo se llama `PasoBebe.txt`.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$$

:::paso f Paso (c). Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Paso (c). Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Paso (c). A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Paso (c). Distribución posterior conjunta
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
+ Con los datos: $n=24$, $k=2$, así que $n-k-1=21$ y $s^2=31370.04$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(-1610.28,\;120.89,\;-163.04)$.
:::

:::paso p Paso (c). De qué distribución sale
? la posterior de la media, no la de un bebé.
+ El promedio para unas variables $\mathbf x$ es una combinación de los coeficientes
$$\mu_x=E(y\mid\mathbf x)=\mathbf x\boldsymbol\beta$$
+ Como $\boldsymbol\beta\mid\sigma^2,\y$ es normal, una combinación lineal suya también lo es. No está en las diapositivas: se deduce
$$\po{\mu_x\mid\sigma^2,\y\sim N(\mathbf x\hat{\boldsymbol\beta},\;\sigma^2\,\mathbf xV_\beta\mathbf x^T)}$$
+ Para simularlo basta multiplicar $\mathbf x$ por cada vector β simulado.
:::

:::paso n Paso (c). En R
? la mediana de las 5000 medias.
```r
PasoBebe <- read.table("PasoBebe.txt", header = TRUE)   # cambia: se leen los datos
modelo <- lm(Peso ~ Tiempo + Genero, x = TRUE, y = TRUE, data = PasoBebe)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(5971)   # cambia: la semilla
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)   # cambia: el número de simulaciones

xA <- c(1, 36, 0)   # cambia: niño, 36 semanas
xB <- c(1, 40, 1)   # cambia: niña, 40 semanas
X <- rbind(xA, xB)   # cambia: son dos casos
media.peso <- blinregexpected(X, theta)   # cambia: el nombre
apply(media.peso, 2, median)   # cambia: el nombre
#> Call:
#> lm(formula = Peso ~ Tiempo + Genero, data = PasoBebe, x = TRUE,
#>     y = TRUE)
#> Coefficients:
#> (Intercept)       Tiempo       Genero
#>     -1610.3        120.9       -163.0
#> [1] 2743.448 3063.292
```
```python
import numpy as np
import pandas as pd
d = pd.read_csv('PasoBebe.txt', sep=r'\s+')
y = d['Peso'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Tiempo', 'Genero']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(5971)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 5000)
casos = np.array([[1, 36, 0], [1, 40, 1]])   # niño de 36 semanas, niña de 40
media = beta @ casos.T
print(np.median(media, axis=0).round(3))
#> [-1610.2825   120.8943  -163.0393]
#> [2742.543 3062.909]
```
+ Queda
$$\boxed{\begin{gathered}\text{niño 36 sem.: }2743.448\text{ g}\\\text{niña 40 sem.: }3063.292\text{ g}\end{gathered}}$$
:::


### 4. Pregunta 1d: predicción del peso de un bebé

> **Enunciado**
>
> Se realiza un experimento para predecir el peso de un recién nacido (gramos) en función del tiempo de gestación (en semanas) y el género (0 = masculino y 1 = femenino). El conjunto de datos **PesoBebe** se encuentra en el aula virtual del curso. Se asume que el modelo de regresión es:
>
> $$y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$$
>
> donde $y$ = Peso, $x_1$ = Tiempo y $x_2$ = Género. Se asume que los $\varepsilon_i$ son independientes, tienen distribución normal con media cero y variancia $\sigma^2$.
>
> **d.** Estimar el peso al nacer de un niño que tuvo 35 semanas de gestación y el peso de una niña que tuvo 39 semanas de gestación. Usar `set.seed(4987)`.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Normal multivariada (Gelman), en dimensión d @ \begin{gathered}f(\boldsymbol\beta)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\\\times\exp\left\{-\tfrac12(\boldsymbol\beta-\boldsymbol\mu)^T\Sigma^{-1}(\boldsymbol\beta-\boldsymbol\mu)\right\}\\\boldsymbol\beta\in\mathbb R^d\end{gathered}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\\\sigma^2>0\end{gathered}
Para la integral @ GI @ \sigma^2 @ a @ b
= Posterior condicional @ \po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}
= Posterior marginal @ \begin{gathered}\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}\\ s^2=\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{n-k-1}\end{gathered}
= Predictiva posterior @ \begin{gathered}\pr{f(\tilde y\mid\y)=}\\\pr{\iint f(\tilde y\mid\boldsymbol\beta,\sigma^2)\,f(\boldsymbol\beta,\sigma^2\mid\y)\,d\boldsymbol\beta\,d\sigma^2}\end{gathered}
```r
 # código del profesor (Ejemplo 21, preguntas 2, 5, 6)
 # Pregunta 2: Simulacion del vector de coeficientes de regresion

RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
attributes(theta)
head(theta$beta)
head(theta$sigma)
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)

 # Pregunta 5: Simulacion del precio de los departamentos a partir de la distribucion predictiva posterior

set.seed(600)
pred.precio <- blinregpred(X, theta)
dim(pred.precio)
head(pred.precio)
par(mfrow = c(2, 2))
hist(pred.precio[,1], main = "xA",xlab = "Precio", freq = FALSE)
hist(pred.precio[,2], main = "xB",xlab = "Precio", freq = FALSE)
hist(pred.precio[,3], main = "xC",xlab = "Precio", freq = FALSE)
hist(pred.precio[,4], main = "xD",xlab = "Precio", freq = FALSE)

 # Pregunta 6: Estimacion del precio de los departamentos

apply(pred.precio, 2, median)
```
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# (Ejemplo 21, pregunta 1: el modelo)
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl

# Pregunta 2. Lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(500)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(4), V, 5000)
print(beta[:6].round(4))
print(sigma[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, [*beta[:, 1:].T, sigma**2], ['Area', 'Distancia', 'Antiguedad', 'Varianza']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()

# (las cuatro combinaciones de la pregunta 4)
casos = np.array([[1, 200, 8, 0], [1, 150, 8, 0], [1, 200, 10, 1], [1, 150, 10, 1]])

# Preguntas 5 y 6: el precio de un departamento (se suma su error)
pred = beta @ casos.T + sigma[:, None]*rng.standard_normal((5000, 4))
print(pred.shape)
print(pred[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, pred.T, ['xA', 'xB', 'xC', 'xD']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()
print(np.median(pred, axis=0).round(4))
#> [[53.6974  0.3369  0.5773 -1.1958]
#>  [79.8859  0.2672  1.6058 -4.034 ]
#>  [75.1098  0.2719  2.0172 -3.9636]
#>  [96.6307  0.2565  2.2931 -6.6238]
#>  [66.4015  0.2969 -1.3974 -0.8591]
#>  [56.4455  0.3014 -0.2594 -0.1585]]
#> [13.7625 16.291  11.3919 19.2064 19.5817 13.4377]
#> (5000, 4)
#> [[127.843  121.7803 123.3177 104.6759]
#>  [133.2634 148.3069 129.9692 116.6466]
#>  [131.9671 110.4683 145.0287 130.6037]
#>  [164.6679 177.9524 178.3222 132.482 ]
#>  [100.1517  76.5318 116.5582  94.9808]
#>  [105.6694 100.1764 111.2844  68.1128]]
#> [139.8514 125.5633 138.6016 124.3138]
```
:::

> **💡 Pistas**
>
> - Ahora es **un** bebé, no el promedio: hay que sumar su error. La función es `blinregpred`.
> - La semilla 4987 va justo antes de `blinregpred`; la posterior sigue siendo la de la semilla 5971.
> - Si quieres comprobar la simulación, resuelve la integral en $\sigma^2$: aparece la forma $\left[1+\frac1\nu\left(\frac{x-\mu}{\sigma}\right)^2\right]^{-(\nu+1)/2}$, una t de Student con $\nu$ grados de libertad, centro $\mu$ y escala $\sigma^2$.

**Solución**

**Variable:** $y$: peso al nacer (g), $y\in\mathbb R$ en el modelo normal; $x_1$: semanas de gestación; $x_2$: género (0 niño, 1 niña). Muestra $\y=(y_1,\dots,y_{24})$. El enunciado llama **PesoBebe** a los datos, pero el archivo se llama `PasoBebe.txt`.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$$

:::paso f Paso (d). Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Paso (d). Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Paso (d). A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Paso (d). Distribución posterior conjunta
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
+ Con los datos: $n=24$, $k=2$, así que $n-k-1=21$ y $s^2=31370.04$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(-1610.28,\;120.89,\;-163.04)$.
:::

:::paso r Paso (d). Distribución predictiva posterior
? la distribución de una observación nueva ỹ con variables x̃.
+ Partimos de la definición
$$\begin{gathered}\pr{f(\tilde y\mid\y)=}\\\pr{\iint f(\tilde y\mid\boldsymbol\beta,\sigma^2)\,f(\boldsymbol\beta,\sigma^2\mid\y)\,d\boldsymbol\beta\,d\sigma^2}\end{gathered}$$
+ Primero se integra β. Como $\tilde y=\tilde{\mathbf x}\boldsymbol\beta+\tilde\varepsilon$ es suma de dos normales independientes dado $\sigma^2$, sus medias y varianzas se suman
$$\pr{\tilde y\mid\sigma^2,\y\sim N\big(\tilde{\mathbf x}\hat{\boldsymbol\beta},\;\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)}$$
+ Con los datos, para cada caso: $\tilde{\mathbf x}=(1,35,0)$ y $(1,39,1)$
$$\begin{gathered}\pr{f(\tilde y\mid\y)=\int_0^\infty N\big(\tilde y\mid\tilde{\mathbf x}\hat{\boldsymbol\beta},}\\\pr{\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)\,f(\sigma^2\mid\y)\,d\sigma^2}\end{gathered}$$
+ Las diapositivas piden hacerlo por **simulación**: para cada uno de los 5000 valores $(\boldsymbol\beta,\sigma)$ de la posterior, `blinregpred` genera un $\tilde y$.
:::

:::paso r Paso (d). La integral, resuelta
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
+ Con los datos: $\mathcal T_{21}(2621.02,\;196.56^2)$ para el niño y $\mathcal T_{21}(2941.56,\;184.42^2)$ para la niña. La mediana exacta es el centro; lo que da R se aparta unos gramos por ser una simulación.
:::

:::paso r Paso (d). En R
? la mediana de los pesos simulados.
```r
PasoBebe <- read.table("PasoBebe.txt", header = TRUE)   # cambia: se leen los datos
modelo <- lm(Peso ~ Tiempo + Genero, x = TRUE, y = TRUE, data = PasoBebe)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(5971)   # cambia: la semilla
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)   # cambia: el número de simulaciones

X <- rbind(c(1, 35, 0), c(1, 39, 1))   # cambia: los dos bebés
set.seed(4987)   # cambia: la semilla
pred.peso <- blinregpred(X, theta)   # cambia: el nombre
apply(pred.peso, 2, median)   # cambia: el nombre
#> Call:
#> lm(formula = Peso ~ Tiempo + Genero, data = PasoBebe, x = TRUE,
#>     y = TRUE)
#> Coefficients:
#> (Intercept)       Tiempo       Genero
#>     -1610.3        120.9       -163.0
#> [1] 2615.231 2942.815
```
```python
import numpy as np
import pandas as pd
d = pd.read_csv('PasoBebe.txt', sep=r'\s+')
y = d['Peso'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Tiempo', 'Genero']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(5971)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 5000)
casos = np.array([[1, 35, 0], [1, 39, 1]])   # los dos bebés
pred = beta @ casos.T + sigma[:, None]*rng.standard_normal((5000, 2))   # se suma el error de cada bebé
print(np.median(pred, axis=0).round(3))
#> [-1610.2825   120.8943  -163.0393]
#> [2624.458 2936.296]
```
+ Queda
$$\boxed{\begin{gathered}\tilde y_{\text{niño, 35}}=2615.231\text{ g}\\\tilde y_{\text{niña, 39}}=2942.815\text{ g}\end{gathered}}$$
:::


### 5. Pregunta 1e: probabilidad de outlier de cada bebé

> **Enunciado**
>
> Se realiza un experimento para predecir el peso de un recién nacido (gramos) en función del tiempo de gestación (en semanas) y el género (0 = masculino y 1 = femenino). El conjunto de datos **PesoBebe** se encuentra en el aula virtual del curso. Se asume que el modelo de regresión es:
>
> $$y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$$
>
> donde $y$ = Peso, $x_1$ = Tiempo y $x_2$ = Género. Se asume que los $\varepsilon_i$ son independientes, tienen distribución normal con media cero y variancia $\sigma^2$.
>
> **e.** Graficar la probabilidad posterior que tiene cada observación de ser outlier versus la variable predictora cuantitativa usando $k=1.5$. Identificar los valores de las variables predictoras con los que se obtiene la mayor probabilidad posterior.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Normal multivariada (Gelman), en dimensión d @ \begin{gathered}f(\boldsymbol\beta)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\\\times\exp\left\{-\tfrac12(\boldsymbol\beta-\boldsymbol\mu)^T\Sigma^{-1}(\boldsymbol\beta-\boldsymbol\mu)\right\}\\\boldsymbol\beta\in\mathbb R^d\end{gathered}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\\\sigma^2>0\end{gathered}
= Posterior condicional @ \po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}
= Posterior marginal @ \begin{gathered}\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}\\ s^2=\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{n-k-1}\end{gathered}
= Probabilidad de outlier @ \begin{gathered}\text{a priori: }\Pr(|\varepsilon_i|>k\sigma)=2\Phi(-k)\\ \text{a posteriori: }p_i=\\\int\big(1-\Phi(z_1)+\Phi(z_2)\big)f(\sigma^2\mid\y)\,d\sigma^2\end{gathered}
= Las funciones z (la diapositiva pone √(1−hᵢᵢ); ver la solución) @ z_1=\frac{k-\hat\varepsilon_i/\sigma}{\sqrt{h_{ii}}},\qquad z_2=\frac{-k-\hat\varepsilon_i/\sigma}{\sqrt{h_{ii}}}
```r
 # código del profesor (Ejemplo 21, preguntas 2, 7)
 # Pregunta 2: Simulacion del vector de coeficientes de regresion

RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
attributes(theta)
head(theta$beta)
head(theta$sigma)
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)

 # Pregunta 7: Validacion del modelo

 # Distribucion predictiva posterior

set.seed(700)
pred.precio.X <- blinregpred(modelo$x, theta)
dim(pred.precio.X)
cuantil.pred.precio.X <- apply(pred.precio.X, 2, quantile, c(0.05, 0.95))

 # Probabilidades posteriores

prob.outlier <- bayesresiduals(modelo, theta, k = 2)

 # Graficos

par(mfrow = c(2, 2))
obsv <- 1:length(AlfaroSolano$Precio)
matplot(rbind(obsv,obsv), cuantil.pred.precio.X, type = "l", lty = 1, col = 1,
        xlab = "Observaciones",ylab = "Precio")
points(obsv, AlfaroSolano$Precio, pch = 19, col = "blue")
plot(AlfaroSolano$Area, prob.outlier)
text(AlfaroSolano$Area, prob.outlier, labels = 1:21, pos = 1)
plot(AlfaroSolano$Distancia, prob.outlier)
text(AlfaroSolano$Distancia, prob.outlier, labels = 1:21, pos = 1)
plot(AlfaroSolano$Antiguedad, prob.outlier)
text(AlfaroSolano$Antiguedad, prob.outlier, labels = 1:21, pos = 1)
```
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
# (Ejemplo 21, pregunta 1: el modelo)
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl

# Pregunta 2. Lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(500)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(4), V, 5000)
print(beta[:6].round(4))
print(sigma[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, [*beta[:, 1:].T, sigma**2], ['Area', 'Distancia', 'Antiguedad', 'Varianza']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()

# Pregunta 7: validar el modelo
pred_X = beta @ X.T + sigma[:, None]*rng.standard_normal((5000, len(y)))
print(pred_X.shape)
abajo, arriba = np.quantile(pred_X, [0.05, 0.95], axis=0)
# lo que hace bayesresiduals: probabilidad de que el error pase de k desviaciones
def outlier(k):
    e = (y - X @ b)[:, None]/sigma
    h = np.sqrt((X @ V * X).sum(axis=1))[:, None]
    return (stats.norm.sf((k - e)/h) + stats.norm.cdf((-k - e)/h)).mean(axis=1)
prob = outlier(2)
obsv = np.arange(1, len(y) + 1)
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
ax[0, 0].vlines(obsv, abajo, arriba); ax[0, 0].plot(obsv, y, 'bo'); ax[0, 0].set_ylabel('Precio')
for a, nombre in zip(ax.flat[1:], ['Area', 'Distancia', 'Antiguedad']):
    a.scatter(d[nombre], prob); a.set_xlabel(nombre)
    for i in range(len(y)): a.annotate(i + 1, (d[nombre][i], prob[i]), fontsize=8)
plt.show()
#> [[53.6974  0.3369  0.5773 -1.1958]
#>  [79.8859  0.2672  1.6058 -4.034 ]
#>  [75.1098  0.2719  2.0172 -3.9636]
#>  [96.6307  0.2565  2.2931 -6.6238]
#>  [66.4015  0.2969 -1.3974 -0.8591]
#>  [56.4455  0.3014 -0.2594 -0.1585]]
#> [13.7625 16.291  11.3919 19.2064 19.5817 13.4377]
#> (5000, 21)
```
:::

> **💡 Pistas**
>
> - La predictora cuantitativa es el tiempo; el género es 0/1.
> - `bayesresiduals(modelo, theta, k)` devuelve una probabilidad por observación.
> - Compara con la probabilidad a priori $2\Phi(-1.5)$.

**Solución**

**Variable:** $y$: peso al nacer (g), $y\in\mathbb R$ en el modelo normal; $x_1$: semanas de gestación; $x_2$: género (0 niño, 1 niña). Muestra $\y=(y_1,\dots,y_{24})$. El enunciado llama **PesoBebe** a los datos, pero el archivo se llama `PasoBebe.txt`.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$$

:::paso f Paso (e). Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Paso (e). Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Paso (e). A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Paso (e). Distribución posterior conjunta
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
+ Con los datos: $n=24$, $k=2$, así que $n-k-1=21$ y $s^2=31370.04$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(-1610.28,\;120.89,\;-163.04)$.
:::

:::paso n Paso (e). De dónde sale pᵢ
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
+ **Ojo:** la diapositiva escribe $\sqrt{1-h_{ii}}$ en el denominador. La deducción da $\sqrt{h_{ii}}$, y así lo calcula `bayesresiduals`, la función que usa en su código. Conviene consultarlo con el profesor. Aquí la respuesta no cambia: con la fórmula de la diapositiva la mayor también es la observación 4 (0.584 en vez de 0.638).
:::

:::paso n Paso (e). En R
? las 24 probabilidades y su gráfico.
```r
PasoBebe <- read.table("PasoBebe.txt", header = TRUE)   # cambia: se leen los datos
modelo <- lm(Peso ~ Tiempo + Genero, x = TRUE, y = TRUE, data = PasoBebe)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(5971)   # cambia: la semilla
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)   # cambia: el número de simulaciones

prob.outlier <- bayesresiduals(modelo, theta, k = 1.5)   # cambia: k
round(prob.outlier, 4)
plot(PasoBebe$Tiempo, prob.outlier)   # cambia: la predictora
text(PasoBebe$Tiempo, prob.outlier, labels = 1:24, pos = 1)
2*pnorm(-1.5)
i <- which.max(prob.outlier)
PasoBebe[i, ]
#> Call:
#> lm(formula = Peso ~ Tiempo + Genero, data = PasoBebe, x = TRUE,
#>     y = TRUE)
#> Coefficients:
#> (Intercept)       Tiempo       Genero
#>     -1610.3        120.9       -163.0
#>      1      2      3      4      5      6      7      8      9     10     11
#> 0.4356 0.0894 0.0005 0.6376 0.0187 0.0000 0.0024 0.3821 0.3081 0.1005 0.1434
#>     12     13     14     15     16     17     18     19     20     21     22
#> 0.0000 0.4155 0.0694 0.0103 0.0001 0.0213 0.0046 0.0002 0.0553 0.1039 0.0503
#>     23     24
#> 0.0001 0.0566
#> [1] 0.1336144
#>   Tiempo Peso Genero
#> 4     35 2925      0
```
```python
from scipy import stats
import numpy as np
import pandas as pd
d = pd.read_csv('PasoBebe.txt', sep=r'\s+')
y = d['Peso'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Tiempo', 'Genero']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(5971)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 5000)
# lo que hace bayesresiduals: probabilidad de que el error pase de k desviaciones
def outlier(k):
    e = (y - X @ b)[:, None]/sigma
    h = np.sqrt((X @ V * X).sum(axis=1))[:, None]
    return (stats.norm.sf((k - e)/h) + stats.norm.cdf((-k - e)/h)).mean(axis=1)
np.set_printoptions(suppress=True)   # sin notación científica
prob = outlier(1.5)
print(prob.round(4))
print((2*stats.norm.cdf(-1.5)).round(7))   # antes de ver los datos
i = prob.argmax()
print(i + 1, d.iloc[i].to_dict())          # Python cuenta desde 0
import matplotlib.pyplot as plt
plt.scatter(d['Tiempo'], prob); plt.xlabel('Tiempo')
for i in range(len(y)): plt.annotate(i + 1, (d['Tiempo'][i], prob[i]))
plt.show()
#> [-1610.2825   120.8943  -163.0393]
#> [0.4371 0.0907 0.0005 0.6384 0.0189 0.     0.0024 0.3837 0.3098 0.1018
#>  0.1447 0.     0.4171 0.0699 0.0105 0.0001 0.0214 0.0047 0.0002 0.056
#>  0.1046 0.0511 0.0001 0.0574]
#> 0.1336144
#> 4 {'Tiempo': 35, 'Peso': 2925, 'Genero': 0}
```
+ ![Probabilidad posterior de ser outlier según las semanas de gestación](diagramas/outliers-bebe.svg)
+ Queda: la observación 4, con $p_4\approx0.638$ frente a 0.134 a priori
$$\boxed{x_1=35\text{ semanas},\qquad x_2=0\text{ (niño)}}$$
+ Pesó 2925 g, bastante más de lo que se espera para 35 semanas (cerca de 2620 g).
:::


### 6. Pregunta 2a: modelo bayesiano del consumo de cerveza

> **Enunciado**
>
> Se hizo un estudio de mercado para estimar el consumo de cerveza (litros por persona en una semana) durante el verano en función del precio por litro de cerveza (soles), el ingreso promedio mensual por consumidor (soles) y la temperatura del ambiente (grados Fahrenheit). Se decide utilizar un modelo de regresión lineal múltiple bayesiano considerando la distribución a priori no informativa vista en clase. Los datos obtenidos se encuentran en el conjunto de datos **ConsumoCerveza**. Presentar sus resultados usando todos los decimales obtenidos en su resolución.
>
> **a.** Estimar y presentar el modelo de regresión lineal usando una muestra de tamaño 8000 a partir de la distribución posterior conjunta de $(\boldsymbol\beta,\sigma^2)$ considerando una distribución a priori no informativa. Usar `set.seed(9302)`.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Normal multivariada (Gelman), en dimensión d @ \begin{gathered}f(\boldsymbol\beta)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\\\times\exp\left\{-\tfrac12(\boldsymbol\beta-\boldsymbol\mu)^T\Sigma^{-1}(\boldsymbol\beta-\boldsymbol\mu)\right\}\\\boldsymbol\beta\in\mathbb R^d\end{gathered}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\\\sigma^2>0\end{gathered}
= Posterior condicional @ \po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}
= Posterior marginal @ \begin{gathered}\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}\\ s^2=\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{n-k-1}\end{gathered}
```r
 # código del profesor (Ejemplo 21, preguntas 1, 2, 3)
 # Pregunta 1: Distribucion posterior

modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
modelo

 # Pregunta 2: Simulacion del vector de coeficientes de regresion

RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
attributes(theta)
head(theta$beta)
head(theta$sigma)
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)

 # Pregunta 3: Estimacion de los coeficientes de regresion

apply(theta$beta, 2, median)
```
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# Ejemplo 21: mínimos cuadrados
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))

# Pregunta 2. Lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(500)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(4), V, 5000)
print(beta[:6].round(4))
print(sigma[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, [*beta[:, 1:].T, sigma**2], ['Area', 'Distancia', 'Antiguedad', 'Varianza']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()

# Pregunta 3: un número por coeficiente
print(np.median(beta, axis=0).round(4))
#> [75.7293  0.2847  0.9182 -3.3766]
#> [[53.6974  0.3369  0.5773 -1.1958]
#>  [79.8859  0.2672  1.6058 -4.034 ]
#>  [75.1098  0.2719  2.0172 -3.9636]
#>  [96.6307  0.2565  2.2931 -6.6238]
#>  [66.4015  0.2969 -1.3974 -0.8591]
#>  [56.4455  0.3014 -0.2594 -0.1585]]
#> [13.7625 16.291  11.3919 19.2064 19.5817 13.4377]
#> [75.9967  0.2843  0.9038 -3.3879]
```
:::

> **💡 Pistas**
>
> - Mismo camino que en la pregunta 1b.
> - El coeficiente del ingreso es muy pequeño porque el ingreso está en soles: no lo redondees a cero.

**Solución**

**Variable:** $y$: consumo de cerveza (litros por persona en una semana), $y\in\mathbb R$ en el modelo normal; $x_1$: precio (soles por litro); $x_2$: ingreso mensual (soles); $x_3$: temperatura (°F). Muestra $\y=(y_1,\dots,y_{10})$.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$\begin{gathered}y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}\\+\beta_3x_{3i}+\varepsilon_i\end{gathered}$$

:::paso f Paso (a). Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Paso (a). Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Paso (a). A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Paso (a). Distribución posterior conjunta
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
+ Con los datos: $n=10$, $k=3$, así que $n-k-1=6$ y $s^2=0.0000733$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(0.6358,\;-0.3419,\;0.0000187,\;0.002144)$.
:::

:::paso p Paso (a). Simular la posterior
? 8000 valores de (β, σ²).
```r
ConsumoCerveza <- read.table("ConsumoCerveza.txt", header = TRUE)   # cambia: se leen los datos
modelo <- lm(Consumo ~ Precio + Ingreso + Temperatura, x = TRUE, y = TRUE, data = ConsumoCerveza)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(9302)   # cambia: la semilla
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 8000)   # cambia: el número de simulaciones
head(theta$beta, 3)   # cambia: solo 3 filas
head(theta$sigma, 3)   # cambia: solo 3 valores
#> Call:
#> lm(formula = Consumo ~ Precio + Ingreso + Temperatura, data = ConsumoCerveza,
#>     x = TRUE, y = TRUE)
#> Coefficients:
#> (Intercept)       Precio      Ingreso  Temperatura
#>   6.358e-01   -3.419e-01    1.869e-05    2.144e-03
#>      X(Intercept)    XPrecio      XIngreso XTemperatura
#> [1,]    0.8790909 -0.3164862 -6.781705e-05  0.002737632
#> [2,]    1.2985527 -0.5405648 -8.651044e-05  0.001879869
#> [3,]   -0.2716724 -0.1212225  1.861752e-04  0.002274405
#> [1] 0.008194105 0.010485147 0.010060711
```
```python
import numpy as np
import pandas as pd
d = pd.read_csv('ConsumoCerveza.txt', sep=r'\s+')
y = d['Consumo'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Precio', 'Ingreso', 'Temperatura']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(*b.round(9))
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(9302)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 8000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 8000)
print(beta[:3])                       # tres simulaciones
print(sigma[:3])
#> 0.635798322 -0.341866418 1.8693e-05 0.002143812
#> [[ 1.16935049 -0.50957839 -0.00005945  0.00158563]
#>  [ 0.37697124 -0.19087051  0.00002847  0.0025131 ]
#>  [ 0.29798588 -0.27990113  0.00009245  0.00199666]]
#> [0.00766689 0.00848677 0.00793004]
```
:::

:::paso n Paso (a). Modelo estimado
? la mediana de cada coeficiente, con todos sus decimales.
```r
coef.bayes <- apply(theta$beta, 2, median)   # cambia: se guarda
print(format(coef.bayes, digits = 7, scientific = FALSE), quote = FALSE)   # cambia: sin notación científica
round(colMeans(theta$beta > 0), 4)   # cambia: probabilidad de que cada coeficiente sea positivo
#>   X(Intercept)        XPrecio       XIngreso   XTemperatura
#>  0.64093702915 -0.34261405512  0.00001812497  0.00214532039
#> X(Intercept)      XPrecio     XIngreso XTemperatura
#>       0.8816       0.0145       0.5629       0.9961
```
```python
nombres = ['intercepto', 'Precio', 'Ingreso', 'Temperatura']
for nom, med, pos in zip(nombres, np.median(beta, axis=0), (beta > 0).mean(axis=0)):
    print(f'{nom:12} {med:12.8f}   Pr(positivo) = {pos:.4f}')
#> intercepto     0.63090948   Pr(positivo) = 0.8782
#> Precio        -0.34112666   Pr(positivo) = 0.0141
#> Ingreso        0.00001952   Pr(positivo) = 0.5651
#> Temperatura    0.00214174   Pr(positivo) = 0.9948
```
+ Queda
$$\boxed{\begin{gathered}\hat y=0.6409370-0.3426141\,x_1\\+0.00001812497\,x_2+0.002145320\,x_3\end{gathered}}$$
+ Con lo demás fijo: a más precio, menos consumo; a más calor, más consumo. Del ingreso no se puede afirmar el signo: la probabilidad posterior de que su coeficiente sea positivo es apenas 0.56.
:::


### 7. Pregunta 2b: predicción del consumo de una persona

> **Enunciado**
>
> Se hizo un estudio de mercado para estimar el consumo de cerveza (litros por persona en una semana) durante el verano en función del precio por litro de cerveza (soles), el ingreso promedio mensual por consumidor (soles) y la temperatura del ambiente (grados Fahrenheit). Se decide utilizar un modelo de regresión lineal múltiple bayesiano considerando la distribución a priori no informativa vista en clase. Los datos obtenidos se encuentran en el conjunto de datos **ConsumoCerveza**. Presentar sus resultados usando todos los decimales obtenidos en su resolución.
>
> **b.** Estimar el consumo de cerveza por semana de una persona cuyo ingreso es 3500 soles, cuando el precio de la cerveza es 1.35 soles por litro y la temperatura del ambiente es 60 grados Fahrenheit. Usar `set.seed(6471)`. Respuesta: 0.3685159

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Normal multivariada (Gelman), en dimensión d @ \begin{gathered}f(\boldsymbol\beta)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\\\times\exp\left\{-\tfrac12(\boldsymbol\beta-\boldsymbol\mu)^T\Sigma^{-1}(\boldsymbol\beta-\boldsymbol\mu)\right\}\\\boldsymbol\beta\in\mathbb R^d\end{gathered}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\\\sigma^2>0\end{gathered}
Para la integral @ GI @ \sigma^2 @ a @ b
= Posterior condicional @ \po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}
= Posterior marginal @ \begin{gathered}\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}\\ s^2=\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{n-k-1}\end{gathered}
= Predictiva posterior @ \begin{gathered}\pr{f(\tilde y\mid\y)=}\\\pr{\iint f(\tilde y\mid\boldsymbol\beta,\sigma^2)\,f(\boldsymbol\beta,\sigma^2\mid\y)\,d\boldsymbol\beta\,d\sigma^2}\end{gathered}
```r
 # código del profesor (Ejemplo 21, preguntas 2, 5, 6)
 # Pregunta 2: Simulacion del vector de coeficientes de regresion

RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
attributes(theta)
head(theta$beta)
head(theta$sigma)
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)

 # Pregunta 5: Simulacion del precio de los departamentos a partir de la distribucion predictiva posterior

set.seed(600)
pred.precio <- blinregpred(X, theta)
dim(pred.precio)
head(pred.precio)
par(mfrow = c(2, 2))
hist(pred.precio[,1], main = "xA",xlab = "Precio", freq = FALSE)
hist(pred.precio[,2], main = "xB",xlab = "Precio", freq = FALSE)
hist(pred.precio[,3], main = "xC",xlab = "Precio", freq = FALSE)
hist(pred.precio[,4], main = "xD",xlab = "Precio", freq = FALSE)

 # Pregunta 6: Estimacion del precio de los departamentos

apply(pred.precio, 2, median)
```
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# (Ejemplo 21, pregunta 1: el modelo)
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl

# Pregunta 2. Lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(500)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(4), V, 5000)
print(beta[:6].round(4))
print(sigma[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, [*beta[:, 1:].T, sigma**2], ['Area', 'Distancia', 'Antiguedad', 'Varianza']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()

# (las cuatro combinaciones de la pregunta 4)
casos = np.array([[1, 200, 8, 0], [1, 150, 8, 0], [1, 200, 10, 1], [1, 150, 10, 1]])

# Preguntas 5 y 6: el precio de un departamento (se suma su error)
pred = beta @ casos.T + sigma[:, None]*rng.standard_normal((5000, 4))
print(pred.shape)
print(pred[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, pred.T, ['xA', 'xB', 'xC', 'xD']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()
print(np.median(pred, axis=0).round(4))
#> [[53.6974  0.3369  0.5773 -1.1958]
#>  [79.8859  0.2672  1.6058 -4.034 ]
#>  [75.1098  0.2719  2.0172 -3.9636]
#>  [96.6307  0.2565  2.2931 -6.6238]
#>  [66.4015  0.2969 -1.3974 -0.8591]
#>  [56.4455  0.3014 -0.2594 -0.1585]]
#> [13.7625 16.291  11.3919 19.2064 19.5817 13.4377]
#> (5000, 4)
#> [[127.843  121.7803 123.3177 104.6759]
#>  [133.2634 148.3069 129.9692 116.6466]
#>  [131.9671 110.4683 145.0287 130.6037]
#>  [164.6679 177.9524 178.3222 132.482 ]
#>  [100.1517  76.5318 116.5582  94.9808]
#>  [105.6694 100.1764 111.2844  68.1128]]
#> [139.8514 125.5633 138.6016 124.3138]
```
:::

> **💡 Pistas**
>
> - Es **una** persona: predictiva, `blinregpred`.
> - Cuidado con el orden del vector: (1, precio, ingreso, temperatura). El enunciado menciona primero el ingreso.
> - Si quieres comprobar la simulación, resuelve la integral en $\sigma^2$: aparece la forma $\left[1+\frac1\nu\left(\frac{x-\mu}{\sigma}\right)^2\right]^{-(\nu+1)/2}$, una t de Student con $\nu$ grados de libertad, centro $\mu$ y escala $\sigma^2$.

**Solución**

**Variable:** $y$: consumo de cerveza (litros por persona en una semana), $y\in\mathbb R$ en el modelo normal; $x_1$: precio (soles por litro); $x_2$: ingreso mensual (soles); $x_3$: temperatura (°F). Muestra $\y=(y_1,\dots,y_{10})$.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$\begin{gathered}y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}\\+\beta_3x_{3i}+\varepsilon_i\end{gathered}$$

:::paso f Paso (b). Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Paso (b). Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Paso (b). A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Paso (b). Distribución posterior conjunta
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
+ Con los datos: $n=10$, $k=3$, así que $n-k-1=6$ y $s^2=0.0000733$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(0.6358,\;-0.3419,\;0.0000187,\;0.002144)$.
:::

:::paso r Paso (b). Distribución predictiva posterior
? la distribución de una observación nueva ỹ con variables x̃.
+ Partimos de la definición
$$\begin{gathered}\pr{f(\tilde y\mid\y)=}\\\pr{\iint f(\tilde y\mid\boldsymbol\beta,\sigma^2)\,f(\boldsymbol\beta,\sigma^2\mid\y)\,d\boldsymbol\beta\,d\sigma^2}\end{gathered}$$
+ Primero se integra β. Como $\tilde y=\tilde{\mathbf x}\boldsymbol\beta+\tilde\varepsilon$ es suma de dos normales independientes dado $\sigma^2$, sus medias y varianzas se suman
$$\pr{\tilde y\mid\sigma^2,\y\sim N\big(\tilde{\mathbf x}\hat{\boldsymbol\beta},\;\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)}$$
+ Con los datos: $\tilde{\mathbf x}=(1,\;1.35,\;3500,\;60)$
$$\begin{gathered}\pr{f(\tilde y\mid\y)=\int_0^\infty N\big(\tilde y\mid\tilde{\mathbf x}\hat{\boldsymbol\beta},}\\\pr{\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)\,f(\sigma^2\mid\y)\,d\sigma^2}\end{gathered}$$
+ Las diapositivas piden hacerlo por **simulación**: para cada uno de los 8000 valores $(\boldsymbol\beta,\sigma)$ de la posterior, `blinregpred` genera un $\tilde y$.
:::

:::paso r Paso (b). La integral, resuelta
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
+ Con los datos: $\mathcal T_{6}(0.36833,\;0.01424^2)$. La mediana exacta es el centro, 0.36833; lo que da R se aparta un poco por ser una simulación.
:::

:::paso r Paso (b). En R
? la mediana de los consumos simulados.
```r
ConsumoCerveza <- read.table("ConsumoCerveza.txt", header = TRUE)   # cambia: se leen los datos
modelo <- lm(Consumo ~ Precio + Ingreso + Temperatura, x = TRUE, y = TRUE, data = ConsumoCerveza)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(9302)   # cambia: la semilla
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 8000)   # cambia: el número de simulaciones

X <- rbind(c(1, 1.35, 3500, 60))   # cambia: precio, ingreso, temperatura
set.seed(6471)   # cambia: la semilla
pred.consumo <- blinregpred(X, theta)   # cambia: el nombre
apply(pred.consumo, 2, median)   # cambia: el nombre
#> Call:
#> lm(formula = Consumo ~ Precio + Ingreso + Temperatura, data = ConsumoCerveza,
#>     x = TRUE, y = TRUE)
#> Coefficients:
#> (Intercept)       Precio      Ingreso  Temperatura
#>   6.358e-01   -3.419e-01    1.869e-05    2.144e-03
#> [1] 0.3685159
```
```python
import numpy as np
import pandas as pd
d = pd.read_csv('ConsumoCerveza.txt', sep=r'\s+')
y = d['Consumo'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Precio', 'Ingreso', 'Temperatura']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(*b.round(9))
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(9302)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 8000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 8000)
caso = np.array([1, 1.35, 3500, 60])   # precio, ingreso, temperatura
pred = beta @ caso + sigma*rng.standard_normal(8000)
print(np.median(pred).round(7))
#> 0.635798322 -0.341866418 1.8693e-05 0.002143812
#> 0.3684062
```
+ Queda
$$\boxed{\tilde y=0.3685159\text{ litros por semana}}$$
:::


### 8. Pregunta 3a: modelo bayesiano de la resistencia del cable

> **Enunciado**
>
> Se realizó un experimento para evaluar el impacto de las variables: fuerza (g), potencia (mW), temperatura (°C) y tiempo (años) sobre la resistencia de un cable (gm). Los datos se encuentran en el archivo **ResistenciaCable**. Presentar sus resultados usando todos los decimales obtenidos en su resolución.
>
> **a.** Presentar el modelo de regresión lineal usando una muestra de tamaño 8000 a partir de la distribución posterior conjunta de $(\boldsymbol\beta,\sigma^2)$ considerando una distribución a priori no informativa. Usar `set.seed(7543)`.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Normal multivariada (Gelman), en dimensión d @ \begin{gathered}f(\boldsymbol\beta)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\\\times\exp\left\{-\tfrac12(\boldsymbol\beta-\boldsymbol\mu)^T\Sigma^{-1}(\boldsymbol\beta-\boldsymbol\mu)\right\}\\\boldsymbol\beta\in\mathbb R^d\end{gathered}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\\\sigma^2>0\end{gathered}
= Posterior condicional @ \po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}
= Posterior marginal @ \begin{gathered}\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}\\ s^2=\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{n-k-1}\end{gathered}
```r
 # código del profesor (Ejemplo 21, preguntas 1, 2, 3)
 # Pregunta 1: Distribucion posterior

modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
modelo

 # Pregunta 2: Simulacion del vector de coeficientes de regresion

RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
attributes(theta)
head(theta$beta)
head(theta$sigma)
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)

 # Pregunta 3: Estimacion de los coeficientes de regresion

apply(theta$beta, 2, median)
```
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# Ejemplo 21: mínimos cuadrados
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))

# Pregunta 2. Lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(500)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(4), V, 5000)
print(beta[:6].round(4))
print(sigma[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, [*beta[:, 1:].T, sigma**2], ['Area', 'Distancia', 'Antiguedad', 'Varianza']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()

# Pregunta 3: un número por coeficiente
print(np.median(beta, axis=0).round(4))
#> [75.7293  0.2847  0.9182 -3.3766]
#> [[53.6974  0.3369  0.5773 -1.1958]
#>  [79.8859  0.2672  1.6058 -4.034 ]
#>  [75.1098  0.2719  2.0172 -3.9636]
#>  [96.6307  0.2565  2.2931 -6.6238]
#>  [66.4015  0.2969 -1.3974 -0.8591]
#>  [56.4455  0.3014 -0.2594 -0.1585]]
#> [13.7625 16.291  11.3919 19.2064 19.5817 13.4377]
#> [75.9967  0.2843  0.9038 -3.3879]
```
:::

> **💡 Pistas**
>
> - Ojo con el orden: en la fórmula van Fuerza, Potencia, Temperatura y Tiempo.
> - Si tus decimales no salen iguales, revisa que la semilla esté justo antes de `blinreg` y que sean 8000.

**Solución**

**Variable:** $y$: resistencia del cable (gm), $y\in\mathbb R$ en el modelo normal; $x_1$: fuerza (g); $x_2$: potencia (mW); $x_3$: temperatura (°C); $x_4$: tiempo (años). Muestra $\y=(y_1,\dots,y_{30})$.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$\begin{gathered}y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}\\+\beta_3x_{3i}+\beta_4x_{4i}+\varepsilon_i\end{gathered}$$

:::paso f Paso (a). Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Paso (a). Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Paso (a). A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Paso (a). Distribución posterior conjunta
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
+ Con los datos: $n=30$, $k=4$, así que $n-k-1=25$ y $s^2=26.6047$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(-37.4767,\;0.2117,\;0.4983,\;0.1297,\;0.2583)$.
:::

:::paso p Paso (a). Simular la posterior
? 8000 valores de (β, σ²).
```r
ResistenciaCable <- read.table("ResistenciaCable.txt", header = TRUE)   # cambia: se leen los datos
modelo <- lm(Resistencia ~ Fuerza + Potencia + Temperatura + Tiempo, x = TRUE, y = TRUE, data = ResistenciaCable)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(7543)   # cambia: la semilla
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 8000)   # cambia: el número de simulaciones
head(theta$beta, 3)   # cambia: solo 3 filas
head(theta$sigma, 3)   # cambia: solo 3 valores
#> Call:
#> lm(formula = Resistencia ~ Fuerza + Potencia + Temperatura +
#>     Tiempo, data = ResistenciaCable, x = TRUE, y = TRUE)
#> Coefficients:
#> (Intercept)       Fuerza     Potencia  Temperatura       Tiempo
#>    -37.4767       0.2117       0.4983       0.1297       0.2583
#>      X(Intercept)   XFuerza XPotencia XTemperatura   XTiempo
#> [1,]    -29.63812 0.1339946 0.3636651   0.14683532 0.3560304
#> [2,]    -47.54709 0.4149138 0.5253422   0.09960825 0.5919994
#> [3,]    -34.56327 0.2078064 0.4391435   0.13087222 0.2898100
#> [1] 4.566734 4.838027 5.318818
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
print(b.round(4))
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(7543)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 8000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 8000)
print(beta[:3])                       # tres simulaciones
print(sigma[:3])
#> [-37.4767   0.2117   0.4983   0.1297   0.2583]
#> [[-29.41457819   0.02451082   0.60342821   0.04128624   0.6433857 ]
#>  [-53.93218692  -0.31962584   0.64231746   0.28580964   0.03239748]
#>  [-24.77493165   0.23850929   0.42715874   0.13824377  -0.15673553]]
#> [5.58827358 7.55087408 8.18055128]
```
:::

:::paso n Paso (a). Modelo estimado
? la mediana de cada coeficiente.
```r
coef.bayes <- apply(theta$beta, 2, median)   # cambia: se guarda
print(coef.bayes, digits = 9)   # cambia: más decimales
#>  X(Intercept)       XFuerza     XPotencia  XTemperatura       XTiempo
#> -37.492937015   0.210712255   0.497367898   0.129362324   0.255904279
```
```python
print(np.median(beta, axis=0).round(9))
#> [-37.52538904   0.21251618   0.49809741   0.12901795   0.26072899]
```
+ Queda
$$\boxed{\begin{gathered}\hat y=-37.4929370\\+0.2107123\,x_1+0.4973679\,x_2\\+0.1293623\,x_3+0.2559043\,x_4\end{gathered}}$$
+ En una foto del curso aparece $-37.2775931+0.2067827x_1+\dots$: esa respuesta tiene 0 puntos y no sale con esta semilla.
:::


### 9. Pregunta 3b: predicción de la resistencia de un cable

> **Enunciado**
>
> Se realizó un experimento para evaluar el impacto de las variables: fuerza (g), potencia (mW), temperatura (°C) y tiempo (años) sobre la resistencia de un cable (gm). Los datos se encuentran en el archivo **ResistenciaCable**. Presentar sus resultados usando todos los decimales obtenidos en su resolución.
>
> **b.** Estimar la resistencia de un cable que fue sometido a 32 g de fuerza, 70 mW de potencia, 200 °C de temperatura y un tiempo 18 años. Usar `set.seed(8291)`.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Normal multivariada (Gelman), en dimensión d @ \begin{gathered}f(\boldsymbol\beta)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\\\times\exp\left\{-\tfrac12(\boldsymbol\beta-\boldsymbol\mu)^T\Sigma^{-1}(\boldsymbol\beta-\boldsymbol\mu)\right\}\\\boldsymbol\beta\in\mathbb R^d\end{gathered}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\\\sigma^2>0\end{gathered}
Para la integral @ GI @ \sigma^2 @ a @ b
= Posterior condicional @ \po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}
= Posterior marginal @ \begin{gathered}\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}\\ s^2=\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{n-k-1}\end{gathered}
= Predictiva posterior @ \begin{gathered}\pr{f(\tilde y\mid\y)=}\\\pr{\iint f(\tilde y\mid\boldsymbol\beta,\sigma^2)\,f(\boldsymbol\beta,\sigma^2\mid\y)\,d\boldsymbol\beta\,d\sigma^2}\end{gathered}
```r
 # código del profesor (Ejemplo 21, preguntas 2, 5, 6)
 # Pregunta 2: Simulacion del vector de coeficientes de regresion

RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
attributes(theta)
head(theta$beta)
head(theta$sigma)
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)

 # Pregunta 5: Simulacion del precio de los departamentos a partir de la distribucion predictiva posterior

set.seed(600)
pred.precio <- blinregpred(X, theta)
dim(pred.precio)
head(pred.precio)
par(mfrow = c(2, 2))
hist(pred.precio[,1], main = "xA",xlab = "Precio", freq = FALSE)
hist(pred.precio[,2], main = "xB",xlab = "Precio", freq = FALSE)
hist(pred.precio[,3], main = "xC",xlab = "Precio", freq = FALSE)
hist(pred.precio[,4], main = "xD",xlab = "Precio", freq = FALSE)

 # Pregunta 6: Estimacion del precio de los departamentos

apply(pred.precio, 2, median)
```
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# (Ejemplo 21, pregunta 1: el modelo)
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl

# Pregunta 2. Lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(500)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(4), V, 5000)
print(beta[:6].round(4))
print(sigma[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, [*beta[:, 1:].T, sigma**2], ['Area', 'Distancia', 'Antiguedad', 'Varianza']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()

# (las cuatro combinaciones de la pregunta 4)
casos = np.array([[1, 200, 8, 0], [1, 150, 8, 0], [1, 200, 10, 1], [1, 150, 10, 1]])

# Preguntas 5 y 6: el precio de un departamento (se suma su error)
pred = beta @ casos.T + sigma[:, None]*rng.standard_normal((5000, 4))
print(pred.shape)
print(pred[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, pred.T, ['xA', 'xB', 'xC', 'xD']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()
print(np.median(pred, axis=0).round(4))
#> [[53.6974  0.3369  0.5773 -1.1958]
#>  [79.8859  0.2672  1.6058 -4.034 ]
#>  [75.1098  0.2719  2.0172 -3.9636]
#>  [96.6307  0.2565  2.2931 -6.6238]
#>  [66.4015  0.2969 -1.3974 -0.8591]
#>  [56.4455  0.3014 -0.2594 -0.1585]]
#> [13.7625 16.291  11.3919 19.2064 19.5817 13.4377]
#> (5000, 4)
#> [[127.843  121.7803 123.3177 104.6759]
#>  [133.2634 148.3069 129.9692 116.6466]
#>  [131.9671 110.4683 145.0287 130.6037]
#>  [164.6679 177.9524 178.3222 132.482 ]
#>  [100.1517  76.5318 116.5582  94.9808]
#>  [105.6694 100.1764 111.2844  68.1128]]
#> [139.8514 125.5633 138.6016 124.3138]
```
:::

> **💡 Pistas**
>
> - «Un cable» es una observación nueva: `blinregpred`.
> - El vector es (1, 32, 70, 200, 18).
> - Si quieres comprobar la simulación, resuelve la integral en $\sigma^2$: aparece la forma $\left[1+\frac1\nu\left(\frac{x-\mu}{\sigma}\right)^2\right]^{-(\nu+1)/2}$, una t de Student con $\nu$ grados de libertad, centro $\mu$ y escala $\sigma^2$.

**Solución**

**Variable:** $y$: resistencia del cable (gm), $y\in\mathbb R$ en el modelo normal; $x_1$: fuerza (g); $x_2$: potencia (mW); $x_3$: temperatura (°C); $x_4$: tiempo (años). Muestra $\y=(y_1,\dots,y_{30})$.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$\begin{gathered}y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}\\+\beta_3x_{3i}+\beta_4x_{4i}+\varepsilon_i\end{gathered}$$

:::paso f Paso (b). Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Paso (b). Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Paso (b). A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Paso (b). Distribución posterior conjunta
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
+ Con los datos: $n=30$, $k=4$, así que $n-k-1=25$ y $s^2=26.6047$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(-37.4767,\;0.2117,\;0.4983,\;0.1297,\;0.2583)$.
:::

:::paso r Paso (b). Distribución predictiva posterior
? la distribución de una observación nueva ỹ con variables x̃.
+ Partimos de la definición
$$\begin{gathered}\pr{f(\tilde y\mid\y)=}\\\pr{\iint f(\tilde y\mid\boldsymbol\beta,\sigma^2)\,f(\boldsymbol\beta,\sigma^2\mid\y)\,d\boldsymbol\beta\,d\sigma^2}\end{gathered}$$
+ Primero se integra β. Como $\tilde y=\tilde{\mathbf x}\boldsymbol\beta+\tilde\varepsilon$ es suma de dos normales independientes dado $\sigma^2$, sus medias y varianzas se suman
$$\pr{\tilde y\mid\sigma^2,\y\sim N\big(\tilde{\mathbf x}\hat{\boldsymbol\beta},\;\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)}$$
+ Con los datos: $\tilde{\mathbf x}=(1,\;32,\;70,\;200,\;18)$
$$\begin{gathered}\pr{f(\tilde y\mid\y)=\int_0^\infty N\big(\tilde y\mid\tilde{\mathbf x}\hat{\boldsymbol\beta},}\\\pr{\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)\,f(\sigma^2\mid\y)\,d\sigma^2}\end{gathered}$$
+ Las diapositivas piden hacerlo por **simulación**: para cada uno de los 8000 valores $(\boldsymbol\beta,\sigma)$ de la posterior, `blinregpred` genera un $\tilde y$.
:::

:::paso r Paso (b). La integral, resuelta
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
+ Con los datos: $\mathcal T_{25}(34.7633,\;5.3095^2)$. La mediana exacta es el centro, 34.7633; lo que da R se aparta un poco por ser una simulación.
:::

:::paso r Paso (b). En R
? la mediana de las resistencias simuladas.
```r
ResistenciaCable <- read.table("ResistenciaCable.txt", header = TRUE)   # cambia: se leen los datos
modelo <- lm(Resistencia ~ Fuerza + Potencia + Temperatura + Tiempo, x = TRUE, y = TRUE, data = ResistenciaCable)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(7543)   # cambia: la semilla
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 8000)   # cambia: el número de simulaciones

X <- rbind(c(1, 32, 70, 200, 18))   # cambia: el cable
set.seed(8291)   # cambia: la semilla
pred.resistencia <- blinregpred(X, theta)   # cambia: el nombre
apply(pred.resistencia, 2, median)   # cambia: el nombre
#> Call:
#> lm(formula = Resistencia ~ Fuerza + Potencia + Temperatura +
#>     Tiempo, data = ResistenciaCable, x = TRUE, y = TRUE)
#> Coefficients:
#> (Intercept)       Fuerza     Potencia  Temperatura       Tiempo
#>    -37.4767       0.2117       0.4983       0.1297       0.2583
#> [1] 34.67779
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
print(b.round(4))
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(7543)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 8000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 8000)
caso = np.array([1, 32, 70, 200, 18])   # el cable
pred = beta @ caso + sigma*rng.standard_normal(8000)
print(np.median(pred).round(5))
#> [-37.4767   0.2117   0.4983   0.1297   0.2583]
#> 34.75359
```
+ Queda
$$\boxed{\tilde y=34.67779\text{ gm}}$$
:::


### 10. Pregunta 4a: regresión bayesiana con los datos Boston

> **Enunciado**
>
> El conjunto de datos **Boston** contiene información recopilada por el Servicio del Censo de los Estados Unidos sobre el valor de las viviendas. Las variables consideradas son: `crim` = tasa de criminalidad per cápita por ciudad, `zn` = proporción de tierra residencial zonificada para lotes de más de 25,000 pies cuadrados, `indus` = proporción de acres no comerciales por ciudad, `chas` = variable ficticia de Charles River (1 si el límite de tramo está en el río; 0 en caso contrario), `nox` = concentración de óxidos nítricos (partes por 10 millones), `rm` = número medio de habitaciones por viviendas, `age` = proporción de unidades ocupadas por el propietario construidas antes de 1940, `dis` = distancia ponderada a cinco centros de empleo de Boston, `rad` = índice de accesibilidad a las autopistas, `tax` = tasa de impuesto a la propiedad de valor total por 10,000 dólares, `ptratio` = proporción alumno-docente por ciudad, `black` = $1000(Bk-0.63)^2$ donde Bk es la proporción de negros por ciudad, `lstat` = % de la población de estatus bajo y `medv` = valor mediano de las casas ocupadas por propietarios en 1000 dólares. La variable respuesta es `medv` y el resto son variables predictoras potenciales.
>
> **a.** Obtener y presentar un modelo de regresión Bayesiano usando la distribución a priori no informativa vista en clase. Use 6000 iteraciones y `set.seed(6341)`.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Normal multivariada (Gelman), en dimensión d @ \begin{gathered}f(\boldsymbol\beta)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\\\times\exp\left\{-\tfrac12(\boldsymbol\beta-\boldsymbol\mu)^T\Sigma^{-1}(\boldsymbol\beta-\boldsymbol\mu)\right\}\\\boldsymbol\beta\in\mathbb R^d\end{gathered}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\\\sigma^2>0\end{gathered}
= Posterior condicional @ \po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}
= Posterior marginal @ \begin{gathered}\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}\\ s^2=\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{n-k-1}\end{gathered}
```r
 # código del profesor (Ejemplo 21, preguntas 1, 2, 3)
 # Pregunta 1: Distribucion posterior

modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
modelo

 # Pregunta 2: Simulacion del vector de coeficientes de regresion

RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
attributes(theta)
head(theta$beta)
head(theta$sigma)
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)

 # Pregunta 3: Estimacion de los coeficientes de regresion

apply(theta$beta, 2, median)
```
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# Ejemplo 21: mínimos cuadrados
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))

# Pregunta 2. Lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(500)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(4), V, 5000)
print(beta[:6].round(4))
print(sigma[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, [*beta[:, 1:].T, sigma**2], ['Area', 'Distancia', 'Antiguedad', 'Varianza']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()

# Pregunta 3: un número por coeficiente
print(np.median(beta, axis=0).round(4))
#> [75.7293  0.2847  0.9182 -3.3766]
#> [[53.6974  0.3369  0.5773 -1.1958]
#>  [79.8859  0.2672  1.6058 -4.034 ]
#>  [75.1098  0.2719  2.0172 -3.9636]
#>  [96.6307  0.2565  2.2931 -6.6238]
#>  [66.4015  0.2969 -1.3974 -0.8591]
#>  [56.4455  0.3014 -0.2594 -0.1585]]
#> [13.7625 16.291  11.3919 19.2064 19.5817 13.4377]
#> [75.9967  0.2843  0.9038 -3.3879]
```
:::

> **💡 Pistas**
>
> - `medv ~ .` usa todas las demás columnas como predictoras.
> - Los datos vienen en el paquete `MASS`.

**Solución**

**Variable:** $y$ = `medv`: valor mediano de las casas (miles de dólares), $y\in\mathbb R$ en el modelo normal; $x_1,\dots,x_{13}$: las otras 13 columnas, en el orden de los datos (`crim`, …, `lstat`). Muestra $\y=(y_1,\dots,y_{506})$, una por tramo censal.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$\begin{gathered}y_i=\beta_0+\beta_1x_{1i}+\cdots\\+\beta_{13}x_{13,i}+\varepsilon_i\end{gathered}$$

:::paso f Paso (a). Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Paso (a). Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Paso (a). A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Paso (a). Distribución posterior conjunta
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
+ Con los datos: $n=506$, $k=13$, así que $n-k-1=492$ y $s^2=22.5179$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: los de la primera salida de R.
:::

:::paso p Paso (a). Simular la posterior
? 6000 valores de (β, σ²).
```r
library(MASS)   # cambia: aquí están los datos Boston
modelo <- lm(medv ~ ., x = TRUE, y = TRUE, data = Boston)   # cambia: el punto = todas las demás
round(coef(modelo), 6)   # cambia: en vez de imprimir el modelo

RNGkind(sample.kind = "Rejection")
set.seed(6341)   # cambia: la semilla
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 6000)   # cambia: el número de simulaciones
#> (Intercept)        crim          zn       indus        chas         nox
#>   36.459488   -0.108011    0.046420    0.020559    2.686734  -17.766611
#>          rm         age         dis         rad         tax     ptratio
#>    3.809865    0.000692   -1.475567    0.306049   -0.012335   -0.952747
#>       black       lstat
#>    0.009312   -0.524758
```
```python
import numpy as np
import pandas as pd
d = pd.read_csv('Boston.txt', sep=r'\s+')   # en R: write.table(MASS::Boston, 'Boston.txt', row.names = FALSE)
y = d['medv'].to_numpy()
X = np.column_stack([np.ones(len(d)), d.drop(columns='medv')])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
nombres = ['intercepto', *d.columns.drop('medv')]
print(pd.Series(b, nombres).round(6).to_string())
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(6341)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 6000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 6000)
#> intercepto    36.459488
#> crim          -0.108011
#> zn             0.046420
#> indus          0.020559
#> chas           2.686734
#> nox          -17.766611
#> rm             3.809865
#> age            0.000692
#> dis           -1.475567
#> rad            0.306049
#> tax           -0.012335
#> ptratio       -0.952747
#> black          0.009312
#> lstat         -0.524758
```
:::

:::paso n Paso (a). Modelo estimado
? la mediana de cada uno de los 14 coeficientes.
```r
coef.bayes <- apply(theta$beta, 2, median)   # cambia: se guarda
round(coef.bayes, 6)   # cambia: seis decimales
#> X(Intercept)        Xcrim          Xzn       Xindus        Xchas         Xnox
#>    36.374447    -0.107725     0.046481     0.019492     2.682172   -17.704898
#>          Xrm         Xage         Xdis         Xrad         Xtax     Xptratio
#>     3.801248     0.000562    -1.477094     0.307892    -0.012374    -0.948506
#>       Xblack       Xlstat
#>     0.009337    -0.524724
```
```python
print(pd.Series(np.median(beta, axis=0), nombres).round(6).to_string())
#> intercepto    36.439702
#> crim          -0.108013
#> zn             0.046037
#> indus          0.019420
#> chas           2.706191
#> nox          -17.698288
#> rm             3.815236
#> age            0.000726
#> dis           -1.479084
#> rad            0.304576
#> tax           -0.012299
#> ptratio       -0.954513
#> black          0.009283
#> lstat         -0.524254
```
+ Queda
$$\boxed{\begin{aligned}\widehat{medv}=\;&36.374447\\&-0.107725\,crim\\&+0.046481\,zn\\&+0.019492\,indus\\&+2.682172\,chas\\&-17.704898\,nox\\&+3.801248\,rm\\&+0.000562\,age\\&-1.477094\,dis\\&+0.307892\,rad\\&-0.012374\,tax\\&-0.948506\,ptratio\\&+0.009337\,black\\&-0.524724\,lstat\end{aligned}}$$
:::


### 11. Pregunta 4b: norma L1 de los coeficientes

> **Enunciado**
>
> El conjunto de datos **Boston** contiene información recopilada por el Servicio del Censo de los Estados Unidos sobre el valor de las viviendas. Las variables consideradas son: `crim` = tasa de criminalidad per cápita por ciudad, `zn` = proporción de tierra residencial zonificada para lotes de más de 25,000 pies cuadrados, `indus` = proporción de acres no comerciales por ciudad, `chas` = variable ficticia de Charles River (1 si el límite de tramo está en el río; 0 en caso contrario), `nox` = concentración de óxidos nítricos (partes por 10 millones), `rm` = número medio de habitaciones por viviendas, `age` = proporción de unidades ocupadas por el propietario construidas antes de 1940, `dis` = distancia ponderada a cinco centros de empleo de Boston, `rad` = índice de accesibilidad a las autopistas, `tax` = tasa de impuesto a la propiedad de valor total por 10,000 dólares, `ptratio` = proporción alumno-docente por ciudad, `black` = $1000(Bk-0.63)^2$ donde Bk es la proporción de negros por ciudad, `lstat` = % de la población de estatus bajo y `medv` = valor mediano de las casas ocupadas por propietarios en 1000 dólares. La variable respuesta es `medv` y el resto son variables predictoras potenciales.
>
> **b.** Estimar la norma $\mathcal L_1=\sum_{i=1}^p|\beta_i|$ usando los resultados obtenidos en la pregunta anterior.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Normal multivariada (Gelman), en dimensión d @ \begin{gathered}f(\boldsymbol\beta)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\\\times\exp\left\{-\tfrac12(\boldsymbol\beta-\boldsymbol\mu)^T\Sigma^{-1}(\boldsymbol\beta-\boldsymbol\mu)\right\}\\\boldsymbol\beta\in\mathbb R^d\end{gathered}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\\\sigma^2>0\end{gathered}
= Posterior condicional @ \po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}
= Posterior marginal @ \begin{gathered}\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}\\ s^2=\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{n-k-1}\end{gathered}
```r
 # código del profesor (Ejemplo 21, preguntas 2, 3)
 # Pregunta 2: Simulacion del vector de coeficientes de regresion

RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
attributes(theta)
head(theta$beta)
head(theta$sigma)
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)

 # Pregunta 3: Estimacion de los coeficientes de regresion

apply(theta$beta, 2, median)
```
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# (Ejemplo 21, pregunta 1: el modelo)
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl

# Pregunta 2. Lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(500)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(4), V, 5000)
print(beta[:6].round(4))
print(sigma[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, [*beta[:, 1:].T, sigma**2], ['Area', 'Distancia', 'Antiguedad', 'Varianza']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()

# Pregunta 3: un número por coeficiente
print(np.median(beta, axis=0).round(4))
#> [[53.6974  0.3369  0.5773 -1.1958]
#>  [79.8859  0.2672  1.6058 -4.034 ]
#>  [75.1098  0.2719  2.0172 -3.9636]
#>  [96.6307  0.2565  2.2931 -6.6238]
#>  [66.4015  0.2969 -1.3974 -0.8591]
#>  [56.4455  0.3014 -0.2594 -0.1585]]
#> [13.7625 16.291  11.3919 19.2064 19.5817 13.4377]
#> [75.9967  0.2843  0.9038 -3.3879]
```
:::

> **💡 Pistas**
>
> - La suma empieza en $i=1$: el intercepto $\beta_0$ no entra.
> - Toma las medianas, sus valores absolutos y súmalos.

**Solución**

**Variable:** $y$ = `medv`: valor mediano de las casas (miles de dólares), $y\in\mathbb R$ en el modelo normal; $x_1,\dots,x_{13}$: las otras 13 columnas, en el orden de los datos (`crim`, …, `lstat`). Muestra $\y=(y_1,\dots,y_{506})$, una por tramo censal.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$\begin{gathered}y_i=\beta_0+\beta_1x_{1i}+\cdots\\+\beta_{13}x_{13,i}+\varepsilon_i\end{gathered}$$

:::paso f Paso (b). Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Paso (b). Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Paso (b). A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Paso (b). Distribución posterior conjunta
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
+ Con los datos: $n=506$, $k=13$, así que $n-k-1=492$ y $s^2=22.5179$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: los que imprime `coef(modelo)` en la pregunta 4a.
:::

:::paso n Paso (b). Qué hay que sumar
? los 13 coeficientes en valor absoluto.
+ La norma, sin el intercepto
$$\mathcal L_1=\sum_{i=1}^{13}|\beta_i|$$
+ Se estima reemplazando cada $\beta_i$ por su mediana posterior.
```r
library(MASS)   # cambia: aquí están los datos Boston
modelo <- lm(medv ~ ., x = TRUE, y = TRUE, data = Boston)   # cambia: el punto = todas las demás

RNGkind(sample.kind = "Rejection")
set.seed(6341)   # cambia: la semilla
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 6000)   # cambia: el número de simulaciones

coef.bayes <- apply(theta$beta, 2, median)   # cambia: se guarda
sum(abs(coef.bayes[-1]))   # cambia: la norma; [-1] quita el intercepto
median(rowSums(abs(theta$beta[, -1])))   # cambia: la norma en cada simulación
#> [1] 27.64251
#> [1] 27.69426
```
```python
import numpy as np
import pandas as pd
d = pd.read_csv('Boston.txt', sep=r'\s+')   # en R: write.table(MASS::Boston, 'Boston.txt', row.names = FALSE)
y = d['medv'].to_numpy()
X = np.column_stack([np.ones(len(d)), d.drop(columns='medv')])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(6341)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 6000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 6000)
print(abs(np.median(beta, axis=0)[1:]).sum().round(5))     # [1:] quita el intercepto
print(np.median(abs(beta[:, 1:]).sum(axis=1)).round(5))   # la norma en cada simulación
#> 27.67792
#> 27.72316
```
+ Queda
$$\boxed{\widehat{\mathcal L_1}=27.64251}$$
+ **Ojo:** el enunciado es ambiguo. «Usando los resultados obtenidos en la pregunta anterior» puede ser el modelo estimado (27.64251) o las 6000 simulaciones: calcular $\mathcal L_1$ en cada una y tomar la mediana da 27.69426. La segunda es la mediana posterior de $\mathcal L_1$; la primera es la norma de las medianas. Conviene consultarlo con el profesor.
:::


### 12. Pregunta 4c: media de las probabilidades de outlier

> **Enunciado**
>
> El conjunto de datos **Boston** contiene información recopilada por el Servicio del Censo de los Estados Unidos sobre el valor de las viviendas. Las variables consideradas son: `crim` = tasa de criminalidad per cápita por ciudad, `zn` = proporción de tierra residencial zonificada para lotes de más de 25,000 pies cuadrados, `indus` = proporción de acres no comerciales por ciudad, `chas` = variable ficticia de Charles River (1 si el límite de tramo está en el río; 0 en caso contrario), `nox` = concentración de óxidos nítricos (partes por 10 millones), `rm` = número medio de habitaciones por viviendas, `age` = proporción de unidades ocupadas por el propietario construidas antes de 1940, `dis` = distancia ponderada a cinco centros de empleo de Boston, `rad` = índice de accesibilidad a las autopistas, `tax` = tasa de impuesto a la propiedad de valor total por 10,000 dólares, `ptratio` = proporción alumno-docente por ciudad, `black` = $1000(Bk-0.63)^2$ donde Bk es la proporción de negros por ciudad, `lstat` = % de la población de estatus bajo y `medv` = valor mediano de las casas ocupadas por propietarios en 1000 dólares. La variable respuesta es `medv` y el resto son variables predictoras potenciales.
>
> **c.** Hallar la media de los residuales Bayesiano a posteriori usando $k=2$.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Normal multivariada (Gelman), en dimensión d @ \begin{gathered}f(\boldsymbol\beta)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\\\times\exp\left\{-\tfrac12(\boldsymbol\beta-\boldsymbol\mu)^T\Sigma^{-1}(\boldsymbol\beta-\boldsymbol\mu)\right\}\\\boldsymbol\beta\in\mathbb R^d\end{gathered}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\\\sigma^2>0\end{gathered}
= Posterior condicional @ \po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}
= Posterior marginal @ \begin{gathered}\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}\\ s^2=\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{n-k-1}\end{gathered}
= Probabilidad de outlier @ \begin{gathered}\text{a priori: }\Pr(|\varepsilon_i|>k\sigma)=2\Phi(-k)\\ \text{a posteriori: }p_i=\\\int\big(1-\Phi(z_1)+\Phi(z_2)\big)f(\sigma^2\mid\y)\,d\sigma^2\end{gathered}
= Las funciones z (la diapositiva pone √(1−hᵢᵢ); ver la solución) @ z_1=\frac{k-\hat\varepsilon_i/\sigma}{\sqrt{h_{ii}}},\qquad z_2=\frac{-k-\hat\varepsilon_i/\sigma}{\sqrt{h_{ii}}}
```r
 # código del profesor (Ejemplo 21, preguntas 2, 7)
 # Pregunta 2: Simulacion del vector de coeficientes de regresion

RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
attributes(theta)
head(theta$beta)
head(theta$sigma)
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)

 # Pregunta 7: Validacion del modelo

 # Distribucion predictiva posterior

set.seed(700)
pred.precio.X <- blinregpred(modelo$x, theta)
dim(pred.precio.X)
cuantil.pred.precio.X <- apply(pred.precio.X, 2, quantile, c(0.05, 0.95))

 # Probabilidades posteriores

prob.outlier <- bayesresiduals(modelo, theta, k = 2)

 # Graficos

par(mfrow = c(2, 2))
obsv <- 1:length(AlfaroSolano$Precio)
matplot(rbind(obsv,obsv), cuantil.pred.precio.X, type = "l", lty = 1, col = 1,
        xlab = "Observaciones",ylab = "Precio")
points(obsv, AlfaroSolano$Precio, pch = 19, col = "blue")
plot(AlfaroSolano$Area, prob.outlier)
text(AlfaroSolano$Area, prob.outlier, labels = 1:21, pos = 1)
plot(AlfaroSolano$Distancia, prob.outlier)
text(AlfaroSolano$Distancia, prob.outlier, labels = 1:21, pos = 1)
plot(AlfaroSolano$Antiguedad, prob.outlier)
text(AlfaroSolano$Antiguedad, prob.outlier, labels = 1:21, pos = 1)
```
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
# (Ejemplo 21, pregunta 1: el modelo)
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl

# Pregunta 2. Lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(500)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 5000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(4), V, 5000)
print(beta[:6].round(4))
print(sigma[:6].round(4))
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
for a, v, nombre in zip(ax.flat, [*beta[:, 1:].T, sigma**2], ['Area', 'Distancia', 'Antiguedad', 'Varianza']):
    a.hist(v, bins=30, density=True); a.set_title(nombre)
plt.show()

# Pregunta 7: validar el modelo
pred_X = beta @ X.T + sigma[:, None]*rng.standard_normal((5000, len(y)))
print(pred_X.shape)
abajo, arriba = np.quantile(pred_X, [0.05, 0.95], axis=0)
# lo que hace bayesresiduals: probabilidad de que el error pase de k desviaciones
def outlier(k):
    e = (y - X @ b)[:, None]/sigma
    h = np.sqrt((X @ V * X).sum(axis=1))[:, None]
    return (stats.norm.sf((k - e)/h) + stats.norm.cdf((-k - e)/h)).mean(axis=1)
prob = outlier(2)
obsv = np.arange(1, len(y) + 1)
fig, ax = plt.subplots(2, 2, figsize=(9, 7), layout='constrained')
ax[0, 0].vlines(obsv, abajo, arriba); ax[0, 0].plot(obsv, y, 'bo'); ax[0, 0].set_ylabel('Precio')
for a, nombre in zip(ax.flat[1:], ['Area', 'Distancia', 'Antiguedad']):
    a.scatter(d[nombre], prob); a.set_xlabel(nombre)
    for i in range(len(y)): a.annotate(i + 1, (d[nombre][i], prob[i]), fontsize=8)
plt.show()
#> [[53.6974  0.3369  0.5773 -1.1958]
#>  [79.8859  0.2672  1.6058 -4.034 ]
#>  [75.1098  0.2719  2.0172 -3.9636]
#>  [96.6307  0.2565  2.2931 -6.6238]
#>  [66.4015  0.2969 -1.3974 -0.8591]
#>  [56.4455  0.3014 -0.2594 -0.1585]]
#> [13.7625 16.291  11.3919 19.2064 19.5817 13.4377]
#> (5000, 21)
```
:::

> **💡 Pistas**
>
> - «Residuales bayesianos a posteriori» son las probabilidades $p_i$ de `bayesresiduals`.
> - Son 506: pide su promedio.

**Solución**

**Variable:** $y$ = `medv`: valor mediano de las casas (miles de dólares), $y\in\mathbb R$ en el modelo normal; $x_1,\dots,x_{13}$: las otras 13 columnas, en el orden de los datos (`crim`, …, `lstat`). Muestra $\y=(y_1,\dots,y_{506})$, una por tramo censal.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$\begin{gathered}y_i=\beta_0+\beta_1x_{1i}+\cdots\\+\beta_{13}x_{13,i}+\varepsilon_i\end{gathered}$$

:::paso f Paso (c). Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Paso (c). Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Paso (c). A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Paso (c). Distribución posterior conjunta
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
+ Con los datos: $n=506$, $k=13$, así que $n-k-1=492$ y $s^2=22.5179$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: los que imprime `coef(modelo)` en la pregunta 4a.
:::

:::paso n Paso (c). De dónde sale pᵢ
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
+ **Ojo:** la diapositiva escribe $\sqrt{1-h_{ii}}$ en el denominador. La deducción da $\sqrt{h_{ii}}$, y así lo calcula `bayesresiduals`, la función que usa en su código. Conviene consultarlo con el profesor. Aquí la respuesta sí cambia: con la fórmula de la diapositiva la media sería 0.1345 en vez de 0.0485.
:::

:::paso n Paso (c). En R
? el promedio de las 506 probabilidades.
```r
library(MASS)   # cambia: aquí están los datos Boston
modelo <- lm(medv ~ ., x = TRUE, y = TRUE, data = Boston)   # cambia: el punto = todas las demás

RNGkind(sample.kind = "Rejection")
set.seed(6341)   # cambia: la semilla
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 6000)   # cambia: el número de simulaciones

prob.outlier <- bayesresiduals(modelo, theta, k = 2)
mean(prob.outlier)   # cambia: el promedio
2*pnorm(-2)   # cambia: la probabilidad a priori
sum(prob.outlier > 0.5)   # cambia: cuántas pasan de 0.5
#> [1] 0.04846446
#> [1] 0.04550026
#> [1] 24
```
```python
from scipy import stats
import numpy as np
import pandas as pd
d = pd.read_csv('Boston.txt', sep=r'\s+')   # en R: write.table(MASS::Boston, 'Boston.txt', row.names = FALSE)
y = d['medv'].to_numpy()
X = np.column_stack([np.ones(len(d)), d.drop(columns='medv')])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
# lo que hace blinreg: primero sigma, después los coeficientes
rng = np.random.default_rng(6341)
sigma = np.sqrt(gl*s2/rng.chisquare(gl, 6000))
beta = b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, 6000)
# lo que hace bayesresiduals: probabilidad de que el error pase de k desviaciones
def outlier(k):
    e = (y - X @ b)[:, None]/sigma
    h = np.sqrt((X @ V * X).sum(axis=1))[:, None]
    return (stats.norm.sf((k - e)/h) + stats.norm.cdf((-k - e)/h)).mean(axis=1)
prob = outlier(2)
print(prob.mean().round(8))
print((2*stats.norm.cdf(-2)).round(8))   # antes de ver los datos
print((prob > 0.5).sum())
#> 0.04839541
#> 0.04550026
#> 24
```
+ Queda
$$\boxed{\bar p=0.04846}$$
+ Es apenas mayor que la probabilidad a priori, 0.0455, pero el promedio esconde los casos extremos: 24 tramos censales tienen $p_i>0.5$.
+ **Ojo:** el enunciado dice «media de los residuales Bayesiano». Se toma como la media de las $p_i$ porque da un valor de $k$, que solo aparece en ellas; la media de los residuales $\hat\varepsilon_i$ es 0 en un modelo con intercepto.
:::


### 13. Pregunta 4d: posterior marginal de la varianza

> **Enunciado**
>
> El conjunto de datos **Boston** contiene información recopilada por el Servicio del Censo de los Estados Unidos sobre el valor de las viviendas. Las variables consideradas son: `crim` = tasa de criminalidad per cápita por ciudad, `zn` = proporción de tierra residencial zonificada para lotes de más de 25,000 pies cuadrados, `indus` = proporción de acres no comerciales por ciudad, `chas` = variable ficticia de Charles River (1 si el límite de tramo está en el río; 0 en caso contrario), `nox` = concentración de óxidos nítricos (partes por 10 millones), `rm` = número medio de habitaciones por viviendas, `age` = proporción de unidades ocupadas por el propietario construidas antes de 1940, `dis` = distancia ponderada a cinco centros de empleo de Boston, `rad` = índice de accesibilidad a las autopistas, `tax` = tasa de impuesto a la propiedad de valor total por 10,000 dólares, `ptratio` = proporción alumno-docente por ciudad, `black` = $1000(Bk-0.63)^2$ donde Bk es la proporción de negros por ciudad, `lstat` = % de la población de estatus bajo y `medv` = valor mediano de las casas ocupadas por propietarios en 1000 dólares. La variable respuesta es `medv` y el resto son variables predictoras potenciales.
>
> **d.** ¿Cuál es la distribución posterior marginal de la varianza? ¿Cuáles son los valores de sus parámetros?

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Normal multivariada (Gelman), en dimensión d @ \begin{gathered}f(\boldsymbol\beta)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\\\times\exp\left\{-\tfrac12(\boldsymbol\beta-\boldsymbol\mu)^T\Sigma^{-1}(\boldsymbol\beta-\boldsymbol\mu)\right\}\\\boldsymbol\beta\in\mathbb R^d\end{gathered}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\\\sigma^2>0\end{gathered}
```r
 # código del profesor (Ejemplo 21, pregunta 1)
 # Pregunta 1: Distribucion posterior

modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
modelo
```
```python
import numpy as np
import pandas as pd
# Ejemplo 21: mínimos cuadrados
d = pd.read_csv('AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy()
X = np.column_stack([np.ones(len(d)), d[['Area', 'Distancia', 'Antiguedad']]])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(b.round(4))
#> [75.7293  0.2847  0.9182 -3.3766]
```
:::

> **💡 Pistas**
>
> - Se obtiene integrando β en la posterior conjunta.
> - Los parámetros son los grados de libertad $n-k-1$ y la escala $s^2$.
> - $s^2$ es el cuadrado del «Residual standard error» de `summary(modelo)`.

**Solución**

**Variable:** $y$ = `medv`: valor mediano de las casas (miles de dólares), $y\in\mathbb R$ en el modelo normal; $x_1,\dots,x_{13}$: las otras 13 columnas, en el orden de los datos (`crim`, …, `lstat`). Muestra $\y=(y_1,\dots,y_{506})$, una por tramo censal.

**Modelo:** con $\varepsilon_i\sim N(0,\sigma^2)$ independientes

$$\begin{gathered}y_i=\beta_0+\beta_1x_{1i}+\cdots\\+\beta_{13}x_{13,i}+\varepsilon_i\end{gathered}$$

:::paso f Paso (d). Distribución fundamental
? qué distribución tiene cada observación.
+ El modelo dice que $y_i$ es una recta (en varias variables) más un error normal
$$\fu{y_i\mid\boldsymbol\beta,\sigma^2\sim N(\mathbf x_i\boldsymbol\beta,\;\sigma^2)}$$
+ Su densidad
$$\begin{gathered}\fu{f(y_i\mid\boldsymbol\beta,\sigma^2)}\\\fu{=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso v Paso (d). Función de verosimilitud
? juntar las observaciones.
+ Multiplicamos las n densidades
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)}\\\ve{=\prod_{i=1}^n\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y_i-\mathbf x_i\boldsymbol\beta)^2}{2\sigma^2}\right\}}\end{gathered}$$
+ La constante $(2\pi)^{-n/2}$ se tacha porque no tiene parámetros; la suma de cuadrados se escribe con matrices
$$\begin{gathered}\ve{L(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}}\\\ve{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
:::

:::paso a Paso (d). A priori
? lo que se supone antes de ver los datos.
+ La no informativa del curso
$$\ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}$$
:::

:::paso p Paso (d). Distribución posterior conjunta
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
+ Con los datos: $n=506$, $k=13$, así que $n-k-1=492$ y $s^2=22.5179$ (en R, `sum(modelo$residuals^2)/modelo$df.residual`). Los $\hat\beta$ son los de mínimos cuadrados: los que imprime `coef(modelo)` en la pregunta 4a.
:::

:::paso n Paso (d). Los parámetros en R
? grados de libertad y escala.
```r
library(MASS)   # cambia: aquí están los datos Boston
modelo <- lm(medv ~ ., x = TRUE, y = TRUE, data = Boston)   # cambia: el punto = todas las demás
modelo$df.residual   # cambia: n - k - 1
sum(modelo$residuals^2)/modelo$df.residual   # cambia: s2
#> [1] 492
#> [1] 22.51785
```
```python
import numpy as np
import pandas as pd
d = pd.read_csv('Boston.txt', sep=r'\s+')   # en R: write.table(MASS::Boston, 'Boston.txt', row.names = FALSE)
y = d['medv'].to_numpy()
X = np.column_stack([np.ones(len(d)), d.drop(columns='medv')])
V = np.linalg.inv(X.T @ X)
b = V @ X.T @ y                      # mínimos cuadrados, lo que da lm
gl = len(y) - X.shape[1]
s2 = ((y - X @ b)**2).sum()/gl
print(gl)
print(s2.round(5))
#> 492
#> 22.51785
```
+ Queda
$$\boxed{\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(492,\;22.5179)}}$$
:::


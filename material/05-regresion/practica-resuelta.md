# Regresión bayesiana: práctica resuelta

## Práctica Dirigida 5 resuelta

### 1. Pregunta 1a: mínimos cuadrados del peso al nacer

> **Enunciado**
>
> Se realiza un experimento para predecir el peso de un recién nacido (gramos) en función del tiempo de gestación (semanas) y el género (0 = masculino, 1 = femenino), con los datos **PesoBebe**. Se asume $y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$, con $y$ = Peso, $x_1$ = Tiempo, $x_2$ = Género y $\varepsilon_i$ independientes, normales con media cero y varianza $\sigma^2$.
>
> **a.** Estimar el modelo usando mínimos cuadrados ordinarios.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
```r
 # código del profesor (Ejemplo 21, preguntas 1)
 # Pregunta 1: Distribucion posterior

modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
modelo
```
:::

> **💡 Pistas**
>
> - Es el `lm` de su código, con `x = TRUE, y = TRUE` porque `blinreg` usará `modelo$x` y `modelo$y`.
> - Género ya viene como 0 y 1: entra como una variable más.

**Solución**

**Variable:** $y$: peso al nacer (g), $y\in\mathbb R$; $x_1$: semanas de gestación; $x_2$: género (0 niño, 1 niña). Muestra $\y=(y_1,\dots,y_{24})$. El archivo del aula virtual se llama `PasoBebe.txt`.

:::paso n Paso (a). Qué minimiza
? los β que dejan la menor suma de errores al cuadrado.
+ El criterio
$$S(\boldsymbol\beta)=(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)$$
+ Derivamos respecto de β e igualamos a cero
$$-2X^T(\y-X\boldsymbol\beta)=0\;\Rightarrow\;X^TX\boldsymbol\beta=X^T\y$$
+ Despejamos
$$\hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y$$
:::

:::paso n Paso (a). En R
? el modelo estimado.
```r
PasoBebe <- read.table("PasoBebe.txt", header = TRUE)
modelo <- lm(Peso ~ Tiempo + Genero, x = TRUE, y = TRUE, data = PasoBebe)   # cambia: el archivo y las variables
modelo
#> Call:
#> lm(formula = Peso ~ Tiempo + Genero, data = PasoBebe, x = TRUE,
#>     y = TRUE)
#> Coefficients:
#> (Intercept)       Tiempo       Genero
#>  -1610.2825     120.8943    -163.0393
```
+ Queda
$$\boxed{\hat y=-1610.3+120.9\,x_1-163.0\,x_2}$$
+ Cada semana más suma cerca de 121 g; a igual tiempo, las niñas pesan unos 163 g menos.
:::


### 2. Pregunta 1b: posterior simulada y modelo bayesiano del peso

> **Enunciado**
>
> Se realiza un experimento para predecir el peso de un recién nacido (gramos) en función del tiempo de gestación (semanas) y el género (0 = masculino, 1 = femenino), con los datos **PesoBebe**. Se asume $y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$, con $y$ = Peso, $x_1$ = Tiempo, $x_2$ = Género y $\varepsilon_i$ independientes, normales con media cero y varianza $\sigma^2$.
>
> **b.** Simular una muestra de tamaño 5000 de la distribución posterior conjunta de $(\boldsymbol\beta,\sigma^2)$ con una priori proporcional a $\sigma^{-2}$, usando `set.seed(5971)`. Presentar el modelo estimado con los valores simulados.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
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
:::

> **💡 Pistas**
>
> - La posterior se separa en $\sigma^2\mid\underline y$ y $\boldsymbol\beta\mid\sigma^2,\underline y$.
> - `blinreg` simula las dos; `theta$sigma` es la desviación estándar, no la varianza.
> - El modelo estimado sale de la **mediana** de cada columna de `theta$beta`.

**Solución**

**Variable:** $y$: peso al nacer (g), $y\in\mathbb R$; $x_1$: semanas de gestación; $x_2$: género (0 niño, 1 niña). Muestra $\y=(y_1,\dots,y_{24})$. El archivo del aula virtual se llama `PasoBebe.txt`.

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
+ Priori por verosimilitud; las potencias de $\sigma^2$ se juntan
$$\begin{gathered}\po{f(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}}\\\po{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
+ Sumamos y restamos $X\hat{\boldsymbol\beta}$
$$\y-X\boldsymbol\beta=(\y-X\hat{\boldsymbol\beta})-X(\boldsymbol\beta-\hat{\boldsymbol\beta})$$
+ Al elevar al cuadrado, el término cruzado se tacha porque $X^T(\y-X\hat{\boldsymbol\beta})=X^T\y-X^TX\hat{\boldsymbol\beta}=0$
$$\begin{gathered}(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)\\=(n-k-1)s^2+(\boldsymbol\beta-\hat{\boldsymbol\beta})^TX^TX(\boldsymbol\beta-\hat{\boldsymbol\beta})\end{gathered}$$
+ **Condicional:** con $\sigma^2$ fijo solo importa lo que tiene β; es el núcleo de una normal multivariada
$$\begin{gathered}\po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}\\ V_\beta=(X^TX)^{-1}\end{gathered}$$
+ **Marginal:** integramos β. La integral del núcleo normal vale $(2\pi)^{(k+1)/2}(\sigma^2)^{(k+1)/2}|V_\beta|^{1/2}$
$$\begin{gathered}\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}(\sigma^2)^{(k+1)/2}}\\\po{\times\exp\left\{-\frac{(n-k-1)s^2}{2\sigma^2}\right\}}\end{gathered}$$
+ Juntamos los exponentes: queda el núcleo de una ji-cuadrado inversa escalada
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}$$
+ Con los datos: $n=24$, $k=2$, así que $n-k-1=21$ y $s^2=31370.04$. Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(-1610.28,\;120.89,\;-163.04)$.
:::

:::paso p Paso (b). Simular la posterior
? 5000 valores de (β, σ²).
+ Se simula por composición: primero $\sigma^2$ de su marginal y, con ese valor, β de la condicional. Eso hace `blinreg`.
```r
PasoBebe <- read.table("PasoBebe.txt", header = TRUE)
modelo <- lm(Peso ~ Tiempo + Genero, x = TRUE, y = TRUE, data = PasoBebe)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(5971)   # cambia: la semilla
theta <- blinreg(modelo$y, modelo$x, 5000)   # cambia: el número de simulaciones
head(theta$beta, 3)
head(theta$sigma, 3)
#> Call:
#> lm(formula = Peso ~ Tiempo + Genero, data = PasoBebe, x = TRUE,
#>     y = TRUE)
#> Coefficients:
#> (Intercept)       Tiempo       Genero
#>  -1610.2825     120.8943    -163.0393
#>      X(Intercept)  XTiempo    XGenero
#> [1,]    -1951.579 130.3480  -88.51757
#> [2,]    -2176.126 133.6905  -90.74258
#> [3,]    -1215.901 112.0710 -149.75054
#> [1] 183.2494 223.4410 154.6454
```
:::

:::paso n Paso (b). Modelo estimado
? un número para cada coeficiente.
```r
apply(theta$beta, 2, median)
#> X(Intercept)      XTiempo      XGenero
#>   -1603.1038     120.6177    -165.4259
```
+ Queda
$$\boxed{\begin{gathered}\hat y=-1603.1038+120.6177\,x_1\\-165.4259\,x_2\end{gathered}}$$
+ Se parece a mínimos cuadrados porque la priori no informativa no agrega información.
:::


### 3. Pregunta 1c: peso promedio de niños y niñas

> **Enunciado**
>
> Se realiza un experimento para predecir el peso de un recién nacido (gramos) en función del tiempo de gestación (semanas) y el género (0 = masculino, 1 = femenino), con los datos **PesoBebe**. Se asume $y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$, con $y$ = Peso, $x_1$ = Tiempo, $x_2$ = Género y $\varepsilon_i$ independientes, normales con media cero y varianza $\sigma^2$.
>
> **c.** Estimar el peso promedio al nacer de los niños que tuvieron 36 semanas de gestación y el de las niñas que tuvieron 40. (Simulaciones de la parte b.)

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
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
:::

> **💡 Pistas**
>
> - Promedio = $E(y\mid x)=\mathbf x\boldsymbol\beta$: no lleva error. La función es `blinregexpected`.
> - Cada vector empieza con 1 (el intercepto) y sigue el orden del modelo: (1, Tiempo, Género).

**Solución**

**Variable:** $y$: peso al nacer (g), $y\in\mathbb R$; $x_1$: semanas de gestación; $x_2$: género (0 niño, 1 niña). Muestra $\y=(y_1,\dots,y_{24})$. El archivo del aula virtual se llama `PasoBebe.txt`.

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
PasoBebe <- read.table("PasoBebe.txt", header = TRUE)
modelo <- lm(Peso ~ Tiempo + Genero, x = TRUE, y = TRUE, data = PasoBebe)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(5971)   # cambia: la semilla
theta <- blinreg(modelo$y, modelo$x, 5000)   # cambia: el número de simulaciones

xA <- c(1, 36, 0)   # cambia: niño, 36 semanas
xB <- c(1, 40, 1)   # cambia: niña, 40 semanas
X <- rbind(xA, xB)
media.peso <- blinregexpected(X, theta)
apply(media.peso, 2, median)
#> Call:
#> lm(formula = Peso ~ Tiempo + Genero, data = PasoBebe, x = TRUE,
#>     y = TRUE)
#> Coefficients:
#> (Intercept)       Tiempo       Genero
#>  -1610.2825     120.8943    -163.0393
#> [1] 2743.448 3063.292
```
+ Queda
$$\boxed{\begin{gathered}\text{niño 36 sem.: }2743.448\text{ g}\\\text{niña 40 sem.: }3063.292\text{ g}\end{gathered}}$$
:::


### 4. Pregunta 1d: predicción del peso de un bebé

> **Enunciado**
>
> Se realiza un experimento para predecir el peso de un recién nacido (gramos) en función del tiempo de gestación (semanas) y el género (0 = masculino, 1 = femenino), con los datos **PesoBebe**. Se asume $y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$, con $y$ = Peso, $x_1$ = Tiempo, $x_2$ = Género y $\varepsilon_i$ independientes, normales con media cero y varianza $\sigma^2$.
>
> **d.** Estimar el peso al nacer de un niño que tuvo 35 semanas de gestación y el de una niña que tuvo 39. Usar `set.seed(4987)`.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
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
:::

> **💡 Pistas**
>
> - Ahora es **un** bebé, no el promedio: hay que sumar su error. La función es `blinregpred`.
> - La semilla 4987 va justo antes de `blinregpred`; la posterior sigue siendo la de la semilla 5971.

**Solución**

**Variable:** $y$: peso al nacer (g), $y\in\mathbb R$; $x_1$: semanas de gestación; $x_2$: género (0 niño, 1 niña). Muestra $\y=(y_1,\dots,y_{24})$. El archivo del aula virtual se llama `PasoBebe.txt`.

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
+ Priori por verosimilitud; las potencias de $\sigma^2$ se juntan
$$\begin{gathered}\po{f(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}}\\\po{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
+ Sumamos y restamos $X\hat{\boldsymbol\beta}$
$$\y-X\boldsymbol\beta=(\y-X\hat{\boldsymbol\beta})-X(\boldsymbol\beta-\hat{\boldsymbol\beta})$$
+ Al elevar al cuadrado, el término cruzado se tacha porque $X^T(\y-X\hat{\boldsymbol\beta})=X^T\y-X^TX\hat{\boldsymbol\beta}=0$
$$\begin{gathered}(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)\\=(n-k-1)s^2+(\boldsymbol\beta-\hat{\boldsymbol\beta})^TX^TX(\boldsymbol\beta-\hat{\boldsymbol\beta})\end{gathered}$$
+ **Condicional:** con $\sigma^2$ fijo solo importa lo que tiene β; es el núcleo de una normal multivariada
$$\begin{gathered}\po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}\\ V_\beta=(X^TX)^{-1}\end{gathered}$$
+ **Marginal:** integramos β. La integral del núcleo normal vale $(2\pi)^{(k+1)/2}(\sigma^2)^{(k+1)/2}|V_\beta|^{1/2}$
$$\begin{gathered}\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}(\sigma^2)^{(k+1)/2}}\\\po{\times\exp\left\{-\frac{(n-k-1)s^2}{2\sigma^2}\right\}}\end{gathered}$$
+ Juntamos los exponentes: queda el núcleo de una ji-cuadrado inversa escalada
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}$$
+ Con los datos: $n=24$, $k=2$, así que $n-k-1=21$ y $s^2=31370.04$. Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(-1610.28,\;120.89,\;-163.04)$.
:::

:::paso r Paso (d). Distribución predictiva posterior
? la distribución de una observación nueva ỹ con variables x̃.
+ Partimos de la definición
$$\begin{gathered}\pr{f(\tilde y\mid\y)=}\\\pr{\iint f(\tilde y\mid\boldsymbol\beta,\sigma^2)\,f(\boldsymbol\beta,\sigma^2\mid\y)\,d\boldsymbol\beta\,d\sigma^2}\end{gathered}$$
+ Primero se integra β. Como $\tilde y=\tilde{\mathbf x}\boldsymbol\beta+\tilde\varepsilon$ es suma de dos normales independientes dado $\sigma^2$, sus medias y varianzas se suman
$$\pr{\tilde y\mid\sigma^2,\y\sim N\big(\tilde{\mathbf x}\hat{\boldsymbol\beta},\;\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)}$$
+ Con los datos, para cada caso: $\tilde{\mathbf x}=(1,35,0)$ y $(1,39,1)$
$$\begin{gathered}\pr{f(\tilde y\mid\y)=\int_0^\infty N\big(\tilde y\mid\tilde{\mathbf x}\hat{\boldsymbol\beta},}\\\pr{\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)\,f(\sigma^2\mid\y)\,d\sigma^2}\end{gathered}$$
+ La integral en $\sigma^2$ no se hace a mano: se **simula**. Para cada uno de los 5000 valores $(\boldsymbol\beta,\sigma)$ de la posterior, `blinregpred` genera un $\tilde y$.
:::

:::paso r Paso (d). En R
? la mediana de los pesos simulados.
```r
PasoBebe <- read.table("PasoBebe.txt", header = TRUE)
modelo <- lm(Peso ~ Tiempo + Genero, x = TRUE, y = TRUE, data = PasoBebe)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(5971)   # cambia: la semilla
theta <- blinreg(modelo$y, modelo$x, 5000)   # cambia: el número de simulaciones

X <- rbind(c(1, 35, 0), c(1, 39, 1))   # cambia: los dos bebés
set.seed(4987)   # cambia: la semilla
pred.peso <- blinregpred(X, theta)
apply(pred.peso, 2, median)
#> Call:
#> lm(formula = Peso ~ Tiempo + Genero, data = PasoBebe, x = TRUE,
#>     y = TRUE)
#> Coefficients:
#> (Intercept)       Tiempo       Genero
#>  -1610.2825     120.8943    -163.0393
#> [1] 2615.231 2942.815
```
+ Queda
$$\boxed{\begin{gathered}\tilde y_{\text{niño, 35}}=2615.231\text{ g}\\\tilde y_{\text{niña, 39}}=2942.815\text{ g}\end{gathered}}$$
:::


### 5. Pregunta 1e: probabilidad de outlier de cada bebé

> **Enunciado**
>
> Se realiza un experimento para predecir el peso de un recién nacido (gramos) en función del tiempo de gestación (semanas) y el género (0 = masculino, 1 = femenino), con los datos **PesoBebe**. Se asume $y_i=\beta_0+\beta_1x_{1i}+\beta_2x_{2i}+\varepsilon_i$, con $y$ = Peso, $x_1$ = Tiempo, $x_2$ = Género y $\varepsilon_i$ independientes, normales con media cero y varianza $\sigma^2$.
>
> **e.** Graficar la probabilidad posterior de que cada observación sea outlier contra la variable predictora cuantitativa, con $k=1.5$. Identificar los valores de las predictoras con los que se obtiene la mayor probabilidad.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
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
:::

> **💡 Pistas**
>
> - La predictora cuantitativa es el tiempo; el género es 0/1.
> - `bayesresiduals(modelo, theta, k)` devuelve una probabilidad por observación.
> - Compara con la probabilidad a priori $2\Phi(-1.5)$.

**Solución**

**Variable:** $y$: peso al nacer (g), $y\in\mathbb R$; $x_1$: semanas de gestación; $x_2$: género (0 niño, 1 niña). Muestra $\y=(y_1,\dots,y_{24})$. El archivo del aula virtual se llama `PasoBebe.txt`.

:::paso n Paso (e). De dónde sale pᵢ
? la probabilidad posterior de que el error sea grande. Las z se deducen.
+ El error de la observación i es $\varepsilon_i=y_i-\mathbf x_i\boldsymbol\beta$. Con $\sigma^2$ fijo y $\boldsymbol\beta\mid\sigma^2,\y$ normal
$$\begin{gathered}\varepsilon_i\mid\sigma^2,\y\sim N\big(\hat\varepsilon_i,\;\sigma^2h_{ii}\big)\\\hat\varepsilon_i=y_i-\mathbf x_i\hat{\boldsymbol\beta},\quad h_{ii}=\mathbf x_iV_\beta\mathbf x_i^T\end{gathered}$$
+ Es outlier si cae a más de $k\sigma$ de cero: son dos colas. Estandarizamos restando $\hat\varepsilon_i$ y dividiendo entre $\sigma\sqrt{h_{ii}}$
$$\Pr(|\varepsilon_i|>k\sigma\mid\sigma^2,\y)=1-\Phi(z_1)+\Phi(z_2)$$
+ Donde
$$z_1=\frac{k-\hat\varepsilon_i/\sigma}{\sqrt{h_{ii}}},\qquad z_2=\frac{-k-\hat\varepsilon_i/\sigma}{\sqrt{h_{ii}}}$$
+ Falta promediar sobre $\sigma^2$, y eso se hace con los valores simulados
$$p_i=\int\big(1-\Phi(z_1)+\Phi(z_2)\big)f(\sigma^2\mid\y)\,d\sigma^2$$
+ **Ojo:** la diapositiva escribe $\sqrt{1-h_{ii}}$ en el denominador. La deducción da $\sqrt{h_{ii}}$, y así lo calcula `bayesresiduals`, la función que usa en su código. Conviene consultarlo con el profesor.
:::

:::paso n Paso (e). En R
? las 24 probabilidades y su gráfico.
```r
PasoBebe <- read.table("PasoBebe.txt", header = TRUE)
modelo <- lm(Peso ~ Tiempo + Genero, x = TRUE, y = TRUE, data = PasoBebe)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(5971)   # cambia: la semilla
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
#>  -1610.2825     120.8943    -163.0393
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
+ ![Probabilidad posterior de ser outlier según las semanas de gestación](diagramas/outliers-bebe.svg)
+ Queda: la observación 4, con $p_4\approx0.638$ frente a 0.134 a priori
$$\boxed{x_1=35\text{ semanas},\qquad x_2=0\text{ (niño)}}$$
+ Pesó 2925 g, bastante más de lo que se espera para 35 semanas (cerca de 2620 g).
:::


### 6. Pregunta 2a: modelo bayesiano del consumo de cerveza

> **Enunciado**
>
> Se quiere estimar el consumo de cerveza (litros por persona por semana) en verano en función del precio por litro (soles), el ingreso mensual (soles) y la temperatura (°F), con regresión lineal múltiple bayesiana y la priori no informativa de clase. Datos **ConsumoCerveza**. Presentar todos los decimales.
>
> **a.** Estimar y presentar el modelo con una muestra de tamaño 8000 de la posterior conjunta de $(\boldsymbol\beta,\sigma^2)$. Usar `set.seed(9302)`.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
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
:::

> **💡 Pistas**
>
> - Mismo camino que en la práctica 1b.
> - El coeficiente del ingreso es muy pequeño porque el ingreso está en soles: no lo redondees a cero.

**Solución**

**Variable:** $y$: litros por persona por semana; $x_1$: precio (soles/litro); $x_2$: ingreso mensual (soles); $x_3$: temperatura (°F). Muestra $\y=(y_1,\dots,y_{10})$.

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
+ Priori por verosimilitud; las potencias de $\sigma^2$ se juntan
$$\begin{gathered}\po{f(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}}\\\po{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
+ Sumamos y restamos $X\hat{\boldsymbol\beta}$
$$\y-X\boldsymbol\beta=(\y-X\hat{\boldsymbol\beta})-X(\boldsymbol\beta-\hat{\boldsymbol\beta})$$
+ Al elevar al cuadrado, el término cruzado se tacha porque $X^T(\y-X\hat{\boldsymbol\beta})=X^T\y-X^TX\hat{\boldsymbol\beta}=0$
$$\begin{gathered}(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)\\=(n-k-1)s^2+(\boldsymbol\beta-\hat{\boldsymbol\beta})^TX^TX(\boldsymbol\beta-\hat{\boldsymbol\beta})\end{gathered}$$
+ **Condicional:** con $\sigma^2$ fijo solo importa lo que tiene β; es el núcleo de una normal multivariada
$$\begin{gathered}\po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}\\ V_\beta=(X^TX)^{-1}\end{gathered}$$
+ **Marginal:** integramos β. La integral del núcleo normal vale $(2\pi)^{(k+1)/2}(\sigma^2)^{(k+1)/2}|V_\beta|^{1/2}$
$$\begin{gathered}\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}(\sigma^2)^{(k+1)/2}}\\\po{\times\exp\left\{-\frac{(n-k-1)s^2}{2\sigma^2}\right\}}\end{gathered}$$
+ Juntamos los exponentes: queda el núcleo de una ji-cuadrado inversa escalada
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}$$
+ Con los datos: $n=10$, $k=3$, así que $n-k-1=6$ y $s^2=0.0000733$. Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(0.6358,\;-0.3419,\;0.0000187,\;0.002144)$.
:::

:::paso p Paso (a). Simular la posterior
? 8000 valores de (β, σ²).
```r
ConsumoCerveza <- read.table("ConsumoCerveza.txt", header = TRUE)
modelo <- lm(Consumo ~ Precio + Ingreso + Temperatura, x = TRUE, y = TRUE, data = ConsumoCerveza)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(9302)   # cambia: la semilla
theta <- blinreg(modelo$y, modelo$x, 8000)   # cambia: el número de simulaciones
head(theta$beta, 3)
head(theta$sigma, 3)
#> Call:
#> lm(formula = Consumo ~ Precio + Ingreso + Temperatura, data = ConsumoCerveza,
#>     x = TRUE, y = TRUE)
#> Coefficients:
#>   (Intercept)         Precio        Ingreso    Temperatura
#>  6.357983e-01  -3.418664e-01   1.869315e-05   2.143812e-03
#>      X(Intercept)    XPrecio      XIngreso XTemperatura
#> [1,]    0.8790909 -0.3164862 -6.781705e-05  0.002737632
#> [2,]    1.2985527 -0.5405648 -8.651044e-05  0.001879869
#> [3,]   -0.2716724 -0.1212225  1.861752e-04  0.002274405
#> [1] 0.008194105 0.010485147 0.010060711
```
:::

:::paso n Paso (a). Modelo estimado
? la mediana de cada coeficiente, con todos sus decimales.
```r
coef.bayes <- apply(theta$beta, 2, median)
print(format(coef.bayes, digits = 7, scientific = FALSE), quote = FALSE)
#>   X(Intercept)        XPrecio       XIngreso   XTemperatura
#>  0.64093702915 -0.34261405512  0.00001812497  0.00214532039
```
+ Queda
$$\boxed{\begin{gathered}\hat y=0.6409370-0.3426141\,x_1\\+0.00001812497\,x_2+0.002145320\,x_3\end{gathered}}$$
+ A más precio, menos consumo; a más ingreso y más calor, más consumo.
:::


### 7. Pregunta 2b: predicción del consumo de una persona

> **Enunciado**
>
> Se quiere estimar el consumo de cerveza (litros por persona por semana) en verano en función del precio por litro (soles), el ingreso mensual (soles) y la temperatura (°F), con regresión lineal múltiple bayesiana y la priori no informativa de clase. Datos **ConsumoCerveza**. Presentar todos los decimales.
>
> **b.** Estimar el consumo semanal de una persona con ingreso de 3500 soles, cuando el precio es 1.35 soles por litro y la temperatura 60 °F. Usar `set.seed(6471)`.
>
> Respuesta: 0.3685159

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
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
:::

> **💡 Pistas**
>
> - Es **una** persona: predictiva, `blinregpred`.
> - Cuidado con el orden del vector: (1, precio, ingreso, temperatura). El enunciado menciona primero el ingreso.

**Solución**

**Variable:** $y$: litros por persona por semana; $x_1$: precio (soles/litro); $x_2$: ingreso mensual (soles); $x_3$: temperatura (°F). Muestra $\y=(y_1,\dots,y_{10})$.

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
+ Priori por verosimilitud; las potencias de $\sigma^2$ se juntan
$$\begin{gathered}\po{f(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}}\\\po{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
+ Sumamos y restamos $X\hat{\boldsymbol\beta}$
$$\y-X\boldsymbol\beta=(\y-X\hat{\boldsymbol\beta})-X(\boldsymbol\beta-\hat{\boldsymbol\beta})$$
+ Al elevar al cuadrado, el término cruzado se tacha porque $X^T(\y-X\hat{\boldsymbol\beta})=X^T\y-X^TX\hat{\boldsymbol\beta}=0$
$$\begin{gathered}(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)\\=(n-k-1)s^2+(\boldsymbol\beta-\hat{\boldsymbol\beta})^TX^TX(\boldsymbol\beta-\hat{\boldsymbol\beta})\end{gathered}$$
+ **Condicional:** con $\sigma^2$ fijo solo importa lo que tiene β; es el núcleo de una normal multivariada
$$\begin{gathered}\po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}\\ V_\beta=(X^TX)^{-1}\end{gathered}$$
+ **Marginal:** integramos β. La integral del núcleo normal vale $(2\pi)^{(k+1)/2}(\sigma^2)^{(k+1)/2}|V_\beta|^{1/2}$
$$\begin{gathered}\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}(\sigma^2)^{(k+1)/2}}\\\po{\times\exp\left\{-\frac{(n-k-1)s^2}{2\sigma^2}\right\}}\end{gathered}$$
+ Juntamos los exponentes: queda el núcleo de una ji-cuadrado inversa escalada
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}$$
+ Con los datos: $n=10$, $k=3$, así que $n-k-1=6$ y $s^2=0.0000733$. Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(0.6358,\;-0.3419,\;0.0000187,\;0.002144)$.
:::

:::paso r Paso (b). Distribución predictiva posterior
? la distribución de una observación nueva ỹ con variables x̃.
+ Partimos de la definición
$$\begin{gathered}\pr{f(\tilde y\mid\y)=}\\\pr{\iint f(\tilde y\mid\boldsymbol\beta,\sigma^2)\,f(\boldsymbol\beta,\sigma^2\mid\y)\,d\boldsymbol\beta\,d\sigma^2}\end{gathered}$$
+ Primero se integra β. Como $\tilde y=\tilde{\mathbf x}\boldsymbol\beta+\tilde\varepsilon$ es suma de dos normales independientes dado $\sigma^2$, sus medias y varianzas se suman
$$\pr{\tilde y\mid\sigma^2,\y\sim N\big(\tilde{\mathbf x}\hat{\boldsymbol\beta},\;\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)}$$
+ Con los datos, para cada caso: $\tilde{\mathbf x}=(1,\;1.35,\;3500,\;60)$
$$\begin{gathered}\pr{f(\tilde y\mid\y)=\int_0^\infty N\big(\tilde y\mid\tilde{\mathbf x}\hat{\boldsymbol\beta},}\\\pr{\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)\,f(\sigma^2\mid\y)\,d\sigma^2}\end{gathered}$$
+ La integral en $\sigma^2$ no se hace a mano: se **simula**. Para cada uno de los 8000 valores $(\boldsymbol\beta,\sigma)$ de la posterior, `blinregpred` genera un $\tilde y$.
:::

:::paso r Paso (b). En R
? la mediana de los consumos simulados.
```r
ConsumoCerveza <- read.table("ConsumoCerveza.txt", header = TRUE)
modelo <- lm(Consumo ~ Precio + Ingreso + Temperatura, x = TRUE, y = TRUE, data = ConsumoCerveza)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(9302)   # cambia: la semilla
theta <- blinreg(modelo$y, modelo$x, 8000)   # cambia: el número de simulaciones

X <- rbind(c(1, 1.35, 3500, 60))   # cambia: precio, ingreso, temperatura
set.seed(6471)   # cambia: la semilla
pred.consumo <- blinregpred(X, theta)
apply(pred.consumo, 2, median)
#> Call:
#> lm(formula = Consumo ~ Precio + Ingreso + Temperatura, data = ConsumoCerveza,
#>     x = TRUE, y = TRUE)
#> Coefficients:
#>   (Intercept)         Precio        Ingreso    Temperatura
#>  6.357983e-01  -3.418664e-01   1.869315e-05   2.143812e-03
#> [1] 0.3685159
```
+ Queda
$$\boxed{\tilde y=0.3685159\text{ litros por semana}}$$
:::


### 8. Pregunta 3a: modelo bayesiano de la resistencia del cable

> **Enunciado**
>
> Se evalúa el efecto de la fuerza (g), la potencia (mW), la temperatura (°C) y el tiempo (años) sobre la resistencia de un cable (gm), con los datos **ResistenciaCable**. Presentar todos los decimales.
>
> **a.** Presentar el modelo con una muestra de tamaño 8000 de la posterior conjunta de $(\boldsymbol\beta,\sigma^2)$, priori no informativa. Usar `set.seed(7543)`.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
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
:::

> **💡 Pistas**
>
> - Ojo con el orden: en la fórmula van Fuerza, Potencia, Temperatura y Tiempo.
> - Si tus decimales no salen iguales, revisa que la semilla esté justo antes de `blinreg` y que sean 8000.

**Solución**

**Variable:** $y$: resistencia del cable; $x_1$: fuerza; $x_2$: potencia; $x_3$: temperatura; $x_4$: tiempo. Muestra $\y=(y_1,\dots,y_{30})$.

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
+ Priori por verosimilitud; las potencias de $\sigma^2$ se juntan
$$\begin{gathered}\po{f(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}}\\\po{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
+ Sumamos y restamos $X\hat{\boldsymbol\beta}$
$$\y-X\boldsymbol\beta=(\y-X\hat{\boldsymbol\beta})-X(\boldsymbol\beta-\hat{\boldsymbol\beta})$$
+ Al elevar al cuadrado, el término cruzado se tacha porque $X^T(\y-X\hat{\boldsymbol\beta})=X^T\y-X^TX\hat{\boldsymbol\beta}=0$
$$\begin{gathered}(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)\\=(n-k-1)s^2+(\boldsymbol\beta-\hat{\boldsymbol\beta})^TX^TX(\boldsymbol\beta-\hat{\boldsymbol\beta})\end{gathered}$$
+ **Condicional:** con $\sigma^2$ fijo solo importa lo que tiene β; es el núcleo de una normal multivariada
$$\begin{gathered}\po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}\\ V_\beta=(X^TX)^{-1}\end{gathered}$$
+ **Marginal:** integramos β. La integral del núcleo normal vale $(2\pi)^{(k+1)/2}(\sigma^2)^{(k+1)/2}|V_\beta|^{1/2}$
$$\begin{gathered}\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}(\sigma^2)^{(k+1)/2}}\\\po{\times\exp\left\{-\frac{(n-k-1)s^2}{2\sigma^2}\right\}}\end{gathered}$$
+ Juntamos los exponentes: queda el núcleo de una ji-cuadrado inversa escalada
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}$$
+ Con los datos: $n=30$, $k=4$, así que $n-k-1=25$ y $s^2=26.6047$. Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(-37.4767,\;0.2117,\;0.4983,\;0.1297,\;0.2583)$.
:::

:::paso p Paso (a). Simular la posterior
? 8000 valores de (β, σ²).
```r
ResistenciaCable <- read.table("ResistenciaCable.txt", header = TRUE)
modelo <- lm(Resistencia ~ Fuerza + Potencia + Temperatura + Tiempo, x = TRUE, y = TRUE, data = ResistenciaCable)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(7543)   # cambia: la semilla
theta <- blinreg(modelo$y, modelo$x, 8000)   # cambia: el número de simulaciones
head(theta$beta, 3)
head(theta$sigma, 3)
#> Call:
#> lm(formula = Resistencia ~ Fuerza + Potencia + Temperatura +
#>     Tiempo, data = ResistenciaCable, x = TRUE, y = TRUE)
#> Coefficients:
#> (Intercept)       Fuerza     Potencia  Temperatura       Tiempo
#> -37.4766667    0.2116667    0.4983333    0.1296667    0.2583333
#>      X(Intercept)   XFuerza XPotencia XTemperatura   XTiempo
#> [1,]    -29.63812 0.1339946 0.3636651   0.14683532 0.3560304
#> [2,]    -47.54709 0.4149138 0.5253422   0.09960825 0.5919994
#> [3,]    -34.56327 0.2078064 0.4391435   0.13087222 0.2898100
#> [1] 4.566734 4.838027 5.318818
```
:::

:::paso n Paso (a). Modelo estimado
? la mediana de cada coeficiente.
```r
coef.bayes <- apply(theta$beta, 2, median)
print(coef.bayes, digits = 9)
#>  X(Intercept)       XFuerza     XPotencia  XTemperatura       XTiempo
#> -37.492937015   0.210712255   0.497367898   0.129362324   0.255904279
```
+ Queda
$$\boxed{\begin{gathered}\hat y=-37.4929370\\+0.2107123\,x_1+0.4973679\,x_2\\+0.1293623\,x_3+0.2559043\,x_4\end{gathered}}$$
+ En una foto del curso aparece $-37.2775931+0.2067827x_1+\dots$: esa respuesta tiene 0 puntos y no sale con esta semilla.
:::


### 9. Pregunta 3b: predicción de la resistencia de un cable

> **Enunciado**
>
> Se evalúa el efecto de la fuerza (g), la potencia (mW), la temperatura (°C) y el tiempo (años) sobre la resistencia de un cable (gm), con los datos **ResistenciaCable**. Presentar todos los decimales.
>
> **b.** Estimar la resistencia de un cable sometido a 32 g de fuerza, 70 mW de potencia, 200 °C y 18 años. Usar `set.seed(8291)`.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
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
:::

> **💡 Pistas**
>
> - «Un cable» es una observación nueva: `blinregpred`.
> - El vector es (1, 32, 70, 200, 18).

**Solución**

**Variable:** $y$: resistencia del cable; $x_1$: fuerza; $x_2$: potencia; $x_3$: temperatura; $x_4$: tiempo. Muestra $\y=(y_1,\dots,y_{30})$.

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
+ Priori por verosimilitud; las potencias de $\sigma^2$ se juntan
$$\begin{gathered}\po{f(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}}\\\po{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
+ Sumamos y restamos $X\hat{\boldsymbol\beta}$
$$\y-X\boldsymbol\beta=(\y-X\hat{\boldsymbol\beta})-X(\boldsymbol\beta-\hat{\boldsymbol\beta})$$
+ Al elevar al cuadrado, el término cruzado se tacha porque $X^T(\y-X\hat{\boldsymbol\beta})=X^T\y-X^TX\hat{\boldsymbol\beta}=0$
$$\begin{gathered}(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)\\=(n-k-1)s^2+(\boldsymbol\beta-\hat{\boldsymbol\beta})^TX^TX(\boldsymbol\beta-\hat{\boldsymbol\beta})\end{gathered}$$
+ **Condicional:** con $\sigma^2$ fijo solo importa lo que tiene β; es el núcleo de una normal multivariada
$$\begin{gathered}\po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}\\ V_\beta=(X^TX)^{-1}\end{gathered}$$
+ **Marginal:** integramos β. La integral del núcleo normal vale $(2\pi)^{(k+1)/2}(\sigma^2)^{(k+1)/2}|V_\beta|^{1/2}$
$$\begin{gathered}\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}(\sigma^2)^{(k+1)/2}}\\\po{\times\exp\left\{-\frac{(n-k-1)s^2}{2\sigma^2}\right\}}\end{gathered}$$
+ Juntamos los exponentes: queda el núcleo de una ji-cuadrado inversa escalada
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}$$
+ Con los datos: $n=30$, $k=4$, así que $n-k-1=25$ y $s^2=26.6047$. Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(-37.4767,\;0.2117,\;0.4983,\;0.1297,\;0.2583)$.
:::

:::paso r Paso (b). Distribución predictiva posterior
? la distribución de una observación nueva ỹ con variables x̃.
+ Partimos de la definición
$$\begin{gathered}\pr{f(\tilde y\mid\y)=}\\\pr{\iint f(\tilde y\mid\boldsymbol\beta,\sigma^2)\,f(\boldsymbol\beta,\sigma^2\mid\y)\,d\boldsymbol\beta\,d\sigma^2}\end{gathered}$$
+ Primero se integra β. Como $\tilde y=\tilde{\mathbf x}\boldsymbol\beta+\tilde\varepsilon$ es suma de dos normales independientes dado $\sigma^2$, sus medias y varianzas se suman
$$\pr{\tilde y\mid\sigma^2,\y\sim N\big(\tilde{\mathbf x}\hat{\boldsymbol\beta},\;\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)}$$
+ Con los datos, para cada caso: $\tilde{\mathbf x}=(1,\;32,\;70,\;200,\;18)$
$$\begin{gathered}\pr{f(\tilde y\mid\y)=\int_0^\infty N\big(\tilde y\mid\tilde{\mathbf x}\hat{\boldsymbol\beta},}\\\pr{\sigma^2(1+\tilde{\mathbf x}V_\beta\tilde{\mathbf x}^T)\big)\,f(\sigma^2\mid\y)\,d\sigma^2}\end{gathered}$$
+ La integral en $\sigma^2$ no se hace a mano: se **simula**. Para cada uno de los 8000 valores $(\boldsymbol\beta,\sigma)$ de la posterior, `blinregpred` genera un $\tilde y$.
:::

:::paso r Paso (b). En R
? la mediana de las resistencias simuladas.
```r
ResistenciaCable <- read.table("ResistenciaCable.txt", header = TRUE)
modelo <- lm(Resistencia ~ Fuerza + Potencia + Temperatura + Tiempo, x = TRUE, y = TRUE, data = ResistenciaCable)   # cambia: el archivo y las variables
modelo

RNGkind(sample.kind = "Rejection")
set.seed(7543)   # cambia: la semilla
theta <- blinreg(modelo$y, modelo$x, 8000)   # cambia: el número de simulaciones

X <- rbind(c(1, 32, 70, 200, 18))   # cambia: el cable
set.seed(8291)   # cambia: la semilla
pred.resistencia <- blinregpred(X, theta)
apply(pred.resistencia, 2, median)
#> Call:
#> lm(formula = Resistencia ~ Fuerza + Potencia + Temperatura +
#>     Tiempo, data = ResistenciaCable, x = TRUE, y = TRUE)
#> Coefficients:
#> (Intercept)       Fuerza     Potencia  Temperatura       Tiempo
#> -37.4766667    0.2116667    0.4983333    0.1296667    0.2583333
#> [1] 34.67779
```
+ Queda
$$\boxed{\tilde y=34.67779}$$
:::


### 10. Pregunta 4a: regresión bayesiana con los datos Boston

> **Enunciado**
>
> El conjunto **Boston** tiene información del censo de Estados Unidos sobre el valor de las viviendas. La respuesta es `medv` (valor mediano de las casas, en miles de dólares) y las predictoras potenciales son `crim`, `zn`, `indus`, `chas`, `nox`, `rm`, `age`, `dis`, `rad`, `tax`, `ptratio`, `black` y `lstat`.
>
> **a.** Obtener y presentar el modelo de regresión bayesiano con la priori no informativa. Usar 6000 iteraciones y `set.seed(6341)`.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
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
:::

> **💡 Pistas**
>
> - `medv ~ .` usa todas las demás columnas como predictoras.
> - Los datos vienen en el paquete `MASS`.

**Solución**

**Variable:** $y$ = `medv` (miles de dólares); las 13 predictoras son las demás columnas. $n=506$ tramos censales.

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
+ Priori por verosimilitud; las potencias de $\sigma^2$ se juntan
$$\begin{gathered}\po{f(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}}\\\po{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
+ Sumamos y restamos $X\hat{\boldsymbol\beta}$
$$\y-X\boldsymbol\beta=(\y-X\hat{\boldsymbol\beta})-X(\boldsymbol\beta-\hat{\boldsymbol\beta})$$
+ Al elevar al cuadrado, el término cruzado se tacha porque $X^T(\y-X\hat{\boldsymbol\beta})=X^T\y-X^TX\hat{\boldsymbol\beta}=0$
$$\begin{gathered}(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)\\=(n-k-1)s^2+(\boldsymbol\beta-\hat{\boldsymbol\beta})^TX^TX(\boldsymbol\beta-\hat{\boldsymbol\beta})\end{gathered}$$
+ **Condicional:** con $\sigma^2$ fijo solo importa lo que tiene β; es el núcleo de una normal multivariada
$$\begin{gathered}\po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}\\ V_\beta=(X^TX)^{-1}\end{gathered}$$
+ **Marginal:** integramos β. La integral del núcleo normal vale $(2\pi)^{(k+1)/2}(\sigma^2)^{(k+1)/2}|V_\beta|^{1/2}$
$$\begin{gathered}\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}(\sigma^2)^{(k+1)/2}}\\\po{\times\exp\left\{-\frac{(n-k-1)s^2}{2\sigma^2}\right\}}\end{gathered}$$
+ Juntamos los exponentes: queda el núcleo de una ji-cuadrado inversa escalada
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}$$
+ Con los datos: $n=506$, $k=13$, así que $n-k-1=492$ y $s^2=22.5179$. Los $\hat\beta$ son los de mínimos cuadrados: los de la primera salida de R.
:::

:::paso p Paso (a). Simular la posterior
? 6000 valores de (β, σ²).
```r
library(MASS)   # aquí están los datos Boston
modelo <- lm(medv ~ ., x = TRUE, y = TRUE, data = Boston)   # cambia: el punto = todas las demás
round(coef(modelo), 6)

RNGkind(sample.kind = "Rejection")
set.seed(6341)   # cambia: la semilla
theta <- blinreg(modelo$y, modelo$x, 6000)   # cambia: el número de simulaciones
#> (Intercept)        crim          zn       indus        chas         nox
#>   36.459488   -0.108011    0.046420    0.020559    2.686734  -17.766611
#>          rm         age         dis         rad         tax     ptratio
#>    3.809865    0.000692   -1.475567    0.306049   -0.012335   -0.952747
#>       black       lstat
#>    0.009312   -0.524758
```
:::

:::paso n Paso (a). Modelo estimado
? la mediana de cada uno de los 14 coeficientes.
```r
coef.bayes <- apply(theta$beta, 2, median)
round(coef.bayes, 6)
#> X(Intercept)        Xcrim          Xzn       Xindus        Xchas         Xnox
#>    36.374447    -0.107725     0.046481     0.019492     2.682172   -17.704898
#>          Xrm         Xage         Xdis         Xrad         Xtax     Xptratio
#>     3.801248     0.000562    -1.477094     0.307892    -0.012374    -0.948506
#>       Xblack       Xlstat
#>     0.009337    -0.524724
```
+ Queda
$$\boxed{\begin{aligned}\widehat{medv}=\;&36.374447\\&-0.107725\,crim\\&+0.046481\,zn\\&+0.019492\,indus\\&+2.682172\,chas\\&-17.704898\,nox\\&+3.801248\,rm\\&+0.000562\,age\\&-1.477094\,dis\\&+0.307892\,rad\\&-0.012374\,tax\\&-0.948506\,ptratio\\&+0.009337\,black\\&-0.524724\,lstat\end{aligned}}$$
:::


### 11. Pregunta 4b: norma L1 de los coeficientes

> **Enunciado**
>
> El conjunto **Boston** tiene información del censo de Estados Unidos sobre el valor de las viviendas. La respuesta es `medv` (valor mediano de las casas, en miles de dólares) y las predictoras potenciales son `crim`, `zn`, `indus`, `chas`, `nox`, `rm`, `age`, `dis`, `rad`, `tax`, `ptratio`, `black` y `lstat`.
>
> **b.** Estimar la norma $\mathcal L_1=\sum_{i=1}^p|\beta_i|$ con los resultados de la parte a.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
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
:::

> **💡 Pistas**
>
> - La suma empieza en $i=1$: el intercepto $\beta_0$ no entra.
> - Toma las medianas, sus valores absolutos y súmalos.

**Solución**

**Variable:** $y$ = `medv` (miles de dólares); las 13 predictoras son las demás columnas. $n=506$ tramos censales.

:::paso n Paso (b). Qué hay que sumar
? los 13 coeficientes en valor absoluto.
+ La norma, sin el intercepto
$$\mathcal L_1=\sum_{i=1}^{13}|\beta_i|$$
+ Se estima reemplazando cada $\beta_i$ por su mediana posterior.
```r
library(MASS)   # aquí están los datos Boston
modelo <- lm(medv ~ ., x = TRUE, y = TRUE, data = Boston)   # cambia: el punto = todas las demás

RNGkind(sample.kind = "Rejection")
set.seed(6341)   # cambia: la semilla
theta <- blinreg(modelo$y, modelo$x, 6000)   # cambia: el número de simulaciones

coef.bayes <- apply(theta$beta, 2, median)
sum(abs(coef.bayes[-1]))   # [-1] quita el intercepto
#> [1] 27.64251
```
+ Queda
$$\boxed{\widehat{\mathcal L_1}=27.64251}$$
+ Otra forma válida es calcular $\mathcal L_1$ en cada una de las 6000 simulaciones y tomar la mediana (da 27.69). La primera usa «el modelo obtenido», como pide el enunciado.
:::


### 12. Pregunta 4c: media de las probabilidades de outlier

> **Enunciado**
>
> El conjunto **Boston** tiene información del censo de Estados Unidos sobre el valor de las viviendas. La respuesta es `medv` (valor mediano de las casas, en miles de dólares) y las predictoras potenciales son `crim`, `zn`, `indus`, `chas`, `nox`, `rm`, `age`, `dis`, `rad`, `tax`, `ptratio`, `black` y `lstat`.
>
> **c.** Hallar la media de los residuales bayesianos a posteriori usando $k=2$.

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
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
:::

> **💡 Pistas**
>
> - «Residuales bayesianos a posteriori» son las probabilidades $p_i$ de `bayesresiduals`.
> - Son 506: pide su promedio.

**Solución**

**Variable:** $y$ = `medv` (miles de dólares); las 13 predictoras son las demás columnas. $n=506$ tramos censales.

:::paso n Paso (c). De dónde sale pᵢ
? la probabilidad posterior de que el error sea grande. Las z se deducen.
+ El error de la observación i es $\varepsilon_i=y_i-\mathbf x_i\boldsymbol\beta$. Con $\sigma^2$ fijo y $\boldsymbol\beta\mid\sigma^2,\y$ normal
$$\begin{gathered}\varepsilon_i\mid\sigma^2,\y\sim N\big(\hat\varepsilon_i,\;\sigma^2h_{ii}\big)\\\hat\varepsilon_i=y_i-\mathbf x_i\hat{\boldsymbol\beta},\quad h_{ii}=\mathbf x_iV_\beta\mathbf x_i^T\end{gathered}$$
+ Es outlier si cae a más de $k\sigma$ de cero: son dos colas. Estandarizamos restando $\hat\varepsilon_i$ y dividiendo entre $\sigma\sqrt{h_{ii}}$
$$\Pr(|\varepsilon_i|>k\sigma\mid\sigma^2,\y)=1-\Phi(z_1)+\Phi(z_2)$$
+ Donde
$$z_1=\frac{k-\hat\varepsilon_i/\sigma}{\sqrt{h_{ii}}},\qquad z_2=\frac{-k-\hat\varepsilon_i/\sigma}{\sqrt{h_{ii}}}$$
+ Falta promediar sobre $\sigma^2$, y eso se hace con los valores simulados
$$p_i=\int\big(1-\Phi(z_1)+\Phi(z_2)\big)f(\sigma^2\mid\y)\,d\sigma^2$$
+ **Ojo:** la diapositiva escribe $\sqrt{1-h_{ii}}$ en el denominador. La deducción da $\sqrt{h_{ii}}$, y así lo calcula `bayesresiduals`, la función que usa en su código. Conviene consultarlo con el profesor.
:::

:::paso n Paso (c). En R
? el promedio de las 506 probabilidades.
```r
library(MASS)   # aquí están los datos Boston
modelo <- lm(medv ~ ., x = TRUE, y = TRUE, data = Boston)   # cambia: el punto = todas las demás

RNGkind(sample.kind = "Rejection")
set.seed(6341)   # cambia: la semilla
theta <- blinreg(modelo$y, modelo$x, 6000)   # cambia: el número de simulaciones

prob.outlier <- bayesresiduals(modelo, theta, k = 2)
mean(prob.outlier)
2*pnorm(-2)
#> [1] 0.04846446
#> [1] 0.04550026
```
+ Queda
$$\boxed{\bar p=0.04846}$$
+ Es apenas mayor que la probabilidad a priori, 0.0455: en promedio los datos se parecen a lo que el modelo espera.
:::


### 13. Pregunta 4d: posterior marginal de la varianza

> **Enunciado**
>
> El conjunto **Boston** tiene información del censo de Estados Unidos sobre el valor de las viviendas. La respuesta es `medv` (valor mediano de las casas, en miles de dólares) y las predictoras potenciales son `crim`, `zn`, `indus`, `chas`, `nox`, `rm`, `age`, `dis`, `rad`, `tax`, `ptratio`, `black` y `lstat`.
>
> **d.** ¿Cuál es la distribución posterior marginal de la varianza? ¿Cuáles son los valores de sus parámetros?

:::dist
= Modelo de regresión @ \begin{gathered}y_i=\mathbf x_i\boldsymbol\beta+\varepsilon_i\\\varepsilon_i\sim N(0,\sigma^2)\ \text{independientes}\\\mathbf x_i=(1,x_{i1},\dots,x_{ik})\end{gathered}
= Mínimos cuadrados @ \hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y,\qquad V_\beta=(X^TX)^{-1}
= A priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}}
= Ji-cuadrado inversa escalada (Gelman) @ \begin{gathered}f(\sigma^2)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,(\tau^2)^{\nu/2}\\\times(\sigma^2)^{-(\nu/2+1)}e^{-\nu\tau^2/(2\sigma^2)}\end{gathered}
```r
 # código del profesor (Ejemplo 21, preguntas 1)
 # Pregunta 1: Distribucion posterior

modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
modelo
```
:::

> **💡 Pistas**
>
> - Se obtiene integrando β en la posterior conjunta.
> - Los parámetros son los grados de libertad $n-k-1$ y la escala $s^2$.
> - $s^2$ es el cuadrado del «Residual standard error» de `summary(modelo)`.

**Solución**

**Variable:** $y$ = `medv` (miles de dólares); las 13 predictoras son las demás columnas. $n=506$ tramos censales.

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
+ Priori por verosimilitud; las potencias de $\sigma^2$ se juntan
$$\begin{gathered}\po{f(\boldsymbol\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}}\\\po{\times\exp\left\{-\frac{(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)}{2\sigma^2}\right\}}\end{gathered}$$
+ Sumamos y restamos $X\hat{\boldsymbol\beta}$
$$\y-X\boldsymbol\beta=(\y-X\hat{\boldsymbol\beta})-X(\boldsymbol\beta-\hat{\boldsymbol\beta})$$
+ Al elevar al cuadrado, el término cruzado se tacha porque $X^T(\y-X\hat{\boldsymbol\beta})=X^T\y-X^TX\hat{\boldsymbol\beta}=0$
$$\begin{gathered}(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)\\=(n-k-1)s^2+(\boldsymbol\beta-\hat{\boldsymbol\beta})^TX^TX(\boldsymbol\beta-\hat{\boldsymbol\beta})\end{gathered}$$
+ **Condicional:** con $\sigma^2$ fijo solo importa lo que tiene β; es el núcleo de una normal multivariada
$$\begin{gathered}\po{\boldsymbol\beta\mid\sigma^2,\y\sim N(\hat{\boldsymbol\beta},\;\sigma^2V_\beta)}\\ V_\beta=(X^TX)^{-1}\end{gathered}$$
+ **Marginal:** integramos β. La integral del núcleo normal vale $(2\pi)^{(k+1)/2}(\sigma^2)^{(k+1)/2}|V_\beta|^{1/2}$
$$\begin{gathered}\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(n/2+1)}(\sigma^2)^{(k+1)/2}}\\\po{\times\exp\left\{-\frac{(n-k-1)s^2}{2\sigma^2}\right\}}\end{gathered}$$
+ Juntamos los exponentes: queda el núcleo de una ji-cuadrado inversa escalada
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\;s^2)}$$
+ Con los datos: $n=506$, $k=13$, así que $n-k-1=492$ y $s^2=22.5179$. Los $\hat\beta$ son los de mínimos cuadrados: los de la primera salida de R.
:::

:::paso n Paso (d). Los parámetros en R
? grados de libertad y escala.
```r
library(MASS)
modelo <- lm(medv ~ ., x = TRUE, y = TRUE, data = Boston)
modelo$df.residual                          # n - k - 1
sum(modelo$residuals^2)/modelo$df.residual   # s2
#> [1] 492
#> [1] 22.51785
```
+ Queda
$$\boxed{\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(492,\;22.5179)}}$$
:::


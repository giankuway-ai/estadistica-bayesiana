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

:::paso p Distribución posterior conjunta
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
+ Con los datos: $n=21$, $k=3$, así que $n-k-1=17$ y $s^2=230.1381$. Los $\hat\beta$ son los de mínimos cuadrados: $\hat\beta=(75.73,\;0.2847,\;0.9182,\;-3.377)$.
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


### 0. 1. Mínimos cuadrados

:::paso n Ejemplo 21, pregunta 1. Mínimos cuadrados
? el modelo sin priori.
```r
AlfaroSolano <- read.table("AlfaroSolano.txt", header = TRUE)
modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)   # cambia: (su código supone los datos ya cargados)
modelo
#> Call:
#> lm(formula = Precio ~ Area + Distancia + Antiguedad, data = AlfaroSolano,
#>     x = TRUE, y = TRUE)
#> Coefficients:
#> (Intercept)         Area    Distancia   Antiguedad
#>  75.7293292    0.2846913    0.9182116   -3.3766030
```
+ Queda
$$\begin{gathered}\hat y=75.7293+0.2847x_1\\+0.9182x_2-3.3766x_3\end{gathered}$$
:::


### 0. 2. Simular los coeficientes

:::paso p Ejemplo 21, pregunta 2. Posterior
? 5000 valores de (β, σ²).
```r
RNGkind(sample.kind = "Rejection")
set.seed(500)   # cambia: la semilla
theta <- blinreg(modelo$y, modelo$x, 5000)   # cambia: el número de simulaciones
head(theta$beta, 3)
head(theta$sigma, 3)
hist(theta$beta[,2], main = "Area", freq = FALSE)
hist(theta$sigma^2, main = "Varianza", freq = FALSE)
#>      X(Intercept)     XArea XDistancia XAntiguedad
#> [1,]     86.27431 0.2533167  2.1974678   -5.149997
#> [2,]     88.09458 0.2894669 -1.0108714   -3.957766
#> [3,]     97.79612 0.2770048 -0.7966778   -4.430134
#> [1] 13.35135 11.60519 13.51902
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
+ Queda (miles de dólares)
$$\begin{gathered}A=140.10,\;\;B=125.94\\C=138.46,\;\;D=124.33\end{gathered}$$
:::


### 0. 5 y 6. Precio de un departamento

:::paso r Ejemplo 21, preguntas 5 y 6. Predictiva posterior
? el precio de un departamento concreto.
```r
set.seed(600)
pred.precio <- blinregpred(X, theta)
head(pred.precio, 3)
apply(pred.precio, 2, median)
#>          [,1]     [,2]     [,3]     [,4]
#> [1,] 139.5620 146.9822 140.7152 156.3659
#> [2,] 140.2020 117.0133 122.2157 114.7217
#> [3,] 155.5457 126.0234 114.8433 144.0657
#> [1] 139.9031 125.2517 137.8712 123.7724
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
which(AlfaroSolano$Precio < cuantil.pred.precio.X[1,] | AlfaroSolano$Precio > cuantil.pred.precio.X[2,])
#> integer(0)
```
+ ![Intervalos predictivos del 5 al 95 % y precio observado de los 21 departamentos](diagramas/intervalos-ej21.svg)
+ Queda: ningún precio observado sale de su intervalo (R devuelve un vector vacío).
:::

:::paso n Paso (Ej. 21, 7b). De dónde sale pᵢ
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

:::paso r Ejemplo 21, pregunta 7 (b). Residuales bayesianos
? la probabilidad posterior de outlier, con k = 2.
```r
prob.outlier <- bayesresiduals(modelo, theta, k = 2)
round(prob.outlier, 4)
2*pnorm(-2)
plot(AlfaroSolano$Area, prob.outlier)
text(AlfaroSolano$Area, prob.outlier, labels = 1:21, pos = 1)
#>      1      2      3      4      5      6      7      8      9     10     11
#> 0.0154 0.1440 0.0654 0.0196 0.0000 0.0000 0.0002 0.0130 0.0000 0.0000 0.0000
#>     12     13     14     15     16     17     18     19     20     21
#> 0.0000 0.0058 0.0373 0.0014 0.0972 0.1447 0.0002 0.0000 0.0093 0.0749
#> [1] 0.04550026
```
+ Queda: las mayores son las observaciones 17 (0.145), 2 (0.144) y 16 (0.097), contra 0.0455 a priori. Son candidatas a mirar, no outliers seguros.
:::

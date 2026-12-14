# Inferencia bayesiana: práctica resuelta

## Práctica Dirigida 4 resuelta

### 1. Pregunta 1: campaña contra el polvo atmosférico

> **Enunciado**
>
> El ministro del Ambiente quiere hacer una campaña de sensibilización en los distritos de Lima cuyo Polvo Atmosférico Sedimentable supere el estándar de calidad ambiental (ECA). Una herramienta mide el parámetro en una estación de cada distrito:
>
> | Evaluación | Baja | Media | Alta |
> |---|---|---|---|
> | Supera el ECA | 0.13 | 0.20 | 0.67 |
> | No supera el ECA | 0.52 | 0.18 | 0.30 |
>
> Invertir en la campaña cuando el distrito no supera el ECA cuesta 25 soles; no invertir cuando sí lo supera cuesta 60 soles. El 30 % de los distritos superan el ECA.
>
> **a.** Hallar las pérdidas esperadas posteriores y la regla de Bayes. **b.** Calcular el riesgo de Bayes.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ d(y)=\text{la } a \text{ que minimiza }\rho(a,y),\qquad RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy
= Teorema de Bayes @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}
~ El profesor no dio código para este tema: la decisión con tablas se hace a mano.
:::

> **💡 Pistas**
>
> - La tabla es f(y | θ): cada fila suma 1.
> - La priori es el 30 % y su complemento.
> - f(y) es la suma de cada columna de la conjunta.
> - La regla elige, columna por columna, la pérdida más pequeña.

**Solución**

**Variable:** $\theta$: estado del distrito, $\theta_1$ = supera el ECA, $\theta_2$ = no lo supera. $y$: concentración medida, $y\in\{\text{baja},\text{media},\text{alta}\}$. Acciones: $a_1$ = invertir, $a_2$ = no invertir.

:::paso f Paso (a). Fundamental, priori y pérdida
? dejar ordenados los datos del enunciado.
+ Fundamental: la tabla del enunciado
$$\fu{f(y\mid\theta_1)=(0.13,\;0.20,\;0.67),\qquad f(y\mid\theta_2)=(0.52,\;0.18,\;0.30)}$$
+ A priori
$$\ap{f(\theta_1)=0.30,\qquad f(\theta_2)=0.70}$$
+ Pérdida (acertar no cuesta nada)
$$L(\theta_2,a_1)=25,\quad L(\theta_1,a_2)=60,\quad L(\theta_1,a_1)=L(\theta_2,a_2)=0$$
:::

:::paso p Paso (a). Marginal y posterior
? $f(\theta\mid y)$ para cada lectura.
+ Partimos de Bayes
$$\po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{f(y)}$$
+ Conjuntas de la columna «baja» y su suma
$$0.13(0.30)=0.039,\quad0.52(0.70)=0.364,\quad f(\text{baja})=0.403$$
+ Columna «media»
$$0.20(0.30)=0.060,\quad0.18(0.70)=0.126,\quad f(\text{media})=0.186$$
+ Columna «alta»
$$0.67(0.30)=0.201,\quad0.30(0.70)=0.210,\quad f(\text{alta})=0.411$$
+ Dividimos cada conjunta entre su marginal. Queda
$$\po{f(\theta_1\mid y)=\left(\tfrac{0.039}{0.403},\tfrac{0.060}{0.186},\tfrac{0.201}{0.411}\right)=(0.0968,\;0.3226,\;0.4891)}$$
$$\po{f(\theta_2\mid y)=(0.9032,\;0.6774,\;0.5109)}$$
:::

:::paso n Paso (a). Pérdida esperada posterior y regla
? $\rho(a,y)$ y la acción más barata para cada $y$.
+ Partimos de la definición
$$\rho(a,y)=\sum_{\theta}L(\theta,a)\,\po{f(\theta\mid y)}$$
+ Para invertir solo sobrevive $\theta_2$ (el otro término tiene pérdida 0)
$$\rho(a_1,y)=25\,f(\theta_2\mid y)=(22.58,\;16.94,\;12.77)$$
+ Para no invertir solo sobrevive $\theta_1$
$$\rho(a_2,y)=60\,f(\theta_1\mid y)=(5.81,\;19.35,\;29.34)$$
+ Comparamos columna por columna. Queda
$$\boxed{d(\text{baja})=\text{no invertir},\quad d(\text{media})=d(\text{alta})=\text{invertir}}$$
:::

:::paso r Paso (b). Riesgo de Bayes
? el costo promedio de usar la regla.
+ Definición: la pérdida de la acción elegida, ponderada por lo probable de cada lectura
$$RB(d)=\sum_y\rho(d(y),y)\,\pr{f(y)}$$
+ Reemplazamos
$$RB=5.81(0.403)+16.94(0.186)+12.77(0.411)$$
```r
lik <- rbind(c(0.13,0.20,0.67), c(0.52,0.18,0.30))   # f(y|theta)
prior <- c(0.30,0.70)
L <- rbind(c(0,25), c(60,0))                        # filas: acciones
fy <- colSums(lik*prior); fy
post <- sweep(lik*prior, 2, fy, "/"); post
rho <- L %*% post; rho
sum(apply(rho,2,min)*fy)
#> [1] 0.403 0.186 0.411
#>            [,1]      [,2]      [,3]
#> [1,] 0.09677419 0.3225806 0.4890511
#> [2,] 0.90322581 0.6774194 0.5109489
#>           [,1]     [,2]     [,3]
#> [1,] 22.580645 16.93548 12.77372
#> [2,]  5.806452 19.35484 29.34307
#> [1] 10.74
```
+ Queda: **RB = 10.74 soles**, como en la hoja.
:::


### 2. Pregunta 2: manual de buenas prácticas portuarias

> **Enunciado**
>
> La Autoridad Portuaria Nacional evalúa invertir en un manual de buenas prácticas ambientales. Las probabilidades de las condiciones atmosféricas según la autorización de las operaciones son:
>
> | Autorización | Buenas | Desfavorables | Muy desfavorables |
> |---|---|---|---|
> | Normal | 0.45 | 0.20 | 0.35 |
> | Restringida | 0.38 | 0.29 | 0.33 |
> | Pospuesta | 0.15 | 0.30 | 0.55 |
>
> No invertir cuesta 28 soles si las condiciones son muy desfavorables y 10 si son desfavorables. Invertir cuesta 25 soles si son desfavorables y 15 si son buenas. El 50 % de las operaciones se autorizan de forma normal, el 40 % restringida y el 10 % se pospone.
>
> **a.** Hallar la distribución a priori. **b.** Hallar las pérdidas esperadas posteriores y la regla de Bayes. **c.** Calcular el riesgo de Bayes.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ d(y)=\text{la } a \text{ que minimiza }\rho(a,y),\qquad RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy
= Teorema de Bayes @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}
~ El profesor no dio código para este tema: la decisión con tablas se hace a mano.
:::

> **💡 Pistas**
>
> - Fíjate qué suma 1 en la tabla: las filas. Entonces cada fila es «condición dada la autorización».
> - El parámetro es la condición atmosférica; lo observado es la autorización.
> - La priori sale por probabilidad total.
> - La tabla ya es la posterior.

**Solución**

Aquí la tabla no es $f(y\mid\theta)$ como en las demás: viene **al revés**, y por eso primero piden la priori.

**Variable:** $\theta$: condición atmosférica ($\theta_1$ buenas, $\theta_2$ desfavorables, $\theta_3$ muy desfavorables). $y$: autorización observada (normal, restringida, pospuesta). Acciones: $a_1$ = invertir, $a_2$ = no invertir.

:::paso a Paso (a). Distribución a priori
? $f(\theta)$, que no la dan directamente.
+ Cada **fila** suma 1: la tabla es la probabilidad de la condición **dada** la autorización
$$\po{f(\theta\mid y)}=\text{fila de la tabla},\qquad \pr{f(y)}=(0.5,\;0.4,\;0.1)$$
+ Probabilidad total: se promedian las filas con esos pesos
$$\ap{f(\theta)}=\sum_y \po{f(\theta\mid y)}\,\pr{f(y)}$$
+ Reemplazamos
$$f(\theta_1)=0.45(0.5)+0.38(0.4)+0.15(0.1)=0.392$$
$$f(\theta_2)=0.20(0.5)+0.29(0.4)+0.30(0.1)=0.246$$
$$f(\theta_3)=0.35(0.5)+0.33(0.4)+0.55(0.1)=0.362$$
+ Queda
$$\boxed{\ap{f(\theta)=(0.392,\;0.246,\;0.362)}}$$
:::

:::paso n Paso (b). Pérdida esperada posterior
? $\rho(a,y)$ para cada autorización.
+ Partimos de la definición
$$\rho(a,y)=\sum_\theta L(\theta,a)\,\po{f(\theta\mid y)}$$
+ Invertir: cuesta 15 si son buenas, 25 si desfavorables, 0 si muy desfavorables
$$\rho(a_1,y)=15\,f(\theta_1\mid y)+25\,f(\theta_2\mid y)$$
+ No invertir: cuesta 10 si desfavorables y 28 si muy desfavorables
$$\rho(a_2,y)=10\,f(\theta_2\mid y)+28\,f(\theta_3\mid y)$$
+ Normal
$$\rho(a_1)=15(0.45)+25(0.20)=11.75,\qquad\rho(a_2)=10(0.20)+28(0.35)=11.80$$
+ Restringida
$$\rho(a_1)=15(0.38)+25(0.29)=12.95,\qquad\rho(a_2)=10(0.29)+28(0.33)=12.14$$
+ Pospuesta
$$\rho(a_1)=15(0.15)+25(0.30)=9.75,\qquad\rho(a_2)=10(0.30)+28(0.55)=18.40$$
+ Queda
$$\boxed{d(\text{normal})=\text{invertir},\;\;d(\text{restringida})=\text{no invertir},\;\;d(\text{pospuesta})=\text{invertir}}$$
:::

:::paso r Paso (c). Riesgo de Bayes
? el costo promedio de la regla.
+ Partimos de la definición
$$RB(d)=\sum_y\rho(d(y),y)\,\pr{f(y)}$$
```r
post <- rbind(c(0.45,0.20,0.35), c(0.38,0.29,0.33), c(0.15,0.30,0.55))  # f(theta|y) por filas
fy <- c(0.5,0.4,0.1)
colSums(post*fy)                                   # priori
rho <- post %*% t(rbind(c(15,25,0), c(0,10,28))); rho
sum(apply(rho,1,min)*fy)
#> [1] 0.392 0.246 0.362
#>       [,1]  [,2]
#> [1,] 11.75 11.80
#> [2,] 12.95 12.14
#> [3,]  9.75 18.40
#> [1] 11.706
```
+ Queda: **RB = 11.71 soles**. (La normal se decide por apenas 0.05 soles de diferencia.)
:::


### 3. Pregunta 3: vitaminas para los árboles

> **Enunciado**
>
> Las probabilidades de la edad de un árbol según su riesgo de contraer una enfermedad son:
>
> | Riesgo | Menos de 10 meses | De 10 a 15 | Más de 15 |
> |---|---|---|---|
> | Alto | 0.11 | 0.33 | 0.56 |
> | Bajo | 0.22 | 0.25 | 0.53 |
> | Sin riesgo | 0.44 | 0.22 | 0.34 |
>
> No aplicar la dosis de vitaminas cuesta 12 soles si el árbol tiene alto riesgo y 6 si tiene bajo riesgo. Aplicarla cuesta 20 soles si no tiene riesgo y 5 si tiene bajo riesgo. El 50 % de los árboles tiene alto riesgo, el 20 % bajo y el 30 % no tiene.
>
> **a.** Hallar la distribución posterior y las pérdidas esperadas posteriores. **b.** Calcular la regla y el riesgo de Bayes; presentar la marginal.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ d(y)=\text{la } a \text{ que minimiza }\rho(a,y),\qquad RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy
= Teorema de Bayes @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}
~ El profesor no dio código para este tema: la decisión con tablas se hace a mano.
:::

> **💡 Pistas**
>
> - Aquí sí: cada fila suma 1, es f(y | θ).
> - La marginal f(y) es la suma de cada columna de la conjunta.
> - Ordena la pérdida: filas = acciones, columnas = estados.

**Solución**

**Variable:** $\theta$: riesgo ($\theta_1$ alto, $\theta_2$ bajo, $\theta_3$ sin riesgo). $y$: edad (menos de 10, de 10 a 15, más de 15 meses). Acciones: $a_1$ = aplicar, $a_2$ = no aplicar.

:::paso f Paso (a). Fundamental, priori y pérdida
? ordenar los datos.
+ Fundamental
$$\fu{f(y\mid\theta)}=\text{las tres filas de la tabla}$$
+ A priori
$$\ap{f(\theta)=(0.5,\;0.2,\;0.3)}$$
+ Pérdidas, en el orden (alto, bajo, sin riesgo)
$$L(\cdot,a_1)=(0,\;5,\;20),\qquad L(\cdot,a_2)=(12,\;6,\;0)$$
:::

:::paso p Paso (a). Marginal y posterior
? $f(\theta\mid y)$ para cada edad.
+ Partimos de Bayes
$$\po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}$$
+ Menos de 10: conjuntas y suma
$$0.055+0.044+0.132=0.231$$
+ De 10 a 15
$$0.165+0.050+0.066=0.281$$
+ Más de 15
$$0.280+0.106+0.102=0.488$$
+ Dividiendo cada conjunta entre su suma. Queda
$$\po{y<10:\;(0.2381,\;0.1905,\;0.5714)}$$
$$\po{10\text{ a }15:\;(0.5872,\;0.1779,\;0.2349)}$$
$$\po{y>15:\;(0.5738,\;0.2172,\;0.2090)}$$
:::

:::paso n Paso (a). Pérdidas esperadas posteriores
? $\rho(a,y)=\sum_\theta L(\theta,a)f(\theta\mid y)$.
+ Menos de 10
$$\rho(a_1)=5(0.1905)+20(0.5714)=12.38,\qquad\rho(a_2)=12(0.2381)+6(0.1905)=4.00$$
+ De 10 a 15
$$\rho(a_1)=5(0.1779)+20(0.2349)=5.59,\qquad\rho(a_2)=12(0.5872)+6(0.1779)=8.11$$
+ Más de 15
$$\rho(a_1)=5(0.2172)+20(0.2090)=5.27,\qquad\rho(a_2)=12(0.5738)+6(0.2172)=8.19$$
:::

:::paso r Paso (b). Regla y riesgo de Bayes
? la acción más barata por edad y su costo promedio.
+ Elegimos el menor de cada columna
$$\boxed{d(y)=\{\text{no aplica},\;\text{aplica},\;\text{aplica}\}}$$
+ Ponderamos con la marginal
$$RB=4.00(0.231)+5.59(0.281)+5.27(0.488)$$
```r
lik <- rbind(c(0.11,0.33,0.56), c(0.22,0.25,0.53), c(0.44,0.22,0.34))
prior <- c(0.5,0.2,0.3)
fy <- colSums(lik*prior); fy                  # marginal
post <- sweep(lik*prior, 2, fy, "/"); post
rho <- rbind(c(0,5,20), c(12,6,0)) %*% post; rho
sum(apply(rho,2,min)*fy)
#> [1] 0.231 0.281 0.488
#>           [,1]      [,2]      [,3]
#> [1,] 0.2380952 0.5871886 0.5737705
#> [2,] 0.1904762 0.1779359 0.2172131
#> [3,] 0.5714286 0.2348754 0.2090164
#>          [,1]     [,2]     [,3]
#> [1,] 12.38095 5.587189 5.266393
#> [2,]  4.00000 8.113879 8.188525
#> [1] 5.064
```
+ Queda: **RB = 5.064 soles**.
:::


### 4. Pregunta 4: etapa de un paciente por sus linfocitos

> **Enunciado**
>
> Un dispositivo mide la concentración de linfocitos por microlitro, $y$, con densidad exponencial de parámetro $\theta$, donde $\theta\sim\text{Gamma}(\alpha=1,\beta=0.004)$. Si $\theta\le200$ la etapa es crítica, si $200<\theta\le400$ moderada y si $\theta>400$ inicial. Pérdidas (soles):
>
> | Verdadera \ clasificada | Crítica | Moderada | Inicial |
> |---|---|---|---|
> | Crítica | 0 | 1 | 2 |
> | Moderada | 1 | 0 | 2 |
> | Inicial | 3 | 2 | 0 |
>
> Hallar la distribución posterior y las pérdidas esperadas posteriores cuando $y=0.005$. ¿Cómo clasificaría al paciente?

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ d(y)=\text{la } a \text{ que minimiza }\rho(a,y),\qquad RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy
Fundamental @ E @ y\mid\theta @ \theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid y @ \alpha_n @ \beta_n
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
:::

> **💡 Pistas**
>
> - Una sola observación: la verosimilitud es la misma fundamental.
> - Los tres estados son tramos de θ: su probabilidad posterior es el área en cada tramo.
> - Para la clasificación «crítica» se recorre la **columna** «crítica» de la tabla.

**Solución**

**Variable:** $y$: concentración de linfocitos, $y>0$, $n=1$, $y=0.005$. $\theta>0$. Acciones: clasificar como crítica ($a_1$), moderada ($a_2$) o inicial ($a_3$).

:::paso p Paso (a). Posterior
? $f(\theta\mid y)$.
+ Fundamental y F.V. (una observación)
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}}\;\Rightarrow\;\ve{L(\theta\mid y)=\theta e^{-\theta y}}$$
+ A priori $G(1,0.004)$
$$\ap{f(\theta)\propto\theta^{1-1}e^{-0.004\theta}=e^{-0.004\theta}}$$
+ Multiplicamos
$$\po{f(\theta\mid y)}\propto\theta e^{-0.005\theta}\,e^{-0.004\theta}$$
+ Sumamos exponentes: es el núcleo de una Gamma con $\alpha_n=2$
$$\po{f(\theta\mid y)\propto\theta^{2-1}e^{-0.009\theta}}$$
+ Queda
$$\boxed{\po{\theta\mid y\sim G(2,\;0.009)}}$$
:::

:::paso n Paso (b). Probabilidad de cada etapa
? el área de la posterior en cada tramo.
+ La Gamma con $\alpha=2$ se integra por partes
$$\Pr(\theta\le t\mid y)=\int_0^t\beta_n^2\theta e^{-\beta_n\theta}d\theta=1-e^{-\beta_nt}(1+\beta_nt)$$
+ Con $\beta_n=0.009$ en $t=200$ y $t=400$
$$1-e^{-1.8}(2.8)=0.5372,\qquad1-e^{-3.6}(4.6)=0.8743$$
+ Restando áreas. Queda
$$\po{\Pr(\theta_1,\theta_2,\theta_3\mid y)=(0.5372,\;0.3371,\;0.1257)}$$
:::

:::paso n Paso (b). Pérdidas esperadas y decisión
? la columna más barata.
+ Crítica (columna 1: 0, 1, 3)
$$\rho(a_1,y)=0.3371+3(0.1257)=0.7142$$
+ Moderada (columna 2: 1, 0, 2)
$$\rho(a_2,y)=0.5372+2(0.1257)=0.7885$$
+ Inicial (columna 3: 2, 2, 0)
$$\rho(a_3,y)=2(0.5372)+2(0.3371)=1.7486$$
```r
p <- diff(c(0, pgamma(c(200,400), shape = 2, rate = 0.009), 1)); p
L <- rbind(c(0,1,2), c(1,0,2), c(3,2,0))   # filas: verdadera etapa
as.vector(p %*% L)
#> [1] 0.5371631 0.3371478 0.1256891
#> [1] 0.7142151 0.7885414 1.7486218
```
+ Queda: se clasifica como **crítica** (menor pérdida, 0.7142).
:::


### 5. Pregunta 5: automatizar el cambio de bobinas

> **Enunciado**
>
> El tiempo de recambio manual de bobinas es uniforme en $(0,\theta)$. Los tiempos del último día (minutos) son 10, 13, 8, 14 y 10, y $\theta\sim\text{Pareto}(\alpha=5,\beta=3)$. Seguir en forma manual cuesta $5\theta$ (miles de dólares); el equipo para automatizar cuesta 80 mil.
>
> **a.** ¿Cuál es la decisión de Bayes? **b.** Calcular el riesgo de Bayes.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ d(y)=\text{la } a \text{ que minimiza }\rho(a,y),\qquad RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy
Fundamental @ U @ y\mid\theta @ 0 @ \theta
```r
 # código del profesor (capítulo 4: integrales)
integrand <- function(theta) {theta*exp(-0.5*theta^2)}
integrate(integrand, lower = 2, upper = Inf)
```
:::

> **💡 Pistas**
>
> - La Pareto no está en las diapositivas ni en Gelman: su función la da el enunciado de la pregunta 17 de la práctica 1, $f(\theta)=\alpha\beta^\alpha/\theta^{\alpha+1}$, $\theta\ge\beta$.
> - La uniforme trae una condición escondida: θ tiene que ser mayor que todos los datos.
> - La pérdida de comprar no depende de θ.

**Solución**

**Variable:** $y$: tiempo de recambio, $0<y<\theta$; $n=5$, $y_{(n)}=\max y_i=14$. Acciones: $a_1$ = seguir manual, $a_2$ = comprar el equipo.

:::paso v Paso (a). F.V. y posterior
? $f(\theta\mid\y)$.
+ Fundamental
$$\fu{f(y\mid\theta)=\frac1\theta,\quad0<y<\theta}$$
+ F.V.: se multiplican las cinco. Los cinco datos son menores que $\theta$ solo si el mayor lo es
$$\ve{L(\theta\mid\y)=\theta^{-5}},\qquad\theta\ge14$$
+ A priori
$$\ap{f(\theta)\propto\theta^{-(5+1)}},\qquad\theta\ge3$$
+ Multiplicamos; de las dos condiciones manda la más exigente, $\theta\ge14$
$$\po{f(\theta\mid\y)\propto\theta^{-11},\quad\theta\ge14}$$
+ Constante: $\int_{14}^{\infty}\theta^{-11}d\theta=\dfrac{14^{-10}}{10}$. Queda
$$\boxed{\po{\theta\mid\y\sim\text{Pareto}(10,\;14)}}$$
:::

:::paso n Paso (a). Pérdida esperada posterior
? $\rho(a,\y)$ de cada acción.
+ Manual: la pérdida depende de θ, así que se promedia
$$\rho(a_1,\y)=\int_{14}^{\infty}5\theta\,\frac{10\cdot14^{10}}{\theta^{11}}d\theta$$
+ Sacamos las constantes e integramos
$$=50\cdot14^{10}\int_{14}^{\infty}\theta^{-10}d\theta=50\cdot14^{10}\,\frac{14^{-9}}{9}$$
+ Se cancela $14^9$
$$\rho(a_1,\y)=\frac{5\cdot10\cdot14}{9}=77.78$$
+ Comprar: cuesta lo mismo sea cual sea θ
$$\rho(a_2,\y)=80$$
```r
5 * integrate(function(t) t * 10*14^10/t^11, 14, Inf)$value
#> [1] 77.77778
```
+ Queda: $77.78<80$, se **sigue en forma manual**.
:::

:::paso r Paso (b). Riesgo de Bayes
? el costo esperado de la decisión.
+ La hoja responde **77.8 mil dólares**: es la pérdida esperada posterior de la acción elegida con la muestra observada, $\rho(d(\y),\y)$.
+ La definición de las diapositivas promedia además sobre **todas** las muestras posibles
$$RB(d)=\int\rho(d(\y),\y)\,\pr{f(\y)}\,d\y$$
+ Aquí la muestra solo importa por su máximo, y con muestras menos extremas que esta la pérdida sería bastante menor: integrando así sale $RB\approx18.7$ mil dólares (cálculo añadido en la revisión).
+ En el examen, si el profesor pide «el riesgo de Bayes» en este tipo de pregunta, su respuesta es 77.8; conviene decir que es el de la muestra observada.
:::


### 6. Pregunta 6: etapa de insuficiencia renal

> **Enunciado**
>
> El valor observado por un dispositivo que mide la tasa de filtración glomerular es $y\sim\text{Normal}(\theta,\sigma^2=25)$, donde $\theta$ (la tasa verdadera) es $\text{Normal}(\mu_0=60,\tau_0^2=100)$. Etapa crítica si $\theta<40$, moderada si $40\le\theta<50$, inicial si $\theta\ge50$. Pérdidas (soles):
>
> | Verdadera \ clasificada | Crítica | Moderada | Inicial |
> |---|---|---|---|
> | Crítica | 0 | 2 | 3 |
> | Moderada | 1 | 0 | 1 |
> | Inicial | 3 | 2 | 0 |
>
> Se obtuvo $y=40$. ¿Cómo clasificaría la etapa del paciente?

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ d(y)=\text{la } a \text{ que minimiza }\rho(a,y),\qquad RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
Posterior @ N @ \theta\mid y @ \mu_1 @ \tau_1^2
```r
 # código del profesor (Ejemplo 7, capítulo 2)
y <- c(3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9)
sigma2 <- 25
n <- length(y)
mu.0 <- 0
tau2.0 <- 100

mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n

 # Pregunta 2: Probabilidad posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n))

 # Pregunta 3: Probabilidad predictiva posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))
```
:::

> **💡 Pistas**
>
> - Normal con priori Normal: la posterior es Normal; se llega completando cuadrados.
> - Las probabilidades de las etapas son áreas de la normal posterior.
> - Ojo: la tabla no es la misma de la pregunta 4.

**Solución**

**Variable:** $y\in\mathbb R$, $n=1$, $y=40$. $\theta\in\mathbb R$. Acciones: clasificar como crítica, moderada o inicial.

:::paso p Paso (a). Posterior
? $f(\theta\mid y)$.
+ F.V. y priori, solo lo que tiene θ
$$\ve{L(\theta\mid y)\propto\exp\left\{-\frac{(40-\theta)^2}{2(25)}\right\}},\qquad\ap{f(\theta)\propto\exp\left\{-\frac{(\theta-60)^2}{2(100)}\right\}}$$
+ Multiplicamos y desarrollamos los cuadrados
$$\po{f(\theta\mid y)}\propto\exp\left\{-\frac12\left[\theta^2\left(\tfrac1{25}+\tfrac1{100}\right)-2\theta\left(\tfrac{40}{25}+\tfrac{60}{100}\right)\right]\right\}$$
+ Sumamos
$$=\exp\left\{-\frac12\left[0.05\,\theta^2-2(2.2)\,\theta\right]\right\}$$
+ Completando cuadrados: varianza $=1/0.05=20$, media $=2.2\times20=44$
$$\po{f(\theta\mid y)\propto\exp\left\{-\frac{(\theta-44)^2}{2(20)}\right\}}$$
+ Queda
$$\boxed{\po{\theta\mid y\sim N(44,\;20)}}$$
:::

:::paso n Paso (b). Probabilidad de cada etapa
? áreas de la posterior.
+ Estandarizando
$$\Pr(\theta<40)=\Phi\!\left(\tfrac{40-44}{\sqrt{20}}\right)=0.1855,\qquad\Pr(\theta<50)=\Phi\!\left(\tfrac{50-44}{\sqrt{20}}\right)=0.9101$$
+ Restando. Queda
$$\po{(0.1855,\;0.7246,\;0.0899)}$$
:::

:::paso n Paso (b). Pérdidas esperadas y decisión
? la columna más barata.
+ Crítica (columna 0, 1, 3)
$$\rho(a_1,y)=0.7246+3(0.0899)=0.9942$$
+ Moderada (columna 2, 0, 2)
$$\rho(a_2,y)=2(0.1855)+2(0.0899)=0.5508$$
+ Inicial (columna 3, 1, 0)
$$\rho(a_3,y)=3(0.1855)+0.7246=1.2812$$
```r
p <- diff(c(0, pnorm(c(40,50), mean = 44, sd = sqrt(20)), 1)); p
L <- rbind(c(0,2,3), c(1,0,1), c(3,2,0))
as.vector(p %*% L)
#> [1] 0.18554668 0.72459707 0.08985625
#> [1] 0.9941658 0.5508059 1.2812371
```
+ Queda: se clasifica como **moderada** (0.5508).
:::


### 7. Pregunta 7: cómo financiar un pozo petrolero

> **Enunciado**
>
> La perforación de un pozo cuesta 100 000 dólares. Opciones: **(1)** pagarlo con recursos propios y retener todas las ganancias; **(2)** aceptar 70 000 de inversionistas y pagarles el 50 % de las utilidades; **(3)** aceptar 120 000 y pagarles el 90 % de las ganancias. Las ganancias serán $3\theta$ dólares, con $\theta$ barriles de petróleo. Se sabe que $\theta=0$ con probabilidad 0.9 y, para $\theta>0$,
>
> $$f(\theta)=\frac{0.1}{300000}\exp\left\{-\frac{\theta}{30000}\right\}$$
>
> Una prueba geológica indica una estructura $y_1$, $y_2$ o $y_3$ con
>
> $$f(y_1\mid\theta)=0.8e^{-\theta/100000},\qquad f(y_2\mid\theta)=0.2,\qquad f(y_3\mid\theta)=0.8\left(1-e^{-\theta/100000}\right)$$
>
> **a.** Hallar las pérdidas esperadas posteriores y la regla de Bayes. **b.** Calcular el riesgo de Bayes.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ d(y)=\text{la } a \text{ que minimiza }\rho(a,y),\qquad RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy
= Teorema de Bayes @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}
Priori de θ cuando θ > 0 (peso 0.1) @ E @ \theta\mid\theta>0 @ 1/30000
```r
 # código del profesor (capítulo 4: integrales)
integrand <- function(theta) {theta*exp(-0.5*theta^2)}
integrate(integrand, lower = 2, upper = Inf)
```
:::

> **💡 Pistas**
>
> - La priori es mixta: un punto en 0 más una parte continua. Toda esperanza tiene dos sumandos.
> - Las tres pérdidas son rectas en θ: solo necesitas E[θ | y].
> - La pérdida es el negativo de lo que ganas.

**Solución**

**Variable:** $\theta\ge0$ (barriles), $y\in\{y_1,y_2,y_3\}$. Acciones $a_1,a_2,a_3$ = las tres formas de financiar.

:::paso a Paso (a). Priori y pérdidas
? dejarlas bien escritas.
+ La hoja dice $0.1/300000$, pero así la parte continua suma 0.01 y falta probabilidad. Con $0.1/30000$ suma 0.1, como debe
$$\ap{\Pr(\theta=0)=0.9,\qquad f(\theta)=\frac{0.1}{30000}e^{-\theta/30000},\;\theta>0}$$
+ Recursos propios: gana $3\theta$ y pone 100 000
$$L(\theta,a_1)=100000-3\theta$$
+ Recibe 70 000, pone 30 000 y se queda con la mitad
$$L(\theta,a_2)=30000-1.5\theta$$
+ Recibe 120 000 (le sobran 20 000) y se queda con el 10 %
$$L(\theta,a_3)=-20000-0.3\theta$$
+ Una pérdida negativa es una ganancia.
:::

:::paso r Paso (a). Marginal de la prueba
? $f(y)=E[f(y\mid\theta)]$ con la priori.
+ La esperanza tiene el punto en 0 más la integral
$$\pr{f(y)}=0.9\,f(y\mid0)+\int_0^{\infty}f(y\mid\theta)\,\frac{0.1}{30000}e^{-\theta/30000}d\theta$$
+ La integral que se repite, con $c=\frac1{30000}+\frac1{100000}=\frac{13}{300000}$
$$\int_0^{\infty}e^{-\theta/100000}\,\frac{0.1}{30000}e^{-\theta/30000}d\theta=\frac{0.1}{30000\,c}=\frac{1}{13}$$
+ Para $y_1$
$$f(y_1)=0.8\left(0.9+\tfrac1{13}\right)=0.7815$$
+ Para $y_2$ (constante)
$$f(y_2)=0.2$$
+ Para $y_3$: lo que falta para 1. Queda
$$\pr{f(y)=(0.7815,\;0.2,\;0.0185)}$$
:::

:::paso p Paso (a). E[θ | y]
? la media posterior para cada resultado.
+ Partimos de Bayes: el punto $\theta=0$ no aporta al numerador
$$\po{E[\theta\mid y]}=\frac{1}{f(y)}\int_0^{\infty}\theta\,f(y\mid\theta)\,\frac{0.1}{30000}e^{-\theta/30000}d\theta$$
+ Con $\int_0^{\infty}\theta e^{-c\theta}d\theta=1/c^2$
$$\int\theta e^{-\theta/100000}\,\frac{0.1}{30000}e^{-\theta/30000}d\theta=\frac{0.1}{30000\,c^2}=1775.15$$
+ $y_1$
$$E[\theta\mid y_1]=\frac{0.8(1775.15)}{0.7815}=1817.08$$
+ $y_2$ no informa: queda la media de la priori
$$E[\theta\mid y_2]=0.1(30000)=3000$$
+ $y_3$
$$E[\theta\mid y_3]=\frac{0.8(3000-1775.15)}{0.0185}=53076.9$$
:::

:::paso n Paso (a). Pérdidas y regla
? reemplazar $E[\theta\mid y]$ en cada recta.
+ $y_1$
$$\rho=(94549,\;27274,\;-20545)$$
+ $y_2$
$$\rho=(91000,\;25500,\;-20900)$$
+ $y_3$
$$\rho=(-59231,\;-49615,\;-35923)$$
+ Menor de cada una. Queda
$$\boxed{d(y_1)=a_3,\quad d(y_2)=a_3,\quad d(y_3)=a_1}$$
+ Solo si la prueba da $y_3$ conviene arriesgar dinero propio.
:::

:::paso r Paso (b). Riesgo de Bayes
? el promedio de la pérdida elegida.
+ Ponderamos
$$RB=\sum_y\rho(d(y),y)\,\pr{f(y)}$$
```r
# parte continua: cambio de variable u = theta/30000
E.prior <- function(g) 0.9*g(0) + 0.1*integrate(function(u) g(30000*u)*exp(-u), 0, Inf)$value
lik <- list(function(t) 0.8*exp(-t/1e5), function(t) 0.2 + 0*t, function(t) 0.8*(1 - exp(-t/1e5)))
fy <- sapply(lik, E.prior); fy
Epost <- sapply(1:3, function(k) E.prior(function(t) t*lik[[k]](t))/fy[k]); Epost
rho <- rbind(100000 - 3*Epost, 30000 - 1.5*Epost, -20000 - 0.3*Epost); rho
sum(apply(rho, 2, min)*fy)
#> [1] 0.78153846 0.20000000 0.01846154
#> [1]  1817.081  3000.000 53076.923
#>           [,1]   [,2]      [,3]
#> [1,]  94548.76  91000 -59230.77
#> [2,]  27274.38  25500 -49615.38
#> [3,] -20545.12 -20900 -35923.08
#> [1] -21330.3
```
+ Queda: **RB = −21 330 dólares**, es decir, una ganancia esperada de 21 330.
:::


### 8. Pregunta 8: pérdida lineal asimétrica

> **Enunciado**
>
> Hallar el estimador para $\theta$ considerando la función pérdida
>
> $$L(\theta,a)=\begin{cases}k_0(\theta-a)&\text{si }\theta\ge a\\k_1(a-\theta)&\text{si }\theta<a\end{cases}$$
>
> con $k_0>0$ y $k_1>0$.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
~ El profesor no dio código para este tema: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - Parte la integral en el punto θ = a.
> - Al derivar, los términos del borde valen 0 porque (a − a) = 0.
> - La respuesta es un cuantil de la posterior.

**Solución**

**Variable:** $\theta\in\Theta$ con posterior cualquiera $f(\theta\mid y)$; $a$ es el estimador que se busca.

:::paso p Paso (a). Pérdida esperada posterior
? escribir $\rho(a,y)$ en dos tramos.
+ Definición
$$\rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta$$
+ Cortamos en $a$, donde la pérdida cambia de fórmula
$$\rho(a,y)=k_1\int_{-\infty}^{a}(a-\theta)f(\theta\mid y)\,d\theta+k_0\int_{a}^{\infty}(\theta-a)f(\theta\mid y)\,d\theta$$
:::

:::paso n Paso (b). Derivar e igualar a cero
? el $a$ que minimiza.
+ Primer tramo: el borde vale $(a-a)f(a)=0$ y queda la derivada de adentro, que es 1
$$\frac{d}{da}=k_1\int_{-\infty}^{a}f(\theta\mid y)\,d\theta=k_1F(a)$$
+ Segundo tramo: el borde también es 0 y la derivada de adentro es $-1$
$$\frac{d}{da}=-k_0\int_{a}^{\infty}f(\theta\mid y)\,d\theta=-k_0\,[1-F(a)]$$
+ Sumamos e igualamos a cero
$$k_1F(a)-k_0+k_0F(a)=0$$
+ Despejamos $F(a)$
$$F(a)=\frac{k_0}{k_0+k_1}$$
+ La segunda derivada es $(k_0+k_1)f(a\mid y)\ge0$: es mínimo. Queda
$$\boxed{\hat\theta=F^{-1}_{\theta\mid y}\left(\frac{k_0}{k_0+k_1}\right)}$$
:::

:::paso n Qué significa
? revisar el resultado.
+ Si $k_0=k_1$ sale la mediana, que es el caso del valor absoluto
$$F(\hat\theta)=\tfrac12$$
+ Si quedarse corto cuesta más ($k_0>k_1$), el estimador sube
$$k_0=3,\,k_1=1\;\Rightarrow\;\hat\theta=\text{cuantil }0.75$$
:::


### 9. Pregunta 9: pérdida cuadrática ponderada

> **Enunciado**
>
> Hallar el estimador para $\theta$ considerando la función pérdida $L(\theta,a)=w(\theta)\,(a-\theta)^2$.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
~ El profesor no dio código para este tema: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - w(θ) no depende de a: al derivar se queda como está.
> - Separa la integral en dos.
> - Este resultado sirve para las preguntas 20, 21 y 22.

**Solución**

**Variable:** $\theta\in\Theta$ con posterior $f(\theta\mid y)$ y un peso $w(\theta)>0$.

:::paso p Paso (a). Pérdida esperada posterior
? $\rho(a,y)$.
+ Definición
$$\rho(a,y)=\int_\Theta w(\theta)(a-\theta)^2\,\po{f(\theta\mid y)}\,d\theta$$
:::

:::paso n Paso (b). Derivar e igualar a cero
? el $a$ que minimiza.
+ Derivamos respecto de $a$ dentro de la integral
$$\frac{d\rho}{da}=\int_\Theta 2\,w(\theta)(a-\theta)f(\theta\mid y)\,d\theta=0$$
+ Cancelamos el 2 y separamos; $a$ es constante para la integral
$$a\int w(\theta)f(\theta\mid y)\,d\theta=\int\theta\,w(\theta)f(\theta\mid y)\,d\theta$$
+ Cada integral es una esperanza posterior. Queda
$$\boxed{\hat\theta=\frac{E[\theta\,w(\theta)\mid y]}{E[w(\theta)\mid y]}}$$
+ La segunda derivada es $2E[w(\theta)\mid y]>0$: es mínimo
$$\frac{d^2\rho}{da^2}>0$$
+ Con $w(\theta)=1$ vuelve la media posterior.
:::


### 10. Pregunta 10: clientes sospechosos de lavado

> **Enunciado**
>
> $\theta$ es la probabilidad de que un cliente sea considerado sospechoso, con priori beta(9, 11).
>
> **a.** Hallar la posterior si en 15 clientes hubo 7 sospechosos. **b.** Estimar $\theta$ con pérdida cuadrática, valor absoluto y 0-1. **c.** Intervalo central y de máxima densidad posterior del 98 %. **d.** Probar si $\theta$ es mayor que 50 %: odds a priori, odds posterior y factor de Bayes.

:::dist
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Intervalo central @ \Pr(\theta<q_1\mid y)=\Pr(\theta>q_2\mid y)=\alpha/2
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ BI @ y\mid\theta @ n @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid y @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20: estimadores, intervalos, pruebas de hipótesis)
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
:::

> **💡 Pistas**
>
> - Beta con Binomial: se suman éxitos a α y fracasos a β.
> - Media y moda de la Beta están en la tabla de Gelman.
> - La pregunta afirma «mayor del 50 %»: esa es H₁.

**Solución**

**Variable:** $y$: clientes sospechosos entre 15, $y\in\{0,1,\dots,15\}$, $y=7$. $\theta\in(0,1)$.

:::paso p Paso (a). Posterior
? $f(\theta\mid y)$.
+ F.V. (lo que tiene θ)
$$\fu{y\mid\theta\sim\mathcal{BI}(15,\theta)}\;\Rightarrow\;\ve{L(\theta\mid y)\propto\theta^{7}(1-\theta)^{8}}$$
+ A priori
$$\ap{f(\theta)\propto\theta^{9-1}(1-\theta)^{11-1}}$$
+ Multiplicamos sumando exponentes
$$\po{f(\theta\mid y)\propto\theta^{16-1}(1-\theta)^{19-1}}$$
+ Queda
$$\boxed{\po{\theta\mid y\sim\mathcal{BE}(16,\;19)}}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? $\hat\theta$ con pérdida cuadrática, valor absoluto y 0-1.
+ Cuadrática: la **media** posterior
$$E[\theta\mid y]=\frac{16}{35}=0.4571$$
+ Valor absoluto: la **mediana** posterior, el valor que deja 0.5 a cada lado. No tiene fórmula cerrada: se pide el cuantil
+ 0-1: la **moda** posterior
$$\text{Moda}=\frac{16-1}{35-2}=\frac{15}{33}=0.4545$$
```r
alpha.n <- 9 + 7          # cambia: Beta en vez de Gamma
beta.n <- 11 + 15 - 7
c(alpha.n/(alpha.n + beta.n), qbeta(0.5, alpha.n, beta.n), (alpha.n - 1)/(alpha.n + beta.n - 2))
#> [1] 0.4571429 0.4563173 0.4545455
```
+ Queda: **0.4571**, **0.4563** y **0.4545**.
:::

:::paso p Paso (c). Intervalos del 98 %
? el intervalo central y el de máxima densidad posterior (HPD).
+ **Central:** deja la misma probabilidad en cada cola
$$\Pr(\theta<q_1\mid\y)=\Pr(\theta>q_2\mid\y)=\frac{0.02}{2}$$
+ **HPD:** contiene los valores de mayor densidad, así que es el más corto. Se calcula con `hpd`, como en el código del profesor
```r
c(qbeta(0.01, alpha.n, beta.n), qbeta(0.99, alpha.n, beta.n))   # cambia: qbeta
library(TeachingDemos)
hpd(qbeta, shape1 = alpha.n, shape2 = beta.n, conf = 0.98)
#> [1] 0.2709096 0.6504720
#> [1] 0.2693377 0.6488234
```
+ Queda: central **(0.2709, 0.6505)** y HPD **(0.2693, 0.6488)**.
:::

:::paso n Paso (d). Prueba de hipótesis
? odds a priori, odds posterior y factor de Bayes.
+ Planteamos (H₁ es lo que se quiere afirmar)
$$H_0:\theta\le0.5\qquad H_1:\theta>0.5$$
+ Probabilidades antes de ver los datos (con la priori) y después (con la posterior)
$$\pi_i=\Pr(H_i)\text{ con }\ap{f(\theta)},\qquad\alpha_i=\Pr(H_i\mid\y)\text{ con }\po{f(\theta\mid\y)}$$
+ Definiciones
$$\text{odds a priori}=\frac{\pi_1}{\pi_0},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0},\qquad B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
## Odds a priori
pi.1 <- pbeta(0.5, 9, 11, lower.tail = FALSE)   # cambia: H1 es theta > 0.5
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
## Odds posterior
alpha.1 <- pbeta(0.5, alpha.n, beta.n, lower.tail = FALSE)
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
## Factor de Bayes
B <- odds.posterior/odds.priori
c(alpha.0, alpha.1)
odds.priori
odds.posterior
B
#> [1] 0.6962043 0.3037957
#> [1] 0.4788589
#> [1] 0.4363599
#> [1] 0.9112496
```
+ Queda: odds a priori **0.4789**, odds posterior **0.4364**, $B=$ **0.911**. No se puede afirmar que sea mayor de 50 %: $H_0$ sigue siendo más probable (evidencia débil, a favor de $H_0$).
:::


### 11. Pregunta 11: horas de voluntariado

> **Enunciado**
>
> Se mide el tiempo (en **miles** de horas) de trabajo voluntario al mes. En una muestra de 5 estudiantes la media fue de ocho **horas**. La distribución fundamental es exponencial con parámetro $\theta$, con priori proporcional a $\theta^3e^{-2\theta}$.
>
> **a.** Hallar la posterior. **b.** Estimar $\theta$ con las tres pérdidas. **c.** Intervalos central y HPD del 94 %. **d.** Probar $H_0:\theta\le2.5$ contra $H_1:\theta>2.5$: odds a priori, odds posterior y factor de Bayes.

:::dist
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Intervalo central @ \Pr(\theta<q_1\mid y)=\Pr(\theta>q_2\mid y)=\alpha/2
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ E @ y\mid\theta @ \theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20: estimadores, intervalos, pruebas de hipótesis)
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
:::

> **💡 Pistas**
>
> - Cuidado con las unidades: 8 horas son 0.008 miles de horas.
> - Reconoce la priori por su núcleo: θ^(α−1)·e^(−βθ).
> - En la F.V. de la exponencial solo importa la suma de los datos.

**Solución**

**Variable:** $y$: tiempo de voluntariado en miles de horas, $y>0$; $n=5$, $\bar y=0.008$, $\sum y_i=0.04$. $\theta>0$.

:::paso p Paso (a). Posterior
? $f(\theta\mid\y)$.
+ F.V.
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}}\;\Rightarrow\;\ve{L(\theta\mid\y)=\theta^{5}e^{-0.04\,\theta}}$$
+ A priori: $\theta^{3}=\theta^{4-1}$, o sea $G(4,2)$
$$\ap{f(\theta)\propto\theta^{4-1}e^{-2\theta}}$$
+ Multiplicamos
$$\po{f(\theta\mid\y)\propto\theta^{9-1}e^{-2.04\,\theta}}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim G(9,\;2.04)}}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? $\hat\theta$ con pérdida cuadrática, valor absoluto y 0-1.
+ Cuadrática: la **media** posterior
$$E=\frac{9}{2.04}=4.4118$$
+ Valor absoluto: la **mediana** posterior, el valor que deja 0.5 a cada lado. No tiene fórmula cerrada: se pide el cuantil
+ 0-1: la **moda** posterior
$$\text{Moda}=\frac{9-1}{2.04}=3.9216$$
```r
alpha.n <- 4 + 5                # cambia: priori G(4,2), n = 5
beta.n <- 2 + 5*0.008           # cambia: suma en miles de horas
theta.est.1 <- alpha.n/beta.n
theta.est.2 <- qgamma(0.5, shape = alpha.n, rate = beta.n)
theta.est.3 <- (alpha.n - 1)/beta.n
c(theta.est.1, theta.est.2, theta.est.3)
#> [1] 4.411765 4.249486 3.921569
```
+ Queda: **4.4118**, **4.2495** y **3.9216**.
:::

:::paso p Paso (c). Intervalos del 94 %
? el intervalo central y el de máxima densidad posterior (HPD).
+ **Central:** deja la misma probabilidad en cada cola
$$\Pr(\theta<q_1\mid\y)=\Pr(\theta>q_2\mid\y)=\frac{0.06}{2}$$
+ **HPD:** contiene los valores de mayor densidad, así que es el más corto. Se calcula con `hpd`, como en el código del profesor
```r
q1 <- qgamma(0.03, shape = alpha.n, rate = beta.n)   # cambia: cola de 0.03
q2 <- qgamma(0.97, shape = alpha.n, rate = beta.n)
c(q1, q2)
library(TeachingDemos)
hpd(qgamma, shape = alpha.n, rate = beta.n, conf = 0.94)   # cambia: nivel
#> [1] 2.086271 7.559983
#> [1] 1.840867 7.176402
```
+ Queda: central **(2.086, 7.560)** y HPD **(1.841, 7.176)**.
:::

:::paso n Paso (d). Prueba de hipótesis
? odds a priori, odds posterior y factor de Bayes.
+ Planteamos (H₁ es lo que se quiere afirmar)
$$H_0:\theta\le2.5\qquad H_1:\theta>2.5$$
+ Probabilidades antes de ver los datos (con la priori) y después (con la posterior)
$$\pi_i=\Pr(H_i)\text{ con }\ap{f(\theta)},\qquad\alpha_i=\Pr(H_i\mid\y)\text{ con }\po{f(\theta\mid\y)}$$
+ Definiciones
$$\text{odds a priori}=\frac{\pi_1}{\pi_0},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0},\qquad B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
## Odds a priori
pi.1 <- pgamma(2.5, shape = 4, rate = 2, lower.tail = FALSE)   # cambia: H1 es theta > 2.5
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
## Odds posterior
alpha.1 <- pgamma(2.5, shape = alpha.n, rate = beta.n, lower.tail = FALSE)
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
## Factor de Bayes
B <- odds.posterior/odds.priori
c(alpha.0, alpha.1)
odds.priori
odds.posterior
B
#> [1] 0.07481764 0.92518236
#> [1] 0.3605922
#> [1] 12.36583
#> [1] 34.29312
```
+ Queda: odds a priori **0.3606**, odds posterior **12.37**, $B=$ **34.29**: evidencia **muy fuerte** a favor de $H_1$.
:::


### 12. Pregunta 12: prueba de inteligencia

> **Enunciado**
>
> La nota de un niño en una prueba es $\text{normal}(\theta,100)$, donde $\theta$ es su verdadero IQ, y $\theta\sim\text{normal}(100,225)$.
>
> **a.** Si obtiene 115, calcular la posterior. **b.** Intervalo de máxima densidad posterior del 95 %. **c.** Probar $H_0:\theta\le100$ contra $H_1:\theta>100$: probabilidad posterior de cada hipótesis, odds a priori y odds posterior.

:::dist
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
Posterior @ N @ \theta\mid y @ \mu_1 @ \tau_1^2
```r
 # código del profesor (Ejemplo 20: intervalos, pruebas de hipótesis)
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

 # código del profesor (Ejemplo 7, capítulo 2)
y <- c(3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9)
sigma2 <- 25
n <- length(y)
mu.0 <- 0
tau2.0 <- 100

mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n

 # Pregunta 2: Probabilidad posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n))

 # Pregunta 3: Probabilidad predictiva posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))
```
:::

> **💡 Pistas**
>
> - Una sola observación.
> - En una normal el HPD y el central coinciden, por simetría.
> - La priori está centrada en 100: los odds a priori son 1.

**Solución**

**Variable:** $y\in\mathbb R$: nota, $y=115$, $n=1$. $\theta\in\mathbb R$: IQ verdadero.

:::paso p Paso (a). Posterior
? $f(\theta\mid y)$ completando cuadrados.
+ Multiplicamos F.V. y priori
$$\po{f(\theta\mid y)}\propto\ve{\exp\left\{-\frac{(115-\theta)^2}{200}\right\}}\,\ap{\exp\left\{-\frac{(\theta-100)^2}{450}\right\}}$$
+ Desarrollando, lo que acompaña a $\theta^2$ y a $\theta$
$$\propto\exp\left\{-\frac12\left[\theta^2\left(\tfrac1{100}+\tfrac1{225}\right)-2\theta\left(\tfrac{115}{100}+\tfrac{100}{225}\right)\right]\right\}$$
+ Varianza posterior: el inverso de lo que multiplica a $\theta^2$
$$\tau_1^2=\left(\tfrac1{100}+\tfrac1{225}\right)^{-1}=\frac{900}{13}=69.2308$$
+ Media: lo que multiplica a $\theta$, por la varianza
$$\mu_1=69.2308\left(1.15+0.4444\right)=110.3846$$
+ Queda
$$\boxed{\po{\theta\mid y\sim N(110.3846,\;69.2308)}}$$
:::

:::paso p Paso (b). HPD del 95 %
? la región más densa con 95 % de probabilidad.
+ La normal es simétrica con un solo pico: el HPD es el intervalo central
$$\mu_1\pm1.96\,\tau_1=110.3846\pm1.96\sqrt{69.2308}$$
```r
mu.1 <- 110.3846154; tau.1 <- sqrt(900/13)
qnorm(c(0.025, 0.975), mean = mu.1, sd = tau.1)
#> [1]  94.07673 126.69250
```
+ Queda: **(94.08, 126.69)**.
:::

:::paso n Paso (c). Prueba de hipótesis
? odds a priori, odds posterior y factor de Bayes.
+ Planteamos (H₁ es lo que se quiere afirmar)
$$H_0:\theta\le100\qquad H_1:\theta>100$$
+ Probabilidades antes de ver los datos (con la priori) y después (con la posterior)
$$\pi_i=\Pr(H_i)\text{ con }\ap{f(\theta)},\qquad\alpha_i=\Pr(H_i\mid\y)\text{ con }\po{f(\theta\mid\y)}$$
+ Definiciones
$$\text{odds a priori}=\frac{\pi_1}{\pi_0},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0},\qquad B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
## Odds a priori
pi.1 <- pnorm(100, 100, 15, lower.tail = FALSE)   # cambia: priori N(100, 225)
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
## Odds posterior
alpha.1 <- pnorm(100, mu.1, tau.1, lower.tail = FALSE)
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
## Factor de Bayes
B <- odds.posterior/odds.priori
c(alpha.0, alpha.1)
odds.priori
odds.posterior
B
#> [1] 0.1060017 0.8939983
#> [1] 1
#> [1] 8.43381
#> [1] 8.43381
```
+ Queda: $\Pr(H_0\mid y)=0.106$, $\Pr(H_1\mid y)=0.894$; odds a priori **1**, odds posterior **8.43**, $B=$ **8.43**: evidencia moderada de que está sobre el promedio.
:::


### 13. Pregunta 13: tiempo de espera en caja

> **Enunciado**
>
> El tiempo de espera en minutos es exponencial con parámetro $\lambda$, con priori gamma(1, 1). En 10 registros la media fue 5.25 (desviación estándar 44.95).
>
> **a.** Hallar la posterior. **b.** Estimar $\lambda$ con las tres pérdidas. **c.** Intervalos central y HPD del 92 %. **d.** El gerente afirma que el tiempo **medio** de espera es menor a 7 minutos: plantear las hipótesis y calcular odds y factor de Bayes.

:::dist
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Intervalo central @ \Pr(\theta<q_1\mid y)=\Pr(\theta>q_2\mid y)=\alpha/2
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ E @ y\mid\lambda @ \lambda
A priori @ G @ \lambda @ \alpha @ \beta
Posterior @ G @ \lambda\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20: estimadores, intervalos, pruebas de hipótesis)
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
:::

> **💡 Pistas**
>
> - La desviación estándar no se usa.
> - El tiempo medio de una exponencial es 1/λ.
> - «Media menor que 7» es «λ mayor que 1/7».

**Solución**

**Variable:** $y$: minutos de espera, $y>0$; $n=10$, $\sum y_i=52.5$. $\lambda>0$.

:::paso p Paso (a). Posterior
? $f(\lambda\mid\y)$.
+ F.V.
$$\fu{f(y\mid\lambda)=\lambda e^{-\lambda y}}\;\Rightarrow\;\ve{L(\lambda\mid\y)=\lambda^{10}e^{-52.5\lambda}}$$
+ A priori $G(1,1)$
$$\ap{f(\lambda)\propto e^{-\lambda}}$$
+ Multiplicamos
$$\po{f(\lambda\mid\y)\propto\lambda^{11-1}e^{-53.5\lambda}}$$
+ Queda
$$\boxed{\po{\lambda\mid\y\sim G(11,\;53.5)}}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? $\hat\lambda$ con pérdida cuadrática, valor absoluto y 0-1.
+ Cuadrática: la **media** posterior
$$E=\frac{11}{53.5}=0.2056$$
+ Valor absoluto: la **mediana** posterior, el valor que deja 0.5 a cada lado. No tiene fórmula cerrada: se pide el cuantil
+ 0-1: la **moda** posterior
$$\text{Moda}=\frac{10}{53.5}=0.1869$$
```r
alpha.n <- 1 + 10          # cambia: priori G(1,1), n = 10
beta.n <- 1 + 10*5.25      # cambia: suma de los datos
theta.est.1 <- alpha.n/beta.n
theta.est.2 <- qgamma(0.5, shape = alpha.n, rate = beta.n)
theta.est.3 <- (alpha.n - 1)/beta.n
c(theta.est.1, theta.est.2, theta.est.3)
#> [1] 0.2056075 0.1994116 0.1869159
```
+ Queda: **0.2056**, **0.1994** y **0.1869**.
:::

:::paso p Paso (c). Intervalos del 92 %
? el intervalo central y el de máxima densidad posterior (HPD).
+ **Central:** deja la misma probabilidad en cada cola
$$\Pr(\theta<q_1\mid\y)=\Pr(\theta>q_2\mid\y)=\frac{0.08}{2}$$
+ **HPD:** contiene los valores de mayor densidad, así que es el más corto. Se calcula con `hpd`, como en el código del profesor
```r
q1 <- qgamma(0.04, shape = alpha.n, rate = beta.n)   # cambia: cola de 0.04
q2 <- qgamma(0.96, shape = alpha.n, rate = beta.n)
c(q1, q2)
library(TeachingDemos)
hpd(qgamma, shape = alpha.n, rate = beta.n, conf = 0.92)   # cambia: nivel
#> [1] 0.1109374 0.3258622
#> [1] 0.1010202 0.3115055
```
+ Queda: central **(0.1109, 0.3259)** y HPD **(0.1010, 0.3115)**.
:::

:::paso n Paso (d). Prueba de hipótesis
? odds a priori, odds posterior y factor de Bayes.
+ Planteamos (H₁ es lo que se quiere afirmar)
$$H_0:\lambda\le\tfrac17\qquad H_1:\lambda>\tfrac17$$
+ Probabilidades antes de ver los datos (con la priori) y después (con la posterior)
$$\pi_i=\Pr(H_i)\text{ con }\ap{f(\theta)},\qquad\alpha_i=\Pr(H_i\mid\y)\text{ con }\po{f(\theta\mid\y)}$$
+ El tiempo medio es $E[y\mid\lambda]=1/\lambda$
$$\frac1\lambda<7\iff\lambda>\frac17$$
+ Definiciones
$$\text{odds a priori}=\frac{\pi_1}{\pi_0},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0},\qquad B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
## Odds a priori
pi.1 <- pgamma(1/7, shape = 1, rate = 1, lower.tail = FALSE)   # cambia: H1 es media < 7, o sea lambda > 1/7
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
## Odds posterior
alpha.1 <- pgamma(1/7, shape = alpha.n, rate = beta.n, lower.tail = FALSE)
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
## Factor de Bayes
B <- odds.posterior/odds.priori
c(alpha.0, alpha.1)
odds.priori
odds.posterior
B
#> [1] 0.1503125 0.8496875
#> [1] 6.511901
#> [1] 5.652806
#> [1] 0.8680731
```
+ Queda: odds a priori **6.512**, odds posterior **5.653**, $B=$ **0.868**. La afirmación es unas 5.7 veces más probable que su contraria, aunque los datos casi no cambiaron lo que ya se creía ($B\approx1$).
:::


### 14. Pregunta 14: bolsas de arroz

> **Enunciado**
>
> Los pesos de las bolsas deberían ser normales con media 1000 g y desviación estándar 10 g. En 10 bolsas se obtuvo: 1017, 1019, 998, 1013, 1014, 982, 1030, 1001, 1003 y 991.
>
> **a.** Hallar la posterior con priori para la media normal(1000, 100). **b.** Intervalo de máxima densidad posterior del 90 %.

:::dist
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
Posterior @ N @ \theta\mid\underline{y} @ \mu_1 @ \tau_1^2
```r
 # código del profesor (Ejemplo 20: intervalos)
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

 # código del profesor (Ejemplo 7, capítulo 2)
y <- c(3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9)
sigma2 <- 25
n <- length(y)
mu.0 <- 0
tau2.0 <- 100

mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n

 # Pregunta 2: Probabilidad posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n))

 # Pregunta 3: Probabilidad predictiva posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))
```
:::

> **💡 Pistas**
>
> - La varianza fundamental es conocida: 100.
> - En la normal(1000, 100) el segundo número es la varianza.
> - Las precisiones se suman.

**Solución**

**Variable:** $y$: peso en gramos, $y\in\mathbb R$; $n=10$, $\bar y=1006.8$. $\theta$: media del proceso.

:::paso p Paso (a). Posterior
? $f(\theta\mid\y)$.
+ F.V.: la suma de cuadrados se parte en $\sum(y_i-\bar y)^2+n(\bar y-\theta)^2$ y solo la segunda tiene θ
$$\ve{L(\theta\mid\y)\propto\exp\left\{-\frac{10(\theta-1006.8)^2}{2(100)}\right\}}$$
+ A priori
$$\ap{f(\theta)\propto\exp\left\{-\frac{(\theta-1000)^2}{2(100)}\right\}}$$
+ Multiplicamos y juntamos $\theta^2$ y $\theta$
$$\po{f(\theta\mid\y)}\propto\exp\left\{-\frac12\left[\theta^2\left(\tfrac{10}{100}+\tfrac1{100}\right)-2\theta\left(\tfrac{10(1006.8)}{100}+\tfrac{1000}{100}\right)\right]\right\}$$
+ Varianza y media posteriores
$$\tau_1^2=\frac{100}{11}=9.0909,\qquad\mu_1=\tau_1^2(100.68+10)=1006.18$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim N(1006.18,\;9.09)}}$$
:::

:::paso p Paso (b). HPD del 90 %
? la región más densa.
+ Normal simétrica: coincide con el central
$$1006.18\pm1.645\sqrt{9.0909}$$
```r
y <- c(1017,1019,998,1013,1014,982,1030,1001,1003,991)
tau2.1 <- 1/(1/100 + length(y)/100)                     # cambia: normal en vez de gamma
mu.1 <- tau2.1*(1000/100 + sum(y)/100)
c(mu.1, tau2.1)
library(TeachingDemos)
hpd(qnorm, mean = mu.1, sd = sqrt(tau2.1), conf = 0.90)
#> [1] 1006.181818    9.090909
#> [1] 1001.222 1011.141
```
+ Queda: **(1001.22, 1011.14)**. El 1000 de diseño queda fuera: la máquina estaría llenando de más.
:::


### 15. Pregunta 15: tiempo de respuesta de un microservicio

> **Enunciado**
>
> El tiempo de respuesta (segundos) tiene densidad
> $$f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\exp\left\{-\frac{y^2}{2\theta}\right\},\qquad y>0,\;\theta>0$$
> Se registran 5 tiempos: 1.31, 2.16, 1.83, 3.21 y 2.91. La priori de $\theta$ es sesgada a la derecha, con media 4 y punto más alto en $\theta=2$; se usa una gamma inversa. Sugerencia: `qinvgamma` de `extraDistr`.
>
> **a.** Posterior. **b.** Estimadores con las tres pérdidas. **c.** Intervalos central y HPD del 90 %. **d.** Probar $H_0:\theta\le2$ contra $H_1:2<\theta\le4$: odds posterior y factor de Bayes.

:::dist
= Fundamental (la del enunciado) @ \fu{f(y\mid\theta)=\sqrt{\frac{2}{\pi\theta}}\,e^{-y^2/(2\theta)}},\quad y>0
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Intervalo central @ \Pr(\theta<q_1\mid y)=\Pr(\theta>q_2\mid y)=\alpha/2
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
A priori @ GI @ \theta @ \alpha @ \beta
Posterior @ GI @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20: estimadores, intervalos, pruebas de hipótesis)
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
:::

> **💡 Pistas**
>
> - «Punto más alto» es la moda.
> - Cada densidad aporta θ^(−1/2).
> - En d las hipótesis no cubren todo: los odds siguen siendo el cociente α₁/α₀.

**Solución**

**Variable:** $y$: tiempo de respuesta, $y>0$; $n=5$, $\sum y_i^2=28.5028$. $\theta>0$.

:::paso a Paso (a). La priori a partir de la media y la moda
? $\alpha$ y $\beta$.
+ Media y moda de la Gamma inversa (tabla de Gelman)
$$\frac{\beta}{\alpha-1}=4,\qquad\frac{\beta}{\alpha+1}=2$$
+ Despejamos $\beta$ en ambas e igualamos
$$4(\alpha-1)=2(\alpha+1)$$
+ Queda
$$\ap{\alpha=3,\;\beta=8}$$
:::

:::paso p Paso (a). Posterior
? $f(\theta\mid\y)$.
+ F.V.: se multiplican las cinco densidades; las constantes se van
$$\ve{L(\theta\mid\y)\propto\theta^{-5/2}\exp\left\{-\frac{\sum y_i^2}{2\theta}\right\}}$$
+ A priori $\mathcal{GI}(3,8)$
$$\ap{f(\theta)\propto\theta^{-(3+1)}e^{-8/\theta}}$$
+ Multiplicamos
$$\po{f(\theta\mid\y)\propto\theta^{-(3+\frac52+1)}\exp\left\{-\frac{8+28.5028/2}{\theta}\right\}}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{GI}(5.5,\;22.2514)}}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? $\hat\theta$ con pérdida cuadrática, valor absoluto y 0-1.
+ Cuadrática: la **media** posterior
$$E=\frac{22.2514}{4.5}=4.9447$$
+ Valor absoluto: la **mediana** posterior, el valor que deja 0.5 a cada lado. No tiene fórmula cerrada: se pide el cuantil
+ 0-1: la **moda** posterior
$$\text{Moda}=\frac{22.2514}{6.5}=3.4233$$
```r
y <- c(1.31,2.16,1.83,3.21,2.91)
alpha.n <- 3 + length(y)/2      # cambia: priori GI(3,8)
beta.n <- 8 + sum(y^2)/2
c(alpha.n, beta.n)
library(extraDistr)
c(beta.n/(alpha.n - 1), qinvgamma(0.5, alpha.n, beta.n), beta.n/(alpha.n + 1))
#> [1]  5.5000 22.2514
#> [1] 4.944756 4.303530 3.423292
```
+ Queda: **4.9447**, **4.3035** y **3.4233**.
:::

:::paso p Paso (c). Intervalos del 90 %
? el intervalo central y el de máxima densidad posterior (HPD).
+ **Central:** deja la misma probabilidad en cada cola
$$\Pr(\theta<q_1\mid\y)=\Pr(\theta>q_2\mid\y)=\frac{0.10}{2}$$
+ **HPD:** contiene los valores de mayor densidad, así que es el más corto. Se calcula con `hpd`, como en el código del profesor
```r
c(qinvgamma(0.05, alpha.n, beta.n), qinvgamma(0.95, alpha.n, beta.n))   # cambia: qinvgamma
library(TeachingDemos)
hpd(qinvgamma, alpha = alpha.n, beta = beta.n, conf = 0.9)
#> [1] 2.261880 9.727785
#> [1] 1.743203 8.170592
```
+ Queda: central **(2.262, 9.728)** y HPD **(1.743, 8.171)**.
:::

:::paso n Paso (d). Prueba de hipótesis
? odds a priori, odds posterior y factor de Bayes.
+ Planteamos (H₁ es lo que se quiere afirmar)
$$H_0:\theta\le2\qquad H_1:2<\theta\le4$$
+ Probabilidades antes de ver los datos (con la priori) y después (con la posterior)
$$\pi_i=\Pr(H_i)\text{ con }\ap{f(\theta)},\qquad\alpha_i=\Pr(H_i\mid\y)\text{ con }\po{f(\theta\mid\y)}$$
+ Definiciones
$$\text{odds a priori}=\frac{\pi_1}{\pi_0},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0},\qquad B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
p <- function(a, b) c(pinvgamma(2, a, b), pinvgamma(4, a, b) - pinvgamma(2, a, b))   # cambia: H1 es un tramo
pi <- p(3, 8); alpha <- p(alpha.n, beta.n)
alpha
odds.priori <- pi[2]/pi[1]
odds.posterior <- alpha[2]/alpha[1]
odds.priori
odds.posterior
odds.posterior/odds.priori
#> [1] 0.02249637 0.41029708
#> [1] 1.841945
#> [1] 18.23837
#> [1] 9.901693
```
+ Queda: odds posterior **18.24**, $B=$ **9.90**: se decide por $H_1$, con evidencia moderada (casi fuerte).
:::


### 16. Pregunta 16: rugosidad de piezas pulidas

> **Enunciado**
>
> La medida de calidad tiene densidad $f(y\mid\theta)=\dfrac{y}{\theta}\exp\left\{-\dfrac{y^2}{2\theta}\right\}$. Cinco observaciones: 1.31, 2.16, 1.82, 3.21 y 2.81. La priori es gamma inversa con media 4 y punto más alto en 2.
>
> **a.** Posterior. **b.** Estimadores con las tres pérdidas. **c.** El proceso está bajo control si $\theta$ no supera 3. Calcular el odds posterior. ¿Se puede afirmar que está bajo control?

:::dist
= Fundamental (la del enunciado) @ \fu{f(y\mid\theta)=\frac y\theta\,e^{-y^2/(2\theta)}},\quad y>0
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
A priori @ GI @ \theta @ \alpha @ \beta
Posterior @ GI @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20: estimadores, pruebas de hipótesis)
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
:::

> **💡 Pistas**
>
> - Misma priori que la pregunta 15.
> - Ahora cada densidad aporta θ^(−1), no θ^(−1/2).
> - Di con claridad qué hipótesis va en el numerador del odds.

**Solución**

**Variable:** $y$: índice de rugosidad, $y>0$; $n=5$, $\sum y_i^2=27.8943$. $\theta>0$.

:::paso a Paso (a). La priori a partir de la media y la moda
? $\alpha$ y $\beta$.
+ Media y moda de la Gamma inversa (tabla de Gelman)
$$\frac{\beta}{\alpha-1}=4,\qquad\frac{\beta}{\alpha+1}=2$$
+ Despejamos $\beta$ en ambas e igualamos
$$4(\alpha-1)=2(\alpha+1)$$
+ Queda
$$\ap{\alpha=3,\;\beta=8}$$
:::

:::paso p Paso (a). Posterior
? $f(\theta\mid\y)$.
+ F.V.: $\prod y_i$ no tiene θ
$$\ve{L(\theta\mid\y)\propto\theta^{-5}\exp\left\{-\frac{\sum y_i^2}{2\theta}\right\}}$$
+ Multiplicamos con la priori
$$\po{f(\theta\mid\y)\propto\theta^{-(8+1)}\exp\left\{-\frac{8+27.8943/2}{\theta}\right\}}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{GI}(8,\;21.9472)}}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? $\hat\theta$ con pérdida cuadrática, valor absoluto y 0-1.
+ Cuadrática: la **media** posterior
$$E=\frac{21.9472}{7}=3.1353$$
+ Valor absoluto: la **mediana** posterior, el valor que deja 0.5 a cada lado. No tiene fórmula cerrada: se pide el cuantil
+ 0-1: la **moda** posterior
$$\text{Moda}=\frac{21.9472}{9}=2.4386$$
```r
y <- c(1.31,2.16,1.82,3.21,2.81)
alpha.n <- 3 + length(y)
beta.n <- 8 + sum(y^2)/2
c(alpha.n, beta.n)
library(extraDistr)
c(beta.n/(alpha.n - 1), qinvgamma(0.5, alpha.n, beta.n), beta.n/(alpha.n + 1))
#> [1]  8.00000 21.94715
#> [1] 3.135307 2.861708 2.438572
```
+ Queda: **3.135**, **2.862** y **2.439**.
:::

:::paso n Paso (c). Prueba de hipótesis
? odds a priori, odds posterior y factor de Bayes.
+ Planteamos (H₁ es lo que se quiere afirmar)
$$H_0:\theta>3\text{ (fuera de control)}\qquad H_1:\theta\le3\text{ (bajo control)}$$
+ Probabilidades antes de ver los datos (con la priori) y después (con la posterior)
$$\pi_i=\Pr(H_i)\text{ con }\ap{f(\theta)},\qquad\alpha_i=\Pr(H_i\mid\y)\text{ con }\po{f(\theta\mid\y)}$$
+ Definiciones
$$\text{odds a priori}=\frac{\pi_1}{\pi_0},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0},\qquad B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
## Odds a priori
pi.1 <- pinvgamma(3, 3, 8)   # cambia: aqui H1 es «bajo control», theta <= 3
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
## Odds posterior
alpha.1 <- pinvgamma(3, alpha.n, beta.n)
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
## Factor de Bayes
B <- odds.posterior/odds.priori
c(alpha.0, alpha.1)
odds.priori
odds.posterior
B
#> [1] 0.4482199 0.5517801
#> [1] 1.007326
#> [1] 1.231048
#> [1] 1.222094
```
+ Queda: odds posterior **1.231** a favor de estar bajo control ($\Pr(\theta\le3\mid\y)=0.552$), $B=$ **1.22**. Se puede decir que es lo **más probable**, pero por muy poco: la evidencia es débil. (Si se escriben las hipótesis al revés, el odds es $1/1.231=0.812$.)
:::


### 17. Pregunta 17: variabilidad de tornillos

> **Enunciado**
>
> Una máquina produce tornillos cuya longitud es normal con media 4 cm. En 12 tornillos se midió:
>
> | 4.990 | 5.018 | 4.991 | 4.995 | 5.022 | 4.997 |
> |---|---|---|---|---|---|
> | 4.995 | 5.009 | 4.972 | 4.991 | 5.004 | 5.022 |
>
> **a.** Posterior con $\sigma^2\sim\chi^2\text{-inv esc}(\nu_0=5,\sigma_0^2=0.065)$. **b.** Estimadores de $\sigma^2$ con las tres pérdidas. **c.** HPD del 96 % para $\sigma^2$. **d.** Evaluar $\sigma\le0.8$ contra $0.8<\sigma<1.1$: hipótesis, odds posterior y conclusión.

:::dist
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ N @ y\mid\sigma^2 @ \mu @ \sigma^2
A priori @ CI @ \sigma^2 @ \nu_0 @ \sigma_0^2
Posterior @ CI @ \sigma^2\mid\underline{y} @ \nu_n @ \sigma_n^2
```r
 # código del profesor (Ejemplo 20: intervalos, pruebas de hipótesis)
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
:::

> **💡 Pistas**
>
> - La media es conocida: la suma de cuadrados se toma respecto de ella, no de ȳ.
> - χ²-inv(ν, σ²) es una GI(ν/2, νσ²/2): así se usan qinvgamma y pinvgamma.
> - Las hipótesis hablan de σ; pásalas a σ² elevando al cuadrado.

**Solución**

⚠️ **Revisa el enunciado:** dice media **4** cm, pero los datos rondan **5**. Se resuelve con 4, como está escrito, porque las hipótesis del apartado d solo tienen sentido así (con 5, $\sigma$ saldría cercana a 0.014 y ambas serían imposibles).

**Variable:** $y$: longitud (cm); $n=12$, $\mu=4$ conocida, $\sum(y_i-4)^2=12.0145$. $\sigma^2>0$.

:::paso p Paso (a). Posterior
? $f(\sigma^2\mid\y)$.
+ F.V.
$$\ve{L(\sigma^2\mid\y)\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{S}{2\sigma^2}\right\}},\qquad S=\sum(y_i-4)^2$$
+ A priori
$$\ap{f(\sigma^2)\propto(\sigma^2)^{-(\nu_0/2+1)}\exp\left\{-\frac{\nu_0\sigma_0^2}{2\sigma^2}\right\}}$$
+ Multiplicamos
$$\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(\frac{\nu_0+n}{2}+1)}\exp\left\{-\frac{\nu_0\sigma_0^2+S}{2\sigma^2}\right\}}$$
+ Reemplazamos
$$\nu_n=5+12=17,\qquad\sigma_n^2=\frac{5(0.065)+12.0145}{17}=0.72585$$
+ Queda
$$\boxed{\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(17,\;0.72585)=\mathcal{GI}(8.5,\;6.1697)}}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? $\hat\sigma^2$ con pérdida cuadrática, valor absoluto y 0-1.
+ Cuadrática: la **media** posterior
$$E=\frac{6.1697}{7.5}=0.8226$$
+ Valor absoluto: la **mediana** posterior, el valor que deja 0.5 a cada lado. No tiene fórmula cerrada: se pide el cuantil
+ 0-1: la **moda** posterior
$$\text{Moda}=\frac{6.1697}{9.5}=0.6494$$
```r
y <- c(4.990,5.018,4.991,4.995,5.022,4.997,4.995,5.009,4.972,4.991,5.004,5.022)
S <- sum((y - 4)^2); S                 # media conocida
alpha.n <- (5 + length(y))/2           # cambia: chi2-inv = GI(nu/2, nu*s2/2)
beta.n <- (5*0.065 + S)/2
c(alpha.n, beta.n)
library(extraDistr)
c(beta.n/(alpha.n - 1), qinvgamma(0.5, alpha.n, beta.n), beta.n/(alpha.n + 1))
#> [1] 12.01449
#> [1] 8.500000 6.169747
#> [1] 0.8226329 0.7552550 0.6494471
```
+ Queda: **0.8226**, **0.7553** y **0.6494**.
:::

:::paso p Paso (c). Intervalos del 96 %
? el intervalo central y el de máxima densidad posterior (HPD).
+ **Central:** deja la misma probabilidad en cada cola
$$\Pr(\theta<q_1\mid\y)=\Pr(\theta>q_2\mid\y)=\frac{0.04}{2}$$
+ **HPD:** contiene los valores de mayor densidad, así que es el más corto. Se calcula con `hpd`, como en el código del profesor
```r
library(TeachingDemos)
hpd(qinvgamma, alpha = alpha.n, beta = beta.n, conf = 0.96)   # cambia: qinvgamma, 96 %
#> [1] 0.3351043 1.5166912
```
+ Queda: HPD **(0.335, 1.517)**.
:::

:::paso n Paso (d). Prueba de hipótesis
? odds a priori, odds posterior y factor de Bayes.
+ Planteamos (H₁ es lo que se quiere afirmar)
$$H_0:\sigma\le0.8\qquad H_1:0.8<\sigma<1.1$$
+ Probabilidades antes de ver los datos (con la priori) y después (con la posterior)
$$\pi_i=\Pr(H_i)\text{ con }\ap{f(\theta)},\qquad\alpha_i=\Pr(H_i\mid\y)\text{ con }\po{f(\theta\mid\y)}$$
+ En términos de σ²
$$H_0:\sigma^2\le0.64,\qquad H_1:0.64<\sigma^2<1.21$$
+ Definiciones
$$\text{odds a priori}=\frac{\pi_1}{\pi_0},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0},\qquad B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
p <- function(a, b) c(pinvgamma(0.64, a, b), pinvgamma(1.21, a, b) - pinvgamma(0.64, a, b))   # cambia: sigma^2
pi <- p(5/2, 5*0.065/2); alpha <- p(alpha.n, beta.n)
alpha
odds.priori <- pi[2]/pi[1]
odds.posterior <- alpha[2]/alpha[1]
odds.priori
odds.posterior
odds.posterior/odds.priori
#> [1] 0.3126736 0.5824319
#> [1] 0.006410266
#> [1] 1.862747
#> [1] 290.5882
```
+ Queda: odds posterior **1.863**: después de ver los datos, $0.8<\sigma<1.1$ es casi el doble de probable que $\sigma\le0.8$. ($B\approx291$, porque a priori $H_1$ era muy improbable.)
:::


### 18. Pregunta 18: espera del autobús

> **Enunciado**
>
> El tiempo de espera es uniforme en $(0,\theta)$ y a priori $\theta\sim\text{Pareto}(\alpha=5,\beta=3)$. Se observaron 10, 3, 2, 5 y 14.
>
> **a.** Posterior. **b.** Estimadores con las tres pérdidas. **c.** Probar $H_0:\theta\le15$ contra $H_1:\theta>15$: odds posterior, factor de Bayes y decisión.

:::dist
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ U @ y\mid\theta @ 0 @ \theta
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
:::

> **💡 Pistas**
>
> - La Pareto no está en las diapositivas ni en Gelman: su función la da el enunciado de la pregunta 17 de la práctica 1.
> - La posterior es la misma de la pregunta 5.
> - La moda de una Pareto es su extremo izquierdo.
> - Mira por separado los odds posterior y el factor de Bayes.

**Solución**

**Variable:** $y$: tiempo de espera, $0<y<\theta$; $n=5$, $y_{(n)}=14$.

:::paso p Paso (a). Posterior
? $f(\theta\mid\y)$.
+ F.V.: exige que $\theta$ supere al mayor dato
$$\ve{L(\theta\mid\y)=\theta^{-5},\quad\theta\ge14}$$
+ A priori
$$\ap{f(\theta)=\frac{5\cdot3^5}{\theta^{6}},\quad\theta\ge3}$$
+ Multiplicamos y queda la condición más exigente
$$\po{f(\theta\mid\y)\propto\theta^{-11},\quad\theta\ge14}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim\text{Pareto}(10,\;14)},\qquad F(\theta)=1-\left(\frac{14}{\theta}\right)^{10}}$$
:::

:::paso p Paso (b). Estimadores
? las tres pérdidas.
+ Cuadrática: la media, integrando
$$E=\int_{14}^{\infty}\theta\,\frac{10\cdot14^{10}}{\theta^{11}}d\theta=\frac{10(14)}{9}=15.556$$
+ Valor absoluto: la mediana, resolviendo $F(m)=0.5$
$$\left(\frac{14}{m}\right)^{10}=\frac12\;\Rightarrow\;m=14\cdot2^{1/10}=15.005$$
+ 0-1: la moda. La densidad solo baja, así que el máximo está al inicio
$$\text{Moda}=14$$
```r
alpha.n <- 5 + 5                    # cambia: Pareto en vez de Gamma
beta.n <- max(3, 10, 3, 2, 5, 14)
c(alpha.n*beta.n/(alpha.n - 1), beta.n*2^(1/alpha.n), beta.n)
#> [1] 15.55556 15.00483 14.00000
```
+ Queda: **15.556**, **15.005** y **14**.
:::

:::paso n Paso (c). Prueba de hipótesis
? odds a priori, odds posterior y factor de Bayes.
+ Planteamos (H₁ es lo que se quiere afirmar)
$$H_0:\theta\le15\qquad H_1:\theta>15$$
+ Probabilidades antes de ver los datos (con la priori) y después (con la posterior)
$$\pi_i=\Pr(H_i)\text{ con }\ap{f(\theta)},\qquad\alpha_i=\Pr(H_i\mid\y)\text{ con }\po{f(\theta\mid\y)}$$
+ Definiciones
$$\text{odds a priori}=\frac{\pi_1}{\pi_0},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0},\qquad B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
pi.1 <- (3/15)^5            # cambia: Pr(theta > 15) con Pareto(5,3)
pi.0 <- 1 - pi.1
alpha.1 <- (14/15)^10       # con Pareto(10,14)
alpha.0 <- 1 - alpha.1
c(alpha.0, alpha.1)
odds.priori <- pi.1/pi.0
odds.posterior <- alpha.1/alpha.0
B <- odds.posterior/odds.priori
odds.priori
odds.posterior
B
#> [1] 0.4983882 0.5016118
#> [1] 0.0003201024
#> [1] 1.006468
#> [1] 3144.207
```
+ Queda: odds posterior **1.0065**, $B=$ **3144**. **Decisión:** $H_1$, pero casi empatadas (0.502 contra 0.498). El factor enorme dice que los datos cambiaron muchísimo la creencia (a priori $\theta>15$ era casi imposible), no que $H_1$ sea segura.
:::


### 19. Pregunta 19: desviaciones de calibración (Laplace)

> **Enunciado**
>
> Las desviaciones de una máquina de corte se modelan con $f(y\mid\lambda)=\dfrac\lambda2e^{-\lambda\lvert y\rvert}$, $y\in\mathbb R$, y $\lambda\sim\text{gamma}(\alpha,\beta)$.
>
> **a.** Posterior para una muestra de tamaño $n$. **b.** Con priori gamma(8, 2), probar $H_0:\lambda\le2$ contra $H_1:\lambda>2$ con la muestra:
>
> | 0.252 | −0.414 | 0.128 | −0.951 | 0.212 | −1.542 | −1.159 |
> |---|---|---|---|---|---|---|
> | −0.094 | −0.756 | 0.371 | −0.503 | 1.327 | −0.232 | 0.652 |
>
> Calcular odds a priori, odds posterior y factor de Bayes.

:::dist
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ La @ y\mid\lambda @ 0 @ 1/\lambda
A priori @ G @ \lambda @ \alpha @ \beta
Posterior @ G @ \lambda\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20: pruebas de hipótesis)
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
:::

> **💡 Pistas**
>
> - Es la Laplace centrada en 0, con escala 1/λ.
> - La suma es de valores absolutos.
> - Compara P(λ ≤ 2) antes y después.

**Solución**

**Variable:** $y\in\mathbb R$: desviación (mm). $\lambda>0$.

:::paso p Paso (a). Posterior general
? $f(\lambda\mid\y)$.
+ F.V.
$$\ve{L(\lambda\mid\y)=\prod\frac\lambda2e^{-\lambda\lvert y_i\rvert}\propto\lambda^{n}e^{-\lambda\sum\lvert y_i\rvert}}$$
+ A priori
$$\ap{f(\lambda)\propto\lambda^{\alpha-1}e^{-\beta\lambda}}$$
+ Multiplicamos
$$\po{f(\lambda\mid\y)\propto\lambda^{\alpha+n-1}e^{-(\beta+\sum\lvert y_i\rvert)\lambda}}$$
+ Queda
$$\boxed{\po{\lambda\mid\y\sim G\left(\alpha+n,\;\beta+\textstyle\sum\lvert y_i\rvert\right)}}$$
:::

:::paso p Paso (b). Con los datos
? los parámetros posteriores.
+ Contamos y sumamos valores absolutos
$$n=14,\qquad\sum\lvert y_i\rvert=8.593$$
+ Queda
$$\po{\lambda\mid\y\sim G(22,\;10.593)}$$
:::

:::paso n Paso (b). Prueba de hipótesis
? odds a priori, odds posterior y factor de Bayes.
+ Planteamos (H₁ es lo que se quiere afirmar)
$$H_0:\lambda\le2\qquad H_1:\lambda>2$$
+ Probabilidades antes de ver los datos (con la priori) y después (con la posterior)
$$\pi_i=\Pr(H_i)\text{ con }\ap{f(\theta)},\qquad\alpha_i=\Pr(H_i\mid\y)\text{ con }\po{f(\theta\mid\y)}$$
+ Definiciones
$$\text{odds a priori}=\frac{\pi_1}{\pi_0},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0},\qquad B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
y <- c(0.252,-0.414,0.128,-0.951,0.212,-1.542,-1.159,-0.094,-0.756,0.371,-0.503,1.327,-0.232,0.652)
alpha <- 8; beta <- 2
alpha.n <- alpha + length(y)
beta.n <- beta + sum(abs(y))             # cambia: valores absolutos
c(alpha.n, beta.n)
## Odds a priori
pi.1 <- pgamma(2, shape = alpha, rate = beta, lower.tail = FALSE)   # cambia: H1 es lambda > 2
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
## Odds posterior
alpha.1 <- pgamma(2, shape = alpha.n, rate = beta.n, lower.tail = FALSE)
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
## Factor de Bayes
B <- odds.posterior/odds.priori
c(alpha.0, alpha.1)
odds.priori
odds.posterior
B
#> [1] 22.000 10.593
#> [1] 0.458438 0.541562
#> [1] 18.55661
#> [1] 1.18132
#> [1] 0.06366035
```
+ Queda: odds a priori **18.56**, odds posterior **1.181**, $B=$ **0.0637**: evidencia **fuerte a favor de $H_0$** (los datos bajaron mucho la creencia en $\lambda>2$), aunque $H_1$ todavía queda apenas por encima.
:::


### 20. Pregunta 20: microprocesadores defectuosos

> **Enunciado**
>
> En una muestra de 10 microprocesadores hubo 3 defectuosos. A priori $\theta\sim\text{beta}(1,8)$. Encontrar el estimador de $\theta$ bajo la pérdida
>
> $$L(\theta,a)=\frac{(\theta-a)^2}{\theta(1-\theta)}$$

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
Fundamental @ BI @ y\mid\theta @ n @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid y @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20: integrales)
integrand <- function(theta) {theta*exp(-0.5*theta^2)}
integrate(integrand, lower = 2, upper = Inf)
```
:::

> **💡 Pistas**
>
> - Es la cuadrática ponderada de la pregunta 9, con w(θ) = 1/[θ(1−θ)].
> - No hace falta calcular cada esperanza: en el cociente se cancela la constante.
> - Cada integral es una función Beta.

**Solución**

**Variable:** $y$: defectuosos entre 10, $y=3$. $\theta\in(0,1)$.

:::paso p Paso (a). Posterior
? $f(\theta\mid y)$.
+ Multiplicamos F.V. y priori
$$\po{f(\theta\mid y)}\propto\ve{\theta^3(1-\theta)^7}\,\ap{(1-\theta)^{8-1}}$$
+ Queda
$$\boxed{\po{\theta\mid y\sim\mathcal{BE}(4,\;15)}}$$
:::

:::paso n Paso (b). Derivar la pérdida esperada
? el estimador con peso.
+ Derivamos $\rho$ respecto de $a$ e igualamos a cero (pregunta 9)
$$\hat\theta=\frac{E[\theta\,w\mid y]}{E[w\mid y]}=\frac{E\left[\frac{1}{1-\theta}\right]}{E\left[\frac{1}{\theta(1-\theta)}\right]}$$
+ Cada esperanza es una integral Beta; la constante $1/B(4,15)$ está arriba y abajo y se cancela
$$\hat\theta=\frac{\int\theta^{4-1}(1-\theta)^{14-1}d\theta}{\int\theta^{3-1}(1-\theta)^{14-1}d\theta}=\frac{B(4,14)}{B(3,14)}$$
+ Con $B(a,b)=\Gamma(a)\Gamma(b)/\Gamma(a+b)$, casi todo se cancela
$$\hat\theta=\frac{\Gamma(4)}{\Gamma(3)}\cdot\frac{\Gamma(17)}{\Gamma(18)}=\frac{3}{17}$$
```r
w <- function(t) 1/(t*(1 - t))
integrate(function(t) t*w(t)*dbeta(t,4,15), 0, 1)$value / integrate(function(t) w(t)*dbeta(t,4,15), 0, 1)$value
#> [1] 0.1764706
```
+ Queda: $\hat\theta=3/17=$ **0.1765**.
:::


### 21. Pregunta 21: tiempo de falla de un componente

> **Enunciado**
>
> El tiempo de falla (miles de horas) es exponencial con parámetro $\theta$, con priori gamma(5, 2). En 10 componentes la media fue 2.9.
>
> **a.** Estimar $\theta$ con la pérdida $L(\theta,a)=\dfrac1\theta+\dfrac{a(a-2\theta)}{\theta^3}$. **b.** ¿Se puede afirmar que el tiempo medio de falla es inferior a 4 (miles de) horas? Hipótesis, odds y factor de Bayes.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ E @ y\mid\theta @ \theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20: pruebas de hipótesis)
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
:::

> **💡 Pistas**
>
> - Deriva respecto de a: el término 1/θ desaparece.
> - E[θ^(−k)] de una Gamma se hace con la integral Gamma.
> - El tiempo medio es 1/θ.

**Solución**

El enunciado dice «4 horas», pero los datos están en **miles** de horas: es 4 mil horas, es decir, $1/\theta<4$.

**Variable:** $y$: tiempo de falla, $y>0$; $n=10$, $\sum y_i=29$. $\theta>0$.

:::paso p Paso (a). Posterior
? $f(\theta\mid\y)$.
+ Multiplicamos F.V. y priori
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{10}e^{-29\theta}}\,\ap{\theta^{5-1}e^{-2\theta}}$$
+ Queda
$$\boxed{\po{\theta\mid\y\sim G(15,\;31)}}$$
:::

:::paso n Paso (a). El estimador
? minimizar $\rho(a,\y)$.
+ Pérdida esperada
$$\rho=E[\theta^{-1}]+a^2E[\theta^{-3}]-2a\,E[\theta^{-2}]$$
+ Derivamos e igualamos a cero; el primer término no tiene $a$
$$2aE[\theta^{-3}]-2E[\theta^{-2}]=0\;\Rightarrow\;\hat\theta=\frac{E[\theta^{-2}\mid\y]}{E[\theta^{-3}\mid\y]}$$
+ Esperanza de una potencia negativa en la Gamma
$$E[\theta^{-k}]=\frac{\beta^\alpha}{\Gamma(\alpha)}\int\theta^{\alpha-k-1}e^{-\beta\theta}d\theta=\beta^{k}\frac{\Gamma(\alpha-k)}{\Gamma(\alpha)}$$
+ Dividimos $k=2$ entre $k=3$
$$\hat\theta=\frac{\Gamma(\alpha-2)}{\beta\,\Gamma(\alpha-3)}=\frac{\alpha-3}{\beta}$$
+ Con $\alpha=15$, $\beta=31$. Queda
$$\boxed{\hat\theta=\frac{12}{31}=0.3871}$$
:::

:::paso n Paso (b). Prueba de hipótesis
? odds a priori, odds posterior y factor de Bayes.
+ Planteamos (H₁ es lo que se quiere afirmar)
$$H_0:\theta\le0.25\qquad H_1:\theta>0.25$$
+ Probabilidades antes de ver los datos (con la priori) y después (con la posterior)
$$\pi_i=\Pr(H_i)\text{ con }\ap{f(\theta)},\qquad\alpha_i=\Pr(H_i\mid\y)\text{ con }\po{f(\theta\mid\y)}$$
+ El tiempo medio es $1/\theta$
$$\frac1\theta<4\iff\theta>0.25$$
+ Definiciones
$$\text{odds a priori}=\frac{\pi_1}{\pi_0},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0},\qquad B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
alpha <- 5; beta <- 2
alpha.n <- alpha + 10
beta.n <- beta + 10*2.9
## Odds a priori
pi.1 <- pgamma(0.25, shape = alpha, rate = beta, lower.tail = FALSE)   # cambia: H1 es media < 4, o sea theta > 1/4
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
## Odds posterior
alpha.1 <- pgamma(0.25, shape = alpha.n, rate = beta.n, lower.tail = FALSE)
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
## Factor de Bayes
B <- odds.posterior/odds.priori
c(alpha.0, alpha.1)
odds.priori
odds.posterior
B
#> [1] 0.01340754 0.98659246
#> [1] 5809.048
#> [1] 73.58491
#> [1] 0.01266729
```
+ Queda: odds posterior **73.6** a favor de $H_1$: **sí** se puede afirmar. Pero $B=$ **0.0127** $<1$: a priori se estaba aún más seguro (odds 5809) y los datos moderaron esa creencia.
:::


### 22. Pregunta 22: lubricante y rendimiento

> **Enunciado**
>
> De 20 vehículos que usaron un lubricante, 12 rindieron por encima del promedio. $\theta$ es la proporción, con priori beta(6, 10).
>
> **a.** Estimar $\theta$ con $L(\theta,a)=\theta^{-4}+a(a-2\theta)\theta^{-6}$. **b.** El fabricante afirma que la proporción es superior al 70 %: hipótesis, odds a priori, odds posterior y factor de Bayes.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ BI @ y\mid\theta @ n @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid y @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20: pruebas de hipótesis)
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
:::

> **💡 Pistas**
>
> - Igual que la 21: deriva respecto de a.
> - E[θ^(−k)] en una Beta es un cociente de funciones Beta.
> - La afirmación del fabricante es H₁.

**Solución**

**Variable:** $y$: vehículos sobre el promedio, $n=20$, $y=12$. $\theta\in(0,1)$.

:::paso p Paso (a). Posterior
? $f(\theta\mid y)$.
+ Multiplicamos F.V. y priori
$$\po{f(\theta\mid y)}\propto\ve{\theta^{12}(1-\theta)^{8}}\,\ap{\theta^{6-1}(1-\theta)^{10-1}}$$
+ Queda
$$\boxed{\po{\theta\mid y\sim\mathcal{BE}(18,\;18)}}$$
:::

:::paso n Paso (a). El estimador
? minimizar $\rho(a,y)$.
+ Derivamos respecto de $a$; $\theta^{-4}$ desaparece
$$\frac{d\rho}{da}=E[(2a-2\theta)\theta^{-6}]=0\;\Rightarrow\;\hat\theta=\frac{E[\theta^{-5}\mid y]}{E[\theta^{-6}\mid y]}$$
+ Potencia negativa en la Beta
$$E[\theta^{-k}]=\frac{1}{B(\alpha,\beta)}\int\theta^{\alpha-k-1}(1-\theta)^{\beta-1}d\theta=\frac{B(\alpha-k,\beta)}{B(\alpha,\beta)}$$
+ Dividimos y cancelamos
$$\hat\theta=\frac{B(\alpha-5,\beta)}{B(\alpha-6,\beta)}=\frac{\alpha-6}{\alpha-6+\beta}$$
+ Con $\alpha=\beta=18$. Queda
$$\boxed{\hat\theta=\frac{12}{30}=0.40}$$
```r
alpha.n <- 6 + 12; beta.n <- 10 + 8
beta(alpha.n - 5, beta.n)/beta(alpha.n - 6, beta.n)
#> [1] 0.4
```
:::

:::paso n Paso (b). Prueba de hipótesis
? odds a priori, odds posterior y factor de Bayes.
+ Planteamos (H₁ es lo que se quiere afirmar)
$$H_0:\theta\le0.7\qquad H_1:\theta>0.7$$
+ Probabilidades antes de ver los datos (con la priori) y después (con la posterior)
$$\pi_i=\Pr(H_i)\text{ con }\ap{f(\theta)},\qquad\alpha_i=\Pr(H_i\mid\y)\text{ con }\po{f(\theta\mid\y)}$$
+ Definiciones
$$\text{odds a priori}=\frac{\pi_1}{\pi_0},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0},\qquad B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
## Odds a priori
pi.1 <- pbeta(0.7, 6, 10, lower.tail = FALSE)   # cambia: H1 es theta > 0.7
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
## Odds posterior
alpha.1 <- pbeta(0.7, alpha.n, beta.n, lower.tail = FALSE)
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
## Factor de Bayes
B <- odds.posterior/odds.priori
c(alpha.0, alpha.1)
odds.priori
odds.posterior
B
#> [1] 0.993581459 0.006418541
#> [1] 0.003665911
#> [1] 0.006460005
#> [1] 1.762183
```
+ Queda: odds a priori **0.00367**, odds posterior **0.00646**, $B=$ **1.76**. Los datos favorecen un poco al fabricante (evidencia débil), pero la afirmación sigue siendo muy improbable: **no se sostiene**.
:::


### 23. Pregunta 23: repuestos defectuosos en un container

> **Enunciado**
>
> Se eligen 5 repuestos de un container para ver si son defectuosos. $\theta$, la proporción de defectuosos, tiene priori beta(1, 9). Obtener el HPD del 95 % si no apareció ningún defectuoso.

:::dist
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
Fundamental @ BI @ y\mid\theta @ n @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid y @ \alpha_n @ \beta_n
```r
 # código del profesor (Ejemplo 20: intervalos)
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

> **💡 Pistas**
>
> - Con 0 defectuosos solo crece β.
> - Dibuja la densidad: ¿sube o baja?
> - Si siempre baja, el intervalo más corto empieza en 0.

**Solución**

**Variable:** $y$: defectuosos entre 5, $y=0$. $\theta\in(0,1)$.

:::paso p Paso (a). Posterior
? $f(\theta\mid y)$.
+ Multiplicamos F.V. y priori
$$\po{f(\theta\mid y)}\propto\ve{(1-\theta)^{5}}\,\ap{(1-\theta)^{9-1}}$$
+ Queda
$$\boxed{\po{\theta\mid y\sim\mathcal{BE}(1,\;14)},\qquad f(\theta\mid y)=14(1-\theta)^{13}}$$
:::

:::paso n Paso (b). HPD
? los valores con mayor densidad.
+ La densidad **solo baja**: los más densos están pegados al 0
$$C=(0,\;c)$$
+ Pedimos 95 % de área
$$\int_0^c14(1-\theta)^{13}d\theta=1-(1-c)^{14}=0.95$$
+ Despejamos
$$c=1-0.05^{1/14}=0.1926$$
```r
c(0, qbeta(0.95, 1, 14))
library(TeachingDemos)
hpd(qbeta, shape1 = 1, shape2 = 14, conf = 0.95)   # cambia: qbeta
#> [1] 0.0000000 0.1926362
#> [1] 4.531582e-10 1.926362e-01
```
+ Queda: **(0, 0.1926)**.
:::


### 24. Pregunta 24: exponencial desplazada con priori de Cauchy truncada

> **Enunciado**
>
> Suponga $f(y\mid\theta)=e^{-(y-\theta)}$ para $y\ge\theta$, con priori $f(\theta)=\dfrac{2}{\pi(1+\theta^2)}$, $\theta\ge0$.
>
> **a.** Posterior con $y=5$. **b.** HPD del 92 %.

:::dist
= Fundamental y priori (las del enunciado) @ \fu{f(y\mid\theta)=e^{-(y-\theta)}},\;y\ge\theta,\qquad\ap{f(\theta)=\frac{2}{\pi(1+\theta^2)}},\;\theta\ge0
= Teorema de Bayes @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
```r
 # código del profesor (Ejemplo 20: integrales)
integrand <- function(theta) {theta*exp(-0.5*theta^2)}
integrate(integrand, lower = 2, upper = Inf)
```
:::

> **💡 Pistas**
>
> - La condición y ≥ θ limita a θ por arriba.
> - La constante no sale a mano: usa integrate, como en el código del profesor.
> - Deriva el logaritmo de la posterior: verás si sube o baja.

**Solución**

**Variable:** $y\ge\theta$, $y=5$. Por tanto $0\le\theta\le5$.

:::paso p Paso (a). Posterior
? $f(\theta\mid y)$.
+ Multiplicamos; la constante $2/\pi$ se va
$$\po{f(\theta\mid y=5)}\propto\ve{e^{-(5-\theta)}}\,\ap{\frac{1}{1+\theta^2}}$$
+ No es ninguna distribución conocida: se deja con su constante $K$
$$\po{f(\theta\mid y=5)=\frac{1}{K}\,\frac{e^{\theta-5}}{1+\theta^2}},\quad0\le\theta\le5$$
```r
integrand <- function(theta) {exp(theta - 5)/(1 + theta^2)}   # cambia: el integrando
K <- integrate(integrand, lower = 0, upper = 5)$value; K
#> [1] 0.07553774
```
+ Queda: $K=0.07554$.
:::

:::paso n Paso (b). Forma de la posterior
? saber dónde está la zona densa.
+ Derivamos el logaritmo
$$\frac{d}{d\theta}\left[\theta-\log(1+\theta^2)\right]=1-\frac{2\theta}{1+\theta^2}$$
+ El numerador es un cuadrado: nunca es negativa
$$=\frac{(\theta-1)^2}{1+\theta^2}\ge0$$
+ La posterior **siempre sube**: lo más denso está pegado a 5. Queda
$$C=(c,\;5)$$
:::

:::paso p Paso (b). El extremo
? $c$ tal que el área sea 0.92.
+ Condición
$$\int_c^5\frac{f\text{-núcleo}}{K}\,d\theta=0.92$$
```r
area <- function(c) integrate(integrand, c, 5)$value/K - 0.92
uniroot(area, c(0, 5), tol = 1e-10)$root
#> [1] 0.7246464
```
+ Queda: **(0.725, 5)**.
:::


### 25. Pregunta 25: probabilidad posterior en la uniforme de ancho 1

> **Enunciado**
>
> Se tiene una muestra $y_1,\dots,y_n$ de $\mathcal U(\theta-\tfrac12,\theta+\tfrac12)$. Con la priori no informativa $f(\theta)\propto1$, probar que la probabilidad posterior de que $\theta$ esté en el intervalo $C$ es
>
> $$(1+y_{(1)}-y_{(n)})^{-1}\int_C I_A(\theta)\,d\theta$$
>
> donde $A=\left(y_{(n)}-\tfrac12,\;y_{(1)}+\tfrac12\right)$ e $I$ es la función indicadora.

:::dist
= Teorema de Bayes @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}
Fundamental @ U @ y\mid\theta @ \theta-\tfrac12 @ \theta+\tfrac12
~ El profesor no dio código para este tema: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - Escribe la densidad con una indicadora.
> - Todas las condiciones juntas se resumen en el mínimo y el máximo.
> - La posterior es uniforme en A.

**Solución**

**Variable:** $\theta-\tfrac12<y_i<\theta+\tfrac12$; $y_{(1)}$ = mínimo, $y_{(n)}$ = máximo. $\theta\in\mathbb R$.

:::paso v Paso (a). F.V.
? $L(\theta\mid\y)$.
+ Fundamental: el ancho es 1, así que la densidad vale 1 dentro
$$\fu{f(y\mid\theta)=I\left(\theta-\tfrac12<y<\theta+\tfrac12\right)}$$
+ F.V.: todas las condiciones a la vez
$$\ve{L(\theta\mid\y)=I\left(\theta-\tfrac12<y_{(1)}\;\text{ y }\;y_{(n)}<\theta+\tfrac12\right)}$$
+ Despejando θ de cada una
$$\ve{L(\theta\mid\y)=I\left(y_{(n)}-\tfrac12<\theta<y_{(1)}+\tfrac12\right)=I_A(\theta)}$$
:::

:::paso p Paso (b). Posterior
? $f(\theta\mid\y)$ con su constante.
+ La priori es constante
$$\po{f(\theta\mid\y)\propto I_A(\theta)}$$
+ La constante es el largo de A
$$\left(y_{(1)}+\tfrac12\right)-\left(y_{(n)}-\tfrac12\right)=1+y_{(1)}-y_{(n)}$$
+ Queda
$$\boxed{\po{f(\theta\mid\y)=(1+y_{(1)}-y_{(n)})^{-1}I_A(\theta)}}$$
:::

:::paso n Paso (c). La probabilidad de C
? integrar la posterior.
+ Definición
$$\Pr(\theta\in C\mid\y)=\int_C\po{f(\theta\mid\y)}\,d\theta$$
+ La constante sale de la integral. Queda
$$\boxed{\Pr(\theta\in C\mid\y)=(1+y_{(1)}-y_{(n)})^{-1}\int_C I_A(\theta)\,d\theta}\;\;\blacksquare$$
:::


### 26. Pregunta 26: Dirichlet: estimador y riesgo de Bayes

> **Enunciado**
>
> $\underline{y}=(y_1,\dots,y_k)$ es multinomial$(n,\underline\theta)$ y $\underline\theta\sim\text{Dirichlet}(\underline\alpha)$.
>
> **a.** Estimador de $\underline\theta$ bajo $L(\underline\theta,\underline a)=\sum_{i=1}^k(\theta_i-a_i)^2$. **b.** Riesgo de Bayes asociado.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ d(y)=\text{la } a \text{ que minimiza }\rho(a,y),\qquad RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy
Fundamental @ M @ \underline{y}\mid\underline{\theta} @ n
A priori @ D @ \underline{\theta} @ \alpha_j
Posterior @ D @ \underline{\theta}\mid\underline{y} @ \alpha_j^*
```r
 # código del profesor (Ejemplo 16, capítulo 3)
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

hist(mu, freq = FALSE)
```
:::

> **💡 Pistas**
>
> - La pérdida es una suma: se deriva respecto de cada aᵢ por separado.
> - Con el estimador puesto, ρ es la suma de las varianzas posteriores.
> - Para el riesgo no hace falta la predictiva: usa que E_y[E[· | y]] es la esperanza a priori.

**Solución**

**Variable:** $y_i\in\{0,\dots,n\}$ con $\sum y_i=n$; $\theta_i>0$, $\sum\theta_i=1$. Se escribe $\alpha_0=\sum\alpha_i$.

:::paso p Paso (a). Posterior
? $f(\underline\theta\mid\y)$.
+ Multiplicamos F.V. y priori
$$\po{f(\underline\theta\mid\y)}\propto\ve{\prod\theta_i^{y_i}}\,\ap{\prod\theta_i^{\alpha_i-1}}=\prod\theta_i^{\alpha_i+y_i-1}$$
+ Queda
$$\boxed{\po{\underline\theta\mid\y\sim D(\alpha_1+y_1,\dots,\alpha_k+y_k)}},\qquad A=\sum(\alpha_i+y_i)=\alpha_0+n$$
:::

:::paso n Paso (a). El estimador
? minimizar $\rho(\underline a,\y)$.
+ Pérdida esperada
$$\rho=\sum_iE[(\theta_i-a_i)^2\mid\y]$$
+ Derivamos respecto de $a_i$: solo sobrevive su término
$$-2\,E[\theta_i-a_i\mid\y]=0\;\Rightarrow\;a_i=E[\theta_i\mid\y]$$
+ Media de la Dirichlet. Queda
$$\boxed{\hat\theta_i=\frac{\alpha_i+y_i}{\alpha_0+n}}$$
:::

:::paso r Paso (b). Riesgo de Bayes
? promediar $\rho$ sobre todas las muestras.
+ Con $a_i$ igual a la media, cada término es una varianza
$$\rho(\hat\theta,\y)=\sum_iVar(\theta_i\mid\y),\qquad RB=E_y\left[\sum_iVar(\theta_i\mid\y)\right]$$
+ Truco: con $m_i$ la media posterior, $Var=\frac{m_i(1-m_i)}{A+1}$ y
$$E[\theta_i(1-\theta_i)\mid\y]=m_i(1-m_i)-Var=A\cdot Var(\theta_i\mid\y)$$
+ Entonces, con $A=\alpha_0+n$ que no depende de la muestra
$$Var(\theta_i\mid\y)=\frac{E[\theta_i(1-\theta_i)\mid\y]}{\alpha_0+n}$$
+ Al promediar sobre $y$, la posterior vuelve a la priori
$$E_y\big[E[\theta_i(1-\theta_i)\mid\y]\big]=E[\theta_i(1-\theta_i)]=\frac{\alpha_i(\alpha_0-\alpha_i)}{\alpha_0(\alpha_0+1)}$$
+ Sumamos en $i$. Queda
$$\boxed{RB=\frac{\alpha_0^2-\sum\alpha_i^2}{\alpha_0(\alpha_0+1)(\alpha_0+n)}}$$
+ Comprobación con un caso chico, sumando sobre todas las muestras posibles:
```r
# comprobacion: k = 3, alpha = (1,2,3), n = 4
alpha <- c(1,2,3); n <- 4; a0 <- sum(alpha)
m <- as.matrix(expand.grid(0:n, 0:n)); m <- m[rowSums(m) <= n, ]; m <- cbind(m, n - rowSums(m))
rb <- sum(apply(m, 1, function(y){
  fy <- exp(lfactorial(n) - sum(lfactorial(y)) + lgamma(a0) - lgamma(a0+n) + sum(lgamma(alpha+y) - lgamma(alpha)))
  a <- alpha + y; A <- sum(a); fy*sum(a*(A - a))/(A^2*(A + 1)) }))
c(rb, (a0^2 - sum(alpha^2))/(a0*(a0+1)*(a0+n)))
#> [1] 0.05238095 0.05238095
```
+ Los dos coinciden. Al crecer $n$ el riesgo baja: más datos, menos error.
:::


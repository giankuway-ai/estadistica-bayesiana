# Inferencia bayesiana: práctica resuelta

## Práctica Dirigida 4 resuelta

### 1. Pregunta 1: campaña contra el polvo atmosférico

> **Enunciado**
>
> Suponga que el ministro del Ambiente está interesado en realizar una campaña de sensibilización en los distritos de Lima que poseen una concentración de Polvo Atmosférico Sedimentable (PAS) que supere el estándar de calidad ambiental (ECA). Para ello se contó con una herramienta que mide este parámetro y se evaluó una estación de cada distrito. Las probabilidades de que la herramienta haya asignado un nivel de concentración a un distrito dado que supere o no el estándar de calidad ambiental (ECA) se muestran a continuación:
>
> | Evaluación | Baja | Media | Alta |
> |---|---|---|---|
> | Supera el ECA | 0.13 | 0.20 | 0.67 |
> | No supera el ECA | 0.52 | 0.18 | 0.30 |
>
> Se sabe que la pérdida por invertir en una campaña de sensibilización cuando un distrito no supera el ECA es 25 soles y que la pérdida por no invertir en una campaña cuando el distrito supera el ECA es 60 soles. Por otro lado, el 30 % de distritos superan el estándar de calidad ambiental.
>
> **a.** Hallar las pérdidas esperadas posteriores y la regla de Bayes.
>
> **b.** Calcular el riesgo de Bayes.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ \begin{gathered}d(y)=\text{la } a \text{ que minimiza }\rho(a,y)\\ RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy\end{gathered}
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

:::paso f Paso (a). Dist. fundamental
? la probabilidad de cada lectura en cada estado.
+ Es la tabla del enunciado: cada fila suma 1
$$\fu{f(y\mid\theta_1)=(0.13,\;0.20,\;0.67)}$$
$$\fu{f(y\mid\theta_2)=(0.52,\;0.18,\;0.30)}$$
+ Hay **una** lectura por distrito, así que la F.V. es la misma tabla leída por columnas.
:::

:::paso a Paso (a). Dist. a priori
? la probabilidad de cada estado antes de medir.
+ El 30 % supera el ECA; el resto es su complemento
$$\ap{f(\theta_1)=0.30,\qquad f(\theta_2)=1-0.30=0.70}$$
:::

:::paso n Paso (a). Función pérdida
? cuánto cuesta cada error.
+ Acertar no cuesta nada
$$L(\theta_2,a_1)=25,\quad L(\theta_1,a_2)=60,\quad L(\theta_1,a_1)=L(\theta_2,a_2)=0$$
:::

:::paso p Paso (a). Marginal y posterior
? $f(\theta\mid y)$ para cada lectura.
+ Partimos de Bayes
$$\po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}$$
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
$$RB=5.8065(0.403)+16.9355(0.186)+12.7737(0.411)$$
$$=2.34+3.15+5.25$$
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
```python
import numpy as np
lik = np.array([[0.13, 0.20, 0.67], [0.52, 0.18, 0.30]])   # f(y|theta)
prior = np.array([0.30, 0.70])
L = np.array([[0, 25], [60, 0]])                           # filas: acciones
fy = prior @ lik; print(fy)
post = lik * prior[:, None] / fy; print(post)
rho = L @ post; print(rho)
print((rho.min(axis=0) * fy).sum().round(7))
#> [0.403 0.186 0.411]
#> [[0.09677419 0.32258065 0.48905109]
#>  [0.90322581 0.67741935 0.51094891]]
#> [[22.58064516 16.93548387 12.77372263]
#>  [ 5.80645161 19.35483871 29.34306569]]
#> 10.74
```
+ Queda: **RB = 10.74 soles**, como en la hoja.
:::


### 2. Pregunta 2: manual de buenas prácticas portuarias

> **Enunciado**
>
> La Autoridad Portuaria Nacional (APN), con el fin de estudiar el riesgo de impactos ambientales (contaminación atmosférica) producidas por las operaciones de carga y descarga de graneles sólidos en ciertos portuarios, realizó mediciones de la calidad del aire con la finalidad de invertir en la elaboración de un manual de buenas prácticas ambientales para los procesos de manipulación y almacenamiento de graneles sólidos que también contribuyen al beneficio económico a mediano y largo plazo. Las probabilidades para las diferentes condiciones atmosféricas, según la acción que tome la APN sobre la autorización de las operaciones, se muestran a continuación:
>
> | Autorización de operaciones | Buenas | Desfavorables | Muy desfavorables |
> |---|---|---|---|
> | Normal | 0.45 | 0.20 | 0.35 |
> | Restringida | 0.38 | 0.29 | 0.33 |
> | Pospuesta | 0.15 | 0.30 | 0.55 |
>
> Se sabe que la pérdida que se obtiene por no invertir en la elaboración del manual de buenas prácticas cuando las condiciones atmosféricas son muy desfavorables es 28 soles, y es 10 soles cuando las condiciones atmosféricas son desfavorables. La pérdida que se obtiene por invertir en la elaboración del manual de buenas prácticas cuando las condiciones atmosféricas son desfavorables es 25 soles y es 15 soles cuando las condiciones atmosféricas son buenas. Además, por estudios previos se sabe que el 50 % de las operaciones en ciertos portuarios se autorizan de forma normal, el 40 % de forma restringida y el 10 % ha sido pospuesta hasta que mejore la situación meteorológica prevista.
>
> **a.** Hallar la distribución a priori.
>
> **b.** Hallar las pérdidas esperadas posteriores y la regla de Bayes.
>
> **c.** Calcular el riesgo de Bayes.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ \begin{gathered}d(y)=\text{la } a \text{ que minimiza }\rho(a,y)\\ RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy\end{gathered}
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
? $f(\theta)$, que no la dan directamente. No está en las diapositivas: se deduce.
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
+ Reemplazamos la pérdida elegida en cada fila
$$RB=11.75(0.5)+12.14(0.4)+9.75(0.1)$$
$$=5.875+4.856+0.975$$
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
```python
import numpy as np
post = np.array([[0.45, 0.20, 0.35], [0.38, 0.29, 0.33], [0.15, 0.30, 0.55]])  # f(theta|y) por filas
fy = np.array([0.5, 0.4, 0.1])
print(fy @ post)                                   # priori
rho = post @ np.array([[15, 25, 0], [0, 10, 28]]).T; print(rho)
print((rho.min(axis=1) * fy).sum().round(7))
#> [0.392 0.246 0.362]
#> [[11.75 11.8 ]
#>  [12.95 12.14]
#>  [ 9.75 18.4 ]]
#> 11.706
```
+ Queda: **RB = 11.706 soles**. (La normal se decide por apenas 0.05 soles de diferencia.)
:::


### 3. Pregunta 3: vitaminas para los árboles

> **Enunciado**
>
> Se realizó un estudio sobre el riesgo de contraer una enfermedad en los árboles del centro de Lima. Las probabilidades asociadas a la edad de un árbol según el riesgo de contraer la enfermedad se presentan a continuación (edad en meses):
>
> | Riesgo | Menos de 10 | De 10 a 15 | Más de 15 |
> |---|---|---|---|
> | Alto riesgo | 0.11 | 0.33 | 0.56 |
> | Bajo riesgo | 0.22 | 0.25 | 0.53 |
> | No tiene riesgo | 0.44 | 0.22 | 0.34 |
>
> Suponga que un ingeniero forestal está interesado en aplicar una dosis de vitaminas a estos árboles. La pérdida que se obtiene por no aplicar la dosis cuando el árbol tiene un alto riesgo es 12 soles, pero si tiene un bajo riesgo se reduce a 6 soles. La pérdida por aplicar la dosis cuando el árbol no tiene riesgo es 20 soles, pero si tiene bajo riesgo se reduce a 5 soles. Se sabe que el 50 % de los árboles del centro de Lima tiene un alto riesgo, el 20 % un bajo riesgo y el 30 % no tiene riesgo.
>
> **a.** Hallar la distribución posterior y las pérdidas esperadas posteriores.
>
> **b.** Calcular la regla y el riesgo de Bayes. Presentar la distribución marginal.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ \begin{gathered}d(y)=\text{la } a \text{ que minimiza }\rho(a,y)\\ RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy\end{gathered}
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

:::paso f Paso (a). Dist. fundamental
? la probabilidad de cada edad en cada estado.
+ Son las filas de la tabla; con un árbol, la F.V. es la misma tabla leída por columnas
$$\fu{f(y\mid\theta_1)=(0.11,\;0.33,\;0.56)}$$
$$\fu{f(y\mid\theta_2)=(0.22,\;0.25,\;0.53)}$$
$$\fu{f(y\mid\theta_3)=(0.44,\;0.22,\;0.34)}$$
:::

:::paso a Paso (a). Dist. a priori
? la probabilidad de cada riesgo antes de ver la edad.
+ La da el enunciado
$$\ap{f(\theta)=(0.5,\;0.2,\;0.3)}$$
:::

:::paso n Paso (a). Función pérdida
? cuánto cuesta cada acción en cada estado.
+ En el orden (alto, bajo, sin riesgo)
$$L(\cdot,a_1)=(0,\;5,\;20),\qquad L(\cdot,a_2)=(12,\;6,\;0)$$
:::

:::paso p Paso (a). Marginal y posterior
? $f(\theta\mid y)$ para cada edad.
+ Partimos de Bayes
$$\po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}$$
+ Menos de 10: conjuntas y suma
$$0.11(0.5)+0.22(0.2)+0.44(0.3)$$
$$=0.055+0.044+0.132=0.231$$
+ De 10 a 15
$$0.33(0.5)+0.25(0.2)+0.22(0.3)$$
$$=0.165+0.050+0.066=0.281$$
+ Más de 15
$$0.56(0.5)+0.53(0.2)+0.34(0.3)$$
$$=0.280+0.106+0.102=0.488$$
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
+ La marginal pedida son las sumas de las conjuntas
$$\pr{f(y)=(0.231,\;0.281,\;0.488)}$$
+ Ponderamos con ella (con 4 decimales, para no arrastrar el redondeo)
$$RB=4.0000(0.231)+5.5872(0.281)+5.2664(0.488)$$
$$=0.924+1.570+2.570$$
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
```python
import numpy as np
lik = np.array([[0.11, 0.33, 0.56], [0.22, 0.25, 0.53], [0.44, 0.22, 0.34]])
prior = np.array([0.5, 0.2, 0.3])
fy = prior @ lik; print(fy)                        # marginal
post = lik * prior[:, None] / fy; print(post)
rho = np.array([[0, 5, 20], [12, 6, 0]]) @ post; print(rho)
print((rho.min(axis=0) * fy).sum().round(7))
#> [0.231 0.281 0.488]
#> [[0.23809524 0.58718861 0.57377049]
#>  [0.19047619 0.17793594 0.21721311]
#>  [0.57142857 0.23487544 0.20901639]]
#> [[12.38095238  5.58718861  5.26639344]
#>  [ 4.          8.113879    8.18852459]]
#> 5.064
```
+ Queda: **RB = 5.064 soles**, como en la hoja.
:::


### 4. Pregunta 4: etapa de un paciente por sus linfocitos

> **Enunciado**
>
> Un dispositivo ha sido creado para clasificar a un paciente con VIH – SIDA en una etapa correspondiente de la enfermedad. Este dispositivo mide la variable aleatoria $y$, como la concentración de linfocitos por microlitro, cuya función de densidad es exponencial con parámetro $\theta$, además se tiene que $\theta\sim\text{Gamma}(\alpha=1,\beta=0.004)$. Si $\theta\le200$, el paciente es catalogado en una etapa crítica, si $200<\theta\le400$ la etapa de la enfermedad es moderada, mientras que si $\theta>400$, el paciente presenta la enfermedad en su etapa inicial. La pérdida (en soles) de una clasificación equivocada en la etapa de la enfermedad de un paciente está dada en la siguiente tabla:
>
> | Verdadera etapa \ clasificada como | Crítica | Moderada | Inicial |
> |---|---|---|---|
> | Crítica | 0 | 1 | 2 |
> | Moderada | 1 | 0 | 2 |
> | Inicial | 3 | 2 | 0 |
>
> Hallar la distribución posterior y las pérdidas esperadas posteriores cuando $y=0.005$. ¿Cómo clasificaría la etapa de la enfermedad del paciente?

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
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
```python
from scipy import stats
# Ejemplo 20: Poisson con priori gamma
y = [0, 2, 0, 0, 0, 1, 0, 0, 0, 1]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(sum(y), alpha_n, beta_n)
post = stats.gamma(alpha_n, scale=1/beta_n)       # scale = 1/tasa

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes
#> 4 6 11
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
```
:::

> **💡 Pistas**
>
> - Una sola observación: la verosimilitud es la misma fundamental.
> - Los tres estados son tramos de θ: su probabilidad posterior es el área en cada tramo.
> - Para la clasificación «crítica» se recorre la **columna** «crítica» de la tabla.

**Solución**

⚠️ **Revisa el enunciado:** la respuesta de la hoja, $G(2,0.009)$, solo sale si θ es la **tasa** de la exponencial. Pero entonces el promedio de linfocitos es $1/\theta$: un θ grande significa **pocos** linfocitos, y la hoja llama «inicial» justo a $\theta>400$. Las etiquetas de las etapas parecen invertidas. Se resuelve tal como está escrito.

**Variable:** $y$: concentración de linfocitos por microlitro, $y>0$; $n=1$, $y=0.005$. **Parámetro:** $\theta>0$. **Estados:** $\theta_1$ crítica $(0,200]$, $\theta_2$ moderada $(200,400]$, $\theta_3$ inicial $(400,\infty)$. **Acciones:** clasificar como crítica ($a_1$), moderada ($a_2$) o inicial ($a_3$).

:::paso f Paso 1. Dist. fundamental
? cómo se genera la lectura.
+ Exponencial con tasa θ
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0$$
:::

:::paso v Paso 2. F.V.
? lo que el dato dice de θ.
+ Con una observación, la F.V. es la fundamental vista como función de θ. Reemplazamos $y=0.005$
$$\ve{L(\theta\mid y)=\theta e^{-0.005\,\theta}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de θ antes del dato.
+ Partimos de la función completa de la $G(1,\;0.004)$
$$\ap{f(\theta)=\frac{0.004^1}{\Gamma(1)}\theta^{1-1}e^{-0.004\,\theta}}$$
+ Tachamos la constante (no depende de θ) y $\theta^{0}=1$. Queda
$$\ap{f(\theta)\propto e^{-0.004\,\theta}}$$
:::

:::paso p Paso 4. Dist. posterior
? $f(\theta\mid y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid y)}\propto\ve{\theta e^{-0.005\,\theta}}\;\ap{e^{-0.004\,\theta}}$$
+ Se suman los exponentes: $0.005+0.004=0.009$
$$\po{f(\theta\mid y)\propto\theta\,e^{-0.009\,\theta}}$$
+ Escribimos $\theta=\theta^{2-1}$: es el núcleo de una Gamma con $\alpha_n=2$ y $\beta_n=0.009$
$$\po{f(\theta\mid y)\propto\theta^{2-1}e^{-0.009\,\theta}}$$
```r
y <- 0.005                  # cambia: una sola lectura
n <- length(y)
alpha <- 1                  # cambia: priori G(1, 0.004)
beta <- 0.004               # cambia
alpha.n <- alpha + n        # cambia: en la exponencial, a alpha se le suma n
beta.n <- beta + sum(y)     # cambia: y a beta, la suma de los datos
alpha.n
beta.n
#> [1] 2
#> [1] 0.009
```
```python
y = [0.005]                 # una sola lectura
n = len(y)
alpha = 1; beta = 0.004     # priori G(1, 0.004)
alpha_n = alpha + n
beta_n = beta + sum(y)
print(alpha_n, beta_n)
#> 2 0.009000000000000001
```
+ Queda
$$\boxed{\po{\theta\mid y\sim G(2,\;0.009)}}$$
:::

:::paso p Paso 5. Probabilidad de cada etapa
? el área de la posterior en cada tramo.
+ Partimos de la función completa: $\Gamma(2)=1$
$$\Pr(\theta\le t\mid y)=\int_0^t\po{\beta_n^2\,\theta e^{-\beta_n\theta}}d\theta$$
+ Integramos por partes con $u=\theta$ y $dv=\beta_n^2e^{-\beta_n\theta}d\theta$, así que $v=-\beta_ne^{-\beta_n\theta}$
$$=\Big[-\beta_n\theta e^{-\beta_n\theta}\Big]_0^t+\int_0^t\beta_ne^{-\beta_n\theta}d\theta$$
+ La integral que queda vale $1-e^{-\beta_nt}$
$$=-\beta_nt\,e^{-\beta_nt}+1-e^{-\beta_nt}=1-e^{-\beta_nt}(1+\beta_nt)$$
+ Con $\beta_n=0.009$: en $t=200$ es $\beta_nt=1.8$ y en $t=400$ es $3.6$
$$1-e^{-1.8}(2.8)=0.5372,\qquad1-e^{-3.6}(4.6)=0.8743$$
+ Restamos áreas: $0.8743-0.5372$ y $1-0.8743$. Queda
$$\po{\Pr(\theta_1,\theta_2,\theta_3\mid y)=(0.5372,\;0.3371,\;0.1257)}$$
```r
F200 <- pgamma(200, shape = alpha.n, rate = beta.n)   # cambia: el corte es 200
F400 <- pgamma(400, shape = alpha.n, rate = beta.n)   # cambia: el corte es 400
p <- c(F200, F400 - F200, 1 - F400)                   # cambia: tres tramos en vez de dos
p
#> [1] 0.5371631 0.3371478 0.1256891
```
```python
import numpy as np
from scipy import stats
post = stats.gamma(alpha_n, scale=1/beta_n)   # scale = 1/tasa
F200, F400 = post.cdf([200, 400])
p = np.array([F200, F400 - F200, 1 - F400])   # tres tramos
print(p)
#> [0.53716311 0.33714776 0.12568912]
```
:::

:::paso n Paso 6. Pérdidas esperadas y decisión
? la clasificación más barata.
+ Partimos de la definición; con tres estados la integral es una suma
$$\rho(a,y)=\sum_{i=1}^3L(\theta_i,a)\,\po{\Pr(\theta_i\mid y)}$$
+ Crítica (columna 1: 0, 1, 3)
$$\rho(a_1,y)=0(0.5372)+1(0.3371)+3(0.1257)=0.7142$$
+ Moderada (columna 2: 1, 0, 2)
$$\rho(a_2,y)=1(0.5372)+0(0.3371)+2(0.1257)=0.7885$$
+ Inicial (columna 3: 2, 2, 0)
$$\rho(a_3,y)=2(0.5372)+2(0.3371)+0(0.1257)=1.7486$$
```r
L <- rbind(c(0,1,2), c(1,0,2), c(3,2,0))   # filas: verdadera etapa
as.vector(p %*% L)
#> [1] 0.7142151 0.7885414 1.7486218
```
```python
L = np.array([[0, 1, 2], [1, 0, 2], [3, 2, 0]])   # filas: verdadera etapa
print(p @ L)
#> [0.71421513 0.78854136 1.74862175]
```
+ Queda: se clasifica como **crítica** (la menor pérdida, 0.7142), como en la hoja.
:::


### 5. Pregunta 5: automatizar el cambio de bobinas

> **Enunciado**
>
> En una fábrica de papel se lleva un registro del tiempo que tardan los trabajadores en efectuar el recambio manual de bobinas (operación que se repite varias veces al día), ya que durante ese tiempo el proceso de producción se detiene. Se sabe que el tiempo de recambio tiene una distribución uniforme en el intervalo $(0,\theta)$. Se toma la información de los tiempos de recambio del último día que son (en minutos) 10, 13, 8, 14 y 10. Registros de años pasados indican que $\theta$ tiene una distribución Pareto$(\alpha=5,\beta=3)$. La pérdida por dejar que el recambio se siga efectuando en forma manual es $5\theta$ (en miles de dólares), mientras que el precio de adquirir un equipo para automatizar el recambio es de 80 000 dólares.
>
> **a.** ¿Cuál es la decisión de Bayes?
>
> **b.** Calcular el riesgo de Bayes.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ \begin{gathered}d(y)=\text{la } a \text{ que minimiza }\rho(a,y)\\ RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy\end{gathered}
Fundamental @ U @ y\mid\theta @ 0 @ \theta
```r
 # código del profesor (capítulo 4: integrales)
integrand <- function(theta) {theta*exp(-0.5*theta^2)}
integrate(integrand, lower = 2, upper = Inf)
```
```python
import numpy as np
from scipy.integrate import quad
# Una integral numérica
print(round(quad(lambda t: t*np.exp(-0.5*t**2), 2, np.inf)[0], 7))
#> 0.1353353
```
:::

> **💡 Pistas**
>
> - La Pareto no está en las diapositivas ni en Gelman: su función la da el enunciado de la pregunta 17 de la práctica 1, $f(\theta)=\alpha\beta^\alpha/\theta^{\alpha+1}$, $\theta\ge\beta$.
> - La uniforme trae una condición escondida: θ tiene que ser mayor que todos los datos.
> - La pérdida de comprar no depende de θ.

**Solución**

**Variable:** $y$: tiempo de recambio (minutos), $0<y<\theta$; $\y=(10,13,8,14,10)$, $n=5$, $y_{(n)}=\max y_i=14$. **Parámetro:** $\theta>0$. **Acciones:** $a_1$ = seguir en forma manual, $a_2$ = comprar el equipo.

:::paso f Paso (a). Dist. fundamental
? cómo se genera **un** tiempo.
+ Uniforme de largo θ
$$\fu{f(y\mid\theta)=\frac1\theta},\qquad0<y<\theta$$
:::

:::paso v Paso (a). F.V.
? la información de toda la muestra.
+ Partimos del producto de las cinco fundamentales
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^5\fu{\frac1\theta}=\theta^{-5}$$
+ Todos los datos deben ser menores que θ, y eso ocurre solo si el mayor lo es. Queda
$$\ve{L(\theta\mid\y)=\theta^{-5}},\qquad\theta\ge y_{(n)}=14$$
:::

:::paso a Paso (a). Dist. a priori
? la Pareto(5, 3).
+ Partimos de su función completa
$$\ap{f(\theta)=\frac{5\cdot3^5}{\theta^{5+1}}},\qquad\theta\ge3$$
+ Tachamos $5\cdot3^5$ (no depende de θ). Queda
$$\ap{f(\theta)\propto\theta^{-6}},\qquad\theta\ge3$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\theta\mid\y)$ con su constante.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{-5}}\;\ap{\theta^{-6}}=\theta^{-11}$$
+ De las dos condiciones ($\theta\ge14$ y $\theta\ge3$) manda la más exigente
$$\po{f(\theta\mid\y)\propto\theta^{-11}},\qquad\theta\ge14$$
+ La constante es el inverso del área
$$\int_{14}^{\infty}\theta^{-11}d\theta=\left[\frac{\theta^{-10}}{-10}\right]_{14}^{\infty}=\frac{14^{-10}}{10}$$
+ Reemplazamos
$$\po{f(\theta\mid\y)=\frac{10\cdot14^{10}}{\theta^{11}}},\qquad\theta\ge14$$
+ Es otra vez la forma de la Pareto. Queda
$$\boxed{\po{\theta\mid\y\sim\text{Pareto}(10,\;14)}}$$
:::

:::paso n Paso (a). Pérdida esperada posterior y decisión
? $\rho(a,\y)$ de cada acción.
+ Manual: la pérdida depende de θ, así que se promedia
$$\rho(a_1,\y)=\int_{14}^{\infty}5\theta\,\po{\frac{10\cdot14^{10}}{\theta^{11}}}d\theta$$
+ Sacamos las constantes e integramos
$$=50\cdot14^{10}\int_{14}^{\infty}\theta^{-10}d\theta=50\cdot14^{10}\,\frac{14^{-9}}{9}$$
+ Se cancela $14^9$
$$\rho(a_1,\y)=\frac{50\cdot14}{9}=77.78$$
+ Comprar: cuesta 80 mil sea cual sea θ
$$\rho(a_2,\y)=\int_{14}^{\infty}80\,\po{f(\theta\mid\y)}\,d\theta=80$$
```r
integrand <- function(theta) {5*theta*10*14^10/theta^11}   # cambia: pérdida por posterior
integrate(integrand, lower = 14, upper = Inf)              # cambia: θ empieza en 14
#> 77.77778 with absolute error < 3.9e-05
```
```python
import numpy as np
from scipy.integrate import quad
print(round(quad(lambda theta: 5*theta * 10*14**10/theta**11, 14, np.inf)[0], 5))   # pérdida por posterior
#> 77.77778
```
+ Queda: $77.78<80$, así que la decisión de Bayes es **seguir en forma manual**.
:::

:::paso r Paso (b). Riesgo de Bayes: la respuesta de la hoja
? el costo esperado de la decisión.
+ La hoja responde con la pérdida esperada posterior de la acción elegida para **la muestra observada**
$$\boxed{\rho(d(\y),\y)=77.8\text{ miles de dólares}}$$
+ ⚠️ No es la definición de las diapositivas, que promedia sobre **todas** las muestras posibles
$$RB(d)=\int\rho(d(\y),\y)\,\pr{f(\y)}\,d\y$$
+ En el examen: dar 77.8 y decir que es el de la muestra observada. El cálculo con la definición va en los dos pasos siguientes.
:::

:::paso r Paso (b). Con la definición: la marginal de lo que importa
? la distribución de la muestra. No está en las diapositivas: se deduce.
+ La muestra solo entra en la posterior por $M=\max\{3,\,y_{(n)}\}$: repitiendo el paso (a) sale $\theta\mid\y\sim\text{Pareto}(10,M)$.
+ Si se conoce θ, el máximo supera a $t$ salvo que los cinco datos queden debajo
$$\fu{\Pr(y_{(n)}>t\mid\theta)=1-\left(\frac t\theta\right)^5},\qquad\theta>t$$
+ Para $t\ge3$ promediamos con la priori
$$\pr{\Pr(M>t)}=\int_t^{\infty}\left[1-\frac{t^5}{\theta^5}\right]\ap{\frac{5\cdot3^5}{\theta^6}}d\theta$$
+ Son dos integrales de potencias
$$=5\cdot3^5\left[\frac{t^{-5}}{5}-t^5\,\frac{t^{-10}}{10}\right]=\left(\frac3t\right)^5-\frac12\left(\frac3t\right)^5$$
+ Queda
$$\pr{\Pr(M>t)=\frac12\left(\frac3t\right)^5}$$
+ Es decir, $M=3$ con probabilidad $\tfrac12$, y para $m>3$ la densidad es menos la derivada
$$\pr{f(m)=\frac{5\cdot3^5}{2\,m^6}}$$
:::

:::paso r Paso (b). Con la definición: el promedio
? $RB$ sobre todas las muestras.
+ Con un $M$ cualquiera
$$\rho(a_1)=5\cdot\frac{10M}{9}=\frac{50M}{9},\qquad\rho(a_2)=80$$
+ La regla de Bayes es seguir manual si $50M/9<80$, o sea si $M<14.4$ (aquí $M=14$)
$$\rho(d)=\min\left\{\frac{50M}{9},\;80\right\}$$
+ Promediamos el punto $M=3$ y la parte continua
$$RB=\frac12\cdot\frac{50(3)}{9}+\int_3^{\infty}\min\left\{\frac{50m}{9},\,80\right\}\pr{\frac{5\cdot3^5}{2\,m^6}}dm$$
```r
integrand <- function(m) {pmin(50*m/9, 80)*5*3^5/(2*m^6)}      # cambia: pérdida elegida por marginal
0.5*50*3/9 + integrate(integrand, lower = 3, upper = Inf)$value   # cambia: se suma el punto M = 3
#> [1] 18.74602
```
```python
f = lambda m: min(50*m/9, 80) * 5*3**5/(2*m**6)   # pérdida elegida por marginal
corte = 14.4                                      # ahí 50m/9 llega a 80
integral = quad(f, 3, corte)[0] + quad(f, corte, np.inf)[0]
print(round(0.5*50*3/9 + integral, 5))            # se suma el punto M = 3
# el valor exacto es 18.74607: R se desvía en la última cifra por el quiebre en 14.4
#> 18.74608
```
+ Queda: $RB\approx$ **18.75 miles de dólares**. Es mucho menor que 77.8 porque la muestra observada fue de las extremas.
:::


### 6. Pregunta 6: etapa de insuficiencia renal

> **Enunciado**
>
> Se desea clasificar a un paciente con insuficiencia renal en una de las tres etapas de la enfermedad según la tasa de filtración glomerular (TFG), medida por un dispositivo que introduce error en la medición. El valor observado del dispositivo tiene distribución normal$(\theta,\sigma^2=25)$, siendo $\theta$ la verdadera TFG cuya distribución es normal$(\mu_0=60,\tau_0^2=100)$. Cada etapa de la enfermedad se clasifica de la siguiente manera: etapa crítica: si $\theta<40$, etapa moderada: si $40\le\theta<50$ y etapa inicial: si $\theta\ge50$. La pérdida (en soles) asociada a una clasificación incorrecta está dada en la siguiente tabla:
>
> | Verdadera etapa \ clasificada como | Crítica | Moderada | Inicial |
> |---|---|---|---|
> | Crítica | 0 | 2 | 3 |
> | Moderada | 1 | 0 | 1 |
> | Inicial | 3 | 2 | 0 |
>
> Se ha obtenido una lectura del dispositivo en un paciente obteniéndose $y=40$. ¿Cómo clasificaría la etapa de la enfermedad del paciente?

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
Posterior @ N @ \theta\mid y @ \mu_1 @ \tau_1^2
```r
 # código del profesor (Ejemplo 7, capítulo 2: varianza conocida)
 # Pregunta 1: Distribucion posterior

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
```
```python
import numpy as np
from scipy import stats
# Ejemplo 7: normal con varianza conocida
y = np.array([3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9])
sigma2 = 25; n = len(y)
mu_0, tau2_0 = 0, 100
mu_n = (mu_0/tau2_0 + n*y.mean()/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(mu_n.round(6), round(tau2_n, 6))

# Probabilidad posterior
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n)).round(7))
#> -3.721212 3.030303
#> 0.9837284
```
:::

> **💡 Pistas**
>
> - Normal con priori Normal: la posterior es Normal; se llega completando cuadrados.
> - Las probabilidades de las etapas son áreas de la normal posterior.
> - Ojo: la tabla no es la misma de la pregunta 4.

**Solución**

**Variable:** $y$: lectura del dispositivo, $y\in\mathbb R$; $n=1$, $y=40$. **Parámetro:** $\theta\in\mathbb R$: TFG verdadera. **Estados:** $\theta_1$ crítica $(\theta<40)$, $\theta_2$ moderada $(40\le\theta<50)$, $\theta_3$ inicial $(\theta\ge50)$. **Acciones:** clasificar como crítica ($a_1$), moderada ($a_2$) o inicial ($a_3$).

:::paso f Paso 1. Dist. fundamental
? cómo se genera la lectura.
+ Normal con varianza conocida $\sigma^2=25$
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi(25)}}\exp\left\{-\frac{(y-\theta)^2}{2(25)}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v Paso 2. F.V.
? lo que el dato dice de θ.
+ Una observación: reemplazamos $y=40$ y tachamos la constante, que no depende de θ
$$\ve{L(\theta\mid y)\propto\exp\left\{-\frac{(40-\theta)^2}{2(25)}\right\}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de θ antes de medir.
+ Normal$(60,100)$, también sin su constante
$$\ap{f(\theta)\propto\exp\left\{-\frac{(\theta-60)^2}{2(100)}\right\}}$$
:::

:::paso p Paso 4. Dist. posterior
? $f(\theta\mid y)$ completando cuadrados.
+ Partimos de verosimilitud × priori y sumamos los exponentes
$$\po{f(\theta\mid y)}\propto\exp\left\{-\frac12\left[\ve{\frac{(40-\theta)^2}{25}}+\ap{\frac{(\theta-60)^2}{100}}\right]\right\}$$
+ Desarrollamos los cuadrados
$$\frac{1600-80\theta+\theta^2}{25}+\frac{\theta^2-120\theta+3600}{100}$$
+ Tachamos $\frac{1600}{25}$ y $\frac{3600}{100}$ (no tienen θ) y juntamos
$$\theta^2\left(\tfrac1{25}+\tfrac1{100}\right)-2\theta\left(\tfrac{40}{25}+\tfrac{60}{100}\right)=0.05\,\theta^2-2(2.2)\,\theta$$
+ Sacamos factor 0.05, con $2.2/0.05=44$
$$=0.05\left[\theta^2-2(44)\,\theta\right]$$
+ Sumamos y restamos $44^2$; lo restado es constante y se tacha
$$\po{f(\theta\mid y)\propto\exp\left\{-\frac{0.05}{2}(\theta-44)^2\right\}=\exp\left\{-\frac{(\theta-44)^2}{2(20)}\right\}}$$
```r
y <- 40                     # cambia: una sola lectura
sigma2 <- 25
n <- length(y)
mu.0 <- 60                  # cambia: media a priori
tau2.0 <- 100
mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n
#> [1] 44
#> [1] 20
```
```python
import numpy as np
y = [40]                    # una sola lectura
sigma2 = 25; n = len(y)
mu_0 = 60; tau2_0 = 100
mu_n = (mu_0/tau2_0 + n*np.mean(y)/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(round(mu_n, 6), round(tau2_n, 6))
#> 44.0 20.0
```
+ Queda
$$\boxed{\po{\theta\mid y\sim N(44,\;20)}}$$
:::

:::paso p Paso 5. Probabilidad de cada etapa
? áreas de la posterior.
+ Estandarizamos los dos cortes
$$\Pr(\theta<40\mid y)=\Phi\!\left(\tfrac{40-44}{\sqrt{20}}\right)=\Phi(-0.894)=0.1855$$
$$\Pr(\theta<50\mid y)=\Phi\!\left(\tfrac{50-44}{\sqrt{20}}\right)=\Phi(1.342)=0.9101$$
+ Restamos: $0.9101-0.1855$ y $1-0.9101$. Queda
$$\po{\Pr(\theta_1,\theta_2,\theta_3\mid y)=(0.1855,\;0.7246,\;0.0899)}$$
```r
F40 <- pnorm(40, mean = mu.n, sd = sqrt(tau2.n))   # cambia: el corte es 40
F50 <- pnorm(50, mean = mu.n, sd = sqrt(tau2.n))   # cambia: el corte es 50
p <- c(F40, F50 - F40, 1 - F50)                    # cambia: tres tramos
p
#> [1] 0.18554668 0.72459707 0.08985625
```
```python
from scipy import stats
F40, F50 = stats.norm.cdf([40, 50], loc=mu_n, scale=np.sqrt(tau2_n))
p = np.array([F40, F50 - F40, 1 - F50])   # tres tramos
print(p)
#> [0.18554668 0.72459707 0.08985625]
```
:::

:::paso n Paso 6. Pérdidas esperadas y decisión
? la clasificación más barata.
+ Partimos de la definición; con tres estados la integral es una suma
$$\rho(a,y)=\sum_{i=1}^3L(\theta_i,a)\,\po{\Pr(\theta_i\mid y)}$$
+ Crítica (columna 0, 1, 3)
$$\rho(a_1,y)=1(0.7246)+3(0.0899)=0.9942$$
+ Moderada (columna 2, 0, 2)
$$\rho(a_2,y)=2(0.1855)+2(0.0899)=0.5508$$
+ Inicial (columna 3, 1, 0)
$$\rho(a_3,y)=3(0.1855)+1(0.7246)=1.2812$$
```r
L <- rbind(c(0,2,3), c(1,0,1), c(3,2,0))   # filas: verdadera etapa
as.vector(p %*% L)
#> [1] 0.9941658 0.5508059 1.2812371
```
```python
L = np.array([[0, 2, 3], [1, 0, 1], [3, 2, 0]])   # filas: verdadera etapa
print(p @ L)
#> [0.99416581 0.55080586 1.28123712]
```
+ Queda: se clasifica como **moderada** (0.5508), como en la hoja.
:::


### 7. Pregunta 7: cómo financiar un pozo petrolero

> **Enunciado**
>
> Un empresario petrolero debe decidir cómo financiar la perforación de un pozo cuyo costo es 100000 dólares. El empresario tiene tres opciones disponibles: financiar la perforación con recursos propios (reteniendo todas las ganancias), aceptar 70000 dólares de inversionistas y pagarles el 50 % de todas las utilidades y aceptar 120000 dólares de inversionistas y pagarles el 90 % de las ganancias. Las ganancias serán $3\theta$ dólares, donde $\theta$ es el número de barriles de petróleo. De experiencias pasadas se sabe que $\theta=0$ con probabilidad 0.9, y para $\theta>0$ se tiene la función de densidad:
>
> $$f(\theta)=\frac{0.1}{300000}\exp\left\{-\frac{\theta}{30000}\right\}$$
>
> Una prueba geológica es ejecutada para evaluar la presencia de petróleo en el área dada. La prueba indica el tipo de estructura geológica, $y_1$, $y_2$ o $y_3$, que está presente en el área. Se sabe que:
>
> $$f(y\mid\theta)=\begin{cases}0.8\exp\left\{-\frac{\theta}{100000}\right\}&y=y_1\\0.2&y=y_2\\0.8\left(1-\exp\left\{-\frac{\theta}{100000}\right\}\right)&y=y_3\end{cases}$$
>
> **a.** Hallar las pérdidas esperadas posteriores y la regla de Bayes.
>
> **b.** Calcular el riesgo de Bayes.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ \begin{gathered}d(y)=\text{la } a \text{ que minimiza }\rho(a,y)\\ RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy\end{gathered}
= Teorema de Bayes @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}
= Fundamental (la del enunciado) @ \fu{f(y\mid\theta)=\begin{cases}0.8\,e^{-\theta/100000}&y=y_1\\0.2&y=y_2\\0.8\,(1-e^{-\theta/100000})&y=y_3\end{cases}}
= A priori (la del enunciado) @ \begin{gathered}\ap{\Pr(\theta=0)=0.9}\\ \ap{f(\theta)=\tfrac{0.1}{300000}e^{-\theta/30000}},\;\;\theta>0\end{gathered}
```r
 # código del profesor (capítulo 4: integrales)
integrand <- function(theta) {theta*exp(-0.5*theta^2)}
integrate(integrand, lower = 2, upper = Inf)
```
```python
import numpy as np
from scipy.integrate import quad
# Una integral numérica
print(round(quad(lambda t: t*np.exp(-0.5*t**2), 2, np.inf)[0], 7))
#> 0.1353353
```
:::

> **💡 Pistas**
>
> - La priori es mixta: un punto en 0 más una parte continua. Toda esperanza tiene dos sumandos.
> - Comprueba que la priori sume 1 antes de usarla.
> - Las tres pérdidas son rectas en θ: solo necesitas E[θ | y].
> - La pérdida es el negativo de lo que ganas.

**Solución**

⚠️ **Revisa el enunciado:** la parte continua debe sumar 0.1, pero tal como está impresa, $\frac{0.1}{300000}e^{-\theta/30000}$, suma solo $0.1\cdot\frac{30000}{300000}=0.01$. Los dos números deben ser iguales. Se toma **300000 en ambos**: así la ganancia media, $3E[\theta]=90000$, es comparable con el costo del pozo. Al final está el resultado con 30000 en ambos: **la regla es la misma**, cambia el riesgo.

**Variable:** $y$: estructura geológica, $y\in\{y_1,y_2,y_3\}$, una sola prueba. **Parámetro:** $\theta\ge0$ (barriles). **Acciones:** $a_1$ = recursos propios, $a_2$ = aceptar 70000 y pagar el 50 %, $a_3$ = aceptar 120000 y pagar el 90 %.

:::paso f Paso (a). Dist. fundamental y F.V.
? qué tan probable es cada estructura según θ.
+ Con una sola prueba, la F.V. es la misma función vista en θ
$$\fu{f(y_1\mid\theta)=0.8\,e^{-\theta/100000}}$$
$$\fu{f(y_2\mid\theta)=0.2}$$
$$\fu{f(y_3\mid\theta)=0.8\,(1-e^{-\theta/100000})}$$
+ En $\theta=0$ (pozo seco) valen
$$\fu{f(y_1\mid0)=0.8,\quad f(y_2\mid0)=0.2,\quad f(y_3\mid0)=0}$$
:::

:::paso a Paso (a). Dist. a priori
? la priori mixta, ya corregida.
+ Un punto en 0 y una parte continua
$$\ap{\Pr(\theta=0)=0.9,\qquad f(\theta)=\frac{0.1}{300000}e^{-\theta/300000},\;\;\theta>0}$$
+ Comprobamos que suma 1
$$0.9+\frac{0.1}{300000}\cdot300000=0.9+0.1=1$$
:::

:::paso n Paso (a). Función pérdida
? lo que se pone menos lo que se gana.
+ Recursos propios: pone 100000 y gana $3\theta$
$$L(\theta,a_1)=100000-3\theta$$
+ Con 70000 de inversionistas pone 30000 y se queda con la mitad
$$L(\theta,a_2)=30000-1.5\,\theta$$
+ Con 120000 le sobran 20000 y se queda con el 10 %
$$L(\theta,a_3)=-20000-0.3\,\theta$$
+ Una pérdida negativa es una ganancia.
:::

:::paso r Paso (a). Marginal de la prueba
? $f(y)$: el punto en 0 más la integral.
+ Partimos de
$$\pr{f(y)}=\ap{0.9}\,\fu{f(y\mid0)}+\int_0^{\infty}\fu{f(y\mid\theta)}\,\ap{f(\theta)}\,d\theta$$
+ La integral que se repite; los exponentes se suman: $\frac1{100000}+\frac1{300000}=\frac{4}{300000}=\frac1{75000}$
$$\int_0^{\infty}e^{-\theta/100000}\,\frac{0.1}{300000}e^{-\theta/300000}d\theta=\frac{0.1}{300000}\int_0^\infty e^{-\theta/75000}d\theta$$
+ La exponencial integra 75000
$$=\frac{0.1}{300000}(75000)=0.025$$
+ Para $y_1$
$$\pr{f(y_1)}=0.9(0.8)+0.8(0.025)=0.72+0.02=0.74$$
+ Para $y_2$ (no depende de θ)
$$\pr{f(y_2)}=0.2(0.9+0.1)=0.2$$
+ Para $y_3$: el punto 0 no aporta y la parte continua es $0.1-0.025$
$$\pr{f(y_3)}=0+0.8(0.1-0.025)=0.06$$
+ Queda (suma 1)
$$\pr{f(y)=(0.74,\;0.20,\;0.06)}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\theta\mid y)$ para cada estructura: también es mixta.
+ Partimos de Bayes, por separado en el punto y en la parte continua
$$\po{\Pr(\theta=0\mid y)}=\frac{0.9\,f(y\mid0)}{\pr{f(y)}},\qquad\po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}$$
+ Con $y_1$: el punto es $0.72/0.74$
$$\po{\Pr(\theta=0\mid y_1)=0.9730}$$
$$\po{f(\theta\mid y_1)=\frac{0.8}{0.74}\cdot\frac{0.1}{300000}\,e^{-\theta/75000}},\;\;\theta>0$$
+ Con $y_2$: el 0.2 se cancela y la posterior es la misma priori
$$\po{\Pr(\theta=0\mid y_2)=0.9,\qquad f(\theta\mid y_2)=\frac{0.1}{300000}e^{-\theta/300000}}$$
+ Con $y_3$: ya no puede ser un pozo seco. La constante es $\frac{0.8}{0.06}\cdot\frac{0.1}{300000}=\frac1{225000}$
$$\po{\Pr(\theta=0\mid y_3)=0}$$
$$\po{f(\theta\mid y_3)=\frac{1}{225000}\left(e^{-\theta/300000}-e^{-\theta/75000}\right)},\;\;\theta>0$$
:::

:::paso p Paso (a). Media posterior
? $E[\theta\mid y]$, lo único que piden las tres rectas.
+ El punto $\theta=0$ no aporta. Usamos la integral Gamma
$$\int_0^{\infty}\theta\,e^{-\theta/b}d\theta=\Gamma(2)\,b^2=b^2$$
+ Con $y_1$ ($b=75000$)
$$\po{E[\theta\mid y_1]}=\frac{0.8}{0.74}\cdot\frac{0.1}{300000}(75000)^2=\frac{0.8(1875)}{0.74}=2027.03$$
+ Con $y_2$ ($b=300000$)
$$\po{E[\theta\mid y_2]}=\frac{0.1}{300000}(300000)^2=30000$$
+ Con $y_3$
$$\po{E[\theta\mid y_3]}=\frac{300000^2-75000^2}{225000}=375000$$
:::

:::paso n Paso (a). Pérdidas esperadas y regla
? $\rho(a,y)$ de cada acción.
+ Como las pérdidas son rectas en θ, la esperanza entra directo
$$\rho(a_1,y)=100000-3\,\po{E[\theta\mid y]}$$
$$\rho(a_2,y)=30000-1.5\,\po{E[\theta\mid y]}$$
$$\rho(a_3,y)=-20000-0.3\,\po{E[\theta\mid y]}$$
+ $y_1$, con 2027.03
$$\rho=(93918.92,\;\;26959.46,\;\;\mathbf{-20608.11})$$
+ $y_2$, con 30000
$$\rho=(10000,\;\;-15000,\;\;\mathbf{-29000})$$
+ $y_3$, con 375000
$$\rho=(\mathbf{-1025000},\;\;-532500,\;\;-132500)$$
+ La menor de cada una. Queda
$$\boxed{d(y_1)=a_3,\quad d(y_2)=a_3,\quad d(y_3)=a_1}$$
+ Solo si la prueba da $y_3$ conviene arriesgar todo el dinero propio.
:::

:::paso r Paso (b). Riesgo de Bayes
? el promedio de la pérdida elegida.
+ Partimos de la definición
$$RB(d)=\sum_y\rho(d(y),y)\,\pr{f(y)}$$
+ Reemplazamos
$$\begin{gathered}-20608.11(0.74)-29000(0.20)-1025000(0.06)\\=-15250-5800-61500\end{gathered}$$
```r
s <- 300000                                              # el mismo número en la constante y en el exponente
priori <- function(theta) {0.1/s*exp(-theta/s)}          # parte continua de la priori
f1 <- function(theta) {0.8*exp(-theta/100000)}
f2 <- function(theta) {0.2 + 0*theta}
f3 <- function(theta) {0.8*(1 - exp(-theta/100000))}
resumen <- function(f) {
  integrand <- function(u) {f(s*u)*priori(s*u)*s}        # cambia: fundamental por priori, con theta = s*u
  fy <- 0.9*f(0) + integrate(integrand, lower = 0, upper = Inf)$value   # cambia: se suma el punto en 0
  integrand <- function(u) {s*u*f(s*u)*priori(s*u)*s}    # cambia: ahora multiplicado por theta
  E <- integrate(integrand, lower = 0, upper = Inf)$value/fy
  c(fy = fy, E = E, a1 = 100000 - 3*E, a2 = 30000 - 1.5*E, a3 = -20000 - 0.3*E)
}
tabla <- rbind(y1 = resumen(f1), y2 = resumen(f2), y3 = resumen(f3))
round(tabla, 2)
sum(apply(tabla[, 3:5], 1, min)*tabla[, "fy"])
#>      fy         E          a1         a2         a3
#> y1 0.74   2027.03    93918.92   26959.46  -20608.11
#> y2 0.20  30000.00    10000.00  -15000.00  -29000.00
#> y3 0.06 375000.00 -1025000.00 -532500.00 -132500.00
#> [1] -82550
```
```python
import numpy as np
import pandas as pd
from scipy.integrate import quad
s = 300000                                              # el mismo número en la constante y en el exponente
priori = lambda theta: 0.1/s*np.exp(-theta/s)           # parte continua de la priori
f1 = lambda theta: 0.8*np.exp(-theta/100000)
f2 = lambda theta: 0.2
f3 = lambda theta: 0.8*(1 - np.exp(-theta/100000))
def resumen(f):
    fy = 0.9*f(0) + quad(lambda u: f(s*u)*priori(s*u)*s, 0, np.inf)[0]    # theta = s*u; se suma el punto en 0
    E = quad(lambda u: s*u*f(s*u)*priori(s*u)*s, 0, np.inf)[0]/fy
    return dict(fy=fy, E=E, a1=100000 - 3*E, a2=30000 - 1.5*E, a3=-20000 - 0.3*E)
def tabla():
    d = pd.DataFrame([resumen(f) for f in (f1, f2, f3)], index=['y1', 'y2', 'y3'])
    print(d.round(2).to_string())
    print(round((d[['a1', 'a2', 'a3']].min(axis=1)*d.fy).sum(), 2))
tabla()
#>       fy          E          a1         a2         a3
#> y1  0.74    2027.03    93918.92   26959.46  -20608.11
#> y2  0.20   30000.00    10000.00  -15000.00  -29000.00
#> y3  0.06  375000.00 -1025000.00 -532500.00 -132500.00
#> -82550.0
```
+ Queda
$$\boxed{RB=-82550\text{ dólares}}$$
+ Es una **ganancia** esperada de 82550 dólares.
:::

:::paso n Si se corrige la constante en vez del exponente
? el resultado con 30000 en ambos lugares.
+ La otra corrección posible es
$$\ap{f(\theta)=\frac{0.1}{30000}e^{-\theta/30000}},\qquad\theta>0$$
+ Los pasos son los mismos; solo cambia ese número
```r
s <- 30000
tabla <- rbind(y1 = resumen(f1), y2 = resumen(f2), y3 = resumen(f3))
round(tabla, 2)
sum(apply(tabla[, 3:5], 1, min)*tabla[, "fy"])
#>      fy        E        a1        a2        a3
#> y1 0.78  1817.08  94548.76  27274.38 -20545.12
#> y2 0.20  3000.00  91000.00  25500.00 -20900.00
#> y3 0.02 53076.92 -59230.77 -49615.38 -35923.08
#> [1] -21330.3
```
```python
s = 30000
tabla()
#>       fy         E        a1        a2        a3
#> y1  0.78   1817.08  94548.76  27274.38 -20545.12
#> y2  0.20   3000.00  91000.00  25500.00 -20900.00
#> y3  0.02  53076.92 -59230.77 -49615.38 -35923.08
#> -21330.3
```
+ Queda: la **misma regla** $(a_3,a_3,a_1)$, con $RB=-21330$ dólares.
:::


### 8. Pregunta 8: pérdida lineal asimétrica

> **Enunciado**
>
> Hallar el estimador para $\theta$ considerando la función pérdida definida por:
>
> $$L(\theta,a)=\begin{cases}k_0(\theta-a)&\text{si }\theta\ge a\\k_1(a-\theta)&\text{si }\theta<a\end{cases}$$
>
> donde $k_0>0$ y $k_1>0$.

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
? el $a$ que minimiza. No está en las diapositivas: se deduce.
+ Primer tramo: el borde vale $(a-a)f(a)=0$ y queda la derivada de adentro, que es 1
$$\frac{d}{da}\left[k_1\int_{-\infty}^{a}(a-\theta)f(\theta\mid y)\,d\theta\right]=k_1\int_{-\infty}^{a}f(\theta\mid y)\,d\theta=k_1F(a)$$
+ Segundo tramo: el borde también es 0 y la derivada de adentro es $-1$
$$\frac{d}{da}\left[k_0\int_{a}^{\infty}(\theta-a)f(\theta\mid y)\,d\theta\right]=-k_0\int_{a}^{\infty}f(\theta\mid y)\,d\theta=-k_0\,[1-F(a)]$$
+ Sumamos e igualamos a cero
$$k_1F(a)-k_0\,[1-F(a)]=0$$
+ Abrimos el corchete y juntamos $F(a)$
$$(k_0+k_1)\,F(a)=k_0$$
+ Despejamos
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

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
post = stats.gamma(3, scale=1/2)   # una posterior cualquiera, de ejemplo
for k0, k1 in [(1, 1), (3, 1), (1, 4)]:
    rho = lambda a: (k1 * quad(lambda t: (a - t) * post.pdf(t), 0, a)[0]
                     + k0 * quad(lambda t: (t - a) * post.pdf(t), a, np.inf)[0])
    a = minimize_scalar(rho, bounds=(0.01, 10), method="bounded", options={"xatol": 1e-8}).x
    print(k0, k1, round(a, 3), round(post.ppf(k0 / (k0 + k1)), 3))   # el mínimo buscado, y el cuantil
#> 1 1 1.337 1.337
#> 3 1 1.96 1.96
#> 1 4 0.768 0.768
```


### 9. Pregunta 9: pérdida cuadrática ponderada

> **Enunciado**
>
> Hallar el estimador para $\theta$ considerando la función pérdida:
>
> $$L(\theta,a)=w(\theta)\,(a-\theta)^2$$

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
? el $a$ que minimiza. No está en las diapositivas: se deduce.
+ Derivamos respecto de $a$ dentro de la integral
$$\frac{d\rho}{da}=\int_\Theta 2\,w(\theta)(a-\theta)f(\theta\mid y)\,d\theta=0$$
+ Cancelamos el 2 y separamos las dos integrales
$$\int_\Theta a\,w(\theta)f(\theta\mid y)\,d\theta-\int_\Theta\theta\,w(\theta)f(\theta\mid y)\,d\theta=0$$
+ $a$ es constante para la integral: sale afuera
$$a\int w(\theta)f(\theta\mid y)\,d\theta=\int\theta\,w(\theta)f(\theta\mid y)\,d\theta$$
+ Cada integral es una esperanza posterior. Queda
$$\boxed{\hat\theta=\frac{E[\theta\,w(\theta)\mid y]}{E[w(\theta)\mid y]}}$$
+ La segunda derivada es $2E[w(\theta)\mid y]>0$: es mínimo
$$\frac{d^2\rho}{da^2}>0$$
+ Con $w(\theta)=1$ vuelve la media posterior. Las esperanzas son **posteriores** (la hoja no lo escribe).
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
post = stats.gamma(3, scale=1/2)   # una posterior cualquiera, de ejemplo
E = lambda g: quad(lambda t: g(t) * post.pdf(t), 0, np.inf)[0]
for nombre, w in [("w = 1", lambda t: 1), ("w = theta", lambda t: t), ("w = 1/theta", lambda t: 1 / t)]:
    a = minimize_scalar(lambda a: E(lambda t: w(t) * (a - t)**2)).x
    print(nombre, round(a, 3), round(E(lambda t: t * w(t)) / E(w), 3))   # el mínimo buscado, y la fórmula
#> w = 1 1.5 1.5
#> w = theta 2.0 2.0
#> w = 1/theta 1.0 1.0
```


### 10. Pregunta 10: clientes sospechosos de lavado

> **Enunciado**
>
> Una financiera está realizando auditorías internas debido a las regulaciones para la prevención de lavado de activos que exige un organismo del Gobierno. Si se define $\theta$ como la probabilidad de que un cliente sea considerado sospechoso y se sabe que la distribución a priori es beta(9, 11).
>
> **a.** Hallar la distribución posterior si en una muestra de 15 clientes se obtuvo que 7 de ellos han sido considerados sospechosos.
>
> **b.** Estimar $\theta$ bajo la función pérdida cuadrática, valor absoluto y 0-1.
>
> **c.** Obtener un intervalo de credibilidad central y de máxima densidad posterior del 98 % para $\theta$.
>
> **d.** Se desea probar si la probabilidad que un cliente sea considerado sospechoso es mayor del 50 %. Calcular el odds a priori, el odds posterior y el factor de Bayes.

:::dist
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Intervalo central @ \Pr(\theta<q_1\mid y)=\Pr(\theta>q_2\mid y)=\alpha/2
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ BI @ y\mid\theta @ n @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior+E @ BE @ \theta\mid y @ \alpha_n @ \beta_n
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

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes
#> 4 6 11
#> 0.5454545
#> 0.5154692
#> 0.4545455
#> [0.1622986 1.1916803]
#> [0.126234 1.117443]
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
```
:::

> **💡 Pistas**
>
> - Beta con Binomial: se suman éxitos a α y fracasos a β.
> - Media y moda de la Beta están en la tabla de Gelman.
> - La pregunta afirma «mayor del 50 %»: esa es H₁.

**Solución**

**Variable:** $y$: clientes sospechosos entre $n=15$, $y\in\{0,1,\dots,15\}$; se observó $y=7$. **Parámetro:** $\theta\in(0,1)$: probabilidad de que un cliente sea sospechoso.

:::paso f Paso (a). Dist. fundamental
? cómo se genera el número de sospechosos.
+ Binomial con $n=15$
$$\fu{f(y\mid\theta)=\binom{15}{y}\theta^{y}(1-\theta)^{15-y}},\qquad y=0,1,\dots,15$$
:::

:::paso v Paso (a). F.V.
? lo que el dato dice de θ.
+ Reemplazamos $y=7$ y tachamos $\binom{15}{7}$, que no depende de θ
$$\ve{L(\theta\mid y)\propto\theta^{7}(1-\theta)^{8}}$$
:::

:::paso a Paso (a). Dist. a priori
? la beta(9, 11).
+ Partimos de su función completa
$$\ap{f(\theta)=\frac{\Gamma(20)}{\Gamma(9)\Gamma(11)}\theta^{9-1}(1-\theta)^{11-1}}$$
+ Tachamos la constante. Queda
$$\ap{f(\theta)\propto\theta^{8}(1-\theta)^{10}}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\theta\mid y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid y)}\propto\ve{\theta^{7}(1-\theta)^{8}}\;\ap{\theta^{8}(1-\theta)^{10}}$$
+ Sumamos los exponentes de cada base
$$\po{f(\theta\mid y)\propto\theta^{15}(1-\theta)^{18}=\theta^{16-1}(1-\theta)^{19-1}}$$
+ Es el núcleo de una Beta
```r
y <- 7                      # cambia: sospechosos observados
n <- 15                     # cambia: clientes de la muestra
alpha <- 9                  # cambia: priori BE(9, 11)
beta <- 11                  # cambia
alpha.n <- alpha + y        # cambia: se suman los éxitos
beta.n <- beta + n - y      # cambia: se suman los fracasos
alpha.n
beta.n
#> [1] 16
#> [1] 19
```
```python
y = 7; n = 15
alpha = 9; beta = 11         # priori BE(9, 11)
alpha_n = alpha + y
beta_n = beta + n - y
print(alpha_n, beta_n)
#> 16 19
```
+ Queda
$$\boxed{\po{\theta\mid y\sim\mathcal{BE}(16,\;19)}}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? $\hat\theta$ con pérdida cuadrática, valor absoluto y 0-1.
+ Cuadrática: la **media** posterior
$$E[\theta\mid y]=\frac{\alpha_n}{\alpha_n+\beta_n}=\frac{16}{35}=0.4571$$
+ Valor absoluto: la **mediana** posterior, el valor que deja 0.5 a cada lado. No tiene fórmula cerrada: se pide el cuantil
+ 0-1: la **moda** posterior
$$\text{Moda}=\frac{\alpha_n-1}{\alpha_n+\beta_n-2}=\frac{15}{33}=0.4545$$
```r
theta.est.1 <- alpha.n/(alpha.n + beta.n)                 # cambia: media de la Beta
theta.est.1
theta.est.2 <- qbeta(0.5, shape1 = alpha.n, shape2 = beta.n)   # cambia: qbeta
theta.est.2
theta.est.3 <- (alpha.n - 1)/(alpha.n + beta.n - 2)       # cambia: moda de la Beta
theta.est.3
#> [1] 0.4571429
#> [1] 0.4563173
#> [1] 0.4545455
```
```python
import numpy as np
from scipy import stats
post = stats.beta(alpha_n, beta_n)
print(post.mean().round(7))              # media
print(post.median().round(7))            # mediana
print(round((alpha_n - 1)/(alpha_n + beta_n - 2), 7))   # moda
#> 0.4571429
#> 0.4563173
#> 0.4545455
```
+ Queda: **0.4571**, **0.4563** y **0.4545**, como en la hoja.
:::

:::paso p Paso (c). Intervalos del 98 %
? el intervalo central y el de máxima densidad posterior (HPD).
+ **Central:** deja la misma probabilidad en cada cola
$$\Pr(\theta<q_1\mid y)=\Pr(\theta>q_2\mid y)=\frac{0.02}{2}$$
+ **HPD:** contiene los valores de mayor densidad, así que es el más corto. Se calcula con `hpd`, como en el código del profesor
```r
q1 <- qbeta(0.01, shape1 = alpha.n, shape2 = beta.n)      # cambia: qbeta
q2 <- qbeta(0.99, shape1 = alpha.n, shape2 = beta.n)      # cambia: qbeta
c(q1, q2)
library(TeachingDemos)
hpd(qbeta, shape1 = alpha.n, shape2 = beta.n, conf = 0.98)   # cambia: qbeta
#> [1] 0.2709096 0.6504720
#> [1] 0.2693377 0.6488234
```
```python
print(post.ppf([0.01, 0.99]))   # central
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
print(hpd(post, 0.98))
#> [0.27090963 0.65047205]
#> [0.26933766 0.64882345]
```
+ Queda: central **(0.2709, 0.6505)** y HPD **(0.2693, 0.6488)**, como en la hoja.
:::

:::paso n Paso (d). Hipótesis
? escribir la afirmación en términos del parámetro.
+ Planteamos (en $H_1$ va lo que se quiere afirmar)
$$H_0:\theta\le0.5\qquad H_1:\theta>0.5$$
:::

:::paso a Paso (d). Odds a priori
? cuántas veces más probable era $H_1$ que $H_0$ **antes** de los datos.
+ Partimos de las probabilidades con la priori
$$\ap{\pi_i=\Pr(H_i)}\text{ con }\ap{f(\theta)},\qquad\text{odds a priori}=\frac{\pi_1}{\pi_0}$$
```r
pi.1 <- pbeta(0.5, shape1 = alpha, shape2 = beta, lower.tail = FALSE)   # cambia: Beta y H1 es theta > 0.5
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
c(pi.0, pi.1)
odds.priori
#> [1] 0.6761971 0.3238029
#> [1] 0.4788589
```
```python
priori = stats.beta(alpha, beta)
pi_1 = priori.sf(0.5); pi_0 = 1 - pi_1   # sf es 1 - cdf
odds_priori = pi_1/pi_0
print(round(pi_0, 9), round(pi_1, 9))
print(round(odds_priori, 10))
#> 0.676197052 0.323802948
#> 0.4788588578
```
:::

:::paso p Paso (d). Odds posterior
? lo mismo, **después** de los datos.
+ Partimos de las probabilidades con la posterior
$$\po{\alpha_i=\Pr(H_i\mid y)}\text{ con }\po{f(\theta\mid y)},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}$$
```r
alpha.1 <- pbeta(0.5, shape1 = alpha.n, shape2 = beta.n, lower.tail = FALSE)   # cambia: Beta y H1 es theta > 0.5
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
c(alpha.0, alpha.1)
odds.posterior
#> [1] 0.6962043 0.3037957
#> [1] 0.4363599
```
```python
alpha_1 = post.sf(0.5); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(round(alpha_0, 9), round(alpha_1, 9))
print(round(odds_posterior, 7))
#> 0.696204319 0.303795681
#> 0.4363599
```
:::

:::paso n Paso (d). Factor de Bayes y decisión
? cuánto cambiaron los datos la creencia, y qué hipótesis se elige.
+ Partimos de la definición
$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
B <- odds.posterior/odds.priori
B
#> [1] 0.9112496
```
```python
B = odds_posterior/odds_priori
print(round(B, 8))
#> 0.91124961
```
+ Queda: odds a priori **0.4789**, odds posterior **0.4364**, $B=$ **0.9112**, como en la hoja.
+ **Decisión:** $H_0$, porque $\alpha_0=0.696>\alpha_1=0.304$. No se puede afirmar que sea mayor del 50 %; y como $B$ es apenas menor que 1, los datos aportan evidencia débil, a favor de $H_0$.
:::


### 11. Pregunta 11: horas de voluntariado

> **Enunciado**
>
> Una organización sin fines de lucro evalúa el tiempo (en miles de horas) que los estudiantes dedican a realizar trabajo voluntario cada mes. Se toma una muestra aleatoria de 5 estudiantes y se pregunta cuánto tiempo dedicaron a trabajar voluntariamente el mes pasado encontrando una media de ocho horas. Se sabe que la distribución fundamental es exponencial con parámetro $\theta$, cuya distribución a priori es proporcional a $\theta^3\exp\{-2\theta\}$.
>
> **a.** Hallar la distribución posterior.
>
> **b.** Estimar $\theta$ bajo la función pérdida cuadrática, valor absoluto y 0-1.
>
> **c.** Obtener un intervalo de credibilidad central y de máxima densidad posterior del 94 % para $\theta$.
>
> **d.** Suponga que se desea probar $H_0:\theta\le2.5$ versus $H_1:\theta>2.5$. Calcular el odds a priori, el odds posterior y el factor de Bayes.

:::dist
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Intervalo central @ \Pr(\theta<q_1\mid y)=\Pr(\theta>q_2\mid y)=\alpha/2
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ E @ y\mid\theta @ \theta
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

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes
#> 4 6 11
#> 0.5454545
#> 0.5154692
#> 0.4545455
#> [0.1622986 1.1916803]
#> [0.126234 1.117443]
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
```
:::

> **💡 Pistas**
>
> - Cuidado con las unidades: 8 horas son 0.008 miles de horas.
> - Reconoce la priori por su núcleo: θ^(α−1)·e^(−βθ).
> - En la F.V. de la exponencial solo importa la suma de los datos.

**Solución**

**Variable:** $y$: tiempo de voluntariado al mes, en **miles** de horas, $y>0$; $\y=(y_1,\dots,y_5)$, $n=5$. La media es 8 horas $=0.008$ miles de horas, así que $\sum y_i=5(0.008)=0.04$. **Parámetro:** $\theta>0$.

:::paso f Paso (a). Dist. fundamental
? cómo se genera **un** tiempo.
+ Exponencial con tasa θ
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0$$
:::

:::paso v Paso (a). F.V.
? la información de toda la muestra.
+ Partimos del producto de las cinco fundamentales
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^5\fu{\theta e^{-\theta y_i}}$$
+ Se juntan las bases iguales: cinco θ, y los exponentes se suman
$$=\theta^{5}e^{-\theta\sum y_i}$$
+ Reemplazamos $\sum y_i=0.04$. Queda
$$\ve{L(\theta\mid\y)=\theta^{5}e^{-0.04\,\theta}}$$
:::

:::paso a Paso (a). Dist. a priori
? reconocer la priori por su núcleo.
+ Escribimos $\theta^3=\theta^{4-1}$ y comparamos con $\theta^{\alpha-1}e^{-\beta\theta}$
$$\ap{f(\theta)\propto\theta^{4-1}e^{-2\theta}}\;\Rightarrow\;\ap{\theta\sim G(4,\;2)}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\theta\mid\y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{5}e^{-0.04\,\theta}}\;\ap{\theta^{3}e^{-2\theta}}$$
+ Sumamos exponentes: $5+3=8$ y $0.04+2=2.04$
$$\po{f(\theta\mid\y)\propto\theta^{8}e^{-2.04\,\theta}=\theta^{9-1}e^{-2.04\,\theta}}$$
+ Es el núcleo de una Gamma
```r
n <- 5                      # cambia: 5 estudiantes
suma <- n*0.008             # cambia: suma de los datos, en miles de horas
alpha <- 4                  # cambia: priori G(4, 2)
beta <- 2                   # cambia
alpha.n <- alpha + n        # cambia: en la exponencial, a alpha se le suma n
beta.n <- beta + suma       # cambia: y a beta, la suma de los datos
alpha.n
beta.n
#> [1] 9
#> [1] 2.04
```
```python
n = 5; suma = n*0.008
alpha = 4; beta = 2         # priori G(4, 2)
alpha_n = alpha + n
beta_n = beta + suma
print(alpha_n, round(beta_n, 7))
#> 9 2.04
```
+ Queda
$$\boxed{\po{\theta\mid\y\sim G(9,\;2.04)}}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? $\hat\theta$ con pérdida cuadrática, valor absoluto y 0-1.
+ Cuadrática: la **media** posterior
$$E[\theta\mid\y]=\frac{\alpha_n}{\beta_n}=\frac{9}{2.04}=4.4118$$
+ Valor absoluto: la **mediana** posterior, el valor que deja 0.5 a cada lado. No tiene fórmula cerrada: se pide el cuantil
+ 0-1: la **moda** posterior
$$\text{Moda}=\frac{\alpha_n-1}{\beta_n}=\frac{8}{2.04}=3.9216$$
```r
theta.est.1 <- alpha.n/beta.n
theta.est.1
theta.est.2 <- qgamma(0.5, shape = alpha.n, rate = beta.n)
theta.est.2
theta.est.3 <- (alpha.n - 1)/beta.n
theta.est.3
#> [1] 4.411765
#> [1] 4.249486
#> [1] 3.921569
```
```python
import numpy as np
from scipy import stats
post = stats.gamma(alpha_n, scale=1/beta_n)
print(post.mean().round(7))              # media
print(post.median().round(7))            # mediana
print(round((alpha_n - 1)/beta_n, 7))   # moda
#> 4.4117647
#> 4.2494859
#> 3.9215686
```
+ Queda: **4.4118**, **4.2495** y **3.9216**, como en la hoja.
:::

:::paso p Paso (c). Intervalos del 94 %
? el intervalo central y el de máxima densidad posterior (HPD).
+ **Central:** deja la misma probabilidad en cada cola
$$\Pr(\theta<q_1\mid \y)=\Pr(\theta>q_2\mid \y)=\frac{0.06}{2}$$
+ **HPD:** contiene los valores de mayor densidad, así que es el más corto. Se calcula con `hpd`, como en el código del profesor
```r
q1 <- qgamma(0.03, shape = alpha.n, rate = beta.n)   # cambia: cola de 0.03
q2 <- qgamma(0.97, shape = alpha.n, rate = beta.n)   # cambia: cola de 0.03
c(q1, q2)
library(TeachingDemos)
hpd(qgamma, shape = alpha.n, rate = beta.n, conf = 0.94)   # cambia: nivel
#> [1] 2.086271 7.559983
#> [1] 1.840867 7.176402
```
```python
print(post.ppf([0.03, 0.97]))   # central
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
print(hpd(post, 0.94))
#> [2.08627083 7.55998273]
#> [1.8408671  7.17640229]
```
+ Queda: central **(2.086, 7.560)** y HPD **(1.841, 7.176)**, como en la hoja.
:::

:::paso n Paso (d). Hipótesis
? escribir la afirmación en términos del parámetro.
+ Planteamos (en $H_1$ va lo que se quiere afirmar)
$$H_0:\theta\le2.5\qquad H_1:\theta>2.5$$
:::

:::paso a Paso (d). Odds a priori
? cuántas veces más probable era $H_1$ que $H_0$ **antes** de los datos.
+ Partimos de las probabilidades con la priori
$$\ap{\pi_i=\Pr(H_i)}\text{ con }\ap{f(\theta)},\qquad\text{odds a priori}=\frac{\pi_1}{\pi_0}$$
```r
pi.1 <- pgamma(2.5, shape = alpha, rate = beta, lower.tail = FALSE)   # cambia: H1 es theta > 2.5
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
c(pi.0, pi.1)
odds.priori
#> [1] 0.7349741 0.2650259
#> [1] 0.3605922
```
```python
priori = stats.gamma(alpha, scale=1/beta)
pi_1 = priori.sf(2.5); pi_0 = 1 - pi_1   # sf es 1 - cdf
odds_priori = pi_1/pi_0
print(round(pi_0, 9), round(pi_1, 9))
print(round(odds_priori, 10))
#> 0.734974085 0.265025915
#> 0.3605921907
```
:::

:::paso p Paso (d). Odds posterior
? lo mismo, **después** de los datos.
+ Partimos de las probabilidades con la posterior
$$\po{\alpha_i=\Pr(H_i\mid \y)}\text{ con }\po{f(\theta\mid \y)},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}$$
```r
alpha.1 <- pgamma(2.5, shape = alpha.n, rate = beta.n, lower.tail = FALSE)   # cambia: H1 es theta > 2.5
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
c(alpha.0, alpha.1)
odds.posterior
#> [1] 0.07481764 0.92518236
#> [1] 12.36583
```
```python
alpha_1 = post.sf(2.5); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(round(alpha_0, 9), round(alpha_1, 9))
print(round(odds_posterior, 7))
#> 0.074817645 0.925182355
#> 12.3658311
```
:::

:::paso n Paso (d). Factor de Bayes y decisión
? cuánto cambiaron los datos la creencia, y qué hipótesis se elige.
+ Partimos de la definición
$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
B <- odds.posterior/odds.priori
B
#> [1] 34.29312
```
```python
B = odds_posterior/odds_priori
print(round(B, 8))
#> 34.29311943
```
+ Queda: odds a priori **0.3606**, odds posterior **12.37**, $B=$ **34.29**, como en la hoja.
+ **Decisión:** $H_1$, porque $\alpha_1=0.925>\alpha_0=0.075$, con evidencia **muy fuerte** a su favor.
:::


### 12. Pregunta 12: prueba de inteligencia

> **Enunciado**
>
> Suponga que un niño recibe una prueba de inteligencia. Además, la nota obtenida en la prueba tiene distribución normal con media $\theta$ y varianza 100, donde $\theta$ es el verdadero IQ del niño. También se sabe que $\theta\sim\text{normal}(100,225)$.
>
> **a.** Si el niño obtiene un puntaje de 115 en la prueba, calcular la distribución posterior para $\theta$.
>
> **b.** Calcular el intervalo de máxima densidad posterior del 95 % para $\theta$.
>
> **c.** El niño que toma la prueba de inteligencia puede ser clasificado como debajo del promedio IQ (menor que 100) o arriba del promedio (mayor que 100). Formalmente se desea probar $H_0:\theta\le100$ versus $H_1:\theta>100$. Considerando el puntaje de 115 obtenido en la prueba, calcular la probabilidad posterior de cada hipótesis, el odds a priori, el odds posterior.

:::dist
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
Posterior @ N @ \theta\mid y @ \mu_1 @ \tau_1^2
```r
 # código del profesor (Ejemplo 7, capítulo 2: varianza conocida)
 # Pregunta 1: Distribucion posterior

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
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from scipy.optimize import minimize_scalar
# Ejemplo 7: normal con varianza conocida
y = np.array([3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9])
sigma2 = 25; n = len(y)
mu_0, tau2_0 = 0, 100
mu_n = (mu_0/tau2_0 + n*y.mean()/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(mu_n.round(6), round(tau2_n, 6))

# Probabilidad posterior
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n)).round(7))

# (posterior del Ejemplo 20, para que lo siguiente corra)
alpha, beta = 2, 1; alpha_n, beta_n = 6, 11
post = stats.gamma(alpha_n, scale=1/beta_n)       # scale = 1/tasa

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

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes
#> -3.721212 3.030303
#> 0.9837284
#> [0.1622986 1.1916803]
#> [0.126234 1.117443]
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
```
:::

> **💡 Pistas**
>
> - Una sola observación.
> - En una normal el HPD y el central coinciden, por simetría.
> - La priori está centrada en 100: los odds a priori son 1.

**Solución**

**Variable:** $y$: nota en la prueba, $y\in\mathbb R$; $n=1$, $y=115$. **Parámetro:** $\theta\in\mathbb R$: IQ verdadero.

:::paso f Paso (a). Dist. fundamental
? cómo se genera la nota.
+ Normal con varianza conocida $\sigma^2=100$
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi(100)}}\exp\left\{-\frac{(y-\theta)^2}{2(100)}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v Paso (a). F.V.
? lo que el dato dice de θ.
+ Una observación: reemplazamos $y=115$ y tachamos la constante
$$\ve{L(\theta\mid y)\propto\exp\left\{-\frac{(115-\theta)^2}{2(100)}\right\}}$$
:::

:::paso a Paso (a). Dist. a priori
? la normal(100, 225) sin su constante.
+ El segundo número es la **varianza**
$$\ap{f(\theta)\propto\exp\left\{-\frac{(\theta-100)^2}{2(225)}\right\}}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\theta\mid y)$ completando cuadrados.
+ Partimos de verosimilitud × priori y sumamos los exponentes
$$\po{f(\theta\mid y)}\propto\exp\left\{-\frac12\left[\ve{\frac{(115-\theta)^2}{100}}+\ap{\frac{(\theta-100)^2}{225}}\right]\right\}$$
+ Desarrollamos, tachamos $\frac{115^2}{100}$ y $\frac{100^2}{225}$ (no tienen θ) y juntamos
$$\theta^2\left(\tfrac1{100}+\tfrac1{225}\right)-2\theta\left(\tfrac{115}{100}+\tfrac{100}{225}\right)=\tfrac{13}{900}\theta^2-2(1.59444)\,\theta$$
+ Sacamos factor $\frac{13}{900}$, con $1.59444\cdot\frac{900}{13}=110.3846$
$$=\tfrac{13}{900}\left[\theta^2-2(110.3846)\,\theta\right]$$
+ Sumamos y restamos $110.3846^2$; lo restado es constante y se tacha
$$\po{f(\theta\mid y)\propto\exp\left\{-\frac{(\theta-110.3846)^2}{2(900/13)}\right\}}$$
```r
y <- 115                    # cambia: una sola nota
sigma2 <- 100               # cambia: varianza de la prueba
n <- length(y)
mu.0 <- 100                 # cambia: priori N(100, 225)
tau2.0 <- 225               # cambia
mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n
#> [1] 110.3846
#> [1] 69.23077
```
```python
import numpy as np
y = [115]                   # una sola nota
sigma2 = 100; n = len(y)
mu_0 = 100; tau2_0 = 225    # priori N(100, 225)
mu_n = (mu_0/tau2_0 + n*np.mean(y)/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(round(mu_n, 7), round(tau2_n, 7))
#> 110.3846154 69.2307692
```
+ Queda
$$\boxed{\po{\theta\mid y\sim N(110.3846,\;69.2308)}}$$
:::

:::paso p Paso (b). HPD del 95 %
? la región más densa con 95 % de probabilidad.
+ La normal es simétrica con un solo pico: el HPD es también el intervalo central
$$\mu_1\pm1.96\,\tau_1=110.3846\pm1.96\sqrt{69.2308}$$
```r
library(TeachingDemos)
hpd(qnorm, mean = mu.n, sd = sqrt(tau2.n), conf = 0.95)   # cambia: qnorm y nivel
#> [1]  94.07673 126.69250
```
```python
from scipy import stats
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
post = stats.norm(mu_n, np.sqrt(tau2_n))
print(hpd(post, 0.95))
#> [ 94.07672934 126.69250154]
```
+ Queda: **(94.08, 126.69)**, como en la hoja.
:::

:::paso n Paso (c). Hipótesis
? escribir la afirmación en términos del parámetro.
+ Planteamos (en $H_1$ va lo que se quiere afirmar)
$$H_0:\theta\le100\qquad H_1:\theta>100$$
:::

:::paso a Paso (c). Odds a priori
? cuántas veces más probable era $H_1$ que $H_0$ **antes** de los datos.
+ Partimos de las probabilidades con la priori
$$\ap{\pi_i=\Pr(H_i)}\text{ con }\ap{f(\theta)},\qquad\text{odds a priori}=\frac{\pi_1}{\pi_0}$$
+ La priori está centrada justo en 100: cada hipótesis tiene la mitad.
```r
pi.1 <- pnorm(100, mean = mu.0, sd = sqrt(tau2.0), lower.tail = FALSE)   # cambia: normal y H1 es theta > 100
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
c(pi.0, pi.1)
odds.priori
#> [1] 0.5 0.5
#> [1] 1
```
```python
priori = stats.norm(mu_0, np.sqrt(tau2_0))
pi_1 = priori.sf(100); pi_0 = 1 - pi_1   # sf es 1 - cdf
odds_priori = pi_1/pi_0
print(round(pi_0, 9), round(pi_1, 9))
print(round(odds_priori, 10))
#> 0.5 0.5
#> 1.0
```
:::

:::paso p Paso (c). Odds posterior
? lo mismo, **después** de los datos.
+ Partimos de las probabilidades con la posterior
$$\po{\alpha_i=\Pr(H_i\mid y)}\text{ con }\po{f(\theta\mid y)},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}$$
+ Son las probabilidades posteriores que pide la pregunta.
```r
alpha.1 <- pnorm(100, mean = mu.n, sd = sqrt(tau2.n), lower.tail = FALSE)   # cambia: normal y H1 es theta > 100
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
c(alpha.0, alpha.1)
odds.posterior
#> [1] 0.1060017 0.8939983
#> [1] 8.43381
```
```python
alpha_1 = post.sf(100); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(round(alpha_0, 9), round(alpha_1, 9))
print(round(odds_posterior, 7))
#> 0.106001715 0.893998285
#> 8.4338096
```
:::

:::paso n Paso (c). Factor de Bayes y decisión
? cuánto cambiaron los datos la creencia, y qué hipótesis se elige.
+ Partimos de la definición
$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
B <- odds.posterior/odds.priori
B
#> [1] 8.43381
```
```python
B = odds_posterior/odds_priori
print(round(B, 8))
#> 8.43380959
```
+ Queda: $\Pr(H_0\mid y)=$ **0.106**, $\Pr(H_1\mid y)=$ **0.894**, odds a priori **1**, odds posterior **8.434**.
+ **Decisión:** $H_1$, está sobre el promedio. El factor de Bayes no lo piden, pero sale igual al odds posterior porque el odds a priori es 1: evidencia moderada.
+ ⚠️ La hoja responde «1.0, 8.433779 y 8.433779»: son el odds a priori, el odds posterior y el factor de Bayes; **no** da las dos probabilidades que pide. La diferencia con 8.43381 es redondeo.
:::


### 13. Pregunta 13: tiempo de espera en caja

> **Enunciado**
>
> El tiempo de espera (en minutos) para ser atendido en las cajas al pagar cierta mercancía tiene distribución exponencial con parámetro $\lambda$ y que su distribución a priori es gamma(1, 1). En una muestra de 10 registros se encontró una media y desviación estándar de 5.25 y 44.95 respectivamente.
>
> **a.** Hallar la distribución posterior.
>
> **b.** Estimar $\lambda$ bajo la función pérdida cuadrática, valor absoluto y 0-1.
>
> **c.** Obtener un intervalo de credibilidad central y de máxima densidad posterior del 92 % para $\lambda$.
>
> **d.** Si el gerente de la tienda afirma que el tiempo medio de espera es menor a 7 minutos. Presentar las hipótesis, calcular el odds a priori, el odds posterior y el factor de Bayes.

:::dist
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Intervalo central @ \Pr(\theta<q_1\mid y)=\Pr(\theta>q_2\mid y)=\alpha/2
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ E @ y\mid\lambda @ \lambda
A priori @ G @ \lambda @ \alpha @ \beta
Posterior+E @ G @ \lambda\mid\underline{y} @ \alpha_n @ \beta_n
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

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes
#> 4 6 11
#> 0.5454545
#> 0.5154692
#> 0.4545455
#> [0.1622986 1.1916803]
#> [0.126234 1.117443]
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
```
:::

> **💡 Pistas**
>
> - La desviación estándar no se usa (y además es imposible: compruébalo).
> - El tiempo medio de una exponencial es 1/λ.
> - «Media menor que 7» es «λ mayor que 1/7».

**Solución**

⚠️ **Revisa el enunciado:** una desviación estándar de 44.95 es imposible. Con 10 tiempos positivos de media 5.25, lo más disperso es que uno valga 52.5 y los demás casi 0, y ahí la desviación es $5.25\sqrt{10}=16.6$. Quizá 44.95 sea la varianza. **No cambia nada:** en la F.V. de la exponencial solo entra la suma.

**Variable:** $y$: tiempo de espera en minutos, $y>0$; $\y=(y_1,\dots,y_{10})$, $n=10$, $\sum y_i=10(5.25)=52.5$. **Parámetro:** $\lambda>0$.

:::paso f Paso (a). Dist. fundamental
? cómo se genera **un** tiempo.
+ Exponencial con tasa λ
$$\fu{f(y\mid\lambda)=\lambda e^{-\lambda y}},\qquad y>0$$
:::

:::paso v Paso (a). F.V.
? la información de toda la muestra.
+ Partimos del producto y juntamos las bases iguales
$$\ve{L(\lambda\mid\y)}=\prod_{i=1}^{10}\fu{\lambda e^{-\lambda y_i}}=\lambda^{10}e^{-\lambda\sum y_i}$$
+ Reemplazamos $\sum y_i=52.5$. Queda
$$\ve{L(\lambda\mid\y)=\lambda^{10}e^{-52.5\,\lambda}}$$
:::

:::paso a Paso (a). Dist. a priori
? la gamma(1, 1).
+ Partimos de su función completa; $\lambda^{0}=1$ y $\Gamma(1)=1$
$$\ap{f(\lambda)=\frac{1^1}{\Gamma(1)}\lambda^{1-1}e^{-1\cdot\lambda}=e^{-\lambda}}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\lambda\mid\y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\lambda\mid\y)}\propto\ve{\lambda^{10}e^{-52.5\,\lambda}}\;\ap{e^{-\lambda}}$$
+ Sumamos exponentes: $52.5+1=53.5$, y escribimos $10=11-1$
$$\po{f(\lambda\mid\y)\propto\lambda^{11-1}e^{-53.5\,\lambda}}$$
+ Es el núcleo de una Gamma
```r
n <- 10                     # cambia: 10 registros
suma <- n*5.25              # cambia: suma de los datos
alpha <- 1                  # cambia: priori G(1, 1)
beta <- 1
alpha.n <- alpha + n        # cambia: en la exponencial, a alpha se le suma n
beta.n <- beta + suma       # cambia: y a beta, la suma de los datos
alpha.n
beta.n
#> [1] 11
#> [1] 53.5
```
```python
n = 10; suma = n*5.25
alpha = 1; beta = 1         # priori G(1, 1)
alpha_n = alpha + n
beta_n = beta + suma
print(alpha_n, round(beta_n, 7))
#> 11 53.5
```
+ Queda
$$\boxed{\po{\lambda\mid\y\sim G(11,\;53.5)}}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? $\hat\lambda$ con pérdida cuadrática, valor absoluto y 0-1.
+ Cuadrática: la **media** posterior
$$E[\lambda\mid\y]=\frac{\alpha_n}{\beta_n}=\frac{11}{53.5}=0.2056$$
+ Valor absoluto: la **mediana** posterior, el valor que deja 0.5 a cada lado. No tiene fórmula cerrada: se pide el cuantil
+ 0-1: la **moda** posterior
$$\text{Moda}=\frac{\alpha_n-1}{\beta_n}=\frac{10}{53.5}=0.1869$$
```r
lambda.est.1 <- alpha.n/beta.n
lambda.est.1
lambda.est.2 <- qgamma(0.5, shape = alpha.n, rate = beta.n)
lambda.est.2
lambda.est.3 <- (alpha.n - 1)/beta.n
lambda.est.3
#> [1] 0.2056075
#> [1] 0.1994116
#> [1] 0.1869159
```
```python
import numpy as np
from scipy import stats
post = stats.gamma(alpha_n, scale=1/beta_n)
print(post.mean().round(7))              # media
print(post.median().round(7))            # mediana
print(round((alpha_n - 1)/beta_n, 7))   # moda
#> 0.2056075
#> 0.1994116
#> 0.1869159
```
+ Queda: **0.2056**, **0.1994** y **0.1869**, como en la hoja.
:::

:::paso p Paso (c). Intervalos del 92 %
? el intervalo central y el de máxima densidad posterior (HPD).
+ **Central:** deja la misma probabilidad en cada cola
$$\Pr(\lambda<q_1\mid \y)=\Pr(\lambda>q_2\mid \y)=\frac{0.08}{2}$$
+ **HPD:** contiene los valores de mayor densidad, así que es el más corto. Se calcula con `hpd`, como en el código del profesor
```r
q1 <- qgamma(0.04, shape = alpha.n, rate = beta.n)   # cambia: cola de 0.04
q2 <- qgamma(0.96, shape = alpha.n, rate = beta.n)   # cambia: cola de 0.04
c(q1, q2)
library(TeachingDemos)
hpd(qgamma, shape = alpha.n, rate = beta.n, conf = 0.92)   # cambia: nivel
#> [1] 0.1109374 0.3258622
#> [1] 0.1010202 0.3115055
```
```python
print(post.ppf([0.04, 0.96]))   # central
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
print(hpd(post, 0.92))
#> [0.11093738 0.32586222]
#> [0.10102021 0.31150555]
```
+ Queda: central **(0.1109, 0.3259)** y HPD **(0.1010, 0.3115)**, como en la hoja.
:::

:::paso n Paso (d). Hipótesis
? escribir la afirmación en términos del parámetro.
+ La afirmación habla del tiempo **medio**, que en la exponencial es $E[y\mid\lambda]=1/\lambda$. Al invertir se da vuelta la desigualdad
$$\frac1\lambda<7\iff\lambda>\frac17$$
+ Planteamos (en $H_1$ va lo que se quiere afirmar)
$$H_0:\lambda\le\tfrac17\qquad H_1:\lambda>\tfrac17$$
:::

:::paso a Paso (d). Odds a priori
? cuántas veces más probable era $H_1$ que $H_0$ **antes** de los datos.
+ Partimos de las probabilidades con la priori
$$\ap{\pi_i=\Pr(H_i)}\text{ con }\ap{f(\lambda)},\qquad\text{odds a priori}=\frac{\pi_1}{\pi_0}$$
```r
pi.1 <- pgamma(1/7, shape = alpha, rate = beta, lower.tail = FALSE)   # cambia: H1 es lambda > 1/7
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
c(pi.0, pi.1)
odds.priori
#> [1] 0.1331221 0.8668779
#> [1] 6.511901
```
```python
priori = stats.gamma(alpha, scale=1/beta)
pi_1 = priori.sf(1/7); pi_0 = 1 - pi_1   # sf es 1 - cdf
odds_priori = pi_1/pi_0
print(round(pi_0, 9), round(pi_1, 9))
print(round(odds_priori, 10))
#> 0.1331221 0.8668779
#> 6.5119007146
```
:::

:::paso p Paso (d). Odds posterior
? lo mismo, **después** de los datos.
+ Partimos de las probabilidades con la posterior
$$\po{\alpha_i=\Pr(H_i\mid \y)}\text{ con }\po{f(\lambda\mid \y)},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}$$
```r
alpha.1 <- pgamma(1/7, shape = alpha.n, rate = beta.n, lower.tail = FALSE)   # cambia: H1 es lambda > 1/7
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
c(alpha.0, alpha.1)
odds.posterior
#> [1] 0.1503125 0.8496875
#> [1] 5.652806
```
```python
alpha_1 = post.sf(1/7); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(round(alpha_0, 9), round(alpha_1, 9))
print(round(odds_posterior, 7))
#> 0.15031252 0.84968748
#> 5.6528058
```
:::

:::paso n Paso (d). Factor de Bayes y decisión
? cuánto cambiaron los datos la creencia, y qué hipótesis se elige.
+ Partimos de la definición
$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
B <- odds.posterior/odds.priori
B
#> [1] 0.8680731
```
```python
B = odds_posterior/odds_priori
print(round(B, 8))
#> 0.86807309
```
+ Queda: odds a priori **6.512**, odds posterior **5.653**, $B=$ **0.8681**, como en la hoja.
+ **Decisión:** $H_1$, porque $\alpha_1=0.850>\alpha_0=0.150$: se acepta lo que afirma el gerente. Como $B$ es algo menor que 1, los datos debilitaron un poco esa creencia (evidencia débil a favor de $H_0$).
:::


### 14. Pregunta 14: bolsas de arroz

> **Enunciado**
>
> Una máquina empacadora de arroz llena bolsas de un kilogramo. En teoría, la distribución de los pesos de las bolsas de arroz debería ser normal, con una media de 1000 gr y una desviación estándar de 10 gr. Para controlar estos valores, se seleccionan periódicamente muestras aleatorias de bolsas para verificar su peso. En una muestra de diez bolsas se obtuvieron los siguientes pesos: 1017, 1019, 998, 1013, 1014, 982, 1030, 1001, 1003 y 991.
>
> **a.** Hallar la distribución posterior considerando una distribución a priori para la media normal(1000, 100).
>
> **b.** Obtener un intervalo de máxima densidad posterior del 90 %.

:::dist
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
A priori @ N @ \theta @ \mu_0 @ \tau_0^2
Posterior @ N @ \theta\mid\underline{y} @ \mu_1 @ \tau_1^2
```r
 # código del profesor (Ejemplo 7, capítulo 2: varianza conocida)
 # Pregunta 1: Distribucion posterior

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
# Ejemplo 7: normal con varianza conocida
y = np.array([3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9])
sigma2 = 25; n = len(y)
mu_0, tau2_0 = 0, 100
mu_n = (mu_0/tau2_0 + n*y.mean()/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(mu_n.round(6), round(tau2_n, 6))

# Probabilidad posterior
print(stats.norm.cdf(0, mu_n, np.sqrt(tau2_n)).round(7))

# (posterior del Ejemplo 20, para que lo siguiente corra)
alpha, beta = 2, 1; alpha_n, beta_n = 6, 11
post = stats.gamma(alpha_n, scale=1/beta_n)       # scale = 1/tasa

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
#> -3.721212 3.030303
#> 0.9837284
#> [0.1622986 1.1916803]
#> [0.126234 1.117443]
```
:::

> **💡 Pistas**
>
> - La varianza fundamental es conocida: 100.
> - En la normal(1000, 100) el segundo número es la varianza.
> - Las precisiones se suman.

**Solución**

**Variable:** $y$: peso de una bolsa en gramos, $y\in\mathbb R$ (se modela con una normal); $\y=(y_1,\dots,y_{10})$, $n=10$, $\sum y_i=10068$, $\bar y=1006.8$. **Parámetro:** $\theta\in\mathbb R$: peso medio del proceso. La varianza es conocida: $\sigma^2=10^2=100$.

:::paso f Paso (a). Dist. fundamental
? cómo se genera **un** peso.
+ Normal con varianza conocida
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{2\pi(100)}}\exp\left\{-\frac{(y-\theta)^2}{2(100)}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v Paso (a). F.V.
? la información de toda la muestra.
+ Partimos del producto; las constantes se tachan y los exponentes se suman
$$\ve{L(\theta\mid\y)}\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{2(100)}\right\}$$
+ Sumamos y restamos $\bar y$ dentro del cuadrado; el término cruzado es 0 porque $\sum(y_i-\bar y)=0$
$$\sum(y_i-\theta)^2=\sum(y_i-\bar y)^2+n(\bar y-\theta)^2$$
+ El primer sumando no tiene θ: se tacha. Queda
$$\ve{L(\theta\mid\y)\propto\exp\left\{-\frac{10(\theta-1006.8)^2}{2(100)}\right\}}$$
:::

:::paso a Paso (a). Dist. a priori
? la normal(1000, 100) sin su constante.
+ El segundo número es la **varianza**
$$\ap{f(\theta)\propto\exp\left\{-\frac{(\theta-1000)^2}{2(100)}\right\}}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\theta\mid\y)$ completando cuadrados.
+ Partimos de verosimilitud × priori y sumamos los exponentes
$$\po{f(\theta\mid\y)}\propto\exp\left\{-\frac12\left[\ve{\frac{10(\theta-1006.8)^2}{100}}+\ap{\frac{(\theta-1000)^2}{100}}\right]\right\}$$
+ Desarrollamos, tachamos lo que no tiene θ y juntamos
$$\theta^2\left(\tfrac{10}{100}+\tfrac1{100}\right)-2\theta\left(\tfrac{10(1006.8)}{100}+\tfrac{1000}{100}\right)=0.11\,\theta^2-2(110.68)\,\theta$$
+ Sacamos factor 0.11, con $110.68/0.11=1006.1818$
$$=0.11\left[\theta^2-2(1006.1818)\,\theta\right]$$
+ Sumamos y restamos $1006.1818^2$ (constante, se tacha); $1/0.11=100/11=9.0909$
$$\po{f(\theta\mid\y)\propto\exp\left\{-\frac{(\theta-1006.1818)^2}{2(9.0909)}\right\}}$$
```r
y <- c(1017, 1019, 998, 1013, 1014, 982, 1030, 1001, 1003, 991)   # cambia: datos
sigma2 <- 100               # cambia: varianza conocida, 10^2
n <- length(y)
mu.0 <- 1000                # cambia: media a priori
tau2.0 <- 100
mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n
#> [1] 1006.182
#> [1] 9.090909
```
```python
import numpy as np
y = [1017, 1019, 998, 1013, 1014, 982, 1030, 1001, 1003, 991]
sigma2 = 100; n = len(y)    # varianza conocida
mu_0 = 1000; tau2_0 = 100
mu_n = (mu_0/tau2_0 + n*np.mean(y)/sigma2)/(1/tau2_0 + n/sigma2)
tau2_n = 1/(1/tau2_0 + n/sigma2)
print(round(mu_n, 7), round(tau2_n, 7))
#> 1006.1818182 9.0909091
```
+ Queda
$$\boxed{\po{\theta\mid\y\sim N(1006.18,\;9.09)}}$$
:::

:::paso p Paso (b). HPD del 90 %
? la región más densa con 90 % de probabilidad.
+ La normal es simétrica con un solo pico: coincide con el central
$$1006.1818\pm1.645\sqrt{9.0909}$$
```r
library(TeachingDemos)
hpd(qnorm, mean = mu.n, sd = sqrt(tau2.n), conf = 0.90)   # cambia: qnorm y nivel
#> [1] 1001.222 1011.141
```
```python
from scipy import stats
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
print(hpd(stats.norm(mu_n, np.sqrt(tau2_n)), 0.90))
#> [1001.22239802 1011.14123859]
```
+ Queda: **(1001.22, 1011.14)**, como en la hoja. El 1000 de diseño queda fuera: la máquina estaría llenando de más.
:::


### 15. Pregunta 15: tiempo de respuesta de un microservicio

> **Enunciado**
>
> En un sistema informático distribuido se desea analizar el tiempo de respuesta (en segundos) de un microservicio crítico que procesa solicitudes de usuarios. Debido a la arquitectura del sistema y a la presencia de múltiples fuentes de latencia, el tiempo de respuesta presenta una variabilidad que depende de un parámetro desconocido $\theta>0$, asociado a la estabilidad y eficiencia del servicio. Estudios de rendimiento indican que el comportamiento probabilístico del tiempo de respuesta puede modelarse mediante la siguiente función de densidad:
>
> $$f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\exp\left\{-\frac{y^2}{2\theta}\right\},\qquad y>0,\;\theta>0$$
>
> Para evaluar el desempeño actual del microservicio, el ingeniero de sistemas registra 5 tiempos de respuesta independientes correspondientes a una muestra de solicitudes procesadas en distintos momentos bajo condiciones normales de operación, obteniendo: 1.31, 2.16, 1.83, 3.21 y 2.91. De experiencias pasadas se sabe que la distribución de $\theta$ es sesgada hacia la derecha cuya media es 4 y su punto más alto se obtiene cuando $\theta=2$. Suponga que se decide utilizar una distribución gamma inversa $(\alpha,\beta)$ para $\theta$. Sugerencia: Usar la función `qinvgamma(p = , alpha = , beta = )` dentro de la librería `extraDistr`.
>
> **a.** Hallar la distribución posterior.
>
> **b.** Obtener el estimador de $\theta$ para la función pérdida cuadrática, valor absoluto y 0-1.
>
> **c.** Presentar el intervalo de credibilidad central y de máxima densidad posterior del 90 % para $\theta$.
>
> **d.** Se desea probar $H_0:\theta\le2$ versus $H_1:2<\theta\le4$. Calcular el odds posterior y el factor de Bayes. ¿Cuál es su decisión?

:::dist
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Intervalo central @ \Pr(\theta<q_1\mid y)=\Pr(\theta>q_2\mid y)=\alpha/2
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
= Fundamental (la del enunciado) @ \begin{gathered}\fu{f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\,e^{-y^2/(2\theta)}}\\ y>0\end{gathered}
A priori+E @ GI @ \theta @ \alpha @ \beta
Posterior+E @ GI @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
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

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes
#> 4 6 11
#> 0.5454545
#> 0.5154692
#> 0.4545455
#> [0.1622986 1.1916803]
#> [0.126234 1.117443]
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
```
:::

> **💡 Pistas**
>
> - «Punto más alto» es la moda.
> - Cada densidad aporta θ^(−1/2).
> - En d las hipótesis no cubren todo: los odds siguen siendo el cociente α₁/α₀.

**Solución**

**Variable:** $y$: tiempo de respuesta en segundos, $y>0$; $\y=(1.31,2.16,1.83,3.21,2.91)$, $n=5$, $\sum y_i^2=28.5028$. **Parámetro:** $\theta>0$.

:::paso f Paso (a). Dist. fundamental
? separar lo que tiene θ.
+ Partimos de la del enunciado
$$\fu{f(y\mid\theta)=\sqrt{\frac2\pi}\;\theta^{-1/2}\exp\left\{-\frac{y^2}{2\theta}\right\}},\qquad y>0$$
:::

:::paso v Paso (a). F.V.
? la información de toda la muestra.
+ Partimos del producto; $(2/\pi)^{5/2}$ no depende de θ y se tacha
$$\ve{L(\theta\mid\y)}\propto\prod_{i=1}^5\fu{\theta^{-1/2}e^{-y_i^2/(2\theta)}}$$
+ Juntamos las bases iguales y reemplazamos $\sum y_i^2$. Queda
$$\ve{L(\theta\mid\y)\propto\theta^{-5/2}\exp\left\{-\frac{28.5028}{2\theta}\right\}}$$
:::

:::paso a Paso (a). Dist. a priori
? $\alpha$ y $\beta$ a partir de la media y la moda.
+ «Punto más alto» es la moda. Media y moda de la Gamma inversa (tabla de Gelman)
$$\frac{\beta}{\alpha-1}=4,\qquad\frac{\beta}{\alpha+1}=2$$
+ Despejamos $\beta$ en ambas e igualamos
$$4(\alpha-1)=2(\alpha+1)$$
+ Abrimos y juntamos
$$4\alpha-4=2\alpha+2\;\Rightarrow\;2\alpha=6\;\Rightarrow\;\alpha=3$$
+ Reemplazamos: $\beta=4(3-1)=8$
$$\ap{\theta\sim\mathcal{GI}(3,\;8)}$$
+ Su núcleo
$$\ap{f(\theta)\propto\theta^{-(3+1)}e^{-8/\theta}}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\theta\mid\y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{-5/2}e^{-28.5028/(2\theta)}}\;\ap{\theta^{-(3+1)}e^{-8/\theta}}$$
+ Sumamos los exponentes de θ: $\frac52+3+1=5.5+1$
$$\po{f(\theta\mid\y)\propto\theta^{-(5.5+1)}\exp\left\{-\frac{8+14.2514}{\theta}\right\}}$$
+ Es el núcleo de una Gamma inversa
```r
y <- c(1.31, 2.16, 1.83, 3.21, 2.91)   # cambia: datos
n <- length(y)
alpha <- 3                             # cambia: priori GI(3, 8)
beta <- 8                              # cambia
alpha.n <- alpha + n/2                 # cambia: cada dato aporta 1/2
beta.n <- beta + sum(y^2)/2            # cambia: suma de cuadrados entre 2
alpha.n
beta.n
#> [1] 5.5
#> [1] 22.2514
```
```python
import numpy as np
y = np.array([1.31, 2.16, 1.83, 3.21, 2.91])
n = len(y)
alpha = 3; beta = 8         # priori GI(3, 8)
alpha_n = alpha + n/2   # cada dato aporta 1/2
beta_n = beta + (y**2).sum()/2
print(alpha_n, round(beta_n, 7))
#> 5.5 22.2514
```
+ Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{GI}(5.5,\;22.2514)}}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? $\hat\theta$ con pérdida cuadrática, valor absoluto y 0-1.
+ Cuadrática: la **media** posterior
$$E[\theta\mid\y]=\frac{\beta_n}{\alpha_n-1}=\frac{22.2514}{4.5}=4.9448$$
+ Valor absoluto: la **mediana** posterior, el valor que deja 0.5 a cada lado. No tiene fórmula cerrada: se pide el cuantil
+ 0-1: la **moda** posterior
$$\text{Moda}=\frac{\beta_n}{\alpha_n+1}=\frac{22.2514}{6.5}=3.4233$$
```r
library(extraDistr)
theta.est.1 <- beta.n/(alpha.n - 1)                            # cambia: media de la GI
theta.est.1
theta.est.2 <- qinvgamma(0.5, alpha = alpha.n, beta = beta.n)   # cambia: qinvgamma
theta.est.2
theta.est.3 <- beta.n/(alpha.n + 1)                            # cambia: moda de la GI
theta.est.3
#> [1] 4.944756
#> [1] 4.30353
#> [1] 3.423292
```
```python
import numpy as np
from scipy import stats
post = stats.invgamma(alpha_n, scale=beta_n)
print(post.mean().round(7))              # media
print(post.median().round(7))            # mediana
print(round(beta_n/(alpha_n + 1), 7))   # moda
#> 4.9447556
#> 4.3035304
#> 3.4232923
```
+ Queda: **4.9448**, **4.3035** y **3.4233**, como en la hoja (que corta la primera en 4.9447).
:::

:::paso p Paso (c). Intervalos del 90 %
? el intervalo central y el de máxima densidad posterior (HPD).
+ **Central:** deja la misma probabilidad en cada cola
$$\Pr(\theta<q_1\mid \y)=\Pr(\theta>q_2\mid \y)=\frac{0.10}{2}$$
+ **HPD:** contiene los valores de mayor densidad, así que es el más corto. Se calcula con `hpd`, como en el código del profesor
```r
q1 <- qinvgamma(0.05, alpha = alpha.n, beta = beta.n)   # cambia: qinvgamma, cola de 0.05
q2 <- qinvgamma(0.95, alpha = alpha.n, beta = beta.n)   # cambia: qinvgamma, cola de 0.05
c(q1, q2)
library(TeachingDemos)
hpd(qinvgamma, alpha = alpha.n, beta = beta.n, conf = 0.90)   # cambia: qinvgamma y nivel
#> [1] 2.261880 9.727785
#> [1] 1.743203 8.170592
```
```python
print(post.ppf([0.05, 0.95]))   # central
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
print(hpd(post, 0.9))
#> [2.26187999 9.72778543]
#> [1.74320304 8.17059175]
```
+ Queda: central **(2.262, 9.728)** y HPD **(1.743, 8.171)**, como en la hoja.
:::

:::paso n Paso (d). Hipótesis
? escribir la afirmación en términos del parámetro.
+ Las hipótesis ya vienen dadas. Fíjate en que falta el tramo $\theta>4$: por eso $\pi_0+\pi_1<1$ y no se puede usar $1-\pi_1$.
+ Planteamos (en $H_1$ va lo que se quiere afirmar)
$$H_0:\theta\le2\qquad H_1:2<\theta\le4$$
:::

:::paso a Paso (d). Odds a priori
? cuántas veces más probable era $H_1$ que $H_0$ **antes** de los datos.
+ Partimos de las probabilidades con la priori
$$\ap{\pi_i=\Pr(H_i)}\text{ con }\ap{f(\theta)},\qquad\text{odds a priori}=\frac{\pi_1}{\pi_0}$$
```r
pi.0 <- pinvgamma(2, alpha = alpha, beta = beta)          # cambia: H0 es theta <= 2
pi.1 <- pinvgamma(4, alpha = alpha, beta = beta) - pi.0   # cambia: H1 es un tramo, no 1 - pi.0
odds.priori <- pi.1/pi.0
c(pi.0, pi.1)
odds.priori
#> [1] 0.2381033 0.4385731
#> [1] 1.841945
```
```python
priori = stats.invgamma(alpha, scale=beta)
pi_0 = priori.cdf(2)            # H0
pi_1 = priori.cdf(4) - pi_0   # H1 es un tramo
odds_priori = pi_1/pi_0
print(round(pi_0, 9), round(pi_1, 9))
print(round(odds_priori, 10))
#> 0.238103306 0.438573111
#> 1.8419446534
```
:::

:::paso p Paso (d). Odds posterior
? lo mismo, **después** de los datos.
+ Partimos de las probabilidades con la posterior
$$\po{\alpha_i=\Pr(H_i\mid \y)}\text{ con }\po{f(\theta\mid \y)},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}$$
```r
alpha.0 <- pinvgamma(2, alpha = alpha.n, beta = beta.n)             # cambia: H0 es theta <= 2
alpha.1 <- pinvgamma(4, alpha = alpha.n, beta = beta.n) - alpha.0   # cambia: H1 es un tramo
odds.posterior <- alpha.1/alpha.0
c(alpha.0, alpha.1)
odds.posterior
#> [1] 0.02249637 0.41029708
#> [1] 18.23837
```
```python
alpha_0 = post.cdf(2)            # H0
alpha_1 = post.cdf(4) - alpha_0   # H1 es un tramo
odds_posterior = alpha_1/alpha_0
print(round(alpha_0, 9), round(alpha_1, 9))
print(round(odds_posterior, 7))
#> 0.022496368 0.410297077
#> 18.2383697
```
:::

:::paso n Paso (d). Factor de Bayes y decisión
? cuánto cambiaron los datos la creencia, y qué hipótesis se elige.
+ Partimos de la definición
$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
B <- odds.posterior/odds.priori
B
#> [1] 9.901693
```
```python
B = odds_posterior/odds_priori
print(round(B, 8))
#> 9.90169257
```
+ Queda: odds posterior **18.24** y $B=$ **9.90**.
+ **Decisión:** entre las dos se elige $H_1$, con evidencia moderada (casi fuerte).
+ ⚠️ Las dos hipótesis no cubren todo: lo que falta, $\theta>4$, tiene probabilidad $1-0.0225-0.4103=0.567$, más que ambas juntas. Elegir $H_1$ solo dice que es mejor que $H_0$, no que sea lo más probable.
:::


### 16. Pregunta 16: rugosidad de piezas pulidas

> **Enunciado**
>
> En una planta de manufactura se desea evaluar la calidad superficial de piezas metálicas producidas en un proceso de pulido automatizado. La variable de interés representa una medida positiva del índice de rugosidad superficial (en micrómetros), la cual depende del parámetro desconocido $\theta>0$ asociado a las condiciones del proceso (presión de pulido, velocidad y tipo de abrasivo). Se sabe que la distribución de esta medida de calidad puede modelarse mediante la siguiente función de densidad:
>
> $$f(y\mid\theta)=\frac{y}{\theta}\exp\left\{-\frac{y^2}{2\theta}\right\},\qquad y>0,\;\theta>0$$
>
> Para monitorear el desempeño del proceso, el ingeniero de calidad toma cinco observaciones independientes del índice de rugosidad en piezas seleccionadas aleatoriamente de la línea de producción, obteniendo: 1.31, 2.16, 1.82, 3.21 y 2.81. De experiencias pasadas se sabe que la distribución de $\theta$ es sesgada hacia la derecha cuya media es cuatro y su punto más alto se obtiene cuando $\theta=2$. Suponga que se decide utilizar una distribución gamma inversa $(\alpha,\beta)$ para $\theta$.
>
> **a.** Hallar la distribución posterior.
>
> **b.** Hallar el estimador de $\theta$ para la función pérdida cuadrática, valor absoluto y 0-1.
>
> **c.** El proceso de producción se encuentra bajo control siempre que $\theta$ no supere el valor estándar definido en 3. Calcular el odds posterior. ¿Se puede afirmar que el proceso de producción se encuentra bajo control?

:::dist
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
= Fundamental (la del enunciado) @ \begin{gathered}\fu{f(y\mid\theta)=\frac y\theta\,e^{-y^2/(2\theta)}}\\ y>0\end{gathered}
A priori+E @ GI @ \theta @ \alpha @ \beta
Posterior+E @ GI @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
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

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes
#> 4 6 11
#> 0.5454545
#> 0.5154692
#> 0.4545455
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
```
:::

> **💡 Pistas**
>
> - Misma priori que la pregunta 15.
> - Ahora cada densidad aporta θ^(−1), no θ^(−1/2).
> - Di con claridad qué hipótesis va en el numerador del odds.

**Solución**

**Variable:** $y$: índice de rugosidad (micrómetros), $y>0$; $\y=(1.31,2.16,1.82,3.21,2.81)$, $n=5$, $\sum y_i^2=27.8943$. **Parámetro:** $\theta>0$.

:::paso f Paso (a). Dist. fundamental
? separar lo que tiene θ.
+ Partimos de la del enunciado
$$\fu{f(y\mid\theta)=y\;\theta^{-1}\exp\left\{-\frac{y^2}{2\theta}\right\}},\qquad y>0$$
:::

:::paso v Paso (a). F.V.
? la información de toda la muestra.
+ Partimos del producto; $\prod y_i$ no depende de θ y se tacha
$$\ve{L(\theta\mid\y)}\propto\prod_{i=1}^5\fu{\theta^{-1}e^{-y_i^2/(2\theta)}}$$
+ Juntamos las bases iguales y reemplazamos $\sum y_i^2$. Queda
$$\ve{L(\theta\mid\y)\propto\theta^{-5}\exp\left\{-\frac{27.8943}{2\theta}\right\}}$$
:::

:::paso a Paso (a). Dist. a priori
? $\alpha$ y $\beta$ a partir de la media y la moda.
+ «Punto más alto» es la moda. Media y moda de la Gamma inversa (tabla de Gelman)
$$\frac{\beta}{\alpha-1}=4,\qquad\frac{\beta}{\alpha+1}=2$$
+ Despejamos $\beta$ en ambas e igualamos
$$4(\alpha-1)=2(\alpha+1)$$
+ Abrimos y juntamos
$$4\alpha-4=2\alpha+2\;\Rightarrow\;2\alpha=6\;\Rightarrow\;\alpha=3$$
+ Reemplazamos: $\beta=4(3-1)=8$
$$\ap{\theta\sim\mathcal{GI}(3,\;8)}$$
+ Su núcleo
$$\ap{f(\theta)\propto\theta^{-(3+1)}e^{-8/\theta}}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\theta\mid\y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{-5}e^{-27.8943/(2\theta)}}\;\ap{\theta^{-(3+1)}e^{-8/\theta}}$$
+ Sumamos los exponentes de θ: $5+3+1=8+1$
$$\po{f(\theta\mid\y)\propto\theta^{-(8+1)}\exp\left\{-\frac{8+13.94715}{\theta}\right\}}$$
+ Es el núcleo de una Gamma inversa
```r
y <- c(1.31, 2.16, 1.82, 3.21, 2.81)   # cambia: datos
n <- length(y)
alpha <- 3                             # cambia: priori GI(3, 8)
beta <- 8                              # cambia
alpha.n <- alpha + n                   # cambia: cada dato aporta 1
beta.n <- beta + sum(y^2)/2            # cambia: suma de cuadrados entre 2
alpha.n
beta.n
#> [1] 8
#> [1] 21.94715
```
```python
import numpy as np
y = np.array([1.31, 2.16, 1.82, 3.21, 2.81])
n = len(y)
alpha = 3; beta = 8         # priori GI(3, 8)
alpha_n = alpha + n   # cada dato aporta 1
beta_n = beta + (y**2).sum()/2
print(alpha_n, round(beta_n, 7))
#> 8 21.94715
```
+ Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{GI}(8,\;21.9472)}}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? $\hat\theta$ con pérdida cuadrática, valor absoluto y 0-1.
+ Cuadrática: la **media** posterior
$$E[\theta\mid\y]=\frac{\beta_n}{\alpha_n-1}=\frac{21.9472}{7}=3.1353$$
+ Valor absoluto: la **mediana** posterior, el valor que deja 0.5 a cada lado. No tiene fórmula cerrada: se pide el cuantil
+ 0-1: la **moda** posterior
$$\text{Moda}=\frac{\beta_n}{\alpha_n+1}=\frac{21.9472}{9}=2.4386$$
```r
library(extraDistr)
theta.est.1 <- beta.n/(alpha.n - 1)                            # cambia: media de la GI
theta.est.1
theta.est.2 <- qinvgamma(0.5, alpha = alpha.n, beta = beta.n)   # cambia: qinvgamma
theta.est.2
theta.est.3 <- beta.n/(alpha.n + 1)                            # cambia: moda de la GI
theta.est.3
#> [1] 3.135307
#> [1] 2.861708
#> [1] 2.438572
```
```python
import numpy as np
from scipy import stats
post = stats.invgamma(alpha_n, scale=beta_n)
print(post.mean().round(7))              # media
print(post.median().round(7))            # mediana
print(round(beta_n/(alpha_n + 1), 7))   # moda
#> 3.1353071
#> 2.8617077
#> 2.4385722
```
+ Queda: **3.1353**, **2.8617** y **2.4386**.
:::

:::paso n Paso (c). Hipótesis
? escribir la afirmación en términos del parámetro.
+ «Bajo control» es que θ **no supere** 3, y es lo que se quiere afirmar: va en $H_1$.
+ Planteamos (en $H_1$ va lo que se quiere afirmar)
$$H_0:\theta>3\qquad H_1:\theta\le3$$
:::

:::paso a Paso (c). Odds a priori
? cuántas veces más probable era $H_1$ que $H_0$ **antes** de los datos.
+ Partimos de las probabilidades con la priori
$$\ap{\pi_i=\Pr(H_i)}\text{ con }\ap{f(\theta)},\qquad\text{odds a priori}=\frac{\pi_1}{\pi_0}$$
+ No lo piden, pero hace falta para interpretar con $B$.
```r
pi.1 <- pinvgamma(3, alpha = alpha, beta = beta)   # cambia: GI y H1 es theta <= 3
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
c(pi.0, pi.1)
odds.priori
#> [1] 0.4981751 0.5018249
#> [1] 1.007326
```
```python
priori = stats.invgamma(alpha, scale=beta)
pi_1 = priori.cdf(3); pi_0 = 1 - pi_1   # H1 es theta <= 3
odds_priori = pi_1/pi_0
print(round(pi_0, 9), round(pi_1, 9))
print(round(odds_priori, 10))
#> 0.498175075 0.501824925
#> 1.0073264424
```
:::

:::paso p Paso (c). Odds posterior
? lo mismo, **después** de los datos.
+ Partimos de las probabilidades con la posterior
$$\po{\alpha_i=\Pr(H_i\mid \y)}\text{ con }\po{f(\theta\mid \y)},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}$$
```r
alpha.1 <- pinvgamma(3, alpha = alpha.n, beta = beta.n)   # cambia: GI y H1 es theta <= 3
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
c(alpha.0, alpha.1)
odds.posterior
#> [1] 0.4482199 0.5517801
#> [1] 1.231048
```
```python
alpha_1 = post.cdf(3); alpha_0 = 1 - alpha_1   # H1 es theta <= 3
odds_posterior = alpha_1/alpha_0
print(round(alpha_0, 9), round(alpha_1, 9))
print(round(odds_posterior, 7))
#> 0.448219859 0.551780141
#> 1.231048
```
:::

:::paso n Paso (c). Factor de Bayes y decisión
? cuánto cambiaron los datos la creencia, y qué hipótesis se elige.
+ Partimos de la definición
$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
B <- odds.posterior/odds.priori
B
#> [1] 1.222094
```
```python
B = odds_posterior/odds_priori
print(round(B, 8))
#> 1.22209435
```
+ Queda: odds posterior **1.231** a favor de estar bajo control, y $B=$ **1.222**.
+ **Decisión:** $H_1$, porque $\alpha_1=0.552>\alpha_0=0.448$. Se puede afirmar que está bajo control como lo **más probable**, pero por muy poco: la evidencia es débil.
+ Si se escriben las hipótesis al revés ($H_0:\theta\le3$), el odds es $1/1.231=0.812$ y la decisión es la misma.
:::


### 17. Pregunta 17: variabilidad de tornillos

> **Enunciado**
>
> Una máquina produce tornillos cuya longitud tiene distribución normal con media 4 centímetros. La variabilidad en la longitud de los tornillos puede tener un impacto significativo en la calidad, el funcionamiento y los costos de producción. Por lo tanto, es fundamental implementar medidas de control para garantizar que los tornillos se fabriquen dentro de las tolerancias especificadas. Se toma una muestra aleatoria de 12 tornillos y se mide su longitud en centímetros, obteniéndose los siguientes resultados:
>
> | 4.990 | 5.018 | 4.991 | 4.995 | 5.022 | 4.997 |
> |---|---|---|---|---|---|
> | 4.995 | 5.009 | 4.972 | 4.991 | 5.004 | 5.022 |
>
> **a.** Hallar la distribución posterior considerando que la distribución a priori para $\sigma^2\sim\chi^2\text{ inv esc}(\nu_0=5,\sigma_0^2=0.065)$.
>
> **b.** Hallar el estimador de $\sigma^2$ para la función pérdida cuadrática, valor absoluto y 0-1.
>
> **c.** Presentar el intervalo de máxima densidad posterior del 96 % para $\sigma^2$.
>
> **d.** Evaluar $\sigma\le0.8$ versus $0.8<\sigma<1.1$. Presentar las hipótesis, el odds posterior y la conclusión.

:::dist
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ N @ y\mid\sigma^2 @ \mu @ \sigma^2
A priori @ CI @ \sigma^2 @ \nu_0 @ \sigma_0^2
Posterior @ CI @ \sigma^2\mid\underline{y} @ \nu_n @ \sigma_n^2
Gamma inversa (para media, moda y cuantiles)+E @ GI @ \sigma^2 @ \alpha @ \beta
```r
 # código del profesor (Ejemplo 8, capítulo 2: media conocida)
 # Pregunta 1: Distribucion posterior

y <- c(499.75, 500.42, 500.20, 500.16, 500.26, 500.18, 500.06, 500.10, 500.28, 499.85,
       500.27, 499.75, 499.81, 499.95)
n <- length(y)
theta <- 500
v0 <- 4
sigma2.0 <- 0.025

vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + sum((y - theta)^2))/vn
vn
sigma2.n

 # Pregunta 2: Probabilidad posterior

1 - pinvchisq(0.05, nu = vn, tau = sigma2.n)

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
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from scipy.optimize import minimize_scalar
def chi2inv(v, s2): return stats.invgamma(v/2, scale=v*s2/2)   # chi-cuadrado inversa escalada
# Ejemplo 8: normal con media conocida
y = np.array([499.75, 500.42, 500.20, 500.16, 500.26, 500.18, 500.06, 500.10, 500.28, 499.85,
              500.27, 499.75, 499.81, 499.95])
n = len(y); theta = 500
v0, sigma2_0 = 4, 0.025
vn = v0 + n
sigma2_n = (v0*sigma2_0 + ((y - theta)**2).sum())/vn
print(vn, sigma2_n.round(8))

# Probabilidad posterior
print(chi2inv(vn, sigma2_n).sf(0.05).round(7))

# (posterior del Ejemplo 20, para que lo siguiente corra)
alpha, beta = 2, 1; alpha_n, beta_n = 6, 11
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

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes
#> 18 0.04405556
#> 0.3976826
#> 0.5454545
#> 0.5154692
#> 0.4545455
#> [0.1622986 1.1916803]
#> [0.126234 1.117443]
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
```
:::

> **💡 Pistas**
>
> - La media es conocida: la suma de cuadrados se toma respecto de ella, no de ȳ.
> - χ²-inv(ν, σ²) es una GI(ν/2, νσ²/2): así se usan qinvgamma y pinvgamma.
> - Las hipótesis hablan de σ; pásalas a σ² elevando al cuadrado.

**Solución**

⚠️ **Revisa el enunciado:** dice media **4** cm, pero los 12 datos rondan **5**, y son los mismos de la pregunta 7 de la práctica 2, donde la media es 5. Se resuelve con 4, como está escrito, y al final va el resultado con 5, porque **la decisión del apartado d cambia**.

**Variable:** $y$: longitud de un tornillo (cm), $y\in\mathbb R$ (se modela con una normal); $\y=(y_1,\dots,y_{12})$, $n=12$, media conocida $\mu=4$, $\sum(y_i-4)^2=12.0145$. **Parámetro:** $\sigma^2>0$.

:::paso f Paso (a). Dist. fundamental
? cómo se genera **una** longitud.
+ Normal con media conocida 4
$$\fu{f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y-4)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R$$
:::

:::paso v Paso (a). F.V.
? la información de toda la muestra sobre $\sigma^2$.
+ Partimos del producto; $(2\pi)^{-12/2}$ se tacha
$$\ve{L(\sigma^2\mid\y)}\propto\prod_{i=1}^{12}\fu{(\sigma^2)^{-1/2}e^{-(y_i-4)^2/(2\sigma^2)}}$$
+ Juntamos las bases iguales. La suma es respecto de la media **conocida**, no de $\bar y$
$$\ve{L(\sigma^2\mid\y)\propto(\sigma^2)^{-12/2}\exp\left\{-\frac{12.0145}{2\sigma^2}\right\}}$$
:::

:::paso a Paso (a). Dist. a priori
? la $\chi^2$-inv$(5,\;0.065)$ sin su constante.
+ Núcleo con $\nu_0=5$ y $\nu_0\sigma_0^2=5(0.065)=0.325$
$$\ap{f(\sigma^2)\propto(\sigma^2)^{-(5/2+1)}\exp\left\{-\frac{0.325}{2\sigma^2}\right\}}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\sigma^2\mid\y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\sigma^2\mid\y)}\propto\ve{(\sigma^2)^{-12/2}e^{-12.0145/(2\sigma^2)}}\;\ap{(\sigma^2)^{-(5/2+1)}e^{-0.325/(2\sigma^2)}}$$
+ Sumamos los exponentes: $\frac{12}2+\frac52+1=\frac{17}2+1$ y $12.0145+0.325=12.3395$
$$\po{f(\sigma^2\mid\y)\propto(\sigma^2)^{-(17/2+1)}\exp\left\{-\frac{12.3395}{2\sigma^2}\right\}}$$
+ Es el núcleo de una $\chi^2$-inv: $\nu_n=17$ y $\nu_n\sigma_n^2=12.3395$
$$\sigma_n^2=\frac{12.3395}{17}=0.72585$$
```r
y <- c(4.990, 5.018, 4.991, 4.995, 5.022, 4.997, 4.995, 5.009, 4.972, 4.991, 5.004, 5.022)   # cambia: datos
n <- length(y)
theta <- 4                  # cambia: media conocida
v0 <- 5                     # cambia: priori
sigma2.0 <- 0.065           # cambia
vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + sum((y - theta)^2))/vn
vn
sigma2.n
#> [1] 17
#> [1] 0.7258526
```
```python
import numpy as np
y = np.array([4.990, 5.018, 4.991, 4.995, 5.022, 4.997, 4.995, 5.009, 4.972, 4.991, 5.004, 5.022])
n = len(y)
theta = 4                   # media conocida
v0 = 5; sigma2_0 = 0.065    # priori
vn = v0 + n
sigma2_n = (v0*sigma2_0 + ((y - theta)**2).sum())/vn
print(vn, round(sigma2_n, 8))
#> 17 0.72585259
```
+ Queda
$$\boxed{\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(17,\;0.72585)}}$$
+ La misma función leída como Gamma inversa: exponente $-(8.5+1)$ y $12.3395/2=6.1697$ sobre $\sigma^2$
$$\po{\sigma^2\mid\y\sim\mathcal{GI}\left(\tfrac{\nu_n}2,\;\tfrac{\nu_n\sigma_n^2}2\right)=\mathcal{GI}(8.5,\;6.1697)}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? $\hat\sigma^2$ con pérdida cuadrática, valor absoluto y 0-1.
+ Cuadrática: la **media** posterior
$$E[\sigma^2\mid\y]=\frac{\beta_n}{\alpha_n-1}=\frac{6.1697}{7.5}=0.8226$$
+ Valor absoluto: la **mediana** posterior, el valor que deja 0.5 a cada lado. No tiene fórmula cerrada: se pide el cuantil
+ 0-1: la **moda** posterior
$$\text{Moda}=\frac{\beta_n}{\alpha_n+1}=\frac{6.1697}{9.5}=0.6494$$
```r
library(extraDistr)
alpha.n <- vn/2                                                  # cambia: paso a Gamma inversa
beta.n <- vn*sigma2.n/2                                          # cambia
sigma2.est.1 <- beta.n/(alpha.n - 1)                             # cambia: media de la GI
sigma2.est.1
sigma2.est.2 <- qinvgamma(0.5, alpha = alpha.n, beta = beta.n)   # cambia: qinvgamma
sigma2.est.2
sigma2.est.3 <- beta.n/(alpha.n + 1)                             # cambia: moda de la GI
sigma2.est.3
#> [1] 0.8226329
#> [1] 0.755255
#> [1] 0.6494471
```
```python
import numpy as np
from scipy import stats
alpha_n = vn/2; beta_n = vn*sigma2_n/2   # paso a gamma inversa
post = stats.invgamma(alpha_n, scale=beta_n)
print(post.mean().round(7))              # media
print(post.median().round(7))            # mediana
print(round(beta_n/(alpha_n + 1), 7))   # moda
#> 0.8226329
#> 0.755255
#> 0.6494471
```
+ Queda: **0.8226**, **0.7553** y **0.6494** (en cm²).
:::

:::paso p Paso (c). HPD del 96 %
? la región más densa de $\sigma^2$ con 96 % de probabilidad.
+ Partimos de la definición: todo punto de $C$ tiene más densidad que los de fuera
$$\Pr(\sigma^2\in C\mid\y)=0.96$$
+ La posterior es asimétrica: se calcula con `hpd`, como en el código del profesor
```r
library(TeachingDemos)
hpd(qinvgamma, alpha = alpha.n, beta = beta.n, conf = 0.96)   # cambia: qinvgamma y nivel
#> [1] 0.3351043 1.5166912
```
```python
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
print(hpd(post, 0.96))
#> [0.33510431 1.5166912 ]
```
+ Queda: **(0.335, 1.517)**.
:::

:::paso n Paso (d). Hipótesis
? escribir la afirmación en términos del parámetro.
+ Lo que se compara es
$$\sigma\le0.8\qquad\text{contra}\qquad0.8<\sigma<1.1$$
+ La posterior es de $\sigma^2$: se eleva al cuadrado ($0.8^2=0.64$, $1.1^2=1.21$)
+ Planteamos (en $H_1$ va lo que se quiere afirmar)
$$H_0:\sigma^2\le0.64\qquad H_1:0.64<\sigma^2<1.21$$
:::

:::paso a Paso (d). Odds a priori
? cuántas veces más probable era $H_1$ que $H_0$ **antes** de los datos.
+ Partimos de las probabilidades con la priori
$$\ap{\pi_i=\Pr(H_i)}\text{ con }\ap{f(\sigma^2)},\qquad\text{odds a priori}=\frac{\pi_1}{\pi_0}$$
+ La priori como Gamma inversa es $\mathcal{GI}(5/2,\;0.325/2)$.
```r
pi.0 <- pinvgamma(0.64, alpha = v0/2, beta = v0*sigma2.0/2)          # cambia: GI y H0 es sigma^2 <= 0.64
pi.1 <- pinvgamma(1.21, alpha = v0/2, beta = v0*sigma2.0/2) - pi.0   # cambia: H1 es un tramo
odds.priori <- pi.1/pi.0
c(pi.0, pi.1)
odds.priori
#> [1] 0.991834437 0.006357922
#> [1] 0.006410266
```
```python
priori = stats.invgamma(v0/2, scale=v0*sigma2_0/2)
pi_0 = priori.cdf(0.64)            # H0
pi_1 = priori.cdf(1.21) - pi_0   # H1 es un tramo
odds_priori = pi_1/pi_0
print(round(pi_0, 9), round(pi_1, 9))
print(round(odds_priori, 10))
#> 0.991834437 0.006357922
#> 0.0064102656
```
:::

:::paso p Paso (d). Odds posterior
? lo mismo, **después** de los datos.
+ Partimos de las probabilidades con la posterior
$$\po{\alpha_i=\Pr(H_i\mid \y)}\text{ con }\po{f(\sigma^2\mid \y)},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}$$
```r
alpha.0 <- pinvgamma(0.64, alpha = alpha.n, beta = beta.n)             # cambia: GI y H0 es sigma^2 <= 0.64
alpha.1 <- pinvgamma(1.21, alpha = alpha.n, beta = beta.n) - alpha.0   # cambia: H1 es un tramo
odds.posterior <- alpha.1/alpha.0
c(alpha.0, alpha.1)
odds.posterior
#> [1] 0.3126736 0.5824319
#> [1] 1.862747
```
```python
alpha_0 = post.cdf(0.64)            # H0
alpha_1 = post.cdf(1.21) - alpha_0   # H1 es un tramo
odds_posterior = alpha_1/alpha_0
print(round(alpha_0, 9), round(alpha_1, 9))
print(round(odds_posterior, 7))
#> 0.312673597 0.582431894
#> 1.8627473
```
:::

:::paso n Paso (d). Factor de Bayes y decisión
? cuánto cambiaron los datos la creencia, y qué hipótesis se elige.
+ Partimos de la definición
$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
B <- odds.posterior/odds.priori
B
#> [1] 290.5882
```
```python
B = odds_posterior/odds_priori
print(round(B, 8))
#> 290.58815834
```
+ Queda: odds posterior **1.863** ($B=290.6$, porque a priori $H_1$ era muy improbable).
+ **Decisión:** $H_1$. Después de ver los datos, $0.8<\sigma<1.1$ es casi el doble de probable que $\sigma\le0.8$.
+ ⚠️ Las hipótesis no cubren todo: falta $\sigma\ge1.1$, con probabilidad $1-0.3127-0.5824=0.105$. Aquí no estorba, porque $H_1$ sola ya pasa de 0.5.
:::

:::paso n Si la media fuera 5
? los mismos pasos cambiando solo la media conocida.
+ La suma de cuadrados baja de 12.0145 a 0.0025, así que manda la priori
```r
theta <- 5
sigma2.n <- (v0*sigma2.0 + sum((y - theta)^2))/vn
beta.n <- vn*sigma2.n/2
c(vn, sigma2.n)
c(beta.n/(alpha.n - 1), qinvgamma(0.5, alpha = alpha.n, beta = beta.n), beta.n/(alpha.n + 1))
hpd(qinvgamma, alpha = alpha.n, beta = beta.n, conf = 0.96)
alpha.0 <- pinvgamma(0.64, alpha = alpha.n, beta = beta.n)
alpha.1 <- pinvgamma(1.21, alpha = alpha.n, beta = beta.n) - alpha.0
c(alpha.0, alpha.1)
#> [1] 17.00000000  0.01926435
#> [1] 0.02183293 0.02004470 0.01723653
#> [1] 0.008893772 0.040253455
#> [1] 1.000000e+00 6.164236e-11
```
```python
theta = 5
sigma2_n = (v0*sigma2_0 + ((y - theta)**2).sum())/vn
beta_n = vn*sigma2_n/2
post = stats.invgamma(alpha_n, scale=beta_n)
print(vn, round(sigma2_n, 8))
print(np.array([post.mean(), post.median(), beta_n/(alpha_n + 1)]))
print(hpd(post, 0.96))
print(post.cdf(0.64), post.sf(0.64) - post.sf(1.21))   # con sf no se pierde lo muy chico
#> 17 0.01926435
#> [0.02183293 0.0200447  0.01723653]
#> [0.00889377 0.04025346]
#> 0.9999999999380502 6.164244681956007e-11
```
+ Queda: $\sigma^2\mid\y\sim\chi^2\text{-inv}(17,\;0.01926)$; estimadores 0.0218, 0.0200 y 0.0172; HPD (0.0089, 0.0403).
+ **La decisión cambia:** σ rondaría 0.14, muy por debajo de 0.8, y $H_0$ sería prácticamente segura.
:::


### 18. Pregunta 18: espera del autobús

> **Enunciado**
>
> Se sabe que el tiempo de espera por un autobús en un paradero a cierta hora del día tiene una distribución uniforme en el intervalo $(0,\theta)$. Por información de otras rutas similares se tiene que a priori $\theta$ tiene distribución de Pareto$(\alpha=5,\beta=3)$. Suponga que los tiempos de espera observados en este paradero son 10, 3, 2, 5 y 14.
>
> **a.** Hallar la distribución posterior para $\theta$.
>
> **b.** Hallar el estimador de $\theta$ para la función pérdida cuadrática, valor absoluto y 0-1.
>
> **c.** Se desea probar $H_0:\theta\le15$ versus $H_1:\theta>15$. Calcular el odds posterior y el factor de Bayes. ¿Cuál es su decisión?

:::dist
= Estimadores según la pérdida @ \begin{gathered}(\theta-a)^2\to\text{media posterior}\\ |\theta-a|\to\text{mediana posterior}\\ 0\text{-}1\to\text{moda posterior}\end{gathered}
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ U @ y\mid\theta @ 0 @ \theta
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

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes
#> 4 6 11
#> 0.5454545
#> 0.5154692
#> 0.4545455
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
```
:::

> **💡 Pistas**
>
> - La Pareto no está en las diapositivas ni en Gelman: su función la da el enunciado de la pregunta 17 de la práctica 1.
> - La posterior es la misma de la pregunta 5.
> - La moda de una Pareto es su extremo izquierdo.
> - Mira por separado los odds posterior y el factor de Bayes.

**Solución**

**Variable:** $y$: tiempo de espera, $0<y<\theta$; $\y=(10,3,2,5,14)$, $n=5$, $y_{(n)}=\max y_i=14$. **Parámetro:** $\theta>0$.

:::paso f Paso (a). Dist. fundamental
? cómo se genera **un** tiempo.
+ Uniforme de largo θ
$$\fu{f(y\mid\theta)=\frac1\theta},\qquad0<y<\theta$$
:::

:::paso v Paso (a). F.V.
? la información de toda la muestra.
+ Producto de cinco fundamentales; θ debe superar al mayor dato
$$\ve{L(\theta\mid\y)=\prod_{i=1}^5\frac1\theta=\theta^{-5}},\qquad\theta\ge14$$
:::

:::paso a Paso (a). Dist. a priori
? la Pareto(5, 3).
+ Partimos de su función completa y tachamos la constante
$$\ap{f(\theta)=\frac{5\cdot3^5}{\theta^{5+1}}\propto\theta^{-6}},\qquad\theta\ge3$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\theta\mid\y)$ con su constante.
+ Partimos de verosimilitud × priori; manda la condición más exigente
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{-5}}\;\ap{\theta^{-6}}=\theta^{-11},\qquad\theta\ge14$$
+ El área es
$$\int_{14}^{\infty}\theta^{-11}d\theta=\frac{14^{-10}}{10}$$
+ La constante es su inverso
$$\po{f(\theta\mid\y)=\frac{10\cdot14^{10}}{\theta^{11}}},\qquad\theta\ge14$$
```r
y <- c(10, 3, 2, 5, 14)     # cambia: datos
n <- length(y)
alpha <- 5                  # cambia: priori Pareto(5, 3)
beta <- 3                   # cambia
alpha.n <- alpha + n        # cambia: se suma n
beta.n <- max(beta, y)      # cambia: manda el mayor
alpha.n
beta.n
#> [1] 10
#> [1] 14
```
```python
y = [10, 3, 2, 5, 14]
n = len(y)
alpha = 5; beta = 3          # priori Pareto(5, 3)
alpha_n = alpha + n
beta_n = max(beta, *y)       # manda el mayor
print(alpha_n, beta_n)
#> 10 14
```
+ Es otra vez una Pareto. Queda
$$\boxed{\po{\theta\mid\y\sim\text{Pareto}(10,\;14)}}$$
:::

:::paso p Paso (b). Estimadores según la pérdida
? media, mediana y moda. Las de la Pareto no están en las diapositivas: se deducen.
+ Cuadrática: la **media**, integrando
$$E[\theta\mid\y]=\int_{14}^{\infty}\theta\,\po{\frac{10\cdot14^{10}}{\theta^{11}}}d\theta=10\cdot14^{10}\,\frac{14^{-9}}{9}=\frac{10(14)}{9}$$
+ Valor absoluto: la **mediana** $m$. La cola de la Pareto es
$$\po{\Pr(\theta>t\mid\y)}=\int_t^{\infty}\frac{10\cdot14^{10}}{\theta^{11}}d\theta=\left(\frac{14}{t}\right)^{10}$$
+ La igualamos a 0.5 y despejamos
$$\left(\frac{14}{m}\right)^{10}=\frac12\;\Rightarrow\;m=14\cdot2^{1/10}$$
+ 0-1: la **moda**. $\theta^{-11}$ solo baja, así que el máximo está al inicio
$$\text{Moda}=14$$
```r
theta.est.1 <- alpha.n*beta.n/(alpha.n - 1)   # cambia: media de la Pareto
theta.est.1
theta.est.2 <- beta.n*2^(1/alpha.n)           # cambia: mediana de la Pareto
theta.est.2
theta.est.3 <- beta.n                         # cambia: moda de la Pareto
theta.est.3
#> [1] 15.55556
#> [1] 15.00483
#> [1] 14
```
```python
import numpy as np
from scipy import stats
post = stats.pareto(alpha_n, scale=beta_n)
print(post.mean().round(7))              # media
print(post.median().round(7))            # mediana
print(round(beta_n, 7))   # moda
#> 15.5555556
#> 15.0048285
#> 14
```
+ Queda: **15.556**, **15.005** y **14**.
:::

:::paso n Paso (c). Hipótesis
? escribir la afirmación en términos del parámetro.
+ Planteamos (en $H_1$ va lo que se quiere afirmar)
$$H_0:\theta\le15\qquad H_1:\theta>15$$
:::

:::paso a Paso (c). Odds a priori
? cuántas veces más probable era $H_1$ que $H_0$ **antes** de los datos.
+ Partimos de las probabilidades con la priori
$$\ap{\pi_i=\Pr(H_i)}\text{ con }\ap{f(\theta)},\qquad\text{odds a priori}=\frac{\pi_1}{\pi_0}$$
+ Con la cola de la Pareto del paso (b)
$$\ap{\pi_1=\left(\frac3{15}\right)^5=0.00032}$$
```r
pi.1 <- (beta/15)^alpha     # cambia: cola de la Pareto(5, 3) y H1 es theta > 15
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
c(pi.0, pi.1)
odds.priori
#> [1] 0.99968 0.00032
#> [1] 0.0003201024
```
```python
priori = stats.pareto(alpha, scale=beta)
pi_1 = priori.sf(15); pi_0 = 1 - pi_1   # sf es 1 - cdf
odds_priori = pi_1/pi_0
print(round(pi_0, 9), round(pi_1, 9))
print(round(odds_priori, 10))
#> 0.99968 0.00032
#> 0.0003201024
```
:::

:::paso p Paso (c). Odds posterior
? lo mismo, **después** de los datos.
+ Partimos de las probabilidades con la posterior
$$\po{\alpha_i=\Pr(H_i\mid \y)}\text{ con }\po{f(\theta\mid \y)},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}$$
+ Reemplazamos
$$\po{\alpha_1=\left(\frac{14}{15}\right)^{10}=0.5016}$$
```r
alpha.1 <- (beta.n/15)^alpha.n   # cambia: cola de la Pareto(10, 14) y H1 es theta > 15
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
c(alpha.0, alpha.1)
odds.posterior
#> [1] 0.4983882 0.5016118
#> [1] 1.006468
```
```python
alpha_1 = post.sf(15); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(round(alpha_0, 9), round(alpha_1, 9))
print(round(odds_posterior, 7))
#> 0.498388175 0.501611825
#> 1.0064682
```
:::

:::paso n Paso (c). Factor de Bayes y decisión
? cuánto cambiaron los datos la creencia, y qué hipótesis se elige.
+ Partimos de la definición
$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
B <- odds.posterior/odds.priori
B
#> [1] 3144.207
```
```python
B = odds_posterior/odds_priori
print(round(B, 8))
#> 3144.20650712
```
+ Queda: odds posterior **1.0065** y $B=$ **3144.2** (evidencia extrema).
+ **Decisión:** $H_1$, pero casi empatadas (0.502 contra 0.498). El factor enorme dice que los datos cambiaron muchísimo la creencia (a priori $\theta>15$ era casi imposible), no que $H_1$ sea segura.
:::


### 19. Pregunta 19: desviaciones de calibración (Laplace)

> **Enunciado**
>
> Suponga que se toma una muestra aleatoria de tamaño $n$ desde la distribución:
>
> En una planta de manufactura se monitorean las desviaciones de calibración (en milímetros) de una máquina de corte automático respecto al valor nominal. Estas desviaciones pueden ser positivas o negativas dependiendo de si el corte se adelanta o se retrasa, por lo que se modelan mediante una distribución Laplace, adecuada para errores centrados en cero pero con colas más pesadas que la normal, cuya función de densidad es:
>
> $$f(y\mid\lambda)=\frac\lambda2\exp\{-\lambda\lvert y\rvert\},\qquad y\in\mathbb R,\;\lambda>0$$
>
> y desde estudios históricos del proceso en plantas similares, el departamento de ingeniería industrial considera que la distribución a priori de $\lambda$ es gamma$(\alpha,\beta)$.
>
> **a.** Hallar la distribución posterior considerando una muestra de tamaño $n$ obtenida desde la distribución fundamental.
>
> **b.** Suponga que la distribución a priori para $\lambda$ es gamma(8, 2) y se desea probar $H_0:\lambda\le2$ versus $H_1:\lambda>2$ usando la siguiente muestra:
>
> | 0.252 | −0.414 | 0.128 | −0.951 | 0.212 | −1.542 | −1.159 |
> |---|---|---|---|---|---|---|
> | −0.094 | −0.756 | 0.371 | −0.503 | 1.327 | −0.232 | 0.652 |
>
> Calcular el odds a priori, el odds posterior y el factor de Bayes.

:::dist
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ La @ y\mid\lambda @ 0 @ 1/\lambda
A priori @ G @ \lambda @ \alpha @ \beta
Posterior @ G @ \lambda\mid\underline{y} @ \alpha_n @ \beta_n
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
```python
from scipy import stats
# Ejemplo 20: Poisson con priori gamma
y = [0, 2, 0, 0, 0, 1, 0, 0, 0, 1]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(sum(y), alpha_n, beta_n)
post = stats.gamma(alpha_n, scale=1/beta_n)       # scale = 1/tasa

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes
#> 4 6 11
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
```
:::

> **💡 Pistas**
>
> - Es la Laplace centrada en 0, con escala 1/λ.
> - La suma es de valores absolutos.
> - Compara P(λ ≤ 2) antes y después.

**Solución**

**Variable:** $y$: desviación de calibración (mm), $y\in\mathbb R$; $\y=(y_1,\dots,y_n)$. **Parámetro:** $\lambda>0$.

:::paso f Paso (a). Dist. fundamental
? cómo se genera **una** desviación.
+ Laplace centrada en 0, con escala $1/\lambda$
$$\fu{f(y\mid\lambda)=\frac\lambda2e^{-\lambda\lvert y\rvert}},\qquad y\in\mathbb R$$
:::

:::paso v Paso (a). F.V.
? la información de toda la muestra.
+ Partimos del producto y juntamos las bases iguales
$$\ve{L(\lambda\mid\y)}=\prod_{i=1}^n\fu{\frac\lambda2e^{-\lambda\lvert y_i\rvert}}=\frac{\lambda^n}{2^n}\,e^{-\lambda\sum\lvert y_i\rvert}$$
+ Tachamos $2^n$ (no depende de λ). Queda
$$\ve{L(\lambda\mid\y)\propto\lambda^{n}e^{-\lambda\sum\lvert y_i\rvert}}$$
:::

:::paso a Paso (a). Dist. a priori
? la gamma$(\alpha,\beta)$ sin su constante.
+ Tachamos $\beta^\alpha/\Gamma(\alpha)$
$$\ap{f(\lambda)\propto\lambda^{\alpha-1}e^{-\beta\lambda}}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\lambda\mid\y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\lambda\mid\y)}\propto\ve{\lambda^{n}e^{-\lambda\sum\lvert y_i\rvert}}\;\ap{\lambda^{\alpha-1}e^{-\beta\lambda}}$$
+ Sumamos exponentes: es el núcleo de una Gamma
$$\po{f(\lambda\mid\y)\propto\lambda^{(\alpha+n)-1}e^{-(\beta+\sum\lvert y_i\rvert)\lambda}}$$
+ Queda
$$\boxed{\po{\lambda\mid\y\sim G\left(\alpha+n,\;\beta+\textstyle\sum\lvert y_i\rvert\right)}}$$
:::

:::paso p Paso (b). Dist. posterior con los datos
? los parámetros con la priori gamma(8, 2).
+ Contamos y sumamos valores absolutos
$$n=14,\qquad\sum\lvert y_i\rvert=8.593$$
+ Reemplazamos: $8+14=22$ y $2+8.593=10.593$
```r
y <- c(0.252, -0.414, 0.128, -0.951, 0.212, -1.542, -1.159,
       -0.094, -0.756, 0.371, -0.503, 1.327, -0.232, 0.652)   # cambia: datos
n <- length(y)
alpha <- 8                       # cambia: priori G(8, 2)
beta <- 2                        # cambia
alpha.n <- alpha + n             # cambia: en la Laplace, a alpha se le suma n
beta.n <- beta + sum(abs(y))     # cambia: y a beta, los valores absolutos
alpha.n
beta.n
#> [1] 22
#> [1] 10.593
```
```python
import numpy as np
y = np.array([0.252, -0.414, 0.128, -0.951, 0.212, -1.542, -1.159,
              -0.094, -0.756, 0.371, -0.503, 1.327, -0.232, 0.652])
n = len(y)
alpha = 8; beta = 2          # priori G(8, 2)
alpha_n = alpha + n
beta_n = beta + abs(y).sum()   # los valores absolutos
print(alpha_n, round(beta_n, 7))
#> 22 10.593
```
+ Queda
$$\boxed{\po{\lambda\mid\y\sim G(22,\;10.593)}}$$
:::

:::paso n Paso (b). Hipótesis
? escribir la afirmación en términos del parámetro.
+ Planteamos (en $H_1$ va lo que se quiere afirmar)
$$H_0:\lambda\le2\qquad H_1:\lambda>2$$
:::

:::paso a Paso (b). Odds a priori
? cuántas veces más probable era $H_1$ que $H_0$ **antes** de los datos.
+ Partimos de las probabilidades con la priori
$$\ap{\pi_i=\Pr(H_i)}\text{ con }\ap{f(\lambda)},\qquad\text{odds a priori}=\frac{\pi_1}{\pi_0}$$
```r
pi.1 <- pgamma(2, shape = alpha, rate = beta, lower.tail = FALSE)   # cambia: H1 es lambda > 2
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
c(pi.0, pi.1)
odds.priori
#> [1] 0.05113362 0.94886638
#> [1] 18.55661
```
```python
from scipy import stats
priori = stats.gamma(alpha, scale=1/beta)
pi_1 = priori.sf(2); pi_0 = 1 - pi_1   # sf es 1 - cdf
odds_priori = pi_1/pi_0
print(round(pi_0, 9), round(pi_1, 9))
print(round(odds_priori, 10))
#> 0.051133616 0.948866384
#> 18.5566064417
```
:::

:::paso p Paso (b). Odds posterior
? lo mismo, **después** de los datos.
+ Partimos de las probabilidades con la posterior
$$\po{\alpha_i=\Pr(H_i\mid \y)}\text{ con }\po{f(\lambda\mid \y)},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}$$
```r
alpha.1 <- pgamma(2, shape = alpha.n, rate = beta.n, lower.tail = FALSE)   # cambia: H1 es lambda > 2
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
c(alpha.0, alpha.1)
odds.posterior
#> [1] 0.458438 0.541562
#> [1] 1.18132
```
```python
post = stats.gamma(alpha_n, scale=1/beta_n)
alpha_1 = post.sf(2); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(round(alpha_0, 9), round(alpha_1, 9))
print(round(odds_posterior, 7))
#> 0.458437993 0.541562007
#> 1.1813201
```
:::

:::paso n Paso (b). Factor de Bayes y decisión
? cuánto cambiaron los datos la creencia, y qué hipótesis se elige.
+ Partimos de la definición
$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
B <- odds.posterior/odds.priori
B
#> [1] 0.06366035
```
```python
B = odds_posterior/odds_priori
print(round(B, 8))
#> 0.06366035
```
+ Queda: odds a priori **18.56**, odds posterior **1.181**, $B=$ **0.0637**.
+ **Decisión:** $H_1$, porque $\alpha_1=0.542>\alpha_0=0.458$, pero por poco.
+ $B$ apunta al otro lado: los datos dan evidencia **fuerte a favor de $H_0$**. Bajaron mucho la creencia en $\lambda>2$, sin llegar a darla vuelta.
:::


### 20. Pregunta 20: microprocesadores defectuosos

> **Enunciado**
>
> Se recibe un cargamento de microprocesadores y se elige una muestra de tamaño diez obteniéndose tres microprocesadores defectuosos. Por cargamentos del pasado se sabe que, a priori $\theta$, la proporción de microprocesadores defectuosos sigue una distribución beta(1, 8). Encontrar el estimador para $\theta$ bajo la función pérdida:
>
> $$L(\theta,a)=\frac{(\theta-a)^2}{\theta(1-\theta)}$$

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
Fundamental @ BI @ y\mid\theta @ n @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid y @ \alpha_n @ \beta_n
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

 # código del profesor (capítulo 4: integrales)
integrand <- function(theta) {theta*exp(-0.5*theta^2)}
integrate(integrand, lower = 2, upper = Inf)
```
```python
import numpy as np
from scipy import stats
from scipy.integrate import quad
# Ejemplo 20: Poisson con priori gamma
y = [0, 2, 0, 0, 0, 1, 0, 0, 0, 1]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(sum(y), alpha_n, beta_n)
post = stats.gamma(alpha_n, scale=1/beta_n)       # scale = 1/tasa

# Una integral numérica
print(round(quad(lambda t: t*np.exp(-0.5*t**2), 2, np.inf)[0], 7))
#> 4 6 11
#> 0.1353353
```
:::

> **💡 Pistas**
>
> - Es la cuadrática ponderada de la pregunta 9, con w(θ) = 1/[θ(1−θ)].
> - No hace falta calcular cada esperanza: en el cociente se cancela la constante.
> - Cada integral es una función Beta.

**Solución**

**Variable:** $y$: microprocesadores defectuosos entre $n=10$, $y\in\{0,1,\dots,10\}$; se observó $y=3$. **Parámetro:** $\theta\in(0,1)$: proporción de defectuosos.

:::paso f Paso 1. Dist. fundamental
? cómo se genera el número de defectuosos.
+ Binomial con $n=10$
$$\fu{f(y\mid\theta)=\binom{10}{y}\theta^{y}(1-\theta)^{10-y}},\qquad y=0,1,\dots,10$$
:::

:::paso v Paso 2. F.V.
? lo que el dato dice de θ.
+ Reemplazamos $y=3$ y tachamos $\binom{10}{3}$
$$\ve{L(\theta\mid y)\propto\theta^{3}(1-\theta)^{7}}$$
:::

:::paso a Paso 3. Dist. a priori
? la beta(1, 8) sin su constante.
+ $\theta^{1-1}=1$, así que solo queda
$$\ap{f(\theta)\propto\theta^{1-1}(1-\theta)^{8-1}=(1-\theta)^{7}}$$
:::

:::paso p Paso 4. Dist. posterior
? $f(\theta\mid y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid y)}\propto\ve{\theta^{3}(1-\theta)^{7}}\;\ap{(1-\theta)^{7}}$$
+ Sumamos exponentes: es el núcleo de una Beta
$$\po{f(\theta\mid y)\propto\theta^{3}(1-\theta)^{14}=\theta^{4-1}(1-\theta)^{15-1}}$$
```r
y <- 3                      # cambia: defectuosos
n <- 10                     # cambia: tamaño de la muestra
alpha <- 1                  # cambia: priori BE(1, 8)
beta <- 8                   # cambia
alpha.n <- alpha + y        # cambia: se suman los defectuosos
beta.n <- beta + n - y      # cambia: se suman los buenos
alpha.n
beta.n
#> [1] 4
#> [1] 15
```
```python
y = 3; n = 10
alpha = 1; beta = 8         # priori BE(1, 8)
alpha_n = alpha + y
beta_n = beta + n - y
print(alpha_n, beta_n)
#> 4 15
```
+ Queda
$$\boxed{\po{\theta\mid y\sim\mathcal{BE}(4,\;15)}}$$
:::

:::paso n Paso 5. Minimizar la pérdida esperada
? el $a$ que minimiza $\rho(a,y)$. No está en las diapositivas: se deduce.
+ Partimos de la definición
$$\rho(a,y)=\int_0^1\frac{(\theta-a)^2}{\theta(1-\theta)}\,\po{f(\theta\mid y)}\,d\theta$$
+ Derivamos respecto de $a$ dentro de la integral e igualamos a cero
$$\int_0^1\frac{-2(\theta-a)}{\theta(1-\theta)}\,\po{f(\theta\mid y)}\,d\theta=0$$
+ Cancelamos el $-2$, separamos y sacamos $a$
$$\int_0^1\frac{\theta}{\theta(1-\theta)}\,\po{f(\theta\mid y)}\,d\theta=a\int_0^1\frac{1}{\theta(1-\theta)}\,\po{f(\theta\mid y)}\,d\theta$$
+ Despejamos (la segunda derivada es positiva: es mínimo)
$$\hat\theta=\frac{E\left[\dfrac{1}{1-\theta}\,\Big|\,y\right]}{E\left[\dfrac{1}{\theta(1-\theta)}\,\Big|\,y\right]}$$
:::

:::paso n Paso 6. Calcular las dos esperanzas
? el cociente con la $\mathcal{BE}(4,15)$.
+ Reemplazamos la posterior; su constante está arriba y abajo y se cancela
$$\hat\theta=\frac{\int_0^1\theta^{3}(1-\theta)^{14-1}d\theta}{\int_0^1\theta^{2}(1-\theta)^{14-1}d\theta}$$
+ Cada integral es el núcleo de una Beta y vale el inverso de su constante
$$\int_0^1\theta^{a-1}(1-\theta)^{b-1}d\theta=\frac{\Gamma(a)\Gamma(b)}{\Gamma(a+b)}$$
+ Arriba $a=4$, abajo $a=3$, y en las dos $b=14$; se cancela $\Gamma(14)$
$$\hat\theta=\frac{\Gamma(4)\,\Gamma(14)/\Gamma(18)}{\Gamma(3)\,\Gamma(14)/\Gamma(17)}=\frac{\Gamma(4)}{\Gamma(3)}\cdot\frac{\Gamma(17)}{\Gamma(18)}$$
+ Con $\Gamma(x+1)=x\,\Gamma(x)$: el primero es 3 y el segundo $1/17$
```r
integrand <- function(theta) {1/(1 - theta)*dbeta(theta, alpha.n, beta.n)}            # cambia: numerador
num <- integrate(integrand, lower = 0, upper = 1)$value                               # cambia: límites
integrand <- function(theta) {1/(theta*(1 - theta))*dbeta(theta, alpha.n, beta.n)}    # cambia: denominador
den <- integrate(integrand, lower = 0, upper = 1)$value                               # cambia: límites
num/den
#> [1] 0.1764706
```
```python
import numpy as np
from scipy import stats
from scipy.integrate import quad
post = stats.beta(alpha_n, beta_n)
num = quad(lambda theta: 1/(1 - theta) * post.pdf(theta), 0, 1)[0]   # numerador
den = quad(lambda theta: 1/(theta*(1 - theta)) * post.pdf(theta), 0, 1)[0]   # denominador
print(round(num/den, 7))
#> 0.1764706
```
+ Queda, como en la hoja
$$\boxed{\hat\theta=\frac{3}{17}=0.1765}$$
:::


### 21. Pregunta 21: tiempo de falla de un componente

> **Enunciado**
>
> Se decide analizar el tiempo de falla (en miles de horas) de un componente de un sistema de riego. Se asume que la distribución fundamental es exponencial con parámetro $\theta$ cuya distribución a priori es gamma(5, 2). En una muestra de 10 componentes se obtuvo un tiempo promedio de 2.9 miles de horas.
>
> **a.** Calcule el estimador para $\theta$ usando la función pérdida:
>
> $$L(\theta,a)=\frac1\theta+\frac{a(a-2\theta)}{\theta^3}$$
>
> **b.** ¿Se puede afirmar que el tiempo medio de falla de dicho componente es inferior a 4 horas? Presentar las hipótesis, calcular el odds a priori, el odds posterior y el factor de Bayes.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ E @ y\mid\theta @ \theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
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

 # código del profesor (capítulo 4: integrales)
integrand <- function(theta) {theta*exp(-0.5*theta^2)}
integrate(integrand, lower = 2, upper = Inf)
```
```python
import numpy as np
from scipy import stats
from scipy.integrate import quad
# Ejemplo 20: Poisson con priori gamma
y = [0, 2, 0, 0, 0, 1, 0, 0, 0, 1]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(sum(y), alpha_n, beta_n)
post = stats.gamma(alpha_n, scale=1/beta_n)       # scale = 1/tasa

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes

# Una integral numérica
print(round(quad(lambda t: t*np.exp(-0.5*t**2), 2, np.inf)[0], 7))
#> 4 6 11
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
#> 0.1353353
```
:::

> **💡 Pistas**
>
> - Deriva respecto de a: el término 1/θ desaparece.
> - E[θ^(−k)] de una Gamma se hace con la integral Gamma.
> - El tiempo medio es 1/θ.

**Solución**

⚠️ **Revisa el enunciado:** en b dice «4 horas», pero los datos están en **miles** de horas. Se resuelve con 4 **miles** de horas, que es comparable con el promedio de 2.9. Al pie de la letra serían 0.004 miles de horas y la respuesta cambia: está al final.

**Variable:** $y$: tiempo de falla en miles de horas, $y>0$; $\y=(y_1,\dots,y_{10})$, $n=10$, $\sum y_i=10(2.9)=29$. **Parámetro:** $\theta>0$.

:::paso f Paso (a). Dist. fundamental
? cómo se genera **un** tiempo de falla.
+ Exponencial con tasa θ
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0$$
:::

:::paso v Paso (a). F.V.
? la información de toda la muestra.
+ Partimos del producto y juntamos las bases iguales
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^{10}\fu{\theta e^{-\theta y_i}}=\theta^{10}e^{-\theta\sum y_i}$$
+ Reemplazamos $\sum y_i=29$. Queda
$$\ve{L(\theta\mid\y)=\theta^{10}e^{-29\,\theta}}$$
:::

:::paso a Paso (a). Dist. a priori
? la gamma(5, 2) sin su constante.
+ Tachamos $2^5/\Gamma(5)$
$$\ap{f(\theta)\propto\theta^{5-1}e^{-2\theta}}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\theta\mid\y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{10}e^{-29\,\theta}}\;\ap{\theta^{4}e^{-2\theta}}$$
+ Sumamos exponentes: $10+4=14=15-1$ y $29+2=31$
$$\po{f(\theta\mid\y)\propto\theta^{15-1}e^{-31\,\theta}}$$
```r
n <- 10                     # cambia: 10 componentes
suma <- n*2.9               # cambia: suma de los datos
alpha <- 5                  # cambia: priori G(5, 2)
beta <- 2                   # cambia
alpha.n <- alpha + n        # cambia: en la exponencial, a alpha se le suma n
beta.n <- beta + suma       # cambia: y a beta, la suma de los datos
alpha.n
beta.n
#> [1] 15
#> [1] 31
```
```python
n = 10; suma = n*2.9
alpha = 5; beta = 2         # priori G(5, 2)
alpha_n = alpha + n
beta_n = beta + suma
print(alpha_n, round(beta_n, 7))
#> 15 31.0
```
+ Queda
$$\boxed{\po{\theta\mid\y\sim G(15,\;31)}}$$
:::

:::paso n Paso (a). Minimizar la pérdida esperada
? el $a$ que minimiza $\rho(a,\y)$. No está en las diapositivas: se deduce.
+ Abrimos la pérdida
$$L(\theta,a)=\theta^{-1}+a^2\theta^{-3}-2a\,\theta^{-2}$$
+ Tomamos esperanza posterior; $a$ es constante
$$\rho(a,\y)=E[\theta^{-1}\mid\y]+a^2E[\theta^{-3}\mid\y]-2a\,E[\theta^{-2}\mid\y]$$
+ Derivamos respecto de $a$ e igualamos a cero; el primer término no tiene $a$
$$2a\,E[\theta^{-3}\mid\y]-2\,E[\theta^{-2}\mid\y]=0$$
+ Despejamos (la segunda derivada es $2E[\theta^{-3}\mid\y]>0$: es mínimo)
$$\hat\theta=\frac{E[\theta^{-2}\mid\y]}{E[\theta^{-3}\mid\y]}$$
:::

:::paso n Paso (a). Calcular las dos esperanzas
? potencias negativas de una Gamma. No está en las diapositivas: se deduce.
+ Partimos de la definición con $\theta\mid\y\sim G(\alpha_n,\beta_n)$
$$E[\theta^{-k}\mid\y]=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\int_0^{\infty}\theta^{(\alpha_n-k)-1}e^{-\beta_n\theta}d\theta$$
+ La integral es el núcleo de una $G(\alpha_n-k,\beta_n)$
$$=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n-k)}{\beta_n^{\alpha_n-k}}=\beta_n^{k}\,\frac{\Gamma(\alpha_n-k)}{\Gamma(\alpha_n)}$$
+ Dividimos $k=2$ entre $k=3$; se cancelan $\Gamma(\alpha_n)$ y $\beta_n^2$
$$\hat\theta=\frac{\beta_n^2\,\Gamma(\alpha_n-2)}{\beta_n^3\,\Gamma(\alpha_n-3)}=\frac{\alpha_n-3}{\beta_n}$$
+ Usamos $\Gamma(\alpha_n-2)=(\alpha_n-3)\,\Gamma(\alpha_n-3)$. Con $\alpha_n=15$ y $\beta_n=31$
```r
integrand <- function(theta) {theta^(-2)*dgamma(theta, shape = alpha.n, rate = beta.n)}   # cambia: numerador
num <- integrate(integrand, lower = 0, upper = Inf)$value                                 # cambia: límites
integrand <- function(theta) {theta^(-3)*dgamma(theta, shape = alpha.n, rate = beta.n)}   # cambia: denominador
den <- integrate(integrand, lower = 0, upper = Inf)$value                                 # cambia: límites
num/den
#> [1] 0.3870968
```
```python
import numpy as np
from scipy import stats
from scipy.integrate import quad
post = stats.gamma(alpha_n, scale=1/beta_n)
num = quad(lambda theta: theta**-2 * post.pdf(theta), 0, np.inf)[0]   # numerador
den = quad(lambda theta: theta**-3 * post.pdf(theta), 0, np.inf)[0]   # denominador
print(round(num/den, 7))
#> 0.3870968
```
+ Queda, como en la hoja
$$\boxed{\hat\theta=\frac{12}{31}=0.3871}$$
:::

:::paso n Paso (b). Hipótesis
? escribir la afirmación en términos del parámetro.
+ El tiempo **medio** de la exponencial es $E[y\mid\theta]=1/\theta$. Al invertir se da vuelta la desigualdad
$$\frac1\theta<4\iff\theta>\frac14$$
+ Planteamos (en $H_1$ va lo que se quiere afirmar)
$$H_0:\theta\le0.25\qquad H_1:\theta>0.25$$
:::

:::paso a Paso (b). Odds a priori
? cuántas veces más probable era $H_1$ que $H_0$ **antes** de los datos.
+ Partimos de las probabilidades con la priori
$$\ap{\pi_i=\Pr(H_i)}\text{ con }\ap{f(\theta)},\qquad\text{odds a priori}=\frac{\pi_1}{\pi_0}$$
```r
pi.1 <- pgamma(1/4, shape = alpha, rate = beta, lower.tail = FALSE)   # cambia: H1 es theta > 1/4
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
c(pi.0, pi.1)
odds.priori
#> [1] 0.0001721156 0.9998278844
#> [1] 5809.048
```
```python
priori = stats.gamma(alpha, scale=1/beta)
pi_1 = priori.sf(1/4); pi_0 = 1 - pi_1   # sf es 1 - cdf
odds_priori = pi_1/pi_0
print(round(pi_0, 9), round(pi_1, 9))
print(round(odds_priori, 10))
#> 0.000172116 0.999827884
#> 5809.0475840356
```
:::

:::paso p Paso (b). Odds posterior
? lo mismo, **después** de los datos.
+ Partimos de las probabilidades con la posterior
$$\po{\alpha_i=\Pr(H_i\mid \y)}\text{ con }\po{f(\theta\mid \y)},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}$$
```r
alpha.1 <- pgamma(1/4, shape = alpha.n, rate = beta.n, lower.tail = FALSE)   # cambia: H1 es theta > 1/4
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
c(alpha.0, alpha.1)
odds.posterior
#> [1] 0.01340754 0.98659246
#> [1] 73.58491
```
```python
alpha_1 = post.sf(1/4); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(round(alpha_0, 9), round(alpha_1, 9))
print(round(odds_posterior, 7))
#> 0.013407538 0.986592462
#> 73.5849112
```
:::

:::paso n Paso (b). Factor de Bayes y decisión
? cuánto cambiaron los datos la creencia, y qué hipótesis se elige.
+ Partimos de la definición
$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
B <- odds.posterior/odds.priori
B
#> [1] 0.01266729
```
```python
B = odds_posterior/odds_priori
print(round(B, 8))
#> 0.01266729
```
+ Queda: odds a priori **5809**, odds posterior **73.58**, $B=$ **0.0127**.
+ **Decisión:** $H_1$, porque $\alpha_1=0.987$: **sí** se puede afirmar que el tiempo medio es inferior a 4 mil horas.
+ $B<1$ dice que los datos favorecen a $H_0$ (evidencia muy fuerte): a priori se estaba aún más seguro de $H_1$ y los datos moderaron esa creencia, sin darla vuelta.
+ **Al pie de la letra** (4 horas $=0.004$ miles de horas) sería $H_1:\theta>250$, con probabilidad posterior prácticamente 0: se elegiría $H_0$.
:::


### 22. Pregunta 22: lubricante y rendimiento

> **Enunciado**
>
> Se desea evaluar el efecto de un lubricante sobre el rendimiento de los automóviles. En una muestra aleatoria de veinte vehículos que usaron el lubricante, doce tuvieron un rendimiento por encima del promedio. Sea $\theta$ la proporción de vehículos que tienen un rendimiento por encima del promedio luego de usar el lubricante. Se asume que $\theta$ tiene distribución a priori beta(6, 10).
>
> **a.** Calcule el estimador para $\theta$ usando la función pérdida:
>
> $$L(\theta,a)=\theta^{-4}+a(a-2\theta)\theta^{-6}$$
>
> **b.** El fabricante afirma que la proporción de vehículos que usaron su lubricante y tienen un rendimiento por encima del promedio es superior al 70 %. Presentar las hipótesis, calcular el odds a priori, el odds posterior y el factor de Bayes.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Hipótesis y factor de Bayes @ \begin{gathered}\pi_i=\Pr(H_i)\text{ a priori},\quad\alpha_i=\Pr(H_i\mid y)\\ \text{odds a priori}=\frac{\pi_1}{\pi_0},\quad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}\\ B=\frac{\alpha_1\pi_0}{\alpha_0\pi_1}\end{gathered}
= Evidencia según B (a favor de H₁) @ \begin{gathered}{>}100\text{ extrema},\;\;30\text{–}100\text{ muy fuerte}\\ 10\text{–}30\text{ fuerte},\;\;3\text{–}10\text{ moderada}\\ 1\text{–}3\text{ débil},\;\;1\text{ ninguna}\\ B<1\text{ favorece a }H_0,\text{ con cortes }0.3,\,0.1,\,0.03,\,0.01\end{gathered}
Fundamental @ BI @ y\mid\theta @ n @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid y @ \alpha_n @ \beta_n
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

 # código del profesor (capítulo 4: integrales)
integrand <- function(theta) {theta*exp(-0.5*theta^2)}
integrate(integrand, lower = 2, upper = Inf)
```
```python
import numpy as np
from scipy import stats
from scipy.integrate import quad
# Ejemplo 20: Poisson con priori gamma
y = [0, 2, 0, 0, 0, 1, 0, 0, 0, 1]
n = len(y)
alpha, beta = 2, 1
alpha_n = alpha + sum(y)
beta_n = beta + n
print(sum(y), alpha_n, beta_n)
post = stats.gamma(alpha_n, scale=1/beta_n)       # scale = 1/tasa

# Ejemplo 20: prueba de hipótesis
pi_1 = stats.gamma.cdf(1, alpha, scale=1/beta); pi_0 = 1 - pi_1
odds_priori = pi_1/pi_0
print(pi_1.round(7), pi_0.round(7), odds_priori.round(6))
alpha_1 = post.cdf(1); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(alpha_1.round(7), alpha_0.round(8), odds_posterior.round(5))
print((odds_posterior/odds_priori).round(5))      # factor de Bayes

# Una integral numérica
print(round(quad(lambda t: t*np.exp(-0.5*t**2), 2, np.inf)[0], 7))
#> 4 6 11
#> 0.2642411 0.7357589 0.359141
#> 0.9624802 0.03751981 25.65258
#> 71.42763
#> 0.1353353
```
:::

> **💡 Pistas**
>
> - Igual que la 21: deriva respecto de a.
> - E[θ^(−k)] en una Beta es un cociente de funciones Beta.
> - La afirmación del fabricante es H₁.

**Solución**

**Variable:** $y$: vehículos con rendimiento por encima del promedio entre $n=20$, $y\in\{0,1,\dots,20\}$; se observó $y=12$. **Parámetro:** $\theta\in(0,1)$: proporción de esos vehículos.

:::paso f Paso (a). Dist. fundamental
? cómo se genera el número de vehículos.
+ Binomial con $n=20$
$$\fu{f(y\mid\theta)=\binom{20}{y}\theta^{y}(1-\theta)^{20-y}},\qquad y=0,1,\dots,20$$
:::

:::paso v Paso (a). F.V.
? lo que el dato dice de θ.
+ Reemplazamos $y=12$ y tachamos $\binom{20}{12}$
$$\ve{L(\theta\mid y)\propto\theta^{12}(1-\theta)^{8}}$$
:::

:::paso a Paso (a). Dist. a priori
? la beta(6, 10) sin su constante.
+ Queda el núcleo
$$\ap{f(\theta)\propto\theta^{6-1}(1-\theta)^{10-1}}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\theta\mid y)$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid y)}\propto\ve{\theta^{12}(1-\theta)^{8}}\;\ap{\theta^{5}(1-\theta)^{9}}$$
+ Sumamos exponentes: es el núcleo de una Beta
$$\po{f(\theta\mid y)\propto\theta^{17}(1-\theta)^{17}=\theta^{18-1}(1-\theta)^{18-1}}$$
```r
y <- 12                     # cambia: vehículos sobre el promedio
n <- 20                     # cambia: tamaño de la muestra
alpha <- 6                  # cambia: priori BE(6, 10)
beta <- 10                  # cambia
alpha.n <- alpha + y        # cambia: se suman los éxitos
beta.n <- beta + n - y      # cambia: se suman los fracasos
alpha.n
beta.n
#> [1] 18
#> [1] 18
```
```python
y = 12; n = 20
alpha = 6; beta = 10         # priori BE(6, 10)
alpha_n = alpha + y
beta_n = beta + n - y
print(alpha_n, beta_n)
#> 18 18
```
+ Queda
$$\boxed{\po{\theta\mid y\sim\mathcal{BE}(18,\;18)}}$$
:::

:::paso n Paso (a). Minimizar la pérdida esperada
? el $a$ que minimiza $\rho(a,y)$. No está en las diapositivas: se deduce.
+ Abrimos la pérdida
$$L(\theta,a)=\theta^{-4}+a^2\theta^{-6}-2a\,\theta^{-5}$$
+ Tomamos esperanza posterior; $a$ es constante
$$\rho(a,y)=E[\theta^{-4}\mid y]+a^2E[\theta^{-6}\mid y]-2a\,E[\theta^{-5}\mid y]$$
+ Derivamos respecto de $a$ e igualamos a cero; $\theta^{-4}$ desaparece
$$2a\,E[\theta^{-6}\mid y]-2\,E[\theta^{-5}\mid y]=0$$
+ Despejamos (la segunda derivada es positiva: es mínimo)
$$\hat\theta=\frac{E[\theta^{-5}\mid y]}{E[\theta^{-6}\mid y]}$$
:::

:::paso n Paso (a). Calcular las dos esperanzas
? potencias negativas de una Beta. No está en las diapositivas: se deduce.
+ Reemplazamos la $\mathcal{BE}(18,18)$; su constante está arriba y abajo y se cancela
$$\hat\theta=\frac{\int_0^1\theta^{17-5}(1-\theta)^{17}d\theta}{\int_0^1\theta^{17-6}(1-\theta)^{17}d\theta}=\frac{\int_0^1\theta^{13-1}(1-\theta)^{18-1}d\theta}{\int_0^1\theta^{12-1}(1-\theta)^{18-1}d\theta}$$
+ Cada integral es el núcleo de una Beta y vale el inverso de su constante
$$\int_0^1\theta^{a-1}(1-\theta)^{b-1}d\theta=\frac{\Gamma(a)\Gamma(b)}{\Gamma(a+b)}$$
+ Se cancela $\Gamma(18)$
$$\hat\theta=\frac{\Gamma(13)/\Gamma(31)}{\Gamma(12)/\Gamma(30)}=\frac{\Gamma(13)}{\Gamma(12)}\cdot\frac{\Gamma(30)}{\Gamma(31)}$$
+ Con $\Gamma(x+1)=x\,\Gamma(x)$: el primero es 12 y el segundo $1/30$
```r
integrand <- function(theta) {theta^(-5)*dbeta(theta, alpha.n, beta.n)}   # cambia: numerador
num <- integrate(integrand, lower = 0, upper = 1)$value                   # cambia: límites
integrand <- function(theta) {theta^(-6)*dbeta(theta, alpha.n, beta.n)}   # cambia: denominador
den <- integrate(integrand, lower = 0, upper = 1)$value                   # cambia: límites
num/den
#> [1] 0.4
```
```python
import numpy as np
from scipy import stats
from scipy.integrate import quad
post = stats.beta(alpha_n, beta_n)
num = quad(lambda theta: theta**-5 * post.pdf(theta), 0, 1)[0]   # numerador
den = quad(lambda theta: theta**-6 * post.pdf(theta), 0, 1)[0]   # denominador
print(round(num/den, 7))
#> 0.4
```
+ Queda
$$\boxed{\hat\theta=\frac{12}{30}=0.40}$$
:::

:::paso n Paso (b). Hipótesis
? escribir la afirmación en términos del parámetro.
+ Planteamos (en $H_1$ va lo que se quiere afirmar)
$$H_0:\theta\le0.7\qquad H_1:\theta>0.7$$
:::

:::paso a Paso (b). Odds a priori
? cuántas veces más probable era $H_1$ que $H_0$ **antes** de los datos.
+ Partimos de las probabilidades con la priori
$$\ap{\pi_i=\Pr(H_i)}\text{ con }\ap{f(\theta)},\qquad\text{odds a priori}=\frac{\pi_1}{\pi_0}$$
```r
pi.1 <- pbeta(0.7, shape1 = alpha, shape2 = beta, lower.tail = FALSE)   # cambia: Beta y H1 es theta > 0.7
pi.0 <- 1 - pi.1
odds.priori <- pi.1/pi.0
c(pi.0, pi.1)
odds.priori
#> [1] 0.996347479 0.003652521
#> [1] 0.003665911
```
```python
priori = stats.beta(alpha, beta)
pi_1 = priori.sf(0.7); pi_0 = 1 - pi_1   # sf es 1 - cdf
odds_priori = pi_1/pi_0
print(round(pi_0, 9), round(pi_1, 9))
print(round(odds_priori, 10))
#> 0.996347479 0.003652521
#> 0.0036659108
```
:::

:::paso p Paso (b). Odds posterior
? lo mismo, **después** de los datos.
+ Partimos de las probabilidades con la posterior
$$\po{\alpha_i=\Pr(H_i\mid y)}\text{ con }\po{f(\theta\mid y)},\qquad\text{odds posterior}=\frac{\alpha_1}{\alpha_0}$$
```r
alpha.1 <- pbeta(0.7, shape1 = alpha.n, shape2 = beta.n, lower.tail = FALSE)   # cambia: Beta y H1 es theta > 0.7
alpha.0 <- 1 - alpha.1
odds.posterior <- alpha.1/alpha.0
c(alpha.0, alpha.1)
odds.posterior
#> [1] 0.993581459 0.006418541
#> [1] 0.006460005
```
```python
alpha_1 = post.sf(0.7); alpha_0 = 1 - alpha_1
odds_posterior = alpha_1/alpha_0
print(round(alpha_0, 9), round(alpha_1, 9))
print(round(odds_posterior, 7))
#> 0.993581459 0.006418541
#> 0.00646
```
:::

:::paso n Paso (b). Factor de Bayes y decisión
? cuánto cambiaron los datos la creencia, y qué hipótesis se elige.
+ Partimos de la definición
$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$$
```r
B <- odds.posterior/odds.priori
B
#> [1] 1.762183
```
```python
B = odds_posterior/odds_priori
print(round(B, 8))
#> 1.76218276
```
+ Queda: odds a priori **0.00367**, odds posterior **0.00646**, $B=$ **1.762**.
+ **Decisión:** $H_0$, porque $\alpha_0=0.994$. Los datos favorecen un poco al fabricante (evidencia débil), pero su afirmación sigue siendo muy improbable: **no se sostiene**.
:::


### 23. Pregunta 23: repuestos defectuosos en un container

> **Enunciado**
>
> Un container con una gran cantidad de repuestos originales es recibido por cierto importador de la capital. El importador decide elegir al azar cinco de los repuestos, desde el container, para determinar si son defectuosos. Por experiencias previas, se considera que $\theta$, la proporción de artículos defectuosos en el container, tiene distribución a priori beta(1, 9). Obtener el intervalo de máxima densidad posterior del 95 % para $\theta$, si en la muestra no se obtuvieron repuestos defectuosos.

:::dist
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
Fundamental @ BI @ y\mid\theta @ n @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid y @ \alpha_n @ \beta_n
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
#> [0.1622986 1.1916803]
#> [0.126234 1.117443]
```
:::

> **💡 Pistas**
>
> - Con 0 defectuosos solo crece β.
> - Dibuja la densidad: ¿sube o baja?
> - Si siempre baja, el intervalo más corto empieza en 0.

**Solución**

**Variable:** $y$: repuestos defectuosos entre $n=5$, $y\in\{0,1,\dots,5\}$; se observó $y=0$. **Parámetro:** $\theta\in(0,1)$: proporción de defectuosos en el container.

:::paso f Paso 1. Dist. fundamental
? cómo se genera el número de defectuosos.
+ Binomial con $n=5$ (el container es grande: sacar 5 no cambia la proporción)
$$\fu{f(y\mid\theta)=\binom5y\theta^{y}(1-\theta)^{5-y}},\qquad y=0,1,\dots,5$$
:::

:::paso v Paso 2. F.V.
? lo que el dato dice de θ.
+ Reemplazamos $y=0$: $\theta^0=1$ y $\binom50=1$
$$\ve{L(\theta\mid y)=(1-\theta)^{5}}$$
:::

:::paso a Paso 3. Dist. a priori
? la beta(1, 9) sin su constante.
+ $\theta^{1-1}=1$, así que solo queda
$$\ap{f(\theta)\propto\theta^{1-1}(1-\theta)^{9-1}=(1-\theta)^{8}}$$
:::

:::paso p Paso 4. Dist. posterior
? $f(\theta\mid y)$.
+ Partimos de verosimilitud × priori y sumamos exponentes
$$\po{f(\theta\mid y)}\propto\ve{(1-\theta)^{5}}\;\ap{(1-\theta)^{8}}=(1-\theta)^{13}$$
+ Escribimos $\theta^{1-1}(1-\theta)^{14-1}$: es el núcleo de una Beta
```r
y <- 0                      # cambia: ningún defectuoso
n <- 5                      # cambia: tamaño de la muestra
alpha <- 1                  # cambia: priori BE(1, 9)
beta <- 9                   # cambia
alpha.n <- alpha + y        # cambia: se suman los defectuosos
beta.n <- beta + n - y      # cambia: se suman los buenos
alpha.n
beta.n
#> [1] 1
#> [1] 14
```
```python
y = 0; n = 5
alpha = 1; beta = 9         # priori BE(1, 9)
alpha_n = alpha + y
beta_n = beta + n - y
print(alpha_n, beta_n)
#> 1 14
```
+ Queda, con constante $\frac{\Gamma(15)}{\Gamma(1)\Gamma(14)}=14$
$$\boxed{\po{\theta\mid y\sim\mathcal{BE}(1,\;14)}}$$
$$\po{f(\theta\mid y)=14(1-\theta)^{13}}$$
:::

:::paso p Paso 5. HPD del 95 %
? los valores con mayor densidad que junten 95 %.
+ La densidad **solo baja**: los puntos más densos están pegados al 0
$$C=(0,\;c)$$
+ Pedimos 95 % de área; la primitiva de $14(1-\theta)^{13}$ es $-(1-\theta)^{14}$
$$\int_0^c14(1-\theta)^{13}d\theta=1-(1-c)^{14}=0.95$$
+ Despejamos
$$(1-c)^{14}=0.05\;\Rightarrow\;c=1-0.05^{1/14}=0.1926$$
```r
1 - 0.05^(1/14)
library(TeachingDemos)
hpd(qbeta, shape1 = alpha.n, shape2 = beta.n, conf = 0.95)   # cambia: qbeta y nivel
#> [1] 0.1926362
#> [1] 4.531582e-10 1.926362e-01
```
```python
from scipy import stats
print(round(1 - 0.05**(1/14), 7))
from scipy.optimize import minimize_scalar
def hpd(d, conf):   # el intervalo más corto que junta esa probabilidad
    largo = lambda p: d.ppf(p + conf) - d.ppf(p)
    p = minimize_scalar(largo, bounds=(0, 1 - conf), method='bounded', options={'xatol': 1e-12}).x
    return d.ppf([p, p + conf])
print(hpd(stats.beta(alpha_n, beta_n), 0.95))
#> 0.1926362
#> [2.46617764e-14 1.92636176e-01]
```
+ `hpd` busca el extremo izquierdo por aproximación: ese número tan chico es 0.
+ Queda, como en la hoja: **(0, 0.1926)**.
:::


### 24. Pregunta 24: exponencial desplazada con priori de Cauchy truncada

> **Enunciado**
>
> Suponga que $f(y\mid\theta)=\exp\{-(y-\theta)\}$ para $y\ge\theta$ y que la distribución a priori es:
>
> $$f(\theta)=\frac{2}{\pi(1+\theta^2)},\qquad\theta\ge0$$
>
> **a.** Obtener la distribución posterior, considerando que $y=5$.
>
> **b.** Obtener un intervalo de máxima densidad posterior del 92 % para $\theta$.

:::dist
= Teorema de Bayes @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\pr{f(y)}}
= Máxima densidad posterior (HPD) @ \begin{gathered}\Pr(\theta\in C\mid y)=1-\alpha\\ f(\theta\mid y)\text{ dentro de }C\ge f(\theta\mid y)\text{ fuera}\end{gathered}
= Fundamental (la del enunciado) @ \fu{f(y\mid\theta)=e^{-(y-\theta)}},\quad y\ge\theta
= A priori (la del enunciado) @ \ap{f(\theta)=\frac{2}{\pi(1+\theta^2)}},\quad\theta\ge0
```r
 # código del profesor (capítulo 4: integrales)
integrand <- function(theta) {theta*exp(-0.5*theta^2)}
integrate(integrand, lower = 2, upper = Inf)
```
```python
import numpy as np
from scipy.integrate import quad
# Una integral numérica
print(round(quad(lambda t: t*np.exp(-0.5*t**2), 2, np.inf)[0], 7))
#> 0.1353353
```
:::

> **💡 Pistas**
>
> - La condición y ≥ θ limita a θ por arriba.
> - La constante no sale a mano: usa integrate, como en el código del profesor.
> - Deriva el logaritmo de la posterior: verás si sube o baja.

**Solución**

**Variable:** $y\ge\theta$; $n=1$, $y=5$. **Parámetro:** $\theta\ge0$ y, como $\theta\le y$, después del dato $0\le\theta\le5$.

:::paso f Paso (a). Dist. fundamental
? cómo se genera el dato.
+ Exponencial que empieza en θ
$$\fu{f(y\mid\theta)=e^{-(y-\theta)}},\qquad y\ge\theta$$
:::

:::paso v Paso (a). F.V.
? lo que el dato dice de θ.
+ Reemplazamos $y=5$; la condición $y\ge\theta$ se lee ahora como $\theta\le5$
$$\ve{L(\theta\mid y)=e^{-(5-\theta)}=e^{\theta-5}},\qquad\theta\le5$$
:::

:::paso a Paso (a). Dist. a priori
? la del enunciado sin su constante.
+ Tachamos $2/\pi$ (no depende de θ)
$$\ap{f(\theta)\propto\frac{1}{1+\theta^2}},\qquad\theta\ge0$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\theta\mid y)$ con su constante.
+ Partimos de verosimilitud × priori; se cumplen las dos condiciones a la vez
$$\po{f(\theta\mid y)}\propto\ve{e^{\theta-5}}\;\ap{\frac{1}{1+\theta^2}},\qquad0\le\theta\le5$$
+ No es el núcleo de ninguna distribución conocida: se divide entre su área $K$
$$K=\int_0^5\frac{e^{\theta-5}}{1+\theta^2}\,d\theta$$
+ No tiene primitiva cerrada: se usa `integrate`, como en el código del profesor
```r
integrand <- function(theta) {exp(theta - 5)/(1 + theta^2)}   # cambia: el integrando
K <- integrate(integrand, lower = 0, upper = 5)$value         # cambia: límites
K
#> [1] 0.07553774
```
```python
import numpy as np
from scipy.integrate import quad
f = lambda theta: np.exp(theta - 5)/(1 + theta**2)   # el integrando
K = quad(f, 0, 5)[0]
print(round(K, 8))
#> 0.07553774
```
+ Queda
$$\boxed{\po{f(\theta\mid y)=\frac{1}{0.07554}\cdot\frac{e^{\theta-5}}{1+\theta^2}},\quad0\le\theta\le5}$$
:::

:::paso n Paso (b). Forma de la posterior
? saber dónde está la zona densa.
+ Derivamos el logaritmo (sube y baja donde lo hace la densidad)
$$\frac{d}{d\theta}\left[\theta-5-\log(1+\theta^2)\right]=1-\frac{2\theta}{1+\theta^2}$$
+ Sacamos común denominador
$$=\frac{1+\theta^2-2\theta}{1+\theta^2}=\frac{(\theta-1)^2}{1+\theta^2}\ge0$$
+ La posterior **siempre sube**: lo más denso está pegado a 5. Queda
$$C=(c,\;5)$$
:::

:::paso p Paso (b). HPD del 92 %
? $c$ tal que el área entre $c$ y 5 sea 0.92.
+ Condición
$$\int_c^5\po{\frac1K\cdot\frac{e^{\theta-5}}{1+\theta^2}}\,d\theta=0.92$$
+ No se despeja a mano: se busca el $c$ que la cumple
```r
area <- function(c) {integrate(integrand, lower = c, upper = 5)$value/K}   # cambia: área desde c
uniroot(function(c) area(c) - 0.92, c(0, 5), tol = 1e-10)$root             # nuevo: busca el c
#> [1] 0.7246464
```
```python
from scipy.optimize import brentq
area = lambda c: quad(f, c, 5)[0]/K                  # área desde c
print(round(brentq(lambda c: area(c) - 0.92, 0, 5), 7))   # busca el c
#> 0.7246464
```
+ Queda: **(0.725, 5)**.
:::


### 25. Pregunta 25: probabilidad posterior en la uniforme de ancho 1

> **Enunciado**
>
> Se tiene una muestra aleatoria $y_1,y_2,\cdots,y_n$ desde la distribución $\mathcal U\left(\theta-\tfrac12,\theta+\tfrac12\right)$. Considerando una distribución a priori no informativa $f(\theta)\propto1$, probar que la probabilidad posterior, de que $\theta$ se encuentre en el intervalo $C$, está dada por:
>
> $$(1+y_{(1)}-y_{(n)})^{-1}\int_C I_A(\theta)\,d\theta$$
>
> donde $y_{(1)}=\min\{y_i\}$, $y_{(n)}=\max\{y_i\}$, $A=\left(y_{(n)}-\tfrac12,\;y_{(1)}+\tfrac12\right)$ e $I$ es una función indicadora.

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

**Variable:** $y$, con $\theta-\tfrac12<y<\theta+\tfrac12$; $\y=(y_1,\dots,y_n)$, $y_{(1)}$ = mínimo, $y_{(n)}$ = máximo. **Parámetro:** $\theta\in\mathbb R$.

:::paso f Paso 1. Dist. fundamental
? cómo se genera **una** observación.
+ El ancho es $\left(\theta+\tfrac12\right)-\left(\theta-\tfrac12\right)=1$, así que la densidad vale 1 dentro del intervalo
$$\fu{f(y\mid\theta)=I\left(\theta-\tfrac12<y<\theta+\tfrac12\right)}$$
:::

:::paso v Paso 2. F.V.
? la información de toda la muestra.
+ El producto de indicadoras vale 1 solo si **todas** se cumplen
$$\ve{L(\theta\mid\y)=\prod_{i=1}^nI\left(\theta-\tfrac12<y_i<\theta+\tfrac12\right)}$$
+ Basta que lo cumplan el menor y el mayor
$$\ve{=I\left(\theta-\tfrac12<y_{(1)}\;\text{ y }\;y_{(n)}<\theta+\tfrac12\right)}$$
+ Despejamos θ de cada una: $\theta<y_{(1)}+\tfrac12$ y $\theta>y_{(n)}-\tfrac12$. Queda
$$\ve{L(\theta\mid\y)=I\left(y_{(n)}-\tfrac12<\theta<y_{(1)}+\tfrac12\right)=I_A(\theta)}$$
:::

:::paso a Paso 3. Dist. a priori
? la no informativa.
+ Es constante (y es impropia: hay que comprobar que la posterior integre 1)
$$\ap{f(\theta)\propto1},\qquad\theta\in\mathbb R$$
:::

:::paso p Paso 4. Dist. posterior
? $f(\theta\mid\y)$ con su constante.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid\y)}\propto\ve{I_A(\theta)}\cdot\ap{1}$$
+ El área es el largo de $A$
$$\int_{-\infty}^{\infty}I_A(\theta)\,d\theta=\left(y_{(1)}+\tfrac12\right)-\left(y_{(n)}-\tfrac12\right)=1+y_{(1)}-y_{(n)}$$
+ Es positiva y finita, porque los datos caben en un intervalo de ancho 1: la posterior es propia. Queda
$$\boxed{\po{f(\theta\mid\y)=(1+y_{(1)}-y_{(n)})^{-1}I_A(\theta)}}$$
:::

:::paso p Paso 5. La probabilidad de C
? integrar la posterior sobre $C$.
+ Definición
$$\Pr(\theta\in C\mid\y)=\int_C\po{f(\theta\mid\y)}\,d\theta$$
+ La constante no depende de θ y sale de la integral. Queda
$$\boxed{\Pr(\theta\in C\mid\y)=(1+y_{(1)}-y_{(n)})^{-1}\int_C I_A(\theta)\,d\theta}\;\;\blacksquare$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
y = np.array([4.8, 5.1, 5.4, 4.9])                  # datos inventados
th = np.linspace(4, 6, 200001)                      # rejilla de valores de theta
L = np.prod([stats.uniform.pdf(v, th - 0.5, 1) for v in y], axis=0)   # uniforme(theta - 1/2, theta + 1/2)
C = (th > 5) & (th < 5.2)                           # el intervalo C = (5, 5.2)
formula = (min(5.2, y.min() + 0.5) - max(5, y.max() - 0.5)) / (1 + y.min() - y.max())
print(round(L[C].sum() / L.sum(), 3), round(formula, 3))   # verosimilitud x 1 normalizada, y la fórmula
#> 0.5 0.5
```


### 26. Pregunta 26: Dirichlet: estimador y riesgo de Bayes

> **Enunciado**
>
> Suponga que $\underline{y}=(y_1,\cdots,y_k)$ tiene distribución multinomial$(n,\underline\theta)$ y que $\underline\theta$ tiene distribución a priori Dirichlet$(\underline\alpha)$ donde $\underline\alpha=(\alpha_1,\cdots,\alpha_k)$.
>
> **a.** Hallar el estimador de $\underline\theta$ bajo la función pérdida: $L(\underline\theta,\underline a)=\sum_{i=1}^k(\theta_i-a_i)^2$.
>
> **b.** Hallar el riesgo de Bayes asociado al estimador de $\underline\theta$ bajo la función pérdida anterior.

:::dist
= Pérdida esperada posterior @ \rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
= Regla de decisión y riesgo de Bayes @ \begin{gathered}d(y)=\text{la } a \text{ que minimiza }\rho(a,y)\\ RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy\end{gathered}
Fundamental @ M @ \underline{y}\mid\underline{\theta} @ n
A priori @ D @ \underline{\theta} @ \alpha_j
Posterior @ D @ \underline{\theta}\mid\underline{y} @ \alpha_j^*
= Media y varianza de la Dirichlet (Gelman), con α₀ = Σ αⱼ @ \begin{gathered}E[\theta_j]=\frac{\alpha_j}{\alpha_0}\\ Var(\theta_j)=\frac{\alpha_j(\alpha_0-\alpha_j)}{\alpha_0^2(\alpha_0+1)}\end{gathered}
```r
 # código del profesor (Ejemplo 17, capítulo 3)
 # Pregunta 1: Parametros de la distribucion posterior

y1 <- 660
y2 <- 581
y3 <- 329
alpha.1 <- 2
alpha.2 <- 2
alpha.3 <- 2

alpha.post.1 <- alpha.1 + y1
alpha.post.2 <- alpha.2 + y2
alpha.post.3 <- alpha.3 + y3

alpha.post.1
alpha.post.2
alpha.post.3
```
```python
import numpy as np
# Ejemplo 17: multinomial con priori Dirichlet
y = np.array([660, 581, 329])
alpha = np.array([2, 2, 2])
alpha_post = alpha + y
print(alpha_post)
#> [662 583 331]
```
:::

> **💡 Pistas**
>
> - La pérdida es una suma: se deriva respecto de cada aᵢ por separado.
> - Con el estimador puesto, ρ es la suma de las varianzas posteriores.
> - Para el riesgo no hace falta la marginal de y: usa que el promedio de E[· | y] sobre y es la esperanza a priori.

**Solución**

**Variable:** $\y=(y_1,\dots,y_k)$: conteos por categoría, $y_i\in\{0,1,\dots,n\}$ con $\sum y_i=n$. **Parámetro:** $\underline\theta=(\theta_1,\dots,\theta_k)$, $\theta_i>0$, $\sum\theta_i=1$. Se escribe $\alpha_0=\sum\alpha_i$.

:::paso f Paso (a). Dist. fundamental
? cómo se reparten las $n$ observaciones.
+ Multinomial
$$\fu{f(\y\mid\underline\theta)=\frac{n!}{y_1!\cdots y_k!}\prod_{i=1}^k\theta_i^{y_i}}$$
:::

:::paso v Paso (a). F.V.
? solo lo que tiene $\underline\theta$.
+ El coeficiente multinomial no depende de $\underline\theta$: se tacha
$$\ve{L(\underline\theta\mid\y)\propto\prod_{i=1}^k\theta_i^{y_i}}$$
:::

:::paso a Paso (a). Dist. a priori
? la Dirichlet sin su constante.
+ Queda el núcleo
$$\ap{f(\underline\theta)\propto\prod_{i=1}^k\theta_i^{\alpha_i-1}}$$
:::

:::paso p Paso (a). Dist. posterior
? $f(\underline\theta\mid\y)$.
+ Partimos de verosimilitud × priori y sumamos los exponentes de cada $\theta_i$
$$\po{f(\underline\theta\mid\y)}\propto\ve{\prod_{i=1}^k\theta_i^{y_i}}\;\ap{\prod_{i=1}^k\theta_i^{\alpha_i-1}}=\prod_{i=1}^k\theta_i^{(\alpha_i+y_i)-1}$$
+ Es el núcleo de una Dirichlet con $\alpha_i^*=\alpha_i+y_i$. Queda
$$\boxed{\po{\underline\theta\mid\y\sim D(\alpha_1+y_1,\dots,\alpha_k+y_k)}}$$
+ La suma de sus parámetros **no depende de la muestra**
$$\alpha_0^*=\sum(\alpha_i+y_i)=\alpha_0+n$$
:::

:::paso n Paso (a). El estimador
? el vector $\underline a$ que minimiza $\rho(\underline a,\y)$. No está en las diapositivas: se deduce.
+ La esperanza de una suma es la suma de esperanzas
$$\rho(\underline a,\y)=\sum_{i=1}^kE[(\theta_i-a_i)^2\mid\y]$$
+ Derivamos respecto de $a_i$: solo su término tiene $a_i$
$$\frac{\partial\rho}{\partial a_i}=-2\,E[\theta_i-a_i\mid\y]=0$$
+ Despejamos (la segunda derivada es $2>0$: es mínimo)
$$a_i=\po{E[\theta_i\mid\y]}$$
+ Reemplazamos la media de la Dirichlet, $\alpha_i^*/\alpha_0^*$. Queda
$$\boxed{\hat\theta_i=\frac{\alpha_i+y_i}{\alpha_0+n}},\qquad i=1,\dots,k$$
:::

:::paso r Paso (b). La pérdida esperada con ese estimador
? $\rho(\hat{\underline\theta},\y)$. No está en las diapositivas: se deduce.
+ Con $a_i$ igual a la media posterior, cada término es una varianza
$$\rho(\hat{\underline\theta},\y)=\sum_{i=1}^k\po{Var(\theta_i\mid\y)}$$
+ La varianza de la Dirichlet, escrita con $m_i=\alpha_i^*/\alpha_0^*$
$$\po{Var(\theta_i\mid\y)}=\frac{\alpha_i^*(\alpha_0^*-\alpha_i^*)}{(\alpha_0^*)^2(\alpha_0^*+1)}=\frac{m_i(1-m_i)}{\alpha_0^*+1}$$
+ Por otro lado, $E[\theta_i^2]=Var+m_i^2$, así que
$$E[\theta_i(1-\theta_i)\mid\y]=m_i-m_i^2-Var(\theta_i\mid\y)$$
+ Reemplazamos $m_i(1-m_i)=(\alpha_0^*+1)\,Var$
$$E[\theta_i(1-\theta_i)\mid\y]=(\alpha_0^*+1)Var-Var=\alpha_0^*\,Var(\theta_i\mid\y)$$
+ Despejamos con $\alpha_0^*=\alpha_0+n$. Queda
$$\po{Var(\theta_i\mid\y)=\frac{E[\theta_i(1-\theta_i)\mid\y]}{\alpha_0+n}}$$
:::

:::paso r Paso (b). Riesgo de Bayes
? promediar $\rho$ sobre todas las muestras.
+ Partimos de la definición; $\alpha_0+n$ es constante y sale
$$RB=E_{\y}\left[\sum_{i=1}^kVar(\theta_i\mid\y)\right]=\frac{1}{\alpha_0+n}\sum_{i=1}^kE_{\y}\big[E[\theta_i(1-\theta_i)\mid\y]\big]$$
+ Al promediar la posterior sobre $\y$ se vuelve a la priori, porque $\sum_{\y}\po{f(\underline\theta\mid\y)}\,\pr{f(\y)}=\ap{f(\underline\theta)}$
$$E_{\y}\big[E[\theta_i(1-\theta_i)\mid\y]\big]=\ap{E[\theta_i(1-\theta_i)]}$$
+ El mismo resultado del paso anterior, ahora con la priori ($\alpha_0$ en vez de $\alpha_0^*$)
$$\ap{E[\theta_i(1-\theta_i)]}=\alpha_0\,Var(\theta_i)=\frac{\alpha_i(\alpha_0-\alpha_i)}{\alpha_0(\alpha_0+1)}$$
+ Sumamos en $i$
$$\sum_{i=1}^k\alpha_i(\alpha_0-\alpha_i)=\alpha_0^2-\sum_{i=1}^k\alpha_i^2$$
+ Queda
$$\boxed{RB=\frac{\alpha_0^2-\sum\alpha_i^2}{\alpha_0(\alpha_0+1)(\alpha_0+n)}}$$
+ Al crecer $n$ el riesgo baja: más datos, menos error.
:::

:::paso n Comprobación con un caso chico
? sumar $\rho\,f(\y)$ sobre todas las muestras con $k=3$, $\underline\alpha=(1,2,3)$ y $n=4$.
```r
alpha <- c(1, 2, 3)
n <- 4
a0 <- sum(alpha)
m <- expand.grid(y1 = 0:n, y2 = 0:n)
m <- m[m$y1 + m$y2 <= n, ]
m <- cbind(m, y3 = n - m$y1 - m$y2)               # las 15 muestras posibles
rb <- 0
for (i in 1:nrow(m)) {
  y <- as.numeric(m[i, ])
  fy <- factorial(n)/prod(factorial(y)) * gamma(a0)/gamma(a0 + n) * prod(gamma(alpha + y)/gamma(alpha))
  alpha.post <- alpha + y                         # posterior, como en el código del profesor
  s <- sum(alpha.post)
  rb <- rb + fy*sum(alpha.post*(s - alpha.post))/(s^2*(s + 1))
}
rb
(a0^2 - sum(alpha^2))/(a0*(a0 + 1)*(a0 + n))
#> [1] 0.05238095
#> [1] 0.05238095
```
```python
import numpy as np
from itertools import product
from math import factorial, gamma, prod
alpha = np.array([1, 2, 3])
n = 4
a0 = alpha.sum()
rb = 0
for y1, y2 in product(range(n + 1), repeat=2):
    if y1 + y2 > n: continue
    y = [y1, y2, n - y1 - y2]                        # una de las 15 muestras posibles
    fy = factorial(n)/prod(map(factorial, y)) * gamma(a0)/gamma(a0 + n) * prod(gamma(a + b)/gamma(a) for a, b in zip(alpha, y))
    post = alpha + y
    s = post.sum()
    rb += fy*(post*(s - post)).sum()/(s**2*(s + 1))
print(round(rb, 8))
print(round((a0**2 - (alpha**2).sum())/(a0*(a0 + 1)*(a0 + n)), 8))
#> 0.05238095
#> 0.05238095
```
+ Los dos números coinciden.
+ Si «riesgo» se entendiera como en la pregunta 5 (solo la muestra observada), sería $\sum\hat\theta_i(1-\hat\theta_i)/(\alpha_0+n+1)$.
:::

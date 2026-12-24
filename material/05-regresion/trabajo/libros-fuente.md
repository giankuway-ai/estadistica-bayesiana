# Libros · Capítulo 5: Regresión bayesiana

## Cómo usar este complemento

### Qué trae y qué se dejó fuera

Ejercicios de los capítulos 4 y 14 de Gelman y del capítulo 6 de Lee, con las etapas del profesor y su código (`blinreg` y `blinregpred`, de LearnBayes) cuando el problema trae datos.

| Si quieres practicar | Ve a |
|---|---|
| Deducir la posterior de la regresión | estimador y matriz, varianza, cuándo es propia, predictiva |
| Regresión con datos | radón, peso y edad de recién nacidos, metabolismo de perros |
| Priori informativa | priori como datos adicionales, lasso |
| Comparar grupos | bacterias, abono en bloques |
| Correlación | ranas, tres grupos de niños |

**No se incluyen** los que piden datos o ejemplos de otros capítulos del libro (Gelman 14.2, 14.5, 14.10 y 14.14; Lee 6.14) ni los de series para la correlación exacta (Lee 6.4 a 6.9).

Notación del curso: $k$ variables explicativas más el intercepto, así que $X$ tiene $k+1$ columnas.

Lo que no está en el libro lleva la marca **(añadido)**.

## La posterior, deducida

### Estimador de β y su matriz

> **Enunciado** {G14.3}
>
> En la regresión normal con priori no informativa, deducir $\hat{\boldsymbol\beta}$ y $V_\beta$ de la posterior de $\boldsymbol\beta$ dado $\sigma^2$.

:::dist
Fundamental @ N @ y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac1{\sigma^2}}
:::

**Solución**

:::paso v Paso 1. Exponente de la F.V.
? desarrollar la suma de cuadrados.
$$(\y-X\boldsymbol\beta)^T(\y-X\boldsymbol\beta)=\boldsymbol\beta^TX^TX\boldsymbol\beta-2\boldsymbol\beta^TX^T\y+\y^T\y$$
:::

:::paso p Paso 2. Comparar con una normal
? el exponente de $\mathcal N(\hat{\boldsymbol\beta},\sigma^2V_\beta)$, por $-2\sigma^2$, es
$$\boldsymbol\beta^TV_\beta^{-1}\boldsymbol\beta-2\boldsymbol\beta^TV_\beta^{-1}\hat{\boldsymbol\beta}+\text{cte.}$$
+ Término cuadrático: $V_\beta^{-1}=X^TX$
+ Término lineal: $V_\beta^{-1}\hat{\boldsymbol\beta}=X^T\y$
$$\boxed{\begin{gathered}V_\beta=(X^TX)^{-1},\quad\hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\y\\\po{\boldsymbol\beta\mid\sigma^2,\y\sim\mathcal N(\hat{\boldsymbol\beta},\,\sigma^2V_\beta)}\end{gathered}}$$
:::

### Varianza residual

> **Enunciado** {G14.4}
>
> Deducir la fórmula de $s^2$ en la posterior de $\sigma^2$.

> **Continuación** {L6.11}: con una sola variable, demostrar que la suma de cuadrados residual $S_{yy}-\frac{S_{xy}^2}{S_{xx}}$ es $\sum(y_i-a-b(x_i-\bar x))^2$.

:::dist
= Posterior de la varianza @ \po{f(\sigma^2\mid\y)}=\frac{\po{f(\boldsymbol\beta,\sigma^2\mid\y)}}{\po{f(\boldsymbol\beta\mid\sigma^2,\y)}}
:::

**Solución**

:::paso p Paso 1. Dividir
? evaluar el cociente en $\boldsymbol\beta=\hat{\boldsymbol\beta}$: el resultado no depende de $\boldsymbol\beta$.
+ Arriba: $(\sigma^2)^{-\frac n2-1}\exp\left\{-\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{2\sigma^2}\right\}$
+ Abajo: la normal en su centro vale $\propto(\sigma^2)^{-\frac{k+1}2}$
$$\po{f(\sigma^2\mid\y)}\propto(\sigma^2)^{-\left(\frac{n-k-1}2+1\right)}\exp\left\{-\tfrac{(n-k-1)s^2}{2\sigma^2}\right\}$$
$$\boxed{\begin{gathered}s^2=\frac{(\y-X\hat{\boldsymbol\beta})^T(\y-X\hat{\boldsymbol\beta})}{n-k-1}\\\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(n-k-1,\,s^2)}\end{gathered}}$$
:::

:::paso n Paso 2. Una variable
? con $a=\bar y$ y $b=\frac{S_{xy}}{S_{xx}}$, desarrollar el cuadrado.
$$\sum[(y_i-\bar y)-b(x_i-\bar x)]^2=S_{yy}-2b\,S_{xy}+b^2S_{xx}$$
+ Reemplazamos $b$: $-2\frac{S_{xy}^2}{S_{xx}}+\frac{S_{xy}^2}{S_{xx}}$
$$\boxed{=S_{yy}-\frac{S_{xy}^2}{S_{xx}}}$$
:::

### ¿Cuándo es propia la posterior?

> **Enunciado** {G14.6}
>
> Deducir las condiciones para que la posterior de la regresión, con priori $f(\boldsymbol\beta,\sigma^2)\propto\frac1{\sigma^2}$, sea propia.

**Solución**

:::paso p Demostración
? integrar en dos partes y pedir que las dos sean finitas.
+ **En $\boldsymbol\beta$:** $\exp\{-\frac1{2\sigma^2}(\boldsymbol\beta-\hat{\boldsymbol\beta})^TX^TX(\boldsymbol\beta-\hat{\boldsymbol\beta})\}$ es integrable si $X^TX$ es definida positiva
$$\boxed{\text{1. rango}(X)=k+1}$$
+ Si no, hay una dirección en la que el exponente no cambia, y la integral es infinita
+ **En $\sigma^2$:** queda $(\sigma^2)^{-\left(\frac{n-k-1}2+1\right)}e^{-(n-k-1)s^2/2\sigma^2}$. En $\infty$ converge solo si $n-k-1>0$; en 0, si $s^2>0$
$$\boxed{\text{2. }n>k+1\qquad\text{3. los datos no caen exactos en el plano}}$$
:::

**Qué significa:** hacen falta más datos que coeficientes y que ninguna columna de $X$ sea combinación de otras.

### La predictiva es normal si σ es conocida

> **Enunciado** {G14.7}
>
> Demostrar que $\tilde{\underline y}\mid\sigma^2,\y$ es normal, y hallar su media y su varianza.

:::dist
Fundamental @ N @ \tilde y\mid\boldsymbol\beta,\sigma^2 @ \tilde{\mathbf x}\boldsymbol\beta @ \sigma^2
:::

**Solución**

:::paso r Demostración
? partir de la conjunta de $(\tilde{\underline y},\boldsymbol\beta)$.
$$\pr{f(\tilde{\underline y},\boldsymbol\beta\mid\sigma^2,\y)}=\fu{\mathcal N(\tilde{\underline y}\mid\tilde X\boldsymbol\beta,\sigma^2I)}\cdot\po{\mathcal N(\boldsymbol\beta\mid\hat{\boldsymbol\beta},\sigma^2V_\beta)}$$
+ El exponente es cuadrático en $(\tilde{\underline y},\boldsymbol\beta)$: la conjunta es normal, y también su marginal
+ Media: $E[E(\tilde{\underline y}\mid\boldsymbol\beta)]=E(\tilde X\boldsymbol\beta)=\tilde X\hat{\boldsymbol\beta}$
+ Varianza: $E(\sigma^2I)+V(\tilde X\boldsymbol\beta)=\sigma^2I+\sigma^2\tilde XV_\beta\tilde X^T$
$$\boxed{\pr{\tilde{\underline y}\mid\sigma^2,\y\sim\mathcal N\left(\tilde X\hat{\boldsymbol\beta},\;\sigma^2(I+\tilde XV_\beta\tilde X^T)\right)}}$$
:::

**Qué significa:** $I$ es la variación entre individuos; $\tilde XV_\beta\tilde X^T$, la duda sobre los coeficientes. Integrando $\sigma^2$ sale una t con $n-k-1$ grados.

### Una variable, con las fórmulas de matrices

> **Enunciado** {L6.18}
>
> Escribir la regresión simple $y_i=\beta_0+\beta_1x_i+\varepsilon_i$ con la matriz $X$ y hallar la posterior de $(\beta_0,\beta_1)$.

:::dist
= Posterior de los coeficientes @ \po{\boldsymbol\beta\mid\sigma^2,\y\sim\mathcal N\left((X^TX)^{-1}X^T\y,\;\sigma^2(X^TX)^{-1}\right)}
:::

**Solución**

:::paso n Paso 1. Matrices
? $X$ tiene una columna de unos y otra con las $x_i$. Sea $S_{xx}=\sum(x_i-\bar x)^2$.
$$X^TX=\begin{pmatrix}n&\sum x_i\\\sum x_i&\sum x_i^2\end{pmatrix},\qquad\det=n\,S_{xx}$$
$$(X^TX)^{-1}=\frac1{nS_{xx}}\begin{pmatrix}\sum x_i^2&-\sum x_i\\-\sum x_i&n\end{pmatrix}$$
:::

:::paso p Paso 2. Posterior
? multiplicar por $X^T\y=(\sum y_i,\sum x_iy_i)^T$.
$$\hat\beta_1=\frac{n\sum x_iy_i-\sum x_i\sum y_i}{nS_{xx}}=\frac{S_{xy}}{S_{xx}},\qquad\hat\beta_0=\bar y-\hat\beta_1\bar x$$
$$\boxed{\po{\beta_1\mid\sigma^2,\y\sim\mathcal N\left(\frac{S_{xy}}{S_{xx}},\,\frac{\sigma^2}{S_{xx}}\right)}}$$
+ Sin $\sigma^2$: una t con $n-2$ grados y $s^2$ en su lugar
:::

### La matriz que «invierte» a X

> **Enunciado** {L6.17}
>
> Sea $X^+=(X^TX)^{-1}X^T$. Demostrar que: **a.** $XX^+X=X$; **b.** $X^+XX^+=X^+$; **c.** $XX^+$ es simétrica; **d.** $X^+X$ es simétrica.

**Solución**

:::paso n Demostración
? empezar por $X^+X$.
$$X^+X=(X^TX)^{-1}X^TX=I$$
+ **a.** $X(X^+X)=XI=X$. **b.** $(X^+X)X^+=IX^+=X^+$. **d.** $I$ es simétrica
+ **c.** $XX^+=X(X^TX)^{-1}X^T$, y su traspuesta es ella misma porque $(X^TX)^{-1}$ es simétrica
$$\boxed{\hat{\boldsymbol\beta}=X^+\y,\qquad\hat{\underline y}=XX^+\y}$$
:::

**Qué significa:** $X$ no es cuadrada y no tiene inversa; $X^+$ hace ese papel. $XX^+$ proyecta los datos sobre el plano ajustado.

### Regresión cuadrática con puntos igualmente espaciados

> **Enunciado** {L6.12}
>
> $y_i\sim\mathcal N(\alpha+\beta u_i+\gamma v_i,\,\sigma^2)$ para $i=-m,\dots,m$, con $u_i=i$ y $v_i=i^2-c$, donde $c$ se elige para que $\sum v_i=0$. Con priori $\propto\frac1{\sigma^2}$, hallar la posterior de $\alpha$.

:::dist
Fundamental @ N @ y_i\mid\alpha,\beta,\gamma,\sigma^2 @ \alpha+\beta u_i+\gamma v_i @ \sigma^2
:::

**Solución**

:::paso n Paso 1. Columnas ortogonales
? las sumas cruzadas.
+ $\sum u_i=0$ y $\sum u_iv_i=\sum i^3-c\sum i=0$, por simetría. $\sum v_i=0$ con $c=\frac{m(m+1)}3$
+ $X^TX$ es diagonal: $\text{diag}(n,S_{uu},S_{vv})$, con $n=2m+1$
:::

:::paso p Paso 2. Posterior
? con matriz diagonal, los coeficientes se separan.
$$\sum(y_i-\cdots)^2=S_{ee}+n(\alpha-\bar y)^2+S_{uu}(\beta-\hat\beta)^2+S_{vv}(\gamma-\hat\gamma)^2$$
$$S_{ee}=S_{yy}-\frac{S_{uy}^2}{S_{uu}}-\frac{S_{vy}^2}{S_{vv}}$$
+ Integramos $\beta$, $\gamma$ y después $\sigma^2$. Con $s^2=\frac{S_{ee}}{n-3}$
$$\boxed{\po{\frac{\alpha-\bar y}{s/\sqrt n}\,\Big|\,\y\sim\mathcal T_{n-3}}}$$
:::

## Regresión con datos

### Radón en casas de Minnesota

> **Enunciado** {G14.1}
>
> La tabla de Gelman (p. 195) da el radón en 41 casas de tres condados, medido en el sótano o en el primer piso.
>
> **a.** Ajustar una regresión al logaritmo del radón con indicadoras del condado y de si se midió en el primer piso.
>
> **b.** Hallar la predictiva y un intervalo del 95 % para otra casa de Blue Earth, en la escala original.

:::dist
Fundamental @ N @ \log y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
= Priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac1{\sigma^2}}
:::

> **💡 Pistas**
>
> - Sin intercepto, con una columna por condado, cada coeficiente es la media del condado en el sótano.
> - En **b** no se sabe si la medición será en el sótano: esa probabilidad también tiene posterior.

**Solución**

:::paso p Paso 1 (a). Posterior
? la del curso, con $n=41$ y 4 columnas: $n-4=37$ grados.
$$\po{\sigma^2\mid\y\sim\chi^2\text{-inv}(37,s^2)},\qquad\po{\boldsymbol\beta\mid\sigma^2,\y\sim\mathcal N(\hat{\boldsymbol\beta},\sigma^2V_\beta)}$$
+ $e^{\beta}$ es la mediana del radón en la escala original
+ En el sótano: Blue Earth ⟦t[1,2]|1⟧, Clay ⟦t[2,2]|1⟧, Goodhue ⟦t[3,2]|1⟧ pCi/L
+ Primer piso: multiplica por ⟦t[4,2]|2⟧, con intervalo del 95 % (⟦t[4,1]|2⟧, ⟦t[4,3]|2⟧)
:::

:::paso r Paso 2 (b). Predictiva
? tres sorteos seguidos.
+ En Blue Earth, 12 de 14 fueron en el sótano: con priori uniforme, $\po{p\mid\y\sim\mathcal{BE}(13,3)}$
+ Sortear sótano o primer piso, luego $\log\tilde y$ de la normal, y tomar exponencial
$$\boxed{\pr{\tilde y:\;\text{mediana }⟦q[2]|1⟧,\;95\%:\;(⟦q[1]|1⟧,\;⟦q[3]|1⟧)}}$$
:::

⚠️ **El solucionario usa beta(3, 13)** para la proporción de casas medidas en el sótano, y es al revés: hubo 12 de 14. Por eso obtiene una mediana menor, 5.1.

**Qué significa:** los condados se parecen mucho. El primer piso tiende a tener menos radón, pero el intervalo contiene al 1. Una casa sola puede tener desde muy poco hasta más de 25 pCi/L.

```r
library(LearnBayes)
y <- c(5.0, 13.0, 7.2, 6.8, 12.8, 5.8, 9.5, 6.0, 3.8, 14.3, 1.8, 6.9, 4.7, 9.5,
       0.9, 12.9, 2.6, 3.5, 26.6, 1.5, 13.0, 8.8, 19.5, 2.5, 9.0, 13.1, 3.6, 6.9,
       14.3, 6.9, 7.6, 9.8, 2.6, 43.5, 4.9, 3.5, 4.8, 5.6, 3.5, 3.9, 6.7)
condado <- rep(1:3, c(14, 14, 13))
piso1 <- rep(0, 41)
piso1[c(6, 10, 15, 18, 24, 28, 30, 32)] <- 1
X <- cbind(BlueEarth = condado == 1, Clay = condado == 2, Goodhue = condado == 3, piso1)
set.seed(500)
theta <- blinreg(log(y), X, 50000)
t <- t(apply(exp(theta$beta), 2, quantile, c(0.025, 0.5, 0.975)))
round(t, 2)
quantile(theta$sigma, c(0.025, 0.5, 0.975))
p <- rbeta(50000, 13, 3)
sotano <- rbinom(50000, 1, p)
media <- theta$beta[, 1] + (1 - sotano)*theta$beta[, 4]
q <- quantile(exp(rnorm(50000, media, theta$sigma)), c(0.025, 0.5, 0.975))
q
```
```python
import numpy as np
def blinreg(y, X, m, rng):   # la misma simulación que LearnBayes
    V = np.linalg.inv(X.T @ X); b = V @ X.T @ y
    gl = len(y) - X.shape[1]
    sigma = np.sqrt(((y - X @ b)**2).sum()/rng.chisquare(gl, m))
    return b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, m), sigma
y = np.array([5.0, 13.0, 7.2, 6.8, 12.8, 5.8, 9.5, 6.0, 3.8, 14.3, 1.8, 6.9, 4.7, 9.5,
              0.9, 12.9, 2.6, 3.5, 26.6, 1.5, 13.0, 8.8, 19.5, 2.5, 9.0, 13.1, 3.6, 6.9,
              14.3, 6.9, 7.6, 9.8, 2.6, 43.5, 4.9, 3.5, 4.8, 5.6, 3.5, 3.9, 6.7])
condado = np.repeat([0, 1, 2], [14, 14, 13])        # Blue Earth, Clay, Goodhue
piso1 = np.zeros(41); piso1[np.array([6, 10, 15, 18, 24, 28, 30, 32]) - 1] = 1
X = np.column_stack([np.eye(3)[condado], piso1])
rng = np.random.default_rng(500)
beta, sigma = blinreg(np.log(y), X, 50000, rng)
c = [0.025, 0.5, 0.975]
print(np.quantile(np.exp(beta), c, axis=0).T.round(2))
print(np.quantile(sigma, c).round(5))
sotano = rng.binomial(1, rng.beta(13, 3, 50000))
media = beta[:, 0] + (1 - sotano)*beta[:, 3]
print(np.quantile(np.exp(rng.normal(media, sigma)), c).round(4))
```

### Edad y peso de recién nacidas

> **Enunciado** {L6.10}
>
> Edad gestacional (semanas) y peso (g) de 12 niñas: (40, 3317), (36, 2729), (40, 2935), (38, 2754), (42, 3210), (39, 2817), (40, 3126), (37, 2539), (36, 2412), (38, 2991), (39, 2875), (40, 3231). Para un peso de 3000 g, dar un intervalo del 90 % para la edad de **una** niña y otro para la edad **media**.

:::dist
Fundamental @ N @ y_i\mid\beta_0,\beta_1,\sigma^2 @ \beta_0+\beta_1x_i @ \sigma^2
= Priori no informativa @ \ap{f(\boldsymbol\beta,\sigma^2)\propto\frac1{\sigma^2}}
~ La respuesta $y$ es la edad y $x$ es el peso, al revés de lo usual.
:::

**Solución**

:::paso p Paso 1. Ajuste
? $\hat\beta_1=\frac{S_{xy}}{S_{xx}}$ y $s^2$ con $n-2=10$ grados.
+ $\hat\beta_1=⟦coef(m)[2]|6⟧$ semanas por gramo y $s^2=⟦summary(m)$sigma^2|3⟧$
+ En 3000 g: $\hat\beta_0+3000\,\hat\beta_1=⟦e[1]|2⟧$
:::

:::paso p Paso 2. Edad media
? la posterior de $\beta_0+3000\,\beta_1$.
$$⟦e[1]|2⟧\pm1.812\,s\sqrt{\tfrac1{12}+\tfrac{(3000-\bar x)^2}{S_{xx}}}\;\Rightarrow\;\boxed{\po{(⟦e[2]|2⟧,\;⟦e[3]|2⟧)}}$$
:::

:::paso r Paso 3. Una niña
? sumar 1 dentro de la raíz, por la variación individual.
$$\boxed{\pr{(⟦p[2]|2⟧,\;⟦p[3]|2⟧)}}$$
:::

El solucionario da (38.68, 39.80) y (37.31, 41.17). El código simula lo mismo con las funciones del profesor.

```r
library(LearnBayes)
edad <- c(40, 36, 40, 38, 42, 39, 40, 37, 36, 38, 39, 40)
peso <- c(3317, 2729, 2935, 2754, 3210, 2817, 3126, 2539, 2412, 2991, 2875, 3231)
m <- lm(edad ~ peso, x = TRUE, y = TRUE)
e <- predict(m, data.frame(peso = 3000), interval = "confidence", level = 0.90)
p <- predict(m, data.frame(peso = 3000), interval = "prediction", level = 0.90)
rbind(media = e, una = p)
set.seed(500)
theta <- blinreg(m$y, m$x, 50000)
x0 <- rbind(c(1, 3000))
quantile(blinregexpected(x0, theta), c(0.05, 0.95))
quantile(blinregpred(x0, theta), c(0.05, 0.95))
```
```python
import numpy as np
from scipy import stats
def blinreg(y, X, m, rng):   # la misma simulación que LearnBayes
    V = np.linalg.inv(X.T @ X); b = V @ X.T @ y
    gl = len(y) - X.shape[1]
    sigma = np.sqrt(((y - X @ b)**2).sum()/rng.chisquare(gl, m))
    return b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, m), sigma
edad = np.array([40, 36, 40, 38, 42, 39, 40, 37, 36, 38, 39, 40])
peso = np.array([3317, 2729, 2935, 2754, 3210, 2817, 3126, 2539, 2412, 2991, 2875, 3231])
X = np.column_stack([np.ones(12), peso]); x0 = np.array([1, 3000])
V = np.linalg.inv(X.T @ X); b = V @ X.T @ edad
s2 = ((edad - X @ b)**2).sum()/10
h = x0 @ V @ x0
t = stats.t.ppf(0.95, 10)
for nombre, v in [('media', h), ('una', 1 + h)]:
    print(nombre, (x0 @ b + np.array([0, -t, t])*np.sqrt(s2*v)).round(5))   # ajuste, límites
rng = np.random.default_rng(500)
beta, sigma = blinreg(edad, X, 50000, rng)
print(np.quantile(beta @ x0, [0.05, 0.95]).round(5))
print(np.quantile(rng.normal(beta @ x0, sigma), [0.05, 0.95]).round(5))
```

### Metabolismo de perros: error en las dos variables

> **Enunciado** {G14.12}
>
> Masa (kg) y metabolismo (kcal/día) de siete perros: (31.2, 1113), (24.0, 982), (19.8, 908), (18.2, 842), (9.6, 626), (6.5, 430), (3.2, 281). En logaritmos, la relación $v=a+bu$ es casi lineal, pero **las dos** variables tienen error.
>
> **a.** Con errores independientes de igual varianza $\sigma^2$, hallar la posterior.
>
> **b.** Resumir $b$ y explicarlo en la escala original.
>
> **c.** ¿Cómo cambia si la varianza en $y$ es el doble que en $x$?

:::dist
Fundamental @ N @ x_i\mid u_i,\sigma^2 @ u_i @ \sigma^2
Fundamental @ N @ y_i\mid u_i,\sigma^2 @ a+bu_i @ \sigma^2
A priori @ N @ u_i\mid\mu,\tau^2 @ \mu @ \tau^2
:::

> **💡 Pistas**
>
> - Integra $u_i$: $(x_i,y_i)$ queda normal bivariada.

**Solución**

:::paso v Paso 1. F.V. sin los $u_i$
? la media y la covarianza de cada par. Sea $r$ la razón de varianzas ($r=1$ en **a**, 2 en **c**).
$$\ve{\binom{x_i}{y_i}\sim\mathcal N_2\left(\binom\mu{a+b\mu},\;\Sigma\right)},\quad\Sigma=\begin{pmatrix}\tau^2+\sigma^2&b\tau^2\\b\tau^2&b^2\tau^2+r\sigma^2\end{pmatrix}$$
:::

:::paso a Paso 2. A priori
? no preferir ninguna inclinación.
+ Uniforme en el **ángulo** de la recta: $\ap{f(b)\propto\frac1{1+b^2}}$. Y $\ap{f(\mu,a,\tau,\sigma)\propto\frac1\sigma}$
+ Con $b$ uniforme se favorecerían las rectas muy empinadas
:::

:::paso p Paso 3. Posterior
? integrar las dos medias, con $S$ la matriz de sumas de cuadrados.
$$\po{f(b,\tau,\sigma\mid\text{datos})\propto\frac1{\sigma(1+b^2)}\,|\Sigma|^{-\frac{n-1}2}\exp\left\{-\tfrac12\text{tr}(\Sigma^{-1}S)\right\}}$$
+ No tiene forma conocida: se evalúa en una malla
$$\boxed{\begin{gathered}r=1:\;b=⟦q1[2]|2⟧,\;(⟦q1[1]|2⟧,\,⟦q1[3]|2⟧)\\r=2:\;b=⟦q2[2]|2⟧,\;(⟦q2[1]|2⟧,\,⟦q2[3]|2⟧)\end{gathered}}$$
:::

**Qué significa:** en la escala original, metabolismo $\propto$ masa$^b$. Con $b\approx0.6$, un perro con el doble de masa gasta $2^{0.6}\approx1.5$ veces lo mismo, no el doble. Cambiar la razón de varianzas casi no mueve el resultado, porque los puntos están muy cerca de la recta.

```r
x <- log(c(31.2, 24.0, 19.8, 18.2, 9.6, 6.5, 3.2))
y <- log(c(1113, 982, 908, 842, 626, 430, 281))
S <- 6*var(cbind(x, y))
g <- expand.grid(b = tan(seq(0.40, 0.70, length = 400)), # malla uniforme en el ángulo
                 tau = seq(0.1, 6, length = 80),
                 ls = seq(log(0.005), log(0.5), length = 80))
resumen <- function(r) {
  s2 <- exp(2*g$ls)
  A <- g$tau^2 + s2
  B <- g$b*g$tau^2
  D <- g$b^2*g$tau^2 + r*s2
  d <- A*D - B^2
  l <- -3*log(d) - (D*S[1, 1] - 2*B*S[1, 2] + A*S[2, 2])/(2*d)
  w <- tapply(exp(l - max(l)), g$b, sum)
  b <- as.numeric(names(w))
  sapply(c(0.025, 0.5, 0.975), function(q) b[which(cumsum(w)/sum(w) >= q)[1]])
}
q1 <- resumen(1)
q2 <- resumen(2)
rbind(q1, q2)
```
```python
import numpy as np
x = np.log([31.2, 24.0, 19.8, 18.2, 9.6, 6.5, 3.2])
y = np.log([1113, 982, 908, 842, 626, 430, 281])
S = 6*np.cov(x, y)
b = np.tan(np.linspace(0.40, 0.70, 400))                 # malla uniforme en el ángulo
B3, tau, ls = np.meshgrid(b, np.linspace(0.1, 6, 80), np.linspace(np.log(0.005), np.log(0.5), 80), indexing='ij')
def resumen(r):
    s2 = np.exp(2*ls)
    A = tau**2 + s2
    B = B3*tau**2
    D = B3**2*tau**2 + r*s2
    d = A*D - B**2
    l = -3*np.log(d) - (D*S[0, 0] - 2*B*S[0, 1] + A*S[1, 1])/(2*d)
    w = np.exp(l - l.max()).sum(axis=(1, 2))
    return b[np.searchsorted(w.cumsum()/w.sum(), [0.025, 0.5, 0.975])]
print(resumen(1).round(7))
print(resumen(2).round(7))
```

### Dos variables casi iguales

> **Enunciado** {G14.13}
>
> Agregar la superficie corporal (cm²) de los perros: 10750, 8805, 7500, 7662, 5286, 3724 y 2423. Estimar la relación del metabolismo con la masa y la superficie, en logaritmos. ¿Cómo afecta que las dos variables sean casi colineales?

:::dist
Fundamental @ N @ \log y_i\mid\boldsymbol\beta,\sigma^2 @ \mathbf x_i\boldsymbol\beta @ \sigma^2
~ Versión simplificada **(añadido)**: el libro pide error también en las $x$. Aquí solo en $y$, para usar el código del curso; la colinealidad se ve igual.
:::

**Solución**

:::paso p Solución
? la posterior del curso con $n=7$ y $k=2$: 4 grados.
+ Correlación entre los logaritmos de masa y superficie: ⟦cor(lm1, ls1)|3⟧
+ Masa: $(⟦t[2,1]|2⟧,\;⟦t[2,3]|2⟧)$. Superficie: $(⟦t[3,1]|2⟧,\;⟦t[3,3]|2⟧)$
+ Correlación posterior entre los dos coeficientes: ⟦cor(theta$beta[,2], theta$beta[,3])|3⟧
$$\boxed{\text{cada coeficiente es muy incierto; su combinación, no}}$$
:::

**Qué significa:** los datos no distinguen cuál de las dos importa: si una sube, la otra baja. Predecir sigue siendo posible; interpretar cada coeficiente, no. $V_\beta=(X^TX)^{-1}$ crece cuando $X^TX$ es casi singular.

```r
library(LearnBayes)
lm1 <- log(c(31.2, 24.0, 19.8, 18.2, 9.6, 6.5, 3.2))
ls1 <- log(c(10750, 8805, 7500, 7662, 5286, 3724, 2423))
ly <- log(c(1113, 982, 908, 842, 626, 430, 281))
m <- lm(ly ~ lm1 + ls1, x = TRUE, y = TRUE)
set.seed(500)
theta <- blinreg(m$y, m$x, 50000)
t <- t(apply(theta$beta, 2, quantile, c(0.025, 0.5, 0.975)))
round(t, 2)
```
```python
import numpy as np
def blinreg(y, X, m, rng):   # la misma simulación que LearnBayes
    V = np.linalg.inv(X.T @ X); b = V @ X.T @ y
    gl = len(y) - X.shape[1]
    sigma = np.sqrt(((y - X @ b)**2).sum()/rng.chisquare(gl, m))
    return b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, m), sigma
lm1 = np.log([31.2, 24.0, 19.8, 18.2, 9.6, 6.5, 3.2])
ls1 = np.log([10750, 8805, 7500, 7662, 5286, 3724, 2423])
ly = np.log([1113, 982, 908, 842, 626, 430, 281])
rng = np.random.default_rng(500)
beta, sigma = blinreg(ly, np.column_stack([np.ones(7), lm1, ls1]), 50000, rng)
print(np.quantile(beta, [0.025, 0.5, 0.975], axis=0).T.round(2))
```

### Regresión a la media: madres e hijas

> **Enunciado** {G4.8}
>
> Las estaturas de madres e hijas son normales, ambas con media 160 cm y la misma varianza, con correlación 0.5. Dada la estatura $y$ de la madre, comparar la media posterior de la estatura $\theta$ de la hija con el estimador insesgado.

:::dist
Fundamental @ N @ y\mid\theta @ 160+0.5(\theta-160) @ 0.75\,\sigma^2
A priori @ N @ \theta @ 160 @ \sigma^2
:::

**Solución**

:::paso p Paso 1. Posterior
? con las precisiones: priori $\frac1{\sigma^2}$; dato, $\frac{0.5^2}{0.75\sigma^2}=\frac1{3\sigma^2}$. Suman $\frac4{3\sigma^2}$.
$$\boxed{\po{\theta\mid y\sim\mathcal N\left(160+0.5(y-160),\;0.75\,\sigma^2\right)}}$$
:::

:::paso n Paso 2. Sesgo
? la esperanza de cada estimador con $\theta$ fija.
+ Media posterior: $160+0.5\cdot0.5(\theta-160)=160+0.25(\theta-160)$: sesgada hacia 160
+ Insesgado: $\hat\theta=160+2(y-160)$, porque $2\cdot0.5=1$
:::

:::paso n Paso 3. Error cuadrático medio
? promediado sobre todas las hijas.
+ Media posterior: $0.75\,\sigma^2$
+ Insesgado: su varianza dado $\theta$, $4(0.75\,\sigma^2)=3\,\sigma^2$
$$\boxed{\text{el insesgado tiene 4 veces más error}}$$
:::

**Qué significa:** si la madre mide 170, la posterior espera una hija de 165 y el insesgado, una de 180. De ese «regreso» hacia la media viene la palabra regresión.

## Priori informativa

### La priori como datos adicionales

> **Enunciado** {G14.8}
>
> $\y\mid\boldsymbol\beta\sim\mathcal N(X\boldsymbol\beta,\Sigma_y)$ y $\boldsymbol\beta\sim\mathcal N(\boldsymbol\beta_0,\Sigma_\beta)$. Demostrar que la posterior es la de una regresión sin priori con
> $$\y_*=\binom{\y}{\boldsymbol\beta_0},\quad X_*=\binom X I,\quad\Sigma_*=\begin{pmatrix}\Sigma_y&0\\0&\Sigma_\beta\end{pmatrix}$$

**Solución**

:::paso p Demostración
? comparar los exponentes.
+ Regresión ampliada, sin priori
$$(\y_*-X_*\boldsymbol\beta)^T\Sigma_*^{-1}(\y_*-X_*\boldsymbol\beta)$$
+ $\Sigma_*^{-1}$ es diagonal por bloques: se parte en dos sumandos
$$\underbrace{(\y-X\boldsymbol\beta)^T\Sigma_y^{-1}(\y-X\boldsymbol\beta)}_{\ve{\text{F.V.}}}+\underbrace{(\boldsymbol\beta_0-\boldsymbol\beta)^T\Sigma_\beta^{-1}(\boldsymbol\beta_0-\boldsymbol\beta)}_{\ap{\text{a priori}}}$$
+ Es el exponente de priori × verosimilitud. Queda
$$\boxed{\begin{gathered}\po{\boldsymbol\beta\mid\y\sim\mathcal N(\boldsymbol\beta_n,V_n)}\\V_n^{-1}=X^T\Sigma_y^{-1}X+\Sigma_\beta^{-1}\\\boldsymbol\beta_n=V_n(X^T\Sigma_y^{-1}\y+\Sigma_\beta^{-1}\boldsymbol\beta_0)\end{gathered}}$$
:::

**Qué significa:** decir «creo que $\beta_1$ vale 2, con desviación 0.5» equivale a agregar una fila a los datos. Es la misma idea de los «éxitos previos» de la beta.

### Lasso: una priori que lleva a cero

> **Enunciado** {G14.9}
>
> **a.** Escribir la posterior de $\boldsymbol\beta$ con priori lasso, $f(\boldsymbol\beta)\propto e^{-\lambda\sum|\beta_j|}$ y $\sigma^2$ conocida.
>
> **b.** Con un solo coeficiente, hallar la moda posterior.
>
> **c.** ¿Por qué con varios no basta con acercar cada estimado a cero?

:::dist
A priori @ La @ \beta_j @ 0 @ \tfrac1\lambda
= F.V. en términos de $\hat{\boldsymbol\beta}$ @ \ve{L(\boldsymbol\beta)\propto\exp\left\{-\tfrac1{2\sigma^2}(\boldsymbol\beta-\hat{\boldsymbol\beta})^TV_\beta^{-1}(\boldsymbol\beta-\hat{\boldsymbol\beta})\right\}}
:::

**Solución**

:::paso p Paso 1 (a). Posterior
? multiplicar.
$$\boxed{\po{f(\boldsymbol\beta\mid\y)\propto\exp\left\{-\tfrac1{2\sigma^2}(\boldsymbol\beta-\hat{\boldsymbol\beta})^TV_\beta^{-1}(\boldsymbol\beta-\hat{\boldsymbol\beta})-\lambda\textstyle\sum|\beta_j|\right\}}}$$
:::

:::paso n Paso 2 (b). Moda
? derivar el exponente para $\beta>0$, con $v=\sigma^2V_\beta$.
$$-\frac{\beta-\hat\beta}v-\lambda=0\;\Rightarrow\;\beta=\hat\beta-\lambda v$$
+ Vale solo si sale positivo. Con $\beta<0$, $\hat\beta+\lambda v$. Si ninguno cumple su signo, el máximo está en 0
$$\boxed{\hat\beta_{lasso}=\text{signo}(\hat\beta)\cdot\max\{|\hat\beta|-\lambda v,\;0\}}$$
:::

:::paso n Paso 3 (c). Varios coeficientes
? el término cruzado de $V_\beta^{-1}=X^TX$.
+ Si las columnas de $X$ no son ortogonales, mover un coeficiente cambia el óptimo de los demás. Alguno puede incluso alejarse de cero. Hay que maximizar en conjunto
:::

**Qué significa:** solo la **moda** da ceros exactos. La media posterior con esta priori nunca es exactamente cero.

## Comparar grupos

### Bacterias en cuatro muestras de suelo

> **Enunciado** {L6.13}
>
> Una muestra de suelo se dividió en cuatro, con siete placas cada una. Colonias por placa: A: 72, 69, 63, 59, 59, 53, 51. B: 74, 72, 70, 69, 66, 58, 52. C: 78, 74, 70, 58, 58, 56, 56. D: 69, 67, 66, 64, 64, 58, 54. ¿Coinciden las cuatro, salvo por el azar?

:::dist
Fundamental @ N @ y_{ij}\mid\theta_j,\sigma^2 @ \theta_j @ \sigma^2
= Priori no informativa @ \ap{f(\underline\theta,\sigma^2)\propto\frac1{\sigma^2}}
:::

**Solución**

:::paso n Paso 1. Sumas de cuadrados
? partir la variación total en «entre muestras» y «dentro».
+ Entre: ⟦a[1,2]|0⟧, con 3 grados. Dentro: ⟦a[2,2]|0⟧, con 24
$$\frac{⟦a[1,2]|0⟧/3}{⟦a[2,2]|0⟧/24}=⟦a[1,4]|2⟧$$
:::

:::paso p Paso 2. Posterior
? las medias, dado $\sigma^2$, son normales independientes. Al estandarizar sale una F.
$$\po{\frac{\sum_j7\,[(\theta_j-\bar\theta)-(\bar y_j-\bar y)]^2/3}{s^2}\,\Big|\,\y\sim F(3,24)}$$
+ El punto «todas iguales» está dentro de la región de máxima densidad que acumula solo ⟦1-a[1,5]|2⟧
$$\boxed{\text{no hay evidencia de diferencias}}$$
:::

⚠️ **El solucionario pone 6 grados entre muestras.** Con cuatro muestras son 3. La conclusión no cambia.

```r
y <- c(72, 69, 63, 59, 59, 53, 51,  74, 72, 70, 69, 66, 58, 52,
       78, 74, 70, 58, 58, 56, 56,  69, 67, 66, 64, 64, 58, 54)
muestra <- gl(4, 7, labels = c("A", "B", "C", "D"))
tab <- anova(lm(y ~ muestra))
a <- cbind(tab[[1]], tab[[2]], tab[[3]], tab[[4]], tab[[5]])
tab
```
```python
import numpy as np
from scipy import stats
y = np.array([[72, 69, 63, 59, 59, 53, 51], [74, 72, 70, 69, 66, 58, 52],
              [78, 74, 70, 58, 58, 56, 56], [69, 67, 66, 64, 64, 58, 54]])   # una fila por muestra
entre = 7*((y.mean(axis=1) - y.mean())**2).sum()
dentro = ((y - y.mean(axis=1, keepdims=True))**2).sum()
F = (entre/3)/(dentro/24)
print('muestra ', 3, entre.round(2), (entre/3).round(4), F.round(4), stats.f.sf(F, 3, 24).round(4))   # gl, SC, CM, F, p
print('residuos', 24, dentro.round(2), (dentro/24).round(4))
```

### Abono en seis bloques

> **Enunciado** {L6.15}
>
> Pasto cosechado con tres tratamientos: control (O), rastra (H) y rejuvenecedor (R), en seis bloques. O: 813, 795, 705, 774, 687, 581. H: 647, 759, 598, 559, 580, 480. R: 713, 814, 652, 617, 539, 537. Hacer el análisis de varianza de dos factores.

> **Continuación** {L6.16}: escribirlo como modelo lineal general.

:::dist
Fundamental @ N @ y_{ij}\mid\boldsymbol\beta,\sigma^2 @ \mu+\alpha_i+\gamma_j @ \sigma^2
:::

**Solución**

:::paso n Paso 1. Modelo lineal
? cada fila de $X$ tiene unos en su tratamiento y su bloque.
+ $\y=X\boldsymbol\beta+\varepsilon$, con $\boldsymbol\beta=(\mu,\alpha_H,\alpha_R,\gamma_2,\dots,\gamma_6)$. Se fijan $\alpha_O=\gamma_1=0$ para que $X$ tenga rango completo
+ Es la regresión del curso con variables indicadoras: 18 datos, 8 coeficientes, 10 grados
:::

:::paso n Paso 2. Sumas de cuadrados
? tratamientos, bloques y error.
+ ⟦a[1,1]|0⟧ con 2 grados, ⟦a[2,1]|0⟧ con 5 y ⟦a[3,1]|0⟧ con 10
$$F=⟦a[1,2]|1⟧\text{ para tratamientos}$$
:::

:::paso p Paso 3. Diferencias con el control
? la posterior de $\alpha_H$ y $\alpha_R$, con las funciones del profesor.
$$\boxed{\begin{gathered}\po{\alpha_H:\;(⟦t[1,1]|0⟧,\,⟦t[1,3]|0⟧)}\\\po{\alpha_R:\;(⟦t[2,1]|0⟧,\,⟦t[2,3]|0⟧)}\end{gathered}}$$
:::

⚠️ **Diferencia con el solucionario:** da 49 884, 149 700 y 18 725, que no salen de los datos de la 4.ª edición. La conclusión es la misma: los tratamientos difieren.

**Qué significa:** los dos tratamientos rinden **menos** que no hacer nada, y sus intervalos no contienen al 0.

```r
library(LearnBayes)
y <- c(813, 795, 705, 774, 687, 581,  647, 759, 598, 559, 580, 480,
       713, 814, 652, 617, 539, 537)
trat <- factor(rep(c("O", "H", "R"), each = 6), levels = c("O", "H", "R"))
bloque <- factor(rep(1:6, 3))
m <- lm(y ~ trat + bloque, x = TRUE, y = TRUE)
tab <- anova(m)
a <- cbind(tab[[2]], tab[[4]])
tab
set.seed(500)
theta <- blinreg(m$y, m$x, 50000)
t <- t(apply(theta$beta[, 2:3], 2, quantile, c(0.025, 0.5, 0.975)))
round(t, 1)
```
```python
import numpy as np
from scipy import stats
def blinreg(y, X, m, rng):   # la misma simulación que LearnBayes
    V = np.linalg.inv(X.T @ X); b = V @ X.T @ y
    gl = len(y) - X.shape[1]
    sigma = np.sqrt(((y - X @ b)**2).sum()/rng.chisquare(gl, m))
    return b + sigma[:, None]*rng.multivariate_normal(np.zeros(len(b)), V, m), sigma
y = np.array([[813, 795, 705, 774, 687, 581], [647, 759, 598, 559, 580, 480], [713, 814, 652, 617, 539, 537]])
m = y.mean(); trat = 6*((y.mean(axis=1) - m)**2).sum(); bloque = 3*((y.mean(axis=0) - m)**2).sum()
resto = ((y - m)**2).sum() - trat - bloque
for nombre, gl, sc in [('trat', 2, trat), ('bloque', 5, bloque)]:
    F = (sc/gl)/(resto/10)
    print(nombre, gl, sc.round(), (sc/gl).round(1), F.round(4), stats.f.sf(F, gl, 10).round(9))   # gl, SC, CM, F, p
print('residuos', 10, resto.round(), (resto/10).round(1))
t = np.repeat([0, 1, 2], 6); b = np.tile(range(6), 3)       # tratamiento O, H, R y bloque
X = np.column_stack([np.ones(18), t == 1, t == 2, *[b == j for j in range(1, 6)]]).astype(float)
rng = np.random.default_rng(500)
beta, sigma = blinreg(y.ravel(), X, 50000, rng)
print(np.quantile(beta[:, 1:3], [0.025, 0.5, 0.975], axis=0).T.round(1))   # H y R frente a O
```

## Correlación

### Largo y peso de ranas en cinco lugares

> **Enunciado** {L6.1}
>
> La correlación muestral entre largo y peso de una especie de rana, en cinco lugares: 0.631 ($n=12$), 0.712 (45), 0.445 (23), 0.696 (19) y 0.535 (30). Dar un intervalo del 95 % para la correlación $\rho$, supuesta común.

> **Continuación** {L6.3}: dar la fórmula general para $r_1,\dots,r_k$ con tamaños $n_1,\dots,n_k$.

:::dist
= Aproximación que usa Lee @ \zeta=\tanh^{-1}\rho\;\Big|\;r\;\approx\;\mathcal N\left(\tanh^{-1}r,\,\tfrac1n\right)
~ La correlación no está en las diapositivas del curso.
:::

**Solución**

:::paso p Paso 1. Fórmula general
? son $k$ datos normales con la misma media y varianzas $\frac1{n_i}$: se suman las precisiones.
$$\boxed{\po{\zeta\mid\text{datos}\sim\mathcal N\left(\frac{\sum n_i\tanh^{-1}r_i}{\sum n_i},\;\frac1{\sum n_i}\right)}}$$
+ El intervalo del 95 % es la media $\pm\frac{1.96}{\sqrt{\sum n_i}}$, y se regresa con $\rho=\tanh\zeta$
:::

:::paso n Paso 2. Reemplazar
? $\sum n_i=129$.
+ $\zeta$: media ⟦z|3⟧, intervalo (⟦i[1]|3⟧, ⟦i[2]|3⟧)
$$\boxed{\rho:\;(⟦tanh(i[1])|3⟧,\;⟦tanh(i[2])|3⟧)}$$
:::

```r
r <- c(0.631, 0.712, 0.445, 0.696, 0.535)
n <- c(12, 45, 23, 19, 30)
z <- sum(n*atanh(r))/sum(n)
i <- z + c(-1, 1)*1.96/sqrt(sum(n))
tanh(i)
```
```python
import numpy as np
r = np.array([0.631, 0.712, 0.445, 0.696, 0.535])
n = np.array([12, 45, 23, 19, 30])
z = (n*np.arctanh(r)).sum()/n.sum()
print(np.tanh(z + np.array([-1, 1])*1.96/np.sqrt(n.sum())).round(7))
```

### ¿Es igual la correlación en tres grupos?

> **Enunciado** {L6.2}
>
> Tres grupos de niños (45, 34 y 49) hicieron dos pruebas, con correlaciones 0.489, 0.545 y 0.601. ¿Hay evidencia de que la asociación cambie entre grupos?

:::dist
= Aproximación que usa Lee @ \zeta_i\mid r_i\;\approx\;\mathcal N\left(\tanh^{-1}r_i,\,\tfrac1{n_i}\right)
:::

**Solución**

:::paso p Solución
? las posteriores son independientes: al restar, se suman las varianzas. La mayor diferencia es entre los grupos 3 y 1.
$$\zeta_3-\zeta_1\sim\mathcal N\left(⟦d|3⟧,\;\tfrac1{49}+\tfrac1{45}\right)$$
+ Intervalo del 95 %: $(⟦i[1]|2⟧,\;⟦i[2]|2⟧)$
$$\boxed{\text{contiene al 0: no hay evidencia}}$$
+ Las otras dos diferencias son menores, con desviaciones parecidas
:::

```r
d <- atanh(0.601) - atanh(0.489)
i <- d + c(-1, 1)*1.96*sqrt(1/49 + 1/45)
c(d, i)
```
```python
import numpy as np
d = np.arctanh(0.601) - np.arctanh(0.489)
print((d + np.array([0, -1, 1])*1.96*np.sqrt(1/49 + 1/45)).round(7))   # diferencia y sus límites
```

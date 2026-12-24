# Libros · Capítulo 4: Inferencia bayesiana

## Cómo usar este complemento

### 1. Qué trae y qué se dejó fuera

Ejercicios de los capítulos 4 y 9 de Gelman y de los capítulos 4, 5 y 7 de Lee, resueltos con las etapas del profesor.

| Si quieres practicar | Ve a |
|---|---|
| Elegir la mejor acción | cuántos productos fabricar, el perro perdido, grupo de lectura |
| Estimador según la pérdida | pérdida ponderada, diferencia de proporciones, posterior con dos picos |
| Hipótesis compuestas | partícula Z, trigo, artículos defectuosos |
| Hipótesis puntuales | Mendel, dado cargado, dos analistas, vidrio roto |
| Qué garantiza un intervalo | cobertura, sesgo |

**No se repiten** porque ya están en el curso: Gelman 4.6 (las tres pérdidas y la pregunta 8 de la práctica) y Lee 7.14 (pregunta 8). El 2.17 de Gelman, sobre el intervalo de máxima densidad, está en el complemento del capítulo 2.

⚠️ **Cuidado con el factor de Bayes.** En el curso, $B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}$ es la evidencia a favor de $H_1$. Lee lo define al revés, a favor de $H_0$. Aquí se usa el del curso, y cuando hace falta se da también $B_{01}=1/B$, el de Lee.

Lo que no está en el libro lleva la marca **(añadido)**.

## Teoría de la decisión

### 2. ¿Cuántos productos fabricar?

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=267), ejercicio 9.1, p. 257)
>
> Fabricar un producto cuesta 2 dólares y se vende a 3. La demanda $\theta$ es aproximadamente normal con media 10 000 y desviación 5000. ¿Cuántos fabricar para maximizar la ganancia esperada?

:::dist
A priori @ N @ \theta @ 10000 @ 5000^2
= Pérdida esperada @ \rho(a)=\int L(\theta,a)\,f(\theta)\,d\theta
:::

> **💡 Pistas**
>
> - Escríbelo como pérdida: cada unidad que sobra cuesta 2; cada unidad que falta, 1 de ganancia perdida.

**Solución**

:::paso n Paso 1. Pérdida
? qué cuesta equivocarse al fabricar $a$.
$$L(\theta,a)=\begin{cases}2(a-\theta)&\theta<a\\1(\theta-a)&\theta\ge a\end{cases}$$
:::

:::paso n Paso 2. Minimizar
? derivar la pérdida esperada, con $F$ la acumulada de $\theta$.
$$\rho(a)=2\int_{-\infty}^a(a-\theta)f(\theta)\,d\theta+\int_a^\infty(\theta-a)f(\theta)\,d\theta$$
$$\rho'(a)=2F(a)-[1-F(a)]=0\;\Rightarrow\;F(a)=\tfrac13$$
:::

:::paso n Paso 3. Reemplazar
? el cuantil 1/3 de la normal.
$$\boxed{a^*=10\,000+5000\,(-0.431)=7846}$$
:::

**Qué significa:** conviene fabricar **menos** que la demanda media, porque que sobre duele el doble que faltar. Es la pérdida lineal asimétrica de la práctica.

```r
qnorm(1/3, 10000, 5000)
#> [1] 7846.364
```
```python
from scipy import stats
print(stats.norm.ppf(1/3, 10000, 5000).round(3))
#> 7846.364
```

### 3. El perro perdido

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=267), ejercicio 9.2, p. 257)
>
> El perro de Óscar está en el bosque A con probabilidad 0.7 o en el B con 0.3. En un día de búsqueda en el bosque correcto, lo encuentra con probabilidad 0.5 si es A y 0.8 si es B.
>
> **a.** ¿Dónde buscar el primer día? ¿Con qué probabilidad sigue perdido?
>
> **b.** y **c.** Si no aparece, ¿dónde buscar el segundo y el tercer día?
>
> **d.** El pago es −1, −2 o −3 si lo halla el día 1, 2 o 3, y −10 si no. ¿Cuánto vale saber desde el inicio en qué bosque está?

:::dist
= Teorema de Bayes, con $N$ = no lo halló @ \po{f(\theta\mid N)}\propto\fu{f(N\mid\theta)}\,\ap{f(\theta)}
:::

**Solución**

:::paso n Paso 1 (a). Primer día
? probabilidad de hallarlo en cada bosque.
+ A: $\ap{0.7}\times\fu{0.5}=0.35$. B: $\ap{0.3}\times\fu{0.8}=0.24$
$$\boxed{\text{buscar en A; sigue perdido con }0.65}$$
:::

:::paso p Paso 2 (b). Segundo día
? actualizar: no estaba (o no se vio) en A.
$$\po{\Pr(A\mid N)}=\frac{0.7(0.5)}{0.65}=0.538,\qquad\po{\Pr(B\mid N)}=0.462$$
+ A: $0.538(0.5)=0.269$. B: $0.462(0.8)=0.369$
$$\boxed{\text{buscar en B; sigue perdido con }0.65(1-0.369)=0.41}$$
:::

:::paso p Paso 3 (c). Tercer día
? lo que queda: en A, 0.35; en B, $0.3(0.2)=0.06$.
$$\po{\Pr(A\mid NN)}=\frac{0.35}{0.41}=0.854$$
$$\boxed{\text{buscar en A; sigue perdido con }0.41-0.175=0.235}$$
:::

:::paso n Paso 4 (d). Valor de la información
? pago esperado de cada caso.
+ Sin saber: $-1(0.35)-2(0.24)-3(0.175)-10(0.235)=-3.705$
+ Si está en A: $-1(0.5)-2(0.25)-3(0.125)-10(0.125)=-2.625$
+ Si está en B: $-1(0.8)-2(0.16)-3(0.032)-10(0.008)=-1.296$
+ Sabiendo, en promedio: $0.7(-2.625)+0.3(-1.296)=-2.226$
$$\boxed{\text{vale }-2.226-(-3.705)=1.48}$$
:::

**Qué significa:** no encontrarlo también es un dato: cambia la probabilidad de cada bosque y, con ella, la decisión.

```r
s <- sum(-c(1, 2, 3, 10)*c(0.35, 0.24, 0.175, 0.235))
a <- sum(-c(1, 2, 3, 10)*c(0.5, 0.25, 0.125, 0.125))
b <- sum(-c(1, 2, 3, 10)*c(0.8, 0.16, 0.032, 0.008))
c(sin.saber = s, en.A = a, en.B = b, valor = 0.7*a + 0.3*b - s)
#> sin.saber      en.A      en.B     valor
#>   -3.7050   -2.6250   -1.2960    1.4787
```
```python
import numpy as np
L = -np.array([1, 2, 3, 10])
s = L @ [0.35, 0.24, 0.175, 0.235]      # sin saber
a = L @ [0.5, 0.25, 0.125, 0.125]       # está en A
b = L @ [0.8, 0.16, 0.032, 0.008]       # está en B
print(np.array([s, a, b, 0.7*a + 0.3*b - s]).round(4))
#> [-3.705  -2.625  -1.296   1.4787]
```

### 4. ¿En qué grupo de lectura poner a un niño?

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 7, ejercicio 17; respuesta en su solucionario, p. 29)
>
> El puntaje de un niño es $y\mid\theta\sim\mathcal N(\theta,100)$ y en la población $\theta\sim\mathcal N(100,225)$. Los grupos son $\Theta_1$: $\theta<90$ (lento), $\Theta_2$: $90\le\theta\le110$ (promedio) y $\Theta_3$: $\theta>110$ (rápido). Con $y=115$ y estas pérdidas, ¿qué grupo conviene?

| Acción | $\Theta_1$ | $\Theta_2$ | $\Theta_3$ |
|---|---|---|---|
| $a_1$: lento | 0 | $\theta-90$ | $2(\theta-90)$ |
| $a_2$: promedio | $90-\theta$ | 0 | $\theta-110$ |
| $a_3$: rápido | $2(110-\theta)$ | $110-\theta$ | 0 |

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ 100
A priori @ N @ \theta @ 100 @ 225
= Pérdida esperada posterior @ \rho(a,y)=\int L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta
:::

**Solución**

:::paso p Paso 1. Posterior
? sumar precisiones y ponderar medias.
$$\frac1{\tau_1^2}=\frac1{225}+\frac1{100},\quad\tau_1^2=69.23$$
$$\mu_1=69.23\left(\tfrac{100}{225}+\tfrac{115}{100}\right)=110.38$$
$$\boxed{\po{\theta\mid y\sim\mathcal N(110.38,\;69.23)}}$$
:::

:::paso n Paso 2. Pérdida esperada
? integrar cada fila de la tabla. Por ejemplo, la segunda:
$$\rho(a_2,y)=\int_{-\infty}^{90}(90-\theta)\po{f}\,d\theta+\int_{110}^\infty(\theta-110)\po{f}\,d\theta$$
+ $\rho(a_1)=34.28$, $\rho(a_2)=3.53$ y $\rho(a_3)=3.30$
$$\boxed{\text{conviene }a_3}$$
:::

**Qué significa:** la media posterior (110.38) está casi en la frontera, así que $a_2$ y $a_3$ cuestan casi lo mismo. El solucionario da 34.3, 3.6 y 3.3: la misma decisión.

```r
f <- function(t) dnorm(t, 110.38, sqrt(69.23))
I <- function(g, a, b) integrate(function(t) g(t)*f(t), a, b)$value
r <- c(I(function(t) t - 90, 90, 110) + 2*I(function(t) t - 90, 110, Inf),
       I(function(t) 90 - t, -Inf, 90) + I(function(t) t - 110, 110, Inf),
       2*I(function(t) 110 - t, -Inf, 90) + I(function(t) 110 - t, 90, 110))
r
#> [1] 34.276600  3.532329  3.295429
```
```python
import numpy as np
from scipy import stats
from scipy.integrate import quad
f = stats.norm(110.38, np.sqrt(69.23)).pdf
I = lambda g, a, b: quad(lambda t: g(t)*f(t), a, b)[0]
inf = np.inf
r = [I(lambda t: t - 90, 90, 110) + 2*I(lambda t: t - 90, 110, inf),
     I(lambda t: 90 - t, -inf, 90) + I(lambda t: t - 110, 110, inf),
     2*I(lambda t: 110 - t, -inf, 90) + I(lambda t: 110 - t, 90, 110)]
print(np.round(r, 7))
#> [34.2766003  3.5323286  3.295429 ]
```

### 5. Tres acciones: aceptar, rechazar o esperar

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 7, ejercicio 16; respuesta en su solucionario, p. 29)
>
> Elegir $H_0$ ($a_0$) o $H_1$ ($a_1$) cuesta 0 si se acierta y 10 si no. No decidir ($a_2$) cuesta siempre 3. ¿Para qué probabilidades posteriores $\alpha_0$ y $\alpha_1$ conviene cada acción?

:::dist
= Pérdida esperada posterior @ \rho(a_i,y)=L(\Theta_0,a_i)\,\alpha_0+L(\Theta_1,a_i)\,\alpha_1
:::

**Solución**

:::paso n Demostración
? comparar las tres.
+ $\rho(a_0)=10\,\alpha_1$, $\rho(a_1)=10\,\alpha_0$ y $\rho(a_2)=3$
+ $a_0$ gana si $10\,\alpha_1<3$, es decir, $\alpha_1<0.3$. Igual para $a_1$ con $\alpha_0<0.3$
$$\boxed{\begin{gathered}a_0:\;\alpha_0>0.7\qquad a_1:\;\alpha_0<0.3\\a_2:\;0.3\le\alpha_0\le0.7\end{gathered}}$$
:::

⚠️ **El solucionario tiene las regiones cambiadas** (dice $a_0$ si $\alpha_0\le0.3$). Con sus mismas pérdidas, elegir $H_0$ cuando es poco probable cuesta más de 7.

### 6. Paradoja de San Petersburgo

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 7, ejercicio 10; respuesta en su solucionario, p. 27)
>
> Se lanza una moneda hasta la primera cara. Si sale en el lanzamiento $n$, ganas $2^n$. Hay que pagar una entrada $e$. Con utilidad $u(x)$, hallar la utilidad esperada. ¿Es creíble que $u(x)$ sea proporcional a $x$?

**Solución**

:::paso n Solución
? la primera cara sale en $n$ con probabilidad $2^{-n}$.
$$E(u)=\sum_{n=1}^\infty u(2^n-e)\,2^{-n}$$
+ Si $u(x)=x$: cada término de la ganancia vale $2^n2^{-n}=1$
$$\boxed{E(u)=\sum_{n=1}^\infty1-e=\infty}$$
+ Habría que pagar **cualquier** entrada. Nadie lo haría: la utilidad no es proporcional al dinero
:::

**(añadido)** Con $u=\log$ de la ganancia, sin entrada: $\sum n\,2^{-n}\log2=2\log2$. El juego vale lo mismo que recibir 4 seguros.

## Estimación puntual

### 7. Pérdida cuadrática ponderada en una binomial

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 7, ejercicio 11; respuesta en su solucionario, p. 27)
>
> $y\sim$ binomial$(n,\theta)$, con priori uniforme y pérdida $L(\theta,a)=\frac{(\theta-a)^2}{\theta(1-\theta)}$. Demostrar que el estimador de Bayes es $y/n$ para $0<y<n$. ¿Y si $y=0$ o $y=n$?

:::dist
Fundamental @ BI @ y\mid\theta @ n @ \theta
A priori @ U @ \theta @ 0 @ 1
:::

**Solución**

:::paso p Paso 1. Posterior
? $\po{\theta\mid y\sim\mathcal{BE}(y+1,\,n-y+1)}$, núcleo $\theta^y(1-\theta)^{n-y}$.
:::

:::paso n Paso 2. Pérdida esperada
? el denominador de la pérdida baja en 1 los dos exponentes.
$$\rho(a,y)\propto\int_0^1(\theta-a)^2\,\theta^{y-1}(1-\theta)^{n-y-1}\,d\theta$$
+ Es la pérdida **cuadrática** con una $\mathcal{BE}(y,\,n-y)$. La minimiza su media
$$\boxed{d(y)=\frac y{y+(n-y)}=\frac yn}$$
:::

:::paso n Paso 3. Los extremos
? si $y=0$, aparece $\theta^{-1}$ y la integral es infinita para todo $a\ne0$.
+ Con $a=0$ se cancela: $\theta^2\cdot\theta^{-1}=\theta$, y la integral es finita
$$\boxed{d(0)=0,\qquad d(n)=1}$$
+ Por el mismo argumento con $1-\theta$. Así que $y/n$ sigue siendo la regla
:::

⚠️ **El solucionario dice** que en los extremos la pérdida es infinita para **todo** $a$ y que no hay mínimo. No es así en $a=0$: abajo se comprueba con $n=5$.

```r
n <- 5
L <- function(a) (n + 1)*integrate(function(t) (t - a)^2*(1 - t)^(n - 1)/t, 0, 1)$value
L(0)                                   # finita
sapply(c(1e-3, 1e-6), function(e)      # con a = 0.1 crece sin límite
  (n + 1)*integrate(function(t) (t - 0.1)^2*(1 - t)^(n - 1)/t, e, 1)$value)
#> [1] 0.2
#> [1] 0.2508989 0.6639314
```
```python
from scipy.integrate import quad
n = 5
L = lambda a, desde: (n + 1)*quad(lambda t: (t - a)**2*(1 - t)**(n - 1)/t, desde, 1, limit=500)[0]
print(round(L(0, 0), 7))                                       # finita
print(round(L(0.1, 1e-3), 7), round(L(0.1, 1e-6), 7))          # con a = 0.1 crece sin límite
#> 0.2
#> 0.2508997 0.6639321
```

### 8. Diferencia de dos proporciones

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 7, ejercicio 12; respuesta en su solucionario, p. 28)
>
> $x\sim$ binomial$(n,\pi)$ e $y\sim$ binomial$(n,\rho)$ independientes, con prioris uniformes. Hallar la regla de Bayes para la pérdida $(\pi-\rho-a)^2$.

:::dist
Fundamental @ BI @ x\mid\pi @ n @ \pi
A priori @ U @ \pi @ 0 @ 1
:::

**Solución**

:::paso n Demostración
? pérdida cuadrática: el estimador es la media posterior de $\pi-\rho$.
+ $\po{\pi\mid x\sim\mathcal{BE}(x+1,n-x+1)}$, con media $\frac{x+1}{n+2}$. Igual para $\rho$
$$\frac{x+1}{n+2}-\frac{y+1}{n+2}$$
+ Se cancelan los 1
$$\boxed{d(x,y)=\frac{x-y}{n+2}}$$
:::

### 9. Estimar con una posterior de dos picos

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 7, ejercicio 13; respuesta en su solucionario, p. 28)
>
> En un ejemplo de Lee, la posterior de una proporción es $\frac{115}{129}\,\mathcal{BE}(10,20)+\frac{14}{129}\,\mathcal{BE}(20,10)$. Estudiar los posibles estimadores puntuales.

:::dist
A priori @ BE @ \theta @ \alpha @ \beta
= Media de una mixtura @ E(\theta)=\sum_jw_j\,E_j(\theta)
:::

**Solución**

:::paso n Solución
? un estimador por cada pérdida.
+ **Cuadrática (media):** $\frac{115}{129}\cdot\frac{10}{30}+\frac{14}{129}\cdot\frac{20}{30}=0.370$
+ **Absoluta (mediana):** se resuelve $F(\theta)=0.5$ en R: 0.343
+ **0-1 (moda):** 0.321
$$\boxed{\text{media }0.370,\quad\text{mediana }0.343,\quad\text{moda }0.321}$$
:::

**Qué significa:** la media se corre hacia el segundo pico; la moda lo ignora. Con dos picos, ningún número solo resume bien: mejor mostrar la curva.

```r
m <- 115/129*1/3 + 14/129*2/3
md <- uniroot(function(t) 115/129*pbeta(t, 10, 20) + 14/129*pbeta(t, 20, 10) - 0.5,
              c(0, 1), tol = 1e-9)$root
mo <- optimize(function(t) 115/129*dbeta(t, 10, 20) + 14/129*dbeta(t, 20, 10),
               c(0, 0.5), maximum = TRUE)$maximum
c(m, md, mo)
#> [1] 0.3695090 0.3429179 0.3214439
```
```python
import numpy as np
from scipy import stats
from scipy.optimize import brentq, minimize_scalar
w = np.array([115/129, 14/129]); d = stats.beta([10, 20], [20, 10])
media = w @ [1/3, 2/3]
mediana = brentq(lambda t: w @ d.cdf(t) - 0.5, 0, 1)
moda = minimize_scalar(lambda t: -w @ d.pdf(t), bounds=(0, 0.5), method='bounded', options={'xatol': 1e-9}).x
print(np.array([media, mediana, moda]).round(7))
#> [0.369509  0.3429179 0.3214533]
```

### 10. La media posterior siempre tiene sesgo

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=109), ejercicio 4.7, p. 99)
>
> Demostrar que la media posterior, con priori propia, no puede ser un estimador insesgado, salvo en casos degenerados.

**Solución**

:::paso n Demostración
? suponer que sí es insesgada y llegar a un caso degenerado. Sea $m(y)=E(\theta\mid y)$.
+ Supuesto: $E[m(y)\mid\theta]=\theta$. Calculamos $E[\theta\,m(y)]$ de dos formas
+ Condicionando en $\theta$: $E\{\theta\,E[m(y)\mid\theta]\}=E(\theta^2)$
+ Condicionando en $y$: $E\{m(y)\,E[\theta\mid y]\}=E[m(y)^2]$
$$E[(m(y)-\theta)^2]=E[m(y)^2]-2E[\theta\,m(y)]+E(\theta^2)=0$$
$$\boxed{m(y)=\theta\text{ con probabilidad 1}}$$
+ Solo pasa si los datos revelan $\theta$ sin error
:::

**Qué significa:** el sesgo no es un defecto: es la priori acercando la estimación al centro. A cambio, baja la varianza.

### 11. Estimar un parámetro que está entre 0 y 1

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=109), ejercicio 4.9, p. 99)
>
> $y\mid\theta\sim\mathcal N(\theta,\sigma^2)$, con $\sigma$ conocida y $\theta\in[0,1]$. Comparar el error cuadrático medio (ECM) de la máxima verosimilitud restringida a $[0,1]$ con el de la media posterior con priori uniforme, cuando $\sigma$ es grande.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ \sigma^2
A priori @ U @ \theta @ 0 @ 1
:::

**Solución**

:::paso n Paso 1. Máxima verosimilitud
? con $\sigma$ enorme, $y$ cae casi siempre fuera de $[0,1]$.
+ El estimador vale 0 o 1, cada uno con probabilidad cercana a 1/2
$$ECM_1\to\tfrac12\theta^2+\tfrac12(1-\theta)^2=\theta^2-\theta+\tfrac12$$
:::

:::paso n Paso 2. Media posterior
? la verosimilitud es casi plana en $[0,1]$: la posterior es casi la uniforme.
+ El estimador es casi siempre 1/2
$$ECM_2\to(\theta-\tfrac12)^2=\theta^2-\theta+\tfrac14$$
$$\boxed{ECM_1-ECM_2\to\tfrac14>0\quad\text{para todo }\theta}$$
:::

```r
set.seed(500)
s <- 5
ecm <- function(th) {
  y <- rnorm(200000, th, s)
  a <- (0 - y)/s
  b <- (1 - y)/s
  media <- y + s*(dnorm(a) - dnorm(b))/(pnorm(b) - pnorm(a))
  c(theta = th, mv = mean((pmin(pmax(y, 0), 1) - th)^2), bayes = mean((media - th)^2))
}
round(t(sapply(c(0, 0.25, 0.5), ecm)), 3)
#>      theta    mv bayes
#> [1,]  0.00 0.447 0.249
#> [2,]  0.25 0.289 0.062
#> [3,]  0.50 0.237 0.000
```
```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(500)
s = 5
for th in [0, 0.25, 0.5]:
    y = rng.normal(th, s, 200000)
    a, b = (0 - y)/s, (1 - y)/s
    F = stats.norm
    media = y + s*(F.pdf(a) - F.pdf(b))/(F.cdf(b) - F.cdf(a))
    print(th, ((y.clip(0, 1) - th)**2).mean().round(3), ((media - th)**2).mean().round(3))   # mv, bayes
#> 0 0.447 0.249
#> 0.25 0.289 0.062
#> 0.5 0.237 0.0
```

## Hipótesis compuestas

### 12. La masa de la partícula Z

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 2; respuesta en su solucionario, p. 12)
>
> La teoría predecía una masa de $93.3\pm0.9$ GeV y los primeros experimentos dieron $93.0\pm1.8$. Hallar los odds a priori y posteriores, y el factor de Bayes, para la hipótesis de que la masa es menor que 93.0.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ 1.8^2
A priori @ N @ \theta @ 93.3 @ 0.9^2
~ Se toma $H_1:\theta<93$ y $H_0:\theta\ge93$, para que $B$ mida la evidencia a favor de lo que se pregunta.
:::

**Solución**

:::paso a Paso 1. Odds a priori
? $\ap{\pi_1=\Pr(\theta<93)}$.
$$\ap{\pi_1=\Phi\left(\tfrac{93-93.3}{0.9}\right)=0.3694},\quad\ap{\frac{\pi_1}{\pi_0}=0.586}$$
:::

:::paso p Paso 2. Posterior
? sumar precisiones: $\frac1{0.81}+\frac1{3.24}=\frac1{0.648}$.
$$\mu_1=0.648\left(\tfrac{93.3}{0.81}+\tfrac{93.0}{3.24}\right)=93.24$$
$$\boxed{\po{\theta\mid y\sim\mathcal N(93.24,\;0.648)}}$$
$$\po{\alpha_1=\Phi\left(\tfrac{93-93.24}{\sqrt{0.648}}\right)=0.3828},\quad\po{\frac{\alpha_1}{\alpha_0}=0.620}$$
:::

:::paso n Paso 3. Factor de Bayes
? cuánto cambiaron los odds.
$$\boxed{B=\frac{0.620}{0.586}=1.06}$$
:::

⚠️ **El solucionario** usa 93.9 en lugar de 93.3 (odds 0.19 y 0.70, $B=3.68$). La 4.ª edición dice 93.3, y es lo que se resuelve aquí.

**Qué significa:** el experimento es poco preciso y casi coincide con la teoría: apenas mueve la creencia.

```r
p1 <- pnorm((93 - 93.3)/0.9)
a1 <- pnorm((93 - 93.24)/sqrt(0.648))
c(previo = p1/(1 - p1), posterior = a1/(1 - a1), B = (a1/(1 - a1))/(p1/(1 - p1)))
#>    previo posterior         B
#> 0.5858953 0.6202131 1.0585733
```
```python
import numpy as np
from scipy import stats
p1 = stats.norm.cdf((93 - 93.3)/0.9)
a1 = stats.norm.cdf((93 - 93.24)/np.sqrt(0.648))
previo, posterior = p1/(1 - p1), a1/(1 - a1)
print(np.array([previo, posterior, posterior/previo]).round(7))
#> [0.5858953 0.6202131 1.0585733]
```

### 13. Una hormona para el trigo

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 3; respuesta en su solucionario, p. 13)
>
> El rendimiento promedio es 100. Con una hormona, doce parcelas dan 140, 103, 73, 171, 137, 91, 81, 157, 146, 69, 121 y 134. Contrastar si la hormona aumenta el rendimiento.

:::dist
Fundamental @ N @ y_i\mid\mu,\sigma^2 @ \mu @ \sigma^2
= Marginal de la media, con priori no informativa @ \po{\mu\mid\y\sim\mathcal T_{n-1}\left(\bar y,\,\tfrac{s^2}n\right)}
:::

**Solución**

:::paso n Paso 1. Hipótesis
? $H_0:\mu\le100$ contra $H_1:\mu>100$.
+ $\bar y=118.58$ y $\frac s{\sqrt n}=9.91$
:::

:::paso p Paso 2. Probabilidad posterior
? el área de la t a cada lado de 100.
$$t=\frac{100-118.58}{9.91}=-1.875$$
$$\boxed{\po{\alpha_0=\Pr(\mu\le100\mid\y)=0.044},\quad\po{\frac{\alpha_1}{\alpha_0}=22}}$$
+ Se elige $H_1$
:::

**Qué significa:** con esta priori, $\alpha_0$ coincide con el valor p de una cola de la prueba t. El solucionario usa la normal y da 0.030.

```r
y <- c(140, 103, 73, 171, 137, 91, 81, 157, 146, 69, 121, 134)
t0 <- (100 - mean(y))/(sd(y)/sqrt(12))
a0 <- pt(t0, 11)
a0
pnorm(t0)   # aproximación del solucionario
#> [1] 0.04379983
#> [1] 0.030409
```
```python
import numpy as np
from scipy import stats
y = np.array([140, 103, 73, 171, 137, 91, 81, 157, 146, 69, 121, 134])
t0 = (100 - y.mean())/(y.std(ddof=1)/np.sqrt(12))
print(stats.t.cdf(t0, 11).round(8))
print(stats.norm.cdf(t0).round(8))   # aproximación del solucionario
#> 0.04379983
#> 0.030409
```

### 14. Proporción de artículos defectuosos

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 7, ejercicio 15; respuesta en su solucionario, p. 29)
>
> La priori de la proporción de defectuosos es beta(2, 12). En una muestra de 6 no hay ninguno. Contrastar $H_0:\theta<0.1$ con **a.** la pérdida 0-1 y **b.** una pérdida de 1 por aceptar $H_0$ siendo falsa y de 2 por rechazarla siendo cierta.

:::dist
Fundamental @ B @ y_i\mid\theta @ \theta
A priori @ BE @ \theta @ 2 @ 12
:::

**Solución**

:::paso p Paso 1. Posterior
? 0 éxitos y 6 fracasos.
$$\ve{(1-\theta)^6}\cdot\ap{\theta(1-\theta)^{11}}=\theta(1-\theta)^{17}\;\Rightarrow\;\boxed{\po{\theta\mid\y\sim\mathcal{BE}(2,18)}}$$
:::

:::paso n Paso 2. Probabilidad de $H_0$
? integrar $342\,\theta(1-\theta)^{17}$ entre 0 y 0.1, por partes.
$$\po{\alpha_0=1-(0.9)^{18}(1+18\cdot0.1)=0.580}$$
+ A priori era 0.379. Y $\alpha_1=0.420$
:::

:::paso n Paso 3. Decidir
? la pérdida esperada de cada acción.
+ **a.** $\rho(a_0)=\alpha_1=0.420$ y $\rho(a_1)=\alpha_0=0.580$
+ **b.** $\rho(a_0)=1\cdot\alpha_1=0.420$ y $\rho(a_1)=2\,\alpha_0=1.159$
$$\boxed{\text{en los dos casos se acepta }H_0}$$
:::

⚠️ **El solucionario concluye $H_1$ en los dos**, aunque calcula la misma probabilidad, 0.580, para $H_0$. Con pérdida 0-1 se elige la más probable, así que es un error.

**(añadido)** $B=\frac{0.725}{1.641}=0.44$: los datos favorecen a $H_0$.

```r
p0 <- pbeta(0.1, 2, 12)
a0 <- pbeta(0.1, 2, 18)
c(p0, a0)
#> [1] 0.378655 0.579735
```
```python
from scipy import stats
print(stats.beta.cdf(0.1, 2, 12).round(7), stats.beta.cdf(0.1, 2, 18).round(7))
#> 0.378655 0.579735
```

### 15. Cuando la priori ya favorece mucho a una hipótesis

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 1; respuesta en su solucionario, p. 12)
>
> Demostrar que si $\pi_0$ es cercana a 1, entonces $1-\alpha_0\approx(1-\pi_0)\,B$, y dar el término siguiente.

:::dist
= Definición del curso @ B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}
:::

**Solución**

:::paso n Demostración
? despejar $\alpha_0$.
+ $\frac{\alpha_1}{\alpha_0}=B\,\frac{1-\pi_0}{\pi_0}$ y $\alpha_1=1-\alpha_0$
$$\alpha_0=\left[1+B\,\tfrac{1-\pi_0}{\pi_0}\right]^{-1}$$
+ Sea $h=1-\pi_0$, chico. $\frac h{1-h}\approx h+h^2$ y $(1+u)^{-1}\approx1-u+u^2$
$$\boxed{1-\alpha_0\approx Bh+(B-B^2)\,h^2}$$
:::

**Qué significa:** si $H_1$ parecía casi imposible, un factor de Bayes de 10 multiplica su probabilidad por 10, y aun así puede seguir siendo chica. En Lee sale $B^{-1}$, porque su factor es el inverso.

## Hipótesis puntuales

### 16. Dos contrastes con un intervalo

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 4; respuesta en su solucionario, p. 13)
>
> Si dos genes están en cromosomas distintos, un evento tiene probabilidad 3/16. Ocurre 56 veces en 300. ¿Hay evidencia contra ese valor? Usar el método de Lindley: rechazar si el valor queda fuera del intervalo.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 5; respuesta en su solucionario, p. 13): en las primeras seis páginas de un borrador hay 15 erratas en total. Con priori de referencia para la Poisson, ¿se rechaza que la media sea 3? Usar un intervalo del 90 %.

:::dist
Fundamental @ BI @ y\mid\theta @ 300 @ \theta
Fundamental @ P @ y_i\mid\lambda @ \lambda
~ Lee usa intervalos de máxima densidad en una escala transformada. Aquí son centrales.
:::

**Solución**

:::paso p Paso 1. Genes
? con priori uniforme, $\po{\theta\mid y\sim\mathcal{BE}(57,245)}$.
+ Intervalo del 95 %: $(0.147,\;0.235)$, y $\frac3{16}=0.1875$
$$\boxed{\text{está dentro: no se rechaza}}$$
:::

:::paso p Paso 2. Erratas
? con Jeffreys, $\ap{\lambda^{-1/2}}$, y $\sum y_i=15$, $n=6$.
$$\po{\lambda\mid\y\sim\mathcal G(15.5,\,6)}$$
+ Intervalo del 90 %: $(1.61,\;3.75)$. El solucionario da (1.65, 3.82)
$$\boxed{\text{contiene al 3: no se rechaza}}$$
:::

**Qué significa:** el método es simple, pero no da la probabilidad de $H_0$. Con una priori continua, esa probabilidad es 0.

```r
i1 <- qbeta(c(0.025, 0.975), 57, 245)
i2 <- qgamma(c(0.05, 0.95), 15.5, 6)
i1
i2
#> [1] 0.1466967 0.2346898
#> [1] 1.606714 3.748779
```
```python
from scipy import stats
print(stats.beta.ppf([0.025, 0.975], 57, 245).round(7))
print(stats.gamma.ppf([0.05, 0.95], 15.5, scale=1/6).round(6))
#> [0.1466967 0.2346898]
#> [1.606714 3.748779]
```

### 17. Las arvejas de Mendel

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 11; respuesta en su solucionario, p. 14)
>
> Mendel obtuvo 5474 semillas lisas y 1850 rugosas. Su teoría predice 3 a 1. ¿Los datos la confirman?

:::dist
Fundamental @ BI @ y\mid\theta @ 7324 @ \theta
= Priori con masa en un punto @ \ap{\Pr(\theta=\tfrac34)=\pi_0},\quad\ap{\theta\mid H_1\sim\mathcal U(0,1)}
:::

> **💡 Pistas**
>
> - Marginal bajo $H_1$ con priori uniforme: $\frac1{n+1}$ (ejercicio 2.5 de Gelman, en el complemento del capítulo 2).

**Solución**

:::paso n Paso 1. Marginal de cada hipótesis
? la probabilidad de $y=5474$ con $n=7324$.
$$f(y\mid H_0)=\binom{7324}{5474}(\tfrac34)^{5474}(\tfrac14)^{1850}=0.00941$$
$$f(y\mid H_1)=\int_0^1\binom ny\theta^y(1-\theta)^{n-y}d\theta=\frac1{7325}=0.000137$$
:::

:::paso n Paso 2. Factor de Bayes
? el cociente.
$$B=\frac{0.000137}{0.00941}=0.0145,\qquad B_{01}=69$$
+ Con $\pi_0=\frac12$
$$\boxed{\po{\alpha_0=\frac{B_{01}}{1+B_{01}}=0.986}}$$
:::

**Qué significa:** los datos apoyan mucho la teoría. El solucionario usa $z=-0.51$ y solo dice «no significativo»; el factor de Bayes, en cambio, sí mide el apoyo a $H_0$.

```r
f0 <- dbinom(5474, 7324, 0.75)
c(f0 = f0, B01 = f0*7325, z = (5474 - 5493)/sqrt(7324*0.75*0.25))
#>           f0          B01            z
#>  0.009409616 68.925438369 -0.512718275
```
```python
import numpy as np
from scipy import stats
f0 = stats.binom.pmf(5474, 7324, 0.75)
print(f0.round(8), (f0*7325).round(6), ((5474 - 5493)/np.sqrt(7324*0.75*0.25)).round(7))   # f0, B01, z
#> 0.00940962 68.925438 -0.5127183
```

### 18. El mínimo apoyo que puede tener la hipótesis nula

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 15; respuesta en su solucionario, p. 15)
>
> $y\sim$ binomial$(n,\theta)$, con $H_0:\theta=\theta_0$ y $H_1:\theta\ne\theta_0$.
>
> **a.** Hallar una cota para el factor de Bayes y para $\alpha_0$ que valga con cualquier priori bajo $H_1$.
>
> **b.** Con $n=20$, $\theta_0=\frac12$, $y=15$ y $\pi_0=\frac12$, compararla con el valor p de dos colas.

:::dist
Fundamental @ BI @ y\mid\theta @ n @ \theta
:::

**Solución**

:::paso n Paso 1 (a). Cota
? lo más que pueden dar los datos a $H_1$.
+ La marginal bajo $H_1$ es un promedio de la verosimilitud: no supera su máximo, en $\hat\theta=\frac yn$
$$\boxed{B_{01}\ge\left(\frac{\theta_0}{\hat\theta}\right)^y\left(\frac{1-\theta_0}{1-\hat\theta}\right)^{n-y}},\qquad\alpha_0\ge\left[1+\frac{1-\pi_0}{\pi_0\,B_{01}}\right]^{-1}$$
:::

:::paso n Paso 2 (b). Reemplazar
? $\hat\theta=0.75$.
$$B_{01}\ge\left(\tfrac{0.5}{0.75}\right)^{15}\left(\tfrac{0.5}{0.25}\right)^5=\frac{2^{20}}{3^{15}}=0.0731$$
$$\boxed{\alpha_0\ge0.0681,\qquad\text{valor p}=0.0414}$$
:::

**Qué significa:** aun con la priori más desfavorable, $H_0$ tiene más probabilidad que el valor p. El valor p **no** es la probabilidad de $H_0$.

```r
b <- 2^20/3^15
p <- 2*(1 - pbinom(14, 20, 0.5))
c(b, b/(1 + b), p)
#> [1] 0.07307706 0.06810048 0.04138947
```
```python
import numpy as np
from scipy import stats
b = 2**20/3**15
p = 2*stats.binom.sf(14, 20, 0.5)
print(np.array([b, b/(1 + b), p]).round(8))
#> [0.07307706 0.06810048 0.04138947]
```

### 19. La cota en el caso normal

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 9; respuesta en su solucionario, p. 13)
>
> $\bar y\sim\mathcal N(\theta,\frac{\sigma^2}n)$, $H_0:\theta=\theta_0$ y, bajo $H_1$, $\theta\sim\mathcal N(\theta_0,\psi)$. Sea $z=\frac{\bar y-\theta_0}{\sigma/\sqrt n}$. Demostrar que si $|z|\ge1$, entonces $B_{01}\ge\sqrt e\,|z|\,e^{-z^2/2}$ para cualquier $\psi$.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 10; respuesta en su solucionario, p. 13): con $\psi=\sigma^2$ y $z$ fijo, ¿para qué $n$ es mínima la probabilidad de $H_0$?

:::dist
Fundamental @ N @ \bar y\mid\theta @ \theta @ \tfrac{\sigma^2}{n}
A priori @ N @ \theta\mid H_1 @ \theta_0 @ \psi
:::

**Solución**

:::paso n Paso 1. Marginal bajo $H_1$
? normal con varianza $v=\psi+\frac{\sigma^2}n$.
$$f_1(\bar y)=(2\pi v)^{-1/2}\exp\left\{-\frac{(\bar y-\theta_0)^2}{2v}\right\}$$
+ Derivamos el logaritmo respecto de $v$: $-\frac1{2v}+\frac{(\bar y-\theta_0)^2}{2v^2}=0$, luego $v=(\bar y-\theta_0)^2=z^2\frac{\sigma^2}n$
+ Es decir, $\psi=(z^2-1)\frac{\sigma^2}n$, que existe si $|z|\ge1$
:::

:::paso n Paso 2. Cota
? dividir la marginal bajo $H_0$ entre ese máximo.
$$B_{01}\ge\frac{\left(2\pi\frac{\sigma^2}n\right)^{-1/2}e^{-z^2/2}}{\left(2\pi z^2\frac{\sigma^2}n\right)^{-1/2}e^{-1/2}}$$
+ Tachamos $2\pi\frac{\sigma^2}n$. Queda
$$\boxed{B_{01}\ge\sqrt e\,|z|\,e^{-z^2/2}}$$
+ Con $z=1.96$ y $\pi_0=\frac12$: $B_{01}\ge0.473$ y $\alpha_0\ge0.321$
:::

:::paso n Paso 3. El n que más perjudica a $H_0$
? con $\psi=\sigma^2$, igualar $\sigma^2=(z^2-1)\frac{\sigma^2}n$.
$$\boxed{n=z^2-1}$$
+ Es aproximado, porque $n$ es entero. Con $z=1.96$, $n\approx3$
:::

**Qué significa:** un resultado «significativo al 5 %» deja a $H_0$ con al menos 32 % de probabilidad, no 5 %.

```r
b <- sqrt(exp(1))*1.96*exp(-1.96^2/2)
c(b, b/(1 + b))
#> [1] 0.4733806 0.3212888
```
```python
import numpy as np
b = np.sqrt(np.e)*1.96*np.exp(-1.96**2/2)
print(np.array([b, b/(1 + b)]).round(7))
#> [0.4733806 0.3212888]
```

### 20. Paradoja de Lindley con priori uniforme

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 13; respuesta en su solucionario, p. 14)
>
> Repetir el contraste puntual normal cuando, bajo $H_1$, $\theta$ es uniforme en $(\theta_0-\frac\tau2,\,\theta_0+\frac\tau2)$ con $\tau^2$ mucho mayor que $\frac{\sigma^2}n$. Comparar con la priori normal.

:::dist
Fundamental @ N @ \bar y\mid\theta @ \theta @ \tfrac{\sigma^2}{n}
A priori @ U @ \theta\mid H_1 @ \theta_0-\tfrac\tau2 @ \theta_0+\tfrac\tau2
:::

**Solución**

:::paso n Paso 1. Marginal bajo $H_1$
? $\frac1\tau$ por la integral de la normal en el intervalo, que es casi 1.
$$f_1(\bar y)\approx\frac1\tau$$
:::

:::paso n Paso 2. Factor de Bayes
? dividir.
$$\boxed{B_{01}\approx\sqrt{\frac{n\,\tau^2}{2\pi\sigma^2}}\;e^{-z^2/2}}$$
+ Con priori $\mathcal N(\theta_0,\psi)$ y $n$ grande, sale $\sqrt{\frac{n\psi}{\sigma^2}}\,e^{-z^2/2}$: la misma forma. Coinciden si $\tau^2=2\pi\psi$
:::

**Qué significa:** con $z$ fijo, $B_{01}$ crece como $\sqrt n$. Un mismo $z=1.96$ rechaza $H_0$ en la prueba clásica y, con $n$ grande, la **apoya** en la bayesiana. Y si $\tau\to\infty$, $B_{01}\to\infty$: con una priori impropia no se puede contrastar un punto.

### 21. Normal: varianza conocida o desconocida

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 16; respuesta en su solucionario, p. 15)
>
> En 12 observaciones, la media es 1.2 y la varianza muestral, 1.1. Comparar los factores de Bayes para $H_0:\theta=0$ si **a.** la varianza es desconocida y **b.** se sabe que es 1.

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 5, ejercicio 2; respuesta en su solucionario, p. 16): con los datos de los dos analistas (complemento del capítulo 3: $n=9$, $\bar w=0.0533$, $s=0.0789$), contrastar que no hay diferencia.

:::dist
Fundamental @ N @ y_i\mid\theta,\sigma^2 @ \theta @ \sigma^2
A priori @ N @ \theta\mid H_1,\sigma^2 @ 0 @ \sigma^2
= Marginal, con $f(\sigma^2)\propto1/\sigma^2$ @ B_{01}=\sqrt{1+n}\left[\frac{1+\frac{t^2}\nu}{1+\frac{t^2}{\nu(1+n)}}\right]^{-\frac{\nu+1}2}
~ Esa última fórmula es de Lee: no está en las diapositivas.
:::

**Solución**

:::paso n Paso 1 (b). Varianza conocida
? cociente de $\mathcal N(0,\frac1{12})$ y $\mathcal N(0,1+\frac1{12})$ en 1.2.
+ $z=1.2\sqrt{12}=4.16$
$$\boxed{B_{01}=\sqrt{13}\,\exp\left\{-\tfrac{4.16^2}2\cdot\tfrac{12}{13}\right\}=0.0012}$$
:::

:::paso n Paso 2 (a). Varianza desconocida
? $t=\frac{1.2}{\sqrt{1.1/12}}=3.96$, con $\nu=11$.
$$\boxed{B_{01}=0.033},\qquad B=30$$
+ Las dos rechazan $H_0$. Al no conocer $\sigma^2$, la evidencia es menos fuerte
:::

:::paso n Paso 3. Los dos analistas
? $t=\frac{0.0533}{0.0789/3}=2.03$, con $\nu=8$.
$$\boxed{B_{01}=0.61},\quad\alpha_0=0.38\text{ si }\pi_0=\tfrac12$$
+ Casi empate, aunque el intervalo del 90 % dejaba fuera al 0
:::

```r
B <- function(t, n) {
  v <- n - 1
  sqrt(1 + n)*((1 + t^2/v)/(1 + t^2/(v*(1 + n))))^(-(v + 1)/2)
}
bb <- dnorm(1.2, 0, sqrt(1/12))/dnorm(1.2, 0, sqrt(1 + 1/12))
tw <- 0.0533/(0.0789/3)
c(b = bb, a = B(1.2/sqrt(1.1/12), 12), analistas = B(tw, 9))
#>          b          a  analistas
#> 0.00123967 0.03288272 0.61384171
```
```python
import numpy as np
from scipy import stats
def B(t, n):
    v = n - 1
    return np.sqrt(1 + n)*((1 + t**2/v)/(1 + t**2/(v*(1 + n))))**(-(v + 1)/2)
b = stats.norm.pdf(1.2, 0, np.sqrt(1/12))/stats.norm.pdf(1.2, 0, np.sqrt(1 + 1/12))
print(b.round(9), B(1.2/np.sqrt(1.1/12), 12).round(9), B(0.0533/(0.0789/3), 9).round(7))
#> 0.00123967 0.032882721 0.6138417
```

### 22. ¿El valor p y el factor de Bayes se contradicen?

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 17; respuesta en su solucionario, p. 15)
>
> En un contraste puntual, $t=2.4$ con 8 grados de libertad. Según la regla de Good que cita Lee, con valor p igual a $P$ el factor a favor de $H_1$ debería estar entre $\frac1{30P}$ y $\frac3{10P}$; si no, hay que «volver a pensar». ¿Es el caso?

**Solución**

:::paso n Solución
? calcular las dos medidas, con $n=9$.
+ Valor p de dos colas: $P=0.0432$. Rango: (0.77, 6.95)
+ $B=2.65$, con la fórmula del ejercicio anterior
$$\boxed{\text{está dentro: no hace falta volver a pensar}}$$
:::

```r
p <- 2*pt(-2.4, 8)
b <- 1/(sqrt(10)*((1 + 2.4^2/8)/(1 + 2.4^2/80))^(-4.5))
c(p, b)
#> [1] 0.04317673 2.65461459
```
```python
import numpy as np
from scipy import stats
p = 2*stats.t.cdf(-2.4, 8)
b = 1/(np.sqrt(10)*((1 + 2.4**2/8)/(1 + 2.4**2/80))**-4.5)
print(p.round(8), b.round(7))
#> 0.04317673 2.6546146
```

### 23. Parar cuando uno quiera

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 7, ejercicio 6; respuesta en su solucionario, p. 27)
>
> Se muestrea de una $\mathcal N(\theta,1)$ y se quiere contrastar $H_0:\theta=0$. El investigador dice que usó una regla de parada y obtuvo 3, −1, 2 y 1. ¿Qué concluyen un frecuentista y un bayesiano?

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 7, ejercicio 7; respuesta en su solucionario, p. 27): en una muestra de Poisson, se para en la observación $n$ con una probabilidad que depende solo de los datos vistos. Salen 3, 1, 2, 5 y 7 y se para. Hallar la verosimilitud de $\lambda$.

:::dist
Fundamental @ N @ y_i\mid\theta @ \theta @ 1
Fundamental @ P @ y_i\mid\lambda @ \lambda
:::

**Solución**

:::paso n Paso 1. Contraste
? $\bar y=1.25$, $n=4$, $z=1.25\sqrt4=2.5$.
+ **Frecuentista:** con $n$ fijo, valor p de 0.012. Pero depende de la regla de parada: sin conocerla no se puede calcular
+ **Bayesiano:** la regla no importa. Con $\theta\mid H_1\sim\mathcal N(0,1)$
$$B_{01}=\sqrt5\,\exp\left\{-\tfrac{2.5^2}2\cdot\tfrac45\right\}=\sqrt5\,e^{-2.5}=0.184$$
:::

:::paso v Paso 2. Poisson
? las probabilidades de seguir y parar no tienen $\lambda$: son constantes y se tachan.
$$\boxed{\ve{L(\lambda)\propto\lambda^{3+1+2+5+7}e^{-5\lambda}=\lambda^{18}e^{-5\lambda}}}$$
:::

⚠️ **Dos diferencias con el solucionario:** en el primero da $B_{01}=1.07$ y aquí sale 0.184; en el segundo escribe $\lambda^{10}$, pero los datos suman 18.

```r
b <- dnorm(1.25, 0, 1/2)/dnorm(1.25, 0, sqrt(1 + 1/4))
c(B01 = b, alfa0 = b/(1 + b))
#>       B01     alfa0
#> 0.1835476 0.1550826
```
```python
import numpy as np
from scipy import stats
b = stats.norm.pdf(1.25, 0, 1/2)/stats.norm.pdf(1.25, 0, np.sqrt(1 + 1/4))
print(b.round(7), (b/(1 + b)).round(7))
#> 0.1835476 0.1550826
```

### 24. El vidrio roto

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 12; respuesta en su solucionario, p. 14)
>
> Un vidrio de la escena tiene índice de refracción $x\sim\mathcal N(\theta_1,\sigma^2)$ y uno hallado en un sospechoso, $y\sim\mathcal N(\theta_2,\sigma^2)$. Las prioris de $\theta_1$ y $\theta_2$ son $\mathcal N(\mu,\psi)$ con $\psi$ mucho mayor que $\sigma^2$. Hallar el factor de Bayes para $H_0:\theta_1=\theta_2$, y evaluarlo si $\sqrt\psi/\sigma=100$, $x$ e $y$ difieren en dos desviaciones y su promedio es $\mu$.

:::dist
Fundamental @ N @ x\mid\theta_1 @ \theta_1 @ \sigma^2
A priori @ N @ \theta_1 @ \mu @ \psi
:::

> **💡 Pistas**
>
> - Cambia a $u=x-y$ y $z=\frac{x+y}2$. Son independientes bajo las dos hipótesis.

**Solución**

:::paso n Paso 1. Bajo $H_0$
? el mismo $\theta$ para los dos: al restar, se cancela.
$$u\sim\mathcal N(0,2\sigma^2),\qquad z\sim\mathcal N(\mu,\psi+\tfrac{\sigma^2}2)\approx\mathcal N(\mu,\psi)$$
:::

:::paso n Paso 2. Bajo $H_1$
? dos $\theta$ independientes.
$$u\sim\mathcal N(0,2\psi+2\sigma^2)\approx\mathcal N(0,2\psi),\qquad z\approx\mathcal N(\mu,\tfrac\psi2)$$
:::

:::paso n Paso 3. Cociente
? dividir las densidades de $(u,z)$.
$$\boxed{B_{01}\approx\sqrt{\frac\psi{2\sigma^2}}\,\exp\left\{-\frac{u^2}{4\sigma^2}+\frac{(z-\mu)^2}{2\psi}\right\}}$$
+ Con $u=2\sqrt{2\sigma^2}$ y $z=\mu$
$$B_{01}=\frac{100}{\sqrt2}\,e^{-2}=9.57$$
:::

**Qué significa:** la prueba clásica rechaza que sean del mismo vidrio ($2>1.96$). La bayesiana multiplica casi por 10 los odds de que **sí** lo sean: si fueran distintos, sería una gran coincidencia que estuvieran tan cerca.

### 25. ¿Qué tan cerca es «puntual»?

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 6; respuesta en su solucionario, p. 13)
>
> $z=\frac{\bar y-\theta_0}{\sigma/\sqrt n}=2.5$ y $n=100$. ¿Qué tan cerca de $\theta_0$ debe estar $\theta$ para que la verosimilitud cambie menos de 10 %?

> **Continuación** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 4, ejercicio 8; respuesta en su solucionario, p. 13): para $y_i\sim\mathcal N(0,\sigma^2)$, hallar cuánto cambia la verosimilitud de $\sigma^2$ en el intervalo $(\sigma_0^2-\varepsilon,\,\sigma_0^2+\varepsilon)$.

:::dist
Fundamental @ N @ \bar y\mid\theta @ \theta @ \tfrac{\sigma^2}{n}
:::

**Solución**

:::paso v Paso 1. Media
? el cociente de verosimilitudes en $\theta_0+\delta$ y en $\theta_0$.
$$\frac{L(\theta_0+\delta)}{L(\theta_0)}\approx\exp\left\{\frac{z\,\delta}{\sigma/\sqrt n}\right\}$$
+ (tachamos el término en $\delta^2$, por chico). Igualamos a 1.1
$$\boxed{\delta=\frac{\log1.1}{2.5}\cdot\frac\sigma{10}=0.0038\,\sigma}$$
:::

:::paso v Paso 2. Varianza
? derivar $\log L=-\frac n2\log\sigma^2-\frac{\sum y_i^2}{2\sigma^2}$ y multiplicar por el ancho, $2\varepsilon$.
$$\frac{d\log L}{d\sigma^2}=\frac n{2\sigma_0^2}\left(\frac{\sum y_i^2/n}{\sigma_0^2}-1\right)$$
$$\boxed{\text{factor}\approx\exp\left\{\frac{n\varepsilon}{\sigma_0^2}\left(\frac{\sum y_i^2/n}{\sigma_0^2}-1\right)\right\}}$$
:::

⚠️ **En el primero, el solucionario da $0.006\,\sigma$**, pero sus propios números, $\frac{0.048}{10\cdot2.5}$, dan 0.0019 a cada lado (10 % entre los dos extremos). Midiendo desde $\theta_0$, como pide el enunciado, es 0.0038.

**Qué significa:** una hipótesis puntual representa un intervalo muy angosto alrededor de $\theta_0$. Con más datos, ese intervalo tiene que ser todavía más chico.

## Intervalos y aproximaciones

### 26. Cobertura de los intervalos posteriores

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=110), ejercicio 4.15, p. 100)
>
> **a.** Demostrar que si $\theta$ se saca de la priori e $y$ del modelo, el intervalo posterior del 50 % contiene a $\theta$ con probabilidad 50 %.
>
> **b.** Con $\theta\sim\mathcal N(0,4)$ e $y\mid\theta\sim\mathcal N(\theta,1)$, hallar la cobertura si el valor real es $\theta=1$.
>
> **c.** Ver cómo cambia con el valor real $\theta_0$.

:::dist
Fundamental @ N @ y\mid\theta @ \theta @ 1
A priori @ N @ \theta @ 0 @ 4
:::

**Solución**

:::paso n Paso 1 (a). En promedio
? condicionar en $y$. Sea $C(y)$ el intervalo.
+ Por construcción, $\Pr(\theta\in C(y)\mid y)=0.5$ para **cada** $y$. Promediando
$$\boxed{\Pr(\theta\in C(y))=E[\Pr(\theta\in C(y)\mid y)]=0.5}$$
:::

:::paso p Paso 2 (b). Con θ fijo
? la posterior es $\po{\mathcal N(0.8y,\,0.8)}$; el intervalo, $0.8y\pm0.6745\sqrt{0.8}$.
+ Contiene a 1 si $|0.8y-1|<0.6033$, es decir, $0.496<y<2.004$, con $y\sim\mathcal N(1,1)$
$$\boxed{\Phi(1.004)-\Phi(-0.504)=0.535}$$
:::

:::paso n Paso 3 (c). Según el valor real
? repetir con otros $\theta_0$.
+ Es máxima en 0 y cae al alejarse: la priori tira hacia 0
:::

**Qué significa:** el 50 % se cumple **en promedio sobre la priori**, no para cada valor de $\theta$. Un intervalo de confianza garantiza lo segundo.

```r
cob <- function(t) {
  h <- qnorm(0.75)*sqrt(0.8)
  pnorm((t + h)/0.8 - t) - pnorm((t - h)/0.8 - t)
}
th <- c(0, 1, 2, 4, 6)
round(rbind(theta = th, cobertura = cob(th)), 3)
integrate(function(t) cob(t)*dnorm(t, 0, 2), -Inf, Inf)$value   # promedio
#>            [,1]  [,2]  [,3]  [,4]  [,5]
#> theta     0.000 1.000 2.000 4.000 6.000
#> cobertura 0.549 0.535 0.495 0.363 0.216
#> [1] 0.5
```
```python
import numpy as np
from scipy import stats
from scipy.integrate import quad
F = stats.norm.cdf
h = stats.norm.ppf(0.75)*np.sqrt(0.8)
cob = lambda t: F((t + h)/0.8 - t) - F((t - h)/0.8 - t)
print(cob(np.array([0, 1, 2, 4, 6])).round(3))   # con theta = 0, 1, 2, 4 y 6
print(round(quad(lambda t: cob(t)*stats.norm.pdf(t, 0, 2), -np.inf, np.inf)[0], 7))   # promedio
#> [0.549 0.535 0.495 0.363 0.216]
#> 0.5
```

### 27. Reportar cero si no es significativo

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=110), ejercicio 4.11, p. 100)
>
> Una costumbre: estimar $\theta$ con $\bar y$ si $\bar y\ge1.96\frac\sigma{\sqrt n}$, y con 0 si no. ¿Puede verse como resumen de una posterior con alguna priori?

:::dist
Fundamental @ N @ \bar y\mid\theta @ \theta @ \tfrac{\sigma^2}{n}
= Priori con masa en un punto @ \ap{\Pr(\theta=0)=\pi_0},\quad\ap{f(\theta\mid\theta\ne0)=c}
:::

**Solución**

:::paso p Demostración
? una mezcla: masa en 0 y priori plana fuera de 0.
+ Marginal si $\theta=0$: $f_0=\sqrt{\frac n{2\pi\sigma^2}}\,e^{-z^2/2}$. Si $\theta\ne0$: $c$
$$\po{\Pr(\theta=0\mid\bar y)}=\frac{\pi_0f_0}{\pi_0f_0+(1-\pi_0)c}$$
+ Baja cuando $|z|$ crece. Se elige $c$ para que valga 1/2 justo en $|z|=1.96$
$$c=\frac{\pi_0}{1-\pi_0}\sqrt{\frac n{2\pi\sigma^2}}\,e^{-1.96^2/2}$$
+ Entonces: si $|z|<1.96$ gana $\theta=0$ y se reporta 0. Si no, la posterior es $\mathcal N(\bar y,\frac{\sigma^2}n)$ y se reporta su moda, $\bar y$
:::

**Qué significa:** sí se puede, pero con una priori rara: $c$ depende de $n$, o sea, la creencia previa cambiaría con el tamaño de la muestra. (El enunciado es de una cola; para copiarlo exacto, la parte plana va solo en $\theta>0$.)

### 28. Media y desviación de un cociente

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=109), ejercicio 4.5, p. 99)
>
> $x$ tiene media 4 y desviación 1; $y$, media 3 y desviación 2; son independientes.
>
> **a.** Con normales, hallar por simulación la media y la desviación de $y/x$.
>
> **b.** Hallarlas de forma aproximada, sin simular.
>
> **c.** ¿Qué hace falta para que la aproximación sirva?

**Solución**

:::paso n Paso 1 (b). Aproximación de Taylor
? desarrollar $g=\frac yx$ alrededor de las medias $(4,3)$.
+ Derivadas: $\frac{\partial g}{\partial y}=\frac14$, $\frac{\partial g}{\partial x}=-\frac3{16}$, $\frac{\partial^2g}{\partial x^2}=\frac{2\cdot3}{64}$
$$E(g)\approx\frac34+\frac12\cdot\frac6{64}\cdot1=0.797$$
$$V(g)\approx\frac{4}{16}+\frac9{256}=0.285\;\Rightarrow\;\boxed{\text{media }0.80,\;DE\;0.53}$$
:::

:::paso n Paso 2 (a y c). Simular
? comparar y ver el problema.
+ La media y la desviación simuladas cambian mucho de una semilla a otra. Con normales, $x$ puede caer cerca de 0 y el cociente **no tiene** media ni varianza
+ La aproximación sirve si $x$ casi no puede acercarse a 0: su desviación debe ser chica frente a su media. La mediana y el rango intercuartil sí son estables
:::

```r
for (s in c(500, 600, 700)) {
  set.seed(s)
  g <- rnorm(1000000, 3, 2)/rnorm(1000000, 4, 1)
  print(round(c(media = mean(g), DE = sd(g), mediana = median(g), RIC = IQR(g)), 2))
}
#>   media      DE mediana     RIC
#>    0.81    5.03    0.75    0.73
#>   media      DE mediana     RIC
#>    0.81    3.04    0.75    0.73
#>   media      DE mediana     RIC
#>    0.81    1.05    0.75    0.73
```
```python
import numpy as np
for s in [500, 600, 700]:
    rng = np.random.default_rng(s)
    g = rng.normal(3, 2, 1000000)/rng.normal(4, 1, 1000000)
    q1, q2, q3 = np.quantile(g, [0.25, 0.5, 0.75])
    print(np.array([g.mean(), g.std(ddof=1), q2, q3 - q1]).round(2))   # media, DE, mediana, RIC
#> [0.81 4.97 0.75 0.73]
#> [0.81 1.84 0.75 0.73]
#> [0.81 3.15 0.75 0.73]
```

### 29. ¿Cómo puede ser normal θ y también su transformación?

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=109), ejercicio 4.4, p. 99)
>
> Cuando $n\to\infty$, la posterior de $\theta$ tiende a la normal, y también la de $\phi=g(\theta)$. Pero transformar una normal con una función no lineal no da una normal. ¿Cómo pueden valer las dos cosas?

**Solución**

:::paso n Respuesta
? qué pasa con el ancho de la posterior.
+ La varianza posterior tiende a 0: toda la probabilidad queda en un intervalo diminuto alrededor de $\theta_0$
+ Ahí, $g$ es casi una recta
$$g(\theta)\approx g(\theta_0)+g'(\theta_0)(\theta-\theta_0)$$
$$\boxed{\text{una función lineal de una normal sí es normal}}$$
:::

### 30. Dos críticas a la inferencia bayesiana

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=110), ejercicio 4.13, p. 100)
>
> «Si la priori es débil, ¿para qué usarla? Si es fuerte, ¿para qué juntar datos? Y si está en medio, el bayesianismo esquiva el problema.» Comentar.

> **Continuación** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=110), ejercicio 4.14, p. 100): «La gente cree los resultados que apoyan lo que ya pensaba, y los métodos bayesianos fomentan eso.» Comentar.

**Solución**

:::paso n Una respuesta posible
? son preguntas abiertas: estas son ideas para defender una postura.
+ **Priori débil:** aun así la inferencia da probabilidades directas sobre $\theta$ y predictivas, y permite modelos con muchos parámetros
+ **Priori fuerte:** los datos sirven para comprobarla. Con suficientes, la verosimilitud manda
+ **En medio:** es el caso normal, y no se esquiva nada: el peso de cada parte está escrito y se puede discutir, como en $\mu_n=\frac{k_0\mu_0+n\bar y}{k_0+n}$
+ **Preconcepciones:** la priori es explícita, se puede cambiar y repetir el análisis. Lo indisciplinado es tenerla y no decirlo
:::

## Fuentes

### 31. Libros citados

Los enunciados son adaptaciones en español; las soluciones se escribieron con las etapas del curso.

- **[Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf).** Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A. y Rubin, D. B. *Bayesian Data Analysis*, 3.ª ed. CRC Press, Taylor & Francis. Las páginas son las de la edición impresa. Los autores ofrecen el PDF gratis para uso no comercial: al hacer clic en la cita se abre en esa página.
- **[Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm).** Lee, P. M. *Bayesian Statistics: An Introduction*, 4.ª ed. John Wiley & Sons. No está gratis en línea: el enlace lleva a la página del autor. Se consultó la edición electrónica, que **no trae número de página**: por eso se cita el capítulo y el ejercicio.
- **Solucionario de Gelman.** Gelman, A., Carlin, J., Stern, H. y Charnigo, R. *Solutions to some exercises from Bayesian Data Analysis, first edition* (3 de enero de 2003). Sigue la numeración de la 1.ª edición.
- **Solucionario de Lee.** Lee, P. M. *Appendix D: Answers to Exercises*, de *Bayesian Statistics: An Introduction*, 3.ª ed. Las páginas citadas son las de ese documento.

Donde el solucionario no coincide con el cálculo, hay un aviso ⚠️ con la explicación.

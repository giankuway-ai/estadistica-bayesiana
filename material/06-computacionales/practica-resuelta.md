# Métodos computacionales: práctica resuelta

## Práctica Dirigida 6 resuelta

### 1. Pregunta 1a: posterior del número de teleféricos

> **Enunciado**
>
> Suponga que existen $N$ teleféricos en San Francisco numerados secuencialmente de 1 a $N$. Se desea estimar $N$ habiendo observado al azar un teleférico numerado con 203. La distribución a priori para $N$ es geométrica con media 100.
>
> **a.** Hallar la distribución posterior para $N$ considerando que $y\mid N\sim\mathcal{UD}(N)$.
>
> Respuesta: $f(N\mid y=203)=21.46829\,(0.99)^N/N$, $N=203,204,\dots$

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro discreto @ k=\frac{1}{\sum_\theta f(\y\mid\theta)\,f(\theta)}
= La del enunciado: uniforme discreta de 1 a N @ \fu{f(y\mid N)=\frac1N,\qquad y=1,2,\dots,N}
= Geométrica (es la binomial negativa con α = 1, contando desde 1) @ \begin{gathered}\ap{f(N)=p(1-p)^{N-1}}\\\ap{N\ge1,\quad E[N]=1/p}\end{gathered}
```r
 # código del profesor (Ejemplo 22, pregunta 1)
 # Pregunta 1

suma <- 0
for (n in 5:50){
  p <- (factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
  print(suma)
}

k <- 1/14.92992
k

 #
```
```python
from math import factorial
# Ejemplo 22, pregunta 1: la constante, sumando
termino = lambda n: factorial(n)/factorial(n - 5)*0.375**n
suma = 0
for n in range(5, 51):                            # range no incluye el 51
    suma += termino(n)
print(round(suma, 5))                             # el profesor imprime cada suma parcial
k = 1/14.92992
print(round(k, 8))
#> 14.92992
#> 0.0669796
```
:::

> **💡 Pistas**
>
> - La geométrica con media 100 tiene p = 1/100.
> - El soporte cambia: ya sabemos que N es al menos 203.
> - La constante es 1 dividido entre la suma del núcleo.

**Solución**

**Variable:** $y$: número del teleférico observado, $y\in\{1,\dots,N\}$; aquí $\y=(203)$. El parámetro $N$ es entero.

:::paso f Paso (a). Fundamental
? la probabilidad de ver ese número.
+ Cualquier número de 1 a N es igual de probable
$$\fu{f(y\mid N)=\frac1N,\qquad y=1,\dots,N}$$
:::

:::paso v Paso (a). Verosimilitud
? como función de N, con y = 203.
+ Solo hay una observación. Para ver el 203 tiene que haber al menos 203 teleféricos
$$\ve{L(N\mid y=203)=\frac1N,\qquad N\ge203}$$
:::

:::paso a Paso (a). A priori
? la geométrica con media 100.
+ La media de la geométrica es $1/p$
$$\frac1p=100\;\Rightarrow\;p=0.01$$
+ Queda
$$\ap{f(N)=0.01\,(0.99)^{N-1},\qquad N\ge1}$$
:::

:::paso p Paso (a). Posterior
? priori por verosimilitud y la constante.
+ Partimos de Bayes
$$\po{f(N\mid y)=k\,\frac1N\,0.01\,(0.99)^{N-1}}$$
+ $0.01$ y $0.99^{-1}$ no dependen de N: entran en k
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(0.99)^N}{N}}\\\po{N=203,204,\dots}\end{gathered}$$
+ La constante sale de que las probabilidades sumen 1
$$k=\frac{1}{\sum_{N=203}^\infty (0.99)^N/N}$$
+ La suma no tiene forma cerrada: se hace en R, con un `for` como el de su Ejemplo 22.
:::

:::paso p Paso (a). La constante en R
? el valor de k.
```r
suma <- 0
for (N in 203:5000){   # cambia: N empieza en 203; el 5000 es "infinito"
  p <- (0.99^N)/N   # cambia: el núcleo de la posterior
  suma <- suma + p
}
k <- 1/suma
k
#> [1] 21.46829
```
```python
import numpy as np
N = np.arange(203, 5001)   # el último valor hace de "infinito"
nucleo = 0.99**N/N
k = 1/nucleo.sum()
print(k.round(6))
#> 21.46829
```
+ Queda
$$\boxed{\begin{gathered}\po{f(N\mid y=203)=21.46829\,\frac{(0.99)^N}{N}}\\N=203,204,\dots\end{gathered}}$$
+ El código del profesor sumaba de 5 a 50; aquí hay que llegar mucho más lejos, porque $0.99^N$ baja despacio.
:::


### 2. Pregunta 1b: media y varianza posterior de N

> **Enunciado**
>
> Suponga que existen $N$ teleféricos en San Francisco numerados secuencialmente de 1 a $N$. Se desea estimar $N$ habiendo observado al azar un teleférico numerado con 203. La distribución a priori para $N$ es geométrica con media 100.
>
> **b.** Calcular la media y varianza posterior de $N$.
>
> Respuesta: 279.0885 y 6394.33

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro discreto @ k=\frac{1}{\sum_\theta f(\y\mid\theta)\,f(\theta)}
= La del enunciado: uniforme discreta de 1 a N @ \fu{f(y\mid N)=\frac1N,\qquad y=1,2,\dots,N}
= Geométrica (es la binomial negativa con α = 1, contando desde 1) @ \begin{gathered}\ap{f(N)=p(1-p)^{N-1}}\\\ap{N\ge1,\quad E[N]=1/p}\end{gathered}
```r
 # código del profesor (Ejemplo 22, pregunta 2)
 # Pregunta 2

E <- 0
for (n in 5:50){
  p <- n*k*(factorial(n)/factorial(n - 5))*(0.375^n)
  E <- E + p
  print(E)
}

E.2 <- 0
for (n in 5:50){
  p <- (n^2)*k*(factorial(n)/factorial(n - 5))*(0.375^n)
  E.2 <- E.2 + p
  print(E.2)
}

E.2 - E^2

 #
```
```python
from math import factorial
# (de la pregunta 1)
k = 1/14.92992
termino = lambda n: factorial(n)/factorial(n - 5)*0.375**n

# Pregunta 2: esperanza y varianza
E = sum(n*k*termino(n) for n in range(5, 51))
E2 = sum(n**2*k*termino(n) for n in range(5, 51))
print(round(E, 5), round(E2, 4), round(E2 - E**2, 5))
#> 8.6 79.72 5.76
```
:::

> **💡 Pistas**
>
> - Primero la posterior con su constante.
> - $E=\sum N f$ y $Var=\sum N^2 f-E^2$.

**Solución**

**Variable:** $y$: número del teleférico observado, $y\in\{1,\dots,N\}$; aquí $\y=(203)$. El parámetro $N$ es entero.

:::paso f Paso (b). Fundamental
? la probabilidad de ver ese número.
+ Cualquier número de 1 a N es igual de probable
$$\fu{f(y\mid N)=\frac1N,\qquad y=1,\dots,N}$$
:::

:::paso v Paso (b). Verosimilitud
? como función de N, con y = 203.
+ Solo hay una observación. Para ver el 203 tiene que haber al menos 203 teleféricos
$$\ve{L(N\mid y=203)=\frac1N,\qquad N\ge203}$$
:::

:::paso a Paso (b). A priori
? la geométrica con media 100.
+ La media de la geométrica es $1/p$
$$\frac1p=100\;\Rightarrow\;p=0.01$$
+ Queda
$$\ap{f(N)=0.01\,(0.99)^{N-1},\qquad N\ge1}$$
:::

:::paso p Paso (b). Posterior
? priori por verosimilitud y la constante.
+ Partimos de Bayes
$$\po{f(N\mid y)=k\,\frac1N\,0.01\,(0.99)^{N-1}}$$
+ $0.01$ y $0.99^{-1}$ no dependen de N: entran en k
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(0.99)^N}{N}}\\\po{N=203,204,\dots}\end{gathered}$$
+ La constante sale de que las probabilidades sumen 1
$$k=\frac{1}{\sum_{N=203}^\infty (0.99)^N/N}$$
+ La suma no tiene forma cerrada: se hace en R, con un `for` como el de su Ejemplo 22.
:::

:::paso p Paso (b). Media y varianza posterior
? las sumas sobre todos los valores de N.
+ La media suma cada valor por su probabilidad
$$E[N\mid y]=\sum_N N\,f(N\mid y)$$
+ La varianza
$$\begin{gathered}Var(N\mid y)\\=\sum_N N^2f(N\mid y)-\big(E[N\mid y]\big)^2\end{gathered}$$
```r
suma <- 0
for (N in 203:5000){   # cambia: N empieza en 203; el 5000 es "infinito"
  p <- (0.99^N)/N   # cambia: el núcleo de la posterior
  suma <- suma + p
}
k <- 1/suma
N <- 203:5000   # cambia: los valores de N
f.post <- k*(0.99^N)/N   # cambia: todas las probabilidades juntas
E <- sum(N*f.post)   # cambia: con f.post, sin otro for
E
E.2 <- sum(N^2*f.post)   # cambia: con f.post, sin otro for
E.2 - E^2
#> [1] 279.0885
#> [1] 6394.333
```
```python
import numpy as np
N = np.arange(203, 5001)   # el último valor hace de "infinito"
nucleo = 0.99**N/N
k = 1/nucleo.sum()
f_post = k*nucleo   # todas las probabilidades juntas
E = (N*f_post).sum()
print(E.round(5))
print(((N**2*f_post).sum() - E**2).round(4))
#> 279.08851
#> 6394.3333
```
+ Queda
$$\boxed{\begin{gathered}E[N\mid y]=279.0885\\Var(N\mid y)=6394.33\end{gathered}}$$
:::


### 3. Pregunta 1c: mediana y moda posterior de N

> **Enunciado**
>
> Suponga que existen $N$ teleféricos en San Francisco numerados secuencialmente de 1 a $N$. Se desea estimar $N$ habiendo observado al azar un teleférico numerado con 203. La distribución a priori para $N$ es geométrica con media 100.
>
> **c.** Calcular la mediana y moda posterior de $N$.
>
> Respuesta: 254 y 203

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro discreto @ k=\frac{1}{\sum_\theta f(\y\mid\theta)\,f(\theta)}
= La del enunciado: uniforme discreta de 1 a N @ \fu{f(y\mid N)=\frac1N,\qquad y=1,2,\dots,N}
= Geométrica (es la binomial negativa con α = 1, contando desde 1) @ \begin{gathered}\ap{f(N)=p(1-p)^{N-1}}\\\ap{N\ge1,\quad E[N]=1/p}\end{gathered}
= Estimadores según la pérdida @ \begin{gathered}\text{cuadrática}\to\text{media posterior}\\\text{valor absoluto}\to\text{mediana posterior}\\\text{0-1}\to\text{moda posterior}\end{gathered}
```r
 # código del profesor (Ejemplo 22, pregunta 3)
 # Pregunta 3

suma <- 0
for (n in 5:50){
  p <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
  print(n)
  print(suma)
}

for (n in 5:50){
  p <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
  print(n)
  print(p)
}
```
```python
from math import factorial
# (de la pregunta 1)
k = 1/14.92992
termino = lambda n: factorial(n)/factorial(n - 5)*0.375**n

# Pregunta 3: n, probabilidad acumulada y probabilidad
suma = 0
for n in range(5, 51):
    p = k*termino(n); suma += p
    if n <= 15: print(n, round(suma, 6), round(p, 6))   # solo las primeras filas
#> 5 0.059605 0.059605
#> 6 0.193715 0.13411
#> 7 0.369735 0.17602
#> 8 0.545755 0.17602
#> 9 0.694272 0.148517
#> 10 0.80566 0.111388
#> 11 0.882239 0.076579
#> 12 0.931468 0.049229
#> 13 0.961467 0.029999
#> 14 0.978967 0.017499
#> 15 0.98881 0.009843
```
:::

> **💡 Pistas**
>
> - Mediana: acumular hasta pasar 0.5.
> - $(0.99)^N/N$ siempre baja cuando N crece.

**Solución**

**Variable:** $y$: número del teleférico observado, $y\in\{1,\dots,N\}$; aquí $\y=(203)$. El parámetro $N$ es entero.

:::paso f Paso (c). Fundamental
? la probabilidad de ver ese número.
+ Cualquier número de 1 a N es igual de probable
$$\fu{f(y\mid N)=\frac1N,\qquad y=1,\dots,N}$$
:::

:::paso v Paso (c). Verosimilitud
? como función de N, con y = 203.
+ Solo hay una observación. Para ver el 203 tiene que haber al menos 203 teleféricos
$$\ve{L(N\mid y=203)=\frac1N,\qquad N\ge203}$$
:::

:::paso a Paso (c). A priori
? la geométrica con media 100.
+ La media de la geométrica es $1/p$
$$\frac1p=100\;\Rightarrow\;p=0.01$$
+ Queda
$$\ap{f(N)=0.01\,(0.99)^{N-1},\qquad N\ge1}$$
:::

:::paso p Paso (c). Posterior
? priori por verosimilitud y la constante.
+ Partimos de Bayes
$$\po{f(N\mid y)=k\,\frac1N\,0.01\,(0.99)^{N-1}}$$
+ $0.01$ y $0.99^{-1}$ no dependen de N: entran en k
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(0.99)^N}{N}}\\\po{N=203,204,\dots}\end{gathered}$$
+ La constante sale de que las probabilidades sumen 1
$$k=\frac{1}{\sum_{N=203}^\infty (0.99)^N/N}$$
+ La suma no tiene forma cerrada: se hace en R, con un `for` como el de su Ejemplo 22.
:::

:::paso n Paso (c). Mediana y moda
? el valor central y el más probable.
+ **Mediana:** el primer N cuya probabilidad acumulada llega a 0.5
$$\Pr(N\le\tilde N\mid y)\ge0.5$$
+ **Moda:** el N con la mayor $f(N\mid y)$. Como N es discreto, no se deriva: se comparan los valores.
```r
suma <- 0
for (N in 203:5000){   # cambia: N empieza en 203; el 5000 es "infinito"
  p <- (0.99^N)/N   # cambia: el núcleo de la posterior
  suma <- suma + p
}
k <- 1/suma
N <- 203:5000   # cambia: los valores de N
f.post <- k*(0.99^N)/N   # cambia: todas las probabilidades juntas
N[which(cumsum(f.post) >= 0.5)[1]]   # mediana
N[which.max(f.post)]   # moda
#> [1] 254
#> [1] 203
```
```python
import numpy as np
N = np.arange(203, 5001)   # el último valor hace de "infinito"
nucleo = 0.99**N/N
k = 1/nucleo.sum()
f_post = k*nucleo   # todas las probabilidades juntas
print(N[(f_post.cumsum() >= 0.5).argmax()])   # mediana
print(N[f_post.argmax()])                     # moda
#> 254
#> 203
```
+ Queda
$$\boxed{\begin{gathered}\text{mediana}=254\\\text{moda}=203\end{gathered}}$$
+ La moda es 203 porque el núcleo decrece: el valor más probable es el más pequeño posible.
:::


### 4. Pregunta 2a: posterior del número de errores

> **Enunciado**
>
> Suponga que, durante su ejecución, un programa de software tiene $N$ errores. La distribución a priori para $N$ es binomial negativa con parámetros $\alpha=8$ y $\beta=2$. Se considera que $y\mid N\sim\mathcal{UD}(N)$ y durante su ejecución se observaron $y=5$ errores.
>
> **a.** Hallar la distribución posterior para $N$.
>
> Respuesta: $f(N\mid y=5)=\frac{1}{6558.958}\frac{(N+7)!}{(N+1)!\,3^N}$, $N=5,6,\dots$

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro discreto @ k=\frac{1}{\sum_\theta f(\y\mid\theta)\,f(\theta)}
A priori @ BN @ N @ 8 @ 2
= Uniforme discreta de 0 a N (así sale la respuesta de la hoja) @ \fu{f(y\mid N)=\frac{1}{N+1},\qquad y=0,1,\dots,N}
```r
 # código del profesor (Ejemplo 22, pregunta 1)
 # Pregunta 1

suma <- 0
for (n in 5:50){
  p <- (factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
  print(suma)
}

k <- 1/14.92992
k

 #
```
```python
from math import factorial
# Ejemplo 22, pregunta 1: la constante, sumando
termino = lambda n: factorial(n)/factorial(n - 5)*0.375**n
suma = 0
for n in range(5, 51):                            # range no incluye el 51
    suma += termino(n)
print(round(suma, 5))                             # el profesor imprime cada suma parcial
k = 1/14.92992
print(round(k, 8))
#> 14.92992
#> 0.0669796
```
:::

> **💡 Pistas**
>
> - La binomial negativa está en Gelman.
> - Usa $f(y\mid N)=1/(N+1)$.

**Solución**

**Variable:** $y$: errores observados, $y\in\{0,1,\dots,N\}$; aquí $y=5$. El parámetro $N$ es entero.

:::paso f Paso (a). Fundamental
? la probabilidad de observar y errores.
+ Se puede haber visto cualquier cantidad de 0 a N: son N + 1 valores
$$\begin{gathered}\fu{f(y\mid N)=\frac{1}{N+1}}\\\fu{y=0,1,\dots,N}\end{gathered}$$
+ **Ojo:** el enunciado escribe $\mathcal{UD}(N)$ igual que en la pregunta 1, donde era $1/N$. Aquí se puede observar $y=0$ (ningún error), así que son $N+1$ valores; además, la respuesta de la hoja, $(N+7)!/(N+1)!$, solo sale así. Con $1/N$ cambiaría la constante (1/7658.794), pero la mediana y la moda seguirían siendo 6 y 5.
:::

:::paso v Paso (a). Verosimilitud
? con y = 5.
+ Para ver 5 errores tiene que haber al menos 5
$$\ve{L(N\mid y=5)=\frac{1}{N+1},\qquad N\ge5}$$
:::

:::paso a Paso (a). A priori
? la binomial negativa(8, 2).
+ De la tabla de Gelman
$$\ap{f(N)=\binom{N+7}{7}\left(\tfrac23\right)^{8}\left(\tfrac13\right)^{N}}$$
+ El combinatorio es $\frac{(N+7)!}{7!\,N!}$; lo que no tiene N se tacha
$$\ap{f(N)\propto\frac{(N+7)!}{N!}\,\frac{1}{3^N}}$$
:::

:::paso p Paso (a). Posterior
? priori por verosimilitud.
+ Multiplicamos; $N!\,(N+1)=(N+1)!$
$$\begin{gathered}\po{f(N\mid y=5)=k\,\frac{(N+7)!}{(N+1)!\;3^N}}\\\po{N=5,6,\dots}\end{gathered}$$
+ La constante
$$k=\frac{1}{\sum_{N=5}^\infty\frac{(N+7)!}{(N+1)!\,3^N}}$$
:::

:::paso p Paso (a). La constante en R
? la suma.
```r
suma <- 0
for (N in 5:100){   # cambia: N desde 5; el 100 es "infinito"
  p <- factorial(N + 7)/(factorial(N + 1)*3^N)   # cambia: el núcleo
  suma <- suma + p
}
k <- 1/suma
suma
#> [1] 6558.958
```
```python
import numpy as np
from scipy.special import factorial
N = np.arange(5, 101)   # el último valor hace de "infinito"
nucleo = factorial(N + 7)/(factorial(N + 1)*3.0**N)
k = 1/nucleo.sum()
print(nucleo.sum().round(4))
#> 6558.9583
```
+ Queda
$$\boxed{\begin{gathered}\po{f(N\mid y=5)=\frac{1}{6558.958}\,\frac{(N+7)!}{(N+1)!\,3^N}}\\N=5,6,\dots\end{gathered}}$$
:::


### 5. Pregunta 2b: estimar N con pérdida valor absoluto

> **Enunciado**
>
> Suponga que, durante su ejecución, un programa de software tiene $N$ errores. La distribución a priori para $N$ es binomial negativa con parámetros $\alpha=8$ y $\beta=2$. Se considera que $y\mid N\sim\mathcal{UD}(N)$ y durante su ejecución se observaron $y=5$ errores.
>
> **b.** Estimar $N$ usando la función pérdida valor absoluto.
>
> Respuesta: 6

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro discreto @ k=\frac{1}{\sum_\theta f(\y\mid\theta)\,f(\theta)}
A priori @ BN @ N @ 8 @ 2
= Uniforme discreta de 0 a N (así sale la respuesta de la hoja) @ \fu{f(y\mid N)=\frac{1}{N+1},\qquad y=0,1,\dots,N}
= Estimadores según la pérdida @ \begin{gathered}\text{cuadrática}\to\text{media posterior}\\\text{valor absoluto}\to\text{mediana posterior}\\\text{0-1}\to\text{moda posterior}\end{gathered}
```r
 # código del profesor (Ejemplo 22, pregunta 3)
 # Pregunta 3

suma <- 0
for (n in 5:50){
  p <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
  print(n)
  print(suma)
}

for (n in 5:50){
  p <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
  print(n)
  print(p)
}
```
```python
from math import factorial
# (de la pregunta 1)
k = 1/14.92992
termino = lambda n: factorial(n)/factorial(n - 5)*0.375**n

# Pregunta 3: n, probabilidad acumulada y probabilidad
suma = 0
for n in range(5, 51):
    p = k*termino(n); suma += p
    if n <= 15: print(n, round(suma, 6), round(p, 6))   # solo las primeras filas
#> 5 0.059605 0.059605
#> 6 0.193715 0.13411
#> 7 0.369735 0.17602
#> 8 0.545755 0.17602
#> 9 0.694272 0.148517
#> 10 0.80566 0.111388
#> 11 0.882239 0.076579
#> 12 0.931468 0.049229
#> 13 0.961467 0.029999
#> 14 0.978967 0.017499
#> 15 0.98881 0.009843
```
:::

> **💡 Pistas**
>
> - Valor absoluto pide la mediana.

**Solución**

**Variable:** $y$: errores observados, $y\in\{0,1,\dots,N\}$; aquí $y=5$. El parámetro $N$ es entero.

:::paso f Paso (b). Fundamental
? la probabilidad de observar y errores.
+ Se puede haber visto cualquier cantidad de 0 a N: son N + 1 valores
$$\begin{gathered}\fu{f(y\mid N)=\frac{1}{N+1}}\\\fu{y=0,1,\dots,N}\end{gathered}$$
+ **Ojo:** el enunciado escribe $\mathcal{UD}(N)$ igual que en la pregunta 1, donde era $1/N$. Aquí se puede observar $y=0$ (ningún error), así que son $N+1$ valores; además, la respuesta de la hoja, $(N+7)!/(N+1)!$, solo sale así. Con $1/N$ cambiaría la constante (1/7658.794), pero la mediana y la moda seguirían siendo 6 y 5.
:::

:::paso v Paso (b). Verosimilitud
? con y = 5.
+ Para ver 5 errores tiene que haber al menos 5
$$\ve{L(N\mid y=5)=\frac{1}{N+1},\qquad N\ge5}$$
:::

:::paso a Paso (b). A priori
? la binomial negativa(8, 2).
+ De la tabla de Gelman
$$\ap{f(N)=\binom{N+7}{7}\left(\tfrac23\right)^{8}\left(\tfrac13\right)^{N}}$$
+ El combinatorio es $\frac{(N+7)!}{7!\,N!}$; lo que no tiene N se tacha
$$\ap{f(N)\propto\frac{(N+7)!}{N!}\,\frac{1}{3^N}}$$
:::

:::paso p Paso (b). Posterior
? priori por verosimilitud.
+ Multiplicamos; $N!\,(N+1)=(N+1)!$
$$\begin{gathered}\po{f(N\mid y=5)=k\,\frac{(N+7)!}{(N+1)!\;3^N}}\\\po{N=5,6,\dots}\end{gathered}$$
+ La constante
$$k=\frac{1}{\sum_{N=5}^\infty\frac{(N+7)!}{(N+1)!\,3^N}}$$
:::

:::paso n Paso (b). La mediana
? el primer N que acumula 0.5.
+ Con pérdida $\lvert N-a\rvert$ el estimador de Bayes es la mediana posterior
$$\Pr(N\le\tilde N\mid y)\ge0.5$$
```r
suma <- 0
for (N in 5:100){   # cambia: N desde 5; el 100 es "infinito"
  p <- factorial(N + 7)/(factorial(N + 1)*3^N)   # cambia: el núcleo
  suma <- suma + p
}
k <- 1/suma
N <- 5:100   # cambia: los valores de N
f.post <- k*factorial(N + 7)/(factorial(N + 1)*3^N)   # cambia: todas las probabilidades juntas
head(cumsum(f.post), 3)   # cambia: con f.post, sin otro for
N[which(cumsum(f.post) >= 0.5)[1]]   # cambia: con f.post, sin otro for
#> [1] 0.4174105 0.6758074 0.8265390
#> [1] 6
```
```python
import numpy as np
from scipy.special import factorial
N = np.arange(5, 101)   # el último valor hace de "infinito"
nucleo = factorial(N + 7)/(factorial(N + 1)*3.0**N)
k = 1/nucleo.sum()
f_post = k*nucleo   # todas las probabilidades juntas
print(f_post.cumsum()[:3])
print(N[(f_post.cumsum() >= 0.5).argmax()])   # mediana
#> [0.41741045 0.6758074  0.82653896]
#> 6
```
+ Queda
$$\boxed{\hat N=6}$$
:::


### 6. Pregunta 2c: estimar N con pérdida 0-1

> **Enunciado**
>
> Suponga que, durante su ejecución, un programa de software tiene $N$ errores. La distribución a priori para $N$ es binomial negativa con parámetros $\alpha=8$ y $\beta=2$. Se considera que $y\mid N\sim\mathcal{UD}(N)$ y durante su ejecución se observaron $y=5$ errores.
>
> **c.** Estimar $N$ usando la función pérdida 0-1.

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro discreto @ k=\frac{1}{\sum_\theta f(\y\mid\theta)\,f(\theta)}
A priori @ BN @ N @ 8 @ 2
= Uniforme discreta de 0 a N (así sale la respuesta de la hoja) @ \fu{f(y\mid N)=\frac{1}{N+1},\qquad y=0,1,\dots,N}
= Estimadores según la pérdida @ \begin{gathered}\text{cuadrática}\to\text{media posterior}\\\text{valor absoluto}\to\text{mediana posterior}\\\text{0-1}\to\text{moda posterior}\end{gathered}
```r
 # código del profesor (Ejemplo 22, pregunta 3)
 # Pregunta 3

suma <- 0
for (n in 5:50){
  p <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
  print(n)
  print(suma)
}

for (n in 5:50){
  p <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
  print(n)
  print(p)
}
```
```python
from math import factorial
# (de la pregunta 1)
k = 1/14.92992
termino = lambda n: factorial(n)/factorial(n - 5)*0.375**n

# Pregunta 3: n, probabilidad acumulada y probabilidad
suma = 0
for n in range(5, 51):
    p = k*termino(n); suma += p
    if n <= 15: print(n, round(suma, 6), round(p, 6))   # solo las primeras filas
#> 5 0.059605 0.059605
#> 6 0.193715 0.13411
#> 7 0.369735 0.17602
#> 8 0.545755 0.17602
#> 9 0.694272 0.148517
#> 10 0.80566 0.111388
#> 11 0.882239 0.076579
#> 12 0.931468 0.049229
#> 13 0.961467 0.029999
#> 14 0.978967 0.017499
#> 15 0.98881 0.009843
```
:::

> **💡 Pistas**
>
> - La pérdida 0-1 pide la moda.
> - Compara $f(N+1)$ con $f(N)$.

**Solución**

**Variable:** $y$: errores observados, $y\in\{0,1,\dots,N\}$; aquí $y=5$. El parámetro $N$ es entero.

:::paso f Paso (c). Fundamental
? la probabilidad de observar y errores.
+ Se puede haber visto cualquier cantidad de 0 a N: son N + 1 valores
$$\begin{gathered}\fu{f(y\mid N)=\frac{1}{N+1}}\\\fu{y=0,1,\dots,N}\end{gathered}$$
+ **Ojo:** el enunciado escribe $\mathcal{UD}(N)$ igual que en la pregunta 1, donde era $1/N$. Aquí se puede observar $y=0$ (ningún error), así que son $N+1$ valores; además, la respuesta de la hoja, $(N+7)!/(N+1)!$, solo sale así. Con $1/N$ cambiaría la constante (1/7658.794), pero la mediana y la moda seguirían siendo 6 y 5.
:::

:::paso v Paso (c). Verosimilitud
? con y = 5.
+ Para ver 5 errores tiene que haber al menos 5
$$\ve{L(N\mid y=5)=\frac{1}{N+1},\qquad N\ge5}$$
:::

:::paso a Paso (c). A priori
? la binomial negativa(8, 2).
+ De la tabla de Gelman
$$\ap{f(N)=\binom{N+7}{7}\left(\tfrac23\right)^{8}\left(\tfrac13\right)^{N}}$$
+ El combinatorio es $\frac{(N+7)!}{7!\,N!}$; lo que no tiene N se tacha
$$\ap{f(N)\propto\frac{(N+7)!}{N!}\,\frac{1}{3^N}}$$
:::

:::paso p Paso (c). Posterior
? priori por verosimilitud.
+ Multiplicamos; $N!\,(N+1)=(N+1)!$
$$\begin{gathered}\po{f(N\mid y=5)=k\,\frac{(N+7)!}{(N+1)!\;3^N}}\\\po{N=5,6,\dots}\end{gathered}$$
+ La constante
$$k=\frac{1}{\sum_{N=5}^\infty\frac{(N+7)!}{(N+1)!\,3^N}}$$
:::

:::paso n Paso (c). La moda
? el N más probable.
+ Comparamos dos valores seguidos; los factoriales se cancelan
$$\frac{f(N+1\mid y)}{f(N\mid y)}=\frac{N+8}{3\,(N+2)}$$
+ Es mayor que 1 solo si $N+8>3N+6$, o sea $N<1$. Para todo $N\ge5$ la posterior baja
$$\frac{f(N+1\mid y)}{f(N\mid y)}<1$$
```r
suma <- 0
for (N in 5:100){   # cambia: N desde 5; el 100 es "infinito"
  p <- factorial(N + 7)/(factorial(N + 1)*3^N)   # cambia: el núcleo
  suma <- suma + p
}
k <- 1/suma
N <- 5:100   # cambia: los valores de N
f.post <- k*factorial(N + 7)/(factorial(N + 1)*3^N)   # cambia: todas las probabilidades juntas
N[which.max(f.post)]   # cambia: con f.post, sin otro for
#> [1] 5
```
```python
import numpy as np
from scipy.special import factorial
N = np.arange(5, 101)   # el último valor hace de "infinito"
nucleo = factorial(N + 7)/(factorial(N + 1)*3.0**N)
k = 1/nucleo.sum()
f_post = k*nucleo   # todas las probabilidades juntas
print(N[f_post.argmax()])                     # moda
#> 5
```
+ Queda
$$\boxed{\hat N=5}$$
:::


### 7. Pregunta 3a: posterior del total de transacciones fallidas

> **Enunciado**
>
> En una plataforma de comercio electrónico, el número total $N$ de transacciones fallidas que ocurren durante un día tiene, a priori, una distribución Poisson con parámetro $\lambda=3$. El sistema de monitoreo solo registra las transacciones fallidas que ocurren durante el día. Se asume que $y\mid N$ tiene distribución binomial$(N,0.4)$, siendo $y$ el número de transacciones fallidas observadas. El sistema de monitoreo registró $y=2$ transacciones fallidas.
>
> **a.** Hallar la distribución posterior para $N$.
>
> Respuesta: $f(N\mid y=203)=0.05101817\,(1.8)^N/(N-2)!$, $N=2,3,\dots$

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro discreto @ k=\frac{1}{\sum_\theta f(\y\mid\theta)\,f(\theta)}
Fundamental @ BI @ y\mid N @ N @ 0.4
A priori @ P @ N @ 3
```r
 # código del profesor (Ejemplo 22, pregunta 1)
 # Pregunta 1

suma <- 0
for (n in 5:50){
  p <- (factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
  print(suma)
}

k <- 1/14.92992
k

 #
```
```python
from math import factorial
# Ejemplo 22, pregunta 1: la constante, sumando
termino = lambda n: factorial(n)/factorial(n - 5)*0.375**n
suma = 0
for n in range(5, 51):                            # range no incluye el 51
    suma += termino(n)
print(round(suma, 5))                             # el profesor imprime cada suma parcial
k = 1/14.92992
print(round(k, 8))
#> 14.92992
#> 0.0669796
```
:::

> **💡 Pistas**
>
> - $N!$ se cancela entre la binomial y la Poisson.
> - Queda $(3\times0.6)^N$.

**Solución**

**Variable:** $y$: fallidas registradas, $y\in\{0,\dots,N\}$; aquí $y=2$. $N$: total de fallidas del día (entero).

:::paso f Paso (a). Fundamental
? cuántos se detectan si hubo N.
+ Cada uno de los N se detecta con probabilidad 0.4
$$\fu{f(y\mid N)=\binom{N}{y}(0.4)^y(0.6)^{N-y}}$$
:::

:::paso v Paso (a). Verosimilitud
? con y = 2.
+ Se detectaron 2, así que hubo al menos 2
$$\begin{gathered}\ve{L(N\mid y=2)}\\\ve{=\frac{N!}{2!\,(N-2)!}(0.4)^2(0.6)^{N-2}}\\\ve{N\ge2}\end{gathered}$$
:::

:::paso a Paso (a). A priori
? Poisson.
+ De Gelman
$$\ap{f(N)=\frac{3^N e^{-3}}{N!}}$$
:::

:::paso p Paso (a). Posterior
? priori por verosimilitud, y reconocer el núcleo.
+ Multiplicamos y tachamos las constantes $2!$, $e^{-\lambda}$ y las potencias sin N
$$\po{f(N\mid y)\propto\frac{N!}{(N-2)!}\,(0.6)^{N}\,\frac{3^N}{N!}}$$
+ $N!$ se cancela y $0.6\times3=1.8$
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(1.8)^N}{(N-2)!}}\\\po{N=2,3,\dots}\end{gathered}$$
+ Con $M=N-2$ se ve una Poisson
$$\begin{gathered}\po{f(M\mid y)\propto\frac{(1.8)^M}{M!}}\\M=N-2=0,1,\dots\end{gathered}$$
+ La constante sale de que las probabilidades sumen 1
$$\begin{gathered}\sum_{M=0}^\infty\frac{(1.8)^M}{M!}=e^{1.8}\\k\,(1.8)^2e^{1.8}=1\end{gathered}$$
+ Es decir
$$\begin{gathered}\po{N-2\mid y\sim\mathcal P(1.8)}\\k=\frac{e^{-1.8}}{(1.8)^2}\end{gathered}$$
+ Esto no está en las diapositivas: se deduce. Es una Poisson desplazada 2 unidades.
:::

:::paso p Paso (a). La constante en R
? el valor de k.
```r
suma <- 0
for (N in 2:60){   # cambia: N desde 2
  p <- (1.8^N)/factorial(N - 2)   # cambia: el núcleo
  suma <- suma + p
}
k <- 1/suma
k
#> [1] 0.05101818
```
```python
import numpy as np
from scipy.special import factorial
N = np.arange(2, 61)   # el último valor hace de "infinito"
nucleo = 1.8**N/factorial(N - 2)
k = 1/nucleo.sum()
print(k.round(8))
#> 0.05101818
```
+ Queda
$$\boxed{\begin{gathered}\po{f(N\mid y=2)=0.05101817\,\frac{(1.8)^N}{(N-2)!}}\\N=2,3,\dots\end{gathered}}$$
+ **Ojo:** la hoja escribe «$y=203$» en la respuesta: es un error de tipeo, va $y=2$.
:::


### 8. Pregunta 3b: media y varianza de las transacciones fallidas

> **Enunciado**
>
> En una plataforma de comercio electrónico, el número total $N$ de transacciones fallidas que ocurren durante un día tiene, a priori, una distribución Poisson con parámetro $\lambda=3$. El sistema de monitoreo solo registra las transacciones fallidas que ocurren durante el día. Se asume que $y\mid N$ tiene distribución binomial$(N,0.4)$, siendo $y$ el número de transacciones fallidas observadas. El sistema de monitoreo registró $y=2$ transacciones fallidas.
>
> **b.** Calcular la media y varianza posterior de $N$.
>
> Respuesta: 3.8 y 1.800001

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro discreto @ k=\frac{1}{\sum_\theta f(\y\mid\theta)\,f(\theta)}
Fundamental @ BI @ y\mid N @ N @ 0.4
A priori @ P @ N @ 3
```r
 # código del profesor (Ejemplo 22, pregunta 2)
 # Pregunta 2

E <- 0
for (n in 5:50){
  p <- n*k*(factorial(n)/factorial(n - 5))*(0.375^n)
  E <- E + p
  print(E)
}

E.2 <- 0
for (n in 5:50){
  p <- (n^2)*k*(factorial(n)/factorial(n - 5))*(0.375^n)
  E.2 <- E.2 + p
  print(E.2)
}

E.2 - E^2

 #
```
```python
from math import factorial
# (de la pregunta 1)
k = 1/14.92992
termino = lambda n: factorial(n)/factorial(n - 5)*0.375**n

# Pregunta 2: esperanza y varianza
E = sum(n*k*termino(n) for n in range(5, 51))
E2 = sum(n**2*k*termino(n) for n in range(5, 51))
print(round(E, 5), round(E2, 4), round(E2 - E**2, 5))
#> 8.6 79.72 5.76
```
:::

> **💡 Pistas**
>
> - $N-2$ es Poisson(1.8).
> - Sumar 2 cambia la media, no la varianza.

**Solución**

**Variable:** $y$: fallidas registradas, $y\in\{0,\dots,N\}$; aquí $y=2$. $N$: total de fallidas del día (entero).

:::paso f Paso (b). Fundamental
? cuántos se detectan si hubo N.
+ Cada uno de los N se detecta con probabilidad 0.4
$$\fu{f(y\mid N)=\binom{N}{y}(0.4)^y(0.6)^{N-y}}$$
:::

:::paso v Paso (b). Verosimilitud
? con y = 2.
+ Se detectaron 2, así que hubo al menos 2
$$\begin{gathered}\ve{L(N\mid y=2)}\\\ve{=\frac{N!}{2!\,(N-2)!}(0.4)^2(0.6)^{N-2}}\\\ve{N\ge2}\end{gathered}$$
:::

:::paso a Paso (b). A priori
? Poisson.
+ De Gelman
$$\ap{f(N)=\frac{3^N e^{-3}}{N!}}$$
:::

:::paso p Paso (b). Posterior
? priori por verosimilitud, y reconocer el núcleo.
+ Multiplicamos y tachamos las constantes $2!$, $e^{-\lambda}$ y las potencias sin N
$$\po{f(N\mid y)\propto\frac{N!}{(N-2)!}\,(0.6)^{N}\,\frac{3^N}{N!}}$$
+ $N!$ se cancela y $0.6\times3=1.8$
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(1.8)^N}{(N-2)!}}\\\po{N=2,3,\dots}\end{gathered}$$
+ Con $M=N-2$ se ve una Poisson
$$\begin{gathered}\po{f(M\mid y)\propto\frac{(1.8)^M}{M!}}\\M=N-2=0,1,\dots\end{gathered}$$
+ La constante sale de que las probabilidades sumen 1
$$\begin{gathered}\sum_{M=0}^\infty\frac{(1.8)^M}{M!}=e^{1.8}\\k\,(1.8)^2e^{1.8}=1\end{gathered}$$
+ Es decir
$$\begin{gathered}\po{N-2\mid y\sim\mathcal P(1.8)}\\k=\frac{e^{-1.8}}{(1.8)^2}\end{gathered}$$
+ Esto no está en las diapositivas: se deduce. Es una Poisson desplazada 2 unidades.
:::

:::paso p Paso (b). Media y varianza posterior
? las sumas sobre todos los valores de N.
+ La media suma cada valor por su probabilidad
$$E[N\mid y]=\sum_N N\,f(N\mid y)$$
+ La varianza
$$\begin{gathered}Var(N\mid y)\\=\sum_N N^2f(N\mid y)-\big(E[N\mid y]\big)^2\end{gathered}$$
```r
suma <- 0
for (N in 2:60){   # cambia: N desde 2
  p <- (1.8^N)/factorial(N - 2)   # cambia: el núcleo
  suma <- suma + p
}
k <- 1/suma
N <- 2:60   # cambia: los valores de N
f.post <- k*(1.8^N)/factorial(N - 2)   # cambia: todas las probabilidades juntas
E <- sum(N*f.post)   # cambia: con f.post, sin otro for
E
sum(N^2*f.post) - E^2   # cambia: con f.post, sin otro for
#> [1] 3.8
#> [1] 1.8
```
```python
import numpy as np
from scipy.special import factorial
N = np.arange(2, 61)   # el último valor hace de "infinito"
nucleo = 1.8**N/factorial(N - 2)
k = 1/nucleo.sum()
f_post = k*nucleo   # todas las probabilidades juntas
E = (N*f_post).sum()
print(E.round(7))
print(((N**2*f_post).sum() - E**2).round(7))
#> 3.8
#> 1.8
```
+ Queda
$$\boxed{\begin{gathered}E[N\mid y]=2+1.8=3.8\\Var(N\mid y)=1.8\end{gathered}}$$
+ Con la Poisson(1.8) desplazada sale sin sumar. El 1.800001 de la hoja es redondeo.
:::


### 9. Pregunta 3c: estimar las fallidas con pérdida absoluta y 0-1

> **Enunciado**
>
> En una plataforma de comercio electrónico, el número total $N$ de transacciones fallidas que ocurren durante un día tiene, a priori, una distribución Poisson con parámetro $\lambda=3$. El sistema de monitoreo solo registra las transacciones fallidas que ocurren durante el día. Se asume que $y\mid N$ tiene distribución binomial$(N,0.4)$, siendo $y$ el número de transacciones fallidas observadas. El sistema de monitoreo registró $y=2$ transacciones fallidas.
>
> **c.** Estimar $N$ usando la función pérdida valor absoluto y 0-1.
>
> Respuesta: 4 y 2

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro discreto @ k=\frac{1}{\sum_\theta f(\y\mid\theta)\,f(\theta)}
Fundamental @ BI @ y\mid N @ N @ 0.4
A priori @ P @ N @ 3
= Estimadores según la pérdida @ \begin{gathered}\text{cuadrática}\to\text{media posterior}\\\text{valor absoluto}\to\text{mediana posterior}\\\text{0-1}\to\text{moda posterior}\end{gathered}
```r
 # código del profesor (Ejemplo 22, pregunta 3)
 # Pregunta 3

suma <- 0
for (n in 5:50){
  p <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
  print(n)
  print(suma)
}

for (n in 5:50){
  p <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
  print(n)
  print(p)
}
```
```python
from math import factorial
# (de la pregunta 1)
k = 1/14.92992
termino = lambda n: factorial(n)/factorial(n - 5)*0.375**n

# Pregunta 3: n, probabilidad acumulada y probabilidad
suma = 0
for n in range(5, 51):
    p = k*termino(n); suma += p
    if n <= 15: print(n, round(suma, 6), round(p, 6))   # solo las primeras filas
#> 5 0.059605 0.059605
#> 6 0.193715 0.13411
#> 7 0.369735 0.17602
#> 8 0.545755 0.17602
#> 9 0.694272 0.148517
#> 10 0.80566 0.111388
#> 11 0.882239 0.076579
#> 12 0.931468 0.049229
#> 13 0.961467 0.029999
#> 14 0.978967 0.017499
#> 15 0.98881 0.009843
```
:::

> **💡 Pistas**
>
> - Mediana y moda.
> - Calcula $f(2)$, $f(3)$ y $f(4)$ y compáralos.

**Solución**

**Variable:** $y$: fallidas registradas, $y\in\{0,\dots,N\}$; aquí $y=2$. $N$: total de fallidas del día (entero).

:::paso f Paso (c). Fundamental
? cuántos se detectan si hubo N.
+ Cada uno de los N se detecta con probabilidad 0.4
$$\fu{f(y\mid N)=\binom{N}{y}(0.4)^y(0.6)^{N-y}}$$
:::

:::paso v Paso (c). Verosimilitud
? con y = 2.
+ Se detectaron 2, así que hubo al menos 2
$$\begin{gathered}\ve{L(N\mid y=2)}\\\ve{=\frac{N!}{2!\,(N-2)!}(0.4)^2(0.6)^{N-2}}\\\ve{N\ge2}\end{gathered}$$
:::

:::paso a Paso (c). A priori
? Poisson.
+ De Gelman
$$\ap{f(N)=\frac{3^N e^{-3}}{N!}}$$
:::

:::paso p Paso (c). Posterior
? priori por verosimilitud, y reconocer el núcleo.
+ Multiplicamos y tachamos las constantes $2!$, $e^{-\lambda}$ y las potencias sin N
$$\po{f(N\mid y)\propto\frac{N!}{(N-2)!}\,(0.6)^{N}\,\frac{3^N}{N!}}$$
+ $N!$ se cancela y $0.6\times3=1.8$
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(1.8)^N}{(N-2)!}}\\\po{N=2,3,\dots}\end{gathered}$$
+ Con $M=N-2$ se ve una Poisson
$$\begin{gathered}\po{f(M\mid y)\propto\frac{(1.8)^M}{M!}}\\M=N-2=0,1,\dots\end{gathered}$$
+ La constante sale de que las probabilidades sumen 1
$$\begin{gathered}\sum_{M=0}^\infty\frac{(1.8)^M}{M!}=e^{1.8}\\k\,(1.8)^2e^{1.8}=1\end{gathered}$$
+ Es decir
$$\begin{gathered}\po{N-2\mid y\sim\mathcal P(1.8)}\\k=\frac{e^{-1.8}}{(1.8)^2}\end{gathered}$$
+ Esto no está en las diapositivas: se deduce. Es una Poisson desplazada 2 unidades.
:::

:::paso n Paso (c). Mediana y moda
? el valor central y el más probable.
+ **Mediana:** el primer N cuya probabilidad acumulada llega a 0.5
$$\Pr(N\le\tilde N\mid y)\ge0.5$$
+ **Moda:** el N con la mayor $f(N\mid y)$. Como N es discreto, no se deriva: se comparan dos valores seguidos.
$$\frac{f(N+1\mid y)}{f(N\mid y)}=\frac{1.8}{N-1}$$
+ Para $N=2$ vale 1.8 (sube) y para $N=3$ vale 0.9 (baja): el máximo está en 3.
```r
suma <- 0
for (N in 2:60){   # cambia: N desde 2
  p <- (1.8^N)/factorial(N - 2)   # cambia: el núcleo
  suma <- suma + p
}
k <- 1/suma
N <- 2:60   # cambia: los valores de N
f.post <- k*(1.8^N)/factorial(N - 2)   # cambia: todas las probabilidades juntas
round(head(f.post, 4), 4)
N[which(cumsum(f.post) >= 0.5)[1]]   # mediana
N[which.max(f.post)]   # moda
#> [1] 0.1653 0.2975 0.2678 0.1607
#> [1] 4
#> [1] 3
```
```python
import numpy as np
from scipy.special import factorial
N = np.arange(2, 61)   # el último valor hace de "infinito"
nucleo = 1.8**N/factorial(N - 2)
k = 1/nucleo.sum()
f_post = k*nucleo   # todas las probabilidades juntas
print(f_post[:4].round(4))
print(N[(f_post.cumsum() >= 0.5).argmax()])   # mediana
print(N[f_post.argmax()])                     # moda
#> [0.1653 0.2975 0.2678 0.1607]
#> 4
#> 3
```
+ Queda
$$\boxed{\text{mediana}=4,\qquad\text{moda}=3}$$
+ **Ojo:** la hoja dice 2 para la pérdida 0-1, pero $f(3)=0.2975$ es mayor que $f(2)=0.1653$. La moda es 3.
:::


### 10. Pregunta 4a: posterior del número de mutaciones

> **Enunciado**
>
> En un laboratorio de genética de poblaciones, se estudia una colonia de bacterias expuesta a un mutágeno. El número total $N$ de mutaciones espontáneas que ocurren en un cultivo durante un ciclo de reproducción sigue, a priori, una distribución de Poisson con parámetro $\lambda=4$. Sin embargo, el secuenciador genético del laboratorio no es perfecto y solo detecta una fracción de las mutaciones reales. Sea $Y$ el número de mutaciones detectadas por el secuenciador. Se asume que, dado el número real de mutaciones $N$, la cantidad detectada sigue una distribución binomial con probabilidad de detección $p=0.75$. Tras un ciclo de reproducción el secuenciador ha detectado 2 mutaciones.
>
> **a.** Hallar la distribución posterior para $N$. ¿Pertenece a una familia de distribuciones conocida?

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro discreto @ k=\frac{1}{\sum_\theta f(\y\mid\theta)\,f(\theta)}
Fundamental @ BI @ y\mid N @ N @ 0.75
A priori @ P @ N @ 4
```r
 # código del profesor (Ejemplo 22, pregunta 1)
 # Pregunta 1

suma <- 0
for (n in 5:50){
  p <- (factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
  print(suma)
}

k <- 1/14.92992
k

 #
```
```python
from math import factorial
# Ejemplo 22, pregunta 1: la constante, sumando
termino = lambda n: factorial(n)/factorial(n - 5)*0.375**n
suma = 0
for n in range(5, 51):                            # range no incluye el 51
    suma += termino(n)
print(round(suma, 5))                             # el profesor imprime cada suma parcial
k = 1/14.92992
print(round(k, 8))
#> 14.92992
#> 0.0669796
```
:::

> **💡 Pistas**
>
> - Es el mismo camino que en el ejercicio 3.
> - Mira qué queda si llamas $M=N-2$.

**Solución**

**Variable:** $y$: mutaciones detectadas, $y\in\{0,\dots,N\}$; aquí $y=2$. $N$: mutaciones reales (entero).

:::paso f Paso (a). Fundamental
? cuántos se detectan si hubo N.
+ Cada uno de los N se detecta con probabilidad 0.75
$$\fu{f(y\mid N)=\binom{N}{y}(0.75)^y(0.25)^{N-y}}$$
:::

:::paso v Paso (a). Verosimilitud
? con y = 2.
+ Se detectaron 2, así que hubo al menos 2
$$\begin{gathered}\ve{L(N\mid y=2)}\\\ve{=\frac{N!}{2!\,(N-2)!}(0.75)^2(0.25)^{N-2}}\\\ve{N\ge2}\end{gathered}$$
:::

:::paso a Paso (a). A priori
? Poisson.
+ De Gelman
$$\ap{f(N)=\frac{4^N e^{-4}}{N!}}$$
:::

:::paso p Paso (a). Posterior
? priori por verosimilitud, y reconocer el núcleo.
+ Multiplicamos y tachamos las constantes $2!$, $e^{-\lambda}$ y las potencias sin N
$$\po{f(N\mid y)\propto\frac{N!}{(N-2)!}\,(0.25)^{N}\,\frac{4^N}{N!}}$$
+ $N!$ se cancela y $0.25\times4=1$
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(1)^N}{(N-2)!}}\\\po{N=2,3,\dots}\end{gathered}$$
+ Con $M=N-2$ se ve una Poisson
$$\begin{gathered}\po{f(M\mid y)\propto\frac{(1)^M}{M!}}\\M=N-2=0,1,\dots\end{gathered}$$
+ La constante sale de que las probabilidades sumen 1
$$\begin{gathered}\sum_{M=0}^\infty\frac{1}{M!}=e\\k\,e=1\end{gathered}$$
+ Es decir
$$\begin{gathered}\po{N-2\mid y\sim\mathcal P(1)}\\k=e^{-1}\end{gathered}$$
+ Esto no está en las diapositivas: se deduce. Es una Poisson desplazada 2 unidades.
:::

:::paso p Paso (a). Respuesta
? la familia.
```r
suma <- 0
for (N in 2:60){   # cambia: N desde 2
  p <- (1^N)/factorial(N - 2)   # cambia: el núcleo
  suma <- suma + p
}
k <- 1/suma
k
exp(-1)
#> [1] 0.3678794
#> [1] 0.3678794
```
```python
import numpy as np
from scipy.special import factorial
N = np.arange(2, 61)   # el último valor hace de "infinito"
nucleo = 1/factorial(N - 2)
k = 1/nucleo.sum()
print(k.round(7))
print(np.exp(-1).round(7))
#> 0.3678794
#> 0.3678794
```
+ Queda
$$\boxed{\begin{gathered}\po{f(N\mid y=2)=\frac{e^{-1}}{(N-2)!}}\\N=2,3,\dots\end{gathered}}$$
+ Sí es conocida: $N-2\mid y\sim\mathcal P(1)$, una Poisson desplazada.
:::


### 11. Pregunta 4b: estimar las mutaciones según la pérdida

> **Enunciado**
>
> En un laboratorio de genética de poblaciones, se estudia una colonia de bacterias expuesta a un mutágeno. El número total $N$ de mutaciones espontáneas que ocurren en un cultivo durante un ciclo de reproducción sigue, a priori, una distribución de Poisson con parámetro $\lambda=4$. Sin embargo, el secuenciador genético del laboratorio no es perfecto y solo detecta una fracción de las mutaciones reales. Sea $Y$ el número de mutaciones detectadas por el secuenciador. Se asume que, dado el número real de mutaciones $N$, la cantidad detectada sigue una distribución binomial con probabilidad de detección $p=0.75$. Tras un ciclo de reproducción el secuenciador ha detectado 2 mutaciones.
>
> **b.** Estimar $N$ usando la función pérdida cuadrática, valor absoluto y 0-1.

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro discreto @ k=\frac{1}{\sum_\theta f(\y\mid\theta)\,f(\theta)}
Fundamental @ BI @ y\mid N @ N @ 0.75
A priori @ P @ N @ 4
= Estimadores según la pérdida @ \begin{gathered}\text{cuadrática}\to\text{media posterior}\\\text{valor absoluto}\to\text{mediana posterior}\\\text{0-1}\to\text{moda posterior}\end{gathered}
```r
 # código del profesor (Ejemplo 22, pregunta 2)
 # Pregunta 2

E <- 0
for (n in 5:50){
  p <- n*k*(factorial(n)/factorial(n - 5))*(0.375^n)
  E <- E + p
  print(E)
}

E.2 <- 0
for (n in 5:50){
  p <- (n^2)*k*(factorial(n)/factorial(n - 5))*(0.375^n)
  E.2 <- E.2 + p
  print(E.2)
}

E.2 - E^2

 #

 # código del profesor (Ejemplo 22, pregunta 3)
 # Pregunta 3

suma <- 0
for (n in 5:50){
  p <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
  print(n)
  print(suma)
}

for (n in 5:50){
  p <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
  print(n)
  print(p)
}
```
```python
from math import factorial
# (de la pregunta 1)
k = 1/14.92992
termino = lambda n: factorial(n)/factorial(n - 5)*0.375**n

# Pregunta 2: esperanza y varianza
E = sum(n*k*termino(n) for n in range(5, 51))
E2 = sum(n**2*k*termino(n) for n in range(5, 51))
print(round(E, 5), round(E2, 4), round(E2 - E**2, 5))

# Pregunta 3: n, probabilidad acumulada y probabilidad
suma = 0
for n in range(5, 51):
    p = k*termino(n); suma += p
    if n <= 15: print(n, round(suma, 6), round(p, 6))   # solo las primeras filas
#> 8.6 79.72 5.76
#> 5 0.059605 0.059605
#> 6 0.193715 0.13411
#> 7 0.369735 0.17602
#> 8 0.545755 0.17602
#> 9 0.694272 0.148517
#> 10 0.80566 0.111388
#> 11 0.882239 0.076579
#> 12 0.931468 0.049229
#> 13 0.961467 0.029999
#> 14 0.978967 0.017499
#> 15 0.98881 0.009843
```
:::

> **💡 Pistas**
>
> - Media, mediana y moda.
> - Revisa si hay dos valores con la misma probabilidad máxima.

**Solución**

**Variable:** $y$: mutaciones detectadas, $y\in\{0,\dots,N\}$; aquí $y=2$. $N$: mutaciones reales (entero).

:::paso f Paso (b). Fundamental
? cuántos se detectan si hubo N.
+ Cada uno de los N se detecta con probabilidad 0.75
$$\fu{f(y\mid N)=\binom{N}{y}(0.75)^y(0.25)^{N-y}}$$
:::

:::paso v Paso (b). Verosimilitud
? con y = 2.
+ Se detectaron 2, así que hubo al menos 2
$$\begin{gathered}\ve{L(N\mid y=2)}\\\ve{=\frac{N!}{2!\,(N-2)!}(0.75)^2(0.25)^{N-2}}\\\ve{N\ge2}\end{gathered}$$
:::

:::paso a Paso (b). A priori
? Poisson.
+ De Gelman
$$\ap{f(N)=\frac{4^N e^{-4}}{N!}}$$
:::

:::paso p Paso (b). Posterior
? priori por verosimilitud, y reconocer el núcleo.
+ Multiplicamos y tachamos las constantes $2!$, $e^{-\lambda}$ y las potencias sin N
$$\po{f(N\mid y)\propto\frac{N!}{(N-2)!}\,(0.25)^{N}\,\frac{4^N}{N!}}$$
+ $N!$ se cancela y $0.25\times4=1$
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(1)^N}{(N-2)!}}\\\po{N=2,3,\dots}\end{gathered}$$
+ Con $M=N-2$ se ve una Poisson
$$\begin{gathered}\po{f(M\mid y)\propto\frac{(1)^M}{M!}}\\M=N-2=0,1,\dots\end{gathered}$$
+ La constante sale de que las probabilidades sumen 1
$$\begin{gathered}\sum_{M=0}^\infty\frac{1}{M!}=e\\k\,e=1\end{gathered}$$
+ Es decir
$$\begin{gathered}\po{N-2\mid y\sim\mathcal P(1)}\\k=e^{-1}\end{gathered}$$
+ Esto no está en las diapositivas: se deduce. Es una Poisson desplazada 2 unidades.
:::

:::paso n Paso (b). Los tres estimadores
? media, mediana y moda de N.
+ La media de una Poisson(1) desplazada 2
$$E[N\mid y]=2+1=3$$
```r
suma <- 0
for (N in 2:60){   # cambia: N desde 2
  p <- (1^N)/factorial(N - 2)   # cambia: el núcleo
  suma <- suma + p
}
k <- 1/suma
N <- 2:60   # cambia: los valores de N
f.post <- k*(1^N)/factorial(N - 2)   # cambia: todas las probabilidades juntas
sum(N*f.post)   # cambia: con f.post, sin otro for
round(head(f.post, 3), 4)
N[which(cumsum(f.post) >= 0.5)[1]]   # cambia: con f.post, sin otro for
#> [1] 3
#> [1] 0.3679 0.3679 0.1839
#> [1] 3
```
```python
import numpy as np
from scipy.special import factorial
N = np.arange(2, 61)   # el último valor hace de "infinito"
nucleo = 1/factorial(N - 2)
k = 1/nucleo.sum()
f_post = k*nucleo   # todas las probabilidades juntas
print((N*f_post).sum().round(7))
print(f_post[:3].round(4))
print(N[(f_post.cumsum() >= 0.5).argmax()])   # mediana
#> 3.0
#> [0.3679 0.3679 0.1839]
#> 3
```
+ Las dos primeras probabilidades son iguales: hay dos modas
$$f(2\mid y)=f(3\mid y)=e^{-1}=0.3679$$
+ Queda
$$\boxed{\begin{gathered}\text{cuadrática: }3,\qquad\text{absoluta: }3\\\text{0-1: }2\ \text{o}\ 3\end{gathered}}$$
:::


### 12. Pregunta 5a: posterior de la forma de una gamma

> **Enunciado**
>
> En un sistema distribuido de procesamiento de datos, se estudia el tiempo de respuesta (en segundos) de un microservicio crítico cuando recibe solicitudes bajo alta carga. Estudios previos indican que el tiempo de respuesta tiene distribución gamma con parámetro de forma $\theta$ y parámetro de escala conocido igual a 0.5, asociado a la capacidad de cómputo del servidor. Se tiene información previa, proveniente de sistemas similares, que consideran que la distribución a priori para $\theta$ es Weibull$(\alpha=2,\beta=3)$. Los tiempos observados (en segundos) en una muestra de cinco solicitudes fueron: 0.8, 1.4, 0.6, 1.0 y 0.9.
>
> **a.** Obtener la distribución posterior.
>
> Respuesta: $f(\theta\mid y)=74.2627\,\frac{\theta(0.0189)^\theta}{\Gamma^5(\theta)}e^{-\theta^2/9}$, $\theta>0$

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ G @ y\mid\theta @ \theta @ 0.5
A priori @ W @ \theta @ 2 @ 3
```r
 # código del profesor (Ejemplo 23, pregunta 1)
 # Pregunta 1

y <- c(1.61, 3.72, 2.00, 1.53, 0.43)
n <- length(y)
suma.y <- sum(y)

f <- function(theta){
  (theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

k <- 1/integrate(f, lower = 0, upper = Inf)$value
k

posterior <- function(theta) {
  k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

curve(posterior, from = 0, to = 2, xname = 'theta', ylab = 'Distribucion posterior')

 #
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
# Ejemplo 23, pregunta 1: la constante, con una integral
y = np.array([1.61, 3.72, 2.00, 1.53, 0.43])
n = len(y); suma_y = y.sum()
f = lambda t: t**n*np.exp(-t*suma_y)/(1 + t**2)
k = 1/quad(f, 0, np.inf)[0]
print(round(k, 4))
posterior = lambda t: k*f(t)
t = np.linspace(0, 2, 400)
plt.plot(t, posterior(t)); plt.ylabel('Distribución posterior'); plt.show()
#> 7527.9682
```
:::

> **💡 Pistas**
>
> - Junta todo lo que está elevado a θ.
> - $0.0189=\prod y_i\times0.5^5$.

**Solución**

**Variable:** $y$: tiempo de respuesta (s), $y>0$; $\y=(0.8,\,1.4,\,0.6,\,1.0,\,0.9)$. Parámetro $\theta>0$.

:::paso f Paso (a). Fundamental
? la densidad de cada tiempo.
+ Tomamos el 0.5 como **tasa** (escala inversa): así entra en la pizarra y así sale la respuesta de la hoja
$$\fu{f(y\mid\theta)=\frac{(0.5)^\theta}{\Gamma(\theta)}\,y^{\theta-1}e^{-0.5y}}$$
+ **Ojo:** el enunciado dice «escala 0.5», que sería tasa 2. Con eso la media posterior sería 2.35 y no coincide con la hoja (1.046).
:::

:::paso v Paso (a). Verosimilitud
? las 5 observaciones.
+ Multiplicamos
$$\ve{L(\theta\mid\y)=\frac{(0.5)^{5\theta}}{\Gamma^5(\theta)}\Big(\prod y_i\Big)^{\theta-1}e^{-0.5\sum y_i}}$$
+ $e^{-0.5\sum y_i}$ y $(\prod y_i)^{-1}$ no tienen θ; $\prod y_i=0.6048$
$$\begin{gathered}\ve{L(\theta\mid\y)\propto\frac{(0.6048\times0.5^5)^{\theta}}{\Gamma^5(\theta)}}\\\ve{=\frac{(0.0189)^\theta}{\Gamma^5(\theta)}}\end{gathered}$$
:::

:::paso a Paso (a). A priori
? Weibull(2, 3).
+ De Gelman, con forma 2 y escala 3
$$\ap{f(\theta)=\frac{2}{3^2}\,\theta^{2-1}e^{-(\theta/3)^2}}$$
+ $2/9$ no tiene θ: se tacha
$$\ap{f(\theta)\propto\theta\,e^{-(\theta/3)^2}=\theta\,e^{-\theta^2/9}}$$
:::

:::paso p Paso (a). Posterior
? el producto y la constante.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{\frac{(0.0189)^\theta}{\Gamma^5(\theta)}}\;\ap{\theta\,e^{-\theta^2/9}}}$$
+ Queda el núcleo
$$\begin{gathered}\po{f(\theta\mid\y)=k\,\frac{\theta\,(0.0189)^\theta}{\Gamma^5(\theta)}\,e^{-\theta^2/9}}\\\po{\theta>0}\end{gathered}$$
+ No es ninguna distribución conocida: la priori no es conjugada y k se calcula numéricamente.
:::

:::paso p Paso (a). La constante en R
? el valor de k.
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  theta*(0.0189^theta)/(gamma(theta)^5)*exp(-theta^2/9)
}
k <- 1/integrate(f, lower = 0, upper = Inf)$value
k
posterior <- function(theta) k*f(theta)
#> [1] 74.2627
```
```python
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
f = lambda t: t*0.0189**t/gamma(t)**5*np.exp(-t**2/9)   # el núcleo de la posterior
k = 1/quad(f, 0, np.inf)[0]
print(round(k, 7))
posterior = lambda t: k*f(t)
#> 74.2627029
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=74.2627\,\frac{\theta\,(0.0189)^\theta}{\Gamma^5(\theta)}e^{-\theta^2/9}}}$$
:::


### 13. Pregunta 5b: estimadores de θ según la pérdida

> **Enunciado**
>
> En un sistema distribuido de procesamiento de datos, se estudia el tiempo de respuesta (en segundos) de un microservicio crítico cuando recibe solicitudes bajo alta carga. Estudios previos indican que el tiempo de respuesta tiene distribución gamma con parámetro de forma $\theta$ y parámetro de escala conocido igual a 0.5, asociado a la capacidad de cómputo del servidor. Se tiene información previa, proveniente de sistemas similares, que consideran que la distribución a priori para $\theta$ es Weibull$(\alpha=2,\beta=3)$. Los tiempos observados (en segundos) en una muestra de cinco solicitudes fueron: 0.8, 1.4, 0.6, 1.0 y 0.9.
>
> **b.** Estimar $\theta$ bajo la función pérdida cuadrática, valor absoluto y 0-1.
>
> Respuesta: 1.046119, 1.02066 y 0.9685003

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ G @ y\mid\theta @ \theta @ 0.5
A priori @ W @ \theta @ 2 @ 3
= Estimadores según la pérdida @ \begin{gathered}\text{cuadrática}\to\text{media posterior}\\\text{valor absoluto}\to\text{mediana posterior}\\\text{0-1}\to\text{moda posterior}\end{gathered}
```r
 # código del profesor (Ejemplo 23, pregunta 2)
 # Pregunta 2

esperado <- function(theta){
  theta*k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

E <- integrate(esperado, lower = 0, upper = Inf)$value
E

esperado.2 <- function(theta){
  (theta^2)*k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

E.2 <- integrate(esperado.2, lower = 0, upper = Inf)$value
E.2

E.2 - E^2

 #

 # código del profesor (Ejemplo 23, pregunta 3)
 # Pregunta 3

cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}

uniroot(cuantiles, interval = c(0.4, 1.0), q = 0.5, tol = 1e-10)$root

optimize(posterior, interval = c(0,4, 0.6), maximum = TRUE, tol = 1e-10)
abline(v = 0.4957732, col = 'red')

 #
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
# (Ejemplo 23, pregunta 1: la posterior)
y = np.array([1.61, 3.72, 2.00, 1.53, 0.43])
n = len(y); suma_y = y.sum()
f = lambda t: t**n*np.exp(-t*suma_y)/(1 + t**2)
k = 1/quad(f, 0, np.inf)[0]
posterior = lambda t: k*f(t)

# Pregunta 2: esperanza y varianza
E = quad(lambda t: t*posterior(t), 0, np.inf)[0]
E2 = quad(lambda t: t**2*posterior(t), 0, np.inf)[0]
print(round(E, 7), round(E2, 7), round(E2 - E**2, 8))

# Pregunta 3: mediana y moda
cuantiles = lambda t, q: quad(posterior, 0, t)[0] - q
print(round(brentq(cuantiles, 0.4, 1.0, args=(0.5,)), 7))
r = minimize_scalar(lambda t: -posterior(t), bounds=(0, 4), method='bounded', options={'xatol': 1e-10})
print(round(r.x, 7), round(-r.fun, 6))
t = np.linspace(0, 2, 400)
plt.plot(t, posterior(t)); plt.axvline(r.x, color='red'); plt.show()
#> 0.5905763 0.4052861 0.05650573
#> 0.5590199
#> 0.4957422 1.808853
```
:::

> **💡 Pistas**
>
> - Media, mediana y moda, en ese orden.
> - Para uniroot, el intervalo debe encerrar la mediana.

**Solución**

**Variable:** $y$: tiempo de respuesta (s), $y>0$; $\y=(0.8,\,1.4,\,0.6,\,1.0,\,0.9)$. Parámetro $\theta>0$.

:::paso f Paso (b). Fundamental
? la densidad de cada tiempo.
+ Tomamos el 0.5 como **tasa** (escala inversa): así entra en la pizarra y así sale la respuesta de la hoja
$$\fu{f(y\mid\theta)=\frac{(0.5)^\theta}{\Gamma(\theta)}\,y^{\theta-1}e^{-0.5y}}$$
+ **Ojo:** el enunciado dice «escala 0.5», que sería tasa 2. Con eso la media posterior sería 2.35 y no coincide con la hoja (1.046).
:::

:::paso v Paso (b). Verosimilitud
? las 5 observaciones.
+ Multiplicamos
$$\ve{L(\theta\mid\y)=\frac{(0.5)^{5\theta}}{\Gamma^5(\theta)}\Big(\prod y_i\Big)^{\theta-1}e^{-0.5\sum y_i}}$$
+ $e^{-0.5\sum y_i}$ y $(\prod y_i)^{-1}$ no tienen θ; $\prod y_i=0.6048$
$$\begin{gathered}\ve{L(\theta\mid\y)\propto\frac{(0.6048\times0.5^5)^{\theta}}{\Gamma^5(\theta)}}\\\ve{=\frac{(0.0189)^\theta}{\Gamma^5(\theta)}}\end{gathered}$$
:::

:::paso a Paso (b). A priori
? Weibull(2, 3).
+ De Gelman, con forma 2 y escala 3
$$\ap{f(\theta)=\frac{2}{3^2}\,\theta^{2-1}e^{-(\theta/3)^2}}$$
+ $2/9$ no tiene θ: se tacha
$$\ap{f(\theta)\propto\theta\,e^{-(\theta/3)^2}=\theta\,e^{-\theta^2/9}}$$
:::

:::paso p Paso (b). Posterior
? el producto y la constante.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{\frac{(0.0189)^\theta}{\Gamma^5(\theta)}}\;\ap{\theta\,e^{-\theta^2/9}}}$$
+ Queda el núcleo
$$\begin{gathered}\po{f(\theta\mid\y)=k\,\frac{\theta\,(0.0189)^\theta}{\Gamma^5(\theta)}\,e^{-\theta^2/9}}\\\po{\theta>0}\end{gathered}$$
+ No es ninguna distribución conocida: la priori no es conjugada y k se calcula numéricamente.
:::

:::paso p Paso (b). Qué estimador pide cada pérdida
? se ve en el capítulo 4.
+ Cuadrática: la media
$$E[\theta\mid\y]=\int_0^\infty\theta\,\po{f(\theta\mid\y)}\,d\theta$$
+ Valor absoluto: la mediana, que resuelve
$$\int_0^{\tilde\theta}\po{f(\theta\mid\y)}\,d\theta=0.5$$
+ 0-1: la moda, el máximo de la posterior. Ninguna de las tres sale a mano: `integrate`, `uniroot` y `optimize`.
:::

:::paso n Paso (b). En R
? los tres números.
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  theta*(0.0189^theta)/(gamma(theta)^5)*exp(-theta^2/9)
}
k <- 1/integrate(f, lower = 0, upper = Inf)$value
posterior <- function(theta) k*f(theta)
E <- integrate(function(theta) theta*posterior(theta), lower = 0, upper = Inf)$value
print(E, digits = 7)
cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}
mediana <- uniroot(cuantiles, interval = c(0.1, 6), q = 0.5, tol = 1e-10)$root   # cambia: el intervalo y q
mediana
optimize(posterior, interval = c(0, 4), maximum = TRUE, tol = 1e-10)$maximum   # cambia: el intervalo
#> [1] 1.046119
#> [1] 1.02066
#> [1] 0.9685003
```
```python
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
f = lambda t: t*0.0189**t/gamma(t)**5*np.exp(-t**2/9)   # el núcleo de la posterior
k = 1/quad(f, 0, np.inf)[0]
posterior = lambda t: k*f(t)
print(round(quad(lambda t: t*posterior(t), 0, np.inf)[0], 7))   # media
from scipy.optimize import brentq
cuantil = lambda q: brentq(lambda t: quad(posterior, 0, t)[0] - q, 0.1, 6)
print(round(cuantil(0.5), 7))   # mediana
from scipy.optimize import minimize_scalar
r = minimize_scalar(lambda t: -posterior(t), bounds=(0, 4), method='bounded', options={'xatol': 1e-10})
print(round(r.x, 6))            # moda
#> 1.0461188
#> 1.0206596
#> 0.9685
```
+ Queda
$$\boxed{\begin{gathered}\text{cuadrática: }1.046119\\\text{absoluta: }1.02066\\\text{0-1: }0.9685003\end{gathered}}$$
:::


### 14. Pregunta 5c: intervalo central del 95 % para θ

> **Enunciado**
>
> En un sistema distribuido de procesamiento de datos, se estudia el tiempo de respuesta (en segundos) de un microservicio crítico cuando recibe solicitudes bajo alta carga. Estudios previos indican que el tiempo de respuesta tiene distribución gamma con parámetro de forma $\theta$ y parámetro de escala conocido igual a 0.5, asociado a la capacidad de cómputo del servidor. Se tiene información previa, proveniente de sistemas similares, que consideran que la distribución a priori para $\theta$ es Weibull$(\alpha=2,\beta=3)$. Los tiempos observados (en segundos) en una muestra de cinco solicitudes fueron: 0.8, 1.4, 0.6, 1.0 y 0.9.
>
> **c.** Obtener un intervalo de credibilidad central posterior del 95 % para $\theta$.
>
> Respuesta: (0.942254, 1.742615)

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ G @ y\mid\theta @ \theta @ 0.5
A priori @ W @ \theta @ 2 @ 3
= Intervalo central @ \begin{gathered}\Pr(\theta<a\mid\y)=\Pr(\theta>b\mid\y)=\alpha/2\end{gathered}
```r
 # código del profesor (Ejemplo 23, pregunta 4)
 # Pregunta 4

uniroot(cuantiles, interval = c(0, 0.5), q = 0.04)$root
uniroot(cuantiles, interval = c(1, 1.5), q = 0.96)$root

 #
```
```python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
# (Ejemplo 23, pregunta 1: la posterior)
y = np.array([1.61, 3.72, 2.00, 1.53, 0.43])
n = len(y); suma_y = y.sum()
f = lambda t: t**n*np.exp(-t*suma_y)/(1 + t**2)
k = 1/quad(f, 0, np.inf)[0]
posterior = lambda t: k*f(t)

cuantiles = lambda t, q: quad(posterior, 0, t)[0] - q

# Pregunta 4: intervalo central
print(round(brentq(cuantiles, 0, 0.5, args=(0.04,)), 5), round(brentq(cuantiles, 1, 1.5, args=(0.96,)), 5))
#> 0.24692 1.06462
```
:::

> **💡 Pistas**
>
> - Central: 0.025 en cada cola.
> - Comprueba que el límite inferior quede por debajo de la mediana por una distancia razonable.

**Solución**

**Variable:** $y$: tiempo de respuesta (s), $y>0$; $\y=(0.8,\,1.4,\,0.6,\,1.0,\,0.9)$. Parámetro $\theta>0$.

:::paso f Paso (c). Fundamental
? la densidad de cada tiempo.
+ Tomamos el 0.5 como **tasa** (escala inversa): así entra en la pizarra y así sale la respuesta de la hoja
$$\fu{f(y\mid\theta)=\frac{(0.5)^\theta}{\Gamma(\theta)}\,y^{\theta-1}e^{-0.5y}}$$
+ **Ojo:** el enunciado dice «escala 0.5», que sería tasa 2. Con eso la media posterior sería 2.35 y no coincide con la hoja (1.046).
:::

:::paso v Paso (c). Verosimilitud
? las 5 observaciones.
+ Multiplicamos
$$\ve{L(\theta\mid\y)=\frac{(0.5)^{5\theta}}{\Gamma^5(\theta)}\Big(\prod y_i\Big)^{\theta-1}e^{-0.5\sum y_i}}$$
+ $e^{-0.5\sum y_i}$ y $(\prod y_i)^{-1}$ no tienen θ; $\prod y_i=0.6048$
$$\begin{gathered}\ve{L(\theta\mid\y)\propto\frac{(0.6048\times0.5^5)^{\theta}}{\Gamma^5(\theta)}}\\\ve{=\frac{(0.0189)^\theta}{\Gamma^5(\theta)}}\end{gathered}$$
:::

:::paso a Paso (c). A priori
? Weibull(2, 3).
+ De Gelman, con forma 2 y escala 3
$$\ap{f(\theta)=\frac{2}{3^2}\,\theta^{2-1}e^{-(\theta/3)^2}}$$
+ $2/9$ no tiene θ: se tacha
$$\ap{f(\theta)\propto\theta\,e^{-(\theta/3)^2}=\theta\,e^{-\theta^2/9}}$$
:::

:::paso p Paso (c). Posterior
? el producto y la constante.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{\frac{(0.0189)^\theta}{\Gamma^5(\theta)}}\;\ap{\theta\,e^{-\theta^2/9}}}$$
+ Queda el núcleo
$$\begin{gathered}\po{f(\theta\mid\y)=k\,\frac{\theta\,(0.0189)^\theta}{\Gamma^5(\theta)}\,e^{-\theta^2/9}}\\\po{\theta>0}\end{gathered}$$
+ No es ninguna distribución conocida: la priori no es conjugada y k se calcula numéricamente.
:::

:::paso n Paso (c). Los dos cuantiles
? los que dejan 0.025 en cada cola.
+ Planteamos
$$\begin{gathered}\int_0^{a}\po{f(\theta\mid\y)}\,d\theta=0.025\\\int_0^{b}\po{f(\theta\mid\y)}\,d\theta=0.975\end{gathered}$$
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  theta*(0.0189^theta)/(gamma(theta)^5)*exp(-theta^2/9)
}
k <- 1/integrate(f, lower = 0, upper = Inf)$value
posterior <- function(theta) k*f(theta)
cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}
uniroot(cuantiles, interval = c(0.01, 1), q = 0.025, tol = 1e-10)$root   # cambia: el intervalo y q
uniroot(cuantiles, interval = c(1, 6), q = 0.975, tol = 1e-10)$root   # cambia: el intervalo y q
#> [1] 0.4942351
#> [1] 1.742645
```
```python
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
f = lambda t: t*0.0189**t/gamma(t)**5*np.exp(-t**2/9)   # el núcleo de la posterior
k = 1/quad(f, 0, np.inf)[0]
posterior = lambda t: k*f(t)
from scipy.optimize import brentq
cuantil = lambda q: brentq(lambda t: quad(posterior, 0, t)[0] - q, 0.01, 6)
print(round(cuantil(0.025), 7))
print(round(cuantil(0.975), 7))
#> 0.4942351
#> 1.7426446
```
+ Queda
$$\boxed{(0.494235,\;1.742645)}$$
+ **Ojo:** la hoja da 0.942254 como límite inferior: parece que se cruzaron los dígitos de 0.494254. Por debajo de 0.942254 queda el 40 % de la posterior, no el 2.5 %.
+ El límite superior de la hoja, 1.742615, difiere en el quinto decimal por la tolerancia de `uniroot`.
:::


### 15. Pregunta 5d: tercer cuartil de la posterior

> **Enunciado**
>
> En un sistema distribuido de procesamiento de datos, se estudia el tiempo de respuesta (en segundos) de un microservicio crítico cuando recibe solicitudes bajo alta carga. Estudios previos indican que el tiempo de respuesta tiene distribución gamma con parámetro de forma $\theta$ y parámetro de escala conocido igual a 0.5, asociado a la capacidad de cómputo del servidor. Se tiene información previa, proveniente de sistemas similares, que consideran que la distribución a priori para $\theta$ es Weibull$(\alpha=2,\beta=3)$. Los tiempos observados (en segundos) en una muestra de cinco solicitudes fueron: 0.8, 1.4, 0.6, 1.0 y 0.9.
>
> **d.** Hallar el tercer cuartil de la distribución posterior de $\theta$.
>
> Respuesta: 1.248132

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ G @ y\mid\theta @ \theta @ 0.5
A priori @ W @ \theta @ 2 @ 3
```r
 # código del profesor (Ejemplo 23, pregunta 4)
 # Pregunta 4

uniroot(cuantiles, interval = c(0, 0.5), q = 0.04)$root
uniroot(cuantiles, interval = c(1, 1.5), q = 0.96)$root

 #
```
```python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
# (Ejemplo 23, pregunta 1: la posterior)
y = np.array([1.61, 3.72, 2.00, 1.53, 0.43])
n = len(y); suma_y = y.sum()
f = lambda t: t**n*np.exp(-t*suma_y)/(1 + t**2)
k = 1/quad(f, 0, np.inf)[0]
posterior = lambda t: k*f(t)

cuantiles = lambda t, q: quad(posterior, 0, t)[0] - q

# Pregunta 4: intervalo central
print(round(brentq(cuantiles, 0, 0.5, args=(0.04,)), 5), round(brentq(cuantiles, 1, 1.5, args=(0.96,)), 5))
#> 0.24692 1.06462
```
:::

> **💡 Pistas**
>
> - Tercer cuartil: deja 0.75 por debajo.

**Solución**

**Variable:** $y$: tiempo de respuesta (s), $y>0$; $\y=(0.8,\,1.4,\,0.6,\,1.0,\,0.9)$. Parámetro $\theta>0$.

:::paso f Paso (d). Fundamental
? la densidad de cada tiempo.
+ Tomamos el 0.5 como **tasa** (escala inversa): así entra en la pizarra y así sale la respuesta de la hoja
$$\fu{f(y\mid\theta)=\frac{(0.5)^\theta}{\Gamma(\theta)}\,y^{\theta-1}e^{-0.5y}}$$
+ **Ojo:** el enunciado dice «escala 0.5», que sería tasa 2. Con eso la media posterior sería 2.35 y no coincide con la hoja (1.046).
:::

:::paso v Paso (d). Verosimilitud
? las 5 observaciones.
+ Multiplicamos
$$\ve{L(\theta\mid\y)=\frac{(0.5)^{5\theta}}{\Gamma^5(\theta)}\Big(\prod y_i\Big)^{\theta-1}e^{-0.5\sum y_i}}$$
+ $e^{-0.5\sum y_i}$ y $(\prod y_i)^{-1}$ no tienen θ; $\prod y_i=0.6048$
$$\begin{gathered}\ve{L(\theta\mid\y)\propto\frac{(0.6048\times0.5^5)^{\theta}}{\Gamma^5(\theta)}}\\\ve{=\frac{(0.0189)^\theta}{\Gamma^5(\theta)}}\end{gathered}$$
:::

:::paso a Paso (d). A priori
? Weibull(2, 3).
+ De Gelman, con forma 2 y escala 3
$$\ap{f(\theta)=\frac{2}{3^2}\,\theta^{2-1}e^{-(\theta/3)^2}}$$
+ $2/9$ no tiene θ: se tacha
$$\ap{f(\theta)\propto\theta\,e^{-(\theta/3)^2}=\theta\,e^{-\theta^2/9}}$$
:::

:::paso p Paso (d). Posterior
? el producto y la constante.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{\frac{(0.0189)^\theta}{\Gamma^5(\theta)}}\;\ap{\theta\,e^{-\theta^2/9}}}$$
+ Queda el núcleo
$$\begin{gathered}\po{f(\theta\mid\y)=k\,\frac{\theta\,(0.0189)^\theta}{\Gamma^5(\theta)}\,e^{-\theta^2/9}}\\\po{\theta>0}\end{gathered}$$
+ No es ninguna distribución conocida: la priori no es conjugada y k se calcula numéricamente.
:::

:::paso n Paso (d). El cuantil 0.75
? un solo uniroot.
+ Planteamos
$$\int_0^{q_3}\po{f(\theta\mid\y)}\,d\theta=0.75$$
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  theta*(0.0189^theta)/(gamma(theta)^5)*exp(-theta^2/9)
}
k <- 1/integrate(f, lower = 0, upper = Inf)$value
posterior <- function(theta) k*f(theta)
cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}
uniroot(cuantiles, interval = c(0.5, 4), q = 0.75, tol = 1e-10)$root   # cambia: el intervalo y q
#> [1] 1.248133
```
```python
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
f = lambda t: t*0.0189**t/gamma(t)**5*np.exp(-t**2/9)   # el núcleo de la posterior
k = 1/quad(f, 0, np.inf)[0]
posterior = lambda t: k*f(t)
from scipy.optimize import brentq
cuantil = lambda q: brentq(lambda t: quad(posterior, 0, t)[0] - q, 0.01, 6)
print(round(cuantil(0.75), 7))
#> 1.2481326
```
+ Queda
$$\boxed{q_3=1.248133}$$
+ La hoja dice 1.248132: es redondeo.
:::


### 16. Pregunta 6a: posterior con priori Cauchy

> **Enunciado**
>
> Suponga que un ingeniero civil está evaluando la resistencia a la compresión (en MPa) de un nuevo tipo de concreto utilizado en elementos estructurales prefabricados. Se toman diez probetas cilíndricas del concreto y se ensayan en laboratorio, obteniéndose las siguientes resistencias: 7.1, 6.2, 4.3, 3.5, 8.4, 2.0, 7.4, 6.6, 2.7 y 6.9. Se asume que las mediciones provienen de una distribución normal con media desconocida $\theta$ (resistencia media real del concreto en obra) y varianza conocida igual a 4, que representa la variabilidad inherente al proceso de fabricación y ensayo. Además, el ingeniero incorpora información previa basada en experiencias con concretos similares utilizados en proyectos anteriores. Sin embargo, dado que estas experiencias son muy variables y pueden contener valores atípicos, decide modelar la media $\theta$ mediante una distribución a priori Cauchy(0, 1), que es robusta frente a posibles valores extremos.
>
> **a.** Hallar la distribución posterior.
>
> Respuesta: $f(\theta\mid y)=19.03967\,\frac{\exp\{-1.25(\theta-5.51)^2\}}{1+\theta^2}$, o también $f(\theta\mid y)=6.282456\times10^{-16}\,\frac{\exp\{-\frac14(5\theta^2-55.1\theta)\}}{1+\theta^2}$, $-\infty<\theta<\infty$

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ N @ y\mid\theta @ \theta @ 4
= Cauchy(0, 1): es la t de Student con 1 grado de libertad @ \ap{f(\theta)=\frac{1}{\pi(1+\theta^2)},\qquad\theta\in\mathbb R}
```r
 # código del profesor (Ejemplo 23, pregunta 1)
 # Pregunta 1

y <- c(1.61, 3.72, 2.00, 1.53, 0.43)
n <- length(y)
suma.y <- sum(y)

f <- function(theta){
  (theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

k <- 1/integrate(f, lower = 0, upper = Inf)$value
k

posterior <- function(theta) {
  k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

curve(posterior, from = 0, to = 2, xname = 'theta', ylab = 'Distribucion posterior')

 #
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
# Ejemplo 23, pregunta 1: la constante, con una integral
y = np.array([1.61, 3.72, 2.00, 1.53, 0.43])
n = len(y); suma_y = y.sum()
f = lambda t: t**n*np.exp(-t*suma_y)/(1 + t**2)
k = 1/quad(f, 0, np.inf)[0]
print(round(k, 4))
posterior = lambda t: k*f(t)
t = np.linspace(0, 2, 400)
plt.plot(t, posterior(t)); plt.ylabel('Distribución posterior'); plt.show()
#> 7527.9682
```
:::

> **💡 Pistas**
>
> - $\sum(y_i-\theta)^2=\sum(y_i-\bar y)^2+n(\theta-\bar y)^2$.
> - El dominio es toda la recta.

**Solución**

**Variable:** $y$: resistencia a la compresión (MPa), $y\in\mathbb R$; $\y=(7.1,\,6.2,\,\dots,\,6.9)$, $n=10$, $\bar y=5.51$. Parámetro $\theta\in\mathbb R$.

:::paso f Paso (a). Fundamental
? cada medición.
+ Normal con varianza 4
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{8\pi}}\,e^{-(y-\theta)^2/8}}$$
:::

:::paso v Paso (a). Verosimilitud
? las 10 probetas.
+ Multiplicamos y quitamos la constante
$$\ve{L(\theta\mid\y)\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{8}\right\}}$$
+ Sumamos y restamos $\bar y$; el término cruzado vale cero porque $\sum(y_i-\bar y)=0$
$$\sum(y_i-\theta)^2=\sum(y_i-\bar y)^2+10\,(\theta-\bar y)^2$$
+ La primera suma no tiene θ; $10/8=1.25$
$$\ve{L(\theta\mid\y)\propto e^{-1.25(\theta-5.51)^2}}$$
:::

:::paso a Paso (a). A priori
? Cauchy.
+ La Cauchy(0, 1) es $\frac{1}{\pi(1+\theta^2)}$; se tacha $1/\pi$
$$\ap{f(\theta)\propto\frac{1}{1+\theta^2}}$$
:::

:::paso p Paso (a). Posterior
? producto y constante.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{e^{-1.25(\theta-5.51)^2}}\;\ap{\frac{1}{1+\theta^2}}}$$
+ Queda
$$\begin{gathered}\po{f(\theta\mid\y)=k\,\frac{e^{-1.25(\theta-5.51)^2}}{1+\theta^2}}\\\po{-\infty<\theta<\infty}\end{gathered}$$
+ La Cauchy no es conjugada de la normal: k sale numéricamente.
:::

:::paso p Paso (a). La constante en R
? y la segunda forma de la hoja.
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  exp(-1.25*(theta - 5.51)^2)/(1 + theta^2)
}
k <- 1/integrate(f, lower = -Inf, upper = Inf)$value   # cambia: los límites de θ
k
posterior <- function(theta) k*f(theta)
1/integrate(function(theta) exp(-(5*theta^2 - 55.1*theta)/4)/(1 + theta^2), -Inf, Inf)$value
#> [1] 19.03967
#> [1] 6.282456e-16
```
```python
import numpy as np
from scipy.integrate import quad
f = lambda t: np.exp(-1.25*(t - 5.51)**2)/(1 + t**2)   # el núcleo de la posterior
k = 1/quad(f, -np.inf, np.inf)[0]
print(round(k, 7))
posterior = lambda t: k*f(t)
print(1/quad(lambda t: np.exp(-(5*t**2 - 55.1*t)/4)/(1 + t**2), -np.inf, np.inf)[0])
#> 19.0396655
#> 6.282455757241883e-16
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=19.03967\,\frac{e^{-1.25(\theta-5.51)^2}}{1+\theta^2}}}$$
+ La forma con $6.282456\times10^{-16}$ es la misma posterior: al desarrollar el cuadrado, la constante $e^{-1.25(5.51)^2}$ pasa a k.
:::


### 17. Pregunta 6b: estimadores de la resistencia media

> **Enunciado**
>
> Suponga que un ingeniero civil está evaluando la resistencia a la compresión (en MPa) de un nuevo tipo de concreto utilizado en elementos estructurales prefabricados. Se toman diez probetas cilíndricas del concreto y se ensayan en laboratorio, obteniéndose las siguientes resistencias: 7.1, 6.2, 4.3, 3.5, 8.4, 2.0, 7.4, 6.6, 2.7 y 6.9. Se asume que las mediciones provienen de una distribución normal con media desconocida $\theta$ (resistencia media real del concreto en obra) y varianza conocida igual a 4, que representa la variabilidad inherente al proceso de fabricación y ensayo. Además, el ingeniero incorpora información previa basada en experiencias con concretos similares utilizados en proyectos anteriores. Sin embargo, dado que estas experiencias son muy variables y pueden contener valores atípicos, decide modelar la media $\theta$ mediante una distribución a priori Cauchy(0, 1), que es robusta frente a posibles valores extremos.
>
> **b.** Estimar $\theta$ bajo la función pérdida cuadrática, valor absoluto y 0-1.
>
> Respuesta: 5.364097, 5.36471 y 5.365933

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ N @ y\mid\theta @ \theta @ 4
= Cauchy(0, 1): es la t de Student con 1 grado de libertad @ \ap{f(\theta)=\frac{1}{\pi(1+\theta^2)},\qquad\theta\in\mathbb R}
= Estimadores según la pérdida @ \begin{gathered}\text{cuadrática}\to\text{media posterior}\\\text{valor absoluto}\to\text{mediana posterior}\\\text{0-1}\to\text{moda posterior}\end{gathered}
```r
 # código del profesor (Ejemplo 23, pregunta 2)
 # Pregunta 2

esperado <- function(theta){
  theta*k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

E <- integrate(esperado, lower = 0, upper = Inf)$value
E

esperado.2 <- function(theta){
  (theta^2)*k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

E.2 <- integrate(esperado.2, lower = 0, upper = Inf)$value
E.2

E.2 - E^2

 #

 # código del profesor (Ejemplo 23, pregunta 3)
 # Pregunta 3

cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}

uniroot(cuantiles, interval = c(0.4, 1.0), q = 0.5, tol = 1e-10)$root

optimize(posterior, interval = c(0,4, 0.6), maximum = TRUE, tol = 1e-10)
abline(v = 0.4957732, col = 'red')

 #
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
# (Ejemplo 23, pregunta 1: la posterior)
y = np.array([1.61, 3.72, 2.00, 1.53, 0.43])
n = len(y); suma_y = y.sum()
f = lambda t: t**n*np.exp(-t*suma_y)/(1 + t**2)
k = 1/quad(f, 0, np.inf)[0]
posterior = lambda t: k*f(t)

# Pregunta 2: esperanza y varianza
E = quad(lambda t: t*posterior(t), 0, np.inf)[0]
E2 = quad(lambda t: t**2*posterior(t), 0, np.inf)[0]
print(round(E, 7), round(E2, 7), round(E2 - E**2, 8))

# Pregunta 3: mediana y moda
cuantiles = lambda t, q: quad(posterior, 0, t)[0] - q
print(round(brentq(cuantiles, 0.4, 1.0, args=(0.5,)), 7))
r = minimize_scalar(lambda t: -posterior(t), bounds=(0, 4), method='bounded', options={'xatol': 1e-10})
print(round(r.x, 7), round(-r.fun, 6))
t = np.linspace(0, 2, 400)
plt.plot(t, posterior(t)); plt.axvline(r.x, color='red'); plt.show()
#> 0.5905763 0.4052861 0.05650573
#> 0.5590199
#> 0.4957422 1.808853
```
:::

> **💡 Pistas**
>
> - Media, mediana y moda.

**Solución**

**Variable:** $y$: resistencia a la compresión (MPa), $y\in\mathbb R$; $\y=(7.1,\,6.2,\,\dots,\,6.9)$, $n=10$, $\bar y=5.51$. Parámetro $\theta\in\mathbb R$.

:::paso f Paso (b). Fundamental
? cada medición.
+ Normal con varianza 4
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{8\pi}}\,e^{-(y-\theta)^2/8}}$$
:::

:::paso v Paso (b). Verosimilitud
? las 10 probetas.
+ Multiplicamos y quitamos la constante
$$\ve{L(\theta\mid\y)\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{8}\right\}}$$
+ Sumamos y restamos $\bar y$; el término cruzado vale cero porque $\sum(y_i-\bar y)=0$
$$\sum(y_i-\theta)^2=\sum(y_i-\bar y)^2+10\,(\theta-\bar y)^2$$
+ La primera suma no tiene θ; $10/8=1.25$
$$\ve{L(\theta\mid\y)\propto e^{-1.25(\theta-5.51)^2}}$$
:::

:::paso a Paso (b). A priori
? Cauchy.
+ La Cauchy(0, 1) es $\frac{1}{\pi(1+\theta^2)}$; se tacha $1/\pi$
$$\ap{f(\theta)\propto\frac{1}{1+\theta^2}}$$
:::

:::paso p Paso (b). Posterior
? producto y constante.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{e^{-1.25(\theta-5.51)^2}}\;\ap{\frac{1}{1+\theta^2}}}$$
+ Queda
$$\begin{gathered}\po{f(\theta\mid\y)=k\,\frac{e^{-1.25(\theta-5.51)^2}}{1+\theta^2}}\\\po{-\infty<\theta<\infty}\end{gathered}$$
+ La Cauchy no es conjugada de la normal: k sale numéricamente.
:::

:::paso p Paso (b). Qué estimador pide cada pérdida
? se ve en el capítulo 4.
+ Cuadrática: la media
$$E[\theta\mid\y]=\int\theta\,\po{f(\theta\mid\y)}\,d\theta$$
+ Valor absoluto: la mediana, que resuelve
$$\int_{-\infty}^{\tilde\theta}\po{f(\theta\mid\y)}\,d\theta=0.5$$
+ 0-1: la moda, el máximo de la posterior. Ninguna de las tres sale a mano: `integrate`, `uniroot` y `optimize`.
:::

:::paso n Paso (b). En R
? los tres números.
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  exp(-1.25*(theta - 5.51)^2)/(1 + theta^2)
}
k <- 1/integrate(f, lower = -Inf, upper = Inf)$value   # cambia: los límites de θ
posterior <- function(theta) k*f(theta)
E <- integrate(function(theta) theta*posterior(theta), lower = -Inf, upper = Inf)$value
print(E, digits = 7)
cuantiles <- function(theta, q){
  integrate(posterior, lower = -Inf, upper = theta)$value - q   # cambia: el límite inferior
}
mediana <- uniroot(cuantiles, interval = c(0, 12), q = 0.5, tol = 1e-10)$root   # cambia: el intervalo y q
mediana
optimize(posterior, interval = c(0, 10), maximum = TRUE, tol = 1e-10)$maximum   # cambia: el intervalo
#> [1] 5.364095
#> [1] 5.36471
#> [1] 5.365915
```
```python
import numpy as np
from scipy.integrate import quad
f = lambda t: np.exp(-1.25*(t - 5.51)**2)/(1 + t**2)   # el núcleo de la posterior
k = 1/quad(f, -np.inf, np.inf)[0]
posterior = lambda t: k*f(t)
print(round(quad(lambda t: t*posterior(t), -np.inf, np.inf)[0], 7))   # media
from scipy.optimize import brentq
cuantil = lambda q: brentq(lambda t: quad(posterior, -np.inf, t)[0] - q, 0, 12)
print(round(cuantil(0.5), 7))   # mediana
from scipy.optimize import minimize_scalar
r = minimize_scalar(lambda t: -posterior(t), bounds=(0, 10), method='bounded', options={'xatol': 1e-10})
print(round(r.x, 6))            # moda
#> 5.3640953
#> 5.3647098
#> 5.365915
```
+ Queda
$$\boxed{\begin{gathered}\text{cuadrática: }5.364095\\\text{absoluta: }5.36471\\\text{0-1: }5.365915\end{gathered}}$$
+ La hoja trae 5.364097 y 5.365933: difieren en el sexto y en el quinto decimal por la tolerancia numérica.
+ Los datos mandan: la priori está centrada en 0, pero sus colas pesadas dejan que la posterior se quede cerca de $\bar y=5.51$.
:::


### 18. Pregunta 6c: intervalo central del 92 %

> **Enunciado**
>
> Suponga que un ingeniero civil está evaluando la resistencia a la compresión (en MPa) de un nuevo tipo de concreto utilizado en elementos estructurales prefabricados. Se toman diez probetas cilíndricas del concreto y se ensayan en laboratorio, obteniéndose las siguientes resistencias: 7.1, 6.2, 4.3, 3.5, 8.4, 2.0, 7.4, 6.6, 2.7 y 6.9. Se asume que las mediciones provienen de una distribución normal con media desconocida $\theta$ (resistencia media real del concreto en obra) y varianza conocida igual a 4, que representa la variabilidad inherente al proceso de fabricación y ensayo. Además, el ingeniero incorpora información previa basada en experiencias con concretos similares utilizados en proyectos anteriores. Sin embargo, dado que estas experiencias son muy variables y pueden contener valores atípicos, decide modelar la media $\theta$ mediante una distribución a priori Cauchy(0, 1), que es robusta frente a posibles valores extremos.
>
> **c.** Obtener un intervalo de credibilidad central posterior del 92 % para $\theta$.
>
> Respuesta: (4.240949, 6.484704)

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ N @ y\mid\theta @ \theta @ 4
= Cauchy(0, 1): es la t de Student con 1 grado de libertad @ \ap{f(\theta)=\frac{1}{\pi(1+\theta^2)},\qquad\theta\in\mathbb R}
= Intervalo central @ \begin{gathered}\Pr(\theta<a\mid\y)=\Pr(\theta>b\mid\y)=\alpha/2\end{gathered}
```r
 # código del profesor (Ejemplo 23, pregunta 4)
 # Pregunta 4

uniroot(cuantiles, interval = c(0, 0.5), q = 0.04)$root
uniroot(cuantiles, interval = c(1, 1.5), q = 0.96)$root

 #
```
```python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
# (Ejemplo 23, pregunta 1: la posterior)
y = np.array([1.61, 3.72, 2.00, 1.53, 0.43])
n = len(y); suma_y = y.sum()
f = lambda t: t**n*np.exp(-t*suma_y)/(1 + t**2)
k = 1/quad(f, 0, np.inf)[0]
posterior = lambda t: k*f(t)

cuantiles = lambda t, q: quad(posterior, 0, t)[0] - q

# Pregunta 4: intervalo central
print(round(brentq(cuantiles, 0, 0.5, args=(0.04,)), 5), round(brentq(cuantiles, 1, 1.5, args=(0.96,)), 5))
#> 0.24692 1.06462
```
:::

> **💡 Pistas**
>
> - 0.04 en cada cola.

**Solución**

**Variable:** $y$: resistencia a la compresión (MPa), $y\in\mathbb R$; $\y=(7.1,\,6.2,\,\dots,\,6.9)$, $n=10$, $\bar y=5.51$. Parámetro $\theta\in\mathbb R$.

:::paso f Paso (c). Fundamental
? cada medición.
+ Normal con varianza 4
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{8\pi}}\,e^{-(y-\theta)^2/8}}$$
:::

:::paso v Paso (c). Verosimilitud
? las 10 probetas.
+ Multiplicamos y quitamos la constante
$$\ve{L(\theta\mid\y)\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{8}\right\}}$$
+ Sumamos y restamos $\bar y$; el término cruzado vale cero porque $\sum(y_i-\bar y)=0$
$$\sum(y_i-\theta)^2=\sum(y_i-\bar y)^2+10\,(\theta-\bar y)^2$$
+ La primera suma no tiene θ; $10/8=1.25$
$$\ve{L(\theta\mid\y)\propto e^{-1.25(\theta-5.51)^2}}$$
:::

:::paso a Paso (c). A priori
? Cauchy.
+ La Cauchy(0, 1) es $\frac{1}{\pi(1+\theta^2)}$; se tacha $1/\pi$
$$\ap{f(\theta)\propto\frac{1}{1+\theta^2}}$$
:::

:::paso p Paso (c). Posterior
? producto y constante.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{e^{-1.25(\theta-5.51)^2}}\;\ap{\frac{1}{1+\theta^2}}}$$
+ Queda
$$\begin{gathered}\po{f(\theta\mid\y)=k\,\frac{e^{-1.25(\theta-5.51)^2}}{1+\theta^2}}\\\po{-\infty<\theta<\infty}\end{gathered}$$
+ La Cauchy no es conjugada de la normal: k sale numéricamente.
:::

:::paso n Paso (c). Los cuantiles 0.04 y 0.96
? dos uniroot.
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  exp(-1.25*(theta - 5.51)^2)/(1 + theta^2)
}
k <- 1/integrate(f, lower = -Inf, upper = Inf)$value   # cambia: los límites de θ
posterior <- function(theta) k*f(theta)
cuantiles <- function(theta, q){
  integrate(posterior, lower = -Inf, upper = theta)$value - q   # cambia: el límite inferior
}
uniroot(cuantiles, interval = c(0, 12), q = 0.04, tol = 1e-10)$root   # cambia: el intervalo y q
uniroot(cuantiles, interval = c(0, 12), q = 0.96, tol = 1e-10)$root   # cambia: el intervalo y q
#> [1] 4.240947
#> [1] 6.484705
```
```python
import numpy as np
from scipy.integrate import quad
f = lambda t: np.exp(-1.25*(t - 5.51)**2)/(1 + t**2)   # el núcleo de la posterior
k = 1/quad(f, -np.inf, np.inf)[0]
posterior = lambda t: k*f(t)
from scipy.optimize import brentq
cuantil = lambda q: brentq(lambda t: quad(posterior, -np.inf, t)[0] - q, 0, 12)
print(round(cuantil(0.04), 6))
print(round(cuantil(0.96), 6))
#> 4.240947
#> 6.484705
```
+ Queda
$$\boxed{(4.240947,\;6.484705)}$$
:::


### 19. Pregunta 6d: intervalo de máxima densidad del 95 %

> **Enunciado**
>
> Suponga que un ingeniero civil está evaluando la resistencia a la compresión (en MPa) de un nuevo tipo de concreto utilizado en elementos estructurales prefabricados. Se toman diez probetas cilíndricas del concreto y se ensayan en laboratorio, obteniéndose las siguientes resistencias: 7.1, 6.2, 4.3, 3.5, 8.4, 2.0, 7.4, 6.6, 2.7 y 6.9. Se asume que las mediciones provienen de una distribución normal con media desconocida $\theta$ (resistencia media real del concreto en obra) y varianza conocida igual a 4, que representa la variabilidad inherente al proceso de fabricación y ensayo. Además, el ingeniero incorpora información previa basada en experiencias con concretos similares utilizados en proyectos anteriores. Sin embargo, dado que estas experiencias son muy variables y pueden contener valores atípicos, decide modelar la media $\theta$ mediante una distribución a priori Cauchy(0, 1), que es robusta frente a posibles valores extremos.
>
> **d.** Obtener un intervalo de máxima densidad posterior del 95 % para $\theta$.
>
> Respuesta: (4.107062, 6.620192)

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ N @ y\mid\theta @ \theta @ 4
= Cauchy(0, 1): es la t de Student con 1 grado de libertad @ \ap{f(\theta)=\frac{1}{\pi(1+\theta^2)},\qquad\theta\in\mathbb R}
= Intervalo de máxima densidad @ \begin{gathered}\text{contiene probabilidad }1-\alpha\\f(a\mid\y)=f(b\mid\y)\ \text{en los extremos}\end{gathered}
```r
 # código del profesor (Ejemplo 23, pregunta 4)
 # Pregunta 4

uniroot(cuantiles, interval = c(0, 0.5), q = 0.04)$root
uniroot(cuantiles, interval = c(1, 1.5), q = 0.96)$root

 #
```
```python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
# (Ejemplo 23, pregunta 1: la posterior)
y = np.array([1.61, 3.72, 2.00, 1.53, 0.43])
n = len(y); suma_y = y.sum()
f = lambda t: t**n*np.exp(-t*suma_y)/(1 + t**2)
k = 1/quad(f, 0, np.inf)[0]
posterior = lambda t: k*f(t)

cuantiles = lambda t, q: quad(posterior, 0, t)[0] - q

# Pregunta 4: intervalo central
print(round(brentq(cuantiles, 0, 0.5, args=(0.04,)), 5), round(brentq(cuantiles, 1, 1.5, args=(0.96,)), 5))
#> 0.24692 1.06462
```
:::

> **💡 Pistas**
>
> - El profesor usa `hpd` de TeachingDemos en el capítulo 4.
> - `hpd` necesita una función cuantil: hay que escribirla con `uniroot`.

**Solución**

**Variable:** $y$: resistencia a la compresión (MPa), $y\in\mathbb R$; $\y=(7.1,\,6.2,\,\dots,\,6.9)$, $n=10$, $\bar y=5.51$. Parámetro $\theta\in\mathbb R$.

:::paso f Paso (d). Fundamental
? cada medición.
+ Normal con varianza 4
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{8\pi}}\,e^{-(y-\theta)^2/8}}$$
:::

:::paso v Paso (d). Verosimilitud
? las 10 probetas.
+ Multiplicamos y quitamos la constante
$$\ve{L(\theta\mid\y)\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{8}\right\}}$$
+ Sumamos y restamos $\bar y$; el término cruzado vale cero porque $\sum(y_i-\bar y)=0$
$$\sum(y_i-\theta)^2=\sum(y_i-\bar y)^2+10\,(\theta-\bar y)^2$$
+ La primera suma no tiene θ; $10/8=1.25$
$$\ve{L(\theta\mid\y)\propto e^{-1.25(\theta-5.51)^2}}$$
:::

:::paso a Paso (d). A priori
? Cauchy.
+ La Cauchy(0, 1) es $\frac{1}{\pi(1+\theta^2)}$; se tacha $1/\pi$
$$\ap{f(\theta)\propto\frac{1}{1+\theta^2}}$$
:::

:::paso p Paso (d). Posterior
? producto y constante.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{e^{-1.25(\theta-5.51)^2}}\;\ap{\frac{1}{1+\theta^2}}}$$
+ Queda
$$\begin{gathered}\po{f(\theta\mid\y)=k\,\frac{e^{-1.25(\theta-5.51)^2}}{1+\theta^2}}\\\po{-\infty<\theta<\infty}\end{gathered}$$
+ La Cauchy no es conjugada de la normal: k sale numéricamente.
:::

:::paso n Paso (d). HPD
? el intervalo más corto con 95 %.
+ `hpd` pide la función cuantil. Como la posterior no es conocida, la armamos: para cada probabilidad p, el valor que la acumula.
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  exp(-1.25*(theta - 5.51)^2)/(1 + theta^2)
}
k <- 1/integrate(f, lower = -Inf, upper = Inf)$value   # cambia: los límites de θ
posterior <- function(theta) k*f(theta)
cuantiles <- function(theta, q){
  integrate(posterior, lower = -Inf, upper = theta)$value - q   # cambia: el límite inferior
}
qposterior <- function(p){
  uniroot(cuantiles, interval = c(-5, 15), q = p, tol = 1e-10)$root
}
library(TeachingDemos)
hpd(qposterior, conf = 0.95)
#> [1] 4.107539 6.619665
```
```python
import numpy as np
from scipy.integrate import quad
f = lambda t: np.exp(-1.25*(t - 5.51)**2)/(1 + t**2)   # el núcleo de la posterior
k = 1/quad(f, -np.inf, np.inf)[0]
posterior = lambda t: k*f(t)
from scipy.optimize import brentq
cuantil = lambda q: brentq(lambda t: quad(posterior, -np.inf, t)[0] - q, -5, 15)
from scipy.optimize import minimize_scalar
# el intervalo más corto que junta 95 %
largo = lambda p: cuantil(p + 0.95) - cuantil(p)
p = minimize_scalar(largo, bounds=(0.0001, 0.0499), method='bounded', options={'xatol': 1e-9}).x
print(round(cuantil(p), 6), round(cuantil(p + 0.95), 6))
#> 4.107539 6.619665
```
+ Queda
$$\boxed{(4.107539,\;6.619665)}$$
+ La hoja da (4.107062, 6.620192): difiere en 0.0005, probablemente por la tolerancia numérica. En el nuestro la densidad es igual en los dos extremos (0.0911), que es lo que define al HPD.
:::


### 20. Pregunta 7a: posterior de la forma en la calibración

> **Enunciado**
>
> Una empresa de envases metálicos estudia los tiempos (horas) requeridos para calibrar una prensa hidráulica al inicio de cada turno. Estudios anteriores muestran que los tiempos de calibración pueden modelarse mediante una distribución gamma con parámetro de escala inversa $\beta=2$. El parámetro de forma está relacionado con la estabilidad del proceso de calibración y se asume que su distribución a priori es Rayleigh con parámetro de escala $\sigma=3$. Se registran los tiempos de calibración, en horas, de ocho turnos seleccionados aleatoriamente: 0.9667, 0.1213, 0.1075, 0.1354, 0.1257, 0.1153, 0.0958 y 0.1233.
>
> **a.** Obtener la distribución posterior. Presentar el procedimiento que justifica los resultados obtenidos. Para hallar la constante integrar desde 0 hasta 4.

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ G @ y\mid\theta @ \theta @ 2
= Rayleigh(σ): es la Weibull(2, σ√2) @ \ap{f(\theta)=\frac{\theta}{\sigma^2}\,e^{-\theta^2/(2\sigma^2)},\qquad\theta>0}
```r
 # código del profesor (Ejemplo 23, pregunta 1)
 # Pregunta 1

y <- c(1.61, 3.72, 2.00, 1.53, 0.43)
n <- length(y)
suma.y <- sum(y)

f <- function(theta){
  (theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

k <- 1/integrate(f, lower = 0, upper = Inf)$value
k

posterior <- function(theta) {
  k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

curve(posterior, from = 0, to = 2, xname = 'theta', ylab = 'Distribucion posterior')

 #
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
# Ejemplo 23, pregunta 1: la constante, con una integral
y = np.array([1.61, 3.72, 2.00, 1.53, 0.43])
n = len(y); suma_y = y.sum()
f = lambda t: t**n*np.exp(-t*suma_y)/(1 + t**2)
k = 1/quad(f, 0, np.inf)[0]
print(round(k, 4))
posterior = lambda t: k*f(t)
t = np.linspace(0, 2, 400)
plt.plot(t, posterior(t)); plt.ylabel('Distribución posterior'); plt.show()
#> 7527.9682
```
:::

> **💡 Pistas**
>
> - Junta $2^8$ con el producto de los datos.
> - Rayleigh: $\theta e^{-\theta^2/(2\sigma^2)}$.

**Solución**

**Variable:** $y$: tiempo de calibración (h), $y>0$; $\y=(0.9667,\,0.1213,\,\dots,\,0.1233)$, $n=8$. Parámetro $\theta>0$.

:::paso f Paso (a). Fundamental
? cada tiempo.
+ Gamma con forma θ y tasa 2
$$\fu{f(y\mid\theta)=\frac{2^\theta}{\Gamma(\theta)}\,y^{\theta-1}e^{-2y}}$$
:::

:::paso v Paso (a). Verosimilitud
? las 8 observaciones.
+ Multiplicamos
$$\ve{L(\theta\mid\y)=\frac{2^{8\theta}}{\Gamma^8(\theta)}\Big(\prod y_i\Big)^{\theta-1}e^{-2\sum y_i}}$$
+ Se tacha lo que no tiene θ: $e^{-2\sum y_i}$ y $(\prod y_i)^{-1}$. Queda la base $2^8\prod y_i=0.0000748$
$$\ve{L(\theta\mid\y)\propto\frac{(0.0000748)^\theta}{\Gamma^8(\theta)}}$$
:::

:::paso a Paso (a). A priori
? Rayleigh(3).
+ Con $\sigma^2=9$
$$\ap{f(\theta)=\frac{\theta}{9}\,e^{-\theta^2/18}}$$
+ $1/9$ no tiene θ: se tacha
$$\ap{f(\theta)\propto\theta\,e^{-\theta^2/18}}$$
:::

:::paso p Paso (a). Posterior
? producto y constante, integrando de 0 a 4.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{\frac{(0.0000748)^\theta}{\Gamma^8(\theta)}}\;\ap{\theta\,e^{-\theta^2/18}}}$$
+ Queda
$$\po{f(\theta\mid\y)=k\,\frac{\theta\,(0.0000748)^\theta}{\Gamma^8(\theta)}\,e^{-\theta^2/18}}$$
+ La constante, como pide el enunciado
$$k=\frac{1}{\int_0^4\frac{\theta\,(2^8\prod y_i)^\theta}{\Gamma^8(\theta)}e^{-\theta^2/18}\,d\theta}$$
:::

:::paso p Paso (a). La constante en R
? el valor de k.
```r
y <- c(0.9667, 0.1213, 0.1075, 0.1354, 0.1257, 0.1153, 0.0958, 0.1233)
prod(y)*2^8
f <- function(theta){   # cambia: el núcleo de la posterior
  theta*((prod(y)*2^8)^theta)/(gamma(theta)^8)*exp(-theta^2/18)
}
k <- 1/integrate(f, lower = 0, upper = 4)$value   # cambia: los límites de θ
k
posterior <- function(theta) k*f(theta)
#> [1] 7.480193e-05
#> [1] 15987.9
```
```python
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
y = np.array([0.9667, 0.1213, 0.1075, 0.1354, 0.1257, 0.1153, 0.0958, 0.1233])
c = y.prod()*2**8
print(c)
f = lambda t: t*c**t/gamma(t)**8*np.exp(-t**2/18)   # el núcleo de la posterior
k = 1/quad(f, 0, 4)[0]
print(round(k, 1))
posterior = lambda t: k*f(t)
#> 7.48019266552262e-05
#> 15987.9
```
+ Queda
$$\boxed{\begin{gathered}\po{f(\theta\mid\y)\approx15988\,\frac{\theta\,(0.0000748)^\theta}{\Gamma^8(\theta)}e^{-\theta^2/18}}\\\theta>0\end{gathered}}$$
+ El dominio de θ es toda la recta positiva; el 4 solo sirve para integrar. No se pierde nada: por encima de 4 la probabilidad es del orden de $10^{-20}$.
+ La hoja no trae respuesta. La constante cambia según qué factores sin θ se dejen dentro; la distribución es la misma.
:::


### 21. Pregunta 7b: estimar θ con pérdida valor absoluto

> **Enunciado**
>
> Una empresa de envases metálicos estudia los tiempos (horas) requeridos para calibrar una prensa hidráulica al inicio de cada turno. Estudios anteriores muestran que los tiempos de calibración pueden modelarse mediante una distribución gamma con parámetro de escala inversa $\beta=2$. El parámetro de forma está relacionado con la estabilidad del proceso de calibración y se asume que su distribución a priori es Rayleigh con parámetro de escala $\sigma=3$. Se registran los tiempos de calibración, en horas, de ocho turnos seleccionados aleatoriamente: 0.9667, 0.1213, 0.1075, 0.1354, 0.1257, 0.1153, 0.0958 y 0.1233.
>
> **b.** Estimar el parámetro usando la función pérdida valor absoluto. Presentar los códigos en R usados para obtener su respuesta.

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ G @ y\mid\theta @ \theta @ 2
= Rayleigh(σ): es la Weibull(2, σ√2) @ \ap{f(\theta)=\frac{\theta}{\sigma^2}\,e^{-\theta^2/(2\sigma^2)},\qquad\theta>0}
= Estimadores según la pérdida @ \begin{gathered}\text{cuadrática}\to\text{media posterior}\\\text{valor absoluto}\to\text{mediana posterior}\\\text{0-1}\to\text{moda posterior}\end{gathered}
```r
 # código del profesor (Ejemplo 23, pregunta 3)
 # Pregunta 3

cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}

uniroot(cuantiles, interval = c(0.4, 1.0), q = 0.5, tol = 1e-10)$root

optimize(posterior, interval = c(0,4, 0.6), maximum = TRUE, tol = 1e-10)
abline(v = 0.4957732, col = 'red')

 #
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
# (Ejemplo 23, pregunta 1: la posterior)
y = np.array([1.61, 3.72, 2.00, 1.53, 0.43])
n = len(y); suma_y = y.sum()
f = lambda t: t**n*np.exp(-t*suma_y)/(1 + t**2)
k = 1/quad(f, 0, np.inf)[0]
posterior = lambda t: k*f(t)

# Pregunta 3: mediana y moda
cuantiles = lambda t, q: quad(posterior, 0, t)[0] - q
print(round(brentq(cuantiles, 0.4, 1.0, args=(0.5,)), 7))
r = minimize_scalar(lambda t: -posterior(t), bounds=(0, 4), method='bounded', options={'xatol': 1e-10})
print(round(r.x, 7), round(-r.fun, 6))
t = np.linspace(0, 2, 400)
plt.plot(t, posterior(t)); plt.axvline(r.x, color='red'); plt.show()
#> 0.5590199
#> 0.4957422 1.808853
```
:::

> **💡 Pistas**
>
> - Valor absoluto: mediana.

**Solución**

**Variable:** $y$: tiempo de calibración (h), $y>0$; $\y=(0.9667,\,0.1213,\,\dots,\,0.1233)$, $n=8$. Parámetro $\theta>0$.

:::paso f Paso (b). Fundamental
? cada tiempo.
+ Gamma con forma θ y tasa 2
$$\fu{f(y\mid\theta)=\frac{2^\theta}{\Gamma(\theta)}\,y^{\theta-1}e^{-2y}}$$
:::

:::paso v Paso (b). Verosimilitud
? las 8 observaciones.
+ Multiplicamos
$$\ve{L(\theta\mid\y)=\frac{2^{8\theta}}{\Gamma^8(\theta)}\Big(\prod y_i\Big)^{\theta-1}e^{-2\sum y_i}}$$
+ Se tacha lo que no tiene θ: $e^{-2\sum y_i}$ y $(\prod y_i)^{-1}$. Queda la base $2^8\prod y_i=0.0000748$
$$\ve{L(\theta\mid\y)\propto\frac{(0.0000748)^\theta}{\Gamma^8(\theta)}}$$
:::

:::paso a Paso (b). A priori
? Rayleigh(3).
+ Con $\sigma^2=9$
$$\ap{f(\theta)=\frac{\theta}{9}\,e^{-\theta^2/18}}$$
+ $1/9$ no tiene θ: se tacha
$$\ap{f(\theta)\propto\theta\,e^{-\theta^2/18}}$$
:::

:::paso p Paso (b). Posterior
? producto y constante, integrando de 0 a 4.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{\frac{(0.0000748)^\theta}{\Gamma^8(\theta)}}\;\ap{\theta\,e^{-\theta^2/18}}}$$
+ Queda
$$\po{f(\theta\mid\y)=k\,\frac{\theta\,(0.0000748)^\theta}{\Gamma^8(\theta)}\,e^{-\theta^2/18}}$$
+ La constante, como pide el enunciado
$$k=\frac{1}{\int_0^4\frac{\theta\,(2^8\prod y_i)^\theta}{\Gamma^8(\theta)}e^{-\theta^2/18}\,d\theta}$$
:::

:::paso n Paso (b). La mediana
? un uniroot.
+ La mediana resuelve
$$\int_0^{\tilde\theta}\po{f(\theta\mid\y)}\,d\theta=0.5$$
```r
y <- c(0.9667, 0.1213, 0.1075, 0.1354, 0.1257, 0.1153, 0.0958, 0.1233)
prod(y)*2^8
f <- function(theta){   # cambia: el núcleo de la posterior
  theta*((prod(y)*2^8)^theta)/(gamma(theta)^8)*exp(-theta^2/18)
}
k <- 1/integrate(f, lower = 0, upper = 4)$value   # cambia: los límites de θ
posterior <- function(theta) k*f(theta)
cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}
mediana <- uniroot(cuantiles, interval = c(0.1, 3.9), q = 0.5, tol = 1e-10)$root   # cambia: el intervalo y q
mediana
#> [1] 7.480193e-05
#> [1] 0.8022209
```
```python
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
y = np.array([0.9667, 0.1213, 0.1075, 0.1354, 0.1257, 0.1153, 0.0958, 0.1233])
c = y.prod()*2**8
print(c)
f = lambda t: t*c**t/gamma(t)**8*np.exp(-t**2/18)   # el núcleo de la posterior
k = 1/quad(f, 0, 4)[0]
posterior = lambda t: k*f(t)
from scipy.optimize import brentq
cuantil = lambda q: brentq(lambda t: quad(posterior, 0, t)[0] - q, 0.1, 3.9)
print(round(cuantil(0.5), 7))   # mediana
#> 7.48019266552262e-05
#> 0.8022211
```
+ Queda
$$\boxed{\hat\theta=0.8022}$$
:::


### 22. Pregunta 8a: posterior del trabajo voluntario

> **Enunciado**
>
> Una organización sin fines de lucro evalúa el tiempo (en miles de horas) que los estudiantes dedican a realizar trabajo voluntario cada mes. Se toma una muestra aleatoria de 5 estudiantes y se pregunta cuánto tiempo dedicaron a trabajar voluntariamente el mes pasado encontrando una media de ocho horas. Se sabe que la distribución fundamental es exponencial con parámetro $\theta$, cuya distribución a priori es proporcional a $\theta^3\exp\{-2\theta\}$.
>
> **a.** Hallar la distribución posterior.
>
> Respuesta: $\mathcal G(\alpha_5=9,\beta_5=2.04)$

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
Fundamental @ E @ y\mid\theta @ \theta
A priori @ G @ \theta @ 4 @ 2
~ El profesor no dio código para esta parte: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - Ojo con las unidades: miles de horas.
> - La priori tiene forma de gamma.

**Solución**

**Variable:** $y$: tiempo de trabajo voluntario al mes (miles de horas), $y>0$; $\y=(y_1,\dots,y_5)$, $\bar y=8$ horas $=0.008$ miles de horas, así que $\sum y_i=0.04$.

:::paso f Paso (a). Fundamental
? exponencial.
+ De Gelman
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}}$$
:::

:::paso v Paso (a). Verosimilitud
? 5 estudiantes.
+ Los datos están en **miles** de horas
$$\ve{L(\theta\mid\y)=\theta^5e^{-\theta\sum y_i}=\theta^5e^{-0.04\,\theta}}$$
:::

:::paso a Paso (a). A priori
? reconocer la gamma.
+ $\theta^{\alpha-1}e^{-\beta\theta}$ con $\alpha-1=3$ y $\beta=2$
$$\ap{\theta\sim\mathcal G(4,\,2)}$$
:::

:::paso p Paso (a). Posterior
? multiplicar y reconocer el núcleo.
+ Multiplicamos la verosimilitud por la priori; se suman los exponentes
$$\po{f(\theta\mid\y)\propto\theta^{5+3}e^{-(2+0.04)\theta}=\theta^8e^{-2.04\theta}}$$
+ Es el núcleo de una gamma: $\alpha_5-1=8$ y $\beta_5=2.04$
$$\boxed{\po{\theta\mid\y\sim\mathcal G(9,\,2.04)}}$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
n, suma = 5, 5 * 0.008                              # 8 horas = 0.008 miles de horas
nucleo = lambda t: t**n * np.exp(-t * suma) * t**3 * np.exp(-2 * t)   # verosimilitud x priori
k = quad(nucleo, 0, np.inf)[0]
print(9, round(2 + suma, 2))                        # alfa y beta de la posterior
for t in [3, 5]:                                    # el núcleo entre su integral, y la gamma
    print(t, round(nucleo(t) / k, 5), round(stats.gamma.pdf(t, 9, scale=1 / 2.04), 5))
#> 9 2.04
#> 3 0.2189 0.2189
#> 5 0.22035 0.22035
```


### 23. Pregunta 8b: Monte Carlo para h(θ) = exp(−θ)

> **Enunciado**
>
> Una organización sin fines de lucro evalúa el tiempo (en miles de horas) que los estudiantes dedican a realizar trabajo voluntario cada mes. Se toma una muestra aleatoria de 5 estudiantes y se pregunta cuánto tiempo dedicaron a trabajar voluntariamente el mes pasado encontrando una media de ocho horas. Se sabe que la distribución fundamental es exponencial con parámetro $\theta$, cuya distribución a priori es proporcional a $\theta^3\exp\{-2\theta\}$.
>
> **b.** Usar el método de Montecarlo para estimar $h(\theta)=\exp\{-\theta\}$ usando una muestra de 4000 valores simulados desde la distribución posterior con `set.seed(5863)`.
>
> Respuesta: 0.0291472

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
Fundamental @ E @ y\mid\theta @ \theta
A priori @ G @ \theta @ 4 @ 2
= Monte Carlo @ \begin{gathered}\bar h=\frac1m\sum_{j=1}^m h(\theta^{(j)})\\EE_h=\sqrt{\frac{1}{m(m-1)}\sum_{j=1}^m\big(h(\theta^{(j)})-\bar h\big)^2}\end{gathered}
```r
 # código del profesor (Ejemplo 24)
 # Distribución posterior

n <- 16
y <- 7
alpha <- 2
beta <- 4

alpha.n <- y + alpha
beta.n <- n - y + beta
alpha.n
beta.n

 # Simulación a partir de la distribución posterior

RNGkind(sample.kind = "Rejection")
set.seed(500)
theta <- rbeta(1000, shape1 = alpha.n, shape2 = beta.n)
h <- mean(log(theta))
h

ee.h <- sqrt(var(log(theta))/1000)
ee.h

 # Histograma para los valores simulados de log(theta)

hist(log(theta), freq = FALSE)
```
```python
import matplotlib.pyplot as plt
import numpy as np
# Ejemplo 24: posterior
n, y = 16, 7
alpha, beta = 2, 4
alpha_n = y + alpha
beta_n = n - y + beta
print(alpha_n, beta_n)

# Monte Carlo para h = log(theta)
rng = np.random.default_rng(500)
h = np.log(rng.beta(alpha_n, beta_n, 1000))
print(h.mean().round(7), (h.std(ddof=1)/np.sqrt(1000)).round(8))   # estimación y su error estándar
plt.hist(h, density=True); plt.show()
#> 9 13
#> -0.9223179 0.00862801
```
:::

> **💡 Pistas**
>
> - Simula θ de la posterior y promedia $e^{-\theta}$.
> - Es su Ejemplo 24 cambiando la distribución y h.

**Solución**

**Variable:** $y$: tiempo de trabajo voluntario al mes (miles de horas), $y>0$; $\y=(y_1,\dots,y_5)$, $\bar y=8$ horas $=0.008$ miles de horas, así que $\sum y_i=0.04$.

:::paso f Paso (b). Fundamental
? exponencial.
+ De Gelman
$$\fu{f(y\mid\theta)=\theta e^{-\theta y}}$$
:::

:::paso v Paso (b). Verosimilitud
? 5 estudiantes.
+ Los datos están en **miles** de horas
$$\ve{L(\theta\mid\y)=\theta^5e^{-\theta\sum y_i}=\theta^5e^{-0.04\,\theta}}$$
:::

:::paso a Paso (b). A priori
? reconocer la gamma.
+ $\theta^{\alpha-1}e^{-\beta\theta}$ con $\alpha-1=3$ y $\beta=2$
$$\ap{\theta\sim\mathcal G(4,\,2)}$$
:::

:::paso p Paso (b). Posterior
? multiplicar y reconocer el núcleo.
+ Multiplicamos la verosimilitud por la priori; se suman los exponentes
$$\po{f(\theta\mid\y)\propto\theta^{5+3}e^{-(2+0.04)\theta}=\theta^8e^{-2.04\theta}}$$
+ Es el núcleo de una gamma: $\alpha_5-1=8$ y $\beta_5=2.04$
$$\boxed{\po{\theta\mid\y\sim\mathcal G(9,\,2.04)}}$$
:::

:::paso r Paso (b). Monte Carlo
? el promedio de h sobre las simulaciones.
+ Queremos
$$\begin{gathered}E[e^{-\theta}\mid\y]=\int_0^\infty e^{-\theta}\po{f(\theta\mid\y)}\,d\theta\\\approx\frac1m\sum_{j=1}^m e^{-\theta^{(j)}}\end{gathered}$$
```r
RNGkind(sample.kind = "Rejection")
set.seed(5863)   # cambia: la semilla
theta <- rgamma(4000, shape = 9, rate = 2.04)   # cambia: la posterior
h <- mean(exp(-theta))   # cambia: h(theta)
h
ee.h <- sqrt(var(exp(-theta))/4000)   # cambia: h(theta) y m
ee.h
#> [1] 0.0291472
#> [1] 0.0006426316
```
```python
import numpy as np
rng = np.random.default_rng(5863)
theta = rng.gamma(9, 1/2.04, 4000)   # el segundo es 1/tasa
h = np.exp(-theta)
print(h.mean().round(7))
print((h.std(ddof=1)/np.sqrt(4000)).round(9))   # error estándar
#> 0.0290139
#> 0.000603513
```
+ Queda
$$\boxed{\bar h=0.0291472,\qquad EE_h=0.00064}$$
+ Comprobación. No está en las diapositivas: se deduce. Aquí la integral sí sale a mano, porque queda el núcleo de una $\mathcal G(9,\,3.04)$
$$\begin{gathered}E[e^{-\theta}\mid\y]=\frac{2.04^9}{\Gamma(9)}\int_0^\infty\theta^8e^{-3.04\,\theta}\,d\theta\\=\left(\frac{2.04}{3.04}\right)^9=0.0276\end{gathered}$$
+ La diferencia con 0.0291 es error de simulación (unos 2.4 errores estándar).
:::


### 24. Pregunta 9a: posterior con priori gamma inversa

> **Enunciado**
>
> Para obtener una medida de calidad particular se toman 5 observaciones independientes desde la distribución $f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\exp\left\{-\frac{y}{2\theta}\right\}$. De experiencias pasadas se sabe que la distribución de $\theta$ es sesgada hacia la derecha cuya media es 4 y su punto más alto se obtiene cuando $\theta=2$. Suponga que se decide utilizar una distribución gamma inversa $(\alpha,\beta)$ para $\theta$. Sugerencia: usar la función `rinvgamma(q = , alpha = , beta = )` dentro de la librería `extraDistr`. Las observaciones obtenidas en la muestra fueron: 1.31, 2.16, 1.83, 3.21 y 2.91.
>
> **a.** Hallar la distribución posterior.
>
> Respuesta: $\mathcal{GI}(\alpha_5=5.5,\beta_5=13.71)$

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= La del enunciado @ \fu{f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\,e^{-y/(2\theta)}}
A priori @ GI @ \theta @ \alpha @ \beta
= Media y moda de la gamma inversa (Gelman) @ E=\frac{\beta}{\alpha-1},\qquad Moda=\frac{\beta}{\alpha+1}
~ El profesor no dio código para esta parte: se desarrolla a mano.
:::

> **💡 Pistas**
>
> - Media $\beta/(\alpha-1)$ y moda $\beta/(\alpha+1)$.
> - Aquí la priori sí es conjugada.

**Solución**

**Variable:** $y$: medida de calidad, $y>0$; $\y=(1.31,\,2.16,\,1.83,\,3.21,\,2.91)$, $n=5$, $\sum y_i=11.42$. Parámetro $\theta>0$.

:::paso f Paso (a). Fundamental
? la del enunciado.
+ Como la dan
$$\fu{f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\,e^{-y/(2\theta)}}$$
+ **Ojo:** así escrita no integra 1. Con $y^2$ en el exponente sí integra 1 para $y>0$ (es la mitad de una normal), y la posterior sería $\mathcal{GI}(5.5,\,22.25)$. Se resuelve como está, porque así sale la respuesta de la hoja.
:::

:::paso v Paso (a). Verosimilitud
? 5 observaciones.
+ Sin las constantes
$$\begin{gathered}\ve{L(\theta\mid\y)\propto\theta^{-5/2}\,e^{-\sum y_i/(2\theta)}}\\\ve{=\theta^{-5/2}e^{-5.71/\theta}}\end{gathered}$$
:::

:::paso a Paso (a). A priori
? sacar α y β de la media y la moda.
+ Las dos condiciones
$$\begin{gathered}\frac{\beta}{\alpha-1}=4\\\frac{\beta}{\alpha+1}=2\end{gathered}$$
+ Despejamos β en las dos e igualamos
$$\begin{gathered}4(\alpha-1)=2(\alpha+1)\\2\alpha=6\;\Rightarrow\;\alpha=3\\\beta=4(3-1)=8\end{gathered}$$
+ Queda $\theta\sim\mathcal{GI}(3,\,8)$; sin su constante
$$\ap{f(\theta)\propto\theta^{-4}e^{-8/\theta}}$$
:::

:::paso p Paso (a). Posterior
? reconocer el núcleo.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)\propto\ve{\theta^{-5/2}e^{-5.71/\theta}}\;\ap{\theta^{-4}e^{-8/\theta}}}$$
+ Sumamos exponentes: $\tfrac52+4=6.5=5.5+1$ y $5.71+8=13.71$
$$\po{f(\theta\mid\y)\propto\theta^{-(5.5+1)}e^{-13.71/\theta}}$$
+ Gamma inversa
$$\boxed{\po{\theta\mid\y\sim\mathcal{GI}(5.5,\;13.71)}}$$
:::

```python
# Comprobación con números: la solución es la de arriba
import numpy as np
from scipy import stats
from scipy.integrate import quad
y = np.array([1.31, 2.16, 1.83, 3.21, 2.91]); n = len(y)
# media b/(a-1) = 4 y moda b/(a+1) = 2: dos ecuaciones lineales en a y b
a, b = np.linalg.solve([[4, -1], [2, -1]], [4, -2])
print(round(a, 2), round(b, 2))
an, bn = a + n / 2, b + y.sum() / 2
print(round(an, 2), round(bn, 2))
nucleo = lambda t: np.prod(np.sqrt(2 / (t * np.pi)) * np.exp(-y / (2 * t))) * stats.invgamma.pdf(t, a, scale=b)
k = quad(nucleo, 0, np.inf)[0]
for t in [2, 4]:   # verosimilitud x priori entre su integral, y la gamma inversa
    print(t, round(nucleo(t) / k, 5), round(stats.invgamma.pdf(t, an, scale=bn), 5))
#> 3.0 8.0
#> 5.5 13.71
#> 2 0.39909 0.39909
#> 4 0.1358 0.1358
```


### 25. Pregunta 9b: Monte Carlo para el log de la desviación

> **Enunciado**
>
> Para obtener una medida de calidad particular se toman 5 observaciones independientes desde la distribución $f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\exp\left\{-\frac{y}{2\theta}\right\}$. De experiencias pasadas se sabe que la distribución de $\theta$ es sesgada hacia la derecha cuya media es 4 y su punto más alto se obtiene cuando $\theta=2$. Suponga que se decide utilizar una distribución gamma inversa $(\alpha,\beta)$ para $\theta$. Sugerencia: usar la función `rinvgamma(q = , alpha = , beta = )` dentro de la librería `extraDistr`. Las observaciones obtenidas en la muestra fueron: 1.31, 2.16, 1.83, 3.21 y 2.91.
>
> **b.** Usar el método de Monte Carlo para estimar $h(\theta)=\log\sqrt\theta$ usando una muestra de 4000 valores simulados desde la distribución posterior y `set.seed(4217)`.
>
> Respuesta: 0.5105757

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= La del enunciado @ \fu{f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\,e^{-y/(2\theta)}}
A priori @ GI @ \theta @ \alpha @ \beta
= Media y moda de la gamma inversa (Gelman) @ E=\frac{\beta}{\alpha-1},\qquad Moda=\frac{\beta}{\alpha+1}
= Monte Carlo @ \begin{gathered}\bar h=\frac1m\sum_{j=1}^m h(\theta^{(j)})\\EE_h=\sqrt{\frac{1}{m(m-1)}\sum_{j=1}^m\big(h(\theta^{(j)})-\bar h\big)^2}\end{gathered}
```r
 # código del profesor (Ejemplo 24)
 # Distribución posterior

n <- 16
y <- 7
alpha <- 2
beta <- 4

alpha.n <- y + alpha
beta.n <- n - y + beta
alpha.n
beta.n

 # Simulación a partir de la distribución posterior

RNGkind(sample.kind = "Rejection")
set.seed(500)
theta <- rbeta(1000, shape1 = alpha.n, shape2 = beta.n)
h <- mean(log(theta))
h

ee.h <- sqrt(var(log(theta))/1000)
ee.h

 # Histograma para los valores simulados de log(theta)

hist(log(theta), freq = FALSE)
```
```python
import matplotlib.pyplot as plt
import numpy as np
# Ejemplo 24: posterior
n, y = 16, 7
alpha, beta = 2, 4
alpha_n = y + alpha
beta_n = n - y + beta
print(alpha_n, beta_n)

# Monte Carlo para h = log(theta)
rng = np.random.default_rng(500)
h = np.log(rng.beta(alpha_n, beta_n, 1000))
print(h.mean().round(7), (h.std(ddof=1)/np.sqrt(1000)).round(8))   # estimación y su error estándar
plt.hist(h, density=True); plt.show()
#> 9 13
#> -0.9223179 0.00862801
```
:::

> **💡 Pistas**
>
> - `rinvgamma` de extraDistr.
> - Promedia `log(sqrt(theta))`.

**Solución**

**Variable:** $y$: medida de calidad, $y>0$; $\y=(1.31,\,2.16,\,1.83,\,3.21,\,2.91)$, $n=5$, $\sum y_i=11.42$. Parámetro $\theta>0$.

:::paso f Paso (b). Fundamental
? la del enunciado.
+ Como la dan
$$\fu{f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\,e^{-y/(2\theta)}}$$
+ **Ojo:** así escrita no integra 1. Con $y^2$ en el exponente sí integra 1 para $y>0$ (es la mitad de una normal), y la posterior sería $\mathcal{GI}(5.5,\,22.25)$. Se resuelve como está, porque así sale la respuesta de la hoja.
:::

:::paso v Paso (b). Verosimilitud
? 5 observaciones.
+ Sin las constantes
$$\begin{gathered}\ve{L(\theta\mid\y)\propto\theta^{-5/2}\,e^{-\sum y_i/(2\theta)}}\\\ve{=\theta^{-5/2}e^{-5.71/\theta}}\end{gathered}$$
:::

:::paso a Paso (b). A priori
? sacar α y β de la media y la moda.
+ Las dos condiciones
$$\begin{gathered}\frac{\beta}{\alpha-1}=4\\\frac{\beta}{\alpha+1}=2\end{gathered}$$
+ Despejamos β en las dos e igualamos
$$\begin{gathered}4(\alpha-1)=2(\alpha+1)\\2\alpha=6\;\Rightarrow\;\alpha=3\\\beta=4(3-1)=8\end{gathered}$$
+ Queda $\theta\sim\mathcal{GI}(3,\,8)$; sin su constante
$$\ap{f(\theta)\propto\theta^{-4}e^{-8/\theta}}$$
:::

:::paso p Paso (b). Posterior
? reconocer el núcleo.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)\propto\ve{\theta^{-5/2}e^{-5.71/\theta}}\;\ap{\theta^{-4}e^{-8/\theta}}}$$
+ Sumamos exponentes: $\tfrac52+4=6.5=5.5+1$ y $5.71+8=13.71$
$$\po{f(\theta\mid\y)\propto\theta^{-(5.5+1)}e^{-13.71/\theta}}$$
+ Gamma inversa
$$\boxed{\po{\theta\mid\y\sim\mathcal{GI}(5.5,\;13.71)}}$$
:::

:::paso r Paso (b). Monte Carlo
? promedio de h.
+ Queremos
$$E[\log\sqrt\theta\mid\y]\approx\frac1m\sum_{j=1}^m\log\sqrt{\theta^{(j)}}$$
```r
library(extraDistr)
RNGkind(sample.kind = "Rejection")
set.seed(4217)   # cambia: la semilla
theta <- rinvgamma(4000, alpha = 5.5, beta = 13.71)   # cambia: la posterior
h <- mean(log(sqrt(theta)))   # cambia: h(theta)
h
sqrt(var(log(sqrt(theta)))/4000)   # cambia: h(theta) y m
#> [1] 0.5105757
#> [1] 0.003507062
```
```python
import numpy as np
rng = np.random.default_rng(4217)
theta = 13.71/rng.gamma(5.5, 1, 4000)   # así se simula una gamma inversa(5.5, 13.71)
h = np.log(np.sqrt(theta))
print(h.mean().round(7))
print((h.std(ddof=1)/np.sqrt(4000)).round(9))   # error estándar
#> 0.5018328
#> 0.003469154
```
+ Queda
$$\boxed{\bar h=0.5105757,\qquad EE_h=0.0035}$$
:::


### 26. Pregunta 9c: muestreo de rechazo con envolvente gamma inversa

> **Enunciado**
>
> Para obtener una medida de calidad particular se toman 5 observaciones independientes desde la distribución $f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\exp\left\{-\frac{y}{2\theta}\right\}$. De experiencias pasadas se sabe que la distribución de $\theta$ es sesgada hacia la derecha cuya media es 4 y su punto más alto se obtiene cuando $\theta=2$. Suponga que se decide utilizar una distribución gamma inversa $(\alpha,\beta)$ para $\theta$. Sugerencia: usar la función `rinvgamma(q = , alpha = , beta = )` dentro de la librería `extraDistr`. Las observaciones obtenidas en la muestra fueron: 1.31, 2.16, 1.83, 3.21 y 2.91.
>
> **c.** Implementar el muestreo de rechazo usando 8000 valores simulados desde una distribución envolvente gamma inversa con parámetros $\alpha=2$, $\beta=1$ y `set.seed(6903)`. ¿Cuántos valores son aceptados como pertenecientes a la distribución posterior? Aplicar el método de Monte Carlo para estimar $h(\theta)=1-\exp\{-\theta\}$.
>
> Respuesta de la hoja: 3988 y 0.4326076

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= La del enunciado @ \fu{f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\,e^{-y/(2\theta)}}
A priori @ GI @ \theta @ \alpha @ \beta
= Media y moda de la gamma inversa (Gelman) @ E=\frac{\beta}{\alpha-1},\qquad Moda=\frac{\beta}{\alpha+1}
= Muestreo de rechazo @ \begin{gathered}f(\theta\mid\y)<m\,g(\theta),\qquad\theta^{(j)}\sim g\\R=\frac{f(\theta^{(j)}\mid\y)}{m\,g(\theta^{(j)})},\qquad u\sim\mathcal U(0,1)\\\text{se acepta si }u<R\end{gathered}
= Monte Carlo @ \begin{gathered}\bar h=\frac1m\sum_{j=1}^m h(\theta^{(j)})\\EE_h=\sqrt{\frac{1}{m(m-1)}\sum_{j=1}^m\big(h(\theta^{(j)})-\bar h\big)^2}\end{gathered}
```r
 # código del profesor (Ejemplo 25 (en su código figura como 23))
 # Pregunta 1

f <- function(x){
  (x^3)*exp(-5*x - (x^2)/8)
}

integrate(f, lower = 0, upper = Inf)$value

k <- 1/integrate(f, lower = 0, upper = Inf)$value
k

posterior <- function(x){
  114.5456*(x^3)*exp(-5*x - (x^2)/8)
}

curve(posterior, from = 0, to = 3)

 # Pregunta 2

m <- 1
curve(m*dgamma(x, shape = 2, scale = 0.5), from = 0, to = 3,
      add = TRUE, col = "blue")

m <- 2
curve(m*dgamma(x, shape = 2, scale = 0.5), from = 0, to = 3,
      add = TRUE, col = "red")

RNGkind(sample.kind = "Rejection")
set.seed(4572)
theta <- rgamma(5000, shape = 2, scale = 0.5)
aceptacion <- c()
for (i in 1:5000){
  R <- posterior(theta[i])/(m*dgamma(theta[i], shape = 2, scale = 0.5))
  u <- runif(1, min = 0, max = 1)
  ifelse (u < R, aceptacion[i] <- 1, aceptacion[i] <- 0)
}

muestra <- data.frame(theta, aceptacion)
head(muestra)
muestra.si <- subset(muestra[, 1], aceptacion == 1)
length(muestra.si)

hist(muestra.si, freq = FALSE)
curve(posterior, from = 0, to = 3, add = TRUE, col = "blue")
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from scipy.integrate import quad
# Ejemplo 25, pregunta 1: la constante
f = lambda t: t**3*np.exp(-5*t - t**2/8)
I = quad(f, 0, np.inf)[0]
print(round(I, 9), round(1/I, 4))
posterior = lambda t: 114.5456*f(t)

# Pregunta 2: la envolvente con m = 1 no cubre a la posterior; con m = 2, sí
g = stats.gamma(2, scale=0.5)
t = np.linspace(0, 3, 400)
plt.plot(t, posterior(t), 'k'); plt.plot(t, 1*g.pdf(t), 'b'); plt.plot(t, 2*g.pdf(t), 'r'); plt.show()
m = 2

# Muestreo de rechazo, todos los valores a la vez (el profesor usa un for)
rng = np.random.default_rng(4572)
theta = g.rvs(5000, random_state=rng)
R = posterior(theta)/(m*g.pdf(theta))
aceptacion = rng.uniform(size=5000) < R

muestra_si = theta[aceptacion]
print(theta[:6].round(7), aceptacion[:6]*1)
print(len(muestra_si))
plt.hist(muestra_si, bins=30, density=True); plt.plot(t, posterior(t), 'b'); plt.show()
#> 0.008730146 114.5456
#> [0.5287236 2.7425378 0.6902775 1.299498  2.0227682 1.3420838] [1 0 1 0 0 0]
#> 2503
```
:::

> **💡 Pistas**
>
> - Antes de aceptar nada, comprueba que $m\,g(\theta)$ cubra la posterior.
> - La constante m tiene que ser al menos el máximo de $f/g$.

**Solución**

**Variable:** $y$: medida de calidad, $y>0$; $\y=(1.31,\,2.16,\,1.83,\,3.21,\,2.91)$, $n=5$, $\sum y_i=11.42$. Parámetro $\theta>0$.

:::paso f Paso (c). Fundamental
? la del enunciado.
+ Como la dan
$$\fu{f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\,e^{-y/(2\theta)}}$$
+ **Ojo:** así escrita no integra 1. Con $y^2$ en el exponente sí integra 1 para $y>0$ (es la mitad de una normal), y la posterior sería $\mathcal{GI}(5.5,\,22.25)$. Se resuelve como está, porque así sale la respuesta de la hoja.
:::

:::paso v Paso (c). Verosimilitud
? 5 observaciones.
+ Sin las constantes
$$\begin{gathered}\ve{L(\theta\mid\y)\propto\theta^{-5/2}\,e^{-\sum y_i/(2\theta)}}\\\ve{=\theta^{-5/2}e^{-5.71/\theta}}\end{gathered}$$
:::

:::paso a Paso (c). A priori
? sacar α y β de la media y la moda.
+ Las dos condiciones
$$\begin{gathered}\frac{\beta}{\alpha-1}=4\\\frac{\beta}{\alpha+1}=2\end{gathered}$$
+ Despejamos β en las dos e igualamos
$$\begin{gathered}4(\alpha-1)=2(\alpha+1)\\2\alpha=6\;\Rightarrow\;\alpha=3\\\beta=4(3-1)=8\end{gathered}$$
+ Queda $\theta\sim\mathcal{GI}(3,\,8)$; sin su constante
$$\ap{f(\theta)\propto\theta^{-4}e^{-8/\theta}}$$
:::

:::paso p Paso (c). Posterior
? reconocer el núcleo.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)\propto\ve{\theta^{-5/2}e^{-5.71/\theta}}\;\ap{\theta^{-4}e^{-8/\theta}}}$$
+ Sumamos exponentes: $\tfrac52+4=6.5=5.5+1$ y $5.71+8=13.71$
$$\po{f(\theta\mid\y)\propto\theta^{-(5.5+1)}e^{-13.71/\theta}}$$
+ Gamma inversa
$$\boxed{\po{\theta\mid\y\sim\mathcal{GI}(5.5,\;13.71)}}$$
:::

:::paso n Paso (c). Elegir m
? que la envolvente cubra la posterior.
+ La condición es $f<mg$ en todo θ, o sea
$$m\ge\max_\theta\frac{f(\theta\mid\y)}{g(\theta)}$$
```r
library(extraDistr)
theta <- seq(0.05, 60, 0.001)
max(dinvgamma(theta, 5.5, 13.71)/dinvgamma(theta, 2, 1))
#> [1] 11.33828
```
```python
import numpy as np
from scipy import stats
post = stats.invgamma(5.5, scale=13.71)
envolvente = stats.invgamma(2, scale=1)
theta = np.arange(0.05, 60, 0.001)
print((post.pdf(theta)/envolvente.pdf(theta)).max().round(5))
#> 11.33828
```
+ Tomamos el entero siguiente
$$m=12$$
:::

:::paso r Paso (c). Muestreo de rechazo
? aceptar, contar y promediar.
```r
library(extraDistr)
RNGkind(sample.kind = "Rejection")
set.seed(6903)   # cambia: la semilla
theta <- rinvgamma(8000, alpha = 2, beta = 1)   # cambia: la envolvente
m <- 12   # cambia: la m que cubre
aceptacion <- c()
for (i in 1:8000){   # cambia: el número de valores
  R <- dinvgamma(theta[i], 5.5, 13.71)/(m*dinvgamma(theta[i], 2, 1))   # cambia: la posterior y la envolvente
  u <- runif(1, min = 0, max = 1)
  ifelse (u < R, aceptacion[i] <- 1, aceptacion[i] <- 0)
}
muestra.si <- theta[aceptacion == 1]
length(muestra.si)
mean(1 - exp(-muestra.si))   # cambia: h(theta)
sqrt(var(1 - exp(-muestra.si))/length(muestra.si))   # cambia: h(theta) y m
#> [1] 666
#> [1] 0.912377
#> [1] 0.003016477
```
```python
rng = np.random.default_rng(6903)
theta = 1/rng.gamma(2, 1, 8000)      # de la envolvente
m = 12                               # la m que cubre
R = post.pdf(theta)/(m*envolvente.pdf(theta))
muestra = theta[rng.uniform(size=8000) < R]   # se aceptan todos a la vez, sin for
print(len(muestra))
h = 1 - np.exp(-muestra)
print(h.mean().round(6))
print((h.std(ddof=1)/np.sqrt(len(h))).round(9))
#> 665
#> 0.910037
#> 0.003047748
```
+ Queda, con una envolvente que sí cubre
$$\boxed{\begin{gathered}666\ \text{aceptados}\\\bar h=0.9124,\qquad EE_h=0.0030\end{gathered}}$$
+ La fracción aceptada, $666/8000=0.083$, es $1/m=1/12$. El valor exacto de $E[h(\theta)\mid\y]$, con `integrate`, es 0.9093.
:::

:::paso n Paso (c). De dónde sale la respuesta de la hoja
? por qué dice 3988 y 0.4326076.
+ **Ojo:** esos números no son de esta posterior. Salen exactos si en el código queda la posterior del **Ejemplo 23** (tiempos de respuesta), con $m=2$
$$\po{f(\theta\mid\y)=7527.968\,\frac{\theta^5e^{-9.29\,\theta}}{1+\theta^2}}$$
```r
library(extraDistr)
posterior <- function(theta){   # la del Ejemplo 23, no la de esta pregunta
  7527.968*(theta^5)*exp(-9.29*theta)/(1 + theta^2)
}
m <- 2
RNGkind(sample.kind = "Rejection")
set.seed(6903)
theta <- rinvgamma(8000, alpha = 2, beta = 1)
aceptacion <- c()
for (i in 1:8000){
  R <- posterior(theta[i])/(m*dinvgamma(theta[i], alpha = 2, beta = 1))
  u <- runif(1, min = 0, max = 1)
  ifelse (u < R, aceptacion[i] <- 1, aceptacion[i] <- 0)
}
muestra.si <- theta[aceptacion == 1]
length(muestra.si)
mean(1 - exp(-muestra.si))
#> [1] 3988
#> [1] 0.4326076
```
```python
posterior = lambda t: 7527.968*t**5*np.exp(-9.29*t)/(1 + t**2)   # la del Ejemplo 23, no la de esta pregunta
m = 2
R = posterior(theta)/(m*envolvente.pdf(theta))
muestra = theta[rng.uniform(size=8000) < R]
print(len(muestra))
print((1 - np.exp(-muestra)).mean().round(7))
#> 4020
#> 0.4297249
```
+ Con la posterior de esta pregunta, $\mathcal{GI}(5.5,\,13.71)$, y $m=2$ saldrían 1403 aceptados y 0.857, pero la envolvente no cubre (hace falta $m\ge11.34$). La respuesta que corresponde al enunciado es la del paso anterior.
:::


### 27. Pregunta 10a: posterior con dominio truncado

> **Enunciado**
>
> Suponga que $f(y\mid\theta)=\exp\{-(y-\theta)\}$ para $y\ge\theta$ y que la distribución a priori es $f(\theta)=\frac{2}{\pi(1+\theta^2)}$, $\theta\ge0$. Se considera $y=4$.
>
> **a.** Obtener la distribución posterior.
>
> Respuesta: $f(\theta\mid y=4)=7.912262\,\frac{e^{\theta-4}}{1+\theta^2}$, $0\le\theta\le4$

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
= La del enunciado @ \fu{f(y\mid\theta)=e^{-(y-\theta)},\qquad y\ge\theta}
= La del enunciado @ \ap{f(\theta)=\frac{2}{\pi(1+\theta^2)},\qquad\theta\ge0}
```r
 # código del profesor (Ejemplo 23, pregunta 1)
 # Pregunta 1

y <- c(1.61, 3.72, 2.00, 1.53, 0.43)
n <- length(y)
suma.y <- sum(y)

f <- function(theta){
  (theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

k <- 1/integrate(f, lower = 0, upper = Inf)$value
k

posterior <- function(theta) {
  k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

curve(posterior, from = 0, to = 2, xname = 'theta', ylab = 'Distribucion posterior')

 #
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
# Ejemplo 23, pregunta 1: la constante, con una integral
y = np.array([1.61, 3.72, 2.00, 1.53, 0.43])
n = len(y); suma_y = y.sum()
f = lambda t: t**n*np.exp(-t*suma_y)/(1 + t**2)
k = 1/quad(f, 0, np.inf)[0]
print(round(k, 4))
posterior = lambda t: k*f(t)
t = np.linspace(0, 2, 400)
plt.plot(t, posterior(t)); plt.ylabel('Distribución posterior'); plt.show()
#> 7527.9682
```
:::

> **💡 Pistas**
>
> - $y\ge\theta$ se convierte en $\theta\le4$.
> - La priori pone $\theta\ge0$.

**Solución**

**Variable:** $y$: la variable observada (el enunciado no dice qué mide), $y\ge\theta$; una sola observación, $y=4$. Parámetro $0\le\theta\le4$.

:::paso f Paso (a). Fundamental
? la del enunciado.
+ El dominio depende de θ
$$\begin{gathered}\fu{f(y\mid\theta)=e^{-(y-\theta)}}\\\fu{y\ge\theta}\end{gathered}$$
:::

:::paso v Paso (a). Verosimilitud
? con y = 4.
+ $e^{-(4-\theta)}=e^{-4}e^{\theta}$: $e^{-4}$ es constante, y $y\ge\theta$ obliga a $\theta\le4$
$$\begin{gathered}\ve{L(\theta\mid y=4)\propto e^{\theta}}\\\ve{\theta\le4}\end{gathered}$$
:::

:::paso a Paso (a). A priori
? la del enunciado.
+ Sin constantes
$$\begin{gathered}\ap{f(\theta)\propto\frac{1}{1+\theta^2}}\\\ap{\theta\ge0}\end{gathered}$$
:::

:::paso p Paso (a). Posterior
? juntando los dos dominios.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid y=4)=k\;\ve{e^{\theta-4}}\;\ap{\frac{1}{1+\theta^2}}}$$
+ Se deja $e^{-4}$ dentro, como en la hoja. La verosimilitud pide $\theta\le4$ y la priori $\theta\ge0$
$$\begin{gathered}\po{f(\theta\mid y=4)=k\,\frac{e^{\theta-4}}{1+\theta^2}}\\\po{0\le\theta\le4}\end{gathered}$$
:::

:::paso p Paso (a). La constante en R
? integrando de 0 a 4.
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  exp(theta - 4)/(1 + theta^2)
}
k <- 1/integrate(f, lower = 0, upper = 4)$value   # cambia: los límites de θ
k
posterior <- function(theta) k*f(theta)
#> [1] 7.912262
```
```python
import numpy as np
from scipy.integrate import quad
f = lambda t: np.exp(t - 4)/(1 + t**2)   # el núcleo de la posterior
k = 1/quad(f, 0, 4)[0]
print(round(k, 7))
posterior = lambda t: k*f(t)
#> 7.9122621
```
+ Queda
$$\boxed{\begin{gathered}\po{f(\theta\mid y=4)=7.912262\,\frac{e^{\theta-4}}{1+\theta^2}}\\0\le\theta\le4\end{gathered}}$$
:::


### 28. Pregunta 10b: máxima densidad cuando la posterior crece

> **Enunciado**
>
> Suponga que $f(y\mid\theta)=\exp\{-(y-\theta)\}$ para $y\ge\theta$ y que la distribución a priori es $f(\theta)=\frac{2}{\pi(1+\theta^2)}$, $\theta\ge0$. Se considera $y=4$.
>
> **b.** Obtener un intervalo de máxima densidad posterior del 94 % para $\theta$.
>
> Respuesta: (0.3596917, 4)

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
= La del enunciado @ \fu{f(y\mid\theta)=e^{-(y-\theta)},\qquad y\ge\theta}
= La del enunciado @ \ap{f(\theta)=\frac{2}{\pi(1+\theta^2)},\qquad\theta\ge0}
= Intervalo de máxima densidad @ \begin{gathered}\text{contiene probabilidad }1-\alpha\\f(a\mid\y)=f(b\mid\y)\ \text{en los extremos}\end{gathered}
```r
 # código del profesor (Ejemplo 23, pregunta 4)
 # Pregunta 4

uniroot(cuantiles, interval = c(0, 0.5), q = 0.04)$root
uniroot(cuantiles, interval = c(1, 1.5), q = 0.96)$root

 #
```
```python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
# (Ejemplo 23, pregunta 1: la posterior)
y = np.array([1.61, 3.72, 2.00, 1.53, 0.43])
n = len(y); suma_y = y.sum()
f = lambda t: t**n*np.exp(-t*suma_y)/(1 + t**2)
k = 1/quad(f, 0, np.inf)[0]
posterior = lambda t: k*f(t)

cuantiles = lambda t, q: quad(posterior, 0, t)[0] - q

# Pregunta 4: intervalo central
print(round(brentq(cuantiles, 0, 0.5, args=(0.04,)), 5), round(brentq(cuantiles, 1, 1.5, args=(0.96,)), 5))
#> 0.24692 1.06462
```
:::

> **💡 Pistas**
>
> - Deriva la posterior: ¿crece o decrece?
> - Si siempre crece, los valores de mayor densidad están a la derecha.

**Solución**

**Variable:** $y$: la variable observada (el enunciado no dice qué mide), $y\ge\theta$; una sola observación, $y=4$. Parámetro $0\le\theta\le4$.

:::paso f Paso (b). Fundamental
? la del enunciado.
+ El dominio depende de θ
$$\begin{gathered}\fu{f(y\mid\theta)=e^{-(y-\theta)}}\\\fu{y\ge\theta}\end{gathered}$$
:::

:::paso v Paso (b). Verosimilitud
? con y = 4.
+ $e^{-(4-\theta)}=e^{-4}e^{\theta}$: $e^{-4}$ es constante, y $y\ge\theta$ obliga a $\theta\le4$
$$\begin{gathered}\ve{L(\theta\mid y=4)\propto e^{\theta}}\\\ve{\theta\le4}\end{gathered}$$
:::

:::paso a Paso (b). A priori
? la del enunciado.
+ Sin constantes
$$\begin{gathered}\ap{f(\theta)\propto\frac{1}{1+\theta^2}}\\\ap{\theta\ge0}\end{gathered}$$
:::

:::paso p Paso (b). Posterior
? juntando los dos dominios.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid y=4)=k\;\ve{e^{\theta-4}}\;\ap{\frac{1}{1+\theta^2}}}$$
+ Se deja $e^{-4}$ dentro, como en la hoja. La verosimilitud pide $\theta\le4$ y la priori $\theta\ge0$
$$\begin{gathered}\po{f(\theta\mid y=4)=k\,\frac{e^{\theta-4}}{1+\theta^2}}\\\po{0\le\theta\le4}\end{gathered}$$
:::

:::paso n Paso (b). La forma de la posterior
? para saber dónde está la densidad alta.
+ Derivamos el logaritmo
$$\begin{gathered}\frac{d}{d\theta}\Big[\theta-\log(1+\theta^2)\Big]\\=1-\frac{2\theta}{1+\theta^2}=\frac{(\theta-1)^2}{1+\theta^2}\ge0\end{gathered}$$
+ La posterior nunca baja: el intervalo de máxima densidad termina en el borde derecho, 4.
+ Falta el extremo izquierdo, que deja 6 % por debajo
$$\int_0^{c}\po{f(\theta\mid y)}\,d\theta=0.06$$
:::

:::paso n Paso (b). En R
? un solo uniroot.
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  exp(theta - 4)/(1 + theta^2)
}
k <- 1/integrate(f, lower = 0, upper = 4)$value   # cambia: los límites de θ
posterior <- function(theta) k*f(theta)
cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}
uniroot(cuantiles, interval = c(0, 4), q = 0.06, tol = 1e-10)$root   # cambia: el intervalo y q
#> [1] 0.3597033
```
```python
import numpy as np
from scipy.integrate import quad
f = lambda t: np.exp(t - 4)/(1 + t**2)   # el núcleo de la posterior
k = 1/quad(f, 0, 4)[0]
posterior = lambda t: k*f(t)
from scipy.optimize import brentq
cuantil = lambda q: brentq(lambda t: quad(posterior, 0, t)[0] - q, 0, 4)
print(round(cuantil(0.06), 7))
#> 0.3597033
```
+ Queda
$$\boxed{(0.3597,\;4)}$$
+ La hoja da 0.3596917: es la tolerancia por defecto de `uniroot`.
+ Aquí no sirve el intervalo central: dejaría fuera justo los valores más probables, cerca de 4.
:::


### 29. Pregunta 11a: posterior de los accidentes

> **Enunciado**
>
> El número de accidentes automovilísticos diarios ocurridos en una intersección del centro de la ciudad tiene distribución de Poisson con parámetro $\theta$, cuya distribución a priori es Rayleigh con parámetro $\sigma=2$. En una muestra de cinco días se observaron en total dos accidentes.
>
> **a.** Hallar la distribución posterior.
>
> Respuesta: $f(\theta\mid y)=114.5456\,\theta^3\exp\{-(5\theta+\theta^2/8)\}$

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ P @ y\mid\theta @ \theta
= Rayleigh(σ): es la Weibull(2, σ√2) @ \ap{f(\theta)=\frac{\theta}{\sigma^2}\,e^{-\theta^2/(2\sigma^2)},\qquad\theta>0}
```r
 # código del profesor (Ejemplo 25 (en su código figura como 23))
 # Pregunta 1

f <- function(x){
  (x^3)*exp(-5*x - (x^2)/8)
}

integrate(f, lower = 0, upper = Inf)$value

k <- 1/integrate(f, lower = 0, upper = Inf)$value
k

posterior <- function(x){
  114.5456*(x^3)*exp(-5*x - (x^2)/8)
}

curve(posterior, from = 0, to = 3)

 # Pregunta 2

m <- 1
curve(m*dgamma(x, shape = 2, scale = 0.5), from = 0, to = 3,
      add = TRUE, col = "blue")

m <- 2
curve(m*dgamma(x, shape = 2, scale = 0.5), from = 0, to = 3,
      add = TRUE, col = "red")

RNGkind(sample.kind = "Rejection")
set.seed(4572)
theta <- rgamma(5000, shape = 2, scale = 0.5)
aceptacion <- c()
for (i in 1:5000){
  R <- posterior(theta[i])/(m*dgamma(theta[i], shape = 2, scale = 0.5))
  u <- runif(1, min = 0, max = 1)
  ifelse (u < R, aceptacion[i] <- 1, aceptacion[i] <- 0)
}

muestra <- data.frame(theta, aceptacion)
head(muestra)
muestra.si <- subset(muestra[, 1], aceptacion == 1)
length(muestra.si)

hist(muestra.si, freq = FALSE)
curve(posterior, from = 0, to = 3, add = TRUE, col = "blue")
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from scipy.integrate import quad
# Ejemplo 25, pregunta 1: la constante
f = lambda t: t**3*np.exp(-5*t - t**2/8)
I = quad(f, 0, np.inf)[0]
print(round(I, 9), round(1/I, 4))
posterior = lambda t: 114.5456*f(t)

# Pregunta 2: la envolvente con m = 1 no cubre a la posterior; con m = 2, sí
g = stats.gamma(2, scale=0.5)
t = np.linspace(0, 3, 400)
plt.plot(t, posterior(t), 'k'); plt.plot(t, 1*g.pdf(t), 'b'); plt.plot(t, 2*g.pdf(t), 'r'); plt.show()
m = 2

# Muestreo de rechazo, todos los valores a la vez (el profesor usa un for)
rng = np.random.default_rng(4572)
theta = g.rvs(5000, random_state=rng)
R = posterior(theta)/(m*g.pdf(theta))
aceptacion = rng.uniform(size=5000) < R

muestra_si = theta[aceptacion]
print(theta[:6].round(7), aceptacion[:6]*1)
print(len(muestra_si))
plt.hist(muestra_si, bins=30, density=True); plt.plot(t, posterior(t), 'b'); plt.show()
#> 0.008730146 114.5456
#> [0.5287236 2.7425378 0.6902775 1.299498  2.0227682 1.3420838] [1 0 1 0 0 0]
#> 2503
```
:::

> **💡 Pistas**
>
> - Es el Ejemplo 25 de clase.

**Solución**

**Variable:** $y$: accidentes por día, $y\in\{0,1,2,\dots\}$; $\y=(y_1,\dots,y_5)$, $\sum y_i=2$. Parámetro $\theta>0$.

:::paso f Paso (a). Fundamental
? accidentes de un día.
+ Poisson
$$\fu{f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}}$$
:::

:::paso v Paso (a). Verosimilitud
? cinco días.
+ Sin los factoriales
$$\ve{L(\theta\mid\y)\propto\theta^{\sum y_i}e^{-5\theta}=\theta^2e^{-5\theta}}$$
:::

:::paso a Paso (a). A priori
? Rayleigh(2).
+ Con $\sigma^2=4$
$$\ap{f(\theta)=\frac{\theta}{4}\,e^{-\theta^2/8}}$$
+ $1/4$ no tiene θ: se tacha
$$\ap{f(\theta)\propto\theta\,e^{-\theta^2/8}}$$
:::

:::paso p Paso (a). Posterior
? producto y constante.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{\theta^2e^{-5\theta}}\;\ap{\theta\,e^{-\theta^2/8}}}$$
+ Queda
$$\begin{gathered}\po{f(\theta\mid\y)=k\,\theta^3\exp\left\{-5\theta-\frac{\theta^2}{8}\right\}}\\\po{\theta>0}\end{gathered}$$
:::

:::paso p Paso (a). La constante en R
? el valor de k.
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  (theta^3)*exp(-5*theta - (theta^2)/8)
}
k <- 1/integrate(f, lower = 0, upper = Inf)$value
k
posterior <- function(theta) k*f(theta)
#> [1] 114.5456
```
```python
import numpy as np
from scipy.integrate import quad
f = lambda t: t**3*np.exp(-5*t - t**2/8)   # el núcleo de la posterior
k = 1/quad(f, 0, np.inf)[0]
print(round(k, 7))
posterior = lambda t: k*f(t)
#> 114.5456234
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=114.5456\,\theta^3e^{-5\theta-\theta^2/8}}}$$
:::


### 30. Pregunta 11b: rechazo con envolvente de Laplace

> **Enunciado**
>
> El número de accidentes automovilísticos diarios ocurridos en una intersección del centro de la ciudad tiene distribución de Poisson con parámetro $\theta$, cuya distribución a priori es Rayleigh con parámetro $\sigma=2$. En una muestra de cinco días se observaron en total dos accidentes.
>
> **b.** Implementar el muestreo de rechazo usando 6000 valores simulados desde una distribución envolvente de Laplace con parámetros $\mu=0.5$, $\sigma=0.5$ y `set.seed(4572)`. ¿Cuántos valores son aceptados como pertenecientes a la distribución posterior? Sugerencia: usar las funciones `dlaplace( , mu = , sigma = )` y `rlaplace( , mu = , sigma = )` dentro de la librería `extraDistr`.
>
> Respuesta: 2990

:::dist
= Posterior con constante (diapositiva) @ \po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}
= Constante, parámetro continuo @ k=\frac{1}{\int_\Theta f(\y\mid\theta)\,f(\theta)\,d\theta}
Fundamental @ P @ y\mid\theta @ \theta
= Rayleigh(σ): es la Weibull(2, σ√2) @ \ap{f(\theta)=\frac{\theta}{\sigma^2}\,e^{-\theta^2/(2\sigma^2)},\qquad\theta>0}
Envolvente @ La @ \theta @ 0.5 @ 0.5
= Muestreo de rechazo @ \begin{gathered}f(\theta\mid\y)<m\,g(\theta),\qquad\theta^{(j)}\sim g\\R=\frac{f(\theta^{(j)}\mid\y)}{m\,g(\theta^{(j)})},\qquad u\sim\mathcal U(0,1)\\\text{se acepta si }u<R\end{gathered}
```r
 # código del profesor (Ejemplo 25 (en su código figura como 23))
 # Pregunta 1

f <- function(x){
  (x^3)*exp(-5*x - (x^2)/8)
}

integrate(f, lower = 0, upper = Inf)$value

k <- 1/integrate(f, lower = 0, upper = Inf)$value
k

posterior <- function(x){
  114.5456*(x^3)*exp(-5*x - (x^2)/8)
}

curve(posterior, from = 0, to = 3)

 # Pregunta 2

m <- 1
curve(m*dgamma(x, shape = 2, scale = 0.5), from = 0, to = 3,
      add = TRUE, col = "blue")

m <- 2
curve(m*dgamma(x, shape = 2, scale = 0.5), from = 0, to = 3,
      add = TRUE, col = "red")

RNGkind(sample.kind = "Rejection")
set.seed(4572)
theta <- rgamma(5000, shape = 2, scale = 0.5)
aceptacion <- c()
for (i in 1:5000){
  R <- posterior(theta[i])/(m*dgamma(theta[i], shape = 2, scale = 0.5))
  u <- runif(1, min = 0, max = 1)
  ifelse (u < R, aceptacion[i] <- 1, aceptacion[i] <- 0)
}

muestra <- data.frame(theta, aceptacion)
head(muestra)
muestra.si <- subset(muestra[, 1], aceptacion == 1)
length(muestra.si)

hist(muestra.si, freq = FALSE)
curve(posterior, from = 0, to = 3, add = TRUE, col = "blue")
```
```python
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from scipy.integrate import quad
# Ejemplo 25, pregunta 1: la constante
f = lambda t: t**3*np.exp(-5*t - t**2/8)
I = quad(f, 0, np.inf)[0]
print(round(I, 9), round(1/I, 4))
posterior = lambda t: 114.5456*f(t)

# Pregunta 2: la envolvente con m = 1 no cubre a la posterior; con m = 2, sí
g = stats.gamma(2, scale=0.5)
t = np.linspace(0, 3, 400)
plt.plot(t, posterior(t), 'k'); plt.plot(t, 1*g.pdf(t), 'b'); plt.plot(t, 2*g.pdf(t), 'r'); plt.show()
m = 2

# Muestreo de rechazo, todos los valores a la vez (el profesor usa un for)
rng = np.random.default_rng(4572)
theta = g.rvs(5000, random_state=rng)
R = posterior(theta)/(m*g.pdf(theta))
aceptacion = rng.uniform(size=5000) < R

muestra_si = theta[aceptacion]
print(theta[:6].round(7), aceptacion[:6]*1)
print(len(muestra_si))
plt.hist(muestra_si, bins=30, density=True); plt.plot(t, posterior(t), 'b'); plt.show()
#> 0.008730146 114.5456
#> [0.5287236 2.7425378 0.6902775 1.299498  2.0227682 1.3420838] [1 0 1 0 0 0]
#> 2503
```
:::

> **💡 Pistas**
>
> - El enunciado no da m: búscalo con el máximo de $f/g$.
> - La Laplace genera valores negativos; ahí la posterior no existe y se rechazan.

**Solución**

**Variable:** $y$: accidentes por día, $y\in\{0,1,2,\dots\}$; $\y=(y_1,\dots,y_5)$, $\sum y_i=2$. Parámetro $\theta>0$.

:::paso f Paso (b). Fundamental
? accidentes de un día.
+ Poisson
$$\fu{f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}}$$
:::

:::paso v Paso (b). Verosimilitud
? cinco días.
+ Sin los factoriales
$$\ve{L(\theta\mid\y)\propto\theta^{\sum y_i}e^{-5\theta}=\theta^2e^{-5\theta}}$$
:::

:::paso a Paso (b). A priori
? Rayleigh(2).
+ Con $\sigma^2=4$
$$\ap{f(\theta)=\frac{\theta}{4}\,e^{-\theta^2/8}}$$
+ $1/4$ no tiene θ: se tacha
$$\ap{f(\theta)\propto\theta\,e^{-\theta^2/8}}$$
:::

:::paso p Paso (b). Posterior
? producto y constante.
+ Multiplicamos la verosimilitud por la priori
$$\po{f(\theta\mid\y)=k\;\ve{\theta^2e^{-5\theta}}\;\ap{\theta\,e^{-\theta^2/8}}}$$
+ Queda
$$\begin{gathered}\po{f(\theta\mid\y)=k\,\theta^3\exp\left\{-5\theta-\frac{\theta^2}{8}\right\}}\\\po{\theta>0}\end{gathered}$$
:::

:::paso n Paso (b). Elegir m
? que la envolvente cubra la posterior.
+ Se necesita
$$m\ge\max_\theta\frac{f(\theta\mid\y)}{g(\theta)}$$
```r
library(extraDistr)
theta <- seq(0.001, 15, 0.001)
max(114.5456*theta^3*exp(-5*theta - theta^2/8)/dlaplace(theta, mu = 0.5, sigma = 0.5))
#> [1] 1.868534
```
```python
import numpy as np
from scipy import stats
posterior = lambda t: 114.5456*t**3*np.exp(-5*t - t**2/8)*(t > 0)   # vale 0 si t es negativo
envolvente = stats.laplace(0.5, 0.5)
theta = np.arange(0.001, 15, 0.001)
print((posterior(theta)/envolvente.pdf(theta)).max().round(6))
#> 1.868534
```
+ El máximo es 1.87: con $m=1$ no cubriría. Tomamos el entero siguiente, como en su Ejemplo 25
$$m=2$$
:::

:::paso r Paso (b). Muestreo de rechazo
? contar los aceptados.
```r
library(extraDistr)
posterior <- function(x){
  114.5456*(x^3)*exp(-5*x - (x^2)/8)
}
m <- 2
RNGkind(sample.kind = "Rejection")
set.seed(4572)
theta <- rlaplace(6000, mu = 0.5, sigma = 0.5)   # cambia: la envolvente
aceptacion <- c()
for (i in 1:6000){   # cambia: 6000 valores
  R <- posterior(theta[i])/(m*dlaplace(theta[i], mu = 0.5, sigma = 0.5))   # cambia: la envolvente
  u <- runif(1, min = 0, max = 1)
  ifelse (u < R, aceptacion[i] <- 1, aceptacion[i] <- 0)
}
muestra.si <- theta[aceptacion == 1]
length(muestra.si)
#> [1] 2990
```
```python
m = 2
rng = np.random.default_rng(4572)
theta = rng.laplace(0.5, 0.5, 6000)   # de la envolvente
R = posterior(theta)/(m*envolvente.pdf(theta))
muestra = theta[rng.uniform(size=6000) < R]
print(len(muestra))
#> 2998
```
+ Con $\theta<0$ el valor de R es negativo, así que ningún u lo acepta.
+ Queda
$$\boxed{2990\ \text{aceptados de }6000}$$
+ La proporción aceptada, 0.498, es cercana a $1/m=0.5$, como debe ser.
:::


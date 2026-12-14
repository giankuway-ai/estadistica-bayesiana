# Métodos computacionales: práctica resuelta

## Práctica Dirigida 6 resuelta

### 1. Pregunta 1a: posterior del número de teleféricos

> **Enunciado**
>
> Existen $N$ teleféricos en San Francisco numerados de 1 a $N$. Se observó al azar el teleférico número 203. La priori para $N$ es geométrica con media 100 y $y\mid N\sim\mathcal{UD}(N)$.
>
> **a.** Hallar la distribución posterior para $N$.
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
+ Queda
$$\boxed{\begin{gathered}\po{f(N\mid y=203)=21.46829\,\frac{(0.99)^N}{N}}\\N=203,204,\dots\end{gathered}}$$
+ El código del profesor sumaba de 5 a 50; aquí hay que llegar mucho más lejos, porque $0.99^N$ baja despacio.
:::


### 2. Pregunta 1b: media y varianza posterior de N

> **Enunciado**
>
> Existen $N$ teleféricos en San Francisco numerados de 1 a $N$. Se observó al azar el teleférico número 203. La priori para $N$ es geométrica con media 100 y $y\mid N\sim\mathcal{UD}(N)$.
>
> **b.** Calcular la media y la varianza posterior de $N$.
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
N <- 203:5000
f.post <- k*(0.99^N)/N
E <- sum(N*f.post)
E
E.2 <- sum(N^2*f.post)
E.2 - E^2
#> [1] 279.0885
#> [1] 6394.333
```
+ Queda
$$\boxed{\begin{gathered}E[N\mid y]=279.0885\\Var(N\mid y)=6394.33\end{gathered}}$$
:::


### 3. Pregunta 1c: mediana y moda posterior de N

> **Enunciado**
>
> Existen $N$ teleféricos en San Francisco numerados de 1 a $N$. Se observó al azar el teleférico número 203. La priori para $N$ es geométrica con media 100 y $y\mid N\sim\mathcal{UD}(N)$.
>
> **c.** Calcular la mediana y la moda posterior de $N$.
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
N <- 203:5000
f.post <- k*(0.99^N)/N
N[which(cumsum(f.post) >= 0.5)[1]]   # mediana
N[which.max(f.post)]   # moda
#> [1] 254
#> [1] 203
```
+ Queda
$$\boxed{\begin{gathered}\text{mediana}=254\\\text{moda}=203\end{gathered}}$$
+ La moda es 203 porque el núcleo decrece: el valor más probable es el más pequeño posible.
:::


### 4. Pregunta 2a: posterior del número de errores

> **Enunciado**
>
> Un programa tiene $N$ errores durante su ejecución. La priori para $N$ es binomial negativa con $\alpha=8$ y $\beta=2$, y $y\mid N\sim\mathcal{UD}(N)$. Se observaron $y=5$ errores.
>
> **a.** Hallar la distribución posterior.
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
+ La respuesta de la hoja, $(N+7)!/(N+1)!$, solo sale con $N+1$ en el denominador.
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
+ Queda
$$\boxed{\begin{gathered}\po{f(N\mid y=5)=\frac{1}{6558.958}\,\frac{(N+7)!}{(N+1)!\,3^N}}\\N=5,6,\dots\end{gathered}}$$
:::


### 5. Pregunta 2b: estimar N con pérdida valor absoluto

> **Enunciado**
>
> Un programa tiene $N$ errores durante su ejecución. La priori para $N$ es binomial negativa con $\alpha=8$ y $\beta=2$, y $y\mid N\sim\mathcal{UD}(N)$. Se observaron $y=5$ errores.
>
> **b.** Estimar $N$ con la función pérdida valor absoluto.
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
+ La respuesta de la hoja, $(N+7)!/(N+1)!$, solo sale con $N+1$ en el denominador.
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
N <- 5:100
f.post <- k*factorial(N + 7)/(factorial(N + 1)*3^N)
head(cumsum(f.post), 3)
N[which(cumsum(f.post) >= 0.5)[1]]
#> [1] 0.4174105 0.6758074 0.8265390
#> [1] 6
```
+ Queda
$$\boxed{\hat N=6}$$
:::


### 6. Pregunta 2c: estimar N con pérdida 0-1

> **Enunciado**
>
> Un programa tiene $N$ errores durante su ejecución. La priori para $N$ es binomial negativa con $\alpha=8$ y $\beta=2$, y $y\mid N\sim\mathcal{UD}(N)$. Se observaron $y=5$ errores.
>
> **c.** Estimar $N$ con la función pérdida 0-1.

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
+ La respuesta de la hoja, $(N+7)!/(N+1)!$, solo sale con $N+1$ en el denominador.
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
N <- 5:100
f.post <- k*factorial(N + 7)/(factorial(N + 1)*3^N)
N[which.max(f.post)]
#> [1] 5
```
+ Queda
$$\boxed{\hat N=5}$$
:::


### 7. Pregunta 3a: posterior del total de transacciones fallidas

> **Enunciado**
>
> El número $N$ de transacciones fallidas en un día tiene a priori una distribución Poisson con $\lambda=3$. El monitoreo registra $y\mid N\sim$ binomial$(N,0.4)$, y registró $y=2$.
>
> **a.** Hallar la distribución posterior.
>
> Respuesta: $f(N\mid y=2)=0.05101817\,(1.8)^N/(N-2)!$, $N=2,3,\dots$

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
+ $N!$ se cancela
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(1.8)^N}{(N-2)!}}\\\po{N=2,3,\dots}\end{gathered}$$
+ Con $M=N-2$ se ve una Poisson
$$\begin{gathered}\po{f(M\mid y)\propto\frac{(1.8)^M}{M!}}\\M=N-2=0,1,\dots\end{gathered}$$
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
+ Queda
$$\boxed{\begin{gathered}\po{f(N\mid y=2)=0.05101817\,\frac{(1.8)^N}{(N-2)!}}\\N=2,3,\dots\end{gathered}}$$
+ La hoja escribe «$y=203$» en la respuesta: es un error de tipeo, va $y=2$.
:::


### 8. Pregunta 3b: media y varianza de las transacciones fallidas

> **Enunciado**
>
> El número $N$ de transacciones fallidas en un día tiene a priori una distribución Poisson con $\lambda=3$. El monitoreo registra $y\mid N\sim$ binomial$(N,0.4)$, y registró $y=2$.
>
> **b.** Calcular la media y la varianza posterior.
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
+ $N!$ se cancela
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(1.8)^N}{(N-2)!}}\\\po{N=2,3,\dots}\end{gathered}$$
+ Con $M=N-2$ se ve una Poisson
$$\begin{gathered}\po{f(M\mid y)\propto\frac{(1.8)^M}{M!}}\\M=N-2=0,1,\dots\end{gathered}$$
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
N <- 2:60
f.post <- k*(1.8^N)/factorial(N - 2)
E <- sum(N*f.post)
E
sum(N^2*f.post) - E^2
#> [1] 3.8
#> [1] 1.8
```
+ Queda
$$\boxed{\begin{gathered}E[N\mid y]=2+1.8=3.8\\Var(N\mid y)=1.8\end{gathered}}$$
+ Con la Poisson(1.8) desplazada sale sin sumar. El 1.800001 de la hoja es redondeo.
:::


### 9. Pregunta 3c: estimar las fallidas con pérdida absoluta y 0-1

> **Enunciado**
>
> El número $N$ de transacciones fallidas en un día tiene a priori una distribución Poisson con $\lambda=3$. El monitoreo registra $y\mid N\sim$ binomial$(N,0.4)$, y registró $y=2$.
>
> **c.** Estimar $N$ con las funciones pérdida valor absoluto y 0-1.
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
+ $N!$ se cancela
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(1.8)^N}{(N-2)!}}\\\po{N=2,3,\dots}\end{gathered}$$
+ Con $M=N-2$ se ve una Poisson
$$\begin{gathered}\po{f(M\mid y)\propto\frac{(1.8)^M}{M!}}\\M=N-2=0,1,\dots\end{gathered}$$
+ Es decir
$$\begin{gathered}\po{N-2\mid y\sim\mathcal P(1.8)}\\k=\frac{e^{-1.8}}{(1.8)^2}\end{gathered}$$
+ Esto no está en las diapositivas: se deduce. Es una Poisson desplazada 2 unidades.
:::

:::paso n Paso (c). Mediana y moda
? el valor central y el más probable.
+ **Mediana:** el primer N cuya probabilidad acumulada llega a 0.5
$$\Pr(N\le\tilde N\mid y)\ge0.5$$
+ **Moda:** el N con la mayor $f(N\mid y)$. Como N es discreto, no se deriva: se comparan los valores.
```r
suma <- 0
for (N in 2:60){   # cambia: N desde 2
  p <- (1.8^N)/factorial(N - 2)   # cambia: el núcleo
  suma <- suma + p
}
k <- 1/suma
N <- 2:60
f.post <- k*(1.8^N)/factorial(N - 2)
round(head(f.post, 4), 4)
N[which(cumsum(f.post) >= 0.5)[1]]   # mediana
N[which.max(f.post)]   # moda
#> [1] 0.1653 0.2975 0.2678 0.1607
#> [1] 4
#> [1] 3
```
+ Queda
$$\boxed{\text{mediana}=4,\qquad\text{moda}=3}$$
+ **Ojo:** la hoja dice 2 para la pérdida 0-1, pero $f(3)=0.2975$ es mayor que $f(2)=0.1653$. La moda es 3.
:::


### 10. Pregunta 4a: posterior del número de mutaciones

> **Enunciado**
>
> El número $N$ de mutaciones en un cultivo sigue a priori una Poisson con $\lambda=4$. El secuenciador detecta $Y\mid N\sim$ binomial$(N,0.75)$ y detectó 2.
>
> **a.** Hallar la distribución posterior para $N$. ¿Pertenece a una familia conocida?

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
+ $N!$ se cancela
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(1)^N}{(N-2)!}}\\\po{N=2,3,\dots}\end{gathered}$$
+ Con $M=N-2$ se ve una Poisson
$$\begin{gathered}\po{f(M\mid y)\propto\frac{(1)^M}{M!}}\\M=N-2=0,1,\dots\end{gathered}$$
+ Es decir
$$\begin{gathered}\po{N-2\mid y\sim\mathcal P(1)}\\k=\frac{e^{-1}}{(1)^2}\end{gathered}$$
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
+ Queda
$$\boxed{\begin{gathered}\po{f(N\mid y=2)=\frac{e^{-1}}{(N-2)!}}\\N=2,3,\dots\end{gathered}}$$
+ Sí es conocida: $N-2\mid y\sim\mathcal P(1)$, una Poisson desplazada.
:::


### 11. Pregunta 4b: estimar las mutaciones según la pérdida

> **Enunciado**
>
> El número $N$ de mutaciones en un cultivo sigue a priori una Poisson con $\lambda=4$. El secuenciador detecta $Y\mid N\sim$ binomial$(N,0.75)$ y detectó 2.
>
> **b.** Estimar $N$ con las funciones pérdida cuadrática, valor absoluto y 0-1.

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
+ $N!$ se cancela
$$\begin{gathered}\po{f(N\mid y)=k\,\frac{(1)^N}{(N-2)!}}\\\po{N=2,3,\dots}\end{gathered}$$
+ Con $M=N-2$ se ve una Poisson
$$\begin{gathered}\po{f(M\mid y)\propto\frac{(1)^M}{M!}}\\M=N-2=0,1,\dots\end{gathered}$$
+ Es decir
$$\begin{gathered}\po{N-2\mid y\sim\mathcal P(1)}\\k=\frac{e^{-1}}{(1)^2}\end{gathered}$$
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
N <- 2:60
f.post <- k*(1^N)/factorial(N - 2)
sum(N*f.post)
round(head(f.post, 3), 4)
N[which(cumsum(f.post) >= 0.5)[1]]
#> [1] 3
#> [1] 0.3679 0.3679 0.1839
#> [1] 3
```
+ Las dos primeras probabilidades son iguales: hay dos modas
$$f(2\mid y)=f(3\mid y)=e^{-1}=0.3679$$
+ Queda
$$\boxed{\begin{gathered}\text{cuadrática: }3,\qquad\text{absoluta: }3\\\text{0-1: }2\ \text{o}\ 3\end{gathered}}$$
:::


### 12. Pregunta 5a: posterior de la forma de una gamma

> **Enunciado**
>
> El tiempo de respuesta de un microservicio tiene distribución gamma con forma $\theta$ y «escala» conocida 0.5. La priori para $\theta$ es Weibull$(\alpha=2,\beta=3)$. Tiempos observados: 0.8, 1.4, 0.6, 1.0 y 0.9.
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
:::

> **💡 Pistas**
>
> - Junta todo lo que está elevado a θ.
> - $0.0189=\prod y_i\times0.5^5$.

**Solución**

**Variable:** $y$: tiempo de respuesta (s), $y>0$; $\y=(0.8,\,1.4,\,0.6,\,1.0,\,0.9)$. Parámetro $\theta>0$.

:::paso f Paso (a). Fundamental
? la densidad de cada tiempo.
+ Para que salga la respuesta de la hoja, el 0.5 entra como **tasa** (escala inversa)
$$\fu{f(y\mid\theta)=\frac{(0.5)^\theta}{\Gamma(\theta)}\,y^{\theta-1}e^{-0.5y}}$$
+ **Ojo:** el enunciado dice «escala 0.5», que sería tasa 2. Con eso la media posterior sería 2.35 y no coincide con la hoja. Conviene preguntar al profesor.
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
+ De Gelman, quitando constantes
$$\ap{f(\theta)\propto\theta\,e^{-(\theta/3)^2}=\theta\,e^{-\theta^2/9}}$$
:::

:::paso p Paso (a). Posterior
? el producto y la constante.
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
+ Queda
$$\boxed{\po{f(\theta\mid\y)=74.2627\,\frac{\theta\,(0.0189)^\theta}{\Gamma^5(\theta)}e^{-\theta^2/9}}}$$
:::


### 13. Pregunta 5b: estimadores de θ según la pérdida

> **Enunciado**
>
> El tiempo de respuesta de un microservicio tiene distribución gamma con forma $\theta$ y «escala» conocida 0.5. La priori para $\theta$ es Weibull$(\alpha=2,\beta=3)$. Tiempos observados: 0.8, 1.4, 0.6, 1.0 y 0.9.
>
> **b.** Estimar $\theta$ con las pérdidas cuadrática, valor absoluto y 0-1.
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
:::

> **💡 Pistas**
>
> - Media, mediana y moda, en ese orden.
> - Para uniroot, el intervalo debe encerrar la mediana.

**Solución**

**Variable:** $y$: tiempo de respuesta (s), $y>0$; $\y=(0.8,\,1.4,\,0.6,\,1.0,\,0.9)$. Parámetro $\theta>0$.

:::paso f Paso (b). Fundamental
? la densidad de cada tiempo.
+ Para que salga la respuesta de la hoja, el 0.5 entra como **tasa** (escala inversa)
$$\fu{f(y\mid\theta)=\frac{(0.5)^\theta}{\Gamma(\theta)}\,y^{\theta-1}e^{-0.5y}}$$
+ **Ojo:** el enunciado dice «escala 0.5», que sería tasa 2. Con eso la media posterior sería 2.35 y no coincide con la hoja. Conviene preguntar al profesor.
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
+ De Gelman, quitando constantes
$$\ap{f(\theta)\propto\theta\,e^{-(\theta/3)^2}=\theta\,e^{-\theta^2/9}}$$
:::

:::paso p Paso (b). Posterior
? el producto y la constante.
+ Queda el núcleo
$$\begin{gathered}\po{f(\theta\mid\y)=k\,\frac{\theta\,(0.0189)^\theta}{\Gamma^5(\theta)}\,e^{-\theta^2/9}}\\\po{\theta>0}\end{gathered}$$
+ No es ninguna distribución conocida: la priori no es conjugada y k se calcula numéricamente.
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
  theta*(0.0189^theta)/(gamma(theta)^5)*exp(-theta^2/9)
}
k <- 1/integrate(f, lower = 0, upper = Inf)$value
posterior <- function(theta) k*f(theta)
E <- integrate(function(theta) theta*posterior(theta), lower = 0, upper = Inf)$value
print(E, digits = 7)
cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}
mediana <- uniroot(cuantiles, interval = c(0.1, 6), q = 0.5, tol = 1e-10)$root
mediana
optimize(posterior, interval = c(0, 4), maximum = TRUE, tol = 1e-10)$maximum
#> [1] 1.046119
#> [1] 1.02066
#> [1] 0.9685003
```
+ Queda
$$\boxed{\begin{gathered}\text{cuadrática: }1.046119\\\text{absoluta: }1.02066\\\text{0-1: }0.9685003\end{gathered}}$$
:::


### 14. Pregunta 5c: intervalo central del 95 % para θ

> **Enunciado**
>
> El tiempo de respuesta de un microservicio tiene distribución gamma con forma $\theta$ y «escala» conocida 0.5. La priori para $\theta$ es Weibull$(\alpha=2,\beta=3)$. Tiempos observados: 0.8, 1.4, 0.6, 1.0 y 0.9.
>
> **c.** Obtener un intervalo de credibilidad central posterior del 95 %.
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
:::

> **💡 Pistas**
>
> - Central: 0.025 en cada cola.
> - Comprueba que el límite inferior quede por debajo de la mediana por una distancia razonable.

**Solución**

**Variable:** $y$: tiempo de respuesta (s), $y>0$; $\y=(0.8,\,1.4,\,0.6,\,1.0,\,0.9)$. Parámetro $\theta>0$.

:::paso f Paso (c). Fundamental
? la densidad de cada tiempo.
+ Para que salga la respuesta de la hoja, el 0.5 entra como **tasa** (escala inversa)
$$\fu{f(y\mid\theta)=\frac{(0.5)^\theta}{\Gamma(\theta)}\,y^{\theta-1}e^{-0.5y}}$$
+ **Ojo:** el enunciado dice «escala 0.5», que sería tasa 2. Con eso la media posterior sería 2.35 y no coincide con la hoja. Conviene preguntar al profesor.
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
+ De Gelman, quitando constantes
$$\ap{f(\theta)\propto\theta\,e^{-(\theta/3)^2}=\theta\,e^{-\theta^2/9}}$$
:::

:::paso p Paso (c). Posterior
? el producto y la constante.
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
uniroot(cuantiles, interval = c(0.01, 1), q = 0.025, tol = 1e-10)$root
uniroot(cuantiles, interval = c(1, 6), q = 0.975, tol = 1e-10)$root
#> [1] 0.4942351
#> [1] 1.742645
```
+ Queda
$$\boxed{(0.494235,\;1.742645)}$$
+ La hoja da 0.942254 como límite inferior: parece que se cruzaron los dígitos de 0.494254. Con 0.94 quedaría por debajo mucho más del 2.5 %.
:::


### 15. Pregunta 5d: tercer cuartil de la posterior

> **Enunciado**
>
> El tiempo de respuesta de un microservicio tiene distribución gamma con forma $\theta$ y «escala» conocida 0.5. La priori para $\theta$ es Weibull$(\alpha=2,\beta=3)$. Tiempos observados: 0.8, 1.4, 0.6, 1.0 y 0.9.
>
> **d.** Hallar el tercer cuartil de la posterior.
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
:::

> **💡 Pistas**
>
> - Tercer cuartil: deja 0.75 por debajo.

**Solución**

**Variable:** $y$: tiempo de respuesta (s), $y>0$; $\y=(0.8,\,1.4,\,0.6,\,1.0,\,0.9)$. Parámetro $\theta>0$.

:::paso f Paso (d). Fundamental
? la densidad de cada tiempo.
+ Para que salga la respuesta de la hoja, el 0.5 entra como **tasa** (escala inversa)
$$\fu{f(y\mid\theta)=\frac{(0.5)^\theta}{\Gamma(\theta)}\,y^{\theta-1}e^{-0.5y}}$$
+ **Ojo:** el enunciado dice «escala 0.5», que sería tasa 2. Con eso la media posterior sería 2.35 y no coincide con la hoja. Conviene preguntar al profesor.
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
+ De Gelman, quitando constantes
$$\ap{f(\theta)\propto\theta\,e^{-(\theta/3)^2}=\theta\,e^{-\theta^2/9}}$$
:::

:::paso p Paso (d). Posterior
? el producto y la constante.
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
uniroot(cuantiles, interval = c(0.5, 4), q = 0.75, tol = 1e-10)$root
#> [1] 1.248133
```
+ Queda
$$\boxed{q_3=1.248133}$$
+ La hoja dice 1.248132: es redondeo.
:::


### 16. Pregunta 6a: posterior con priori Cauchy

> **Enunciado**
>
> La resistencia de un concreto (MPa) es normal con media desconocida $\theta$ y varianza 4. Diez probetas: 7.1, 6.2, 4.3, 3.5, 8.4, 2.0, 7.4, 6.6, 2.7 y 6.9. La priori es $\theta\sim$ Cauchy(0, 1).
>
> **a.** Hallar la distribución posterior.
>
> Respuesta: $f(\theta\mid y)=19.03967\,\frac{\exp\{-1.25(\theta-5.51)^2\}}{1+\theta^2}$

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
:::

> **💡 Pistas**
>
> - $\sum(y_i-\theta)^2=\sum(y_i-\bar y)^2+n(\theta-\bar y)^2$.
> - El dominio es toda la recta.

**Solución**

**Variable:** $y$: resistencia (MPa), $y\in\mathbb R$; $n=10$, $\bar y=5.51$. Parámetro $\theta\in\mathbb R$.

:::paso f Paso (a). Fundamental
? cada medición.
+ Normal con varianza 4
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{8\pi}}\,e^{-(y-\theta)^2/8}}$$
:::

:::paso v Paso (a). Verosimilitud
? las 10 probetas.
+ Multiplicamos y quitamos la constante
$$\ve{L(\theta\mid\y)\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{8}\right\}}$$
+ Sumamos y restamos $\bar y$; el término cruzado vale cero
$$\sum(y_i-\theta)^2=\sum(y_i-\bar y)^2+10\,(\theta-\bar y)^2$$
+ La primera suma no tiene θ; $10/8=1.25$
$$\ve{L(\theta\mid\y)\propto e^{-1.25(\theta-5.51)^2}}$$
:::

:::paso a Paso (a). A priori
? Cauchy.
+ Sin la constante $1/\pi$
$$\ap{f(\theta)\propto\frac{1}{1+\theta^2}}$$
:::

:::paso p Paso (a). Posterior
? producto y constante.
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
k <- 1/integrate(f, lower = -Inf, upper = Inf)$value
k
posterior <- function(theta) k*f(theta)
1/integrate(function(theta) exp(-(5*theta^2 - 55.1*theta)/4)/(1 + theta^2), -Inf, Inf)$value
#> [1] 19.03967
#> [1] 6.282456e-16
```
+ Queda
$$\boxed{\po{f(\theta\mid\y)=19.03967\,\frac{e^{-1.25(\theta-5.51)^2}}{1+\theta^2}}}$$
+ La forma con $6.282456\times10^{-16}$ es la misma posterior: al desarrollar el cuadrado, la constante $e^{-1.25(5.51)^2}$ pasa a k.
:::


### 17. Pregunta 6b: estimadores de la resistencia media

> **Enunciado**
>
> La resistencia de un concreto (MPa) es normal con media desconocida $\theta$ y varianza 4. Diez probetas: 7.1, 6.2, 4.3, 3.5, 8.4, 2.0, 7.4, 6.6, 2.7 y 6.9. La priori es $\theta\sim$ Cauchy(0, 1).
>
> **b.** Estimar $\theta$ con las pérdidas cuadrática, valor absoluto y 0-1.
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
:::

> **💡 Pistas**
>
> - Media, mediana y moda.

**Solución**

**Variable:** $y$: resistencia (MPa), $y\in\mathbb R$; $n=10$, $\bar y=5.51$. Parámetro $\theta\in\mathbb R$.

:::paso f Paso (b). Fundamental
? cada medición.
+ Normal con varianza 4
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{8\pi}}\,e^{-(y-\theta)^2/8}}$$
:::

:::paso v Paso (b). Verosimilitud
? las 10 probetas.
+ Multiplicamos y quitamos la constante
$$\ve{L(\theta\mid\y)\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{8}\right\}}$$
+ Sumamos y restamos $\bar y$; el término cruzado vale cero
$$\sum(y_i-\theta)^2=\sum(y_i-\bar y)^2+10\,(\theta-\bar y)^2$$
+ La primera suma no tiene θ; $10/8=1.25$
$$\ve{L(\theta\mid\y)\propto e^{-1.25(\theta-5.51)^2}}$$
:::

:::paso a Paso (b). A priori
? Cauchy.
+ Sin la constante $1/\pi$
$$\ap{f(\theta)\propto\frac{1}{1+\theta^2}}$$
:::

:::paso p Paso (b). Posterior
? producto y constante.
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
k <- 1/integrate(f, lower = -Inf, upper = Inf)$value
posterior <- function(theta) k*f(theta)
E <- integrate(function(theta) theta*posterior(theta), lower = -Inf, upper = Inf)$value
print(E, digits = 7)
cuantiles <- function(theta, q){
  integrate(posterior, lower = -Inf, upper = theta)$value - q
}
mediana <- uniroot(cuantiles, interval = c(0, 12), q = 0.5, tol = 1e-10)$root
mediana
optimize(posterior, interval = c(0, 10), maximum = TRUE, tol = 1e-10)$maximum
#> [1] 5.364095
#> [1] 5.36471
#> [1] 5.365915
```
+ Queda
$$\boxed{\begin{gathered}\text{cuadrática: }5.364095\\\text{absoluta: }5.36471\\\text{0-1: }5.365915\end{gathered}}$$
+ La hoja trae 5.364097 y 5.365933: difieren en el quinto decimal por la tolerancia numérica.
+ Los datos mandan: la priori está centrada en 0, pero sus colas pesadas dejan que la posterior se quede cerca de $\bar y=5.51$.
:::


### 18. Pregunta 6c: intervalo central del 92 %

> **Enunciado**
>
> La resistencia de un concreto (MPa) es normal con media desconocida $\theta$ y varianza 4. Diez probetas: 7.1, 6.2, 4.3, 3.5, 8.4, 2.0, 7.4, 6.6, 2.7 y 6.9. La priori es $\theta\sim$ Cauchy(0, 1).
>
> **c.** Obtener un intervalo de credibilidad central posterior del 92 %.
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
:::

> **💡 Pistas**
>
> - 0.04 en cada cola.

**Solución**

**Variable:** $y$: resistencia (MPa), $y\in\mathbb R$; $n=10$, $\bar y=5.51$. Parámetro $\theta\in\mathbb R$.

:::paso f Paso (c). Fundamental
? cada medición.
+ Normal con varianza 4
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{8\pi}}\,e^{-(y-\theta)^2/8}}$$
:::

:::paso v Paso (c). Verosimilitud
? las 10 probetas.
+ Multiplicamos y quitamos la constante
$$\ve{L(\theta\mid\y)\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{8}\right\}}$$
+ Sumamos y restamos $\bar y$; el término cruzado vale cero
$$\sum(y_i-\theta)^2=\sum(y_i-\bar y)^2+10\,(\theta-\bar y)^2$$
+ La primera suma no tiene θ; $10/8=1.25$
$$\ve{L(\theta\mid\y)\propto e^{-1.25(\theta-5.51)^2}}$$
:::

:::paso a Paso (c). A priori
? Cauchy.
+ Sin la constante $1/\pi$
$$\ap{f(\theta)\propto\frac{1}{1+\theta^2}}$$
:::

:::paso p Paso (c). Posterior
? producto y constante.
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
k <- 1/integrate(f, lower = -Inf, upper = Inf)$value
posterior <- function(theta) k*f(theta)
cuantiles <- function(theta, q){
  integrate(posterior, lower = -Inf, upper = theta)$value - q
}
uniroot(cuantiles, interval = c(0, 12), q = 0.04, tol = 1e-10)$root
uniroot(cuantiles, interval = c(0, 12), q = 0.96, tol = 1e-10)$root
#> [1] 4.240947
#> [1] 6.484705
```
+ Queda
$$\boxed{(4.240947,\;6.484705)}$$
:::


### 19. Pregunta 6d: intervalo de máxima densidad del 95 %

> **Enunciado**
>
> La resistencia de un concreto (MPa) es normal con media desconocida $\theta$ y varianza 4. Diez probetas: 7.1, 6.2, 4.3, 3.5, 8.4, 2.0, 7.4, 6.6, 2.7 y 6.9. La priori es $\theta\sim$ Cauchy(0, 1).
>
> **d.** Obtener un intervalo de máxima densidad posterior del 95 %.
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
:::

> **💡 Pistas**
>
> - El profesor usa `hpd` de TeachingDemos en el capítulo 4.
> - `hpd` necesita una función cuantil: hay que escribirla con `uniroot`.

**Solución**

**Variable:** $y$: resistencia (MPa), $y\in\mathbb R$; $n=10$, $\bar y=5.51$. Parámetro $\theta\in\mathbb R$.

:::paso f Paso (d). Fundamental
? cada medición.
+ Normal con varianza 4
$$\fu{f(y\mid\theta)=\frac{1}{\sqrt{8\pi}}\,e^{-(y-\theta)^2/8}}$$
:::

:::paso v Paso (d). Verosimilitud
? las 10 probetas.
+ Multiplicamos y quitamos la constante
$$\ve{L(\theta\mid\y)\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{8}\right\}}$$
+ Sumamos y restamos $\bar y$; el término cruzado vale cero
$$\sum(y_i-\theta)^2=\sum(y_i-\bar y)^2+10\,(\theta-\bar y)^2$$
+ La primera suma no tiene θ; $10/8=1.25$
$$\ve{L(\theta\mid\y)\propto e^{-1.25(\theta-5.51)^2}}$$
:::

:::paso a Paso (d). A priori
? Cauchy.
+ Sin la constante $1/\pi$
$$\ap{f(\theta)\propto\frac{1}{1+\theta^2}}$$
:::

:::paso p Paso (d). Posterior
? producto y constante.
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
k <- 1/integrate(f, lower = -Inf, upper = Inf)$value
posterior <- function(theta) k*f(theta)
cuantiles <- function(theta, q){
  integrate(posterior, lower = -Inf, upper = theta)$value - q
}
qposterior <- function(p){
  uniroot(cuantiles, interval = c(-5, 15), q = p, tol = 1e-10)$root
}
library(TeachingDemos)
hpd(qposterior, conf = 0.95)
#> [1] 4.107539 6.619665
```
+ Queda
$$\boxed{(4.107,\;6.620)}$$
+ Las diferencias en el cuarto decimal frente a la hoja son de la tolerancia numérica.
:::


### 20. Pregunta 7a: posterior de la forma en la calibración

> **Enunciado**
>
> Los tiempos (horas) para calibrar una prensa tienen distribución gamma con tasa $\beta=2$ y forma $\theta$. La priori para $\theta$ es Rayleigh con $\sigma=3$. Tiempos: 0.9667, 0.1213, 0.1075, 0.1354, 0.1257, 0.1153, 0.0958 y 0.1233.
>
> **a.** Obtener la distribución posterior, justificando el procedimiento. Para la constante integrar de 0 a 4.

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
:::

> **💡 Pistas**
>
> - Junta $2^8$ con el producto de los datos.
> - Rayleigh: $\theta e^{-\theta^2/(2\sigma^2)}$.

**Solución**

**Variable:** $y$: tiempo de calibración (h), $y>0$; $n=8$. Parámetro $\theta>0$.

:::paso f Paso (a). Fundamental
? cada tiempo.
+ Gamma con forma θ y tasa 2
$$\fu{f(y\mid\theta)=\frac{2^\theta}{\Gamma(\theta)}\,y^{\theta-1}e^{-2y}}$$
:::

:::paso v Paso (a). Verosimilitud
? las 8 observaciones.
+ Multiplicamos
$$\ve{L(\theta\mid\y)=\frac{2^{8\theta}}{\Gamma^8(\theta)}\Big(\prod y_i\Big)^{\theta-1}e^{-2\sum y_i}}$$
+ Se tacha lo que no tiene θ; $2^8\prod y_i=0.0000748$
$$\ve{L(\theta\mid\y)\propto\frac{(0.0000748)^\theta}{\Gamma^8(\theta)}}$$
:::

:::paso a Paso (a). A priori
? Rayleigh(3).
+ Con $\sigma^2=9$, sin constantes
$$\ap{f(\theta)\propto\theta\,e^{-\theta^2/18}}$$
:::

:::paso p Paso (a). Posterior
? producto y constante, integrando de 0 a 4.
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
k <- 1/integrate(f, lower = 0, upper = 4)$value
k
posterior <- function(theta) k*f(theta)
#> [1] 7.480193e-05
#> [1] 15987.9
```
+ Queda
$$\boxed{\begin{gathered}\po{f(\theta\mid\y)\approx15988\,\frac{\theta\,(0.0000748)^\theta}{\Gamma^8(\theta)}e^{-\theta^2/18}}\\0<\theta\le4\end{gathered}}$$
+ La hoja no trae respuesta. La constante cambia según qué factores sin θ se dejen dentro; la distribución es la misma.
:::


### 21. Pregunta 7b: estimar θ con pérdida valor absoluto

> **Enunciado**
>
> Los tiempos (horas) para calibrar una prensa tienen distribución gamma con tasa $\beta=2$ y forma $\theta$. La priori para $\theta$ es Rayleigh con $\sigma=3$. Tiempos: 0.9667, 0.1213, 0.1075, 0.1354, 0.1257, 0.1153, 0.0958 y 0.1233.
>
> **b.** Estimar el parámetro con la pérdida valor absoluto, presentando los códigos.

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
:::

> **💡 Pistas**
>
> - Valor absoluto: mediana.

**Solución**

**Variable:** $y$: tiempo de calibración (h), $y>0$; $n=8$. Parámetro $\theta>0$.

:::paso f Paso (b). Fundamental
? cada tiempo.
+ Gamma con forma θ y tasa 2
$$\fu{f(y\mid\theta)=\frac{2^\theta}{\Gamma(\theta)}\,y^{\theta-1}e^{-2y}}$$
:::

:::paso v Paso (b). Verosimilitud
? las 8 observaciones.
+ Multiplicamos
$$\ve{L(\theta\mid\y)=\frac{2^{8\theta}}{\Gamma^8(\theta)}\Big(\prod y_i\Big)^{\theta-1}e^{-2\sum y_i}}$$
+ Se tacha lo que no tiene θ; $2^8\prod y_i=0.0000748$
$$\ve{L(\theta\mid\y)\propto\frac{(0.0000748)^\theta}{\Gamma^8(\theta)}}$$
:::

:::paso a Paso (b). A priori
? Rayleigh(3).
+ Con $\sigma^2=9$, sin constantes
$$\ap{f(\theta)\propto\theta\,e^{-\theta^2/18}}$$
:::

:::paso p Paso (b). Posterior
? producto y constante, integrando de 0 a 4.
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
k <- 1/integrate(f, lower = 0, upper = 4)$value
posterior <- function(theta) k*f(theta)
cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}
mediana <- uniroot(cuantiles, interval = c(0.1, 3.9), q = 0.5, tol = 1e-10)$root
mediana
#> [1] 7.480193e-05
#> [1] 0.8022209
```
+ Queda
$$\boxed{\hat\theta=0.8022}$$
:::


### 22. Pregunta 8a: posterior del trabajo voluntario

> **Enunciado**
>
> El tiempo de trabajo voluntario (miles de horas) es exponencial con parámetro $\theta$, con priori $f(\theta)\propto\theta^3e^{-2\theta}$. En 5 estudiantes la media fue de 8 horas.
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

**Variable:** $y$: tiempo (miles de horas), $y>0$; $n=5$, $\bar y=8$ horas $=0.008$ miles de horas, así que $\sum y_i=0.04$.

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
? aquí sí es conjugada.
+ Multiplicamos
$$\po{f(\theta\mid\y)\propto\theta^{5+3}e^{-(2+0.04)\theta}=\theta^8e^{-2.04\theta}}$$
+ Es el núcleo de una gamma
$$\boxed{\po{\theta\mid\y\sim\mathcal G(9,\,2.04)}}$$
:::


### 23. Pregunta 8b: Monte Carlo para h(θ) = exp(−θ)

> **Enunciado**
>
> El tiempo de trabajo voluntario (miles de horas) es exponencial con parámetro $\theta$, con priori $f(\theta)\propto\theta^3e^{-2\theta}$. En 5 estudiantes la media fue de 8 horas.
>
> **b.** Estimar $h(\theta)=e^{-\theta}$ por Monte Carlo con 4000 valores de la posterior y `set.seed(5863)`.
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
:::

> **💡 Pistas**
>
> - Simula θ de la posterior y promedia $e^{-\theta}$.
> - Es su Ejemplo 24 cambiando la distribución y h.

**Solución**

**Variable:** $y$: tiempo (miles de horas), $y>0$; $n=5$, $\bar y=8$ horas $=0.008$ miles de horas, así que $\sum y_i=0.04$.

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
? aquí sí es conjugada.
+ Multiplicamos
$$\po{f(\theta\mid\y)\propto\theta^{5+3}e^{-(2+0.04)\theta}=\theta^8e^{-2.04\theta}}$$
+ Es el núcleo de una gamma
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
ee.h <- sqrt(var(exp(-theta))/4000)
ee.h
#> [1] 0.0291472
#> [1] 0.0006426316
```
+ Queda
$$\boxed{\bar h=0.0291472,\qquad EE_h=0.00064}$$
:::


### 24. Pregunta 9a: posterior con priori gamma inversa

> **Enunciado**
>
> Se toman 5 observaciones de $f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\exp\left\{-\frac{y}{2\theta}\right\}$: 1.31, 2.16, 1.83, 3.21 y 2.91. La priori de $\theta$ es gamma inversa con media 4 y moda 2.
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

**Variable:** $y>0$; $n=5$, $\sum y_i=11.42$. Parámetro $\theta>0$.

:::paso f Paso (a). Fundamental
? la del enunciado.
+ Como la dan
$$\fu{f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\,e^{-y/(2\theta)}}$$
+ **Ojo:** así escrita no integra 1. Probablemente era $y^2$ en el exponente (media normal). Se resuelve como está, porque así salen las respuestas de la hoja.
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
+ Igualamos β
$$4\alpha-4=2\alpha+2\;\Rightarrow\;\alpha=3,\;\;\beta=8$$
+ Queda
$$\ap{f(\theta)\propto\theta^{-4}e^{-8/\theta}}$$
:::

:::paso p Paso (a). Posterior
? reconocer el núcleo.
+ Multiplicamos
$$\po{f(\theta\mid\y)\propto\theta^{-(5.5+1)}e^{-13.71/\theta}}$$
+ Gamma inversa
$$\boxed{\po{\theta\mid\y\sim\mathcal{GI}(5.5,\;13.71)}}$$
:::


### 25. Pregunta 9b: Monte Carlo para el log de la desviación

> **Enunciado**
>
> Se toman 5 observaciones de $f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\exp\left\{-\frac{y}{2\theta}\right\}$: 1.31, 2.16, 1.83, 3.21 y 2.91. La priori de $\theta$ es gamma inversa con media 4 y moda 2.
>
> **b.** Estimar $h(\theta)=\log\sqrt\theta$ por Monte Carlo con 4000 valores y `set.seed(4217)`.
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
:::

> **💡 Pistas**
>
> - `rinvgamma` de extraDistr.
> - Promedia `log(sqrt(theta))`.

**Solución**

**Variable:** $y>0$; $n=5$, $\sum y_i=11.42$. Parámetro $\theta>0$.

:::paso f Paso (b). Fundamental
? la del enunciado.
+ Como la dan
$$\fu{f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\,e^{-y/(2\theta)}}$$
+ **Ojo:** así escrita no integra 1. Probablemente era $y^2$ en el exponente (media normal). Se resuelve como está, porque así salen las respuestas de la hoja.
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
+ Igualamos β
$$4\alpha-4=2\alpha+2\;\Rightarrow\;\alpha=3,\;\;\beta=8$$
+ Queda
$$\ap{f(\theta)\propto\theta^{-4}e^{-8/\theta}}$$
:::

:::paso p Paso (b). Posterior
? reconocer el núcleo.
+ Multiplicamos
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
sqrt(var(log(sqrt(theta)))/4000)
#> [1] 0.5105757
#> [1] 0.003507062
```
+ Queda
$$\boxed{\bar h=0.5105757}$$
:::


### 26. Pregunta 9c: muestreo de rechazo con envolvente gamma inversa

> **Enunciado**
>
> Se toman 5 observaciones de $f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\exp\left\{-\frac{y}{2\theta}\right\}$: 1.31, 2.16, 1.83, 3.21 y 2.91. La priori de $\theta$ es gamma inversa con media 4 y moda 2.
>
> **c.** Muestreo de rechazo con 8000 valores de una envolvente gamma inversa(2, 1) y `set.seed(6903)`. ¿Cuántos se aceptan? Estimar $h(\theta)=1-e^{-\theta}$ por Monte Carlo.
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
:::

> **💡 Pistas**
>
> - Antes de aceptar nada, comprueba que $m\,g(\theta)$ cubra la posterior.
> - La constante m tiene que ser al menos el máximo de $f/g$.

**Solución**

**Variable:** $y>0$; $n=5$, $\sum y_i=11.42$. Parámetro $\theta>0$.

:::paso f Paso (c). Fundamental
? la del enunciado.
+ Como la dan
$$\fu{f(y\mid\theta)=\frac{\sqrt2}{\sqrt{\theta\pi}}\,e^{-y/(2\theta)}}$$
+ **Ojo:** así escrita no integra 1. Probablemente era $y^2$ en el exponente (media normal). Se resuelve como está, porque así salen las respuestas de la hoja.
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
+ Igualamos β
$$4\alpha-4=2\alpha+2\;\Rightarrow\;\alpha=3,\;\;\beta=8$$
+ Queda
$$\ap{f(\theta)\propto\theta^{-4}e^{-8/\theta}}$$
:::

:::paso p Paso (c). Posterior
? reconocer el núcleo.
+ Multiplicamos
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
+ Queda
$$m=12$$
:::

:::paso r Paso (c). Muestreo de rechazo
? aceptar, contar y promediar.
```r
RNGkind(sample.kind = "Rejection")
set.seed(6903)   # cambia: la semilla
theta <- rinvgamma(8000, alpha = 2, beta = 1)   # cambia: la envolvente
m <- 12
aceptacion <- c()
for (i in 1:8000){
  R <- dinvgamma(theta[i], 5.5, 13.71)/(m*dinvgamma(theta[i], 2, 1))
  u <- runif(1, min = 0, max = 1)
  ifelse (u < R, aceptacion[i] <- 1, aceptacion[i] <- 0)
}
muestra.si <- theta[aceptacion == 1]
length(muestra.si)
mean(1 - exp(-muestra.si))
#> [1] 666
#> [1] 0.912377
```
+ Queda, con una envolvente que sí cubre
$$\boxed{\begin{gathered}666\ \text{aceptados}\\\bar h=0.9124\end{gathered}}$$
+ **La respuesta de la hoja (3988 y 0.4326076) no se puede reproducir** con esos datos. Con $m=2$, el de su ejemplo, salen 1403 aceptados y 0.857, y además la envolvente no cubre (haría falta $m\ge11.34$). Conviene consultarlo con el profesor.
:::


### 27. Pregunta 10a: posterior con dominio truncado

> **Enunciado**
>
> Sea $f(y\mid\theta)=e^{-(y-\theta)}$ para $y\ge\theta$ y la priori $f(\theta)=\frac{2}{\pi(1+\theta^2)}$, $\theta\ge0$. Se observó $y=4$.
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
:::

> **💡 Pistas**
>
> - $y\ge\theta$ se convierte en $\theta\le4$.
> - La priori pone $\theta\ge0$.

**Solución**

**Variable:** $y\ge\theta$; una sola observación, $y=4$. Parámetro $0\le\theta\le4$.

:::paso f Paso (a). Fundamental
? la del enunciado.
+ El dominio depende de θ
$$\begin{gathered}\fu{f(y\mid\theta)=e^{-(y-\theta)}}\\\fu{y\ge\theta}\end{gathered}$$
:::

:::paso v Paso (a). Verosimilitud
? con y = 4.
+ $e^{-4}$ es constante y $y\ge\theta$ obliga a $\theta\le4$
$$\begin{gathered}\ve{L(\theta\mid y=4)\propto e^{\theta}}\\\ve{\theta\le4}\end{gathered}$$
:::

:::paso a Paso (a). A priori
? la del enunciado.
+ Sin constantes
$$\begin{gathered}\ap{f(\theta)\propto\frac{1}{1+\theta^2}}\\\ap{\theta\ge0}\end{gathered}$$
:::

:::paso p Paso (a). Posterior
? juntando los dos dominios.
+ Queda
$$\begin{gathered}\po{f(\theta\mid y=4)=k\,\frac{e^{\theta-4}}{1+\theta^2}}\\\po{0\le\theta\le4}\end{gathered}$$
:::

:::paso p Paso (a). La constante en R
? integrando de 0 a 4.
```r
f <- function(theta){   # cambia: el núcleo de la posterior
  exp(theta - 4)/(1 + theta^2)
}
k <- 1/integrate(f, lower = 0, upper = 4)$value
k
posterior <- function(theta) k*f(theta)
#> [1] 7.912262
```
+ Queda
$$\boxed{\begin{gathered}\po{f(\theta\mid y=4)=7.912262\,\frac{e^{\theta-4}}{1+\theta^2}}\\0\le\theta\le4\end{gathered}}$$
:::


### 28. Pregunta 10b: máxima densidad cuando la posterior crece

> **Enunciado**
>
> Sea $f(y\mid\theta)=e^{-(y-\theta)}$ para $y\ge\theta$ y la priori $f(\theta)=\frac{2}{\pi(1+\theta^2)}$, $\theta\ge0$. Se observó $y=4$.
>
> **b.** Obtener un intervalo de máxima densidad posterior del 94 %.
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
:::

> **💡 Pistas**
>
> - Deriva la posterior: ¿crece o decrece?
> - Si siempre crece, los valores de mayor densidad están a la derecha.

**Solución**

**Variable:** $y\ge\theta$; una sola observación, $y=4$. Parámetro $0\le\theta\le4$.

:::paso f Paso (b). Fundamental
? la del enunciado.
+ El dominio depende de θ
$$\begin{gathered}\fu{f(y\mid\theta)=e^{-(y-\theta)}}\\\fu{y\ge\theta}\end{gathered}$$
:::

:::paso v Paso (b). Verosimilitud
? con y = 4.
+ $e^{-4}$ es constante y $y\ge\theta$ obliga a $\theta\le4$
$$\begin{gathered}\ve{L(\theta\mid y=4)\propto e^{\theta}}\\\ve{\theta\le4}\end{gathered}$$
:::

:::paso a Paso (b). A priori
? la del enunciado.
+ Sin constantes
$$\begin{gathered}\ap{f(\theta)\propto\frac{1}{1+\theta^2}}\\\ap{\theta\ge0}\end{gathered}$$
:::

:::paso p Paso (b). Posterior
? juntando los dos dominios.
+ Queda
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
k <- 1/integrate(f, lower = 0, upper = 4)$value
posterior <- function(theta) k*f(theta)
cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}
uniroot(cuantiles, interval = c(0, 4), q = 0.06, tol = 1e-10)$root
#> [1] 0.3597033
```
+ Queda
$$\boxed{(0.3597,\;4)}$$
+ Aquí no sirve el intervalo central: dejaría fuera justo los valores más probables, cerca de 4.
:::


### 29. Pregunta 11a: posterior de los accidentes

> **Enunciado**
>
> El número de accidentes diarios es Poisson con parámetro $\theta$, con priori Rayleigh $\sigma=2$. En cinco días hubo en total dos accidentes.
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
:::

> **💡 Pistas**
>
> - Es el Ejemplo 25 de clase.

**Solución**

**Variable:** $y$: accidentes por día, $y\in\{0,1,2,\dots\}$; $n=5$, $\sum y_i=2$.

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
$$\ap{f(\theta)\propto\theta\,e^{-\theta^2/8}}$$
:::

:::paso p Paso (a). Posterior
? producto y constante.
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
+ Queda
$$\boxed{\po{f(\theta\mid\y)=114.5456\,\theta^3e^{-5\theta-\theta^2/8}}}$$
:::


### 30. Pregunta 11b: rechazo con envolvente de Laplace

> **Enunciado**
>
> El número de accidentes diarios es Poisson con parámetro $\theta$, con priori Rayleigh $\sigma=2$. En cinco días hubo en total dos accidentes.
>
> **b.** Muestreo de rechazo con 6000 valores de una envolvente Laplace($\mu=0.5$, $\sigma=0.5$) y `set.seed(4572)`. ¿Cuántos se aceptan?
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
:::

> **💡 Pistas**
>
> - El enunciado no da m: búscalo con el máximo de $f/g$.
> - La Laplace genera valores negativos; ahí la posterior no existe y se rechazan.

**Solución**

**Variable:** $y$: accidentes por día, $y\in\{0,1,2,\dots\}$; $n=5$, $\sum y_i=2$.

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
$$\ap{f(\theta)\propto\theta\,e^{-\theta^2/8}}$$
:::

:::paso p Paso (b). Posterior
? producto y constante.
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
+ Queda
$$m=2$$
:::

:::paso r Paso (b). Muestreo de rechazo
? contar los aceptados.
```r
posterior <- function(x){
  114.5456*(x^3)*exp(-5*x - (x^2)/8)
}
m <- 2
RNGkind(sample.kind = "Rejection")
set.seed(4572)
theta <- rlaplace(6000, mu = 0.5, sigma = 0.5)   # cambia: la envolvente
aceptacion <- c()
for (i in 1:6000){   # cambia: 6000 valores
  R <- posterior(theta[i])/(m*dlaplace(theta[i], mu = 0.5, sigma = 0.5))
  u <- runif(1, min = 0, max = 1)
  ifelse (u < R, aceptacion[i] <- 1, aceptacion[i] <- 0)
}
muestra.si <- theta[aceptacion == 1]
length(muestra.si)
#> [1] 2990
```
+ Con $\theta<0$ el valor de R es negativo, así que ningún u lo acepta.
+ Queda
$$\boxed{2990\ \text{aceptados de }6000}$$
+ La proporción aceptada, 0.498, es cercana a $1/m=0.5$, como debe ser.
:::


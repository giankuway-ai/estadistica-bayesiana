# MCMC: simular cualquier posterior

## Antes de empezar

### 1. Mapa del tema

![Mapa del tema: del muestreo de rechazo a Metropolis y Gibbs, y las cuatro revisiones antes de usar la simulación](diagramas/mcmc-mapa.svg)

**La idea en una frase:** en vez de simular valores independientes y descartar, se da un paseo por los valores de $\theta$ que pasa más tiempo donde la posterior es alta.

| Parte | Pregunta | Parte de lo que ya viste |
|---|---|---|
| El puente | ¿por qué no basta el rechazo? | Ejemplo 25 (6c) |
| Metropolis | ¿cómo simulo si solo tengo el núcleo? | Ejemplo 25 (6c) |
| ¿Le creo a la simulación? | ¿cuánto vale una cadena? | Monte Carlo (6b) |
| Gibbs | ¿y si hay varios parámetros? | Ejemplo 15, velocidad de la luz (3b) |
| Ejercicios | ¿y qué puede salir mal? | binomial, regresión del Ejemplo 21 |

**Más allá del curso.** Las diapositivas llegan hasta el muestreo de rechazo. Todo lo de aquí es extra: donde el código parte del suyo, cada línea que difiere lleva `# cambia:`. Las demás funciones no son del profesor.

**MCMC** son las siglas en inglés de *Monte Carlo con cadenas de Markov*.

## El puente

### 2. Dónde se queda el muestreo de rechazo

En el Ejemplo 25 (incendios, priori Rayleigh) el rechazo funcionó bien. La envolvente necesita $m\ge1.634$, así que como mucho se acepta $1/1.634=61\,\%$ de los valores.

¿Y con más parámetros? Imagina $p$ parámetros independientes, cada uno con esa misma posterior y esa misma envolvente. Para cubrir el producto, las $m$ se multiplican:

$$\Pr(\text{aceptar})=\left(\frac1{1.634}\right)^p$$

| Parámetros | Se acepta | Para tener 1000 valores hay que simular |
|---|---|---|
| 1 | 61 % | 1634 |
| 5 | 8.6 % | 11648 |
| 10 | 0.74 % | 135671 |
| 20 | 0.0054 % | 18.4 millones |


Y eso con la **mejor** $m$ posible. Hay dos problemas más:

- hay que encontrar una $g$ que cubra la posterior en todas partes, y con muchos parámetros no se puede ver en un gráfico;
- cada rechazo se tira: no enseña nada para el siguiente intento.

**La salida:** no empezar de cero cada vez. Si el valor actual ya es bueno, los que están cerca probablemente también. Eso es una cadena.

### 3. Qué es una cadena de Markov

[[p θ⁽¹⁾]] → [[p θ⁽²⁾]] → [[p θ⁽³⁾]] → …

Es una sucesión donde **el siguiente valor solo depende del actual**, no de los anteriores:

$$f(\theta^{(j)}\mid\theta^{(j-1)},\dots,\theta^{(1)})=f(\theta^{(j)}\mid\theta^{(j-1)})$$

Bajo ciertas condiciones, la cadena **olvida dónde empezó** y visita cada zona en una proporción fija, llamada **distribución estacionaria**. El truco de MCMC es construir la cadena para que esa distribución sea la posterior.

| | Rechazo | MCMC |
|---|---|---|
| valores | independientes | cada uno se parece al anterior |
| qué hace falta | una $g$ que cubra | solo el núcleo de la posterior |
| el inicio | no importa | hay que descartar los primeros |
| muchos parámetros | casi no acepta | sigue funcionando |

El ejercicio «Una cadena de Markov con dos estados» del [material extra](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-06-computacionales.html) muestra ese olvido con una matriz de 2×2.

## Metropolis

### 4. La regla, paso a paso

Desde el valor actual $\theta^{(j-1)}$:

1. **Proponer** un valor cercano: $\theta^*\sim\mathcal N(\theta^{(j-1)},\,s^2)$. El número $s$ es el **tamaño del salto**.
2. **Comparar** las alturas de la posterior: $R=\dfrac{f(\theta^*\mid\y)}{f(\theta^{(j-1)}\mid\y)}$.
3. **Decidir** con $u\sim\mathcal U(0,1)$. Si $u<R$, se acepta: $\theta^{(j)}=\theta^*$. Si no, **se repite el actual**: $\theta^{(j)}=\theta^{(j-1)}$.

**Qué hace la regla:**

- Si la propuesta es más alta, $R>1$ y siempre se acepta.
- Si es más baja, a veces se acepta. Con $R=0.3$, 3 de cada 10 veces. Por eso también visita las colas.
- Al rechazar no se borra nada: el valor actual **se cuenta otra vez**. Olvidarlo es el error más común al programarlo.

**Por qué no hace falta $k$.** Es la gran ventaja, y sale de reemplazar $\po{f(\theta\mid\y)=k\,f(\y\mid\theta)f(\theta)}$:

$$R=\frac{\cancel k\,f(\y\mid\theta^*)\,f(\theta^*)}{\cancel k\,f(\y\mid\theta^{(j-1)})\,f(\theta^{(j-1)})}$$

La constante se tacha porque es la misma arriba y abajo. Se acabó el `integrate`: basta con **verosimilitud × priori**.

### 5. Por qué funciona

Hay que ver que, si la cadena ya está en la posterior, se queda en ella. Tomamos dos valores $a$ y $b$, con $f(b\mid\y)\ge f(a\mid\y)$. La propuesta normal es simétrica: proponer $b$ desde $a$ tiene la misma densidad $J$ que proponer $a$ desde $b$.

:::paso n Demostración
? que el paso de $a$ a $b$ sea tan frecuente como el de $b$ a $a$.
+ **De $a$ a $b$** (sube): estar en $a$, proponer $b$, y se acepta siempre
$$\po{f(a\mid\y)}\cdot J\cdot 1$$
+ **De $b$ a $a$** (baja): estar en $b$, proponer $a$, y se acepta con $R=\frac{f(a\mid\y)}{f(b\mid\y)}$
$$\po{f(b\mid\y)}\cdot J\cdot\frac{f(a\mid\y)}{f(b\mid\y)}$$
+ Tachamos $f(b\mid\y)$, que multiplica y divide
$$\cancel{f(b\mid\y)}\cdot J\cdot\frac{f(a\mid\y)}{\cancel{f(b\mid\y)}}=\po{f(a\mid\y)}\cdot J$$
+ Queda lo mismo en los dos sentidos
$$\boxed{\text{flujo}(a\to b)=\text{flujo}(b\to a)}$$
:::

Lo que entra a cada zona es igual a lo que sale, así que las proporciones no cambian: la posterior es la distribución estacionaria. Para que la cadena **llegue** a ella desde cualquier inicio, además debe poder alcanzar todas las zonas. El ejercicio de los tres modos, más abajo, muestra qué pasa cuando en la práctica no puede.

**Si la propuesta no es simétrica**, hay que corregir $R$ con el cociente de las propuestas. Eso es **Metropolis-Hastings**, y su demostración está en el material extra («Por qué Metropolis-Hastings llega a la posterior»).

### 6. El Ejemplo 25, ahora con Metropolis

> **Enunciado** (diapositivas del capítulo 6, Ejemplo 25; la pregunta 2 está adaptada)
>
> El número de incendios semanales tiene distribución de Poisson con parámetro $\theta$, cuya priori es Rayleigh con $\sigma=2$. En cinco semanas hubo dos incendios. **1.** Hallar la posterior. **2.** Estimar $h(\theta)=\sqrt\theta$ con **Metropolis**, 5000 valores y `set.seed(4572)`.

:::dist
Fundamental @ P @ y\mid\theta @ \theta
= Rayleigh(σ), la del enunciado @ \begin{gathered}\ap{f(\theta)=\frac{\theta}{\sigma^2}\,e^{-\theta^2/(2\sigma^2)}}\\\ap{\theta>0}\end{gathered}
Propuesta @ N @ \theta^*\mid\theta^{(j-1)} @ \theta^{(j-1)} @ s^2
= Metropolis @ \begin{gathered}R=\frac{f(\theta^*\mid\y)}{f(\theta^{(j-1)}\mid\y)},\qquad u\sim\mathcal U(0,1)\\\text{se acepta si }u<R\end{gathered}
```r
theta <- rgamma(5000, shape = 2, scale = 0.5)
aceptacion <- c()
for (i in 1:5000){
  R <- posterior(theta[i])/(m*dgamma(theta[i], shape = 2, scale = 0.5))
  u <- runif(1, min = 0, max = 1)
  ifelse (u < R, aceptacion[i] <- 1, aceptacion[i] <- 0)
}
```
```python
import numpy as np
from scipy import stats
# (Ejemplo 25: la posterior y la envolvente)
posterior = lambda t: 114.5456*t**3*np.exp(-5*t - t**2/8)
g = stats.gamma(2, scale=0.5); m = 2

# Muestreo de rechazo, todos los valores a la vez (el profesor usa un for)
rng = np.random.default_rng(4572)
theta = g.rvs(5000, random_state=rng)
R = posterior(theta)/(m*g.pdf(theta))
aceptacion = rng.uniform(size=5000) < R

print(aceptacion.mean())
#> 0.5006
```
:::

> **💡 Pistas**
>
> - El núcleo es el mismo del Ejemplo 25. No calcules $k$.
> - La propuesta normal puede dar un valor negativo. Ahí la posterior vale 0, así que $R=0$ y se rechaza.
> - El bucle del profesor casi sirve: cambia de dónde sale la propuesta y contra qué se compara.

**Solución**

**Variable:** $y$: número de incendios por semana, $n=5$, $\sum y_i=2$. **Dominio:** $y\in\{0,1,2,\dots\}$

:::paso v Paso 1. Fundamental y verosimilitud
? la verosimilitud de las 5 semanas.
+ Partimos de la Poisson, $\fu{f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}}$, y multiplicamos las 5 semanas
$$\ve{L(\theta\mid\y)=\frac{\theta^{\sum y_i}e^{-5\theta}}{\prod y_i!}}$$
+ Con $\sum y_i=2$, y sin los factoriales, que no tienen $\theta$
$$\ve{L(\theta\mid\y)\propto\theta^2e^{-5\theta}}$$
:::

:::paso p Paso 2. Posterior, sin la constante
? verosimilitud × priori.
+ La priori con $\sigma^2=4$, sin el $\frac14$, es $\ap{\theta\,e^{-\theta^2/8}}$
$$\boxed{\begin{gathered}\po{f(\theta\mid\y)\propto\theta^3\,e^{-5\theta-\theta^2/8}}\\\po{\theta>0}\end{gathered}}$$
+ En el Ejemplo 25 aquí seguía `integrate`, para hallar $k=114.5456$. Ya no hace falta
:::

:::paso r Paso 3. Simular con Metropolis
? 5000 valores, empezando en 1 y con salto $s=0.8$.
+ El salto se eligió cerca del doble de la desviación estándar de la posterior (0.37). Más abajo se ve por qué

```r
nucleo <- function(theta){                    # cambia: solo el núcleo, sin k
  if (theta <= 0) return(0)                   # cambia: fuera del dominio vale 0
  (theta^3)*exp(-5*theta - (theta^2)/8)
}
RNGkind(sample.kind = "Rejection")
set.seed(4572)
s <- 0.8                                      # cambia: tamaño del salto, en vez de m
theta <- numeric(5000)
theta[1] <- 1                                 # cambia: hace falta un inicio
aceptacion <- c()
for (i in 2:5000){
  propuesta <- rnorm(1, theta[i - 1], s)      # cambia: cerca del valor actual
  R <- nucleo(propuesta)/nucleo(theta[i - 1]) # cambia: contra el actual, no contra m*g
  u <- runif(1, min = 0, max = 1)
  if (u < R){
    theta[i] <- propuesta
    aceptacion[i] <- 1
  } else {
    theta[i] <- theta[i - 1]                  # cambia: se repite el actual
    aceptacion[i] <- 0
  }
}
round(theta[1:8], 3)
mean(aceptacion, na.rm = TRUE)
mean(sqrt(theta))
#> [1] 1.000 1.001 0.463 1.257 1.257 0.773 0.773 0.773
#> [1] 0.4454891
#> [1] 0.8437871
```
```python
# cada valor sale del anterior, así que aquí sí hace falta el for
from math import exp
import numpy as np
nucleo = lambda t: t**3*exp(-5*t - t**2/8) if t > 0 else 0   # solo el núcleo, sin k
def metropolis(nucleo, inicio, N, s, rng):
    theta = np.empty(N); t = theta[0] = inicio; f = nucleo(t)
    salto = rng.normal(0, s, N); u = rng.uniform(size=N)
    for i in range(1, N):
        q = t + salto[i]; fq = nucleo(q)
        if u[i] < fq/f: t, f = q, fq
        theta[i] = t                             # si no se acepta, se repite el actual
    return theta
rng = np.random.default_rng(4572)
theta = metropolis(nucleo, 1, 5000, 0.8, rng)    # inicio 1 y salto 0.8
print(theta[:8].round(3))
print((np.diff(theta) != 0).mean().round(3))     # proporción aceptada
print(np.sqrt(theta).mean().round(4))
#> [1.    1.    1.    1.    0.811 0.811 0.811 1.198]
#> 0.439
#> 0.8421
```
+ Hay valores repetidos: ahí se rechazó la propuesta
:::

:::paso r Paso 4. Comparar con lo que ya sabíamos
? el valor exacto y el del muestreo de rechazo.
$$\boxed{\bar h=0.8438}$$
+ Exacto, con `integrate`: 0.8481. Con rechazo salió 0.8461
:::


**Ojo con el error estándar.** La fórmula del profesor, $\sqrt{\frac{1}{m(m-1)}\sum(h(\theta^{(j)})-\bar h)^2}$, supone valores **independientes**. Aquí no lo son, y usarla tal cual hace creer que hay más precisión de la que hay. Es el tema de la parte «¿Le creo a la simulación?».

### 7. El tamaño del salto

![Tres cadenas del Ejemplo 25 que empiezan en 3: con salto 0.05 avanza muy lento, con 0.8 recorre bien y con 10 se queda pegada](diagramas/mcmc-saltos.svg)

Es la misma posterior y el mismo inicio, $\theta=3$, lejos de donde debe estar. Solo cambia $s$:


| Salto | Se acepta | Qué se ve | Valores que «valen» de 5000 |
|---|---|---|---|
| 0.05, chico | 95 % | casi siempre acepta, pero avanza a pasitos | unos 21 |
| 0.8, medio | 45 % | recorre toda la posterior | unos 1078 |
| 10, grande | 4 % | propone lejos, lo rechazan y se queda pegada | unos 151 |

**Aceptar mucho no es bueno.** El salto chico acepta casi todo y es el peor de los tres.

**Regla práctica** ([Gelman, p. 296](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=306)): ajustar $s$ para aceptar cerca del **44 %** con un parámetro, bajando hacia el **23 %** con muchos. Un buen comienzo es $s\approx2.4$ veces la desviación estándar de la posterior con un parámetro, y $2.4/\sqrt d$ con $d$ parámetros.

El salto se ajusta en corridas de prueba. Después se fija, y se simula de nuevo la cadena que se va a usar.

## ¿Le creo a la simulación?

### 8. Cuatro revisiones antes de usarla

Con rechazo, si $m\,g$ cubre, los valores son correctos. Una cadena puede estar mal **sin que R avise**. Por eso siempre se revisa, y siempre con **varias cadenas** que empiecen lejos unas de otras.

| Revisión | Pregunta | Se espera |
|---|---|---|
| 1. Trazas | ¿las cadenas se mezclan? | se cruzan todo el tiempo, sin tendencia |
| 2. $\hat R$ | ¿coinciden entre sí? | menor que 1.1; hoy se pide 1.01 |
| 3. Tamaño efectivo | ¿cuántos valores valen? | más si interesan las colas |
| 4. Error de simulación | ¿cuánto se mueve mi resultado? | chico frente a lo que quieres informar |

Antes de todo se descarta el inicio, llamado **calentamiento** (*burn-in*): los primeros valores dependen de dónde empezaste, no de la posterior.

**De dónde salen los límites.** El 1.1 está en [Gelman, p. 287](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=297) y [Kruschke, p. 181](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA181). El 1.01 es más reciente: [Vehtari y otros (2021)](https://arxiv.org/abs/1903.08008), que además corrigen el cálculo. Aquí se usa la versión sencilla, para entenderla.

### 9. $\hat R$: ¿coinciden las cadenas?

Compara cuánto varían los valores **dentro** de cada cadena con cuánto difieren **entre** cadenas. Con $m$ cadenas de $n$ valores:

$$W=\text{promedio de las varianzas de cada cadena}$$

$$B=n\cdot\text{varianza de las }m\text{ medias}$$

$$\hat R=\sqrt{\frac{\frac{n-1}{n}W+\frac1nB}{W}}$$

Si todas recorren lo mismo, las medias coinciden, $B$ es chico y $\hat R\approx1$. Si cada una anda por su lado, $B$ crece y $\hat R$ también.

```r
nucleo <- function(theta) if (theta <= 0) 0 else (theta^3)*exp(-5*theta - (theta^2)/8)
metropolis <- function(nucleo, inicio, N, s){
  theta <- numeric(N)
  theta[1] <- inicio
  for (i in 2:N){
    propuesta <- rnorm(1, theta[i - 1], s)
    R <- nucleo(propuesta)/nucleo(theta[i - 1])
    theta[i] <- if (runif(1) < R) propuesta else theta[i - 1]
  }
  theta
}
Rhat <- function(C){               # una columna por cadena
  n <- nrow(C)
  W <- mean(apply(C, 2, var))
  B <- n*var(colMeans(C))
  sqrt(((n - 1)/n*W + B/n)/W)
}
inicios <- c(0.1, 1, 3, 5)
set.seed(500)
chico <- sapply(inicios, function(a) metropolis(nucleo, a, 2000, s = 0.05))
medio <- sapply(inicios, function(a) metropolis(nucleo, a, 2000, s = 0.8))
round(c(chico = Rhat(chico[1:200, ]), medio = Rhat(medio[1:200, ])), 2)      # al comienzo
round(c(chico = Rhat(chico[1001:2000, ]), medio = Rhat(medio[1001:2000, ])), 2)
#> chico medio
#>  8.72  1.03
#> chico medio
#>  1.12  1.00
```
```python
from math import exp
import numpy as np
nucleo = lambda t: t**3*exp(-5*t - t**2/8) if t > 0 else 0   # solo el núcleo, sin k
def metropolis(nucleo, inicio, N, s, rng):
    theta = np.empty(N); t = theta[0] = inicio; f = nucleo(t)
    salto = rng.normal(0, s, N); u = rng.uniform(size=N)
    for i in range(1, N):
        q = t + salto[i]; fq = nucleo(q)
        if u[i] < fq/f: t, f = q, fq
        theta[i] = t                             # si no se acepta, se repite el actual
    return theta
def Rhat(C):                                     # una fila por cadena
    n = C.shape[1]
    W = C.var(axis=1, ddof=1).mean()
    B = n*C.mean(axis=1).var(ddof=1)
    return np.sqrt(((n - 1)/n*W + B/n)/W)
rng = np.random.default_rng(500)
for nombre, s in [('chico', 0.05), ('medio', 0.8)]:
    C = np.array([metropolis(nucleo, a, 2000, s, rng) for a in [0.1, 1, 3, 5]])
    print(nombre, Rhat(C[:, :200]).round(2), Rhat(C[:, 1000:]).round(2))   # al comienzo, al final
#> chico 8.26 1.12
#> medio 1.01 1.0
```

- **Salto chico:** al comienzo cada cadena sigue cerca de su inicio, y $\hat R$ lo grita. Con más tiempo baja, pero todavía no llega a 1.
- **Salto medio:** ya coinciden con 200 valores.

**Un $\hat R$ cercano a 1 no demuestra nada:** solo dice que no se encontró un problema. Si todas las cadenas empiezan en el mismo sitio, pueden coincidir y estar todas mal.

### 10. Tamaño efectivo y error de simulación

Cada valor de la cadena se parece al anterior, así que 5000 valores informan menos que 5000 independientes. El **tamaño efectivo** (ESS, por sus siglas en inglés) dice a cuántos independientes equivalen ([Kruschke, p. 184](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA184)):

$$ESS=\frac{N}{1+2\sum_{t=1}^{\infty}\rho_t}$$

donde $\rho_t$ es la correlación entre valores separados por $t$ pasos. La fórmula se demuestra en el ejercicio «¿Cuánto vale una cadena?».

El error estándar del profesor se corrige cambiando $m$ por ESS:

$$EE_h=\sqrt{\frac{Var(h(\theta))}{ESS}}$$

```r
nucleo <- function(theta) if (theta <= 0) 0 else (theta^3)*exp(-5*theta - (theta^2)/8)
metropolis <- function(nucleo, inicio, N, s){
  theta <- numeric(N)
  theta[1] <- inicio
  for (i in 2:N){
    propuesta <- rnorm(1, theta[i - 1], s)
    R <- nucleo(propuesta)/nucleo(theta[i - 1])
    theta[i] <- if (runif(1) < R) propuesta else theta[i - 1]
  }
  theta
}
ESS <- function(x){
  r <- acf(x, lag.max = min(2000, length(x) - 1), plot = FALSE)$acf[-1]
  fin <- which(r < 0.05)[1]                  # se suma hasta que la correlación casi se acaba
  if (is.na(fin)) fin <- length(r) + 1
  length(x)/(1 + 2*sum(r[seq_len(fin - 1)]))
}
set.seed(4572)
h <- sqrt(metropolis(nucleo, 1, 5000, 0.8))
round(c(ESS = ESS(h), EE_profesor = sqrt(var(h)/5000), EE_corregido = sqrt(var(h)/ESS(h))), 4)
# ¿cuál acierta? repetir 200 veces toda la simulación y ver cuánto se mueve la media
medias <- replicate(200, mean(sqrt(metropolis(nucleo, 1, 5000, 0.8))))
round(sd(medias), 4)
#>          ESS  EE_profesor EE_corregido
#>     990.2276       0.0030       0.0067
#> [1] 0.0072
```
```python
from math import exp
import numpy as np
nucleo = lambda t: t**3*exp(-5*t - t**2/8) if t > 0 else 0   # solo el núcleo, sin k
def metropolis(nucleo, inicio, N, s, rng):
    theta = np.empty(N); t = theta[0] = inicio; f = nucleo(t)
    salto = rng.normal(0, s, N); u = rng.uniform(size=N)
    for i in range(1, N):
        q = t + salto[i]; fq = nucleo(q)
        if u[i] < fq/f: t, f = q, fq
        theta[i] = t                             # si no se acepta, se repite el actual
    return theta
def ESS(x):
    x = x - x.mean(); n = len(x)
    f = np.fft.rfft(x, 2*n); r = np.fft.irfft(f*f.conj())[:n]; r = r[1:5001]/r[0]   # autocorrelaciones
    fin = (r < 0.05).argmax()                    # se suma hasta que la correlación casi se acaba
    return n/(1 + 2*r[:fin].sum())
rng = np.random.default_rng(4572)
h = np.sqrt(metropolis(nucleo, 1, 5000, 0.8, rng))
print('ESS', ESS(h).round(), '| EE_profesor', (h.std(ddof=1)/np.sqrt(5000)).round(4), '| EE_corregido', (h.std(ddof=1)/np.sqrt(ESS(h))).round(4))
# ¿cuál acierta? repetir 200 veces toda la simulación y ver cuánto se mueve la media
medias = [np.sqrt(metropolis(nucleo, 1, 5000, 0.8, rng)).mean() for _ in range(200)]
print(np.std(medias, ddof=1).round(4))
#> ESS 1005.0 | EE_profesor 0.0029 | EE_corregido 0.0064
#> 0.0066
```

**La prueba decide:** al repetir la simulación 200 veces, la media se mueve 0.0072. El error corregido (0.0067) está cerca. El de valores independientes (0.0030) es menos de la mitad: promete una precisión que no existe.

**¿Cuánto ESS hace falta?** Para una media basta poco. Para los extremos de un intervalo del 95 %, [Kruschke, p. 184](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA184) recomienda cerca de 10 000. Vehtari y otros piden como mínimo 400, sumando todas las cadenas, para que las propias revisiones sean confiables. Son guías prácticas, no reglas exactas.

## Gibbs

### 11. La idea: un parámetro a la vez

Con varios parámetros, Metropolis necesita un salto adecuado para todos. **Gibbs evita elegir saltos:** simula cada parámetro de su distribución **condicional**, dejando fijos los demás.

Con dos parámetros, desde $(\mu,\sigma^2)^{(j-1)}$:

1. simular $\mu^{(j)}$ de $f(\mu\mid\sigma^{2\,(j-1)},\y)$;
2. simular $\sigma^{2\,(j)}$ de $f(\sigma^2\mid\mu^{(j)},\y)$, **con el $\mu$ recién simulado**.

![Los primeros pasos de Gibbs con los datos de la velocidad de la luz: avanza en escalones, un parámetro a la vez, y llega a la zona alta de la posterior](diagramas/mcmc-gibbs.svg)

**Cómo hallar una condicional:** se toma la conjunta y se tacha todo lo que **no** tenga ese parámetro. Lo que queda es un núcleo, y casi siempre se reconoce, como en el capítulo 2.

**Siempre se acepta.** Gibbs es un caso de Metropolis-Hastings en el que la corrección da $R=1$.

| Usa | Cuando |
|---|---|
| **Gibbs** | todas las condicionales son distribuciones conocidas |
| **Metropolis** | solo tienes el núcleo |
| **los dos** | unas condicionales son conocidas y otras no: Metropolis dentro de Gibbs |

### 12. Velocidad de la luz con Gibbs

> **Enunciado** (diapositivas del capítulo 3, Ejemplo 15; resuelto aquí con otro método)
>
> Se tienen $n=64$ mediciones con distribución $\mathcal N(\mu,\sigma^2)$, $\bar y=27.75$ y $s^2=25.841$, con priori no informativa $f(\mu,\sigma^2)\propto\sigma^{-2}$. Obtener con **Gibbs** los intervalos centrales del 95 % para $\mu$, $\sigma^2$ y una nueva observación.

:::dist
Fundamental @ N @ y_i\mid\mu,\sigma^2 @ \mu @ \sigma^2
= Posterior conjunta (diapositiva del capítulo 3) @ \begin{gathered}\po{f(\mu,\sigma^2\mid\y)\propto\sigma^{-n-2}}\\\po{\times\exp\left\{-\frac{(n-1)s^2+n(\mu-\bar y)^2}{2\sigma^2}\right\}}\end{gathered}
Para reconocer la segunda condicional @ GI @ \sigma^2 @ \alpha @ \beta
~ Es del capítulo 3: el profesor no usa Gibbs. Su código da los intervalos exactos, y sirve para comprobar.
:::

> **💡 Pistas**
>
> - Para $\mu$: tacha lo que solo tenga $\sigma^2$.
> - Para $\sigma^2$: aquí $(n-1)s^2+n(\mu-\bar y)^2$ es un número, porque $\mu$ está fijo. También es $\sum(y_i-\mu)^2$.
> - Para la predictiva, simula una $\tilde y$ con cada par $(\mu,\sigma^2)$.

**Solución**

**Variable:** $y$: medición de la velocidad de la luz, $\underline y=(y_1,\dots,y_{64})$. **Dominio:** $y\in\mathbb R$

:::paso p Paso 1. Condicional de $\mu$
? $f(\mu\mid\sigma^2,\y)$, con $\sigma^2$ fijo.
+ De la conjunta, tachamos lo que no tiene $\mu$: $\sigma^{-n-2}$ y $(n-1)s^2$
$$\po{f(\mu\mid\sigma^2,\y)\propto\exp\left\{-\frac{n(\mu-\bar y)^2}{2\sigma^2}\right\}}$$
+ Es el núcleo de una normal con varianza $\frac{\sigma^2}n$
$$\boxed{\po{\mu\mid\sigma^2,\y\sim\mathcal N\left(\bar y,\,\tfrac{\sigma^2}n\right)}}$$
:::

:::paso p Paso 2. Condicional de $\sigma^2$
? $f(\sigma^2\mid\mu,\y)$, con $\mu$ fijo.
+ Todo tiene $\sigma^2$. Escribimos $\sigma^{-n-2}=(\sigma^2)^{-(\frac n2+1)}$ y juntamos la suma de cuadrados
$$(n-1)s^2+n(\mu-\bar y)^2=\sum_{i=1}^n(y_i-\mu)^2$$
+ Queda
$$\po{f(\sigma^2\mid\mu,\y)\propto(\sigma^2)^{-(\frac n2+1)}\exp\left\{-\frac{\frac12\sum(y_i-\mu)^2}{\sigma^2}\right\}}$$
+ Es el núcleo de una gamma inversa
$$\boxed{\po{\sigma^2\mid\mu,\y\sim\mathcal{GI}\left(\tfrac n2,\,\tfrac12\textstyle\sum(y_i-\mu)^2\right)}}$$
:::

:::paso r Paso 3. Alternar las dos
? 10 000 pasos desde un inicio malo a propósito: $\mu=0$ y $\sigma^2=100$.

```r
y <- c(28, 29, 24, 37, 36, 26, 29, 26, 22, 20, 25, 23, 32, 27, 33, 24,
       36, 28, 27, 32, 28, 24, 21, 32, 26, 27, 24, 29, 34, 25, 36, 30,
       28, 39, 16, 30, 28, 32, 27, 28, 23, 27, 23, 25, 36, 31, 24, 16,
       29, 21, 26, 27, 25, 40, 31, 28, 30, 26, 32, 19, 29, 22, 33, 25)
n <- length(y)
y.mean <- mean(y)
s2 <- var(y)
RNGkind(sample.kind = "Rejection")
set.seed(500)
N <- 10000
mu <- sigma2 <- numeric(N)
mu[1] <- 0
sigma2[1] <- 100
for (i in 2:N){
  mu[i] <- rnorm(1, y.mean, sqrt(sigma2[i - 1]/n))
  sigma2[i] <- 1/rgamma(1, n/2, sum((y - mu[i])^2)/2)   # gamma inversa: 1/gamma
}
round(cbind(mu, sigma2)[1:4, ], 2)
usar <- 101:N                                           # se descarta el inicio
nueva <- rnorm(length(usar), mu[usar], sqrt(sigma2[usar]))
gibbs <- rbind(mu = quantile(mu[usar], c(0.025, 0.975)),
               sigma2 = quantile(sigma2[usar], c(0.025, 0.975)),
               nueva = quantile(nueva, c(0.025, 0.975)))
round(gibbs, 2)
#>         mu sigma2
#> [1,]  0.00 100.00
#> [2,] 28.96  19.79
#> [3,] 28.24  25.95
#> [4,] 28.35  29.13
#>         2.5% 97.5%
#> mu     26.44 29.00
#> sigma2 18.72 38.20
#> nueva  17.36 38.04
```
```python
import numpy as np
from scipy import stats
y = np.array([28, 29, 24, 37, 36, 26, 29, 26, 22, 20, 25, 23, 32, 27, 33, 24,
              36, 28, 27, 32, 28, 24, 21, 32, 26, 27, 24, 29, 34, 25, 36, 30,
              28, 39, 16, 30, 28, 32, 27, 28, 23, 27, 23, 25, 36, 31, 24, 16,
              29, 21, 26, 27, 25, 40, 31, 28, 30, 26, 32, 19, 29, 22, 33, 25])
n = len(y); y_mean = y.mean(); s2 = y.var(ddof=1)
rng = np.random.default_rng(500)
N = 10000
mu, sigma2 = np.zeros(N), np.full(N, 100.0)
for i in range(1, N):
    mu[i] = rng.normal(y_mean, np.sqrt(sigma2[i - 1]/n))
    sigma2[i] = ((y - mu[i])**2).sum()/2/rng.gamma(n/2)          # gamma inversa: 1/gamma
print(np.column_stack([mu, sigma2])[:4].round(2))
mu, sigma2 = mu[100:], sigma2[100:]                               # se descarta el inicio
c = [0.025, 0.975]
for nombre, v in [('mu', mu), ('sigma2', sigma2), ('nueva', rng.normal(mu, np.sqrt(sigma2)))]:
    print(nombre, np.quantile(v, c).round(2))
#> [[  0.   100.  ]
#>  [ 28.62  31.01]
#>  [ 28.19  18.68]
#>  [ 27.13  24.47]]
#> mu [26.47 29.04]
#> sigma2 [18.79 37.97]
#> nueva [17.64 38.08]
```
+ En un solo paso, $\mu$ salta de 0 a 28.96
:::

:::paso r Paso 4. Comparar con los intervalos exactos
? los del código del profesor.

```r
exacto <- rbind(mu = y.mean + c(-1, 1)*qt(0.975, df = n - 1)*sqrt(s2/n),
                sigma2 = (n - 1)*s2/qchisq(c(0.975, 0.025), n - 1),
                nueva = y.mean + c(-1, 1)*qt(0.975, df = n - 1)*sqrt((1 + 1/n)*s2))
round(exacto, 2)
#>         [,1]  [,2]
#> mu     26.48 29.02
#> sigma2 18.75 37.90
#> nueva  17.51 37.99
```
```python
print('mu    ', stats.t.ppf(c, n - 1, y_mean, np.sqrt(s2/n)).round(2))
print('sigma2', stats.invgamma.ppf(c, (n - 1)/2, scale=(n - 1)*s2/2).round(2))
print('nueva ', stats.t.ppf(c, n - 1, y_mean, np.sqrt((1 + 1/n)*s2)).round(2))
#> mu     [26.48 29.02]
#> sigma2 [18.75 37.9 ]
#> nueva  [17.51 37.99]
```
$$\boxed{\begin{gathered}\mu:\;(26.44,\,29.00)\\\sigma^2:\;(18.72,\,38.20)\\\tilde y:\;(17.36,\,38.04)\end{gathered}}$$
+ Coinciden, salvo el error de simulación
:::

**¿Entonces para qué Gibbs aquí?** Para nada: el capítulo 3 ya da la respuesta exacta. Se usa para **comprobar que el método funciona** donde se conoce el resultado. Hace falta de verdad cuando no hay fórmula, por ejemplo si las prioris de $\mu$ y $\sigma^2$ son independientes. Ese caso está resuelto en el material extra: «Media y varianza independientes a priori».

## Ejercicios

### 13. Tres saltos para una moneda

> **Enunciado** (📖 adaptado de [Kruschke, 2015](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA189), ejercicio 7.1, p. 189)
>
> Con priori uniforme para $\theta$ y 14 caras en 20 lanzamientos, correr Metropolis con 50 000 pasos desde $\theta=0.01$ y propuesta normal de desviación 0.02, 0.2 y 2. Comparar las tres cadenas y su tamaño efectivo.

> **Continuación** (📖 adaptado de [Kruschke, 2015](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA190), ejercicio 7.2, p. 190): para cada cadena, hallar la correlación entre valores separados por 10 pasos. Con desviación 2, ¿por qué en el gráfico de $\theta^{(j)}$ contra $\theta^{(j+10)}$ aparece una línea densa en la diagonal?

:::dist
Fundamental @ BI @ y\mid\theta @ 20 @ \theta
A priori @ U @ \theta @ 0 @ 1
= Metropolis @ \begin{gathered}R=\frac{f(\theta^*\mid\y)}{f(\theta^{(j-1)}\mid\y)}\\\text{se acepta si }u<R\end{gathered}
:::

> **💡 Pistas**
>
> - Aquí la posterior exacta se conoce: sirve para juzgar a las tres.
> - Para la continuación, piensa qué pasa si la cadena rechaza 10 veces seguidas.

**Solución**

:::paso p Paso 1. Posterior
? priori constante, así que solo queda la verosimilitud.
$$\po{f(\theta\mid y)\propto\theta^{14}(1-\theta)^6}$$
+ Es el núcleo de una beta
$$\boxed{\po{\theta\mid y\sim\mathcal{BE}(15,\,7)}}$$
:::

:::paso r Paso 2. Correr las tres
? aceptación, tamaño efectivo y correlación a 10 pasos.

```r
nucleo <- function(theta) if (theta <= 0 | theta >= 1) 0 else theta^14*(1 - theta)^6
metropolis <- function(nucleo, inicio, N, s){
  theta <- numeric(N)
  theta[1] <- inicio
  for (i in 2:N){
    propuesta <- rnorm(1, theta[i - 1], s)
    R <- nucleo(propuesta)/nucleo(theta[i - 1])
    theta[i] <- if (runif(1) < R) propuesta else theta[i - 1]
  }
  theta
}
ESS <- function(x){
  r <- acf(x, lag.max = 2000, plot = FALSE)$acf[-1]
  fin <- which(r < 0.05)[1]
  length(x)/(1 + 2*sum(r[seq_len(fin - 1)]))
}
N <- 50000
res <- sapply(c(0.02, 0.2, 2), function(s){
  set.seed(500)
  x <- metropolis(nucleo, 0.01, N, s)
  c(salto = s, acepta = mean(diff(x) != 0), ESS = ESS(x),
    cor10 = cor(x[1:(N - 10)], x[11:N]), pegada10 = mean(x[1:(N - 10)] == x[11:N]),
    quantile(x, c(0.025, 0.5, 0.975)))
})
round(res, 3)
round(qbeta(c(0.025, 0.5, 0.975), 15, 7), 3)    # exacto
#>             [,1]      [,2]     [,3]
#> salto      0.020     0.200    2.000
#> acepta     0.934     0.492    0.062
#> ESS      468.671 11057.921 1992.418
#> cor10      0.839     0.024    0.446
#> pegada10   0.000     0.001    0.529
#> 2.5%       0.466     0.479    0.476
#> 50%        0.687     0.687    0.684
#> 97.5%      0.859     0.854    0.849
#> [1] 0.478 0.687 0.854
```
```python
import numpy as np
from scipy import stats
nucleo = lambda t: t**14*(1 - t)**6 if 0 < t < 1 else 0
def metropolis(nucleo, inicio, N, s, rng):
    theta = np.empty(N); t = theta[0] = inicio; f = nucleo(t)
    salto = rng.normal(0, s, N); u = rng.uniform(size=N)
    for i in range(1, N):
        q = t + salto[i]; fq = nucleo(q)
        if u[i] < fq/f: t, f = q, fq
        theta[i] = t                             # si no se acepta, se repite el actual
    return theta
def ESS(x):
    x = x - x.mean(); n = len(x)
    f = np.fft.rfft(x, 2*n); r = np.fft.irfft(f*f.conj())[:n]; r = r[1:5001]/r[0]   # autocorrelaciones
    fin = (r < 0.05).argmax()                    # se suma hasta que la correlación casi se acaba
    return n/(1 + 2*r[:fin].sum())
print('salto, acepta, ESS, cor10, pegada10, cuantiles')
for s in [0.02, 0.2, 2]:
    x = metropolis(nucleo, 0.01, 50000, s, np.random.default_rng(500))
    print(s, (np.diff(x) != 0).mean().round(3), ESS(x).round(1), np.corrcoef(x[:-10], x[10:])[0, 1].round(3),
          (x[:-10] == x[10:]).mean().round(3), np.quantile(x, [0.025, 0.5, 0.975]).round(3))
print(stats.beta.ppf([0.025, 0.5, 0.975], 15, 7).round(3))    # exacto
#> salto, acepta, ESS, cor10, pegada10, cuantiles
#> 0.02 0.936 453.4 0.835 0.0 [0.474 0.682 0.847]
#> 0.2 0.496 11731.9 -0.008 0.001 [0.477 0.687 0.854]
#> 2 0.061 1810.1 0.456 0.529 [0.484 0.688 0.858]
#> [0.478 0.687 0.854]
```
:::

:::paso n Paso 3. Qué se ve
? comparar.
+ **0.02:** acepta 93 %, pero la correlación a 10 pasos sigue en 0.84. Sus 50 000 valores valen 469
+ **0.2:** acepta 49 % y vale 11058. Es la mejor
+ **2:** acepta 6 %, porque casi siempre propone fuera de $(0,1)$. Vale 1992
+ Kruschke obtiene 468.9, 11 723.9 y 2113.4 ([Kruschke, p. 159](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA159)): son simulaciones distintas y la misma conclusión
:::

:::paso n Continuación. La línea en la diagonal
? puntos con $\theta^{(j)}=\theta^{(j+10)}$.
+ Con desviación 2 se rechaza 94 % de las veces, y al rechazar se repite el valor
+ La cadena queda en el mismo valor después de 10 pasos el 53 % de las veces. Esos puntos caen justo en la diagonal
:::

**Qué significa:** las tres llegan a la misma posterior. La diferencia es cuánto hay que esperar. Con pocos pasos, la primera daría un mal resultado.

### 14. Tres modos: cuando todo parece bien y está mal

> **Enunciado** (📖 adaptado de [Kruschke, 2015](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA190), ejercicio 7.3, p. 190)
>
> Una priori para la probabilidad de cara da más peso a 0, 0.5 y 1: $f(\theta)=\frac{(\cos4\pi\theta+1)^2}{1.5}$. Se observan dos caras y un sello. Correr Metropolis con: **a.** salto 0.2; **b.** salto 0.02; **c.** salto 0.02, empezando en 0.99. Explicar qué falló y cómo se podría descubrir sin saber la respuesta.

:::dist
Fundamental @ B @ y_i\mid\theta @ \theta
= A priori, la del enunciado @ \begin{gathered}\ap{f(\theta)=\frac{(\cos4\pi\theta+1)^2}{1.5}}\\\ap{0\le\theta\le1}\end{gathered}
:::

> **💡 Pistas**
>
> - Entre los modos, en 0.25 y 0.75, la priori vale 0.
> - ¿Puede un salto de 0.02 cruzar esa zona?

**Solución**

:::paso p Paso 1. Posterior
? verosimilitud × priori.
$$\boxed{\begin{gathered}\po{f(\theta\mid\y)\propto\theta^2(1-\theta)\,(\cos4\pi\theta+1)^2}\\\po{0\le\theta\le1}\end{gathered}}$$
+ No es una distribución conocida, pero con un solo parámetro se puede integrar. Eso da la respuesta correcta para comparar
:::

:::paso r Paso 2. Las tres cadenas
? qué parte del tiempo pasa cada una en cada modo.

```r
nucleo <- function(theta){
  if (theta < 0 | theta > 1) return(0)
  theta^2*(1 - theta)*(cos(4*pi*theta) + 1)^2
}
metropolis <- function(nucleo, inicio, N, s){
  theta <- numeric(N)
  theta[1] <- inicio
  for (i in 2:N){
    propuesta <- rnorm(1, theta[i - 1], s)
    R <- nucleo(propuesta)/nucleo(theta[i - 1])
    theta[i] <- if (runif(1) < R) propuesta else theta[i - 1]
  }
  theta
}
zonas <- function(x) c(cerca_0 = mean(x < 0.25), medio = mean(x >= 0.25 & x <= 0.75), cerca_1 = mean(x > 0.75))
corre <- function(inicio, s){ set.seed(500); zonas(metropolis(nucleo, inicio, 50000, s)) }
area <- function(a, b) integrate(Vectorize(nucleo), a, b)$value
exacto <- c(area(0, 0.25), area(0.25, 0.75), area(0.75, 1))/area(0, 1)
r <- rbind(exacto = exacto, a = corre(0.5, 0.2), b = corre(0.5, 0.02), c = corre(0.99, 0.02))
colnames(r) <- c("cerca_0", "medio", "cerca_1")
round(r, 3)
#>        cerca_0 medio cerca_1
#> exacto   0.015 0.824   0.161
#> a        0.013 0.819   0.168
#> b        0.000 1.000   0.000
#> c        0.000 0.000   1.000
```
```python
from math import cos, pi
import numpy as np
from scipy.integrate import quad
nucleo = lambda t: t**2*(1 - t)*(cos(4*pi*t) + 1)**2 if 0 <= t <= 1 else 0
def metropolis(nucleo, inicio, N, s, rng):
    theta = np.empty(N); t = theta[0] = inicio; f = nucleo(t)
    salto = rng.normal(0, s, N); u = rng.uniform(size=N)
    for i in range(1, N):
        q = t + salto[i]; fq = nucleo(q)
        if u[i] < fq/f: t, f = q, fq
        theta[i] = t                             # si no se acepta, se repite el actual
    return theta
zonas = lambda x: np.array([(x < 0.25).mean(), ((x >= 0.25) & (x <= 0.75)).mean(), (x > 0.75).mean()]).round(3)
area = np.array([quad(nucleo, a, b)[0] for a, b in [(0, 0.25), (0.25, 0.75), (0.75, 1)]])
print('exacto', (area/area.sum()).round(3))                  # cerca de 0, medio, cerca de 1
for nombre, inicio, s in [('a', 0.5, 0.2), ('b', 0.5, 0.02), ('c', 0.99, 0.02)]:
    print(nombre, zonas(metropolis(nucleo, inicio, 50000, s, np.random.default_rng(500))))
#> exacto [0.015 0.824 0.161]
#> a [0.016 0.827 0.157]
#> b [0. 1. 0.]
#> c [0. 0. 1.]
```
:::

:::paso n Paso 3. Qué falló
? comparar con el valor exacto.
+ **a.** El salto 0.2 cruza de un modo a otro y acierta
+ **b.** El salto 0.02 se quedó en el centro. Dice que $\theta$ cerca de 1 es casi imposible, cuando tiene 16 %
+ **c.** Es la misma posterior y el mismo salto, pero con otro inicio. Dice lo contrario: todo cerca de 1
:::

:::paso n Paso 4. Cómo descubrirlo
? sin conocer la respuesta exacta.
+ La cadena **b** sola se ve perfecta: su traza es estable y no tiene tendencia
+ Al ponerla junto a la **c** se nota de inmediato: no comparten ni un valor, y $\hat R$ entre las dos sale 5.02
+ Por eso se empieza **desde lugares alejados**. Si las cuatro cadenas empiezan en 0.5, coinciden y están mal
:::

**Qué significa:** en teoría la cadena llega a toda la posterior. En la práctica puede tardar más de lo que estás dispuesto a esperar. Ninguna revisión garantiza que no exista un modo que nadie visitó.

### 15. ¿Cuánto vale una cadena?

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=302), ejercicio 11.6, p. 292)
>
> **a.** Demostrar la fórmula de la varianza del promedio de $N$ simulaciones correlacionadas. **b.** Programar una cadena y graficar su tamaño efectivo a medida que avanza: ¿es estable?, ¿crece como uno espera?

:::dist
= Varianza de una suma @ Var\Big(\sum_iX_i\Big)=\sum_i\sum_jCov(X_i,X_j)
= Correlación a $t$ pasos @ \rho_t=\frac{Cov(\theta^{(j)},\theta^{(j+t)})}{Var(\theta)}
:::

> **💡 Pistas**
>
> - Todas las simulaciones tienen la misma varianza $V$, y la correlación solo depende de la distancia $t$.
> - ¿Cuántos pares de valores hay a distancia $t$?

**Solución**

:::paso n Paso 1. Escribir la varianza
? $Var(\bar\theta)$, con $V=Var(\theta\mid\y)$.
+ Con la varianza de una suma
$$Var(\bar\theta)=\frac1{N^2}\sum_{i=1}^N\sum_{j=1}^NCov(\theta^{(i)},\theta^{(j)})$$
+ Los $N$ términos con $i=j$ valen $V$. A distancia $t$ hay $N-t$ pares, contados dos veces, y cada uno vale $V\rho_t$
$$Var(\bar\theta)=\frac1{N^2}\left[NV+2\sum_{t=1}^{N-1}(N-t)V\rho_t\right]$$
:::

:::paso n Paso 2. Simplificar
? sacar $\frac VN$.
$$Var(\bar\theta)=\frac VN\left[1+2\sum_{t=1}^{N-1}\left(1-\frac tN\right)\rho_t\right]$$
+ Con $N$ grande, $\frac tN\to0$ para las distancias donde $\rho_t$ todavía importa
$$\boxed{N\,Var(\bar\theta)\to V\left[1+2\sum_{t=1}^\infty\rho_t\right]}$$
+ Con valores independientes sería $\frac V{ESS}$. Igualamos las dos y despejamos
$$\boxed{ESS=\frac N{1+2\sum_{t=1}^\infty\rho_t}}$$
+ Si todas las $\rho_t$ son 0, $ESS=N$: es el error estándar del profesor
:::

:::paso r Paso 3. Verlo crecer
? la cadena del Ejemplo 25 con salto 0.8.

```r
nucleo <- function(theta) if (theta <= 0) 0 else (theta^3)*exp(-5*theta - (theta^2)/8)
ESS <- function(x){
  r <- acf(x, lag.max = min(2000, length(x) - 1), plot = FALSE)$acf[-1]
  fin <- which(r < 0.05)[1]
  length(x)/(1 + 2*sum(r[seq_len(fin - 1)]))
}
set.seed(500)
theta <- numeric(20000)
theta[1] <- 1
for (i in 2:20000){
  propuesta <- rnorm(1, theta[i - 1], 0.8)
  theta[i] <- if (runif(1) < nucleo(propuesta)/nucleo(theta[i - 1])) propuesta else theta[i - 1]
}
pasos <- c(100, 500, 1000, 5000, 10000, 20000)
e <- sapply(pasos, function(m) ESS(theta[1:m]))
round(rbind(pasos, ESS = e, porcentaje = 100*e/pasos))
#>            [,1] [,2] [,3] [,4]  [,5]  [,6]
#> pasos       100  500 1000 5000 10000 20000
#> ESS          28  112  182 1091  2000  3522
#> porcentaje   28   22   18   22    20    18
```
```python
from math import exp
import numpy as np
nucleo = lambda t: t**3*exp(-5*t - t**2/8) if t > 0 else 0   # solo el núcleo, sin k
def metropolis(nucleo, inicio, N, s, rng):
    theta = np.empty(N); t = theta[0] = inicio; f = nucleo(t)
    salto = rng.normal(0, s, N); u = rng.uniform(size=N)
    for i in range(1, N):
        q = t + salto[i]; fq = nucleo(q)
        if u[i] < fq/f: t, f = q, fq
        theta[i] = t                             # si no se acepta, se repite el actual
    return theta
def ESS(x):
    x = x - x.mean(); n = len(x)
    f = np.fft.rfft(x, 2*n); r = np.fft.irfft(f*f.conj())[:n]; r = r[1:5001]/r[0]   # autocorrelaciones
    fin = (r < 0.05).argmax()                    # se suma hasta que la correlación casi se acaba
    return n/(1 + 2*r[:fin].sum())
theta = metropolis(nucleo, 1, 20000, 0.8, np.random.default_rng(500))
for m in [100, 500, 1000, 5000, 10000, 20000]:
    e = ESS(theta[:m]); print(m, e.round(), (100*e/m).round())   # pasos, ESS, porcentaje
#> 100 24.0 24.0
#> 500 115.0 23.0
#> 1000 217.0 22.0
#> 5000 1001.0 20.0
#> 10000 2112.0 21.0
#> 20000 4000.0 20.0
```
+ Crece casi en proporción a los pasos: cada valor de esta cadena vale cerca de 0.2 de uno independiente
+ Con pocos pasos el porcentaje se mueve más, porque las correlaciones también se estiman con pocos datos
:::

### 16. Metropolis con cinco parámetros: la regresión del Ejemplo 21

> **Enunciado** (📖 adaptado de [Lynch, 2007](https://books.google.com/books?id=JN0rPpEpw3IC&pg=PA192), ejercicio 7.2, p. 192)
>
> Programar Metropolis-Hastings para una regresión lineal, moviendo todos los parámetros a la vez. ¿Qué tan difícil es hallar una propuesta con aceptación razonable? ¿Qué estrategias hay?

**(añadido)** Se usan los datos del Ejemplo 21 del profesor: 21 departamentos, con precio según área, distancia y antigüedad. Así se conoce la respuesta exacta.

:::dist
Fundamental @ N @ y_i\mid\underline\beta,\sigma^2 @ \underline x_i'\underline\beta @ \sigma^2
= A priori no informativa @ \ap{f(\underline\beta,\sigma^2)\propto\frac1{\sigma^2}}
:::

> **💡 Pistas**
>
> - $\sigma^2$ solo puede ser positiva. Trabaja con $\lambda=\log\sigma$, que puede ser cualquier número, y no olvides el cambio de variable.
> - Usa logaritmos: $\log u<\log f(\theta^*)-\log f(\theta)$.
> - Los coeficientes tienen escalas muy distintas y están correlacionados. `vcov(modelo)` lo sabe.

**Solución**

:::paso p Paso 1. Posterior
? verosimilitud × priori, con $\lambda=\log\sigma$.
+ Con $SC(\underline\beta)=\sum(y_i-\underline x_i'\underline\beta)^2$
$$\po{f(\underline\beta,\sigma^2\mid\y)\propto(\sigma^2)^{-\frac n2-1}\exp\left\{-\frac{SC(\underline\beta)}{2\sigma^2}\right\}}$$
+ Cambio de variable: $\sigma^2=e^{2\lambda}$ y $\left|\frac{d\sigma^2}{d\lambda}\right|=2e^{2\lambda}$. Ese factor se cancela con el $\frac1{\sigma^2}$ de la priori
$$\boxed{\begin{gathered}\po{\log f(\underline\beta,\lambda\mid\y)=c-n\lambda}\\\po{-\tfrac12e^{-2\lambda}SC(\underline\beta)}\end{gathered}}$$
:::

:::paso r Paso 2. Tres propuestas
? la misma cadena de 20 000 pasos, con tres formas de saltar.
+ **Igual para todos:** el mismo salto, 0.5, en los cinco parámetros
+ **A escala:** cada uno con su error estándar, por $2.4/\sqrt5$
+ **Con forma:** además, con las correlaciones de `vcov(modelo)`

```r
# AlfaroSolano <- read.table("AlfaroSolano.txt", header = TRUE)
modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
X <- modelo$x
y <- modelo$y
n <- nrow(X)
logpost <- function(v) -n*v[5] - sum((y - X %*% v[1:4])^2)/(2*exp(2*v[5]))
metropolis <- function(inicio, N, L){            # L da la forma y el tamaño del salto
  sal <- matrix(NA, N, length(inicio))
  sal[1, ] <- inicio
  l <- logpost(inicio)
  for (i in 2:N){
    propuesta <- sal[i - 1, ] + drop(L %*% rnorm(length(inicio)))
    lp <- logpost(propuesta)
    if (log(runif(1)) < lp - l) { sal[i, ] <- propuesta; l <- lp } else sal[i, ] <- sal[i - 1, ]
  }
  sal
}
ESS <- function(x){
  r <- acf(x, lag.max = 5000, plot = FALSE)$acf[-1]
  fin <- which(r < 0.05)[1]
  if (is.na(fin)) fin <- length(r) + 1
  length(x)/(1 + 2*sum(r[seq_len(fin - 1)]))
}
V <- diag(5)/(2*n)                               # varianza aproximada de log(sigma): 1/(2n)
V[1:4, 1:4] <- vcov(modelo)
c5 <- 2.4/sqrt(5)
saltos <- list(igual = 0.5*diag(5), escala = c5*diag(sqrt(diag(V))), forma = c5*t(chol(V)))
inicio <- c(coef(modelo), log(summary(modelo)$sigma))
cad <- lapply(saltos, function(L){ set.seed(500); metropolis(inicio, 20000, L) })
tabla <- sapply(cad, function(m) c(acepta = 100*mean(diff(m[, 1]) != 0), apply(m[, 1:4], 2, ESS)))
rownames(tabla)[2:5] <- paste("ESS", colnames(X))
round(tabla, 1)
#>                 igual escala  forma
#> acepta            1.1    7.3   29.4
#> ESS (Intercept)  11.8  141.4 1355.4
#> ESS Area         18.6  141.5 1189.1
#> ESS Distancia     7.7  280.1 1200.5
#> ESS Antiguedad    7.6  132.9 1305.9
```
```python
import numpy as np
from scipy import stats
import pandas as pd
d = pd.read_csv('../05-regresion/AlfaroSolano.txt', sep=r'\s+')
y = d['Precio'].to_numpy(); nombres = ['Area', 'Distancia', 'Antiguedad']
X = np.column_stack([np.ones(len(d)), d[nombres]]); n = len(y)
V0 = np.linalg.inv(X.T @ X); b = V0 @ X.T @ y; s2 = ((y - X @ b)**2).sum()/(n - 4)
logpost = lambda v: -n*v[4] - ((y - X @ v[:4])**2).sum()/(2*np.exp(2*v[4]))
def metropolis(inicio, N, L, rng):               # L da la forma y el tamaño del salto
    sal = np.empty((N, 5)); v = sal[0] = inicio; l = logpost(v)
    saltos = rng.standard_normal((N, 5)) @ L.T; lu = np.log(rng.uniform(size=N))
    for i in range(1, N):
        q = v + saltos[i]; lq = logpost(q)
        if lu[i] < lq - l: v, l = q, lq
        sal[i] = v
    return sal
def ESS(x):
    x = x - x.mean(); n = len(x)
    f = np.fft.rfft(x, 2*n); r = np.fft.irfft(f*f.conj())[:n]; r = r[1:5001]/r[0]   # autocorrelaciones
    fin = (r < 0.05).argmax()                    # se suma hasta que la correlación casi se acaba
    fin = fin if r[fin] < 0.05 else len(r)
    return n/(1 + 2*r[:fin].sum())
V = np.eye(5)/(2*n)                              # varianza aproximada de log(sigma): 1/(2n)
V[:4, :4] = s2*V0
c5 = 2.4/np.sqrt(5)
saltos = {'igual': 0.5*np.eye(5), 'escala': c5*np.diag(np.sqrt(np.diag(V))), 'forma': c5*np.linalg.cholesky(V)}
inicio = np.append(b, np.log(np.sqrt(s2)))
cad = {k: metropolis(inicio, 20000, L, np.random.default_rng(500)) for k, L in saltos.items()}
for k, m in cad.items():                         # % aceptado y ESS de los cuatro coeficientes
    print(k, (100*(np.diff(m[:, 0]) != 0).mean()).round(1), *[ESS(m[:, j]).round(1) for j in range(4)])
#> igual 1.3 4.6 14.9 6.8 11.7
#> escala 7.8 98.2 108.3 245.7 110.2
#> forma 29.7 998.7 1205.1 992.5 1053.9
```
:::

:::paso n Paso 3. Respuesta
? ¿qué tan difícil es, y qué ayuda?
+ **Igual para todos** acepta 1.1 %. Un salto de 0.5 es enorme para el coeficiente del área, cuyo error estándar es 0.03, y chico para el intercepto, donde es 16.8
+ **A escala** mejora, pero el intercepto y la antigüedad tienen correlación −0.85. Saltar por separado propone combinaciones poco creíbles
+ **Con forma** acepta 29 % y su tamaño efectivo es el mayor en los cuatro coeficientes
:::

:::paso r Paso 4. Comprobar
? con la respuesta exacta: con esta priori, el intervalo posterior de cada coeficiente es el de la t.

```r
q <- t(apply(cad$forma[, 2:4], 2, quantile, c(0.025, 0.975)))
r <- cbind(q, confint(modelo)[2:4, ])
dimnames(r) <- list(colnames(X)[2:4], c("MCMC 2.5", "MCMC 97.5", "exacto 2.5", "exacto 97.5"))
round(r, 2)
#>            MCMC 2.5 MCMC 97.5 exacto 2.5 exacto 97.5
#> Area           0.21      0.35       0.21        0.35
#> Distancia     -1.81      3.70      -1.91        3.74
#> Antiguedad    -6.39     -0.37      -6.53       -0.22
```
```python
c = [0.025, 0.975]
for j, nombre in enumerate(nombres, 1):          # con MCMC, exacto
    print(nombre, np.quantile(cad['forma'][:, j], c).round(2), stats.t.ppf(c, n - 4, b[j], np.sqrt(s2*V0[j, j])).round(2))
#> Area [0.22 0.36] [0.21 0.35]
#> Distancia [-1.87  3.92] [-1.91  3.74]
#> Antiguedad [-6.51 -0.15] [-6.53 -0.22]
```
:::

**Qué significa:** la dificultad no está en el algoritmo, sino en la propuesta. **Estrategias:** poner los parámetros en una escala sin límites (como $\log\sigma$), usar un ajuste rápido para copiar la forma de la posterior, y centrar las variables para bajar la correlación. Eso, hecho solo, es buena parte de lo que resuelven programas como Stan.

### 17. Más ejercicios ya resueltos

Están en los [ejercicios de libros del capítulo 6](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-06-computacionales.html):

| Practica | Ejercicio | Libro |
|---|---|---|
| Cadenas | Una cadena de Markov con dos estados | [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 9.2 |
| Teoría | Por qué Metropolis-Hastings llega a la posterior | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf), 11.1 |
| Metropolis | Bioensayo con Metropolis | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf), 11.2 |
| Metropolis | Ligamiento genético, de tres formas | [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 9.3, 9.8 y 9.12 |
| Gibbs | Media y varianza independientes a priori | [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 9.5 y 9.10 |
| Gibbs | Gibbs con el número de ensayos desconocido | [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 9.9 |
| Gibbs | Seis máquinas: separar, juntar o un punto medio | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf), 11.3 |

## Para cerrar

### 18. Resumen y qué sigue

| Si… | Usa |
|---|---|
| la posterior es conocida (`rbeta`, `rgamma`…) | Monte Carlo directo: valores independientes |
| tiene un parámetro y encuentras una $g$ que cubra | muestreo de rechazo |
| solo tienes el núcleo | Metropolis |
| hay varios parámetros con condicionales conocidas | Gibbs |

**Lista antes de informar un resultado:**

1. Corrí varias cadenas desde inicios alejados.
2. Descarté el calentamiento.
3. Miré las trazas y $\hat R$.
4. Calculé el tamaño efectivo y el error de simulación.
5. Si se puede, comprobé el programa en un caso con respuesta conocida.

**MCMC no arregla un mal modelo.** Una simulación perfecta de una posterior mal planteada sigue siendo una mala respuesta.

**Qué sigue:** JAGS (tema 6.4 del [mapa](https://github.com/giankuway-ai/estadistica-bayesiana/blob/main/material/mas-alla/README.md)). Escribes el modelo y el programa elige cómo simularlo. Después, los modelos jerárquicos (3.4), donde esto se vuelve indispensable.

### 19. Libros y papers citados

Los enunciados de los ejercicios son adaptaciones en español. Las soluciones se escribieron con las etapas del curso y se comprobaron en R.

- **[Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ), 2015.** *Doing Bayesian Data Analysis*, 2.ª ed. Capítulo 7, desde la p. 143: la explicación más tranquila de Metropolis y Gibbs.
- **[Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf) y otros, 2014.** *Bayesian Data Analysis*, 3.ª ed. Capítulo 11, desde la p. 275, y sección 12.2, p. 295: más breve y formal.
- **[Lynch](https://books.google.com/books?id=JN0rPpEpw3IC), 2007.** *Introduction to Applied Bayesian Statistics and Estimation for Social Scientists*. Capítulos 4 a 6: programar Gibbs y Metropolis a mano.
- **[Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 2012.** *Bayesian Statistics: An Introduction*, 4.ª ed. Capítulo 9.
- **Vehtari y otros, 2021.** [*Rank-normalization, folding, and localization: An improved R-hat*](https://arxiv.org/abs/1903.08008). *Bayesian Analysis*. De aquí salen los límites de 1.01 y 400.

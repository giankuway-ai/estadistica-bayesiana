# Libros · Capítulo 1: Introducción

## Cómo usar este complemento

### 1. Qué trae y de dónde sale

Los ejercicios del capítulo 1 de dos libros, con los enunciados reescritos y resueltos con las etapas del profesor:

- **Gelman:** ejercicios 1.2 a 1.9.
- **Lee:** ejercicios 1 a 19 del capítulo 1.

El 1.1 de Gelman no está porque es la pregunta 3 de la práctica dirigida (mezcla de dos normales).

**Por dónde empezar.** Las tres primeras partes son Bayes y se parecen a la práctica. La última es repaso de probabilidad: úsala cuando un paso de una demostración no te salga.

| Si quieres practicar | Ve a |
|---|---|
| Bayes con pocas causas | gemelos, las tres cajas |
| Usar la posterior como priori | ratón negro, color de ojos |
| Marginal con sumatoria | conteo incompleto, suma de Poisson |
| De dónde sale un resultado conocido | repaso de probabilidad |

Lo que no está en el libro lleva la marca **(añadido)**. Cada solución se comparó con el solucionario cuando existe; si no coincide, se avisa con ⚠️.

## Bayes con causas discretas

### 2. Gemelos: ¿idénticos o mellizos?

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=38), ejercicio 1.6, p. 28)
>
> De cada 300 partos, 1 es de gemelos idénticos; de cada 125, 1 es de mellizos. Un hombre tuvo un hermano varón nacido en el mismo parto. Cada sexo tiene probabilidad 1/2. ¿Cuál es la probabilidad de que fueran idénticos?

:::dist
= Teorema de Bayes @ \po{\Pr(A_j\mid B)}=\frac{\fu{\Pr(B\mid A_j)}\,\ap{\Pr(A_j)}}{\sum_i\fu{\Pr(B\mid A_i)}\,\ap{\Pr(A_i)}}
~ El profesor no dio código para este capítulo: se resuelve a mano y los números se comprueban en R.
:::

> **💡 Pistas**
>
> - El dato es «los dos son varones», no «es varón».
> - Los idénticos siempre tienen el mismo sexo.

**Solución**

**Variable:** $B$: los dos nacidos son varones. **Parámetro:** tipo de parto, $I$ (idénticos) o $M$ (mellizos).

:::paso f Paso 1. Dist. fundamental
? la probabilidad del dato según el tipo de parto.
+ Idénticos: basta con que uno sea varón
$$\fu{\Pr(B\mid I)=\tfrac12}$$
+ Mellizos: son dos sexos independientes
$$\fu{\Pr(B\mid M)=\tfrac12\cdot\tfrac12=\tfrac14}$$
:::

:::paso a Paso 2. A priori
? qué tan frecuente es cada tipo antes del dato.
+ Partimos del enunciado
$$\ap{\Pr(I)=\tfrac1{300}},\qquad\ap{\Pr(M)=\tfrac1{125}}$$
+ No suman 1: falta «parto de uno solo». Esa opción no puede dar el dato, así que aporta 0
:::

:::paso p Paso 3. Posterior
? $\po{\Pr(I\mid B)}$.
+ Reemplazamos en Bayes
$$\po{\Pr(I\mid B)}=\frac{\fu{\frac12}\,\ap{\frac1{300}}}{\fu{\frac12}\,\ap{\frac1{300}}+\fu{\frac14}\,\ap{\frac1{125}}}=\frac{\frac1{600}}{\frac1{600}+\frac1{500}}$$
+ Multiplicamos arriba y abajo por 3000
$$\po{\Pr(I\mid B)}=\frac{5}{5+6}$$
+ Queda
$$\boxed{\po{\Pr(I\mid B)=\tfrac5{11}=\mathbf{0.4545}}}$$
:::

**Qué significa:** sin el dato, los idénticos son $\frac{1/300}{1/300+1/125}=0.294$ de los partos dobles. Que ambos sean varones favorece a los idénticos en 2 a 1 y sube la probabilidad a 0.45.

```r
previa <- c(identicos = 1/300, mellizos = 1/125)
vero <- c(1/2, 1/4)
previa*vero/sum(previa*vero)
#> identicos  mellizos
#> 0.4545455 0.5454545
```
```python
import numpy as np
previa = np.array([1/300, 1/125])   # idénticos, mellizos
vero = np.array([1/2, 1/4])
post = previa*vero
print((post/post.sum()).round(7))
#> [0.4545455 0.5454545]
```

### 3. Gemelos cuando niño y niña no son igual de probables

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 4; respuesta en su solucionario, p. 2)
>
> La probabilidad de que nazca una niña es $p$. Se conoce $g$, la proporción de partos dobles en los que ambas son niñas. Hallar la proporción $\Pr(I)$ de gemelos idénticos.

> **💡 Pistas**
>
> - Escribe $g$ como probabilidad total: idénticos y mellizos.

**Solución**

:::paso f Paso 1. Dist. fundamental
? la probabilidad de dos niñas según el tipo.
+ Idénticos: un solo sexo. Mellizos: dos sexos independientes
$$\fu{\Pr(NN\mid I)=p},\qquad\fu{\Pr(NN\mid M)=p^2}$$
:::

:::paso n Paso 2. Probabilidad total
? despejar $\Pr(I)$.
+ Partimos de sumar las dos causas, con $\Pr(M)=1-\Pr(I)$
$$g=\fu{p}\,\ap{\Pr(I)}+\fu{p^2}\,\ap{[1-\Pr(I)]}$$
+ Juntamos lo que tiene $\Pr(I)$: $g-p^2=\Pr(I)\,(p-p^2)$
+ Queda
$$\boxed{\Pr(I)=\frac{g-p^2}{p(1-p)}}$$
:::

**Qué significa:** si $g=p^2$ no hay idénticos: los sexos coinciden solo por azar. Con $p=\frac12$ queda $\Pr(I)=4g-1$. No hace falta saber quién es idéntico: basta contar parejas de niñas.

### 4. Las tres cajas: ¿conviene cambiar?

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=38), ejercicio 1.7, p. 28)
>
> Un premio está en una de tres cajas. Eliges la caja 1. El presentador, que sabe dónde está el premio, abre otra caja sin premio y nunca la tuya: abre la 3. Si puede elegir entre dos, lo hace al azar. ¿Te conviene cambiar a la caja 2?

:::dist
= Teorema de Bayes @ \po{\Pr(A_j\mid B)}=\frac{\fu{\Pr(B\mid A_j)}\,\ap{\Pr(A_j)}}{\sum_i\fu{\Pr(B\mid A_i)}\,\ap{\Pr(A_i)}}
~ El profesor no dio código para este capítulo: se resuelve a mano y los números se comprueban en R.
:::

> **💡 Pistas**
>
> - El dato no es «la caja 3 está vacía», sino «el presentador **abrió** la 3».
> - ¿Con qué probabilidad abre la 3 si el premio está en la 1? ¿Y si está en la 2?

**Solución**

**Variable:** $B$: el presentador abre la caja 3. **Parámetro:** $\theta\in\{1,2,3\}$, la caja con el premio.

:::paso f Paso 1. Dist. fundamental
? la probabilidad de que abra la 3 según dónde esté el premio.
+ Premio en la 1: puede abrir la 2 o la 3, al azar. Premio en la 2: solo puede abrir la 3. Premio en la 3: no la abre
$$\fu{\Pr(B\mid\theta)=\tfrac12,\;1,\;0}\quad\text{para }\theta=1,2,3$$
:::

:::paso a Paso 2. A priori
? dónde puede estar el premio antes de que abran una caja.
+ Las tres cajas son igual de probables
$$\ap{f(\theta)=\tfrac13}$$
:::

:::paso p Paso 3. Posterior
? $\po{f(\theta\mid B)}$.
+ Fundamental × priori, y luego ÷ suma
:::

| θ | f(B∣θ) | × priori | posterior |
|---|---|---|---|
| 1 (tu caja) | 1/2 | 1/6 | **1/3** |
| 2 (cambiar) | 1 | 1/3 | **2/3** |
| 3 (abierta) | 0 | 0 | 0 |
| Suma | | 1/2 | 1 |

$$\boxed{\po{\Pr(\theta=2\mid B)=\tfrac23}:\ \text{conviene cambiar}}$$

**Dónde está la trampa:** si el dato fuera solo «la 3 está vacía», la fundamental sería 1, 1, 0 y quedaría 1/2 y 1/2. La diferencia está en cómo se obtuvo el dato: el presentador evita tu caja y evita el premio.

```r
previa <- c(1/3, 1/3, 1/3)
vero <- c(1/2, 1, 0)
previa*vero/sum(previa*vero)

RNGkind(sample.kind = "Rejection")
set.seed(500)
premio <- sample(1:3, 100000, replace = TRUE)
mean(premio != 1)   # cambiar gana cuando el premio no estaba en la caja 1
#> [1] 0.3333333 0.6666667 0.0000000
#> [1] 0.66502
```
```python
import numpy as np
previa = np.array([1/3, 1/3, 1/3])
vero = np.array([1/2, 1, 0])
post = previa*vero
print((post/post.sum()).round(7))

rng = np.random.default_rng(500)
premio = rng.integers(1, 4, 100000)
print((premio != 1).mean())   # cambiar gana cuando el premio no estaba en la caja 1
#> [0.3333333 0.6666667 0.       ]
#> 0.66679
```

### 5. Color de ojos: la posterior se vuelve priori

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=37), ejercicio 1.3, p. 27)
>
> El color de ojos depende de dos genes: $xx$ da azul; $Xx$ y $XX$, café. En la población, $xx$ tiene proporción $p^2$ y $Xx$, $2p(1-p)$. Las parejas se forman al azar.
>
> **a.** Demostrar que, entre los hijos de ojos café de padres de ojos café, la proporción de $Xx$ es $\frac{2p}{1+2p}$.
>
> **b.** Julia es una de ellos. Se casa con un $Xx$ y tienen $n$ hijos, todos de ojos café. Hallar la probabilidad de que Julia sea $Xx$.
>
> **c.** Hallar la probabilidad de que su primer nieto tenga ojos azules.

> **💡 Pistas**
>
> - En **a**, los padres café pueden ser $XX$ o $Xx$: hay tres tipos de pareja.
> - En **b**, la respuesta de **a** es la priori.
> - En **c**, primero averigua el tipo del hijo de Julia.

**Solución**

:::paso n Paso 1 (a). Tabla de parejas
? los hijos de cada pareja de padres café.
+ Con $q=1-p$: $\Pr(XX)=q^2$ y $\Pr(Xx)=2pq$
:::

| Pareja | probabilidad | hijo café | hijo Xx |
|---|---|---|---|
| XX con XX | $q^4$ | 1 | 0 |
| XX con Xx | $4pq^3$ | 1 | 1/2 |
| Xx con Xx | $4p^2q^2$ | 3/4 | 1/2 |

:::paso p Paso 2 (a). Proporción pedida
? $\Pr(Xx\mid\text{café, padres café})$.
+ Dividimos lo que da $Xx$ entre lo que da café
$$\frac{2pq^3+2p^2q^2}{q^4+4pq^3+3p^2q^2}$$
+ Tachamos $q^2$: está en todos los términos
$$\frac{2pq+2p^2}{q^2+4pq+3p^2}=\frac{2p(q+p)}{(q+p)(q+3p)}$$
+ Reemplazamos $q+p=1$ y $q+3p=1+2p$
$$\boxed{\po{\Pr(Xx)=\frac{2p}{1+2p}}}$$
:::

:::paso p Paso 3 (b). Julia, después de sus hijos
? $\po{\Pr(Xx\mid\y)}$.
+ La priori es la respuesta de **a**: $\ap{\frac{2p}{1+2p}}$ para $Xx$ y $\ap{\frac1{1+2p}}$ para $XX$
+ Verosimilitud: con un esposo $Xx$, cada hijo es café con probabilidad $\frac34$ si Julia es $Xx$, y 1 si es $XX$
$$\ve{L(Xx)=\left(\tfrac34\right)^n},\qquad\ve{L(XX)=1}$$
+ Reemplazamos en Bayes y tachamos $1+2p$, que está en todos los términos
$$\boxed{\po{w=\Pr(Xx\mid\y)=\frac{2p\left(\frac34\right)^n}{2p\left(\frac34\right)^n+1}}}$$
:::

:::paso r Paso 4 (c). El nieto
? $\pr{\Pr(\text{nieto azul}\mid\y)}$.
+ El hijo de Julia es café. Si ella es $Xx$, es $Xx$ con probabilidad $\frac{1/2}{3/4}=\frac23$; si es $XX$, con $\frac12$
$$\Pr(\text{hijo }Xx\mid\y)=\tfrac23\po{w}+\tfrac12\po{(1-w)}$$
+ Un $Xx$ con pareja al azar tiene un hijo azul con probabilidad
$$\tfrac14\cdot2pq+\tfrac12\cdot p^2=\tfrac p2(q+p)=\tfrac p2$$
+ Multiplicamos y juntamos: $\frac23w+\frac12(1-w)=\frac{3+w}{6}$
$$\boxed{\pr{\Pr(\text{nieto azul}\mid\y)=\frac{(3+w)\,p}{12}}}$$
:::

```r
p <- 0.3
n <- 2
w <- 2*p*(3/4)^n/(2*p*(3/4)^n + 1)
w
(3 + w)*p/12
#> [1] 0.2523364
#> [1] 0.08130841
```
```python
p = 0.3; n = 2
w = 2*p*(3/4)**n/(2*p*(3/4)**n + 1)
print(round(w, 7))
print(round((3 + w)*p/12, 8))
#> 0.2523364
#> 0.08130841
```

### 6. Cartas: qué cambia al saber algo más

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 1; respuesta en su solucionario, p. 1)
>
> Se reparten 52 cartas entre cuatro jugadores, 13 a cada uno. Hay 13 triunfos. Dos compañeros suman 10 triunfos, así que los otros dos, E y O, tienen 3.
>
> **a.** ¿Cuál es la probabilidad de que los tres estén en la misma mano?
>
> **b.** Entre los tres está el rey. ¿Cuál es la probabilidad de que uno tenga solo el rey y el otro los otros dos?

**Solución**

:::paso n Paso 1 (a). Los tres juntos
? repartir 26 cartas (3 triunfos y 23 que no lo son) en dos manos de 13.
+ Si E tiene los tres, le faltan 10 de las 23 restantes. Puede ser E u O: por 2
$$\Pr=\frac{2\binom33\binom{23}{10}}{\binom{26}{13}}=\frac{2\,(13\cdot12\cdot11)}{26\cdot25\cdot24}$$
+ Queda
$$\boxed{\Pr(\text{los tres juntos})=\tfrac{11}{50}=\mathbf{0.22}}$$
:::

:::paso n Paso 2 (b). El rey solo
? el reparto 2 a 1, con el rey solo.
+ El reparto 2 a 1 tiene probabilidad $1-\frac{11}{50}=\frac{39}{50}$
+ El que queda solo es cualquiera de los tres con igual probabilidad: es el rey con $\frac13$
$$\boxed{\Pr=\tfrac{39}{50}\cdot\tfrac13=\tfrac{13}{50}=\mathbf{0.26}}$$
:::

```r
2*choose(23, 10)/choose(26, 13)
(1 - 2*choose(23, 10)/choose(26, 13))/3
#> [1] 0.22
#> [1] 0.26
```
```python
from math import comb
print(round(2*comb(23, 10)/comb(26, 13), 7))
print(round((1 - 2*comb(23, 10)/comb(26, 13))/3, 7))
#> 0.22
#> 0.26
```

## Actualizar y marginalizar

### 7. El ratón negro: dato por dato

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 3; respuesta en su solucionario, p. 1)
>
> El color de un ratón depende de dos genes: es café solo si es $bb$; con $BB$ o $Bb$ es negro. De dos padres $Bb$ nace un ratón negro.
>
> **a.** Hallar la probabilidad de que sea $BB$ y de que sea $Bb$.
>
> **b.** Se cruza con un ratón café y nacen 7 crías, todas negras. Hallar la probabilidad de que sea $BB$.
>
> **c.** Repetir **b** usando las crías de una en una.
>
> **d.** (añadido) ¿Cuál es la probabilidad de que la octava cría también sea negra?

:::dist
= Teorema de Bayes @ \po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{\sum_\theta\fu{f(y\mid\theta)}\,\ap{f(\theta)}}
= Predictiva posterior (diapositiva 10) @ \pr{f(\tilde y\mid y)}=\sum_\theta\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid y)}
~ El profesor no dio código para este capítulo: se resuelve a mano y los números se comprueban en R.
:::

> **💡 Pistas**
>
> - En **a**, saber que es negro elimina $bb$.
> - En **b**, un $Bb$ cruzado con un café da crías negras la mitad de las veces.
> - En **c**, la posterior de una cría es la priori de la siguiente.

**Solución**

**Variable:** $y_i=1$ si la cría $i$ es negra. **Muestra:** $\y=(y_1,\dots,y_7)$, todas 1. **Parámetro:** $\theta\in\{BB,Bb\}$.

:::paso a Paso 1 (a). A priori
? el tipo del ratón antes de ver sus crías.
+ De dos padres $Bb$ salen $BB$, $Bb$ y $bb$ con probabilidades $\frac14,\frac12,\frac14$
+ Es negro, así que quitamos $bb$ y dividimos entre lo que queda, $\frac34$
$$\boxed{\ap{\Pr(BB)=\tfrac{1/4}{3/4}=\tfrac13},\qquad\ap{\Pr(Bb)=\tfrac{1/2}{3/4}=\tfrac23}}$$
:::

:::paso f Paso 2 (b). Dist. fundamental
? la probabilidad de una cría negra según el tipo.
+ El café solo aporta $b$. Un $BB$ siempre aporta $B$; un $Bb$, la mitad de las veces
$$\fu{\Pr(y_i=1\mid BB)=1},\qquad\fu{\Pr(y_i=1\mid Bb)=\tfrac12}$$
:::

:::paso v Paso 3 (b). F.V.
? la probabilidad de las siete crías negras.
+ Son independientes dado el tipo: multiplicamos
$$\ve{L(BB)=1^7=1},\qquad\ve{L(Bb)=\left(\tfrac12\right)^7=\tfrac1{128}}$$
:::

:::paso p Paso 4 (b). Posterior
? $\po{\Pr(BB\mid\y)}$.
+ Reemplazamos
$$\po{\Pr(BB\mid\y)}=\frac{\ve{1}\cdot\ap{\frac13}}{\ve{1}\cdot\ap{\frac13}+\ve{\frac1{128}}\cdot\ap{\frac23}}$$
+ Multiplicamos arriba y abajo por 3: queda $\frac{1}{1+\frac2{128}}=\frac{1}{1+\frac1{64}}$
$$\boxed{\po{\Pr(BB\mid\y)=\tfrac{64}{65}=\mathbf{0.9846}}}$$
:::

:::paso p Paso 5 (c). De una en una
? comprobar que se llega a lo mismo.
+ Sea $p$ la probabilidad actual de $BB$. Con una cría negra más
$$\po{p_{\text{nueva}}}=\frac{\ve1\cdot\ap{p}}{\ve1\cdot\ap{p}+\ve{\frac12}\,\ap{(1-p)}}$$
+ Empezamos en $\ap{\frac13}$: la primera cría da $\frac{1/3}{1/3+1/3}=\frac12$
+ Seguimos: $\frac12\to\frac23\to\frac45\to\frac89\to\frac{16}{17}\to\frac{32}{33}\to\frac{64}{65}$
+ Queda el mismo resultado que en **b**. No importa si los datos entran juntos o por separado
:::

:::paso r Paso 6 (d). Predictiva posterior
? $\pr{\Pr(\tilde y=1\mid\y)}$.
+ El parámetro es discreto: sumatoria
$$\pr{\Pr(\tilde y=1\mid\y)}=\fu1\cdot\po{\tfrac{64}{65}}+\fu{\tfrac12}\cdot\po{\tfrac1{65}}$$
+ Queda
$$\boxed{\pr{\Pr(\tilde y=1\mid\y)=\tfrac{129}{130}=\mathbf{0.9923}}}$$
:::

```r
p <- 1/3
for (i in 1:7) {
  p <- p*1/(p*1 + (1 - p)*1/2)
  cat(round(p, 4), "")
}
cat("\n")
p*1 + (1 - p)*1/2
#> 0.5 0.6667 0.8 0.8889 0.9412 0.9697 0.9846
#> [1] 0.9923077
```
```python
p = 1/3
for i in range(7):
    p = p/(p + (1 - p)/2)
    print(round(p, 4), end=' ')
print()
print(round(p + (1 - p)/2, 7))
#> 0.5 0.6667 0.8 0.8889 0.9412 0.9697 0.9846
#> 0.9923077
```

### 8. Conteo incompleto: Poisson con binomial

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 18; respuesta en su solucionario, p. 4)
>
> El número total $N$ de sucesos tiene distribución de Poisson con parámetro $\lambda$. Cada suceso se registra con probabilidad $\pi$, así que los registrados son $y\mid N\sim\text{binomial}(N,\pi)$.
>
> **a.** Hallar la distribución marginal de $y$.
>
> **b.** (añadido) Hallar la distribución posterior de $N$.
>
> **c.** (añadido) Evaluarla con $\lambda=3$, $\pi=0.4$, $y=2$.

:::dist
= Binomial (Gelman) @ \fu{f(y\mid N)=\binom Ny\pi^y(1-\pi)^{N-y}},\quad y=0,\dots,N
= Poisson (Gelman) @ \ap{f(N)=\frac{\lambda^Ne^{-\lambda}}{N!}},\quad N=0,1,2,\dots
= Marginal (diapositiva 7) @ f(y)=\sum_N\fu{f(y\mid N)}\,\ap{f(N)}
~ El profesor no dio código para este capítulo: se resuelve a mano y los números se comprueban en R.
:::

> **💡 Pistas**
>
> - Si se registraron $y$, el total no puede ser menor: la suma empieza en $N=y$.
> - Llama $k=N-y$ a los no registrados y busca $\sum_k\frac{a^k}{k!}=e^a$.

**Solución**

**Variable:** $y$: sucesos registrados. **Dominio:** $y=0,1,2,\dots$ **Parámetro:** $N$, el total.

:::paso n Paso 1 (a). Marginal
? $f(y)$, sin conocer el total.
+ Partimos de fundamental × priori, sumando desde $N=y$
$$f(y)=\sum_{N=y}^\infty\fu{\frac{N!}{y!(N-y)!}\pi^y(1-\pi)^{N-y}}\,\ap{\frac{\lambda^Ne^{-\lambda}}{N!}}$$
+ Tachamos $N!$: está arriba y abajo. Sacamos lo que no depende de $N$
$$f(y)=\frac{\pi^ye^{-\lambda}}{y!}\sum_{N=y}^\infty\frac{(1-\pi)^{N-y}\lambda^N}{(N-y)!}$$
+ Reemplazamos $k=N-y$, con $\lambda^N=\lambda^y\lambda^k$
$$f(y)=\frac{(\lambda\pi)^ye^{-\lambda}}{y!}\sum_{k=0}^\infty\frac{[\lambda(1-\pi)]^k}{k!}$$
+ La suma es $e^{\lambda(1-\pi)}$, y $e^{-\lambda}e^{\lambda(1-\pi)}=e^{-\lambda\pi}$
+ Queda una Poisson
$$\boxed{f(y)=\frac{(\lambda\pi)^ye^{-\lambda\pi}}{y!}\;\Rightarrow\;y\sim\mathcal P(\lambda\pi)}$$
:::

:::paso p Paso 2 (b). Posterior
? el total $N$, sabiendo cuántos se registraron.
+ Partimos de Bayes: el sumando de la marginal entre la marginal
$$\po{f(N\mid y)}=\frac{\dfrac{(\lambda\pi)^ye^{-\lambda}}{y!}\cdot\dfrac{[\lambda(1-\pi)]^{N-y}}{(N-y)!}}{\dfrac{(\lambda\pi)^ye^{-\lambda\pi}}{y!}}$$
+ Tachamos $(\lambda\pi)^y$ y $y!$; juntamos $e^{-\lambda}/e^{-\lambda\pi}=e^{-\lambda(1-\pi)}$
$$\boxed{\begin{gathered}\po{f(N\mid y)=\frac{[\lambda(1-\pi)]^{N-y}e^{-\lambda(1-\pi)}}{(N-y)!}}\\N=y,y+1,\dots\end{gathered}}$$
+ Es decir, los **no registrados** también son Poisson: $\po{N-y\mid y\sim\mathcal P(\lambda(1-\pi))}$
:::

:::paso n Paso 3 (c). Con números
? la media y la varianza del total.
+ Reemplazamos: $\lambda(1-\pi)=3(0.6)=1.8$, y $N=2+\text{no registrados}$
$$\boxed{E(N\mid y=2)=2+1.8=\mathbf{3.8},\qquad V(N\mid y=2)=\mathbf{1.8}}$$
:::

**Conexión con el curso:** es la pregunta 3 de la práctica 6 (transacciones fallidas). La hoja da media 3.8 y varianza 1.800001 con la constante numérica; aquí salen exactas y sin computadora.

```r
lambda <- 3
p <- 0.4
N <- 0:100
sum(dbinom(2, N, p)*dpois(N, lambda))   # marginal, sumando
dpois(2, lambda*p)                      # marginal, con la fórmula
post <- dbinom(2, N, p)*dpois(N, lambda)
post <- post/sum(post)
m <- sum(N*post)
c(m, sum((N - m)^2*post))
#> [1] 0.2168598
#> [1] 0.2168598
#> [1] 3.8 1.8
```
```python
import numpy as np
from scipy import stats
lam = 3; p = 0.4            # lambda es palabra reservada en Python
N = np.arange(101)
conjunta = stats.binom.pmf(2, N, p)*stats.poisson.pmf(N, lam)
print(conjunta.sum().round(7))                  # marginal, sumando
print(stats.poisson.pmf(2, lam*p).round(7))     # marginal, con la fórmula
post = conjunta/conjunta.sum()
m = (N*post).sum()
print(m.round(6), ((N - m)**2*post).sum().round(6))
#> 0.2168598
#> 0.2168598
#> 3.8 1.8
```

### 9. Suma de dos Poisson y reparto binomial

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 7; respuesta en su solucionario, p. 2)
>
> $m\sim\mathcal P(\lambda)$ y $n\sim\mathcal P(\mu)$ son independientes, y $k=m+n$.
>
> **a.** Hallar $\Pr(k=0)$ y $\Pr(k=1)$.
>
> **b.** Demostrar que $k\sim\mathcal P(\lambda+\mu)$.
>
> **c.** Demostrar que $m\mid k$ es binomial.

> **💡 Pistas**
>
> - Suma sobre todas las formas de llegar a $k$ y busca el binomio de Newton.

**Solución**

:::paso n Paso 1 (a). Casos chicos
? ver el patrón.
+ $k=0$ solo sale con $m=n=0$
$$\Pr(k=0)=e^{-\lambda}e^{-\mu}=\boxed{e^{-(\lambda+\mu)}}$$
+ $k=1$ sale con $(1,0)$ o $(0,1)$
$$\Pr(k=1)=\lambda e^{-\lambda}e^{-\mu}+e^{-\lambda}\mu e^{-\mu}=\boxed{(\lambda+\mu)e^{-(\lambda+\mu)}}$$
:::

:::paso n Paso 2 (b). Caso general
? $\Pr(k)$.
+ Sumamos sobre $m=0,\dots,k$, con $n=k-m$
$$\Pr(k)=\sum_{m=0}^k\frac{\lambda^me^{-\lambda}}{m!}\cdot\frac{\mu^{k-m}e^{-\mu}}{(k-m)!}$$
+ Multiplicamos y dividimos por $k!$
$$\Pr(k)=\frac{e^{-(\lambda+\mu)}}{k!}\sum_{m=0}^k\binom km\lambda^m\mu^{k-m}$$
+ La suma es $(\lambda+\mu)^k$
$$\boxed{\Pr(k)=\frac{(\lambda+\mu)^ke^{-(\lambda+\mu)}}{k!}\;\Rightarrow\;k\sim\mathcal P(\lambda+\mu)}$$
:::

:::paso p Paso 3 (c). Condicional
? $\Pr(m\mid k)$.
+ Conjunta entre marginal. Tachamos $e^{-(\lambda+\mu)}$
$$\Pr(m\mid k)=\frac{\lambda^m\mu^{k-m}}{m!\,(k-m)!}\cdot\frac{k!}{(\lambda+\mu)^k}$$
+ Repartimos $(\lambda+\mu)^k=(\lambda+\mu)^m(\lambda+\mu)^{k-m}$
$$\boxed{m\mid k\sim\text{binomial}\left(k,\;\frac{\lambda}{\lambda+\mu}\right)}$$
:::

**Conexión con el curso:** el resultado **b** es el que se usa cuando la predictiva pide el total de varios conteos.

## Asignar y simular probabilidades

### 10. Pronósticos: frecuencia o modelo

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=37), ejercicio 1.4, p. 27)
>
> En 12 partidos, el favorito debía ganar por 8 puntos. Las diferencias finales fueron −7, −5, −3, −3, 1, 6, 7, 13, 15, 16, 20 y 21 (positivo: ganó el favorito). Estimar la probabilidad de que el favorito: gane; gane por 8 o más; gane por 8 o más si se sabe que ganó.
>
> **a.** Con frecuencias relativas.
>
> **b.** Suponiendo que $d=\text{diferencia}-8$ es normal con media 0 y desviación 13.86.

**Solución**

:::paso n Paso 1 (a). Frecuencias
? contar.
+ Ganó en 8 de 12, y por 8 o más en 5 de 12
$$\boxed{\tfrac8{12}=0.667,\qquad\tfrac5{12}=0.417,\qquad\tfrac58=0.625}$$
+ La tercera divide entre 8 y no entre 12: solo cuentan los partidos que ganó
:::

:::paso n Paso 2 (b). Modelo normal
? las mismas tres, con la normal.
+ La diferencia es un número entero: «gana» es 1 o más. Con corrección por continuidad, más de 0.5
$$\Pr(d>0.5-8)=\Phi\left(\tfrac{7.5}{13.86}\right)=0.706$$
+ «Por 8 o más» es más de 7.5
$$\Pr(d>7.5-8)=\Phi\left(\tfrac{0.5}{13.86}\right)=0.514$$
+ La condicional es el cociente
$$\boxed{0.706,\qquad0.514,\qquad\tfrac{0.514}{0.706}=0.729}$$
:::

⚠️ **Diferencia con el solucionario:** allí usan 8.5 y sale 0.730, 0.514 y 0.70. Eso equivale a contar también el empate como victoria (diferencia mayor que −0.5). Con el empate fuera, como dice el enunciado, es 7.5.

**Qué significa:** con solo 12 partidos, la frecuencia es muy inestable. El modelo usa la información de todos los demás partidos (el 13.86), pero depende de que la normal sea razonable.

```r
dif <- c(-7, -5, -3, -3, 1, 6, 7, 13, 15, 16, 20, 21)
c(mean(dif > 0), mean(dif >= 8), mean(dif[dif > 0] >= 8))
gana <- pnorm(7.5/13.86)
por8 <- pnorm(0.5/13.86)
c(gana, por8, por8/gana)
#> [1] 0.6666667 0.4166667 0.6250000
#> [1] 0.7057895 0.5143887 0.7288133
```
```python
import numpy as np
from scipy import stats
dif = np.array([-7, -5, -3, -3, 1, 6, 7, 13, 15, 16, 20, 21])
print((dif > 0).mean().round(7), (dif >= 8).mean().round(7), (dif[dif > 0] >= 8).mean().round(7))
gana = stats.norm.cdf(7.5/13.86)
por8 = stats.norm.cdf(0.5/13.86)
print(np.array([gana, por8, por8/gana]).round(7))
#> 0.6666667 0.4166667 0.625
#> [0.7057895 0.5143887 0.7288133]
```

### 11. Un evento muy raro

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=37), ejercicio 1.5, p. 27)
>
> En 20 597 elecciones de distrito, 49 se decidieron por menos de 100 votos. En la próxima jornada hay 435 elecciones. Estimar la probabilidad de que al menos una termine empatada.

> **💡 Pistas**
>
> - No hay datos de empates. Usa un evento cercano que sí haya ocurrido.

**Solución**

:::paso n Paso 1. Un evento cercano
? la probabilidad de un resultado muy ajustado.
+ De los datos
$$\Pr(\text{diferencia}<100)\approx\tfrac{49}{20\,597}=0.00238$$
:::

:::paso a Paso 2. Un supuesto
? repartir esa probabilidad.
+ Con miles de votantes, suponemos que las diferencias cercanas a 0 son igual de probables. De −99 a 99 hay 199 valores y el empate es uno
$$\Pr(\text{empate})\approx\tfrac1{199}\cdot\tfrac{49}{20\,597}=0.0000120$$
:::

:::paso r Paso 3. Al menos uno en 435
? la probabilidad pedida.
+ Suponemos que las elecciones son independientes
$$\boxed{1-(1-0.0000120)^{435}=\mathbf{0.0052}\approx\tfrac1{193}}$$
:::

El solucionario cuenta 201 valores (de −100 a 100) y obtiene casi lo mismo, 1/190.

**Qué significa:** el resultado depende del supuesto del paso 2, y por eso hay que decirlo. Una binomial con probabilidad 1/2 por votante daría una probabilidad mucho mayor, porque supone que casi todas las elecciones son reñidas.

```r
empate <- 49/20597/199
1 - (1 - empate)^435
#> [1] 0.005186831
```
```python
empate = 49/20597/199
print(round(1 - (1 - empate)**435, 9))
#> 0.005186831
```

### 12. ¿La probabilidad es subjetiva?

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=38), ejercicio 1.8, p. 28)
>
> Dos personas razonables, A y B, pueden dar probabilidades distintas al mismo evento $E$. Explicarlo con: **a.** un dado que A ya vio y B no; **b.** el campeón del próximo Mundial, si A no sabe de fútbol y B sí.

**Solución**

:::paso n Paso 1. La idea
? por qué difieren.
+ Toda probabilidad depende de la información que se tiene
$$\Pr_A(E)=\Pr(E\mid I_A),\qquad\Pr_B(E)=\Pr(E\mid I_B)$$
+ Si $I_A\ne I_B$, pueden diferir sin que nadie se equivoque
:::

:::paso n Paso 2 (a). El dado
? $\Pr(\text{sale }6)$.
+ B no lo vio: $\frac16$. A sí: 1 si salió 6, y 0 si no
+ Si A le cuenta a B lo que vio, los dos coinciden
:::

:::paso n Paso 3 (b). El Mundial
? $\Pr(\text{gana Brasil})$.
+ A solo sabe cuántos equipos hay: con 48, diría $\frac1{48}$. B usa historia, plantel y rivales, y da un valor mayor
+ Aquí, además, dos expertos con los mismos datos pueden diferir, porque también cambia el modelo
:::

**Conexión con el curso:** es el papel de la **priori**. Con pocos datos, dos prioris dan posteriores distintas; con muchos, se acercan.

### 13. Simular una sala de espera

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=38), ejercicio 1.9, p. 28)
>
> Un centro con tres médicos recibe pacientes desde las 9:00. El tiempo entre llegadas es exponencial con media 10 minutos. Cada consulta dura entre 5 y 20 minutos, con distribución uniforme. A las 16:00 deja de recibir y cierra cuando sale el último.
>
> **a.** Simular un día: pacientes, cuántos esperan, espera media y hora de cierre.
>
> **b.** Repetir 100 veces y dar la mediana y el intervalo central del 50 %.

> **💡 Pistas**
>
> - Guarda a qué hora queda libre cada médico. El paciente pasa con el que se libera primero.

**Solución**

:::paso n Paso 1. Las reglas
? convertir el enunciado en pasos.
+ Llegada: la anterior más una $\mathcal E$ con media 10. Se detiene al pasar los 420 minutos
+ Inicio de la consulta: el mayor entre la llegada y la primera hora libre
+ Espera: inicio menos llegada
:::

```r
dia <- function() {
  llegada <- cumsum(rexp(200, rate = 1/10))
  llegada <- llegada[llegada < 420]
  libre <- c(0, 0, 0)
  espera <- numeric(length(llegada))
  for (i in seq_along(llegada)) {
    j <- which.min(libre)
    inicio <- max(llegada[i], libre[j])
    espera[i] <- inicio - llegada[i]
    libre[j] <- inicio + runif(1, 5, 20)
  }
  c(pacientes = length(llegada), esperan = sum(espera > 0),
    espera.media = if (any(espera > 0)) mean(espera[espera > 0]) else 0,
    cierre = max(420, libre)/60 + 9)
}
RNGkind(sample.kind = "Rejection")
set.seed(500)
round(dia(), 2)
dias <- replicate(100, dia())
round(apply(dias, 1, quantile, c(0.25, 0.5, 0.75)), 2)
#>    pacientes      esperan espera.media       cierre
#>        43.00        12.00         6.64        16.03
#>     pacientes esperan espera.media cierre
#> 25%        37       2         2.19  16.01
#> 50%        41       5         3.51  16.11
#> 75%        46       8         5.03  16.18
```
```python
import numpy as np
def dia(rng):
    llegada = rng.exponential(10, 200).cumsum()   # aquí se da la media, no la tasa
    llegada = llegada[llegada < 420]
    libre = np.zeros(3)
    espera = np.zeros(len(llegada))
    for i, ll in enumerate(llegada):
        j = libre.argmin()
        inicio = max(ll, libre[j])
        espera[i] = inicio - ll
        libre[j] = inicio + rng.uniform(5, 20)
    con = espera[espera > 0]
    return len(llegada), len(con), con.mean() if len(con) else 0, max(420, *libre)/60 + 9
rng = np.random.default_rng(500)
print(np.round(dia(rng), 2))      # pacientes, esperan, espera media, cierre
dias = [dia(rng) for _ in range(100)]
print(np.quantile(dias, [0.25, 0.5, 0.75], axis=0).round(2))
#> [47.    4.    4.44 16.12]
#> [[37.    2.75  2.39 16.  ]
#>  [42.    5.    3.96 16.11]
#>  [47.    8.    5.   16.22]]
```

La espera media se calcula solo entre quienes esperaron. El cierre está en horas con decimales: 16.25 son las 16:15.

**Conexión con el curso:** es Monte Carlo, el tema del capítulo 6: lo que cuesta calcular a mano se simula y se resume.

## Repaso de probabilidad que usa el curso

### 14. Independencia de a pares y conjunta

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 2; respuesta en su solucionario, p. 1)
>
> **a.** ¿Cuándo un evento es independiente de sí mismo?
>
> **b.** Dar tres eventos independientes de a pares, pero no en conjunto.
>
> **c.** Dar tres eventos que cumplan $\Pr(A\cap B\cap C)=\Pr(A)\Pr(B)\Pr(C)$ sin ser independientes de a pares.

**Solución**

:::paso n Paso 1 (a)
? resolver $\Pr(A\cap A)=\Pr(A)\Pr(A)$.
+ $\Pr(A)=\Pr(A)^2$, así que
$$\boxed{\Pr(A)=0\quad\text{o}\quad\Pr(A)=1}$$
:::

:::paso n Paso 2 (b). Dos dados
? un ejemplo.
+ $A$: el rojo es impar. $B$: el azul es impar. $C$: la suma es impar. Cada uno tiene probabilidad $\frac12$ y cada par, $\frac14$: independientes de a pares
+ Si $A$ y $B$ ocurren, la suma es par
$$\boxed{\Pr(A\cap B\cap C)=0\ne\tfrac18}$$
:::

:::paso n Paso 3 (c). Tres monedas
? un ejemplo con $A=B$: cara en el primer lanzamiento.
+ $C=\{CCC,\,SCC,\,SCS,\,SSC\}$ tiene $\Pr(C)=\frac12$. Con $A$ comparte solo $CCC$
$$\boxed{\Pr(A\cap B\cap C)=\tfrac18=\tfrac12\cdot\tfrac12\cdot\tfrac12}$$
+ Pero $\Pr(A\cap B)=\frac12\ne\frac14$ y $\Pr(A\cap C)=\frac18\ne\frac14$: ningún par con $A$ es independiente
+ $B$ es igual a $A$, así que tampoco lo es $B$ con $C$
:::

**Conexión con el curso:** la verosimilitud como producto necesita independencia **conjunta** dado θ, no solo de a pares.

### 15. Independencia con funciones de distribución

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 11; respuesta en su solucionario, p. 4)
>
> Demostrar que $f(x,y)=f(x)f(y)$ para todo $x,y$ si y solo si $F(x,y)=F(x)F(y)$ para todo $x,y$. Hacerlo en el caso continuo y en el discreto.

**Solución**

:::paso n Paso 1. Continuo
? las dos direcciones.
+ De $F$ a $f$: derivamos respecto de $x$ y de $y$
$$f(x,y)=\frac{\partial^2}{\partial x\,\partial y}F(x)F(y)=f(x)f(y)$$
+ De $f$ a $F$: integramos, y la integral doble se separa
$$F(x,y)=\int_{-\infty}^xf(s)\,ds\int_{-\infty}^yf(t)\,dt=F(x)F(y)$$
:::

:::paso n Paso 2. Discreto (valores enteros)
? lo mismo, con restas y sumas.
+ De $F$ a $f$: la probabilidad de un punto es una resta de acumuladas
$$\begin{gathered}f(x,y)=F(x,y)-F(x-1,y)\\-F(x,y-1)+F(x-1,y-1)\end{gathered}$$
+ Reemplazamos $F(x,y)=F(x)F(y)$ y factorizamos
$$[F(x)-F(x-1)]\,[F(y)-F(y-1)]=f(x)f(y)$$
+ De $f$ a $F$: la suma doble se separa en dos sumas
:::

### 16. Correlación cero no es independencia

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 16; respuesta en su solucionario, p. 4)
>
> $(x,y)$ toma los valores $(1,0)$, $(-1,0)$, $(0,1)$ y $(0,-1)$, cada uno con probabilidad $\frac14$. Demostrar que no están correlacionadas y que no son independientes.

**Solución**

:::paso n Paso 1. Covarianza
? $C(x,y)=E(xy)-E(x)E(y)$.
+ Por simetría $E(x)=E(y)=0$, y en los cuatro puntos $xy=0$
$$\boxed{C(x,y)=0}$$
:::

:::paso n Paso 2. Independencia
? comparar en un punto.
+ $(0,0)$ nunca sale, pero $\Pr(x=0)=\Pr(y=0)=\frac12$
$$\boxed{\Pr(0,0)=0\ne\tfrac14}$$
:::

### 17. Función de probabilidad y de distribución con dos dados

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 5; respuesta en su solucionario, p. 2)
>
> Se lanzan un dado rojo y uno azul. Sea $x$ el rojo más el doble del azul. Hallar la función de probabilidad y la de distribución de $x$.

**Solución**

:::paso n Paso 1. Contar
? cuántas de las 36 parejas dan cada $x$.
+ $x=r+2a$ va de 3 a 18. Para cada azul $a$, $x$ recorre $2a+1,\dots,2a+6$
+ Cada $x$ junta los azules posibles: 1 en los extremos, 2 después y 3 en el centro
:::

| x | f(x) |
|---|---|
| 3, 4, 17, 18 | 1/36 |
| 5, 6, 15, 16 | 2/36 |
| 7 a 14 | 3/36 |

Comprobación: $4\cdot1+4\cdot2+8\cdot3=36$. La de distribución se obtiene acumulando:

```r
x <- outer(1:6, 2*(1:6), "+")
f <- table(x)
f
cumsum(f)   # entre 36 es F(x)
#> x
#>  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18
#>  1  1  2  2  3  3  3  3  3  3  3  3  2  2  1  1
#>  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18
#>  1  2  4  6  9 12 15 18 21 24 27 30 32 34 35 36
```
```python
import pandas as pd
x = [a + 2*b for a in range(1, 7) for b in range(1, 7)]
f = pd.Series(x).value_counts().sort_index()
print(pd.DataFrame({'f': f, 'acumulada': f.cumsum()}).T.to_string())   # entre 36 es F(x)
#>            3   4   5   6   7   8   9   10  11  12  13  14  15  16  17  18
#> f           1   1   2   2   3   3   3   3   3   3   3   3   2   2   1   1
#> acumulada   1   2   4   6   9  12  15  18  21  24  27  30  32  34  35  36
```

### 18. La Poisson como límite de la binomial

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 6; respuesta en su solucionario, p. 2)
>
> $k\sim\text{binomial}(n,\pi)$, con $n$ grande, $\pi$ pequeña y $\lambda=n\pi$ fijo. Demostrar que $k$ es aproximadamente $\mathcal P(\lambda)$.

**Solución**

:::paso n Demostración
? el límite de $\Pr(k)$ cuando $n\to\infty$.
+ Partimos de la binomial con $\pi=\lambda/n$
$$\Pr(k)=\frac{n(n-1)\cdots(n-k+1)}{k!}\left(\frac\lambda n\right)^k\left(1-\frac\lambda n\right)^{n-k}$$
+ Juntamos los $k$ factores de arriba con $n^k$
$$\Pr(k)=\frac{\lambda^k}{k!}\left[\frac nn\cdot\frac{n-1}n\cdots\frac{n-k+1}n\right]\left(1-\frac\lambda n\right)^n\left(1-\frac\lambda n\right)^{-k}$$
+ Límites: el corchete tiende a 1, $\left(1-\frac\lambda n\right)^n\to e^{-\lambda}$ y el último factor tiende a 1
$$\boxed{\Pr(k)\to\frac{\lambda^ke^{-\lambda}}{k!}}$$
:::

```r
n <- 200
round(rbind(binomial = dbinom(0:5, n, 3/n), poisson = dpois(0:5, 3)), 4)
#>            [,1]   [,2]   [,3]   [,4]   [,5]   [,6]
#> binomial 0.0487 0.1482 0.2246 0.2257 0.1693 0.1011
#> poisson  0.0498 0.1494 0.2240 0.2240 0.1680 0.1008
```
```python
import numpy as np
from scipy import stats
n = 200; k = np.arange(6)
print('binomial', stats.binom.pmf(k, n, 3/n).round(4))
print('poisson ', stats.poisson.pmf(k, 3).round(4))
#> binomial [0.0487 0.1482 0.2246 0.2257 0.1693 0.1011]
#> poisson  [0.0498 0.1494 0.224  0.224  0.168  0.1008]
```

### 19. El cuadrado de una normal es ji-cuadrado

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 8; respuesta en su solucionario, p. 3)
>
> Hallar la densidad de $y=x^2$ en función de la de $x$. Usarla para demostrar que si $x\sim\mathcal N(0,1)$, entonces $x^2\sim\chi^2_1$. ¿Cómo queda si $x$ es discreta?

> **💡 Pistas**
>
> - Dos valores de $x$ dan el mismo $y$: $\sqrt y$ y $-\sqrt y$.

**Solución**

:::paso n Paso 1. Función de distribución
? $F_y(y)$, con $y>0$.
$$F_y(y)=\Pr(-\sqrt y\le x\le\sqrt y)=F_x(\sqrt y)-F_x(-\sqrt y)$$
+ Derivamos: la derivada de $\sqrt y$ es $\frac1{2\sqrt y}$
$$\boxed{f_y(y)=\frac{1}{2\sqrt y}\left[f_x(\sqrt y)+f_x(-\sqrt y)\right]}$$
+ Si $x$ es discreta no hay derivada: $\Pr(y)=\Pr(x=\sqrt y)+\Pr(x=-\sqrt y)$ para $y>0$, y $\Pr(y=0)=\Pr(x=0)$
:::

:::paso n Paso 2. Caso normal
? reemplazar $f_x(x)=\frac1{\sqrt{2\pi}}e^{-x^2/2}$.
+ Es simétrica: los dos términos son iguales
$$f_y(y)=\frac{1}{2\sqrt y}\cdot\frac{2}{\sqrt{2\pi}}e^{-y/2}$$
+ Queda
$$\boxed{f_y(y)=\frac{1}{\sqrt{2\pi}}\,y^{\frac12-1}e^{-y/2},\quad y>0\;\Rightarrow\;y\sim\chi^2_1}$$
:::

### 20. Máximo y mínimo de una muestra

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 9; respuesta en su solucionario, p. 3)
>
> $x_1,\dots,x_n$ son independientes, con densidad $f$ y función de distribución $F$. Hallar la distribución del máximo $M$ y del mínimo $m$.

**Solución**

:::paso n Paso 1. Máximo
? $\Pr(M\le t)$.
+ El máximo no pasa de $t$ solo si **ninguno** pasa de $t$
$$F_M(t)=\prod_{i=1}^n\Pr(x_i\le t)=[F(t)]^n$$
+ Derivamos
$$\boxed{f_M(t)=n\,[F(t)]^{n-1}f(t)}$$
:::

:::paso n Paso 2. Mínimo
? $\Pr(m\le t)$.
+ El mínimo pasa de $t$ solo si **todos** pasan de $t$
$$F_m(t)=1-[1-F(t)]^n$$
+ Derivamos
$$\boxed{f_m(t)=n\,[1-F(t)]^{n-1}f(t)}$$
:::

**Conexión con el curso:** con la uniforme en $(0,\theta)$, $F(t)=t/\theta$ y la densidad del máximo es $nt^{n-1}/\theta^n$. Es el dato que manda en la pregunta 17 de la práctica 1 (uniforme con priori Pareto).

### 21. Partir un segmento al azar

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 10; respuesta en su solucionario, p. 4)
>
> Dos puntos $u$ y $v$, uniformes e independientes, parten $[0,1]$ en tres tramos. Hallar la densidad conjunta de las longitudes del primero y del segundo.

**Solución**

:::paso n Demostración
? la densidad de $(m,c)$: primer tramo y tramo central.
+ $m$ es el menor de los dos puntos y $m+c$, el mayor
+ Se llega al mismo $(m,c)$ de dos formas: $u=m,\,v=m+c$ o al revés. En ambas el jacobiano es 1 y la densidad de $(u,v)$ es 1
$$\boxed{f(m,c)=1+1=2,\qquad m>0,\;c>0,\;m+c<1}$$
+ Comprobación: la región es un triángulo de área $\frac12$, y $2\cdot\frac12=1$
:::

**Conexión con el curso:** los tres tramos suman 1, así que es una Dirichlet(1, 1, 1), la priori uniforme de la multinomial del capítulo 3.

### 22. Media y varianza de la binomial negativa

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 12; respuesta en su solucionario, p. 4)
>
> $x$ tiene distribución binomial negativa: $f(x)=\binom{n+x-1}{x}\pi^n(1-\pi)^x$, $x=0,1,2,\dots$ Hallar su media y su varianza.

> **💡 Pistas**
>
> - $x\binom{n+x-1}{x}=n\binom{n+x-1}{x-1}$ convierte la suma en otra binomial negativa, con $n+1$.

**Solución**

:::paso n Paso 1. Media
? $E(x)$.
+ Usamos la pista y $j=x-1$
$$E(x)=n\pi^n(1-\pi)\sum_{j=0}^\infty\binom{(n+1)+j-1}{j}(1-\pi)^j$$
+ La suma vale $\pi^{-(n+1)}$, porque la binomial negativa con $n+1$ suma 1
$$\boxed{E(x)=\frac{n(1-\pi)}{\pi}}$$
:::

:::paso n Paso 2. Varianza
? $V(x)$, pasando por $E[x(x-1)]$.
+ Aplicamos la misma idea dos veces
$$E[x(x-1)]=\frac{n(n+1)(1-\pi)^2}{\pi^2}$$
+ $V(x)=E[x(x-1)]+E(x)-E(x)^2$
$$V(x)=\frac{n(1-\pi)^2}{\pi^2}+\frac{n(1-\pi)}{\pi}=\frac{n(1-\pi)}{\pi^2}\,[(1-\pi)+\pi]$$
+ Queda
$$\boxed{V(x)=\frac{n(1-\pi)}{\pi^2}}$$
:::

**Conexión con el curso:** es la predictiva del modelo Poisson con priori gamma. Su varianza supera a la media: incluye la duda sobre θ.

```r
n <- 4
p <- 0.3
x <- 0:500
f <- dnbinom(x, n, p)
c(sum(x*f), n*(1 - p)/p)
c(sum(x^2*f) - sum(x*f)^2, n*(1 - p)/p^2)
#> [1] 9.333333 9.333333
#> [1] 31.11111 31.11111
```
```python
import numpy as np
from scipy import stats
n = 4; p = 0.3
x = np.arange(501)
f = stats.nbinom.pmf(x, n, p)
m = (x*f).sum()
print(m.round(6), round(n*(1 - p)/p, 6))
print(((x**2*f).sum() - m**2).round(5), round(n*(1 - p)/p**2, 5))
#> 9.333333 9.333333
#> 31.11111 31.11111
```

### 23. Media y varianza de la ji-cuadrado

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 13; respuesta en su solucionario, p. 4)
>
> $x=z_1^2+\dots+z_\nu^2$, con $z_i\sim\mathcal N(0,1)$ independientes, $E(z_i^2)=1$ y $E(z_i^4)=3$. Hallar la media y la varianza de $x$, y confirmarlas con su densidad.

**Solución**

:::paso n Paso 1. Con las normales
? $E(x)$ y $V(x)$.
+ La media de la suma es la suma de medias
$$\boxed{E(x)=\nu}$$
+ $V(z_i^2)=E(z_i^4)-[E(z_i^2)]^2=3-1=2$, y son independientes
$$\boxed{V(x)=2\nu}$$
:::

:::paso n Paso 2. Con la densidad
? confirmarlo.
+ $f(x)=\frac{1}{2^{\nu/2}\Gamma(\nu/2)}x^{\nu/2-1}e^{-x/2}$. Al multiplicar por $x^r$ queda otra ji-cuadrado sin su constante
$$E(x^r)=\frac{2^r\,\Gamma(\nu/2+r)}{\Gamma(\nu/2)}$$
+ $r=1$: $2\cdot\frac\nu2=\nu$. $r=2$: $4\left(\frac\nu2+1\right)\frac\nu2=\nu^2+2\nu$
+ $V(x)=\nu^2+2\nu-\nu^2=2\nu$, lo mismo
:::

### 24. Asimetría de la binomial

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 14; respuesta en su solucionario, p. 4)
>
> La asimetría de $x$ es $\gamma_1=\frac{E[(x-\mu)^3]}{\sigma^3}$. Hallarla para $x\sim\text{binomial}(n,\pi)$.

> **💡 Pistas**
>
> - $x$ es una suma de $n$ Bernoulli independientes, y los terceros momentos centrales de independientes se suman.

**Solución**

:::paso n Demostración
? el tercer momento central.
+ Una Bernoulli vale 1 con $\pi$ y 0 con $1-\pi$
$$E[(b-\pi)^3]=\pi(1-\pi)^3-(1-\pi)\pi^3$$
+ Factorizamos $\pi(1-\pi)$; queda $(1-\pi)^2-\pi^2=1-2\pi$
$$E[(b-\pi)^3]=\pi(1-\pi)(1-2\pi)$$
+ Con $n$ sumandos se multiplica por $n$. Dividimos entre $\sigma^3=[n\pi(1-\pi)]^{3/2}$
$$\boxed{\gamma_1=\frac{1-2\pi}{\sqrt{n\pi(1-\pi)}}}$$
:::

**Qué significa:** es 0 si $\pi=\frac12$ y tiende a 0 al crecer $n$. Por eso la aproximación normal funciona con muestras grandes. Lee lo resuelve con momentos factoriales; el resultado es el mismo.

### 25. Desigualdad de Chebyshev

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 15; respuesta en su solucionario, p. 4)
>
> $x$ tiene media $\mu$ y varianza $\sigma^2$. Demostrar que $\Pr(|x-\mu|\ge c)\le\frac{\sigma^2}{c^2}$ para $c>0$.

**Solución**

:::paso n Demostración
? acotar la varianza por abajo.
+ Partimos de la varianza y nos quedamos solo con la zona alejada. Lo que se quita no es negativo
$$\sigma^2=\int(x-\mu)^2f(x)\,dx\ge\int_{|x-\mu|\ge c}(x-\mu)^2f(x)\,dx$$
+ En esa zona $(x-\mu)^2\ge c^2$
$$\sigma^2\ge c^2\int_{|x-\mu|\ge c}f(x)\,dx=c^2\,\Pr(|x-\mu|\ge c)$$
+ Dividimos entre $c^2$
$$\boxed{\Pr(|x-\mu|\ge c)\le\frac{\sigma^2}{c^2}}$$
+ Si $x$ es discreta, se cambian las integrales por sumas
:::

**Qué significa:** vale para cualquier distribución y por eso es floja: con $c=2\sigma$ asegura como máximo 0.25; en la normal es 0.046.

### 26. Correlación entre los cuadrados de dos normales

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 17; respuesta en su solucionario, p. 4)
>
> $(x,y)$ es normal bivariada con medias 0, varianzas 1 y correlación $\rho$. Demostrar que la correlación entre $x^2$ y $y^2$ es $\rho^2$.

> **💡 Pistas**
>
> - Condiciona en $x$: $y\mid x\sim\mathcal N(\rho x,\,1-\rho^2)$.

**Solución**

:::paso n Paso 1. Condicionar
? $E(x^2y^2)$.
+ $E(y^2\mid x)=V(y\mid x)+[E(y\mid x)]^2=1-\rho^2+\rho^2x^2$
+ Multiplicamos por $x^2$ y tomamos esperanza, con $E(x^2)=1$ y $E(x^4)=3$
$$E(x^2y^2)=(1-\rho^2)+3\rho^2=1+2\rho^2$$
:::

:::paso n Paso 2. Correlación
? dividir la covarianza entre las desviaciones.
+ $C(x^2,y^2)=1+2\rho^2-1\cdot1=2\rho^2$
+ $V(x^2)=V(y^2)=3-1=2$
$$\boxed{\frac{2\rho^2}{\sqrt2\,\sqrt2}=\rho^2}$$
:::

### 27. Por qué la normal lleva √(2π)

> **Enunciado** (📖 adaptado de [Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 1, ejercicio 19; respuesta en su solucionario, p. 5)
>
> Demostrar que $I=\int_0^\infty e^{-z^2/2}\,dz=\sqrt{\pi/2}$, y que la densidad normal estándar integra 1.

**Solución**

:::paso n Paso 1. Dos formas de escribir I
? preparar $I^2$.
+ Con $u=zx$, para cualquier $z>0$ fijo
$$I=\int_0^\infty e^{-(zx)^2/2}\,z\,dx$$
+ Multiplicamos las dos formas y juntamos las exponenciales
$$I^2=\int_0^\infty\int_0^\infty e^{-(1+x^2)z^2/2}\,z\,dz\,dx$$
:::

:::paso n Paso 2. Integrar
? primero en $z$, después en $x$.
+ Reemplazamos $t=\frac{(1+x^2)z^2}{2}$, con $z\,dz=\frac{dt}{1+x^2}$
$$I^2=\int_0^\infty e^{-t}\,dt\int_0^\infty\frac{dx}{1+x^2}=1\cdot\frac\pi2$$
+ Queda
$$\boxed{I=\sqrt{\pi/2}}$$
+ En toda la recta es el doble: $2\sqrt{\pi/2}=\sqrt{2\pi}$. Al dividir entre $\sqrt{2\pi}$, la densidad integra 1
:::

**Conexión con el curso:** es el paso que se usa al «completar la constante» cuando dentro de una integral queda el núcleo de una normal.

### 28. Media y varianza por partes, con vectores

> **Enunciado** (📖 adaptado de [Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=37), ejercicio 1.2, p. 27)
>
> Para $u$ escalar se cumple $E(u)=E[E(u\mid v)]$ y $V(u)=E[V(u\mid v)]+V[E(u\mid v)]$. Demostrar que también valen si $u$ es un vector.

**Solución**

:::paso n Paso 1. Media
? el caso vectorial.
+ La media de un vector se toma componente por componente, y cada $u_i$ es escalar
$$E(u_i)=E[E(u_i\mid v)]\;\Rightarrow\;\boxed{E(u)=E[E(u\mid v)]}$$
:::

:::paso n Paso 2. Varianza
? los elementos de la matriz.
+ Diagonal: es el caso escalar. Fuera de ella hay que ver $C(u_i,u_j)$
$$\begin{gathered}E[C(u_i,u_j\mid v)]+C[E(u_i\mid v),E(u_j\mid v)]\\=E(u_iu_j)-E[E(u_i\mid v)E(u_j\mid v)]\\+E[E(u_i\mid v)E(u_j\mid v)]-E(u_i)E(u_j)\end{gathered}$$
+ Tachamos los dos términos del centro: son iguales con signo contrario
$$\boxed{=E(u_iu_j)-E(u_i)E(u_j)=C(u_i,u_j)}$$
:::

**Conexión con el curso:** con $u=\tilde y$ y $v=\theta$, dice que la varianza de la predictiva junta dos partes: la de los datos (promediada sobre θ) y la que viene de no conocer θ.

## Fuentes

### 29. Libros citados

Los enunciados son adaptaciones en español; las soluciones se escribieron con las etapas del curso.

- **[Gelman y otros, 2014](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf).** Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A. y Rubin, D. B. *Bayesian Data Analysis*, 3.ª ed. CRC Press, Taylor & Francis. Las páginas son las de la edición impresa. Los autores ofrecen el PDF gratis para uso no comercial: al hacer clic en la cita se abre en esa página.
- **[Lee, 2012](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm).** Lee, P. M. *Bayesian Statistics: An Introduction*, 4.ª ed. John Wiley & Sons. No está gratis en línea: el enlace lleva a la página del autor. Se consultó la edición electrónica, que **no trae número de página**: por eso se cita el capítulo y el ejercicio.
- **Solucionario de Gelman.** Gelman, A., Carlin, J., Stern, H. y Charnigo, R. *Solutions to some exercises from Bayesian Data Analysis, first edition* (3 de enero de 2003). Sigue la numeración de la 1.ª edición.
- **Solucionario de Lee.** Lee, P. M. *Appendix D: Answers to Exercises*, de *Bayesian Statistics: An Introduction*, 3.ª ed. Las páginas citadas son las de ese documento.

Donde el solucionario no coincide con el cálculo, hay un aviso ⚠️ con la explicación.

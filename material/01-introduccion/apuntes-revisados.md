# Introducción: apuntes revisados


## Teorema de Bayes

### 1. El teorema y sus piezas

![foto 1](fotos-revisados/01-261203-WA0139.jpg)

Para dos eventos $A$ y $B$ con $\Pr(B)>0$:

$$\po{\Pr(A\mid B)}=\frac{\fu{\Pr(B\mid A)}\,\ap{\Pr(A)}}{\Pr(B)}$$

Sale de escribir la probabilidad conjunta de dos maneras, $\Pr(A\cap B)=\Pr(A\mid B)\Pr(B)=\Pr(B\mid A)\Pr(A)$, y despejar $\Pr(A\mid B)$.

Si $A_1,\dots,A_k$ forman una **partición** del espacio muestral (no se cruzan y lo cubren todo), $B$ se reparte entre ellos y el denominador es la **probabilidad total**:

$$\Pr(B)=\sum_{j=1}^k\Pr(B\cap A_j)=\sum_{j=1}^k\fu{\Pr(B\mid A_j)}\,\ap{\Pr(A_j)}$$

$$\po{\Pr(A_i\mid B)}=\frac{\fu{\Pr(B\mid A_i)}\,\ap{\Pr(A_i)}}{\sum_{j=1}^k\fu{\Pr(B\mid A_j)}\,\ap{\Pr(A_j)}}$$

En términos de un parámetro $\theta$ y datos $y$:

$$\po{f(\theta\mid y)}=\frac{\fu{f(y\mid\theta)}\,\ap{f(\theta)}}{f(y)}$$

| Símbolo | Nombre | Qué representa |
|---|---|---|
| $\ap{f(\theta)}$ | [[a A priori]] | lo que se sabe de $\theta$ antes de ver los datos |
| $\fu{f(y\mid\theta)}$ | [[f Fundamental]] (muestral) | la información que aportan los datos |
| $\po{f(\theta\mid y)}$ | [[p Posterior]] | lo que se sabe de $\theta$ después de ver los datos |
| $f(y)$ | marginal o predictiva a priori | constante que no depende de $\theta$ |

La marginal se obtiene sumando o integrando sobre $\theta$:

$$f(y)=\begin{cases}\sum_{\theta} \fu{f(y\mid\theta)}\ap{f(\theta)} & \theta \text{ discreto}\\[4pt] \int \fu{f(y\mid\theta)}\ap{f(\theta)}\,d\theta & \theta \text{ continuo}\end{cases}$$

Como $f(y)$ no depende de $\theta$, se trabaja con el **núcleo** de la posterior:

$$\po{f(\theta\mid y)}\propto \fu{f(y\mid\theta)}\,\ap{f(\theta)}$$

Con una muestra aleatoria $\underline{y}=(y_1,y_2,\dots,y_n)$ (el guion bajo indica que es el vector con todas las observaciones) se usa la función de verosimilitud:

$$\ve{L(\theta\mid\underline{y})}=\prod_{i=1}^{n}\fu{f(y_i\mid\theta)}\qquad\Longrightarrow\qquad \po{f(\theta\mid\underline{y})}\propto \ve{L(\theta\mid\underline{y})}\,\ap{f(\theta)}$$

### 2. Estadística clásica y bayesiana

![foto 2](fotos-revisados/02-261203-WA0138.jpg)

- **Clásica:** $\theta$ es una constante desconocida.
- **Bayesiana:** $\theta$ es una variable aleatoria.

El objetivo es **representar** la incertidumbre sobre $\theta$ con una distribución y **actualizarla** con los datos:

$$\ap{\underbrace{f(\theta)}_{\text{a priori}}}\;+\;\ve{\underbrace{L(\theta\mid\underline{y})}_{\text{datos}}}\;\longrightarrow\;\po{\underbrace{f(\theta\mid\underline{y})}_{\text{posterior}}}$$

### 3. Ejemplo 1: transmisión de señales

![foto 3](fotos-revisados/04-261203-WA0140.jpg)

> **Enunciado** (diapositiva 5)
>
> Un transmisor está enviando un mensaje mediante un código binario con señales de 0 y 1. Cada señal transmitida debe pasar por dos relevadores antes de llegar finalmente al receptor. En cada relevador, la probabilidad de que la señal enviada sea diferente de la señal recibida (inversión de señal) es de 0,10. Los relevadores funcionan independientemente uno de otro. El 60 % de todas las señales enviadas desde el transmisor son 1. Si un 1 es recibido por el receptor ¿cuál es la probabilidad de que haya sido enviado realmente un 1?

Sean $A_j$: se envía $j$; $B_j$: se recibe $j$; $I_k$: el relevador $k$ invierte.

**A priori:** $\ap{\Pr(A_1)=0.60}$ y $\ap{\Pr(A_0)=1-0.60=0.40}$.

Se recibe algo distinto de lo enviado solo si invierte **exactamente uno**:

$$\fu{\Pr(B_1\mid A_0)}=\Pr(I_1)\Pr(I_2^c)+\Pr(I_1^c)\Pr(I_2)=(0.1)(0.9)+(0.9)(0.1)=0.18$$

Se recibe lo mismo que se envió si no invierte ninguno o si invierten los dos:

$$\fu{\Pr(B_1\mid A_1)}=(0.9)(0.9)+(0.1)(0.1)=\fu{0.82}$$

Por Bayes, con la probabilidad total en el denominador:

$$\po{\Pr(A_1\mid B_1)}=\frac{\fu{(0.82)}\ap{(0.60)}}{\fu{(0.82)}\ap{(0.60)}+\fu{(0.18)}\ap{(0.40)}}=\frac{0.492}{0.492+0.072}=\po{\mathbf{0.8723}}$$

Recibir un 1 sube la probabilidad de que se haya enviado un 1 de 0.60 a 0.87.

## Distribuciones posteriores

### 4. Las etapas del profesor

Todos los ejercicios siguen el mismo orden:

0. **Variable:** qué es $y$ en palabras, la muestra $\underline{y}=(y_1,y_2,\dots,y_n)$ y su **dominio**.
1. [[f Dist. fundamental]] (muestral): cómo se generan los datos.
2. [[v F.V.]] (función de verosimilitud): el producto para toda la muestra.
3. [[a Dist. a priori]]: lo que se sabe del parámetro.
4. [[p Dist. posterior]]: verosimilitud por priori, y se reconoce el núcleo.
5. [[r Dist. predictiva posterior]]: solo si piden predecir.

### 5. Ejemplo 2: Bernoulli con priori Beta

![foto 4](fotos-revisados/05-261203-WA0137.jpg)

> **Enunciado** (diapositiva 9)
>
> Suponga que se toma una muestra aleatoria de tamaño $n$ desde la distribución $y\mid\theta\sim\mathcal B(\theta)$ y que a priori $\theta\sim\mathcal{BE}(\alpha,\beta)$. Hallar la distribución posterior.

:::dist
Fundamental @ B @ y\mid\theta @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
:::

**Variable**

$y$: resultado de un ensayo (1 = éxito, 0 = fracaso).

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

**Dominio:** $y\in\{0,1\}$. **Parámetro:** $\theta$, probabilidad de éxito, $0\le\theta\le1$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y=0,1$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\theta$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\theta\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \theta)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\theta\mid\y)}=\fu{\theta^{y_1}(1-\theta)^{1-y_1}}\cdot\fu{\theta^{y_2}(1-\theta)^{1-y_2}}\cdots\fu{\theta^{y_n}(1-\theta)^{1-y_n}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\theta\mid\y)}=\theta^{y_1+y_2+\dots+y_n}(1-\theta)^{(1-y_1)+(1-y_2)+\dots+(1-y_n)}$$
+ Tachamos: **nada**, todos los términos dependen del parámetro
+ Queda
$$\boxed{\ve{L(\theta\mid\y)=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\theta$ antes de ver los datos. Solo importa la parte que tiene $\theta$.
+ Partimos de la Beta completa
$$\ap{f(\theta)=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\,\theta^{\alpha-1}(1-\theta)^{\beta-1}}\qquad 0\le\theta\le1$$
+ Tachamos la constante: **no depende de** $\theta$
$$\ap{f(\theta)}=\cancel{\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}}\;\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}$$
+ Queda (al quitar la constante, el = pasa a ∝)
$$\boxed{\ap{f(\theta)\propto \theta^{\alpha-1}(1-\theta)^{\beta-1}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\theta\mid\y)}$, que todavía no conocemos: lo que se sabe de $\theta$ después de ver los datos.
+ Partimos del teorema de Bayes
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{f(\y)}$$
+ Tachamos el denominador: **no depende de** $\theta$
$$\po{f(\theta\mid\y)}=\frac{\ve{L(\theta\mid\y)}\;\ap{f(\theta)}}{\cancel{f(\y)}}$$
$$\po{f(\theta\mid\y)}\propto\ve{L(\theta\mid\y)}\cdot\ap{f(\theta)}$$
+ Reemplazamos con lo que salió de los pasos 2 y 3
$$\po{f(\theta\mid\y)}\propto\ve{\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}\cdot\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}$$
+ Juntamos los términos de la misma base (se suman los exponentes)
$$\po{f(\theta\mid\y)}\propto \theta^{\ve{\sum y_i}+\ap{\alpha}-1}(1-\theta)^{\ve{n-\sum y_i}+\ap{\beta}-1}$$
$$\po{f(\theta\mid\y)}\propto \theta^{(\ap{\alpha}+\ve{\sum y_i})-1}(1-\theta)^{(\ap{\beta}+\ve{n-\sum y_i})-1}$$
+ Queda: es el núcleo de una Beta: se leen los parámetros en los exponentes
$$\boxed{\po{\theta\mid\y\sim \mathcal{BE}(\alpha_n=\ap{\alpha}+\ve{\textstyle\sum y_i},\;\beta_n=\ap{\beta}+\ve{n-\textstyle\sum y_i})}}$$
$$\po{f(\theta\mid\y)=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1}}$$
:::

### 6. Ejemplo 3: Poisson con priori Gamma

![foto 5](fotos-revisados/08-261203-WA0132.jpg)

> **Enunciado** (diapositiva 9)
>
> Suponga que se toma una muestra aleatoria de tamaño $n$ desde la distribución $y\mid\lambda\sim\mathcal P(\lambda)$ y que a priori $\lambda\sim\mathcal G(\alpha,\beta)$. Hallar la distribución posterior.

:::dist
Fundamental @ P @ y\mid\lambda @ \lambda
A priori @ G @ \lambda @ \alpha @ \beta
Posterior @ G @ \lambda\mid\underline{y} @ \alpha_n @ \beta_n
:::

**Variable**

$y$: número de eventos ocurridos en un intervalo.

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

**Dominio:** $y\in\{0,1,2,\dots\}$. **Parámetro:** $\lambda$, número medio de eventos, $\lambda>0$

:::paso f Paso 1. Dist. fundamental
? saber cómo se genera **una** observación.
+ Partimos de
$$\fu{f(y\mid\lambda)=\frac{e^{-\lambda}\lambda^{y}}{y!}},\qquad y=0,1,2,\dots$$
:::

:::paso v Paso 2. Verosimilitud
? la información de **toda** la muestra sobre $\lambda$.
+ Partimos del producto de las fundamentales (las observaciones son independientes)
$$\ve{L(\lambda\mid\y)}=\prod_{i=1}^n\fu{f(y_i\mid \lambda)}$$
+ Reemplazamos la fundamental, una vez por observación
$$\ve{L(\lambda\mid\y)}=\fu{\frac{e^{-\lambda}\lambda^{y_1}}{y_1!}}\cdot\fu{\frac{e^{-\lambda}\lambda^{y_2}}{y_2!}}\cdots\fu{\frac{e^{-\lambda}\lambda^{y_n}}{y_n!}}$$
+ Juntamos las bases iguales (se suman los exponentes)
$$\ve{L(\lambda\mid\y)}=\frac{e^{-n\lambda}\lambda^{\sum y_i}}{\prod y_i!}$$
+ Tachamos lo que **no depende de** $\lambda$ (el producto de factoriales), y el = pasa a ∝
$$\ve{L(\lambda\mid\y)}=\frac{\ve{e^{-n\lambda}\lambda^{\sum y_i}}}{\cancel{\prod y_i!}}$$
+ Queda
$$\boxed{\ve{L(\lambda\mid\y)\propto e^{-n\lambda}\lambda^{\sum y_i}}}$$
:::

:::paso a Paso 3. Dist. a priori
? lo que se sabe de $\lambda$ antes de ver los datos. Solo importa la parte que tiene $\lambda$.
+ Partimos de la Gamma completa
$$\ap{f(\lambda)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\lambda^{\alpha-1}e^{-\beta\lambda}}\qquad \lambda>0$$
+ Tachamos la constante: **no depende de** $\lambda$
$$\ap{f(\lambda)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;\ap{\lambda^{\alpha-1}e^{-\beta\lambda}}$$
+ Queda (al quitar la constante, el = pasa a ∝)
$$\boxed{\ap{f(\lambda)\propto \lambda^{\alpha-1}e^{-\beta\lambda}}}$$
:::

:::paso p Paso 4. Dist. posterior
? $\po{f(\lambda\mid\y)}$, que todavía no conocemos: lo que se sabe de $\lambda$ después de ver los datos.
+ Partimos del teorema de Bayes
$$\po{f(\lambda\mid\y)}=\frac{\ve{L(\lambda\mid\y)}\;\ap{f(\lambda)}}{f(\y)}$$
+ Tachamos el denominador: **no depende de** $\lambda$
$$\po{f(\lambda\mid\y)}=\frac{\ve{L(\lambda\mid\y)}\;\ap{f(\lambda)}}{\cancel{f(\y)}}$$
$$\po{f(\lambda\mid\y)}\propto\ve{L(\lambda\mid\y)}\cdot\ap{f(\lambda)}$$
+ Reemplazamos con lo que salió de los pasos 2 y 3
$$\po{f(\lambda\mid\y)}\propto\ve{e^{-n\lambda}\lambda^{\sum y_i}}\cdot\ap{\lambda^{\alpha-1}e^{-\beta\lambda}}$$
+ Juntamos los términos de la misma base (se suman los exponentes)
$$\po{f(\lambda\mid\y)}\propto \lambda^{\ve{\sum y_i}+\ap{\alpha}-1}\,e^{-\ve{n}\lambda-\ap{\beta}\lambda}$$
$$\po{f(\lambda\mid\y)}\propto \lambda^{(\ap{\alpha}+\ve{\sum y_i})-1}\,e^{-(\ap{\beta}+\ve{n})\lambda}$$
+ Queda: es el núcleo de una Gamma
$$\boxed{\po{\lambda\mid\y\sim \mathcal G(\alpha_n=\ap{\alpha}+\ve{\textstyle\sum y_i},\;\beta_n=\ap{\beta}+\ve{n})}}$$
$$\po{f(\lambda\mid\y)=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\lambda^{\alpha_n-1}e^{-\beta_n \lambda}}$$
:::

## Distribución predictiva posterior

### 7. Definición

Sirve para predecir una observación futura $\tilde y$ (o una suma o promedio de varias):

$$\pr{f(\tilde y\mid\underline{y})}=\begin{cases}\sum_{\theta} \fu{f(\tilde y\mid\theta)}\po{f(\theta\mid\underline{y})} & \theta\text{ discreto}\\[4pt] \int \fu{f(\tilde y\mid\theta)}\po{f(\theta\mid\underline{y})}\,d\theta & \theta\text{ continuo}\end{cases}$$

**De dónde sale:** se suma o integra $\theta$ en la conjunta de $\tilde y$ y $\theta$, y se usa que, conocido $\theta$, lo nuevo no depende de la muestra: $f(\tilde y\mid\theta,\underline{y})=f(\tilde y\mid\theta)$.

$$\pr{f(\tilde y\mid\underline{y})}=\int f(\tilde y,\theta\mid\underline{y})\,d\theta=\int\underbrace{f(\tilde y\mid\theta,\underline{y})}_{\fu{f(\tilde y\mid\theta)}}\,\po{f(\theta\mid\underline{y})}\,d\theta$$

**Truco que se repite en todo el curso:** dentro de la integral queda el núcleo de una distribución conocida; se completa su constante para que integre 1.

### 8. Ejemplo 4: predictiva del modelo Bernoulli

> **Enunciado** (diapositiva 11)
>
> Considerar el modelo Bernoulli del ejemplo 2. Hallar la distribución predictiva posterior para $\tilde y=\tilde y_i$, un nuevo ensayo de Bernoulli.

:::dist
Fundamental @ B @ \tilde y\mid\theta @ \theta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
:::

> [!note] Desarrollo añadido en la revisión: no apareció en las fotos transcritas.

**Variable**

$\tilde y$: resultado de un nuevo ensayo (1 = éxito, 0 = fracaso).

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

**Dominio:** $\tilde y\in\{0,1\}$

:::paso f Paso 1. Dist. fundamental de lo nuevo
? cómo se genera el ensayo **nuevo**. Escenario: una observación.
+ Partimos de
$$\fu{f(\tilde y\mid\theta)=\theta^{\tilde y}(1-\theta)^{1-\tilde y}},\qquad\tilde y=0,1$$
:::

:::paso p Paso 2. Dist. posterior
? reutilizar lo que salió en el ejemplo 2.
+ Partimos de la posterior completa
$$\po{f(\theta\mid\y)=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1}}$$
:::

:::paso r Paso 3. Dist. predictiva posterior
? cómo se comportará algo **nuevo**, sin que aparezca el parámetro.
+ Partimos de la fórmula (parámetro continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_{0}^1\fu{f(\tilde y\mid \theta)}\;\po{f(\theta\mid\y)}\;d\theta$$
+ Reemplazamos: la fundamental de $\tilde y$ y la posterior
$$\pr{f(\tilde y\mid\y)}=\int_{0}^1\fu{\theta^{\tilde y}(1-\theta)^{1-\tilde y}}\cdot\po{\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1}}\,d\theta$$
+ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**
$$\pr{f(\tilde y\mid\y)}=\po{\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}}\int_{0}^1\fu{\theta^{\tilde y}(1-\theta)^{1-\tilde y}}\,\po{\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1}}\,d\theta$$
+ Juntamos lo que quedó adentro
$$\pr{f(\tilde y\mid\y)}=\po{\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}}\int_{0}^1\theta^{(\alpha_n+\tilde y)-1}(1-\theta)^{(\beta_n+1-\tilde y)-1}\,d\theta$$
+ La integral: quedó la forma de una Beta con $a=\alpha_n+\tilde y$ y $b=\beta_n+1-\tilde y$, y se sabe que
$$\int_0^1\theta^{a-1}(1-\theta)^{b-1}d\theta=\frac{\Gamma(a)\Gamma(b)}{\Gamma(a+b)}$$
$$\pr{f(\tilde y\mid\y)}=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\cdot\frac{\Gamma(\alpha_n+\tilde y)\,\Gamma(\beta_n+1-\tilde y)}{\Gamma(\alpha_n+\beta_n+1)}$$
+ Evaluamos en $\tilde y=1$ usando $\Gamma(a+1)=a\,\Gamma(a)$
$$\pr{f(1\mid\y)}=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\cdot\frac{\alpha_n\Gamma(\alpha_n)\,\Gamma(\beta_n)}{(\alpha_n+\beta_n)\Gamma(\alpha_n+\beta_n)}$$
+ Tachamos las gammas que están arriba y abajo
$$\pr{f(1\mid\y)}=\frac{\cancel{\Gamma(\alpha_n+\beta_n)}}{\cancel{\Gamma(\alpha_n)}\,\cancel{\Gamma(\beta_n)}}\cdot\frac{\alpha_n\cancel{\Gamma(\alpha_n)}\,\cancel{\Gamma(\beta_n)}}{(\alpha_n+\beta_n)\cancel{\Gamma(\alpha_n+\beta_n)}}=\frac{\alpha_n}{\alpha_n+\beta_n}$$
+ Evaluamos en $\tilde y=0$ y tachamos igual, ahora con $\Gamma(\beta_n+1)=\beta_n\Gamma(\beta_n)$
$$\pr{f(0\mid\y)}=\frac{\cancel{\Gamma(\alpha_n+\beta_n)}}{\cancel{\Gamma(\alpha_n)}\,\cancel{\Gamma(\beta_n)}}\cdot\frac{\cancel{\Gamma(\alpha_n)}\,\beta_n\cancel{\Gamma(\beta_n)}}{(\alpha_n+\beta_n)\cancel{\Gamma(\alpha_n+\beta_n)}}=\frac{\beta_n}{\alpha_n+\beta_n}$$
+ Queda, juntando los dos valores (suman 1)
$$\boxed{\pr{f(\tilde y\mid\y)=\left(\frac{\alpha_n}{\alpha_n+\beta_n}\right)^{\tilde y}\left(\frac{\beta_n}{\alpha_n+\beta_n}\right)^{1-\tilde y}}},\quad\tilde y=0,1$$
:::

$$\boxed{\pr{\tilde y\mid\y\sim\mathcal B\left(\frac{\alpha_n}{\alpha_n+\beta_n}\right)}}$$

### 9. Ejemplo 5: predictiva del modelo Poisson (binomial negativa)

![foto 8](fotos-revisados/11-261203-WA0134.jpg)

> **Enunciado** (diapositiva 11)
>
> Considerar el modelo de Poisson del ejemplo 3. Hallar la distribución predictiva posterior para $\tilde y=\sum_{i=1}^m\tilde y_i$, el número total de eventos de interés en una nueva muestra $\tilde y_1,\dots,\tilde y_m$. Asumir que $\alpha$ es un número entero.

:::dist
Fundamental @ P @ \tilde y\mid\lambda @ m\lambda
Posterior @ G @ \lambda\mid\underline{y} @ \alpha_n @ \beta_n
Binomial negativa (forma general) @ BN @ x @ a @ b
:::

**Variable**

$\tilde y$: número total de eventos en $m$ nuevas observaciones.

$$\underline{y}=(y_1,y_2,\dots,y_n),\qquad \tilde y=\sum_{i=1}^m\tilde y_i$$

**Dominio:** $\tilde y\in\{0,1,2,\dots\}$

Se quiere el total $\tilde y=\sum_{i=1}^m\tilde y_i$.

:::paso f Paso 1. Dist. fundamental de lo nuevo
? el **total** de $m$ observaciones nuevas. Escenario: la suma. Que sea $\mathcal P(m\lambda)$ no está en las diapositivas: se deduce.
+ Partimos de dos observaciones: el total es $x$ si la primera vale $j$ y la segunda $x-j$
$$\sum_{j=0}^x\fu{\frac{e^{-\lambda}\lambda^j}{j!}}\cdot\fu{\frac{e^{-\lambda}\lambda^{x-j}}{(x-j)!}}=\frac{e^{-2\lambda}}{x!}\sum_{j=0}^x\binom xj\lambda^j\lambda^{x-j}$$
+ La suma es el binomio $(\lambda+\lambda)^x$: queda una Poisson con media $2\lambda$. Cada observación añade otra $\lambda$, así que con $m$ la media es $m\lambda$
$$\frac{e^{-2\lambda}(2\lambda)^x}{x!}\;\Rightarrow\;\fu{\tilde y\mid\lambda\sim\mathcal P(m\lambda)}$$
+ Queda
$$\fu{f(\tilde y\mid\lambda)=\frac{e^{-m\lambda}(m\lambda)^{\tilde y}}{\tilde y!}},\qquad\tilde y=0,1,2,\dots$$
:::

:::paso p Paso 2. Dist. posterior
? reutilizar lo que salió en el ejemplo 3.
+ Partimos de la posterior completa
$$\po{f(\lambda\mid\y)=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\lambda^{\alpha_n-1}e^{-\beta_n \lambda}}$$
:::

:::paso r Paso 3. Dist. predictiva posterior
? cómo se comportará algo **nuevo**, sin que aparezca el parámetro.
+ Partimos de la fórmula (parámetro continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{f(\tilde y\mid \lambda)}\;\po{f(\lambda\mid\y)}\;d\lambda$$
+ Reemplazamos: la fundamental de $\tilde y$ y la posterior
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{\frac{e^{-m\lambda}(m\lambda)^{\tilde y}}{\tilde y!}}\cdot\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\lambda^{\alpha_n-1}e^{-\beta_n \lambda}}\,d\lambda$$
+ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**
$$\pr{f(\tilde y\mid\y)}=\fu{\frac{m^{\tilde y}}{\tilde y!}}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\fu{e^{-m\lambda}\lambda^{\tilde y}}\,\po{\lambda^{\alpha_n-1}e^{-\beta_n\lambda}}\,d\lambda$$
+ Juntamos lo que quedó adentro
$$\pr{f(\tilde y\mid\y)}=\fu{\frac{m^{\tilde y}}{\tilde y!}}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\lambda^{(\tilde y+\alpha_n)-1}\,e^{-(\fu{m}+\po{\beta_n})\lambda}\,d\lambda$$
+ La integral: adentro quedó la forma de una Gamma, $\lambda^{a-1}e^{-b\lambda}$, con $a=\tilde y+\alpha_n$ y $b=m+\beta_n$, y se sabe que
$$\int_0^\infty \lambda^{a-1}e^{-b\lambda}\,d\lambda=\frac{\Gamma(a)}{b^a}$$
$$\pr{f(\tilde y\mid\y)}=\frac{m^{\tilde y}}{\tilde y!}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\tilde y+\alpha_n)}{(m+\beta_n)^{\tilde y+\alpha_n}}$$
+ Ordenamos: como $\alpha$ es entero, $\alpha_n=\alpha+\sum y_i$ también lo es y las gammas forman un combinatorio, y se separa la potencia de $(m+\beta_n)$
$$\pr{f(\tilde y\mid\y)}=\underbrace{\frac{\Gamma(\tilde y+\alpha_n)}{\tilde y!\,\Gamma(\alpha_n)}}_{\binom{\tilde y+\alpha_n-1}{\alpha_n-1}}\left(\frac{\beta_n}{m+\beta_n}\right)^{\alpha_n}\left(\frac{m}{m+\beta_n}\right)^{\tilde y}$$
+ Dividimos arriba y abajo entre $m$
$$\frac{\beta_n}{m+\beta_n}=\frac{\beta_n/m}{1+\beta_n/m},\qquad\frac{m}{m+\beta_n}=\frac{1}{1+\beta_n/m}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\binom{\tilde y+\alpha_n-1}{\alpha_n-1}\left(\frac{\beta_n/m}{\beta_n/m+1}\right)^{\alpha_n}\left(\frac{1}{\beta_n/m+1}\right)^{\tilde y}}}$$
:::

$$\boxed{\pr{\tilde y\mid\y\sim\mathcal{BN}\left(\alpha_n,\;\frac{\beta_n}{m}\right)}}$$

### 10. Predictiva del modelo exponencial (Pareto)

![foto 9](fotos-revisados/09-261210-WA0017.jpg)

:::dist
Fundamental @ E @ \tilde y\mid\theta @ \theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
:::

**Variable**

$\tilde y$: nueva observación del tiempo hasta que ocurre un evento.

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

Este caso no está en las diapositivas: se deduce. Se quiere la predictiva de $\tilde y$ y la distribución de $\tilde w=\tilde y+\beta_n$.

**Dominio:** $\tilde y>0$. **Parámetro:** $\theta$, tasa, $\theta>0$

:::paso f Paso 1. Dist. fundamental de lo nuevo
? cómo se genera la observación **nueva**.
+ Partimos de
$$\fu{f(\tilde y\mid\theta)=\theta e^{-\theta\tilde y}},\qquad\tilde y>0$$
:::

:::paso p Paso 2. Dist. posterior
? la posterior de la tasa, con priori $\ap{\mathcal G(\alpha,\beta)}$.
+ Partimos de verosimilitud × priori
$$\po{f(\theta\mid\y)}\propto\ve{\theta^ne^{-\theta\sum y_i}}\cdot\ap{\theta^{\alpha-1}e^{-\beta\theta}}=\theta^{(\ap\alpha+\ve n)-1}e^{-(\ap\beta+\ve{\sum y_i})\theta}$$
+ Queda: es el núcleo de una Gamma con $\alpha_n=\alpha+n$ y $\beta_n=\beta+\sum y_i$
$$\po{f(\theta\mid\y)=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}$$
:::

:::paso r Paso 3. Dist. predictiva posterior
? cómo se comportará algo **nuevo**, sin que aparezca el parámetro.
+ Partimos de la fórmula (parámetro continuo: integral)
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{f(\tilde y\mid \theta)}\;\po{f(\theta\mid\y)}\;d\theta$$
+ Reemplazamos: la fundamental de $\tilde y$ y la posterior
$$\pr{f(\tilde y\mid\y)}=\int_{0}^\infty\fu{\theta e^{-\theta\tilde y}}\cdot\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}\,d\theta$$
+ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**
$$\pr{f(\tilde y\mid\y)}=\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\fu{\theta e^{-\theta\tilde y}}\,\po{\theta^{\alpha_n-1}e^{-\beta_n\theta}}\,d\theta$$
+ Juntamos lo que quedó adentro
$$\pr{f(\tilde y\mid\y)}=\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\theta^{(\alpha_n+1)-1}\,e^{-(\fu{\tilde y}+\po{\beta_n})\theta}\,d\theta$$
+ La integral: adentro quedó la forma de una Gamma, $\theta^{a-1}e^{-b\theta}$, con $a=\alpha_n+1$ y $b=\tilde y+\beta_n$, y se sabe que
$$\int_0^\infty \theta^{a-1}e^{-b\theta}\,d\theta=\frac{\Gamma(a)}{b^a}$$
$$\pr{f(\tilde y\mid\y)}=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+1)}{(\tilde y+\beta_n)^{\alpha_n+1}}$$
+ Reemplazamos $\Gamma(\alpha_n+1)=\alpha_n\,\Gamma(\alpha_n)$
$$\pr{f(\tilde y\mid\y)}=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\alpha_n\Gamma(\alpha_n)}{(\tilde y+\beta_n)^{\alpha_n+1}}$$
+ Tachamos lo que está **arriba y abajo** (se simplifica, el = se mantiene)
$$\pr{f(\tilde y\mid\y)}=\frac{\beta_n^{\alpha_n}}{\cancel{\Gamma(\alpha_n)}}\cdot\frac{\alpha_n\cancel{\Gamma(\alpha_n)}}{(\tilde y+\beta_n)^{\alpha_n+1}}$$
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde y+\beta_n)^{\alpha_n+1}}}},\quad\tilde y>0$$
:::

:::paso r Paso 4. Cambio de variable
? la distribución de $\tilde w=\tilde y+\beta_n$. No está en las diapositivas: se deduce.
+ Partimos de la fórmula del cambio de variable
$$f(\tilde w\mid\y)=\pr{f_{\tilde y}\big(\tilde y(\tilde w)\mid\y\big)}\left|\frac{d\tilde y}{d\tilde w}\right|$$
+ Reemplazamos: primero se despeja $\tilde y$ y se deriva
$$\tilde y=\tilde w-\beta_n,\qquad \frac{d\tilde y}{d\tilde w}=1$$
$$f(\tilde w\mid\y)=\pr{\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde w-\beta_n+\beta_n)^{\alpha_n+1}}}$$
+ Tachamos lo que se anula o se simplifica
$$f(\tilde w\mid\y)=\pr{\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde w\,\cancel{-\beta_n}\,\cancel{+\beta_n})^{\alpha_n+1}}}$$
+ Como $\tilde y>0$, entonces $\tilde w>\beta_n$. Es la densidad Pareto que da el enunciado de la pregunta 17 de la práctica. Queda
$$\boxed{\pr{\tilde w\mid\y\sim\text{Pareto}(\alpha_n,\beta_n)}},\qquad\tilde w>\beta_n$$
:::

## Práctica Dirigida 1

### 11. Ejercicio 4e: predictiva de una suma, con θ discreto

![foto 10](fotos-revisados/17-261203-WA0121.jpg)

:::dist
Fundamental @ E @ y\mid\theta @ \theta
Gamma (forma general) @ G @ x @ a @ b
:::

**Variable**

$y$: observación con distribución exponencial.

**Dominio:** $y>0$. **Parámetro:** $\theta\in\{1,2,3\}$

Se observó $y=2$ y se quiere predecir la suma $\tilde y=\sum_{i=1}^m\tilde y_i$.

**Dist. fundamental:** $\fu{y\mid\theta\sim\mathcal E(\theta)}$, con $\fu{f(y\mid\theta)=\theta e^{-\theta y}}$

**Dist. a priori:** $\ap{f(\theta)=0.2,\;0.3,\;0.5}$ para $\theta=1,2,3$.

**Dist. posterior:** como $y=2$ es el único dato, la fundamental es también la verosimilitud.

$$\po{f(\theta\mid y=2)}=\frac{\fu{\theta e^{-2\theta}}\,\ap{f(\theta)}}{\sum_{\theta=1}^3\fu{\theta e^{-2\theta}}\,\ap{f(\theta)}}$$

> [!note] Añadido en la revisión, la posterior no se ve en la foto: da 0.648, 0.263 y 0.089 para θ = 1, 2, 3. Cuadra con la respuesta de la práctica, Pr(θ>1 | y=2) = 0.3521.

**Dist. predictiva posterior.** Para observaciones independientes, $\fu{\tilde y\mid\theta\sim\mathcal G(m,\theta)}$. No está en las diapositivas: se deduce en la pregunta 4 de la práctica resuelta.

$$\fu{f(\tilde y\mid\theta)=\frac{\theta^m}{\Gamma(m)}\,\tilde y^{\,m-1}e^{-\theta\tilde y}},\qquad\tilde y>0$$

$$\pr{f(\tilde y\mid y)}=\sum_{\theta=1}^{3}\fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid y)}$$

Reemplazando la posterior y sacando lo que no depende de θ:

$$\boxed{\pr{\begin{gathered}f(\tilde y\mid y=2)=\frac{\tilde y^{m-1}}{\Gamma(m)}\big[0.6479e^{-\tilde y}\\+0.2631(2^m)e^{-2\tilde y}\\+0.0890(3^m)e^{-3\tilde y}\big]\end{gathered}}}$$

### 12. Ejercicio 11: verosimilitud del modelo Laplace

![foto 11](fotos-revisados/13-261210-WA0013.jpg)

:::dist
Fundamental @ La @ y\mid\theta @ 0 @ \theta
:::

**Variable**

$y$: observación con distribución de Laplace centrada en cero.

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

**Dominio:** $y\in\mathbb{R}$. **Parámetro:** $\theta$, escala, $\theta>0$

**Dist. fundamental**

$$\fu{f(y\mid\theta)=\frac{1}{2\theta}\exp\left\{-\frac{|y|}{\theta}\right\}},\qquad y\in\mathbb R$$

**F.V.**

$$\ve{L(\theta\mid\underline{y})}=\prod_{i=1}^n\fu{\frac{1}{2\theta}\exp\left\{-\frac{|y_i|}{\theta}\right\}}=(2\theta)^{-n}\exp\left\{-\frac{\sum|y_i|}{\theta}\right\}$$

Se tacha $2^{-n}$, que no depende de $\theta$:

$$\boxed{\ve{L(\theta\mid\underline{y})\propto\theta^{-n}\exp\left\{-\frac{\sum|y_i|}{\theta}\right\}}}$$

### 13. Ejercicio 12: variable transformada con distribución Pareto

![foto 12](fotos-revisados/12-261203-WA0091.jpg)

:::dist
= Fundamental, la del enunciado @ \fu{f(y\mid\sigma)=\frac y\sigma\exp\left\{-\frac{y^2}{2\sigma}\right\}},\quad y>0
A priori @ GI @ \sigma @ \alpha @ \beta
:::

**Variable**

$y$: observación con la distribución del enunciado (tipo Rayleigh).

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

**Dominio:** $y>0$. **Parámetro:** $\sigma>0$

**Dist. fundamental**

$$\fu{f(y\mid\sigma)=\frac{y}{\sigma}\exp\left\{-\frac{y^2}{2\sigma}\right\}},\qquad y>0$$

**F.V.** (se tacha $\prod y_i$, que no depende de $\sigma$)

$$\ve{L(\sigma\mid\underline{y})}=\prod_{i=1}^n\fu{\frac{y_i}{\sigma}\exp\left\{-\frac{y_i^2}{2\sigma}\right\}}\propto\ve{\sigma^{-n}\exp\left\{-\frac{\sum y_i^2}{2\sigma}\right\}}$$

**Dist. a priori:** $\ap{f(\sigma)\propto\sigma^{-(\alpha+1)}e^{-\beta/\sigma}}$

**Dist. posterior**

$$\po{f(\sigma\mid\underline{y})}\propto\sigma^{-(\ap\alpha+\ve n+1)}\exp\left\{-\frac{\ap\beta+\ve{\frac12\sum y_i^2}}{\sigma}\right\}$$

$$\boxed{\po{\sigma\mid\underline{y}\sim\mathcal{GI}\left(\alpha_n=\alpha+n,\;\beta_n=\beta+\tfrac12\textstyle\sum y_i^2\right)}}$$

**Dist. predictiva posterior**

$$\pr{f(\tilde y\mid\underline{y})}=\int_0^\infty\fu{\frac{\tilde y}{\sigma}e^{-\tilde y^2/(2\sigma)}}\cdot\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\sigma^{-(\alpha_n+1)}e^{-\beta_n/\sigma}}\,d\sigma$$

Sale lo que no tiene $\sigma$ y adentro queda la forma de una gamma inversa con $a=\alpha_n+1$ y $b=\frac{\tilde y^2}{2}+\beta_n$, cuya integral es $\Gamma(a)/b^a$:

$$\pr{f(\tilde y\mid\underline{y})}=\tilde y\,\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\int_0^\infty\sigma^{-(\alpha_n+1+1)}\exp\left\{-\frac{\tilde y^2/2+\beta_n}{\sigma}\right\}d\sigma$$

$$\pr{f(\tilde y\mid\underline{y})}=\tilde y\;\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+1)}{\left(\frac{\tilde y^2}{2}+\beta_n\right)^{\alpha_n+1}}=\frac{\alpha_n\beta_n^{\alpha_n}\,\tilde y}{\left(\frac{\tilde y^2}{2}+\beta_n\right)^{\alpha_n+1}},\qquad\tilde y>0$$

**Probar** que $\tilde w=\frac{\tilde y^2}{2}+\beta_n$ es Pareto. No está en las diapositivas: se deduce. Se despeja $\tilde y=\sqrt{2(\tilde w-\beta_n)}$ y el jacobiano es:

$$\frac{d\tilde y}{d\tilde w}=\frac{1}{\sqrt{2(\tilde w-\beta_n)}}=\frac{1}{\tilde y}$$

Al multiplicar, el $\tilde y$ se cancela:

$$\pr{f(\tilde w\mid\underline{y})}=\frac{\alpha_n\,\beta_n^{\alpha_n}\,\cancel{\tilde y}}{\tilde w^{\alpha_n+1}}\cdot\frac{1}{\cancel{\tilde y}}=\frac{\alpha_n\,\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}},\qquad\tilde w>\beta_n$$

$$\boxed{\pr{\tilde w\mid\underline{y}\sim\text{Pareto}(\alpha_n,\beta_n)}}$$

### 14. Ejercicio 14: Poisson con exposición

![foto 13](fotos-revisados/16-261203-WA0241.jpg)

:::dist
Fundamental @ P @ y_i\mid\theta @ t_i\theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
:::

**Variable**

$y_i$: número de eventos en la unidad $i$, que tuvo una exposición $t_i$.

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

**Dominio:** $y_i\in\{0,1,2,\dots\}$. **Parámetro:** $\theta$, tasa, $\theta>0$

**a)**

**Dist. fundamental:** $\fu{y_i\mid\theta\sim\mathcal P(t_i\theta)}$, con $t_i$ conocidos.

**F.V.** (se tachan los $t_i^{y_i}$ y los factoriales, que no dependen de $\theta$)

$$\ve{L(\theta\mid\underline{y})}=\prod_{i=1}^n\fu{\frac{(t_i\theta)^{y_i}e^{-t_i\theta}}{y_i!}}\propto\ve{\theta^{\sum y_i}\exp\left\{-\theta\sum t_i\right\}}$$

**Dist. a priori:** $\ap{\theta\sim\mathcal G(\alpha,\beta)}$, con núcleo $\ap{\theta^{\alpha-1}e^{-\beta\theta}}$

**Dist. posterior**

$$\po{f(\theta\mid\underline{y})}\propto\ve{\theta^{\sum y_i}e^{-\theta\sum t_i}}\cdot\ap{\theta^{\alpha-1}e^{-\beta\theta}}=\theta^{(\ap\alpha+\ve{\sum y_i})-1}e^{-(\ap\beta+\ve{\sum t_i})\theta}$$

$$\boxed{\po{\theta\mid\underline{y}\sim\mathcal G\left(\alpha_n=\alpha+\textstyle\sum y_i,\;\;\beta_n=\beta+\sum t_i\right)}}$$

**b)**

**Dist. predictiva posterior** para una nueva observación con exposición $\tilde t$ (la práctica no la pide; es de la pizarra):

$$\pr{f(\tilde y\mid\underline{y})}=\int_0^\infty\fu{\frac{(\tilde t\theta)^{\tilde y}e^{-\tilde t\theta}}{\tilde y!}}\;\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\theta^{\alpha_n-1}e^{-\beta_n\theta}}\,d\theta$$

Sale lo que no tiene $\theta$ y se juntan las potencias:

$$\pr{f(\tilde y\mid\underline{y})}=\frac{\tilde t^{\,\tilde y}}{\tilde y!}\cdot\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\int_0^\infty\theta^{(\tilde y+\alpha_n)-1}e^{-(\tilde t+\beta_n)\theta}\,d\theta$$

Con $\alpha^*=\tilde y+\alpha_n$ y $\beta^*=\tilde t+\beta_n$, la integral es un núcleo Gamma y vale $\Gamma(\alpha^*)/(\beta^*)^{\alpha^*}$:

$$\pr{f(\tilde y\mid\underline{y})}=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\tilde t^{\,\tilde y}}{\tilde y!}\cdot\frac{\Gamma(\alpha^*)}{(\beta^*)^{\alpha^*}}$$

> [!note] Añadido en la revisión: la pizarra llega hasta aquí. Reordenando como en el ejemplo 5 (con $\alpha_n$ entero), $\tilde y\mid\underline{y}\sim\mathcal{BN}(\alpha_n,\beta_n/\tilde t)$.

### 15. Ejercicio 15: Binomial con priori Beta

![foto 14](fotos-revisados/15-261203-WA0142.jpg)

:::dist
Fundamental @ BI @ y_i\mid\theta @ N_i @ \theta
A priori @ BE @ \theta @ \alpha @ \beta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
:::

**Variable**

$y_i$: número de éxitos en los $N_i$ ensayos de la observación $i$.

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

**Dominio:** $y_i\in\{0,1,\dots,N_i\}$. **Parámetro:** $\theta$, probabilidad de éxito, $0\le\theta\le1$

**Dist. fundamental:** $\fu{y_i\mid\theta\sim\mathcal{BI}(N_i,\theta)}$, con $N_i$ conocidos.

**F.V.** (se tachan los combinatorios, que no dependen de $\theta$)

$$\ve{L(\theta\mid\underline{y})}=\prod_{i=1}^n\fu{\binom{N_i}{y_i}\theta^{y_i}(1-\theta)^{N_i-y_i}}\propto\ve{\theta^{\sum y_i}(1-\theta)^{\sum(N_i-y_i)}}$$

**Dist. a priori:** $\ap{\theta\sim\mathcal{BE}(\alpha,\beta)}$, con núcleo $\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}$

**Dist. posterior**

$$\po{f(\theta\mid\underline{y})}\propto\theta^{(\ap\alpha+\ve{\sum y_i})-1}(1-\theta)^{(\ap\beta+\ve{\sum(N_i-y_i)})-1}$$

$$\boxed{\po{\theta\mid\underline{y}\sim\mathcal{BE}\left(\alpha_n=\alpha+\textstyle\sum y_i,\;\;\beta_n=\beta+\sum(N_i-y_i)\right)}}$$

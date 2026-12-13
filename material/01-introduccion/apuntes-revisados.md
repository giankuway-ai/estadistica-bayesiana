# Introducción: apuntes revisados


## Teorema de Bayes

### 1. El teorema y sus piezas

![foto 1](fotos-revisados/01-261203-WA0139.jpg)

Para dos eventos $A$ y $B$ con $\Pr(B)>0$:

$$\po{\Pr(A\mid B)}=\frac{\fu{\Pr(B\mid A)}\,\ap{\Pr(A)}}{\Pr(B)}$$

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

Una señal (0 o 1) pasa por dos relevadores. Cada uno la invierte con probabilidad 0.10, de forma independiente. El 60 % de las señales enviadas son 1. **Si se recibe un 1, ¿cuál es la probabilidad de que se haya enviado un 1?**

Sean $A_j$: se envía $j$; $B_j$: se recibe $j$; $I_k$: el relevador $k$ invierte.

Se recibe algo distinto de lo enviado solo si invierte **exactamente uno**:

$$\fu{\Pr(B_1\mid A_0)}=\Pr(I_1)\Pr(I_2^c)+\Pr(I_1^c)\Pr(I_2)=(0.1)(0.9)+(0.9)(0.1)=0.18$$

$$\fu{\Pr(B_1\mid A_1)}=1-0.18=\fu{0.82}$$

Por Bayes:

$$\po{\Pr(A_1\mid B_1)}=\frac{\fu{(0.82)}\ap{(0.60)}}{\fu{(0.82)}\ap{(0.60)}+\fu{(0.18)}\ap{(0.40)}}=\po{\mathbf{0.8723}}$$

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

**Truco que se repite en todo el curso:** dentro de la integral queda el núcleo de una distribución conocida; se completa su constante para que integre 1.

### 8. Ejemplo 4: predictiva del modelo Bernoulli

:::dist
Fundamental @ B @ \tilde y\mid\theta @ \theta
Posterior @ BE @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
Predictiva @ B @ \tilde y\mid\underline{y} @ \frac{\alpha_n}{\alpha_n+\beta_n}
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
+ Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\left(\frac{\alpha_n}{\alpha_n+\beta_n}\right)^{\tilde y}\left(\frac{\beta_n}{\alpha_n+\beta_n}\right)^{1-\tilde y}}},\quad\tilde y=0,1$$
:::

$$\boxed{\pr{\tilde y\mid\y\sim\mathcal B\left(\frac{\alpha_n}{\alpha_n+\beta_n}\right)}}$$

### 9. Ejemplo 5: predictiva del modelo Poisson (binomial negativa)

![foto 8](fotos-revisados/11-261203-WA0134.jpg)

:::dist
Fundamental @ P @ \tilde y\mid\lambda @ m\lambda
Posterior @ G @ \lambda\mid\underline{y} @ \alpha_n @ \beta_n
Predictiva @ BN @ \tilde y\mid\underline{y} @ \alpha_n @ \beta_n/m
:::

**Variable**

$\tilde y$: número total de eventos en $m$ nuevas observaciones.

$$\underline{y}=(y_1,y_2,\dots,y_n),\qquad \tilde y=\sum_{i=1}^m\tilde y_i$$

**Dominio:** $\tilde y\in\{0,1,2,\dots\}$

Se quiere el total $\tilde y=\sum_{i=1}^m\tilde y_i$.

:::paso f Paso 1. Dist. fundamental de lo nuevo
? el **total** de $m$ observaciones nuevas. Escenario: la suma, por eso es $\mathcal P(m\lambda)$.
+ Partimos de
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
+ Ordenamos: con $\alpha_n$ entero las gammas forman un combinatorio, y se separa la potencia de $(m+\beta_n)$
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
Posterior @ G @ \theta\mid\underline{y} @ \alpha_n @ \beta_n
Resultado @ PA @ \tilde w\mid\underline{y} @ \alpha_n @ \beta_n
:::

**Variable**

$\tilde y$: nueva observación del tiempo hasta que ocurre un evento.

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

**Dominio:** $\tilde y>0$. **Parámetro:** $\theta$, tasa, $\theta>0$

:::paso f Paso 1. Dist. fundamental de lo nuevo
? cómo se genera la observación **nueva**.
+ Partimos de
$$\fu{f(\tilde y\mid\theta)=\theta e^{-\theta\tilde y}},\qquad\tilde y>0$$
:::

:::paso p Paso 2. Dist. posterior
? la posterior de la tasa.
+ Partimos de la Gamma completa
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
? la distribución de $\tilde w$, una transformación de $\tilde y$.
+ Partimos de la fórmula del cambio de variable
$$f(\tilde w\mid\y)=\pr{f_{\tilde y}\big(\tilde y(\tilde w)\mid\y\big)}\left|\frac{d\tilde y}{d\tilde w}\right|$$
+ Reemplazamos: primero se despeja $\tilde y$ y se deriva
$$\tilde y=\tilde w-\beta_n,\qquad \frac{d\tilde y}{d\tilde w}=1$$
$$f(\tilde w\mid\y)=\pr{\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde w-\beta_n+\beta_n)^{\alpha_n+1}}}$$
+ Tachamos lo que se anula o se simplifica
$$f(\tilde w\mid\y)=\pr{\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde w\,\cancel{-\beta_n}\,\cancel{+\beta_n})^{\alpha_n+1}}}$$
+ Queda
$$\boxed{\pr{\tilde w\mid\y\sim\text{Pareto}(\alpha_n,\beta_n)}},\qquad\tilde w>\beta_n$$
:::

## Práctica Dirigida 1

### 11. Ejercicio 4e: predictiva de una suma, con θ discreto

![foto 10](fotos-revisados/17-261203-WA0121.jpg)

:::dist
Fundamental @ E @ y\mid\theta @ \theta
Suma de m exponenciales @ G @ \tilde y\mid\theta @ m @ \theta
:::

**Variable**

$y$: observación con distribución exponencial.

**Dominio:** $y>0$. **Parámetro:** $\theta\in\{1,2,3\}$

Se observó $y=2$ y se quiere predecir la suma $\tilde y=\sum_{i=1}^m\tilde y_i$.

**Dist. muestral:** $y\mid\theta\sim\text{Exp}(\theta)$

**Dist. a priori:** $\theta\in\{1,2,3\}$ con probabilidades 0.2, 0.3 y 0.5.

**Dist. posterior:** $f(\theta\mid y)\propto\theta e^{-2\theta}f(\theta)$

> [!note] Añadido en la revisión, la posterior no se ve en la foto: da 0.648, 0.263 y 0.089 para θ = 1, 2, 3. Cuadra con la respuesta de la práctica, Pr(θ>1 | y=2) = 0.3521.

**Dist. predictiva posterior.** Para observaciones independientes, $\tilde y\mid\theta\sim\text{Gamma}(m,\theta)$:

$$f(\tilde y\mid\theta)=\frac{\theta^m}{\Gamma(m)}\,\tilde y^{\,m-1}e^{-\theta\tilde y},\qquad\tilde y>0$$

$$f(\tilde y\mid y)=\sum_{\theta=1}^{3}f(\tilde y\mid\theta)\,f(\theta\mid y)$$

### 12. Ejercicio 11: verosimilitud del modelo Laplace

![foto 11](fotos-revisados/13-261210-WA0013.jpg)

:::dist
Fundamental @ La @ y\mid\theta @ 0 @ \theta
:::

**Variable**

$y$: observación con distribución de Laplace centrada en cero.

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

**Dominio:** $y\in\mathbb{R}$. **Parámetro:** $\theta$, escala, $\theta>0$

**Dist. muestral**

$$f(y\mid\theta)=\frac{1}{2\theta}\exp\left\{-\frac{|y|}{\theta}\right\},\qquad y\in\mathbb R$$

**F.V.**

$$L(\theta\mid\underline{y})=\prod_{i=1}^n\frac{1}{2\theta}\exp\left\{-\frac{|y_i|}{\theta}\right\}=(2\theta)^{-n}\exp\left\{-\frac{\sum|y_i|}{\theta}\right\}$$

$$\boxed{L(\theta\mid\underline{y})\propto\theta^{-n}\exp\left\{-\frac{\sum|y_i|}{\theta}\right\}}$$

### 13. Ejercicio 12: variable transformada con distribución Pareto

![foto 12](fotos-revisados/12-261203-WA0091.jpg)

:::dist
A priori @ GI @ \sigma @ \alpha @ \beta
Resultado @ PA @ \tilde w\mid\underline{y} @ \alpha_n @ \beta_n
:::

**Variable**

$y$: observación con la distribución del enunciado (tipo Rayleigh).

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

**Dominio:** $y>0$. **Parámetro:** $\sigma>0$

$f(y\mid\sigma)=\dfrac{y}{\sigma}\exp\left\{-\dfrac{y^2}{2\sigma}\right\}$ con priori gamma inversa. La predictiva es:

$$f(\tilde y\mid\underline{y})=\tilde y\;\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+1)}{\left(\frac{\tilde y^2}{2}+\beta_n\right)^{\alpha_n+1}},\qquad\tilde y>0$$

**Probar** que $\tilde w=\frac{\tilde y^2}{2}+\beta_n$ es Pareto. Se despeja $\tilde y=\sqrt{2(\tilde w-\beta_n)}$ y el jacobiano es:

$$\frac{d\tilde y}{d\tilde w}=\frac{1}{\sqrt{2(\tilde w-\beta_n)}}=\frac{1}{\tilde y}$$

Al multiplicar, el $\tilde y$ se cancela:

$$f(\tilde w\mid\underline{y})=\frac{\alpha_n\,\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}},\qquad\tilde w>\beta_n$$

$$\boxed{\tilde w\mid\underline{y}\sim\text{Pareto}(\alpha_n,\beta_n)}$$

### 14. Ejercicio 14: Poisson con exposición

![foto 13](fotos-revisados/16-261203-WA0241.jpg)

:::dist
Fundamental @ P @ y_i\mid\theta @ t_i\theta
A priori @ G @ \theta @ \alpha @ \beta
Posterior @ G @ \theta\mid\underline{y} @ \alpha+\sum y_i @ \beta+\sum t_i
:::

**Variable**

$y_i$: número de eventos en la unidad $i$, que tuvo una exposición $t_i$.

$$\underline{y}=(y_1,y_2,\dots,y_n)$$

**Dominio:** $y_i\in\{0,1,2,\dots\}$. **Parámetro:** $\theta$, tasa, $\theta>0$

**a)**

**Dist. muestral:** $y_i\mid\theta\sim\text{Poisson}(t_i\theta)$, con $t_i$ conocidos.

**F.V.**

$$L(\theta\mid\underline{y})=\prod_{i=1}^n\frac{(t_i\theta)^{y_i}e^{-t_i\theta}}{y_i!}\propto\theta^{\sum y_i}\exp\left\{-\theta\sum t_i\right\}$$

**Dist. a priori:** $\theta\sim\text{Gamma}(\alpha,\beta)$

**Dist. posterior**

$$\boxed{\theta\mid\underline{y}\sim\text{Gamma}\left(\alpha_n=\alpha+\sum y_i,\;\;\beta_n=\beta+\sum t_i\right)}$$

**b)**

**Dist. predictiva posterior** para una nueva observación con exposición $\tilde t$:

$$f(\tilde y\mid\underline{y})=\int_0^\infty\frac{(\tilde t\theta)^{\tilde y}e^{-\tilde t\theta}}{\tilde y!}\;\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\theta^{\alpha_n-1}e^{-\beta_n\theta}\,d\theta$$

Con $\alpha^*=\tilde y+\alpha_n$ y $\beta^*=\tilde t+\beta_n$, la integral es un núcleo Gamma:

$$f(\tilde y\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\tilde t^{\,\tilde y}}{\tilde y!}\cdot\frac{\Gamma(\alpha^*)}{(\beta^*)^{\alpha^*}}$$

> [!note] Añadido en la revisión: la pizarra llega hasta aquí. Reordenando como en el ejemplo 5 (con $\alpha_n$ entero), $\tilde y\mid\underline{y}\sim\text{BinNeg}(\alpha_n,\beta_n/\tilde t)$.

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

**Dist. muestral:** $y_i\mid\theta\sim\text{Binomial}(N_i,\theta)$, con $N_i$ conocidos.

**F.V.**

$$L(\theta\mid\underline{y})=\prod_{i=1}^n\binom{N_i}{y_i}\theta^{y_i}(1-\theta)^{N_i-y_i}\propto\theta^{\sum y_i}(1-\theta)^{\sum(N_i-y_i)}$$

**Dist. a priori:** $\theta\sim\text{Beta}(\alpha,\beta)$

**Dist. posterior**

$$\boxed{\theta\mid\underline{y}\sim\text{Beta}\left(\alpha_n=\alpha+\sum y_i,\;\;\beta_n=\beta+\sum(N_i-y_i)\right)}$$

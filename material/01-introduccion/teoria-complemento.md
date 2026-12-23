## Introducción

### 0. Qué es la estadística bayesiana

La estadística es el estudio de la incertidumbre, y una forma de tratarla es con probabilidades. Hay tres enfoques:

| Definición | La probabilidad es |
|---|---|
| Clásica | casos favorables entre casos posibles, todos igual de probables |
| Frecuentista | la frecuencia en una secuencia hipotética de infinitas repeticiones |
| Bayesiana | una medida personal de lo que se sabe sobre un fenómeno |

El nombre viene del reverendo Thomas Bayes; su ensayo lo envió Richard Price a la Real Sociedad de Londres en 1763 y se publicó en 1764.

**El camino del capítulo**

[[a Lo que se sabía]] → [[f Llega un dato]] → [[p Lo que se sabe ahora]] → [[r Qué pasará después]]

Un mismo ejemplo responde todas las preguntas (pregunta 4 de la práctica: $y$ exponencial, $\theta\in\{1,2,3\}$ y se observa $y=2$):

| Pregunta | Se usa | Respuesta |
|---|---|---|
| ¿Qué se creía de θ? | [[a A priori]] | $\ap{\Pr(\theta>1)=0.8}$ |
| ¿Qué se cree después del dato? | [[p Posterior]] | $\po{\Pr(\theta>1\mid y=2)=0.3521}$ |
| ¿Cómo será una observación nueva? | [[r Predictiva]] | $\pr{\Pr(\tilde y\le3\mid y=2)=0.9671}$ |

El dato fue grande para una exponencial con tasa 2 o 3 (medias ½ y ⅓), así que la creencia se movió hacia $\theta=1$.

## La secuencia para resolver

### 0. De la fundamental a la predictiva

Todos los problemas son la misma cadena. Cada paso usa el anterior.

| Paso | Qué se hace | Fórmula |
|---|---|---|
| [[f 1. Fundamental]] | cómo se genera **una** observación | $\fu{f(y\mid\theta)}$ |
| [[v 2. Verosimilitud]] | se multiplica la fundamental de las $n$ | $\ve{L(\theta\mid\underline{y})}=\prod \fu{f(y_i\mid\theta)}$ |
| [[a 3. A priori]] | lo que se sabía de θ | $\ap{f(\theta)}$ |
| [[p 4. Posterior]] | verosimilitud × priori, y se reconoce el núcleo | $\po{f(\theta\mid\underline{y})}\propto \ve{L(\theta\mid\underline{y})}\,\ap{f(\theta)}$ |
| [[r 5. Predictiva]] | fundamental de lo **nuevo** × posterior, y se quita θ | $\pr{f(\tilde y\mid\underline{y})}$ |

En el paso 5 la fórmula depende de cómo es θ:

$$\pr{f(\tilde y\mid\underline{y})}=\begin{cases}\displaystyle\sum_\theta \fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\underline{y})} & \theta\text{ discreto}\\[8pt]\displaystyle\int \fu{f(\tilde y\mid\theta)}\,\po{f(\theta\mid\underline{y})}\,d\theta & \theta\text{ continuo}\end{cases}$$

### 0. Los tres escenarios de la predictiva

Antes de integrar hay que ver **qué se quiere predecir**, porque cambia la [[f fundamental de lo nuevo]]. La [[p posterior]] es la misma en los tres.

$$\tilde y=\tilde y_i\qquad\qquad\tilde y=\sum_{i=1}^m\tilde y_i\qquad\qquad\tilde y=\frac1m\sum_{i=1}^m\tilde y_i$$

| Modelo de una observación | Una observación | Suma de m | Promedio de m |
|---|---|---|---|
| Bernoulli(θ) | $\fu{\mathcal B(\theta)}$ | $\fu{\mathcal{BI}(m,\theta)}$ | $m\tilde y\sim\mathcal{BI}(m,\theta)$ |
| Poisson(λ) | $\fu{\mathcal P(\lambda)}$ | $\fu{\mathcal P(m\lambda)}$ | $m\tilde y\sim\mathcal P(m\lambda)$ |
| Exponencial(θ) | $\fu{\mathcal E(\theta)}$ | $\fu{\mathcal G(m,\theta)}$ | $\fu{\mathcal G(m,m\theta)}$ |
| Normal(μ, σ²) | $\fu{\mathcal N(\mu,\sigma^2)}$ | $\fu{\mathcal N(m\mu,m\sigma^2)}$ | $\fu{\mathcal N(\mu,\sigma^2/m)}$ |

En el promedio de Bernoulli y Poisson se predice primero la suma y luego se divide entre $m$: $\tilde y$ toma los valores $0,\frac1m,\frac2m,\dots$

> [!note] Tabla de **resumen para estudiar**. En el examen no se puede dar por sabida: la distribución de la suma o del promedio no está en las diapositivas, se deduce (la suma de exponenciales, en la pregunta 4; la de Poisson, en el ejemplo 5).

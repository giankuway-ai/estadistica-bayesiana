## Introducción

### 0. Qué es la estadística bayesiana

La estadística es el estudio de la incertidumbre, y una forma de tratarla es con probabilidades. Hay tres enfoques:

| Definición | La probabilidad es |
|---|---|
| Clásica | casos favorables entre casos posibles, todos igual de probables |
| Frecuentista | la frecuencia en una secuencia hipotética de infinitas repeticiones |
| Bayesiana | una medida personal de lo que se sabe sobre un fenómeno |

El nombre viene del reverendo Thomas Bayes; su ensayo lo envió Richard Price a la Real Sociedad de Londres en 1763.

## La secuencia para resolver

### 0. De la fundamental a la predictiva

Todos los problemas son la misma cadena. Cada paso usa el anterior.

| Paso | Qué se hace | Fórmula |
|---|---|---|
| 1. Fundamental | cómo se genera **una** observación | $f(y\mid\theta)$ |
| 2. Verosimilitud | se multiplica la fundamental de las $n$ | $L(\theta\mid\underline{y})=\prod f(y_i\mid\theta)$ |
| 3. A priori | lo que se sabía de θ | $f(\theta)$ |
| 4. Posterior | verosimilitud × priori, y se reconoce el núcleo | $f(\theta\mid\underline{y})\propto L(\theta\mid\underline{y})f(\theta)$ |
| 5. Predictiva | fundamental de lo **nuevo** × posterior, y se quita θ | $f(\tilde y\mid\underline{y})$ |

En el paso 5 la fórmula depende de cómo es θ:

$$f(\tilde y\mid\underline{y})=\begin{cases}\displaystyle\sum_\theta f(\tilde y\mid\theta)\,f(\theta\mid\underline{y}) & \theta\text{ discreto}\\[8pt]\displaystyle\int f(\tilde y\mid\theta)\,f(\theta\mid\underline{y})\,d\theta & \theta\text{ continuo}\end{cases}$$

### 0. Los tres escenarios de la predictiva

Antes de integrar hay que ver **qué se quiere predecir**, porque cambia la fundamental de $\tilde y$. La posterior es la misma en los tres.

$$\tilde y=\tilde y_i\qquad\qquad\tilde y=\sum_{i=1}^m\tilde y_i\qquad\qquad\tilde y=\frac1m\sum_{i=1}^m\tilde y_i$$

| Modelo de una observación | Una observación | Suma de m | Promedio de m |
|---|---|---|---|
| Bernoulli(θ) | $\mathcal B(\theta)$ | $\mathcal{BI}(m,\theta)$ | $m\tilde y\sim\mathcal{BI}(m,\theta)$ |
| Poisson(λ) | $\mathcal P(\lambda)$ | $\mathcal P(m\lambda)$ | $m\tilde y\sim\mathcal P(m\lambda)$ |
| Exponencial(θ) | $\mathcal E(\theta)$ | $\mathcal G(m,\theta)$ | $\mathcal G(m,m\theta)$ |
| Normal(μ, σ²) | $\mathcal N(\mu,\sigma^2)$ | $\mathcal N(m\mu,m\sigma^2)$ | $\mathcal N(\mu,\sigma^2/m)$ |

En el promedio de Bernoulli y Poisson se predice primero la suma y luego se divide entre $m$: $\tilde y$ toma los valores $0,\frac1m,\frac2m,\dots$

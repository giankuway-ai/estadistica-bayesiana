# Teoría complementaria

## La secuencia para resolver

### 0. De la fundamental a la predictiva

En este capítulo las posteriores **ya se conocen** (familias conjugadas): no se derivan de nuevo, se identifican las partes y se reemplaza.

| Paso | Qué se hace aquí |
|---|---|
| [[f 1. Fundamental]] | reconocer el modelo de **una** observación |
| [[v 2. Verosimilitud]] | juntar la muestra y leer $n$, $\sum y_i$, $\bar y$ o la suma de cuadrados |
| [[a 3. A priori]] | identificar sus parámetros (a veces salen de la media o la varianza) |
| [[p 4. Posterior]] | aplicar la regla conjugada |
| [[r 5. Predictiva]] | decidir si es **una**, la **suma** o el **promedio**, y usar la tabla |

### 0. Tabla de modelos conjugados

| Modelo | [[f Fundamental]] | [[a A priori]] | [[p Posterior]] |
|---|---|---|---|
| Bernoulli | $\fu{\mathcal B(\theta)}$ | $\ap{\mathcal{BE}(\alpha,\beta)}$ | $\po{\mathcal{BE}(\alpha+\sum y_i,\;\beta+n-\sum y_i)}$ |
| Normal, $\sigma^2$ conocida | $\fu{\mathcal N(\theta,\sigma^2)}$ | $\ap{\mathcal N(\mu_0,\tau_0^2)}$ | $\po{\mathcal N(\mu_n,\tau_n^2)}$ |
| Normal, $\theta$ conocida | $\fu{\mathcal N(\theta,\sigma^2)}$ | $\ap{\chi^2\text{-inv}(\nu_0,\sigma_0^2)}$ | $\po{\chi^2\text{-inv}(\nu_0+n,\;\sigma_n^2)}$ |
| Poisson | $\fu{\mathcal P(\theta)}$ | $\ap{\mathcal G(\alpha,\beta)}$ | $\po{\mathcal G(\alpha+\sum y_i,\;\beta+n)}$ |
| Exponencial | $\fu{\mathcal E(\theta)}$ | $\ap{\mathcal G(\alpha,\beta)}$ | $\po{\mathcal G(\alpha+n,\;\beta+\sum y_i)}$ |

$$\po{\tau_n^2=\left(\frac{1}{\tau_0^2}+\frac{n}{\sigma^2}\right)^{-1},\quad\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right),\quad\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_0+n}}$$

### 0. Los tres escenarios de la predictiva

| Modelo | [[r Una observación]] | [[r Suma de m]] | [[r Promedio de m]] |
|---|---|---|---|
| Bernoulli | $\pr{\mathcal B\left(\frac{\alpha_n}{\alpha_n+\beta_n}\right)}$ | $\pr{\mathcal{BB}(m,\alpha_n,\beta_n)}$ | suma$/m$ |
| Normal, $\sigma^2$ conocida | $\pr{\mathcal N(\mu_n,\tau_n^2+\sigma^2)}$ | $\pr{\mathcal N(m\mu_n,m^2\tau_n^2+m\sigma^2)}$ | $\pr{\mathcal N(\mu_n,\tau_n^2+\sigma^2/m)}$ |
| Normal, $\theta$ conocida | $\pr{\mathcal T_{\nu_n}(\theta,\sigma_n^2)}$ | $\pr{\mathcal T_{\nu_n}(m\theta,m\sigma_n^2)}$ | $\pr{\mathcal T_{\nu_n}(\theta,\sigma_n^2/m)}$ |
| Poisson | $\pr{\mathcal{BN}(\alpha_n,\beta_n)}$ | $\pr{\mathcal{BN}(\alpha_n,\beta_n/m)}$ | suma$/m$ |
| Exponencial | $\pr{\tilde y+\beta_n\sim\text{Pareto}(\alpha_n,\beta_n)}$ | $\pr{\frac{\alpha_n\tilde y}{m\beta_n}\sim F(2m,2\alpha_n)}$ | suma$/m$ |

Con una **mixtura** de prioris, todo se hace por componente y se pondera con los pesos posteriores $w_i^*$.

# Teoría complementaria

## La secuencia para resolver

### 0. De la fundamental a la predictiva

En este capítulo las familias son **conjugadas**: la posterior conserva la forma de la priori. Las diapositivas dan el resultado, pero en la solución se desarrolla: priori × verosimilitud, y la integral de la predictiva.

| Paso | Qué se hace aquí |
|---|---|
| [[f 1. Fundamental]] | reconocer el modelo de **una** observación |
| [[v 2. Verosimilitud]] | juntar la muestra y leer $n$, $\sum y_i$, $\bar y$ o la suma de cuadrados |
| [[a 3. A priori]] | identificar sus parámetros (a veces salen de la media o la varianza) |
| [[p 4. Posterior]] | priori × verosimilitud, y reconocer la familia |
| [[r 5. Predictiva]] | decidir si es **una**, la **suma** o el **promedio**, y usar la tabla |

### 0. Tabla de modelos conjugados

| Modelo | [[f Fundamental]] | [[a A priori]] | [[p Posterior]] |
|---|---|---|---|
| Bernoulli | $\fu{\mathcal B(\theta)}$ | $\ap{\mathcal{BE}(\alpha,\beta)}$ | $\po{\mathcal{BE}(\alpha+\sum y_i,\;\beta+n-\sum y_i)}$ |
| Normal, $\sigma^2$ conocida | $\fu{\mathcal N(\theta,\sigma^2)}$ | $\ap{\mathcal N(\mu_0,\tau_0^2)}$ | $\po{\mathcal N(\mu_n,\tau_n^2)}$ |
| Normal, $\theta$ conocida | $\fu{\mathcal N(\theta,\sigma^2)}$ | $\ap{\chi^2\text{-inv}(\nu_0,\sigma_0^2)}$ | $\po{\chi^2\text{-inv}(\nu_0+n,\;\sigma_n^2)}$ |
| Poisson | $\fu{\mathcal P(\theta)}$ | $\ap{\mathcal G(\alpha,\beta)}$ | $\po{\mathcal G(\alpha+\sum y_i,\;\beta+n)}$ |
| Exponencial | $\fu{\mathcal E(\theta)}$ | $\ap{\mathcal G(\alpha,\beta)}$ | $\po{\mathcal G(\alpha+n,\;\beta+\sum y_i)}$ |

> [!note] Tabla de **resumen para estudiar**. En el examen no se puede dar por sabida: solo valen las diapositivas, el código del profesor y las distribuciones de Gelman; lo demás se deduce.

$$\po{\tau_n^2=\left(\frac{1}{\tau_0^2}+\frac{n}{\sigma^2}\right)^{-1},\quad\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right),\quad\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_0+n}}$$

### 0. De dónde sale la tabla

Las diapositivas dan estos resultados; aquí está el desarrollo, que también va en cada solución.

[[a Priori]] × [[v F.V.]] → [[p Posterior]] → [[r Integrar θ]] → [[r Predictiva]]

:::paso p Bernoulli–Beta: posterior
? juntar priori y verosimilitud.
+ Partimos de
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}(1-\theta)^{\beta-1}}\,\ve{\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}$$
+ Se suman exponentes. Queda
$$\boxed{\po{\theta\mid\y\sim\mathcal{BE}(\alpha_n=\alpha+\textstyle\sum y_i,\;\beta_n=\beta+n-\sum y_i)}}$$
:::

:::paso r Bernoulli–Beta: predictiva beta-binomial
? los éxitos en $m$ ensayos nuevos.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_0^1\fu{\binom{m}{\tilde y}\theta^{\tilde y}(1-\theta)^{m-\tilde y}}\,\po{\frac{\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1}}{B(\alpha_n,\beta_n)}}\,d\theta$$
+ La integral es el núcleo de una Beta. Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\binom{m}{\tilde y}\frac{B(\alpha_n+\tilde y,\;\beta_n+m-\tilde y)}{B(\alpha_n,\beta_n)}}}$$
:::

:::paso p Poisson y exponencial con priori Gamma: posterior
? las dos dan una Gamma.
+ Poisson
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}e^{-\beta\theta}}\,\ve{\theta^{\sum y_i}e^{-n\theta}}\;\Rightarrow\;\po{\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}$$
+ Exponencial
$$\po{f(\theta\mid\y)}\propto\ap{\theta^{\alpha-1}e^{-\beta\theta}}\,\ve{\theta^{n}e^{-\theta\sum y_i}}\;\Rightarrow\;\po{\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}$$
:::

:::paso r Poisson–Gamma: predictiva binomial negativa
? una observación nueva.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\frac{\theta^{\tilde y}e^{-\theta}}{\tilde y!}}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\theta^{\alpha_n-1}e^{-\beta_n\theta}}\,d\theta$$
+ Núcleo de una Gamma
$$=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)\,\tilde y!}\cdot\frac{\Gamma(\alpha_n+\tilde y)}{(\beta_n+1)^{\alpha_n+\tilde y}}$$
+ Queda, con $\alpha_n$ entero
$$\boxed{\pr{f(\tilde y\mid\y)=\binom{\tilde y+\alpha_n-1}{\alpha_n-1}\left(\frac{\beta_n}{\beta_n+1}\right)^{\alpha_n}\left(\frac{1}{\beta_n+1}\right)^{\tilde y}}}$$
:::

:::paso r Exponencial–Gamma: predictiva (Pareto desplazada)
? no está en las diapositivas.
+ Partimos de
$$\pr{f(\tilde y\mid\y)}=\int_0^\infty\fu{\theta e^{-\theta\tilde y}}\,\po{\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\theta^{\alpha_n-1}e^{-\beta_n\theta}}\,d\theta$$
+ Núcleo de una Gamma$(\alpha_n+1,\beta_n+\tilde y)$. Queda
$$\boxed{\pr{f(\tilde y\mid\y)=\frac{\alpha_n\,\beta_n^{\alpha_n}}{(\beta_n+\tilde y)^{\alpha_n+1}}}},\quad\tilde y>0$$
+ $\tilde w=\tilde y+\beta_n$ es Pareto$(\alpha_n,\beta_n)$
:::

### 0. Los tres escenarios de la predictiva

| Modelo | [[r Una observación]] | [[r Suma de m]] | [[r Promedio de m]] |
|---|---|---|---|
| Bernoulli | $\pr{\mathcal B\left(\frac{\alpha_n}{\alpha_n+\beta_n}\right)}$ | $\pr{\mathcal{BB}(m,\alpha_n,\beta_n)}$ | suma$/m$ |
| Normal, $\sigma^2$ conocida | $\pr{\mathcal N(\mu_n,\tau_n^2+\sigma^2)}$ | $\pr{\mathcal N(m\mu_n,m^2\tau_n^2+m\sigma^2)}$ | $\pr{\mathcal N(\mu_n,\tau_n^2+\sigma^2/m)}$ |
| Normal, $\theta$ conocida | $\pr{\mathcal T_{\nu_n}(\theta,\sigma_n^2)}$ | $\pr{\mathcal T_{\nu_n}(m\theta,m\sigma_n^2)}$ | $\pr{\mathcal T_{\nu_n}(\theta,\sigma_n^2/m)}$ |
| Poisson | $\pr{\mathcal{BN}(\alpha_n,\beta_n)}$ | $\pr{\mathcal{BN}(\alpha_n,\beta_n/m)}$ | suma$/m$ |
| Exponencial | $\pr{\tilde y+\beta_n\sim\text{Pareto}(\alpha_n,\beta_n)}$ | $\pr{\frac{\alpha_n\tilde y}{m\beta_n}\sim F(2m,2\alpha_n)}$ | suma$/m$ |

Con una **mixtura** de prioris, todo se hace por componente y se pondera con los pesos posteriores $w_i^*$.

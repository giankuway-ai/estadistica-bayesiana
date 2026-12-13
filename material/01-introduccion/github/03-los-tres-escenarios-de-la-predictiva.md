[⬅️ Anterior](02-de-la-fundamental-a-la-predictiva.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](04-el-teorema-y-sus-piezas.md)

# Los tres escenarios de la predictiva

Antes de integrar hay que ver **qué se quiere predecir**, porque cambia la 🔵 fundamental de lo nuevo. La 🟢 posterior es la misma en los tres.

```math
\tilde y=\tilde y_i\qquad\qquad\tilde y=\sum_{i=1}^m\tilde y_i\qquad\qquad\tilde y=\frac1m\sum_{i=1}^m\tilde y_i
```

| Modelo de una observación | Una observación | Suma de m | Promedio de m |
|---|---|---|---|
| Bernoulli(θ) | $`{\color{blue}\mathcal B(\theta)}`$ | $`{\color{blue}\mathcal{BI}(m,\theta)}`$ | $`m\tilde y\sim\mathcal{BI}(m,\theta)`$ |
| Poisson(λ) | $`{\color{blue}\mathcal P(\lambda)}`$ | $`{\color{blue}\mathcal P(m\lambda)}`$ | $`m\tilde y\sim\mathcal P(m\lambda)`$ |
| Exponencial(θ) | $`{\color{blue}\mathcal E(\theta)}`$ | $`{\color{blue}\mathcal G(m,\theta)}`$ | $`{\color{blue}\mathcal G(m,m\theta)}`$ |
| Normal(μ, σ²) | $`{\color{blue}\mathcal N(\mu,\sigma^2)}`$ | $`{\color{blue}\mathcal N(m\mu,m\sigma^2)}`$ | $`{\color{blue}\mathcal N(\mu,\sigma^2/m)}`$ |

En el promedio de Bernoulli y Poisson se predice primero la suma y luego se divide entre $`m`$: $`\tilde y`$ toma los valores $`0,\frac1m,\frac2m,\dots`$

---

[⬅️ Anterior](02-de-la-fundamental-a-la-predictiva.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](04-el-teorema-y-sus-piezas.md)

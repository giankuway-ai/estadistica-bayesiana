[⬅️ Anterior](01-de-la-fundamental-a-la-predictiva.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](03-los-tres-escenarios-de-la-predictiva.md)

# Tabla de modelos conjugados

| Modelo | 🔵 Fundamental | 🟠 A priori | 🟢 Posterior |
|---|---|---|---|
| Bernoulli | $`{\color{blue}\mathcal B(\theta)}`$ | $`{\color{orange}\mathcal{BE}(\alpha,\beta)}`$ | $`{\color{green}\mathcal{BE}(\alpha+\sum y_i,\;\beta+n-\sum y_i)}`$ |
| Normal, $`\sigma^2`$ conocida | $`{\color{blue}\mathcal N(\theta,\sigma^2)}`$ | $`{\color{orange}\mathcal N(\mu_0,\tau_0^2)}`$ | $`{\color{green}\mathcal N(\mu_n,\tau_n^2)}`$ |
| Normal, $`\theta`$ conocida | $`{\color{blue}\mathcal N(\theta,\sigma^2)}`$ | $`{\color{orange}\chi^2\text{-inv}(\nu_0,\sigma_0^2)}`$ | $`{\color{green}\chi^2\text{-inv}(\nu_0+n,\;\sigma_n^2)}`$ |
| Poisson | $`{\color{blue}\mathcal P(\theta)}`$ | $`{\color{orange}\mathcal G(\alpha,\beta)}`$ | $`{\color{green}\mathcal G(\alpha+\sum y_i,\;\beta+n)}`$ |
| Exponencial | $`{\color{blue}\mathcal E(\theta)}`$ | $`{\color{orange}\mathcal G(\alpha,\beta)}`$ | $`{\color{green}\mathcal G(\alpha+n,\;\beta+\sum y_i)}`$ |

```math
{\color{green}\tau_n^2=\left(\frac{1}{\tau_0^2}+\frac{n}{\sigma^2}\right)^{-1},\quad\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right),\quad\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_0+n}}
```

---

[⬅️ Anterior](01-de-la-fundamental-a-la-predictiva.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](03-los-tres-escenarios-de-la-predictiva.md)

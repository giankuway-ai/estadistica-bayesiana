[⬅️ Anterior](02-tabla-de-modelos-conjugados.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](04-ejemplo-6-tratamiento-para-el-cancer.md)

# Los tres escenarios de la predictiva

| Modelo | 🟣 Una observación | 🟣 Suma de m | 🟣 Promedio de m |
|---|---|---|---|
| Bernoulli | $`{\color{purple}\mathcal B\left(\frac{\alpha_n}{\alpha_n+\beta_n}\right)}`$ | $`{\color{purple}\mathcal{BB}(m,\alpha_n,\beta_n)}`$ | suma$`/m`$ |
| Normal, $`\sigma^2`$ conocida | $`{\color{purple}\mathcal N(\mu_n,\tau_n^2+\sigma^2)}`$ | $`{\color{purple}\mathcal N(m\mu_n,m^2\tau_n^2+m\sigma^2)}`$ | $`{\color{purple}\mathcal N(\mu_n,\tau_n^2+\sigma^2/m)}`$ |
| Normal, $`\theta`$ conocida | $`{\color{purple}\mathcal T_{\nu_n}(\theta,\sigma_n^2)}`$ | $`{\color{purple}\mathcal T_{\nu_n}(m\theta,m\sigma_n^2)}`$ | $`{\color{purple}\mathcal T_{\nu_n}(\theta,\sigma_n^2/m)}`$ |
| Poisson | $`{\color{purple}\mathcal{BN}(\alpha_n,\beta_n)}`$ | $`{\color{purple}\mathcal{BN}(\alpha_n,\beta_n/m)}`$ | suma$`/m`$ |
| Exponencial | $`{\color{purple}\tilde y+\beta_n\sim\text{Pareto}(\alpha_n,\beta_n)}`$ | $`{\color{purple}\frac{\alpha_n\tilde y}{m\beta_n}\sim F(2m,2\alpha_n)}`$ | suma$`/m`$ |

Con una **mixtura** de prioris, todo se hace por componente y se pondera con los pesos posteriores $`w_i^*`$.

---

[⬅️ Anterior](02-tabla-de-modelos-conjugados.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](04-ejemplo-6-tratamiento-para-el-cancer.md)

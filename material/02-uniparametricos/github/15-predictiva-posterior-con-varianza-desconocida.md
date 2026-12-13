[⬅️ Anterior](14-f-v-priori-y-posterior.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](16-ejemplo-8-maquina-empaquetadora.md)

# Predictiva posterior con varianza desconocida

![foto 13](../fotos-revisados/08-261210-WA0007.jpg)

**Variable:** $`\tilde y`$, una nueva observación. **Dominio:** $`\tilde y\in\mathbb{R}`$

🟣 Dist. predictiva posterior

```math
{\color{purple}f(\tilde y\mid\underline{y})\propto\left[(\tilde y-\theta)^2+\nu_n\sigma_n^2\right]^{-\frac{\nu_n+1}{2}}\propto\left[1+\frac{1}{\nu_n}\left(\frac{\tilde y-\theta}{\sigma_n}\right)^2\right]^{-\frac{\nu_n+1}{2}}}
```

```math
\boxed{\tilde y\mid\underline{y}\sim t_{\nu_n}(\theta,\;\sigma_n^2)}
```

---

[⬅️ Anterior](14-f-v-priori-y-posterior.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](16-ejemplo-8-maquina-empaquetadora.md)

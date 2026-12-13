[⬅️ Anterior](09-dist-posterior-completar-la-normal.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](11-predictiva-posterior-integrar.md)

# Predictiva posterior: planteo

![foto 8](../fotos-revisados/05-261203-WA0116.jpg)

**Variable:** $`\tilde y`$, una nueva observación. **Dominio:** $`\tilde y\in\mathbb{R}`$

🟣 Dist. predictiva posterior

```math
{\color{purple}f(\tilde y\mid\underline{y})=\int_{-\infty}^{\infty}f(\tilde y\mid\theta)\,f(\theta\mid\underline{y})\,d\theta}
```

```math
\propto\exp\left\{-\frac{\tilde y^2}{2\sigma^2}\right\}\int_{-\infty}^{\infty}\exp\left\{-\frac{1}{2\sigma^2}(\theta^2-2\theta\tilde y)-\frac{1}{2\tau_n^2}(\theta^2-2\theta\mu_n)\right\}d\theta
```

El exponente se agrupa como una normal en $`\theta`$:

```math
-\frac{1}{2\,\frac{\sigma^2\tau_n^2}{\tau_n^2+\sigma^2}}\left(\theta^2-2\theta\,\frac{\tilde y\tau_n^2+\mu_n\sigma^2}{\tau_n^2+\sigma^2}\right)
```

---

[⬅️ Anterior](09-dist-posterior-completar-la-normal.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](11-predictiva-posterior-integrar.md)

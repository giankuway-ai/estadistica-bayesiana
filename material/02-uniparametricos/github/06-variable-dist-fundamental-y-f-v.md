[⬅️ Anterior](05-ejemplo-6-predictiva-posterior.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](07-simplificar-la-f-v.md)

# Variable, dist. fundamental y F.V.

![foto 4](../fotos-revisados/01-261203-WA0122.jpg)

Hay dos casos del modelo normal con un parámetro:

- **Caso 1:** se desconoce la media $`\theta`$; $`\sigma^2`$ es conocida.
- **Caso 2:** se desconoce $`\sigma^2`$; la media $`\theta`$ es conocida.

**Variable**

$`y`$: observación continua, $`\underline{y}=(y_1,y_2,\dots,y_n)`$. **Dominio:** $`y\in\mathbb{R}`$

🔵 Dist. fundamental $`{\color{blue}y\mid\theta\sim N(\theta,\sigma^2)}`$

```math
{\color{blue}f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{1}{2\sigma^2}(y-\theta)^2\right\}}
```

🩵 F.V.

```math
{\color{teal}L(\theta\mid\underline{y})\propto\exp\left\{-\frac{1}{2\sigma^2}\sum_{i=1}^n(y_i-\theta)^2\right\}}
```

---

[⬅️ Anterior](05-ejemplo-6-predictiva-posterior.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](07-simplificar-la-f-v.md)

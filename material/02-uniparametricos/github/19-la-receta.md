[⬅️ Anterior](18-ejemplo-10-tiempo-de-vida-de-un-componente.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](20-escala-de-una-distribucion-laplace.md)

# La receta

![foto 19](../fotos-revisados/11-261203-WA0177.jpg)

**Principio de invarianza:** la regla para elegir la priori debe dar un resultado equivalente si se aplica al parámetro transformado.

1. $`\log f(y\mid\theta)`$
2. Derivar dos veces respecto de $`\theta`$.
3. **Información de Fisher:**

```math
J(\theta)=-E\left[\frac{d^2}{d\theta^2}\log f(y\mid\theta)\,\Big|\,\theta\right]
```

4. **Priori:**

```math
\boxed{f(\theta)\propto[J(\theta)]^{1/2}}
```

---

[⬅️ Anterior](18-ejemplo-10-tiempo-de-vida-de-un-componente.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](20-escala-de-una-distribucion-laplace.md)

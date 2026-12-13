[⬅️ Anterior](09-ejemplo-3-poisson-con-priori-gamma.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](11-ejemplo-4-predictiva-del-modelo-bernoulli.md)

# Definición

Sirve para predecir una observación futura $`\tilde y`$ (o una suma o promedio de varias):

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\begin{cases}\sum_{\theta} {\color{blue}f(\tilde y\mid\theta)}{\color{green}f(\theta\mid\underline{y})} & \theta\text{ discreto}\\[4pt] \int {\color{blue}f(\tilde y\mid\theta)}{\color{green}f(\theta\mid\underline{y})}\,d\theta & \theta\text{ continuo}\end{cases}
```

**Truco que se repite en todo el curso:** dentro de la integral queda el núcleo de una distribución conocida; se completa su constante para que integre 1.

---

[⬅️ Anterior](09-ejemplo-3-poisson-con-priori-gamma.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](11-ejemplo-4-predictiva-del-modelo-bernoulli.md)

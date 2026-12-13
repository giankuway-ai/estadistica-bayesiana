[⬅️ Anterior](01-que-es-la-estadistica-bayesiana.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](03-los-tres-escenarios-de-la-predictiva.md)

# De la fundamental a la predictiva

Todos los problemas son la misma cadena. Cada paso usa el anterior.

| Paso | Qué se hace | Fórmula |
|---|---|---|
| 🔵 1. Fundamental | cómo se genera **una** observación | $`{\color{blue}f(y\mid\theta)}`$ |
| 🩵 2. Verosimilitud | se multiplica la fundamental de las $`n`$ | $`{\color{teal}L(\theta\mid\underline{y})}=\prod {\color{blue}f(y_i\mid\theta)}`$ |
| 🟠 3. A priori | lo que se sabía de θ | $`{\color{orange}f(\theta)}`$ |
| 🟢 4. Posterior | verosimilitud × priori, y se reconoce el núcleo | $`{\color{green}f(\theta\mid\underline{y})}\propto {\color{teal}L(\theta\mid\underline{y})}\,{\color{orange}f(\theta)}`$ |
| 🟣 5. Predictiva | fundamental de lo **nuevo** × posterior, y se quita θ | $`{\color{purple}f(\tilde y\mid\underline{y})}`$ |

En el paso 5 la fórmula depende de cómo es θ:

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\begin{cases}\displaystyle\sum_\theta {\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})} & \theta\text{ discreto}\\[8pt]\displaystyle\int {\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta & \theta\text{ continuo}\end{cases}
```

---

[⬅️ Anterior](01-que-es-la-estadistica-bayesiana.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](03-los-tres-escenarios-de-la-predictiva.md)

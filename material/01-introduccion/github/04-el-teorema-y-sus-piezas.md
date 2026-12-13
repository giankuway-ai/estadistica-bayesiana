[⬅️ Anterior](03-los-tres-escenarios-de-la-predictiva.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](05-estadistica-clasica-y-bayesiana.md)

# El teorema y sus piezas

![foto 1](../fotos-revisados/01-261203-WA0139.jpg)

Para dos eventos $`A`$ y $`B`$ con $`\Pr(B)>0`$:

```math
{\color{green}\Pr(A\mid B)}=\frac{{\color{blue}\Pr(B\mid A)}\,{\color{orange}\Pr(A)}}{\Pr(B)}
```

En términos de un parámetro $`\theta`$ y datos $`y`$:

```math
{\color{green}f(\theta\mid y)}=\frac{{\color{blue}f(y\mid\theta)}\,{\color{orange}f(\theta)}}{f(y)}
```

| Símbolo | Nombre | Qué representa |
|---|---|---|
| $`{\color{orange}f(\theta)}`$ | 🟠 A priori | lo que se sabe de $`\theta`$ antes de ver los datos |
| $`{\color{blue}f(y\mid\theta)}`$ | 🔵 Fundamental (muestral) | la información que aportan los datos |
| $`{\color{green}f(\theta\mid y)}`$ | 🟢 Posterior | lo que se sabe de $`\theta`$ después de ver los datos |
| $`f(y)`$ | marginal o predictiva a priori | constante que no depende de $`\theta`$ |

La marginal se obtiene sumando o integrando sobre $`\theta`$:

```math
f(y)=\begin{cases}\sum_{\theta} {\color{blue}f(y\mid\theta)}{\color{orange}f(\theta)} & \theta \text{ discreto}\\[4pt] \int {\color{blue}f(y\mid\theta)}{\color{orange}f(\theta)}\,d\theta & \theta \text{ continuo}\end{cases}
```

Como $`f(y)`$ no depende de $`\theta`$, se trabaja con el **núcleo** de la posterior:

```math
{\color{green}f(\theta\mid y)}\propto {\color{blue}f(y\mid\theta)}\,{\color{orange}f(\theta)}
```

Con una muestra aleatoria $`\underline{y}=(y_1,y_2,\dots,y_n)`$ (el guion bajo indica que es el vector con todas las observaciones) se usa la función de verosimilitud:

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^{n}{\color{blue}f(y_i\mid\theta)}\qquad\Longrightarrow\qquad {\color{green}f(\theta\mid\underline{y})}\propto {\color{teal}L(\theta\mid\underline{y})}\,{\color{orange}f(\theta)}
```

---

[⬅️ Anterior](03-los-tres-escenarios-de-la-predictiva.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](05-estadistica-clasica-y-bayesiana.md)

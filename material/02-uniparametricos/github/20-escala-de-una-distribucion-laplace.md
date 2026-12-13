[⬅️ Anterior](19-la-receta.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](21-ejemplo-11-tratamiento-sin-informacion-previa.md)

# Escala de una distribución Laplace

![foto 21](../fotos-revisados/30-261203-WA0210.jpg)

**Variable:** $`y`$ continua, $`y\in\mathbb{R}`$. **Parámetro:** $`\sigma>0`$, con $`\mu`$ conocido.

🔵 Dist. fundamental

```math
{\color{blue}f(y\mid\sigma)=\frac{1}{2\sigma}\exp\left\{-\frac{|y-\mu|}{\sigma}\right\}}
```

```math
\frac{d^2\log f}{d\sigma^2}=\frac{1}{\sigma^2}-\frac{2|y-\mu|}{\sigma^3}
```

**Cambio de variable** $`w=|y-\mu|`$, con $`w>0`$: hay dos ramas ($`y=\mu+w`$ y $`y=\mu-w`$), ambas con jacobiano en valor absoluto 1. Sumando:

```math
f(w\mid\sigma)=\frac1\sigma e^{-w/\sigma}\quad\Rightarrow\quad E[w\mid\sigma]=\sigma
```

```math
J(\sigma)=-\frac{1}{\sigma^2}+\frac{2\sigma}{\sigma^3}=\frac{1}{\sigma^2}
```

🟠 a. Dist. a priori $`{\color{orange}f(\sigma)\propto\sigma^{-1}}`$

🟢 b. Dist. posterior $`{\color{green}\sigma\mid\underline{y}\sim\text{GI}\left(n,\;\sum|y_i-\mu|\right)}`$

---

[⬅️ Anterior](19-la-receta.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](21-ejemplo-11-tratamiento-sin-informacion-previa.md)

[⬅️ Anterior](20-escala-de-una-distribucion-laplace.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](22-ejemplo-11-predictiva-posterior.md)

# Ejemplo 11: tratamiento sin información previa

![foto 22](../fotos-revisados/15-261203-WA0167.jpg)

> **Enunciado**
>
> Los datos del ejemplo 6, pero el médico no tiene información previa sobre $`\theta`$.
>
> **1.** Priori de Jeffreys. **2.** Posterior con 9 sobrevivientes de 15.

**Variable:** $`y\in\{0,1\}`$, $`n=15`$, $`\sum y_i=9`$

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal B(\theta)`$ · Bernoulli (es la Binomial con n = 1)

```math
f(y\mid\theta)=\theta^{y}\,(1-\theta)^{1-y},\qquad y\in\{0,1\}
```

**A priori:** $`\theta\sim \mathcal{BE}(\alpha,\,\beta)`$ · Beta

```math
f(\theta)=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\,\theta^{\alpha-1}(1-\theta)^{\beta-1},\qquad 0\le\theta\le1
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal{BE}(\alpha_n,\,\beta_n)`$ · Beta

```math
f(\theta\mid\underline{y})=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1},\qquad 0\le\theta\le1
```

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y\in\{0,1\}
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}=\theta^{9}(1-\theta)^{6}
```

③ Identificamos los datos: $`n=15`$, $`\sum y_i=9`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{9}(1-\theta)^{6}}}
```

#### 🟠 Paso 3. Dist. a priori de Jeffreys

**Qué queremos:** una priori sin información previa.

① Partimos de la receta

```math
{\color{orange}f(\theta)\propto\sqrt{J(\theta)}},\qquad J(\theta)=\frac{1}{\theta(1-\theta)}
```

② Queda

```math
\boxed{{\color{orange}f(\theta)\propto\theta^{-1/2}(1-\theta)^{-1/2}}},\quad{\color{orange}\theta\sim\mathcal{BE}(\tfrac12,\tfrac12)}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}
```

② Identificamos las partes: $`{\color{orange}\alpha=0.5,\ \beta=0.5}`$, $`{\color{teal}n=15,\ \sum y_i=9}`$

③ Reemplazamos

```math
\alpha_n={\color{orange}0.5}+{\color{teal}9}=9.5,\qquad\beta_n={\color{orange}0.5}+{\color{teal}15-9}=6.5
```

④ Queda, con su función completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\Gamma(16.0)}{\Gamma(9.5)\Gamma(6.5)}\theta^{8.5}(1-\theta)^{5.5}}
```

---

[⬅️ Anterior](20-escala-de-una-distribucion-laplace.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](22-ejemplo-11-predictiva-posterior.md)

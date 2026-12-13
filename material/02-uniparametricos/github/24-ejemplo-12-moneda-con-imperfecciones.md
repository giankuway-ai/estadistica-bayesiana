[⬅️ Anterior](23-la-idea.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](25-bacterias-resistentes-a-un-antibiotico.md)

# Ejemplo 12: moneda con imperfecciones

> **Enunciado**
>
> Al hacer girar una moneda, $`\theta`$ (probabilidad de cara) podría ser cerca de 0.3 o de 0.7. A priori $`f(\theta)=\tfrac14 BE_1(6,14)+\tfrac34 BE_2(7,3)`$. En 10 giros: 4 caras y 6 sellos.
>
> **1.** Posterior. **2.** Probabilidad de que $`\theta`$ esté entre 0.3 y 0.7.

**Variable:** $`y=1`$ cara, $`0`$ sello. $`n=10`$, $`\sum y_i=4`$

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal B(\theta)`$ · Bernoulli (es la Binomial con n = 1)

```math
f(y\mid\theta)=\theta^{y}\,(1-\theta)^{1-y},\qquad y\in\{0,1\}
```

**Cada componente a priori:** $`\theta\sim \mathcal{BE}(\alpha_i,\,\beta_i)`$ · Beta

```math
f(\theta)=\frac{\Gamma(\alpha_i+\beta_i)}{\Gamma(\alpha_i)\Gamma(\beta_i)}\,\theta^{\alpha_i-1}(1-\theta)^{\beta_i-1},\qquad 0\le\theta\le1
```

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta^y(1-\theta)^{1-y}},\qquad y\in\{0,1\}
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}
```

③ Identificamos $`n=10`$, $`\sum y_i=4`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^4(1-\theta)^6}}
```

#### 🟠 Paso 3. Dist. a priori: la mixtura

**Qué queremos:** la información previa, con más de un pico.

① Partimos de la definición

```math
{\color{orange}f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1
```

② Reemplazamos pesos y componentes

```math
{\color{orange}f(\theta)=0.2500\;Be(6,14) + 0.7500\;Be(7,3)}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** los componentes actualizados y sus **nuevos pesos**.

① Partimos de

```math
{\color{green}f(\theta\mid\underline{y})=\sum_i w_i^*f_i(\theta\mid\underline{y})},\qquad w_i^*=\frac{w_iL_i}{\sum_j w_jL_j}
```

② Cada componente se actualiza con la regla conjugada

```math
\mathcal{BE}(\alpha_i,\beta_i)\;\to\;\mathcal{BE}(\alpha_i+4,\;\beta_i+6)
```

③ $`L_i`$ es la probabilidad de los datos según el componente $`i`$. `LearnBayes` hace los pesos

```r
m <- binomial.beta.mix(probs = c(1, 3)/4, betapar = rbind(c(6, 14), c(7, 3)), data = c(4, 6))
m$probs
```

④ Queda

```math
\boxed{{\color{green}f(\theta\mid\underline{y})=0.4720\;Be(10,20) + 0.5280\;Be(11,9)}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** que $`\theta`$ esté entre 0.3 y 0.7.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(0.3<\theta<0.7\mid\underline{y})}
```

② Se pondera cada componente

```r
w <- c(0.4719616, 0.5280384)
sum(w * (pbeta(0.7, c(10, 11), c(20, 9)) - pbeta(0.3, c(10, 11), c(20, 9))))
#> 0.7783
```

③ Queda

```math
\boxed{{\color{green}\Pr(0.3<\theta<0.7\mid\underline{y})}=0.7783194}
```

---

[⬅️ Anterior](23-la-idea.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](25-bacterias-resistentes-a-un-antibiotico.md)

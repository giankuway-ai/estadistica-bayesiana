[⬅️ Anterior](18-pregunta-5-logistica-con-discreto.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](20-pregunta-7-weibull-con-discreto.md)

# Pregunta 6: Laplace con μ discreto

> **Enunciado**
>
> Suponga que $`y`$ tiene distribución de Laplace con parámetro de locación $`\mu`$ y parámetro de escala $`\sigma=2`$. Además, se sabe que $`\mu`$ solo puede tomar los valores 1, 2 y 3 con probabilidades iguales a 0.5, 0.2 y 0.3 respectivamente.
>
> **a.** Hallar la distribución marginal de $`y`$.
>
> **b.** Hallar la distribución posterior para $`\mu`$.
>
> **c.** Calcular $`\Pr(\mu\ge2\mid y=3)`$. *Respuesta:* 0.69609
>
> **d.** Hallar la distribución predictiva posterior para $`\tilde y=\tilde y_i`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\mu\sim \text{Laplace}(\mu,\,2)`$ · Laplace (doble exponencial)

```math
f(y\mid\mu)=\frac{1}{2\,2}\exp\left\{-\frac{|y-\mu|}{2}\right\},\qquad y\in\mathbb R
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🟠 Paso 2. Dist. a priori → ⚪ Paso 3 (a). Marginal → 🟢 Paso 4 (b). Dist. posterior → 🟣 Paso 5 (d). Predictiva: una observación nueva

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Mismo esquema que la pregunta 4.
- Ojo con el valor absoluto en el exponente.
- Para μ ≥ 2 se suman dos filas de la posterior.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** la Laplace con σ = 2. Hay una sola observación, así que es también la verosimilitud.

① Partimos de

```math
{\color{blue}f(y\mid\mu)=\frac14\exp\left\{-\frac{|y-\mu|}{2}\right\}},\qquad y\in\mathbb R
```

#### 🟠 Paso 2. Dist. a priori

**Qué queremos:** lo que se sabe de μ antes del dato.

① Partimos del enunciado

```math
{\color{orange}f(\mu)=0.5,\;0.2,\;0.3}\quad\text{para }\mu=1,2,3
```

#### ⚪ Paso 3 (a). Marginal

**Qué queremos:** $`f(y)`$: la probabilidad del dato sin saber $`\mu`$.

① Partimos de fundamental × priori, sumando sobre los valores del parámetro

```math
f(y)=\sum_{\mu}{\color{blue}f(y\mid \mu)}\,{\color{orange}f(\mu)}
```

#### 🟢 Paso 4 (b). Dist. posterior

**Qué queremos:** $`{\color{green}f(\mu\mid y)}`$: cuánto vale cada valor de $`\mu`$ después del dato.

① Partimos de Bayes: cada sumando de la marginal entre la marginal

```math
{\color{green}f(\mu\mid y)}=\frac{{\color{blue}f(y\mid \mu)}\,{\color{orange}f(\mu)}}{f(y)}
```

#### 🟣 Paso 5 (d). Predictiva: una observación nueva

**Qué queremos:** cómo será una observación **nueva** $`\tilde y`$.

① Partimos de la fórmula (parámetro discreto: sumatoria)

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\mu}{\color{blue}f(\tilde y\mid \mu)}\,{\color{green}f(\mu\mid y)}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: observación. **Parámetro:** $`\mu\in\{1,2,3\}`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** la Laplace con σ = 2. Hay una sola observación, así que es también la verosimilitud.

① Partimos de

```math
{\color{blue}f(y\mid\mu)=\frac14\exp\left\{-\frac{|y-\mu|}{2}\right\}},\qquad y\in\mathbb R
```

#### 🟠 Paso 2. Dist. a priori

**Qué queremos:** lo que se sabe de μ antes del dato.

① Partimos del enunciado

```math
{\color{orange}f(\mu)=0.5,\;0.2,\;0.3}\quad\text{para }\mu=1,2,3
```

#### ⚪ Paso 3 (a). Marginal

**Qué queremos:** $`f(y)`$: la probabilidad del dato sin saber $`\mu`$.

① Partimos de fundamental × priori, sumando sobre los valores del parámetro

```math
f(y)=\sum_{\mu}{\color{blue}f(y\mid \mu)}\,{\color{orange}f(\mu)}
```

② Reemplazamos

```math
f(y)={\color{blue}\tfrac14e^{-|y-1|/2}}{\color{orange}(0.5)}+{\color{blue}\tfrac14e^{-|y-2|/2}}{\color{orange}(0.2)}+{\color{blue}\tfrac14e^{-|y-3|/2}}{\color{orange}(0.3)}
```

③ Queda

```math
\boxed{f(y)=\frac14\left[0.5e^{-|y-1|/2}+0.2e^{-|y-2|/2}+0.3e^{-|y-3|/2}\right]}
```

#### 🟢 Paso 4 (b). Dist. posterior

**Qué queremos:** $`{\color{green}f(\mu\mid y)}`$: cuánto vale cada valor de $`\mu`$ después del dato.

① Partimos de Bayes: cada sumando de la marginal entre la marginal

```math
{\color{green}f(\mu\mid y)}=\frac{{\color{blue}f(y\mid \mu)}\,{\color{orange}f(\mu)}}{f(y)}
```

② Reemplazamos $`y=3`$ y ordenamos en una tabla: **× priori** y luego **÷ suma**

| μ | f(y=3∣μ) | × priori | posterior |
|---|---|---|---|
| 1 | 0.09197 | 0.04598 | 0.3039 |
| 2 | 0.15163 | 0.03033 | 0.2004 |
| 3 | 0.25000 | 0.07500 | 0.4957 |
| Suma | | 0.15131 | 1 |

**c.** De la tabla:

```math
\boxed{{\color{green}\Pr(\mu\ge2\mid y=3)}=0.2004+0.4957=\mathbf{0.6961}}
```

#### 🟣 Paso 5 (d). Predictiva: una observación nueva

**Qué queremos:** cómo será una observación **nueva** $`\tilde y`$.

① Partimos de la fórmula (parámetro discreto: sumatoria)

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\mu}{\color{blue}f(\tilde y\mid \mu)}\,{\color{green}f(\mu\mid y)}
```

② Reemplazamos la fundamental con $`\tilde y`$

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\mu=1}^3{\color{blue}\tfrac14e^{-|\tilde y-\mu|/2}}\,{\color{green}f(\mu\mid y=3)}
```

③ Reemplazamos la posterior de la tabla, término por término

```math
{\color{purple}f(\tilde y\mid y)}={\color{blue}\tfrac14e^{-|\tilde y-1|/2}}{\color{green}(0.3039)}+{\color{blue}\tfrac14e^{-|\tilde y-2|/2}}{\color{green}(0.2004)}+{\color{blue}\tfrac14e^{-|\tilde y-3|/2}}{\color{green}(0.4957)}
```

④ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid y=3)=\frac14\left[0.3039e^{-|\tilde y-1|/2}+0.2004e^{-|\tilde y-2|/2}+0.4957e^{-|\tilde y-3|/2}\right]}}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

Laplace con σ = 2.

- **A)** $`\tfrac12 e^{-|y-\mu|/2}`$
- **B)** $`\tfrac14 e^{-|y-\mu|/2}`$
- **C)** $`\tfrac14 e^{-(y-\mu)^2/2}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ La constante es 1/(2σ).
- **B)** ✅ correcta
- **C)** ❌ La Laplace lleva valor absoluto, no cuadrado.

</details>

#### 🟢 Paso 2. Posterior

Pr(μ ≥ 2 | y = 3).

- **A)** $`0.6961`$
- **B)** $`0.5`$
- **C)** $`0.4957`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Esa es la priori Pr(μ ≥ 2).
- **C)** ❌ Ese es solo Pr(μ = 3): falta μ = 2.

</details>

#### 🟣 Paso 3. Predictiva

Para una observación nueva.

- **A)** $`\sum_\mu \tfrac14 e^{-|\tilde y-\mu|/2}f(\mu)`$
- **B)** $`\sum_\mu \tfrac14 e^{-|\tilde y-\mu|/2}f(\mu\mid y)`$
- **C)** $`\tfrac14 e^{-|\tilde y-y|/2}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Usa la posterior.
- **B)** ✅ correcta
- **C)** ❌ La predictiva promedia sobre μ, no usa y como locación.

</details>

</details>

---

[⬅️ Anterior](18-pregunta-5-logistica-con-discreto.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](20-pregunta-7-weibull-con-discreto.md)

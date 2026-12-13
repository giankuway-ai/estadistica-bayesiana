[⬅️ Anterior](19-pregunta-6-laplace-con-discreto.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](21-pregunta-8-exponencial-con-priori-gamma-inversa.md)

# Pregunta 7: Weibull con α discreto

> **Enunciado**
>
> Suponga que $`y`$ tiene distribución de Weibull con parámetro de locación $`\alpha`$ y parámetro de escala $`\beta=2`$. Además, se sabe que $`\alpha`$ solo puede tomar los valores 3, 5 y 7 con probabilidades iguales a 0.1, 0.4 y 0.5 respectivamente.
>
> **a.** Hallar la distribución marginal de $`y`$.
>
> **b.** Hallar la distribución posterior para $`\alpha`$.
>
> **c.** Calcular $`\Pr(3\le\alpha\le6\mid y=1)`$.
>
> **d.** Hallar la distribución predictiva posterior para $`\tilde y=\tilde y_i`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\alpha\sim \text{Weibull}(\alpha,\,2)`$ · Weibull (forma, escala)

```math
f(y\mid\alpha)=\frac{\alpha}{2^{\alpha}}\,y^{\alpha-1}\exp\left\{-\left(\frac{y}{2}\right)^{\alpha}\right\},\qquad y>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🟠 Paso 2. Dist. a priori → ⚪ Paso 3 (a). Marginal → 🟢 Paso 4 (b). Dist. posterior → 🟣 Paso 5 (d). Predictiva: una observación nueva

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- α es la forma de la Weibull, y la escala es 2.
- Mismo esquema de tabla: fundamental × priori ÷ suma.
- En el apartado c, ¿qué valores posibles de α caen entre 3 y 6?

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** la Weibull con escala 2. Hay una sola observación, así que es también la verosimilitud.

① Partimos de

```math
{\color{blue}f(y\mid\alpha)=\frac{\alpha}{2^\alpha}y^{\alpha-1}\exp\left\{-\left(\frac y2\right)^\alpha\right\}},\qquad y>0
```

#### 🟠 Paso 2. Dist. a priori

**Qué queremos:** lo que se sabe de α antes del dato.

① Partimos del enunciado

```math
{\color{orange}f(\alpha)=0.1,\;0.4,\;0.5}\quad\text{para }\alpha=3,5,7
```

#### ⚪ Paso 3 (a). Marginal

**Qué queremos:** $`f(y)`$: la probabilidad del dato sin saber $`\alpha`$.

① Partimos de fundamental × priori, sumando sobre los valores del parámetro

```math
f(y)=\sum_{\alpha}{\color{blue}f(y\mid \alpha)}\,{\color{orange}f(\alpha)}
```

#### 🟢 Paso 4 (b). Dist. posterior

**Qué queremos:** $`{\color{green}f(\alpha\mid y)}`$: cuánto vale cada valor de $`\alpha`$ después del dato.

① Partimos de Bayes: cada sumando de la marginal entre la marginal

```math
{\color{green}f(\alpha\mid y)}=\frac{{\color{blue}f(y\mid \alpha)}\,{\color{orange}f(\alpha)}}{f(y)}
```

#### 🟣 Paso 5 (d). Predictiva: una observación nueva

**Qué queremos:** cómo será una observación **nueva** $`\tilde y`$.

① Partimos de la fórmula (parámetro discreto: sumatoria)

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\alpha}{\color{blue}f(\tilde y\mid \alpha)}\,{\color{green}f(\alpha\mid y)}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

> [!note] La hoja llama a $`\alpha`$ «parámetro de locación», pero en la Weibull es el de **forma**. Se usa la parametrización de Gelman, con escala $`\beta=2`$.

**Variable:** $`y`$: tiempo de vida. **Parámetro:** $`\alpha\in\{3,5,7\}`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** la Weibull con escala 2. Hay una sola observación, así que es también la verosimilitud.

① Partimos de

```math
{\color{blue}f(y\mid\alpha)=\frac{\alpha}{2^\alpha}y^{\alpha-1}\exp\left\{-\left(\frac y2\right)^\alpha\right\}},\qquad y>0
```

#### 🟠 Paso 2. Dist. a priori

**Qué queremos:** lo que se sabe de α antes del dato.

① Partimos del enunciado

```math
{\color{orange}f(\alpha)=0.1,\;0.4,\;0.5}\quad\text{para }\alpha=3,5,7
```

#### ⚪ Paso 3 (a). Marginal

**Qué queremos:** $`f(y)`$: la probabilidad del dato sin saber $`\alpha`$.

① Partimos de fundamental × priori, sumando sobre los valores del parámetro

```math
f(y)=\sum_{\alpha}{\color{blue}f(y\mid \alpha)}\,{\color{orange}f(\alpha)}
```

② Reemplazamos

```math
f(y)={\color{blue}f(y\mid3)}{\color{orange}(0.1)}+{\color{blue}f(y\mid5)}{\color{orange}(0.4)}+{\color{blue}f(y\mid7)}{\color{orange}(0.5)}
```

③ Queda

```math
\boxed{f(y)=0.1f(y\mid3)+0.4f(y\mid5)+0.5f(y\mid7)}
```

#### 🟢 Paso 4 (b). Dist. posterior

**Qué queremos:** $`{\color{green}f(\alpha\mid y)}`$: cuánto vale cada valor de $`\alpha`$ después del dato.

① Partimos de Bayes: cada sumando de la marginal entre la marginal

```math
{\color{green}f(\alpha\mid y)}=\frac{{\color{blue}f(y\mid \alpha)}\,{\color{orange}f(\alpha)}}{f(y)}
```

② Reemplazamos $`y=1`$ y ordenamos en una tabla: **× priori** y luego **÷ suma**

| α | f(y=1∣α) | × priori | posterior |
|---|---|---|---|
| 3 | 0.33094 | 0.03309 | 0.2740 |
| 5 | 0.15144 | 0.06058 | 0.5015 |
| 7 | 0.05426 | 0.02713 | 0.2246 |
| Suma | | 0.12080 | 1 |

**c.** Entre 3 y 6 están los valores 3 y 5:

```math
\boxed{{\color{green}\Pr(3\le\alpha\le6\mid y=1)}=0.2740+0.5015=\mathbf{0.7754}}
```

#### 🟣 Paso 5 (d). Predictiva: una observación nueva

**Qué queremos:** cómo será una observación **nueva** $`\tilde y`$.

① Partimos de la fórmula (parámetro discreto: sumatoria)

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\alpha}{\color{blue}f(\tilde y\mid \alpha)}\,{\color{green}f(\alpha\mid y)}
```

② Reemplazamos la fundamental con $`\tilde y`$

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\alpha}{\color{blue}\frac{\alpha}{2^\alpha}\tilde y^{\alpha-1}e^{-(\tilde y/2)^\alpha}}\,{\color{green}f(\alpha\mid y=1)}
```

③ Reemplazamos la posterior de la tabla, término por término

```math
{\color{purple}f(\tilde y\mid y)}={\color{blue}f(\tilde y\mid3)}{\color{green}(0.2740)}+{\color{blue}f(\tilde y\mid5)}{\color{green}(0.5015)}+{\color{blue}f(\tilde y\mid7)}{\color{green}(0.2246)}
```

④ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid y=1)=0.2740f(\tilde y\mid3)+0.5015f(\tilde y\mid5)+0.2246f(\tilde y\mid7)}}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

Weibull con forma α y escala 2.

- **A)** $`\dfrac{\alpha}{2^\alpha}y^{\alpha-1}e^{-(y/2)^\alpha}`$
- **B)** $`\dfrac{\alpha}{2}y^{\alpha-1}e^{-(y/2)^\alpha}`$
- **C)** $`\dfrac{\alpha}{2^\alpha}y^{\alpha-1}e^{-y^\alpha/2}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ La escala va elevada a α.
- **C)** ❌ Se eleva y/2 completo.

</details>

#### 🟢 Paso 2. Posterior

¿Qué operación da la posterior de cada α?

- **A)** Fundamental × priori, entre la suma de los tres productos
- **B)** Fundamental entre la suma de las fundamentales
- **C)** Priori entre la suma de las prioris

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Falta la priori.
- **C)** ❌ Falta el dato.

</details>

#### 🟢 Paso 3. Probabilidad pedida

Pr(3 ≤ α ≤ 6 | y = 1).

- **A)** $`0.5015`$
- **B)** $`0.5`$
- **C)** $`0.7754`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ese es solo α = 5: α = 3 también entra.
- **B)** ❌ Esa es la priori.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](19-pregunta-6-laplace-con-discreto.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](21-pregunta-8-exponencial-con-priori-gamma-inversa.md)

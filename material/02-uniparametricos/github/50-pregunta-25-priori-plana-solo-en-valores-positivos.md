[⬅️ Anterior](49-pregunta-24-priori-de-haldane.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](51-pregunta-26-accidentes-de-transito-mixtura.md)

# Pregunta 25: priori plana solo en valores positivos

> **Enunciado**
>
> La priori es $`f(\theta)=1`$ si $`\theta\ge0`$ y $`0`$ si $`\theta<0`$. Una muestra de $`n=25`$ de $`\mathcal N(\theta,1)`$ da $`\bar y=0.33`$. Hallar la posterior.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal N(\theta,\,1)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\theta)=\frac{1}{\sqrt{2\pi\,1}}\exp\left\{-\frac{(y-\theta)^2}{2\,1}\right\},\qquad y\in\mathbb R
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4. Dist. posterior

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- La posterior es la de siempre, pero solo para θ ≥ 0.
- El núcleo es una normal centrada en ȳ.
- La constante sale de exigir que el área sobre θ ≥ 0 sea 1.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de la normal con $`\sigma^2=1`$

```math
{\color{blue}f(y\mid\theta)=\frac{1}{\sqrt{2\pi}}e^{-(y-\theta)^2/2}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** descartar los valores negativos.

① Partimos de

```math
{\color{orange}f(\theta)=I(\theta\ge0)}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$

① Multiplicamos

```math
{\color{green}f(\theta\mid\underline{y})}=c\;{\color{teal}e^{-\frac{25}{2}(\theta-0.33)^2}}\;{\color{orange}I(\theta\ge0)}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y\in\mathbb R`$, $`n=25`$, $`\bar y=0.33`$. **Parámetro:** $`\theta\ge0`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de la normal con $`\sigma^2=1`$

```math
{\color{blue}f(y\mid\theta)=\frac{1}{\sqrt{2\pi}}e^{-(y-\theta)^2/2}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}\propto\exp\left\{-\tfrac{25}{2}(\theta-0.33)^2\right\}
```

③ Identificamos $`n=25`$, $`\bar y=0.33`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto e^{-\frac{25}{2}(\theta-0.33)^2}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** descartar los valores negativos.

① Partimos de

```math
{\color{orange}f(\theta)=I(\theta\ge0)}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$

① Multiplicamos

```math
{\color{green}f(\theta\mid\underline{y})}=c\;{\color{teal}e^{-\frac{25}{2}(\theta-0.33)^2}}\;{\color{orange}I(\theta\ge0)}
```

② La constante hace que integre 1

```math
c^{-1}=\int_0^\infty e^{-\frac{25}{2}(\theta-0.33)^2}d\theta=\sqrt{2\pi/25}\;\Pr\big(\mathcal N(0.33,\tfrac1{25})\ge0\big)
```

③ En R

```r
1 / (sqrt(2 * pi / 25) * pnorm(0, 0.33, sqrt(1 / 25), lower.tail = FALSE))
#> 2.0985
```

④ Queda una normal truncada

```math
\boxed{{\color{green}f(\theta\mid\underline{y})=2.098529\,e^{-\frac{25}{2}(\theta-0.33)^2},\quad\theta\ge0}}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Verosimilitud

Con σ² = 1.

- **A)** $`e^{-25(\theta-0.33)^2}`$
- **B)** $`e^{-\frac{1}{2}(\theta-0.33)^2}`$
- **C)** $`e^{-\frac{25}{2}(\theta-0.33)^2}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta el ½.
- **B)** ❌ Falta n.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 2. Forma de la posterior

¿Qué es?

- **A)** Una normal N(0.33, 1/25) truncada en θ ≥ 0
- **B)** Una normal N(0.33, 1/25) completa
- **C)** Una Gamma

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ La priori anula los negativos.
- **C)** ❌ El núcleo es el de una normal.

</details>

#### 🟢 Paso 3. Constante

¿Cuánto vale c?

- **A)** 1
- **B)** 2.0985
- **C)** 1.9947

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El área de la exponencial no es 1.
- **B)** ✅ correcta
- **C)** ❌ Falta dividir entre Pr(θ ≥ 0).

</details>

</details>

---

[⬅️ Anterior](49-pregunta-24-priori-de-haldane.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](51-pregunta-26-accidentes-de-transito-mixtura.md)

[⬅️ Anterior](17-pregunta-4-exponencial-con-discreto.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](19-pregunta-6-laplace-con-discreto.md)

# Pregunta 5: logística con θ discreto

> **Enunciado**
>
> Suponga que $`y`$ tiene distribución logística con parámetro de locación $`\theta`$ y parámetro de escala $`\sigma=2`$. Además, se sabe que $`\theta`$ solo puede tomar los valores 2, 3 y 4 con probabilidades iguales a 0.4, 0.5 y 0.1 respectivamente.
>
> **a.** Hallar la distribución marginal de $`y`$.
>
> **b.** Calcular $`\Pr(\theta\ge3\mid y=1)`$. *Respuesta:* 0.6424
>
> **c.** Hallar la distribución predictiva posterior para $`\tilde y=\tilde y_i`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \text{Logística}(\theta,\,2)`$ · Logística

```math
f(y\mid\theta)=\frac{\exp\left\{-\frac{y-\theta}{2}\right\}}{2\left(1+\exp\left\{-\frac{y-\theta}{2}\right\}\right)^2},\qquad y\in\mathbb R
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🟠 Paso 2. Dist. a priori → ⚪ Paso 3 (a). Marginal → 🟢 Paso 4 (b). Dist. posterior → 🟣 Paso 5 (c). Predictiva: una observación nueva

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Mismo esquema que la pregunta 4, cambiando la fundamental.
- Calcula f(y=1∣θ) para cada θ antes de multiplicar por la priori.
- Comprueba el sentido del resultado: con y = 1, ¿qué θ salen favorecidos?

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** la logística con σ = 2. Hay una sola observación, así que es también la verosimilitud.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{e^{-(y-\theta)/2}}{2\left(1+e^{-(y-\theta)/2}\right)^2}},\qquad y\in\mathbb R
```

#### 🟠 Paso 2. Dist. a priori

**Qué queremos:** lo que se sabe de θ antes del dato.

① Partimos del enunciado

```math
{\color{orange}f(\theta)=0.4,\;0.5,\;0.1}\quad\text{para }\theta=2,3,4
```

#### ⚪ Paso 3 (a). Marginal

**Qué queremos:** $`f(y)`$: la probabilidad del dato sin saber $`\theta`$.

① Partimos de fundamental × priori, sumando sobre los valores del parámetro

```math
f(y)=\sum_{\theta}{\color{blue}f(y\mid \theta)}\,{\color{orange}f(\theta)}
```

#### 🟢 Paso 4 (b). Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid y)}`$: cuánto vale cada valor de $`\theta`$ después del dato.

① Partimos de Bayes: cada sumando de la marginal entre la marginal

```math
{\color{green}f(\theta\mid y)}=\frac{{\color{blue}f(y\mid \theta)}\,{\color{orange}f(\theta)}}{f(y)}
```

#### 🟣 Paso 5 (c). Predictiva: una observación nueva

**Qué queremos:** cómo será una observación **nueva** $`\tilde y`$.

① Partimos de la fórmula (parámetro discreto: sumatoria)

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\theta}{\color{blue}f(\tilde y\mid \theta)}\,{\color{green}f(\theta\mid y)}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: observación. **Parámetro:** $`\theta\in\{2,3,4\}`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** la logística con σ = 2. Hay una sola observación, así que es también la verosimilitud.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{e^{-(y-\theta)/2}}{2\left(1+e^{-(y-\theta)/2}\right)^2}},\qquad y\in\mathbb R
```

#### 🟠 Paso 2. Dist. a priori

**Qué queremos:** lo que se sabe de θ antes del dato.

① Partimos del enunciado

```math
{\color{orange}f(\theta)=0.4,\;0.5,\;0.1}\quad\text{para }\theta=2,3,4
```

#### ⚪ Paso 3 (a). Marginal

**Qué queremos:** $`f(y)`$: la probabilidad del dato sin saber $`\theta`$.

① Partimos de fundamental × priori, sumando sobre los valores del parámetro

```math
f(y)=\sum_{\theta}{\color{blue}f(y\mid \theta)}\,{\color{orange}f(\theta)}
```

② Reemplazamos

```math
f(y)={\color{blue}f(y\mid2)}{\color{orange}(0.4)}+{\color{blue}f(y\mid3)}{\color{orange}(0.5)}+{\color{blue}f(y\mid4)}{\color{orange}(0.1)}
```

③ Queda

```math
\boxed{f(y)=0.4f(y\mid2)+0.5f(y\mid3)+0.1f(y\mid4)}
```

#### 🟢 Paso 4 (b). Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid y)}`$: cuánto vale cada valor de $`\theta`$ después del dato.

① Partimos de Bayes: cada sumando de la marginal entre la marginal

```math
{\color{green}f(\theta\mid y)}=\frac{{\color{blue}f(y\mid \theta)}\,{\color{orange}f(\theta)}}{f(y)}
```

② Reemplazamos $`y=1`$ y ordenamos en una tabla: **× priori** y luego **÷ suma**

| θ | f(y=1∣θ) | × priori | posterior |
|---|---|---|---|
| 2 | 0.11750 | 0.04700 | 0.4536 |
| 3 | 0.09831 | 0.04915 | 0.4744 |
| 4 | 0.07457 | 0.00746 | 0.0720 |
| Suma | | 0.10361 | 1 |

```math
\boxed{{\color{green}\Pr(\theta\ge3\mid y=1)}=0.4744+0.0720=\mathbf{0.5464}}
```

> [!note] La hoja dice 0.6424, que no puede ser: $`y=1`$ está más cerca de $`\theta=2`$ que de 3 o 4, así que los datos bajan la probabilidad de $`\theta\ge3`$ respecto de la priori (0.6). Conviene consultarlo con el profesor.

#### 🟣 Paso 5 (c). Predictiva: una observación nueva

**Qué queremos:** cómo será una observación **nueva** $`\tilde y`$.

① Partimos de la fórmula (parámetro discreto: sumatoria)

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\theta}{\color{blue}f(\tilde y\mid \theta)}\,{\color{green}f(\theta\mid y)}
```

② Reemplazamos la fundamental con $`\tilde y`$

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\theta=2}^4{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid y=1)}
```

③ Reemplazamos la posterior de la tabla, término por término

```math
{\color{purple}f(\tilde y\mid y)}={\color{blue}f(\tilde y\mid2)}{\color{green}(0.4536)}+{\color{blue}f(\tilde y\mid3)}{\color{green}(0.4744)}+{\color{blue}f(\tilde y\mid4)}{\color{green}(0.0720)}
```

④ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid y=1)=0.4536f(\tilde y\mid2)+0.4744f(\tilde y\mid3)+0.0720f(\tilde y\mid4)}}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### ⚪ Paso 1. Marginal

Fundamental × priori.

- **A)** $`f(y\mid 2.7)`$
- **B)** $`0.4f(y\mid2)+0.5f(y\mid3)+0.1f(y\mid4)`$
- **C)** $`f(y\mid2)+f(y\mid3)+f(y\mid4)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ No se reemplaza θ por su promedio: se suma sobre sus valores.
- **B)** ✅ correcta
- **C)** ❌ Faltan las probabilidades a priori.

</details>

#### 🟢 Paso 2. Sentido del resultado

Con y = 1, ¿cómo cambia Pr(θ ≥ 3) respecto de la priori (0.6)?

- **A)** No cambia
- **B)** Sube
- **C)** Baja

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El dato sí informa sobre la locación.
- **B)** ❌ y = 1 está más cerca de θ = 2 que de 3 o 4.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 3. Posterior

Pr(θ ≥ 3 | y = 1).

- **A)** $`0.6`$
- **B)** $`0.5464`$
- **C)** $`0.4536`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la priori.
- **B)** ✅ correcta
- **C)** ❌ Ese es Pr(θ = 2).

</details>

#### 🟣 Paso 4. Predictiva

Para una observación nueva.

- **A)** $`\sum_\theta f(\tilde y\mid\theta)\,f(\theta\mid y)`$
- **B)** $`\int f(\tilde y\mid\theta)\,f(\theta\mid y)\,d\theta`$
- **C)** $`\sum_\theta f(\tilde y\mid\theta)\,f(\theta)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ θ solo toma tres valores: se suma.
- **C)** ❌ Usa la posterior, no la priori.

</details>

</details>

---

[⬅️ Anterior](17-pregunta-4-exponencial-con-discreto.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](19-pregunta-6-laplace-con-discreto.md)

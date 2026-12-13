[⬅️ Anterior](54-pregunta-29-errores-de-transmision-mixtura-de-tres.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](56-pregunta-31-mixtura-en-bernoulli.md)

# Pregunta 30: gastos de Navidad (mixtura de normales)

> **Enunciado**
>
> Los gastos en Navidad son normales con desviación 300 soles. A priori, el gasto promedio sigue una mixtura: normal(1500, 200) con 60% y normal(1000, 100) el resto. Muestra (miles de soles): 1.25 1.01 0.98 1.30 1.15 0.85 1.43 1.05 1.30 0.80.
>
> **a.** Posterior de la media.
>
> **b.** Probabilidad de que el gasto promedio sea mayor de 1100 soles.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal N(\theta,\,0.3^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\theta)=\frac{1}{\sqrt{2\pi\,0.3^2}}\exp\left\{-\frac{(y-\theta)^2}{2\,0.3^2}\right\},\qquad y\in\mathbb R
```

**Cada componente a priori:** $`\theta\sim \mathcal N(\mu_i,\,\tau_i^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(\theta)=\frac{1}{\sqrt{2\pi\,\tau_i^2}}\exp\left\{-\frac{(\theta-\mu_i)^2}{2\,\tau_i^2}\right\},\qquad \theta\in\mathbb R
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori: la mixtura → 🟢 Paso 4. Dist. posterior → 🟢 Paso 5 (b). Probabilidad posterior

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Trabaja todo en miles de soles.
- Las desviaciones del enunciado van al cuadrado.
- Cada componente se actualiza por separado, como si fuera la única priori.
- Los pesos nuevos dependen de qué tan bien explica cada componente los datos.
- La predictiva es la misma mezcla, con los pesos nuevos.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de la normal con $`\sigma=0.3`$

```math
{\color{blue}f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,0.3}e^{-\frac{(y-\theta)^2}{2\cdot0.09}}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

#### 🟠 Paso 3. Dist. a priori: la mixtura

**Qué queremos:** la información previa, con más de un pico.

① Partimos de la definición

```math
{\color{orange}f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** los componentes actualizados y sus **nuevos pesos**.

① Partimos de

```math
{\color{green}f(\theta\mid\underline{y})=\sum_i w_i^*f_i(\theta\mid\underline{y})},\qquad w_i^*=\frac{w_iL_i}{\sum_j w_jL_j}
```

#### 🟢 Paso 5 (b). Probabilidad posterior

**Qué queremos:** que el gasto promedio supere 1100 soles.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta>1.1\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: gasto de una persona (miles de soles). **Parámetro:** $`\theta`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de la normal con $`\sigma=0.3`$

```math
{\color{blue}f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,0.3}e^{-\frac{(y-\theta)^2}{2\cdot0.09}}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}\propto\exp\left\{-\frac{n(\theta-\bar y)^2}{2\sigma^2}\right\}
```

③ Identificamos $`n=10`$, $`\bar y=1.112`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \exp\left\{-\frac{10(\theta-1.112)^2}{2\cdot0.09}\right\}}}
```

#### 🟠 Paso 3. Dist. a priori: la mixtura

**Qué queremos:** la información previa, con más de un pico.

① Partimos de la definición

```math
{\color{orange}f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1
```

② Reemplazamos (todo en miles de soles)

```math
{\color{orange}f(\theta)=0.6000\;N(1.5,\,0.2^2) + 0.4000\;N(1.0,\,0.1^2)}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** los componentes actualizados y sus **nuevos pesos**.

① Partimos de

```math
{\color{green}f(\theta\mid\underline{y})=\sum_i w_i^*f_i(\theta\mid\underline{y})},\qquad w_i^*=\frac{w_iL_i}{\sum_j w_jL_j}
```

② Cada componente se actualiza con la regla conjugada

```math
\tau_i^{2*}=\left(\frac1{\tau_i^2}+\frac{n}{\sigma^2}\right)^{-1},\qquad\mu_i^*=\tau_i^{2*}\left(\frac{\mu_i}{\tau_i^2}+\frac{n\bar y}{\sigma^2}\right)
```

③ $`L_i`$ es la probabilidad de los datos según el componente $`i`$. `LearnBayes` hace los pesos

```r
m <- normal.normal.mix(probs = c(0.6, 0.4), normalpar = rbind(c(1.5, 0.2^2), c(1.0, 0.1^2)), data = c(1.112, 0.3^2/10))
c(m$probs, m$normalpar[,1], m$normalpar[,2])
```

④ Queda

```math
\boxed{{\color{green}f(\theta\mid\underline{y})=0.2185\;N(1.1833,0.007347) + 0.7815\;N(1.0589,0.004737)}}
```

#### 🟢 Paso 5 (b). Probabilidad posterior

**Qué queremos:** que el gasto promedio supere 1100 soles.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta>1.1\mid\underline{y})}
```

② Se pondera cada componente

```r
w <- c(0.2185249, 0.7814751); mu <- c(1.183265, 1.058947); t2 <- c(0.007346939, 0.004736842)
sum(w * pnorm(1.1, mu, sqrt(t2), lower.tail = FALSE))
#> 0.3976
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta>1.1\mid\underline{y})}=0.3975602}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟠 Paso 1. Pesos a priori

¿Cuáles son los pesos de la priori?

- **A)** 0.6000, 0.4000
- **B)** 0.4000, 0.6000
- **C)** 0.5000, 0.5000

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ El orden está invertido.
- **C)** ❌ No son iguales: revisa la proporción del enunciado.

</details>

#### 🟢 Paso 2. Componentes posteriores

Actualiza cada componente.

- **A)** N(1.1833, 0.00735),  N(1.0589, 0.00474)
- **B)** N(1.5000, 0.04000),  N(1.0000, 0.01000)
- **C)** N(1.1120, 0.00900),  N(1.1120, 0.00900)

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Falta actualizar.
- **C)** ❌ Eso ignora la priori.

</details>

#### 🟢 Paso 3. Pesos posteriores

¿Cuáles son los nuevos pesos?

- **A)** 0.6000, 0.4000
- **B)** 0.2185, 0.7815
- **C)** 0.7815, 0.2185

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Los pesos cambian con los datos.
- **B)** ✅ correcta
- **C)** ❌ Revisa cuál componente explica mejor los datos.

</details>

#### 🟣 Paso 4. Resultado

Pr(θ > 1.1).

- **A)** 0.6024
- **B)** 0.3180
- **C)** 0.3976

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ese es el complemento.
- **B)** ❌ Hay que ponderar cada componente con su peso posterior.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](54-pregunta-29-errores-de-transmision-mixtura-de-tres.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](56-pregunta-31-mixtura-en-bernoulli.md)

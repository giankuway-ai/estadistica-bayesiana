[⬅️ Anterior](52-pregunta-27-inspeccion-tecnica-mixtura.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](54-pregunta-29-errores-de-transmision-mixtura-de-tres.md)

# Pregunta 28: huevos de mariposa (mixtura de tres)

> **Enunciado**
>
> Los huevos por semana son Poisson$`(\theta)`$, con priori $`f(\theta)=w_1\mathcal G(4,\beta_1)+w_2\mathcal G(\alpha_2,2)+w_3\mathcal G(5,\beta_3)`$, pesos proporcionales a 2, 5 y 3, y medias 2, 3 y 5.
>
> **a.** Posterior si en 8 semanas hubo 3 huevos en total.
>
> **b.** Probabilidad de que la cantidad media semanal sea menor que uno.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal P(\theta)`$ · Poisson

```math
f(y\mid\theta)=\frac{\theta^{y}\,e^{-\theta}}{y!},\qquad y=0,1,2,\dots
```

**Cada componente a priori:** $`\theta\sim \mathcal G(\alpha_i,\,\beta_i)`$ · Gamma

```math
f(\theta)=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\,\theta^{\alpha_i-1}e^{-\beta_i\,\theta},\qquad \theta>0
```

**Cada predictiva:** $`\tilde y\mid\underline{y}\sim \mathcal{BN}(\alpha_i+\sum y,\,\beta_i+n)`$ · Binomial negativa

```math
f(\tilde y\mid\underline{y})=\binom{\tilde y+\alpha_i+\sum y-1}{\alpha_i+\sum y-1}\left(\frac{\beta_i+n}{\beta_i+n+1}\right)^{\alpha_i+\sum y}\left(\frac{1}{\beta_i+n+1}\right)^{\tilde y},\qquad \tilde y=0,1,2,\dots
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🟠 Paso 0. Completar los parámetros → 🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori: la mixtura → 🟢 Paso 4. Dist. posterior → 🟢 Paso 5 (b). Probabilidad posterior

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Con las medias completas los parámetros que faltan.
- Cada componente se actualiza por separado, como si fuera la única priori.
- Los pesos nuevos dependen de qué tan bien explica cada componente los datos.
- La predictiva es la misma mezcla, con los pesos nuevos.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🟠 Paso 0. Completar los parámetros

**Qué queremos:** los que no da el enunciado.

① Partimos de la media de la Gamma, $`E=\alpha/\beta`$

```math
\frac4{\beta_1}=2,\quad\frac{\alpha_2}{2}=3,\quad\frac5{\beta_3}=5
```

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}},\qquad y=0,1,2,\dots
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

**Qué queremos:** que la media de puesta sea menor que 1.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta<1\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: huevos por semana. $`n=8`$, $`\sum y_i=3`$. **Parámetro:** $`\theta>0`$

#### 🟠 Paso 0. Completar los parámetros

**Qué queremos:** los que no da el enunciado.

① Partimos de la media de la Gamma, $`E=\alpha/\beta`$

```math
\frac4{\beta_1}=2,\quad\frac{\alpha_2}{2}=3,\quad\frac5{\beta_3}=5
```

② Queda

```math
{\color{orange}\beta_1=2,\qquad\alpha_2=6,\qquad\beta_3=1}
```

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{\theta^ye^{-\theta}}{y!}},\qquad y=0,1,2,\dots
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}\propto\theta^{\sum y_i}e^{-n\theta}
```

③ Identificamos $`n=8`$, $`\sum y_i=3`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{3}e^{-8\theta}}}
```

#### 🟠 Paso 3. Dist. a priori: la mixtura

**Qué queremos:** la información previa, con más de un pico.

① Partimos de la definición

```math
{\color{orange}f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1
```

② Reemplazamos pesos y componentes

```math
{\color{orange}f(\theta)=0.2000\;G(4,2) + 0.5000\;G(6,2) + 0.3000\;G(5,1)}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** los componentes actualizados y sus **nuevos pesos**.

① Partimos de

```math
{\color{green}f(\theta\mid\underline{y})=\sum_i w_i^*f_i(\theta\mid\underline{y})},\qquad w_i^*=\frac{w_iL_i}{\sum_j w_jL_j}
```

② Cada componente se actualiza con la regla conjugada

```math
\mathcal G(\alpha_i,\beta_i)\;\to\;\mathcal G(\alpha_i+\textstyle\sum y_i,\;\beta_i+n)
```

③ $`L_i`$ es la probabilidad de los datos según el componente $`i`$. `LearnBayes` hace los pesos

```r
m <- poisson.gamma.mix(probs = c(2, 5, 3) / 10, gammapar = rbind(c(4, 2), c(6, 2), c(5, 1)), data = list(y = 3, t = 8))
m$probs
```

④ Queda

```math
\boxed{{\color{green}f(\theta\mid\underline{y})=0.7587\;G(7,10) + 0.2124\;G(9,10) + 0.0289\;G(8,9)}}
```

#### 🟢 Paso 5 (b). Probabilidad posterior

**Qué queremos:** que la media de puesta sea menor que 1.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta<1\mid\underline{y})}
```

② Se pondera cada componente

```r
al <- c(7, 9, 8); be <- c(10, 10, 9); w <- c(0.7586605, 0.2124249, 0.0289146)
sum(w * pgamma(1, al, be))
#> 0.8212
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta<1\mid\underline{y})}=0.8212023}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟠 Paso 1. Pesos a priori

¿Cuáles son los pesos de la priori?

- **A)** 0.3000, 0.5000, 0.2000
- **B)** 0.3333, 0.3333, 0.3333
- **C)** 0.2000, 0.5000, 0.3000

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El orden está invertido.
- **B)** ❌ No son iguales: revisa la proporción del enunciado.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 2. Componentes posteriores

Actualiza cada componente.

- **A)** G(7,10),  G(9,10),  G(8,9)
- **B)** G(4,2),  G(6,2),  G(5,1)
- **C)** G(12,5),  G(14,5),  G(13,4)

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Falta actualizar.
- **C)** ❌ Σy va con la forma y n con la tasa.

</details>

#### 🟢 Paso 3. Pesos posteriores

¿Cuáles son los nuevos pesos?

- **A)** 0.0289, 0.2124, 0.7587
- **B)** 0.7587, 0.2124, 0.0289
- **C)** 0.2000, 0.5000, 0.3000

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Revisa cuál componente explica mejor los datos.
- **B)** ✅ correcta
- **C)** ❌ Los pesos cambian con los datos.

</details>

#### 🟣 Paso 4. Resultado

Pr(θ < 1).

- **A)** 0.8212
- **B)** 0.1788
- **C)** 0.6570

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Ese es el complemento.
- **C)** ❌ Hay que ponderar cada componente con su peso posterior.

</details>

</details>

---

[⬅️ Anterior](52-pregunta-27-inspeccion-tecnica-mixtura.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](54-pregunta-29-errores-de-transmision-mixtura-de-tres.md)

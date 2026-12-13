[⬅️ Anterior](53-pregunta-28-huevos-de-mariposa-mixtura-de-tres.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](55-pregunta-30-gastos-de-navidad-mixtura-de-normales.md)

# Pregunta 29: errores de transmisión (mixtura de tres)

> **Enunciado**
>
> Los errores por bloque de bits son Poisson. En 25 bloques: 1 error en 4 bloques, 2 en 8, 6 en 6, 8 en 4 y 10 en 3. A priori: mixtura de gamma(4,2), gamma(12,2) y gamma(9,1), con pesos proporcionales a sus medias.
>
> **a.** Posterior.
>
> **b.** Probabilidad de que el promedio de errores por bloque sea mayor de 5.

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

🟠 Paso 0. Pesos y datos → 🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori: la mixtura → 🟢 Paso 4. Dist. posterior → 🟢 Paso 5 (b). Probabilidad posterior

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- El número de bloques son las repeticiones: n = 25.
- Cada componente se actualiza por separado, como si fuera la única priori.
- Los pesos nuevos dependen de qué tan bien explica cada componente los datos.
- La predictiva es la misma mezcla, con los pesos nuevos.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🟠 Paso 0. Pesos y datos

**Qué queremos:** lo que hay que calcular antes.

① Los pesos son proporcionales a la media $`\alpha/\beta`$ de cada componente

```math
{\color{orange}\frac42=2,\quad\frac{12}2=6,\quad\frac91=9}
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

**Qué queremos:** que el promedio de errores supere 5.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta>5\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: errores en un bloque. **Parámetro:** $`\theta>0`$

#### 🟠 Paso 0. Pesos y datos

**Qué queremos:** lo que hay que calcular antes.

① Los pesos son proporcionales a la media $`\alpha/\beta`$ de cada componente

```math
{\color{orange}\frac42=2,\quad\frac{12}2=6,\quad\frac91=9}
```

② Total de errores y de bloques

```math
{\color{teal}\sum y=1(4)+2(8)+6(6)+8(4)+10(3)=118,\qquad n=4+8+6+4+3=25}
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

③ Identificamos $`n=25`$, $`\sum y_i=118`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{118}e^{-25\theta}}}
```

#### 🟠 Paso 3. Dist. a priori: la mixtura

**Qué queremos:** la información previa, con más de un pico.

① Partimos de la definición

```math
{\color{orange}f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1
```

② Reemplazamos pesos y componentes

```math
{\color{orange}f(\theta)=0.1176\;G(4,2) + 0.3529\;G(12,2) + 0.5294\;G(9,1)}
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
m <- poisson.gamma.mix(probs = c(2, 6, 9) / 17, gammapar = rbind(c(4, 2), c(12, 2), c(9, 1)), data = list(y = 118, t = 25))
m$probs
```

④ Queda

```math
\boxed{{\color{green}f(\theta\mid\underline{y})=0.0274\;G(122,27) + 0.6895\;G(130,27) + 0.2831\;G(127,26)}}
```

#### 🟢 Paso 5 (b). Probabilidad posterior

**Qué queremos:** que el promedio de errores supere 5.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta>5\mid\underline{y})}
```

② Se pondera cada componente

```r
al <- c(122, 130, 127); be <- c(27, 27, 26); w <- c(0.0274465, 0.6894524, 0.2831011)
sum(w * pgamma(5, al, be, lower.tail = FALSE))
#> 0.3342
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta>5\mid\underline{y})}=0.3341769}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟠 Paso 1. Pesos a priori

¿Cuáles son los pesos de la priori?

- **A)** 0.1176, 0.3529, 0.5294
- **B)** 0.5294, 0.3529, 0.1176
- **C)** 0.3333, 0.3333, 0.3333

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ El orden está invertido.
- **C)** ❌ No son iguales: revisa la proporción del enunciado.

</details>

#### 🟢 Paso 2. Componentes posteriores

Actualiza cada componente.

- **A)** G(122,27),  G(130,27),  G(127,26)
- **B)** G(29,120),  G(37,120),  G(34,119)
- **C)** G(4,2),  G(12,2),  G(9,1)

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Σy va con la forma y n con la tasa.
- **C)** ❌ Falta actualizar.

</details>

#### 🟢 Paso 3. Pesos posteriores

¿Cuáles son los nuevos pesos?

- **A)** 0.1176, 0.3529, 0.5294
- **B)** 0.2831, 0.6895, 0.0274
- **C)** 0.0274, 0.6895, 0.2831

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Los pesos cambian con los datos.
- **B)** ❌ Revisa cuál componente explica mejor los datos.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 4. Resultado

Pr(θ > 5).

- **A)** 0.6658
- **B)** 0.2673
- **C)** 0.3342

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ese es el complemento.
- **B)** ❌ Hay que ponderar cada componente con su peso posterior.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](53-pregunta-28-huevos-de-mariposa-mixtura-de-tres.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](55-pregunta-30-gastos-de-navidad-mixtura-de-normales.md)

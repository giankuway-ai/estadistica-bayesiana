[⬅️ Anterior](50-pregunta-25-priori-plana-solo-en-valores-positivos.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](52-pregunta-27-inspeccion-tecnica-mixtura.md)

# Pregunta 26: accidentes de tránsito (mixtura)

> **Enunciado**
>
> Los accidentes semanales son Poisson$`(\theta)`$. A priori: mixtura de gamma(8, 2) y gamma(9, 3), la segunda con la mitad del peso de la primera.
>
> **a.** Posterior, si en 20 semanas hubo 8 accidentes.
>
> **b.** Probabilidad de que el promedio sea menor de 0.6.
>
> **c.** Probabilidad de menos de 2 accidentes en una nueva semana.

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

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori: la mixtura → 🟢 Paso 4. Dist. posterior → 🟢 Paso 5 (b). Probabilidad posterior → 🟣 Paso 6. Predictiva posterior → 🟣 Paso 7. Probabilidad predictiva

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Cada componente se actualiza por separado, como si fuera la única priori.
- Los pesos nuevos dependen de qué tan bien explica cada componente los datos.
- La predictiva es la misma mezcla, con los pesos nuevos.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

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

**Qué queremos:** que el promedio sea menor de 0.6.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta<0.6\mid\underline{y})}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** los accidentes de **una** nueva semana.

① Partimos de la predictiva de una mixtura: la mezcla de las predictivas

```math
{\color{purple}f(\tilde y\mid\underline{y})=\sum_i w_i^*\,f_i(\tilde y\mid\underline{y})}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y<2\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: accidentes por semana. **Parámetro:** $`\theta>0`$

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

③ Identificamos $`n=20`$, $`\sum y_i=8`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{8}e^{-20\theta}}}
```

#### 🟠 Paso 3. Dist. a priori: la mixtura

**Qué queremos:** la información previa, con más de un pico.

① Partimos de la definición

```math
{\color{orange}f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1
```

② Reemplazamos pesos y componentes

```math
{\color{orange}f(\theta)=0.6667\;G(8,2) + 0.3333\;G(9,3)}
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
m <- poisson.gamma.mix(probs = c(2, 1) / 3, gammapar = rbind(c(8, 2), c(9, 3)), data = list(y = 8, t = 20))
m$probs
```

④ Queda

```math
\boxed{{\color{green}f(\theta\mid\underline{y})=0.3786\;G(16,22) + 0.6214\;G(17,23)}}
```

#### 🟢 Paso 5 (b). Probabilidad posterior

**Qué queremos:** que el promedio sea menor de 0.6.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta<0.6\mid\underline{y})}
```

② Se pondera la probabilidad de cada componente

```r
al <- c(16, 17); be <- c(22, 23); w <- c(0.3785727, 0.6214273)
sum(w * pgamma(0.6, al, be))
#> 0.2374
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta<0.6\mid\underline{y})}=0.2373705}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** los accidentes de **una** nueva semana.

① Partimos de la predictiva de una mixtura: la mezcla de las predictivas

```math
{\color{purple}f(\tilde y\mid\underline{y})=\sum_i w_i^*\,f_i(\tilde y\mid\underline{y})}
```

② Cada una es una binomial negativa. Queda

```math
{\color{purple}\tilde y\mid\underline{y}\sim 0.3786\;\mathcal{BN}(16,22) + 0.6214\;\mathcal{BN}(17,23)}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y<2\mid\underline{y})}
```

② Se calcula en cada componente y se pondera

```r
al <- c(16, 17); be <- c(22, 23); w <- c(0.3785727, 0.6214273)
sum(w * pnbinom(1, size = al, prob = be / (be + 1)))
#> 0.8301
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y<2\mid\underline{y})}=0.8301389}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟠 Paso 1. Pesos a priori

¿Cuáles son los pesos de la priori?

- **A)** 0.5000, 0.5000
- **B)** 0.3333, 0.6667
- **C)** 0.6667, 0.3333

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ No son iguales: revisa la proporción del enunciado.
- **B)** ❌ El orden está invertido.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 2. Componentes posteriores

Actualiza cada componente.

- **A)** G(16,22),  G(17,23)
- **B)** G(28,10),  G(29,11)
- **C)** G(8,2),  G(9,3)

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Σy va con la forma y n con la tasa.
- **C)** ❌ Falta actualizar.

</details>

#### 🟢 Paso 3. Pesos posteriores

¿Cuáles son los nuevos pesos?

- **A)** 0.6214, 0.3786
- **B)** 0.3786, 0.6214
- **C)** 0.6667, 0.3333

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Revisa cuál componente explica mejor los datos.
- **B)** ✅ correcta
- **C)** ❌ Los pesos cambian con los datos.

</details>

#### 🟣 Paso 4. Resultado

Pr(θ < 0.6).

- **A)** 0.2374
- **B)** 0.7626
- **C)** 0.1899

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Ese es el complemento.
- **C)** ❌ Hay que ponderar cada componente con su peso posterior.

</details>

</details>

---

[⬅️ Anterior](50-pregunta-25-priori-plana-solo-en-valores-positivos.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](52-pregunta-27-inspeccion-tecnica-mixtura.md)

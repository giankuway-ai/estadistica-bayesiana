[⬅️ Anterior](51-pregunta-26-accidentes-de-transito-mixtura.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](53-pregunta-28-huevos-de-mariposa-mixtura-de-tres.md)

# Pregunta 27: inspección técnica (mixtura)

> **Enunciado**
>
> Los vehículos atendidos por día son Poisson$`(\theta)`$. A priori: mixtura de gamma(27,3) y gamma(16,2), con pesos proporcionales a 2 y 8. En 8 días (los días 4 y 5 solo se sabe que sumaron 15): 4, 1, 5, 15, 5, 5, 5.
>
> **a.** Posterior.
>
> **b.** Probabilidad de que el promedio diario esté entre 3 y 6.
>
> **c.** Probabilidad de atender más de 23 vehículos en una nueva muestra de cinco.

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
- Para la verosimilitud basta el total de vehículos y el número de días.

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

**Qué queremos:** que el promedio esté entre 3 y 6.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(3<\theta<6\mid\underline{y})}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** el total de 5 períodos nuevos (la hoja dice «semanas»; los datos son por día).

① Partimos de la predictiva de una mixtura: la mezcla de las predictivas

```math
{\color{purple}f(\tilde y\mid\underline{y})=\sum_i w_i^*\,f_i(\tilde y\mid\underline{y})}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>23\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: vehículos por día. $`n=8`$, $`\sum y_i=40`$. **Parámetro:** $`\theta>0`$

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

③ Identificamos $`n=8`$, $`\sum y_i=40`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{40}e^{-8\theta}}}
```

#### 🟠 Paso 3. Dist. a priori: la mixtura

**Qué queremos:** la información previa, con más de un pico.

① Partimos de la definición

```math
{\color{orange}f(\theta)=\sum_i w_i f_i(\theta)},\qquad\textstyle\sum w_i=1
```

② Reemplazamos pesos y componentes

```math
{\color{orange}f(\theta)=0.2000\;G(27,3) + 0.8000\;G(16,2)}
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
m <- poisson.gamma.mix(probs = c(2, 8) / 10, gammapar = rbind(c(27, 3), c(16, 2)), data = list(y = 40, t = 8))
m$probs
```

④ Queda

```math
\boxed{{\color{green}f(\theta\mid\underline{y})=0.0638\;G(67,11) + 0.9362\;G(56,10)}}
```

#### 🟢 Paso 5 (b). Probabilidad posterior

**Qué queremos:** que el promedio esté entre 3 y 6.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(3<\theta<6\mid\underline{y})}
```

② Se pondera cada componente

```r
al <- c(67, 56); be <- c(11, 10); w <- c(0.0638063, 0.9361937)
sum(w * (pgamma(6, al, be) - pgamma(3, al, be)))
#> 0.6987
```

③ Queda

```math
\boxed{{\color{green}\Pr(3<\theta<6\mid\underline{y})}=0.6987234}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** el total de 5 períodos nuevos (la hoja dice «semanas»; los datos son por día).

① Partimos de la predictiva de una mixtura: la mezcla de las predictivas

```math
{\color{purple}f(\tilde y\mid\underline{y})=\sum_i w_i^*\,f_i(\tilde y\mid\underline{y})}
```

② Cada una es una binomial negativa. Queda

```math
{\color{purple}\tilde y\mid\underline{y}\sim 0.0638\;\mathcal{BN}(67,11/5) + 0.9362\;\mathcal{BN}(56,10/5)}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>23\mid\underline{y})}
```

② Se calcula en cada componente y se pondera

```r
al <- c(67, 56); be <- c(11, 10); w <- c(0.0638063, 0.9361937)
sum(w * pnbinom(23, size = al, prob = (be/5) / (be/5 + 1), lower.tail = FALSE))
#> 0.7549
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y>23\mid\underline{y})}=0.754865}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟠 Paso 1. Pesos a priori

¿Cuáles son los pesos de la priori?

- **A)** 0.8000, 0.2000
- **B)** 0.2000, 0.8000
- **C)** 0.5000, 0.5000

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El orden está invertido.
- **B)** ✅ correcta
- **C)** ❌ No son iguales: revisa la proporción del enunciado.

</details>

#### 🟢 Paso 2. Componentes posteriores

Actualiza cada componente.

- **A)** G(27,3),  G(16,2)
- **B)** G(35,43),  G(24,42)
- **C)** G(67,11),  G(56,10)

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta actualizar.
- **B)** ❌ Σy va con la forma y n con la tasa.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 3. Pesos posteriores

¿Cuáles son los nuevos pesos?

- **A)** 0.2000, 0.8000
- **B)** 0.0638, 0.9362
- **C)** 0.9362, 0.0638

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Los pesos cambian con los datos.
- **B)** ✅ correcta
- **C)** ❌ Revisa cuál componente explica mejor los datos.

</details>

#### 🟣 Paso 4. Resultado

Pr(3 < θ < 6).

- **A)** 0.5590
- **B)** 0.6987
- **C)** 0.3013

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Hay que ponderar cada componente con su peso posterior.
- **B)** ✅ correcta
- **C)** ❌ Ese es el complemento.

</details>

</details>

---

[⬅️ Anterior](51-pregunta-26-accidentes-de-transito-mixtura.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](53-pregunta-28-huevos-de-mariposa-mixtura-de-tres.md)

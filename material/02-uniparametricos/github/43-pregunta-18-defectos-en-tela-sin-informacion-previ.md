[⬅️ Anterior](42-pregunta-17-jeffreys-para-rayleigh.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](44-pregunta-19-media-posterior-en-poisson.md)

# Pregunta 18: defectos en tela sin información previa

> **Enunciado**
>
> El número de defectos por m² de tela es Poisson$`(\theta)`$. No se sabe nada de $`\theta`$, así que se usa Jeffreys. Muestra: 2, 1, 0, 0, 3, 2, 1.
>
> **a.** Posterior de $`\theta`$.
>
> **b.** Probabilidad posterior de que el promedio de defectos sea mayor de uno.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal P(\theta)`$ · Poisson

```math
f(y\mid\theta)=\frac{\theta^{y}\,e^{-\theta}}{y!},\qquad y=0,1,2,\dots
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n\,\theta},\qquad \theta>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori de Jeffreys → 🟢 Paso 4 (a). Dist. posterior → 🟢 Paso 5 (b). Probabilidad posterior

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- La priori de Jeffreys de la Poisson está en la pregunta 16b.
- No es una distribución propia, pero la posterior sí.
- Multiplica y lee la Gamma.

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

#### 🟠 Paso 3. Dist. a priori de Jeffreys

**Qué queremos:** una priori sin información.

① Partimos del resultado de la pregunta 16b

```math
{\color{orange}f(\theta)\propto\theta^{-1/2}}
```

#### 🟢 Paso 4 (a). Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$

① Partimos de Bayes

```math
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}L(\theta\mid\underline{y})}\,{\color{orange}f(\theta)}
```

#### 🟢 Paso 5 (b). Probabilidad posterior

**Qué queremos:** que la tasa sea mayor de 1.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta>1\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: defectos en un m². $`n=7`$, $`\sum y_i=9`$. **Parámetro:** $`\theta>0`$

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

③ Identificamos $`n=7`$, $`\sum y_i=9`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{9}e^{-7\theta}}}
```

#### 🟠 Paso 3. Dist. a priori de Jeffreys

**Qué queremos:** una priori sin información.

① Partimos del resultado de la pregunta 16b

```math
{\color{orange}f(\theta)\propto\theta^{-1/2}}
```

#### 🟢 Paso 4 (a). Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$

① Partimos de Bayes

```math
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}L(\theta\mid\underline{y})}\,{\color{orange}f(\theta)}
```

② Reemplazamos y juntamos

```math
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}\theta^{9}e^{-7\theta}}\cdot{\color{orange}\theta^{-1/2}}=\theta^{8.5}e^{-7\theta}
```

③ Comparamos con $`\theta^{a-1}e^{-b\theta}`$. Queda

```math
\boxed{{\color{green}\theta\mid\underline{y}\sim\mathcal G(9.5,\;7)}}
```

#### 🟢 Paso 5 (b). Probabilidad posterior

**Qué queremos:** que la tasa sea mayor de 1.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta>1\mid\underline{y})}
```

② En R

```r
pgamma(1, 9.5, 7, lower.tail = FALSE)
#> 0.7837
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta>1\mid\underline{y})}=0.7836913}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟠 Paso 1. Priori

¿Cuál es la priori de Jeffreys?

- **A)** $`\theta^{-1}`$
- **B)** $`\theta^{-1/2}`$
- **C)** $`1`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la de la exponencial.
- **B)** ✅ correcta
- **C)** ❌ No es la uniforme.

</details>

#### 🟢 Paso 2. Posterior

Multiplica.

- **A)** $`\mathcal G(9,\,7)`$
- **B)** $`\mathcal G(9.5,\,7)`$
- **C)** $`\mathcal G(8.5,\,7)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta el aporte de la priori.
- **B)** ✅ correcta
- **C)** ❌ El núcleo es θ^(a−1): a = 9.5.

</details>

#### 🟢 Paso 3. Probabilidad

Pr(θ > 1).

- **A)** 0.7291
- **B)** 0.2163
- **C)** 0.7837

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ La forma es 9.5.
- **B)** ❌ Ese es el complemento.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](42-pregunta-17-jeffreys-para-rayleigh.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](44-pregunta-19-media-posterior-en-poisson.md)

[⬅️ Anterior](27-pregunta-2-cuentas-sospechosas.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](29-pregunta-4-bolsas-de-arroz.md)

# Pregunta 3: placenta previa

> **Enunciado**
>
> De 980 nacimientos con placenta previa, 437 fueron niñas. La priori conjugada tiene $`\alpha=2`$ y media 0.08.
>
> **a.** Probabilidad posterior de que la proporción de niñas sea mayor del 45%.
>
> **b.** Probabilidad de que en una nueva muestra de ocho nacimientos con placenta previa más de la mitad sean niñas.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal B(\theta)`$ · Bernoulli (es la Binomial con n = 1)

```math
f(y\mid\theta)=\theta^{y}\,(1-\theta)^{1-y},\qquad y\in\{0,1\}
```

**A priori:** $`\theta\sim \mathcal{BE}(\alpha,\,\beta)`$ · Beta

```math
f(\theta)=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\,\theta^{\alpha-1}(1-\theta)^{\beta-1},\qquad 0\le\theta\le1
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal{BE}(\alpha_n,\,\beta_n)`$ · Beta

```math
f(\theta\mid\underline{y})=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1},\qquad 0\le\theta\le1
```

**Predictiva:** $`\tilde y\mid\underline{y}\sim \mathcal{BB}(m,\,\alpha_n,\,\beta_n)`$ · Beta-binomial

```math
f(\tilde y\mid\underline{y})=\frac{\Gamma(m+1)}{\Gamma(\tilde y+1)\Gamma(m-\tilde y+1)}\cdot\frac{\Gamma(\alpha_n+\tilde y)\Gamma(m+\beta_n-\tilde y)}{\Gamma(\alpha_n+\beta_n+m)}\cdot\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)},\qquad \tilde y=0,1,\dots,m
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4. Dist. posterior → 🟢 Paso 5. Probabilidad posterior → 🟣 Paso 6. Predictiva posterior → 🟣 Paso 7. Probabilidad predictiva

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Primero halla β usando la media de la Beta.
- Cada observación es 0 o 1: fundamental Bernoulli.
- La priori Beta es conjugada: no hace falta integrar para la posterior.
- Para lo nuevo, la suma de éxitos tiene distribución Beta-binomial.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y\in\{0,1\}
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la media de la Beta para hallar el parámetro que falta

```math
E[\theta]=\frac{\alpha}{\alpha+\beta}\;\Rightarrow\;0.08=\frac{2}{2+\beta}\;\Rightarrow\;\beta=23
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** la probabilidad pedida sobre $`\theta`$.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta>0.45\mid\underline{y})=\int_{0.45}^{1}f(\theta\mid\underline{y})\,d\theta}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** cuántos éxitos habrá en una **nueva** muestra de 8.

① Partimos de la fórmula (θ continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^1{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** más de la mitad de 8 nacimientos.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>4\mid\underline{y})=\sum_{\tilde y=5}^{8}f(\tilde y\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y=1`$ si nace niña, $`0`$ en caso contrario. $`\underline{y}=(y_1,\dots,y_{980})`$. **Parámetro:** $`\theta\in(0,1)`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y\in\{0,1\}
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}=\theta^{437}(1-\theta)^{543}
```

③ Identificamos los datos: $`n=980`$, $`\sum y_i=437`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{437}(1-\theta)^{543}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la media de la Beta para hallar el parámetro que falta

```math
E[\theta]=\frac{\alpha}{\alpha+\beta}\;\Rightarrow\;0.08=\frac{2}{2+\beta}\;\Rightarrow\;\beta=23
```

② Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{\Gamma(2+23)}{\Gamma(2)\Gamma(23)}\theta^{2-1}(1-\theta)^{23-1}}
```

③ Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{1}(1-\theta)^{22}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}
```

② Identificamos las partes: $`{\color{orange}\alpha=2,\ \beta=23}`$, $`{\color{teal}n=980,\ \sum y_i=437}`$

③ Reemplazamos

```math
\alpha_n={\color{orange}2}+{\color{teal}437}=439,\qquad\beta_n={\color{orange}23}+{\color{teal}980-437}=566
```

④ Queda, con su función completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\Gamma(1005)}{\Gamma(439)\Gamma(566)}\theta^{438}(1-\theta)^{565}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** la probabilidad pedida sobre $`\theta`$.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta>0.45\mid\underline{y})=\int_{0.45}^{1}f(\theta\mid\underline{y})\,d\theta}
```

② Calculamos el área en R

```r
1 - pbeta(0.45, 439, 566)
#> 0.1995
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta>0.45\mid\underline{y})=\int_{0.45}^{1}f(\theta\mid\underline{y})\,d\theta}=0.1995043}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** cuántos éxitos habrá en una **nueva** muestra de 8.

① Partimos de la fórmula (θ continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^1{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

② La fundamental de lo nuevo es la suma de 8 Bernoulli

```math
{\color{blue}\tilde y=\sum_{i=1}^{8}\tilde y_i\mid\theta\sim\mathcal{BI}(8,\theta)}
```

③ Con posterior Beta, esa integral es una Beta-binomial

```math
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal{BB}(8,\,439,\,566)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\binom{8}{\tilde y}\frac{B(439+\tilde y,\;566+8-\tilde y)}{B(439,\,566)}},\quad\tilde y=0,\dots,8
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** más de la mitad de 8 nacimientos.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>4\mid\underline{y})=\sum_{\tilde y=5}^{8}f(\tilde y\mid\underline{y})}
```

② Sumamos en R los valores que cumplen

```r
y <- 0:8
p <- choose(8, y) * beta(439 + y, 566 + 8 - y) / beta(439, 566)
sum(p[y > 4])
#> 0.2366
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y>4\mid\underline{y})=\sum_{\tilde y=5}^{8}f(\tilde y\mid\underline{y})}=0.2366276}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

¿Cómo se genera una observación (0 o 1)?

- **A)** $`\theta e^{-\theta y}`$
- **B)** $`\binom{n}{y}\theta^{y}(1-\theta)^{n-y}`$
- **C)** $`\theta^{y}(1-\theta)^{1-y}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la exponencial, y la variable aquí solo toma 0 o 1.
- **B)** ❌ Esa es la Binomial del total; aquí es una sola observación.
- **C)** ✅ correcta

</details>

#### 🩵 Paso 2. Verosimilitud

Junta toda la muestra.

- **A)** $`\theta^{437}(1-\theta)^{980}`$
- **B)** $`\theta^{437}(1-\theta)^{543}`$
- **C)** $`\theta^{543}(1-\theta)^{437}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El segundo exponente cuenta los fracasos: n − Σy.
- **B)** ✅ correcta
- **C)** ❌ Los éxitos van con θ.

</details>

#### 🟠 Paso 3. Dist. a priori

¿Cuál es la priori con sus parámetros?

- **A)** $`\mathcal G(2,\,23)`$
- **B)** $`\mathcal{BE}(2,\,23)`$
- **C)** $`\mathcal{BE}(23,\,2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ θ es una proporción: está entre 0 y 1.
- **B)** ✅ correcta
- **C)** ❌ El primer parámetro es α.

</details>

#### 🟢 Paso 4. Dist. posterior

Actualiza la priori con los datos.

- **A)** $`\mathcal{BE}(439,\,566)`$
- **B)** $`\mathcal{BE}(439,\,1003)`$
- **C)** $`\mathcal{BE}(437,\,543)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Al segundo parámetro se suman los fracasos, no n.
- **C)** ❌ Falta sumar los parámetros de la priori.

</details>

#### 🟢 Paso 5. Probabilidad posterior

Calcula la probabilidad pedida.

- **A)** 0.0000
- **B)** 0.1995
- **C)** 0.8005

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Revisa los parámetros de la posterior.
- **B)** ✅ correcta
- **C)** ❌ Ese es el complemento.

</details>

#### 🟣 Paso 6. Predictiva posterior

Nueva muestra de 8: ¿qué distribución tiene el número de éxitos?

- **A)** $`\mathcal{BB}(8,\,439,\,566)`$
- **B)** $`\mathcal{BE}(439,\,566)`$
- **C)** $`\mathcal{BI}(8,\,439/1005)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Esa es la posterior de θ, no de datos nuevos.
- **C)** ❌ Eso ignora la incertidumbre de θ.

</details>

#### 🟣 Paso 7. Probabilidad predictiva

Calcula la probabilidad pedida.

- **A)** 0.7634
- **B)** 0.2366
- **C)** nan

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ese es el complemento.
- **B)** ✅ correcta
- **C)** ❌ Revisa los parámetros de la posterior.

</details>

</details>

---

[⬅️ Anterior](27-pregunta-2-cuentas-sospechosas.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](29-pregunta-4-bolsas-de-arroz.md)

[⬅️ Anterior](25-bacterias-resistentes-a-un-antibiotico.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](27-pregunta-2-cuentas-sospechosas.md)

# Pregunta 1: artículos defectuosos

> **Enunciado**
>
> Control de calidad de componentes electrónicos: en una muestra de 20 artículos se obtiene (1 = defectuoso):
> 1 1 1 0 1 1 1 0 1 1 · 0 1 1 0 1 1 0 1 0 0. A priori $`\theta`$, la probabilidad de que un artículo sea defectuoso, es beta$`(\alpha=1,\beta=3)`$.
>
> **a.** Hallar la distribución posterior.
>
> **b.** Probabilidad posterior de que el porcentaje de defectuosos sea mayor a 60% pero menor a 90%.
>
> **c.** Probabilidad de que en una nueva muestra de 10, más de la mitad sean defectuosos.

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

① Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{\Gamma(1+3)}{\Gamma(1)\Gamma(3)}\theta^{1-1}(1-\theta)^{3-1}}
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
{\color{green}\Pr(0.6<\theta<0.9\mid\underline{y})=\int_{0.6}^{0.9}f(\theta\mid\underline{y})\,d\theta}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** cuántos éxitos habrá en una **nueva** muestra de 10.

① Partimos de la fórmula (θ continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^1{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** más de la mitad de 10 artículos.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>5\mid\underline{y})=\sum_{\tilde y=6}^{10}f(\tilde y\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y=1`$ si el artículo es defectuoso, $`0`$ en caso contrario. $`\underline{y}=(y_1,\dots,y_{20})`$. **Parámetro:** $`\theta\in(0,1)`$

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
{\color{teal}L(\theta\mid\underline{y})}=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}=\theta^{13}(1-\theta)^{7}
```

③ Identificamos los datos: $`n=20`$, $`\sum y_i=13`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{13}(1-\theta)^{7}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{\Gamma(1+3)}{\Gamma(1)\Gamma(3)}\theta^{1-1}(1-\theta)^{3-1}}
```

② Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{0}(1-\theta)^{2}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}
```

② Identificamos las partes: $`{\color{orange}\alpha=1,\ \beta=3}`$, $`{\color{teal}n=20,\ \sum y_i=13}`$

③ Reemplazamos

```math
\alpha_n={\color{orange}1}+{\color{teal}13}=14,\qquad\beta_n={\color{orange}3}+{\color{teal}20-13}=10
```

④ Queda, con su función completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\Gamma(24)}{\Gamma(14)\Gamma(10)}\theta^{13}(1-\theta)^{9}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** la probabilidad pedida sobre $`\theta`$.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(0.6<\theta<0.9\mid\underline{y})=\int_{0.6}^{0.9}f(\theta\mid\underline{y})\,d\theta}
```

② Calculamos el área en R

```r
pbeta(0.9, 14, 10) - pbeta(0.6, 14, 10)
#> 0.4437
```

③ Queda

```math
\boxed{{\color{green}\Pr(0.6<\theta<0.9\mid\underline{y})=\int_{0.6}^{0.9}f(\theta\mid\underline{y})\,d\theta}=0.4437373}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** cuántos éxitos habrá en una **nueva** muestra de 10.

① Partimos de la fórmula (θ continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^1{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

② La fundamental de lo nuevo es la suma de 10 Bernoulli

```math
{\color{blue}\tilde y=\sum_{i=1}^{10}\tilde y_i\mid\theta\sim\mathcal{BI}(10,\theta)}
```

③ Con posterior Beta, esa integral es una Beta-binomial

```math
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal{BB}(10,\,14,\,10)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\binom{10}{\tilde y}\frac{B(14+\tilde y,\;10+10-\tilde y)}{B(14,\,10)}},\quad\tilde y=0,\dots,10
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** más de la mitad de 10 artículos.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>5\mid\underline{y})=\sum_{\tilde y=6}^{10}f(\tilde y\mid\underline{y})}
```

② Sumamos en R los valores que cumplen

```r
y <- 0:10
p <- choose(10, y) * beta(14 + y, 10 + 10 - y) / beta(14, 10)
sum(p[y > 5])
#> 0.5808
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y>5\mid\underline{y})=\sum_{\tilde y=6}^{10}f(\tilde y\mid\underline{y})}=0.5808491}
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

- **A)** $`\theta^{7}(1-\theta)^{13}`$
- **B)** $`\theta^{13}(1-\theta)^{7}`$
- **C)** $`\theta^{13}(1-\theta)^{20}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Los éxitos van con θ.
- **B)** ✅ correcta
- **C)** ❌ El segundo exponente cuenta los fracasos: n − Σy.

</details>

#### 🟠 Paso 3. Dist. a priori

¿Cuál es la priori con sus parámetros?

- **A)** $`\mathcal G(1,\,3)`$
- **B)** $`\mathcal{BE}(1,\,3)`$
- **C)** $`\mathcal{BE}(3,\,1)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ θ es una proporción: está entre 0 y 1.
- **B)** ✅ correcta
- **C)** ❌ El primer parámetro es α.

</details>

#### 🟢 Paso 4. Dist. posterior

Actualiza la priori con los datos.

- **A)** $`\mathcal{BE}(14,\,10)`$
- **B)** $`\mathcal{BE}(14,\,23)`$
- **C)** $`\mathcal{BE}(13,\,7)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Al segundo parámetro se suman los fracasos, no n.
- **C)** ❌ Falta sumar los parámetros de la priori.

</details>

#### 🟢 Paso 5. Probabilidad posterior

Calcula la probabilidad pedida.

- **A)** 0.4437
- **B)** 0.5563
- **C)** 0.0078

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Ese es el complemento.
- **C)** ❌ Revisa los parámetros de la posterior.

</details>

#### 🟣 Paso 6. Predictiva posterior

Nueva muestra de 10: ¿qué distribución tiene el número de éxitos?

- **A)** $`\mathcal{BI}(10,\,14/24)`$
- **B)** $`\mathcal{BE}(14,\,10)`$
- **C)** $`\mathcal{BB}(10,\,14,\,10)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Eso ignora la incertidumbre de θ.
- **B)** ❌ Esa es la posterior de θ, no de datos nuevos.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 7. Probabilidad predictiva

Calcula la probabilidad pedida.

- **A)** 0.5808
- **B)** 0.4192
- **C)** 0.1452

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Ese es el complemento.
- **C)** ❌ Revisa los parámetros de la posterior.

</details>

</details>

---

[⬅️ Anterior](25-bacterias-resistentes-a-un-antibiotico.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](27-pregunta-2-cuentas-sospechosas.md)

[⬅️ Anterior](26-pregunta-1-articulos-defectuosos.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](28-pregunta-3-placenta-previa.md)

# Pregunta 2: cuentas sospechosas

> **Enunciado**
>
> Auditoría de lavado de activos: en 16 cuentas (1 = sospechosa) se obtiene 0 1 0 0 1 0 0 0 · 1 0 0 0 0 1 0 0. Se usa una priori conjugada con $`\alpha=2`$ y media 0.04.
>
> **a.** Probabilidad posterior de que la proporción de cuentas sospechosas sea mayor del 5%.
>
> **b.** Probabilidad de que en una nueva muestra de seis cuentas más de una sea sospechosa.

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
E[\theta]=\frac{\alpha}{\alpha+\beta}\;\Rightarrow\;0.04=\frac{2}{2+\beta}\;\Rightarrow\;\beta=48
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
{\color{green}\Pr(\theta>0.05\mid\underline{y})=\int_{0.05}^{1}f(\theta\mid\underline{y})\,d\theta}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** cuántos éxitos habrá en una **nueva** muestra de 6.

① Partimos de la fórmula (θ continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^1{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** más de una cuenta sospechosa de 6.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>1\mid\underline{y})=\sum_{\tilde y=2}^{6}f(\tilde y\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y=1`$ si la cuenta es sospechosa, $`0`$ en caso contrario. $`\underline{y}=(y_1,\dots,y_{16})`$. **Parámetro:** $`\theta\in(0,1)`$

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
{\color{teal}L(\theta\mid\underline{y})}=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}=\theta^{4}(1-\theta)^{12}
```

③ Identificamos los datos: $`n=16`$, $`\sum y_i=4`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{4}(1-\theta)^{12}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la media de la Beta para hallar el parámetro que falta

```math
E[\theta]=\frac{\alpha}{\alpha+\beta}\;\Rightarrow\;0.04=\frac{2}{2+\beta}\;\Rightarrow\;\beta=48
```

② Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{\Gamma(2+48)}{\Gamma(2)\Gamma(48)}\theta^{2-1}(1-\theta)^{48-1}}
```

③ Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{1}(1-\theta)^{47}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}
```

② Identificamos las partes: $`{\color{orange}\alpha=2,\ \beta=48}`$, $`{\color{teal}n=16,\ \sum y_i=4}`$

③ Reemplazamos

```math
\alpha_n={\color{orange}2}+{\color{teal}4}=6,\qquad\beta_n={\color{orange}48}+{\color{teal}16-4}=60
```

④ Queda, con su función completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\Gamma(66)}{\Gamma(6)\Gamma(60)}\theta^{5}(1-\theta)^{59}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** la probabilidad pedida sobre $`\theta`$.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta>0.05\mid\underline{y})=\int_{0.05}^{1}f(\theta\mid\underline{y})\,d\theta}
```

② Calculamos el área en R

```r
1 - pbeta(0.05, 6, 60)
#> 0.8941
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta>0.05\mid\underline{y})=\int_{0.05}^{1}f(\theta\mid\underline{y})\,d\theta}=0.8941257}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** cuántos éxitos habrá en una **nueva** muestra de 6.

① Partimos de la fórmula (θ continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^1{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

② La fundamental de lo nuevo es la suma de 6 Bernoulli

```math
{\color{blue}\tilde y=\sum_{i=1}^{6}\tilde y_i\mid\theta\sim\mathcal{BI}(6,\theta)}
```

③ Con posterior Beta, esa integral es una Beta-binomial

```math
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal{BB}(6,\,6,\,60)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\binom{6}{\tilde y}\frac{B(6+\tilde y,\;60+6-\tilde y)}{B(6,\,60)}},\quad\tilde y=0,\dots,6
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** más de una cuenta sospechosa de 6.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>1\mid\underline{y})=\sum_{\tilde y=2}^{6}f(\tilde y\mid\underline{y})}
```

② Sumamos en R los valores que cumplen

```r
y <- 0:6
p <- choose(6, y) * beta(6 + y, 60 + 6 - y) / beta(6, 60)
sum(p[y > 1])
#> 0.1038
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y>1\mid\underline{y})=\sum_{\tilde y=2}^{6}f(\tilde y\mid\underline{y})}=0.1038483}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

¿Cómo se genera una observación (0 o 1)?

- **A)** $`\theta e^{-\theta y}`$
- **B)** $`\theta^{y}(1-\theta)^{1-y}`$
- **C)** $`\binom{n}{y}\theta^{y}(1-\theta)^{n-y}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la exponencial, y la variable aquí solo toma 0 o 1.
- **B)** ✅ correcta
- **C)** ❌ Esa es la Binomial del total; aquí es una sola observación.

</details>

#### 🩵 Paso 2. Verosimilitud

Junta toda la muestra.

- **A)** $`\theta^{12}(1-\theta)^{4}`$
- **B)** $`\theta^{4}(1-\theta)^{12}`$
- **C)** $`\theta^{4}(1-\theta)^{16}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Los éxitos van con θ.
- **B)** ✅ correcta
- **C)** ❌ El segundo exponente cuenta los fracasos: n − Σy.

</details>

#### 🟠 Paso 3. Dist. a priori

¿Cuál es la priori con sus parámetros?

- **A)** $`\mathcal G(2,\,48)`$
- **B)** $`\mathcal{BE}(2,\,48)`$
- **C)** $`\mathcal{BE}(48,\,2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ θ es una proporción: está entre 0 y 1.
- **B)** ✅ correcta
- **C)** ❌ El primer parámetro es α.

</details>

#### 🟢 Paso 4. Dist. posterior

Actualiza la priori con los datos.

- **A)** $`\mathcal{BE}(6,\,64)`$
- **B)** $`\mathcal{BE}(6,\,60)`$
- **C)** $`\mathcal{BE}(4,\,12)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Al segundo parámetro se suman los fracasos, no n.
- **B)** ✅ correcta
- **C)** ❌ Falta sumar los parámetros de la priori.

</details>

#### 🟢 Paso 5. Probabilidad posterior

Calcula la probabilidad pedida.

- **A)** 0.8941
- **B)** 0.1843
- **C)** 0.1059

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Revisa los parámetros de la posterior.
- **C)** ❌ Ese es el complemento.

</details>

#### 🟣 Paso 6. Predictiva posterior

Nueva muestra de 6: ¿qué distribución tiene el número de éxitos?

- **A)** $`\mathcal{BE}(6,\,60)`$
- **B)** $`\mathcal{BI}(6,\,6/66)`$
- **C)** $`\mathcal{BB}(6,\,6,\,60)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la posterior de θ, no de datos nuevos.
- **B)** ❌ Eso ignora la incertidumbre de θ.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 7. Probabilidad predictiva

Calcula la probabilidad pedida.

- **A)** 0.0897
- **B)** 0.8962
- **C)** 0.1038

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Revisa los parámetros de la posterior.
- **B)** ❌ Ese es el complemento.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](26-pregunta-1-articulos-defectuosos.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](28-pregunta-3-placenta-previa.md)

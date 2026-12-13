[⬅️ Anterior](55-pregunta-30-gastos-de-navidad-mixtura-de-normales.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](57-pregunta-32-mixtura-en-poisson.md)

# Pregunta 31: mixtura en Bernoulli

> **Enunciado**
>
> Modelo Bernoulli con priori $`f(\theta)=w_1\mathcal{BE}_1(\alpha_1,\beta_1)+w_2\mathcal{BE}_2(\alpha_2,\beta_2)`$; en $`n`$ ensayos hubo $`k`$ éxitos.
>
> **a.** Demostrar que la posterior es $`w_1^*\mathcal{BE}_1(\alpha_1+k,\,n-k+\beta_1)+w_2^*\mathcal{BE}_2(\alpha_2+k,\,n-k+\beta_2)`$ y hallar $`L_i`$.
>
> **b.** Demostrar que la predictiva de $`\tilde y=\sum_{i=1}^m\tilde y_i`$ es la mezcla de Beta-binomiales.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal B(\theta)`$ · Bernoulli (es la Binomial con n = 1)

```math
f(y\mid\theta)=\theta^{y}\,(1-\theta)^{1-y},\qquad y\in\{0,1\}
```

**Componente i:** $`\theta\sim \mathcal{BE}(\alpha_i,\,\beta_i)`$ · Beta

```math
f(\theta)=\frac{\Gamma(\alpha_i+\beta_i)}{\Gamma(\alpha_i)\Gamma(\beta_i)}\,\theta^{\alpha_i-1}(1-\theta)^{\beta_i-1},\qquad 0\le\theta\le1
```

**Predictiva i:** $`\tilde y\mid\underline{y}\sim \mathcal{BB}(m,\,\alpha_i+k,\,\beta_i+n-k)`$ · Beta-binomial

```math
f(\tilde y\mid\underline{y})=\frac{\Gamma(m+1)}{\Gamma(\tilde y+1)\Gamma(m-\tilde y+1)}\cdot\frac{\Gamma(\alpha_i+k+\tilde y)\Gamma(m+\beta_i+n-k-\tilde y)}{\Gamma(\alpha_i+k+\beta_i+n-k+m)}\cdot\frac{\Gamma(\alpha_i+k+\beta_i+n-k)}{\Gamma(\alpha_i+k)\Gamma(\beta_i+n-k)},\qquad \tilde y=0,1,\dots,m
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4 (a). Dist. posterior → 🟣 Paso 5 (b). Predictiva posterior

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Parte de Bayes con la suma en el numerador y en el denominador.
- En cada término, completa la constante de la posterior conjugada.
- La constante que sobra es L_i.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta^y(1-\theta)^{1-y}},\qquad 
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** la mixtura de dos conjugadas.

① Partimos de

```math
{\color{orange}f(\theta)=w_1f_1(\theta)+w_2f_2(\theta)}
```

#### 🟢 Paso 4 (a). Dist. posterior

**Qué queremos:** ver que queda otra mezcla.

① Partimos de Bayes

```math
{\color{green}f(\theta\mid\underline{y})}=\frac{{\color{teal}L}\,{\color{orange}(w_1f_1+w_2f_2)}}{\int{\color{teal}L}\,{\color{orange}(w_1f_1+w_2f_2)}\,d\theta}
```

#### 🟣 Paso 5 (b). Predictiva posterior

**Qué queremos:** los éxitos en m ensayos nuevos.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}\big[w_1^*f_1(\theta\mid\underline{y})+w_2^*f_2(\theta\mid\underline{y})\big]}\,d\theta
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Idea:** la mezcla se conserva. Cada componente aporta su posterior, y su peso se corrige con la probabilidad de los datos, $`L_i`$.

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta^y(1-\theta)^{1-y}},\qquad 
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\theta^k(1-\theta)^{n-k}
```

③ Tachamos lo que no depende del parámetro

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^k(1-\theta)^{n-k}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** la mixtura de dos conjugadas.

① Partimos de

```math
{\color{orange}f(\theta)=w_1f_1(\theta)+w_2f_2(\theta)}
```

② Cada componente completo

```math
{\color{orange}f_i(\theta)=\frac{\Gamma(\alpha_i+\beta_i)}{\Gamma(\alpha_i)\Gamma(\beta_i)}\theta^{\alpha_i-1}(1-\theta)^{\beta_i-1}}
```

#### 🟢 Paso 4 (a). Dist. posterior

**Qué queremos:** ver que queda otra mezcla.

① Partimos de Bayes

```math
{\color{green}f(\theta\mid\underline{y})}=\frac{{\color{teal}L}\,{\color{orange}(w_1f_1+w_2f_2)}}{\int{\color{teal}L}\,{\color{orange}(w_1f_1+w_2f_2)}\,d\theta}
```

② En cada componente se multiplica y se divide por $`L_i^0=\int {\color{teal}L}f_i\,d\theta`$: así $`{\color{teal}L}f_i/L_i^0`$ es la posterior conjugada del componente

```math
{\color{green}f(\theta\mid\underline{y})}=\frac{w_1L_1^0\,{\color{green}f_1(\theta\mid\underline{y})}+w_2L_2^0\,{\color{green}f_2(\theta\mid\underline{y})}}{w_1L_1^0+w_2L_2^0}
```

③ La integral de cada componente

```math
L_i^0=\frac{\Gamma(\alpha_i+\beta_i)}{\Gamma(\alpha_i)\Gamma(\beta_i)}\int_0^1\theta^{\alpha_i+k-1}(1-\theta)^{\beta_i+n-k-1}d\theta=\frac{\Gamma(\alpha_i+\beta_i)}{\Gamma(\alpha_i)\Gamma(\beta_i)}\cdot\frac{\Gamma(\alpha_i+k)\Gamma(\beta_i+n-k)}{\Gamma(\alpha_i+\beta_i+n)}
```

④ Con $`L_i=w_iL_i^0`$. Queda

```math
\boxed{{\color{green}f(\theta\mid\underline{y})=w_1^*\mathcal{BE}_1(\alpha_1+k,\,\beta_1+n-k)+w_2^*\mathcal{BE}_2(\alpha_2+k,\,\beta_2+n-k)}},\quad w_i^*=\frac{L_i}{L_1+L_2},\quad L_i=w_iL_i^0
```

#### 🟣 Paso 5 (b). Predictiva posterior

**Qué queremos:** los éxitos en m ensayos nuevos.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}\big[w_1^*f_1(\theta\mid\underline{y})+w_2^*f_2(\theta\mid\underline{y})\big]}\,d\theta
```

② La integral se separa en dos, una por componente

```math
=w_1^*\int{\color{blue}f(\tilde y\mid\theta)}{\color{green}f_1(\theta\mid\underline{y})}d\theta+w_2^*\int{\color{blue}f(\tilde y\mid\theta)}{\color{green}f_2(\theta\mid\underline{y})}d\theta
```

③ Lo nuevo: $`\tilde y\mid\theta\sim\mathcal{BI}(m,\theta)`$. Cada integral ya se conoce. Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=w_1^*\mathcal{BB}_1(m,\alpha_1+k,\beta_1+n-k)+w_2^*\mathcal{BB}_2(m,\alpha_2+k,\beta_2+n-k)}}\;\;\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟢 Paso 1. Posterior

¿Qué forma tiene?

- **A)** $`w_1\mathcal{BE}(\alpha_1+k,\beta_1+n-k)+w_2\mathcal{BE}(\alpha_2+k,\beta_2+n-k)`$
- **B)** $`\mathcal{BE}(\alpha_1+\alpha_2+k,\beta_1+\beta_2+n-k)`$
- **C)** $`w_1^*\mathcal{BE}(\alpha_1+k,\beta_1+n-k)+w_2^*\mathcal{BE}(\alpha_2+k,\beta_2+n-k)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Los pesos también se actualizan.
- **B)** ❌ Una mixtura no suma parámetros.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 2. Pesos

¿Cuánto vale w₁*?

- **A)** $`\dfrac{L_1}{L_1+L_2}`$
- **B)** $`\dfrac{L_1}{L_2}`$
- **C)** $`w_1`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Los pesos deben sumar 1.
- **C)** ❌ El peso cambia con los datos.

</details>

#### 🟣 Paso 3. Predictiva

¿Qué forma tiene?

- **A)** $`w_1^*\mathcal{BB}_1+w_2^*\mathcal{BB}_2`$
- **B)** $`w_1\mathcal{BB}_1+w_2\mathcal{BB}_2`$
- **C)** $`w_1^*\mathcal{BI}_1+w_2^*\mathcal{BI}_2`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Van los pesos posteriores.
- **C)** ❌ Al integrar θ la binomial pasa a Beta-binomial.

</details>

</details>

---

[⬅️ Anterior](55-pregunta-30-gastos-de-navidad-mixtura-de-normales.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](57-pregunta-32-mixtura-en-poisson.md)

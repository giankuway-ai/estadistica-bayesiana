[⬅️ Anterior](56-pregunta-31-mixtura-en-bernoulli.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](58-pregunta-33-mixtura-en-exponencial.md)

# Pregunta 32: mixtura en Poisson

> **Enunciado**
>
> Modelo Poisson con priori $`f(\theta)=w_1\mathcal G_1(\alpha_1,\beta_1)+w_2\mathcal G_2(\alpha_2,\beta_2)`$; en una muestra de tamaño $`n`$, $`\sum y_i=k`$.
>
> **a.** Demostrar la posterior y hallar $`L_i`$.
>
> **b.** Predictiva de $`\tilde y=\tilde y_i`$.
>
> **c.** Predictiva de $`\tilde y=\sum_{i=1}^m\tilde y_i`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal P(\theta)`$ · Poisson

```math
f(y\mid\theta)=\frac{\theta^{y}\,e^{-\theta}}{y!},\qquad y=0,1,2,\dots
```

**Componente i:** $`\theta\sim \mathcal G(\alpha_i,\,\beta_i)`$ · Gamma

```math
f(\theta)=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\,\theta^{\alpha_i-1}e^{-\beta_i\,\theta},\qquad \theta>0
```

**Predictiva i:** $`\tilde y\mid\underline{y}\sim \mathcal{BN}(\alpha_i+k,\,\beta_i+n)`$ · Binomial negativa

```math
f(\tilde y\mid\underline{y})=\binom{\tilde y+\alpha_i+k-1}{\alpha_i+k-1}\left(\frac{\beta_i+n}{\beta_i+n+1}\right)^{\alpha_i+k}\left(\frac{1}{\beta_i+n+1}\right)^{\tilde y},\qquad \tilde y=0,1,2,\dots
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4 (a). Dist. posterior → 🟣 Paso 5 (b). Predictiva posterior → 🟣 Paso 6 (c). Predictiva posterior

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
{\color{blue}f(y\mid\theta)=\theta^ye^{-\theta}/y!},\qquad 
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

**Qué queremos:** una observación nueva.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}\big[w_1^*f_1(\theta\mid\underline{y})+w_2^*f_2(\theta\mid\underline{y})\big]}\,d\theta
```

#### 🟣 Paso 6 (c). Predictiva posterior

**Qué queremos:** la suma de m observaciones.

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
{\color{blue}f(y\mid\theta)=\theta^ye^{-\theta}/y!},\qquad 
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\theta^ke^{-n\theta}
```

③ Tachamos lo que no depende del parámetro

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^ke^{-n\theta}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** la mixtura de dos conjugadas.

① Partimos de

```math
{\color{orange}f(\theta)=w_1f_1(\theta)+w_2f_2(\theta)}
```

② Cada componente completo

```math
{\color{orange}f_i(\theta)=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\theta^{\alpha_i-1}e^{-\beta_i\theta}}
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
L_i^0=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\int_0^\infty\theta^{\alpha_i+k-1}e^{-(\beta_i+n)\theta}d\theta=\frac{\beta_i^{\alpha_i}}{\Gamma(\alpha_i)}\cdot\frac{\Gamma(\alpha_i+k)}{(\beta_i+n)^{\alpha_i+k}}
```

④ Con $`L_i=w_iL_i^0`$. Queda

```math
\boxed{{\color{green}f(\theta\mid\underline{y})=w_1^*\mathcal G_1(\alpha_1+k,\,\beta_1+n)+w_2^*\mathcal G_2(\alpha_2+k,\,\beta_2+n)}},\quad w_i^*=\frac{L_i}{L_1+L_2},\quad L_i=w_iL_i^0
```

#### 🟣 Paso 5 (b). Predictiva posterior

**Qué queremos:** una observación nueva.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}\big[w_1^*f_1(\theta\mid\underline{y})+w_2^*f_2(\theta\mid\underline{y})\big]}\,d\theta
```

② La integral se separa en dos, una por componente

```math
=w_1^*\int{\color{blue}f(\tilde y\mid\theta)}{\color{green}f_1(\theta\mid\underline{y})}d\theta+w_2^*\int{\color{blue}f(\tilde y\mid\theta)}{\color{green}f_2(\theta\mid\underline{y})}d\theta
```

③ Lo nuevo: $`\tilde y\mid\theta\sim\mathcal P(\theta)`$. Cada integral ya se conoce. Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=w_1^*\mathcal{BN}(\alpha_1+k,\beta_1+n)+w_2^*\mathcal{BN}(\alpha_2+k,\beta_2+n)}}\;\;\blacksquare
```

#### 🟣 Paso 6 (c). Predictiva posterior

**Qué queremos:** la suma de m observaciones.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}\big[w_1^*f_1(\theta\mid\underline{y})+w_2^*f_2(\theta\mid\underline{y})\big]}\,d\theta
```

② La integral se separa en dos, una por componente

```math
=w_1^*\int{\color{blue}f(\tilde y\mid\theta)}{\color{green}f_1(\theta\mid\underline{y})}d\theta+w_2^*\int{\color{blue}f(\tilde y\mid\theta)}{\color{green}f_2(\theta\mid\underline{y})}d\theta
```

③ Lo nuevo: $`\tilde y\mid\theta\sim\mathcal P(m\theta)`$. Cada integral ya se conoce. Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=w_1^*\mathcal{BN}\left(\alpha_1+k,\tfrac{\beta_1+n}{m}\right)+w_2^*\mathcal{BN}\left(\alpha_2+k,\tfrac{\beta_2+n}{m}\right)}}\;\;\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟢 Paso 1. Posterior

¿Qué forma tiene?

- **A)** $`w_1^*\mathcal G(\alpha_1+n,\beta_1+k)+w_2^*\mathcal G(\alpha_2+n,\beta_2+k)`$
- **B)** $`w_1^*\mathcal G(\alpha_1+k,\beta_1+n)+w_2^*\mathcal G(\alpha_2+k,\beta_2+n)`$
- **C)** $`\mathcal G(\alpha_1+\alpha_2+k,\beta_1+\beta_2+n)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ En Poisson k va con la forma.
- **B)** ✅ correcta
- **C)** ❌ No se suman los componentes.

</details>

#### 🟢 Paso 2. Pesos

¿Cuánto vale w₁*?

- **A)** $`\dfrac{L_1}{L_1+L_2}`$
- **B)** $`w_1`$
- **C)** $`\dfrac{L_1}{L_2}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ El peso cambia con los datos.
- **C)** ❌ Los pesos deben sumar 1.

</details>

#### 🟣 Paso 3. Predictiva

¿Qué forma tiene?

- **A)** $`w_1^*\mathcal{BN}(\alpha_1+k,m(\beta_1+n))+w_2^*\mathcal{BN}(\alpha_2+k,m(\beta_2+n))`$
- **B)** $`w_1^*\mathcal P+w_2^*\mathcal P`$
- **C)** $`w_1^*\mathcal{BN}(\alpha_1+k,\frac{\beta_1+n}{m})+w_2^*\mathcal{BN}(\alpha_2+k,\frac{\beta_2+n}{m})`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Con la suma, la tasa se divide entre m.
- **B)** ❌ Al integrar θ sale binomial negativa.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](56-pregunta-31-mixtura-en-bernoulli.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](58-pregunta-33-mixtura-en-exponencial.md)

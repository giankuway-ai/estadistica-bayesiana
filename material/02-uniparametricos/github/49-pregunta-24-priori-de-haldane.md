[⬅️ Anterior](48-pregunta-23-dato-censurado-y-no-censurado.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](50-pregunta-25-priori-plana-solo-en-valores-positivos.md)

# Pregunta 24: priori de Haldane

> **Enunciado**
>
> Demostrar que si $`y\mid\theta\sim\mathcal B(\theta)`$, con la priori de Haldane $`f(\theta)\propto\dfrac{1}{\theta(1-\theta)}`$ la media posterior es igual al estimador de máxima verosimilitud.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal B(\theta)`$ · Bernoulli (es la Binomial con n = 1)

```math
f(y\mid\theta)=\theta^{y}\,(1-\theta)^{1-y},\qquad y\in\{0,1\}
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal{BE}(\alpha_n,\,\beta_n)`$ · Beta

```math
f(\theta\mid\underline{y})=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1},\qquad 0\le\theta\le1
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🟠 Paso 1. Dist. a priori → 🩵 Paso 2. Verosimilitud → 🟢 Paso 3. Posterior y su media

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Haldane es como una Beta(0,0), impropia.
- Multiplica y reconoce la Beta.
- Compara su media con la proporción muestral.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🟠 Paso 1. Dist. a priori

**Qué queremos:** escribirla como potencias.

① Partimos de

```math
{\color{orange}f(\theta)\propto\theta^{-1}(1-\theta)^{-1}}
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de los datos.

① Partimos del producto

```math
{\color{teal}L(\theta\mid\underline{y})=\theta^{k}(1-\theta)^{n-k}}
```

#### 🟢 Paso 3. Posterior y su media

**Qué queremos:** $`{\color{green}E[\theta\mid\underline{y}]}`$

① Multiplicamos y juntamos

```math
{\color{green}f(\theta\mid\underline{y})}\propto\theta^{k-1}(1-\theta)^{n-k-1}\;\Rightarrow\;{\color{green}\theta\mid\underline{y}\sim\mathcal{BE}(k,\;n-k)}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y\in\{0,1\}`$, $`\sum y_i=k`$. **Parámetro:** $`\theta`$

#### 🟠 Paso 1. Dist. a priori

**Qué queremos:** escribirla como potencias.

① Partimos de

```math
{\color{orange}f(\theta)\propto\theta^{-1}(1-\theta)^{-1}}
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de los datos.

① Partimos del producto

```math
{\color{teal}L(\theta\mid\underline{y})=\theta^{k}(1-\theta)^{n-k}}
```

② Su máximo está en

```math
{\color{teal}\hat\theta=k/n}
```

#### 🟢 Paso 3. Posterior y su media

**Qué queremos:** $`{\color{green}E[\theta\mid\underline{y}]}`$

① Multiplicamos y juntamos

```math
{\color{green}f(\theta\mid\underline{y})}\propto\theta^{k-1}(1-\theta)^{n-k-1}\;\Rightarrow\;{\color{green}\theta\mid\underline{y}\sim\mathcal{BE}(k,\;n-k)}
```

② La media de la Beta

```math
{\color{green}E[\theta\mid\underline{y}]}=\frac{k}{\cancel{k}+n-\cancel{k}}
```

③ Queda (válido si 0 < k < n, para que la posterior sea propia)

```math
\boxed{{\color{green}E[\theta\mid\underline{y}]=\frac kn}={\color{teal}\hat\theta}}\;\;\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟢 Paso 1. Posterior

Con Haldane.

- **A)** $`\mathcal{BE}(k-1,\,n-k-1)`$
- **B)** $`\mathcal{BE}(k,\,n-k)`$
- **C)** $`\mathcal{BE}(k+1,\,n-k+1)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El −1 es parte del núcleo.
- **B)** ✅ correcta
- **C)** ❌ Eso sería con la uniforme.

</details>

#### 🟢 Paso 2. Media

Media posterior.

- **A)** $`(k+1)/(n+2)`$
- **B)** $`k/(n-k)`$
- **C)** $`k/n`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la de la uniforme.
- **B)** ❌ La media de Beta(a,b) es a/(a+b).
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](48-pregunta-23-dato-censurado-y-no-censurado.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](50-pregunta-25-priori-plana-solo-en-valores-positivos.md)

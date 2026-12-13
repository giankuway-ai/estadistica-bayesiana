[⬅️ Anterior](27-pregunta-14-poisson-con-exposicion.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](29-pregunta-16-normal-con-media-conocida.md)

# Pregunta 15: binomial con tamaños distintos

> **Enunciado**
>
> Sean $`y_1,y_2,\dots,y_n`$ observaciones independientes tales que $`y_i\mid\theta\sim\mathcal{BI}(N_i,\theta)`$, donde los $`N_i`$ son valores conocidos y $`\theta`$ es el parámetro desconocido de interés. Hallar la distribución posterior para $`\theta`$, considerando que su distribución a priori es $`\mathcal{BE}(\alpha,\beta)`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y_i\mid\theta\sim \mathcal{BI}(N_i,\,\theta)`$ · Binomial

```math
f(y_i\mid\theta)=\binom{N_i}{y_i}\theta^{y_i}(1-\theta)^{N_i-y_i},\qquad y_i=0,1,\dots,N_i
```

**A priori:** $`\theta\sim \mathcal{BE}(\alpha,\,\beta)`$ · Beta

```math
f(\theta)=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\,\theta^{\alpha-1}(1-\theta)^{\beta-1},\qquad 0\le\theta\le1
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal{BE}(\alpha_n,\,\beta_n)`$ · Beta

```math
f(\theta\mid\underline{y})=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1},\qquad 0\le\theta\le1
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4. Dist. posterior

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Los Nᵢ son distintos, así que no puedes usar un solo n: suma.
- Compara con la forma de la Beta.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y_i\mid\theta)=\binom{N_i}{y_i}\theta^{y_i}(1-\theta)^{N_i-y_i}},\qquad y_i=0,1,\dots,N_i
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos. Solo importa la parte que tiene $`\theta`$.

① Partimos de la Beta completa

```math
{\color{orange}f(\theta)=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\,\theta^{\alpha-1}(1-\theta)^{\beta-1}}\qquad 0\le\theta\le1
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$, que todavía no conocemos: lo que se sabe de $`\theta`$ después de ver los datos.

① Partimos del teorema de Bayes

```math
{\color{green}f(\theta\mid\underline{y})}=\frac{{\color{teal}L(\theta\mid\underline{y})}\;{\color{orange}f(\theta)}}{f(\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y_i`$: número de éxitos en $`N_i`$ ensayos. **Parámetro:** $`0\le\theta\le1`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y_i\mid\theta)=\binom{N_i}{y_i}\theta^{y_i}(1-\theta)^{N_i-y_i}},\qquad y_i=0,1,\dots,N_i
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\theta\mid\underline{y})}={\color{blue}\binom{N_1}{y_1}\theta^{y_1}(1-\theta)^{N_1-y_1}}\cdot{\color{blue}\binom{N_2}{y_2}\theta^{y_2}(1-\theta)^{N_2-y_2}}\cdots{\color{blue}\binom{N_n}{y_n}\theta^{y_n}(1-\theta)^{N_n-y_n}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod\binom{N_i}{y_i}\;\theta^{\sum y_i}(1-\theta)^{\sum(N_i-y_i)}
```

④ Tachamos lo que **no depende de** $`\theta`$ (los combinatorios), y el = pasa a ∝

```math
{\color{teal}L(\theta\mid\underline{y})}=\cancel{\prod\binom{N_i}{y_i}}\;{\color{teal}\theta^{\sum y_i}(1-\theta)^{\sum(N_i-y_i)}}
```

⑤ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto\theta^{\sum y_i}(1-\theta)^{\sum(N_i-y_i)}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos. Solo importa la parte que tiene $`\theta`$.

① Partimos de la Beta completa

```math
{\color{orange}f(\theta)=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\,\theta^{\alpha-1}(1-\theta)^{\beta-1}}\qquad 0\le\theta\le1
```

② Tachamos la constante: **no depende de** $`\theta`$

```math
{\color{orange}f(\theta)}=\cancel{\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}}\;{\color{orange}\theta^{\alpha-1}(1-\theta)^{\beta-1}}
```

③ Queda (al quitar la constante, el = pasa a ∝)

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{\alpha-1}(1-\theta)^{\beta-1}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$, que todavía no conocemos: lo que se sabe de $`\theta`$ después de ver los datos.

① Partimos del teorema de Bayes

```math
{\color{green}f(\theta\mid\underline{y})}=\frac{{\color{teal}L(\theta\mid\underline{y})}\;{\color{orange}f(\theta)}}{f(\underline{y})}
```

② Tachamos el denominador: **no depende de** $`\theta`$

```math
{\color{green}f(\theta\mid\underline{y})}=\frac{{\color{teal}L(\theta\mid\underline{y})}\;{\color{orange}f(\theta)}}{\cancel{f(\underline{y})}}
```

```math
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}L(\theta\mid\underline{y})}\cdot{\color{orange}f(\theta)}
```

③ Reemplazamos con lo que salió de los pasos 2 y 3

```math
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}\theta^{\sum y_i}(1-\theta)^{\sum(N_i-y_i)}}\cdot{\color{orange}\theta^{\alpha-1}(1-\theta)^{\beta-1}}
```

④ Juntamos los términos de la misma base (se suman los exponentes)

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{({\color{orange}\alpha}+{\color{teal}\sum y_i})-1}(1-\theta)^{({\color{orange}\beta}+{\color{teal}\sum(N_i-y_i)})-1}
```

⑤ Queda: se compara con la forma de la Beta, $`\theta^{a-1}(1-\theta)^{b-1}`$, y se lee $`a`$ y $`b`$

```math
\boxed{{\color{green}\theta\mid\underline{y}\sim \mathcal{BE}(\alpha_n={\color{orange}\alpha}+{\color{teal}\textstyle\sum y_i},\;\beta_n={\color{orange}\beta}+{\color{teal}\textstyle\sum(N_i-y_i)})}}
```

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1}}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Verosimilitud

Sin constantes.

- **A)** $`\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}`$
- **B)** $`\theta^{\sum y_i}(1-\theta)^{\sum(N_i-y_i)}`$
- **C)** $`\theta^{\sum y_i}(1-\theta)^{\sum N_i}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Cada observación tiene Nᵢ ensayos, no uno.
- **B)** ✅ correcta
- **C)** ❌ En el segundo exponente van los fracasos.

</details>

#### 🟠 Paso 2. Dist. a priori

Núcleo de la Beta.

- **A)** $`\theta^{\alpha}(1-\theta)^{\beta}`$
- **B)** $`\theta^{\alpha-1}(1-\theta)^{\beta-1}`$
- **C)** $`\theta^{\alpha-1}e^{-\beta\theta}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Los exponentes llevan −1.
- **B)** ✅ correcta
- **C)** ❌ Ese es el núcleo de la Gamma.

</details>

#### 🟢 Paso 3. Dist. posterior

Junta los dos núcleos.

- **A)** $`\mathcal{BE}\left(\alpha+\sum y_i-1,\;\beta+\sum(N_i-y_i)-1\right)`$
- **B)** $`\mathcal{BE}\left(\alpha+\sum y_i,\;\beta+\sum(N_i-y_i)\right)`$
- **C)** $`\mathcal{BE}\left(\alpha+\sum y_i,\;\beta+\sum N_i\right)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El −1 es parte de la forma del núcleo, no del parámetro.
- **B)** ✅ correcta
- **C)** ❌ El segundo parámetro suma fracasos.

</details>

</details>

---

[⬅️ Anterior](27-pregunta-14-poisson-con-exposicion.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](29-pregunta-16-normal-con-media-conocida.md)

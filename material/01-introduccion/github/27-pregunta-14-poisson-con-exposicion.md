[⬅️ Anterior](26-pregunta-13-modelo-de-nakagami.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](28-pregunta-15-binomial-con-tamanos-distintos.md)

# Pregunta 14: Poisson con exposición

> **Enunciado**
>
> Sean $`y_1,y_2,\dots,y_n`$ observaciones independientes tales que $`y_i\mid\theta\sim\mathcal P(t_i\theta)`$, donde los $`t_i`$ son valores positivos y conocidos de una variable explicativa $`t`$ y $`\theta`$ es el parámetro desconocido de interés. En epidemiología, el parámetro $`\theta`$ es llamado tasa y $`t_i`$ es llamado la exposición de la $`i`$-ésima unidad. Hallar la distribución posterior para $`\theta`$, considerando que su distribución a priori es $`\mathcal G(\alpha,\beta)`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y_i\mid\theta\sim \mathcal P(t_i\theta)`$ · Poisson

```math
f(y_i\mid\theta)=\frac{t_i\theta^{y_i}\,e^{-t_i\theta}}{y_i!},\qquad y_i=0,1,2,\dots
```

**A priori:** $`\theta\sim \mathcal G(\alpha,\,\beta)`$ · Gamma

```math
f(\theta)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\,\theta},\qquad \theta>0
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal G(\alpha+\sum y_i,\,\beta+\sum t_i)`$ · Gamma

```math
f(\theta\mid\underline{y})=\frac{\left(\beta+\sum t_i\right)^{\alpha+\sum y_i}}{\Gamma(\alpha+\sum y_i)}\,\theta^{\alpha+\sum y_i-1}e^{-\beta+\sum t_i\,\theta},\qquad \theta>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4. Dist. posterior

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Cada unidad tiene su propia media: tᵢθ.
- Lo que no tiene θ, incluidos los tᵢ sueltos, se descarta.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** cómo se genera cada unidad: Poisson con media propia $`t_i\theta`$.

① Partimos de

```math
{\color{blue}f(y_i\mid\theta)=\frac{(t_i\theta)^{y_i}e^{-t_i\theta}}{y_i!}},\qquad y_i=0,1,2,\dots
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos. Solo importa la parte que tiene $`\theta`$.

① Partimos de la Gamma completa

```math
{\color{orange}f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\theta}}\qquad \theta>0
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

**Variable:** $`y_i`$: número de eventos en la unidad $`i`$, con exposición $`t_i`$. **Parámetro:** $`\theta>0`$, tasa

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** cómo se genera cada unidad: Poisson con media propia $`t_i\theta`$.

① Partimos de

```math
{\color{blue}f(y_i\mid\theta)=\frac{(t_i\theta)^{y_i}e^{-t_i\theta}}{y_i!}},\qquad y_i=0,1,2,\dots
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\theta\mid\underline{y})}={\color{blue}\frac{(t_1\theta)^{y_1}e^{-t_1\theta}}{y_1!}}\cdot{\color{blue}\frac{(t_2\theta)^{y_2}e^{-t_2\theta}}{y_2!}}\cdots{\color{blue}\frac{(t_n\theta)^{y_n}e^{-t_n\theta}}{y_n!}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\frac{\prod t_i^{y_i}\;\theta^{\sum y_i}\,e^{-\theta\sum t_i}}{\prod y_i!}
```

④ Tachamos lo que **no depende de** $`\theta`$ (los $`t_i`$ sueltos y los factoriales), y el = pasa a ∝

```math
{\color{teal}L(\theta\mid\underline{y})}=\frac{\cancel{\prod t_i^{y_i}}\;{\color{teal}\theta^{\sum y_i}\,e^{-\theta\sum t_i}}}{\cancel{\prod y_i!}}
```

⑤ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto\theta^{\sum y_i}e^{-\theta\sum t_i}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos. Solo importa la parte que tiene $`\theta`$.

① Partimos de la Gamma completa

```math
{\color{orange}f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\theta}}\qquad \theta>0
```

② Tachamos la constante: **no depende de** $`\theta`$

```math
{\color{orange}f(\theta)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;{\color{orange}\theta^{\alpha-1}e^{-\beta\theta}}
```

③ Queda (al quitar la constante, el = pasa a ∝)

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{\alpha-1}e^{-\beta\theta}}}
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
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}\theta^{\sum y_i}e^{-\theta\sum t_i}}\cdot{\color{orange}\theta^{\alpha-1}e^{-\beta\theta}}
```

④ Juntamos los términos de la misma base (se suman los exponentes)

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{({\color{orange}\alpha}+{\color{teal}\sum y_i})-1}\,e^{-({\color{orange}\beta}+{\color{teal}\sum t_i})\theta}
```

⑤ Queda: se compara con la forma de la Gamma, $`\theta^{a-1}e^{-b\theta}`$, y se lee $`a`$ y $`b`$

```math
\boxed{{\color{green}\theta\mid\underline{y}\sim \mathcal G(\alpha_n={\color{orange}\alpha}+{\color{teal}\textstyle\sum y_i},\;\beta_n={\color{orange}\beta}+{\color{teal}\textstyle\sum t_i})}}
```

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

La unidad i tiene exposición tᵢ.

- **A)** $`y_i\mid\theta\sim\mathcal P(\theta)`$
- **B)** $`y_i\mid\theta\sim\mathcal P(t_i\theta)`$
- **C)** $`y_i\mid\theta\sim\mathcal P(\theta/t_i)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta la exposición en la media.
- **B)** ✅ correcta
- **C)** ❌ A más exposición, más eventos esperados.

</details>

#### 🩵 Paso 2. Verosimilitud

Sin constantes.

- **A)** $`\theta^{\sum y_i}e^{-n\theta}`$
- **B)** $`\theta^{\sum t_i}e^{-\theta\sum y_i}`$
- **C)** $`\theta^{\sum y_i}e^{-\theta\sum t_i}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Las medias son distintas: se suman las tᵢ.
- **B)** ❌ Están intercambiados.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 3. Dist. posterior

Con priori Gamma(α, β).

- **A)** $`\mathcal G(\alpha+\sum y_i,\;\beta+n)`$
- **B)** $`\mathcal G(\alpha+\sum y_i,\;\beta+\sum t_i)`$
- **C)** $`\mathcal G(\alpha+\sum t_i,\;\beta+\sum y_i)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Eso vale si todas las tᵢ fueran 1.
- **B)** ✅ correcta
- **C)** ❌ Los datos van con la forma.

</details>

</details>

---

[⬅️ Anterior](26-pregunta-13-modelo-de-nakagami.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](28-pregunta-15-binomial-con-tamanos-distintos.md)

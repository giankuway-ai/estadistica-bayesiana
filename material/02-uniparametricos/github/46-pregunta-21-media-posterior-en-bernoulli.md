[⬅️ Anterior](45-pregunta-20-media-posterior-en-exponencial.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](47-pregunta-22-media-posterior-en-la-normal.md)

# Pregunta 21: media posterior en Bernoulli

> **Enunciado**
>
> Se tienen $`n`$ ensayos de Bernoulli con parámetro $`\theta\sim`$ beta$`(\alpha,\beta)`$. Demostrar que la media posterior está entre la media a priori y la proporción de éxitos.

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

🩵 Paso 1. Verosimilitud y estimador de máxima verosimilitud → 🟠 Paso 2. Media a priori → 🟢 Paso 3. Media posterior → 🟢 Paso 4. Separar en dos pesos

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Halla tres cosas: el estimador clásico, la media a priori y la media posterior.
- Un promedio ponderado siempre está entre los dos valores.
- Multiplica y divide por lo que te falta para que aparezcan la media a priori y el estimador.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🩵 Paso 1. Verosimilitud y estimador de máxima verosimilitud

**Qué queremos:** $`\hat\theta`$, lo que dicen los datos solos.

① Partimos de la verosimilitud

```math
{\color{teal}L=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}
```

#### 🟠 Paso 2. Media a priori

**Qué queremos:** lo que se esperaba antes de los datos.

① Partimos de la priori

```math
{\color{orange}E[\theta]=\frac{\alpha}{\alpha+\beta}}
```

#### 🟢 Paso 3. Media posterior

**Qué queremos:** la media después de los datos.

① Partimos de la posterior conjugada

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}
```

#### 🟢 Paso 4. Separar en dos pesos

**Qué queremos:** ver el promedio ponderado.

① Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo

```math
\frac{\alpha+\sum y_i}{\alpha+\beta+n}=\underbrace{\frac{\alpha+\beta}{\alpha+\beta+n}}_{w}{\color{orange}\frac{\alpha}{\alpha+\beta}}+\underbrace{\frac{n}{\alpha+\beta+n}}_{1-w}{\color{teal}\bar y}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Idea:** escribir la media posterior como $`w\,E[\theta]+(1-w)\,\hat\theta`$ con $`0<w<1`$: un promedio ponderado siempre queda entre los dos.

#### 🩵 Paso 1. Verosimilitud y estimador de máxima verosimilitud

**Qué queremos:** $`\hat\theta`$, lo que dicen los datos solos.

① Partimos de la verosimilitud

```math
{\color{teal}L=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}
```

② Se deriva el logaritmo y se iguala a cero. Queda

```math
{\color{teal}\hat\theta=\bar y}
```

#### 🟠 Paso 2. Media a priori

**Qué queremos:** lo que se esperaba antes de los datos.

① Partimos de la priori

```math
{\color{orange}E[\theta]=\frac{\alpha}{\alpha+\beta}}
```

#### 🟢 Paso 3. Media posterior

**Qué queremos:** la media después de los datos.

① Partimos de la posterior conjugada

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}
```

② Su media

```math
{\color{green}E[\theta\mid\underline{y}]=\frac{\alpha+\sum y_i}{\alpha+\beta+n}}
```

#### 🟢 Paso 4. Separar en dos pesos

**Qué queremos:** ver el promedio ponderado.

① Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo

```math
\frac{\alpha+\sum y_i}{\alpha+\beta+n}=\underbrace{\frac{\alpha+\beta}{\alpha+\beta+n}}_{w}{\color{orange}\frac{\alpha}{\alpha+\beta}}+\underbrace{\frac{n}{\alpha+\beta+n}}_{1-w}{\color{teal}\bar y}
```

② Los pesos son positivos y suman 1, así que la media posterior queda entre ambos

```math
\boxed{{\color{green}E[\theta\mid\underline{y}]}=w\,{\color{orange}E[\theta]}+(1-w)\,{\color{teal}\hat\theta},\quad 0<w<1}\;\;\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Estimador de máxima verosimilitud

¿Cuál es?

- **A)** $`\frac{\alpha}{\alpha+\beta}`$
- **B)** $`\bar y`$
- **C)** $`\frac{\alpha+\sum y_i}{\alpha+\beta+n}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la media a priori.
- **B)** ✅ correcta
- **C)** ❌ Esa es la media posterior.

</details>

#### 🟢 Paso 2. Media posterior

¿Cuál es?

- **A)** $`\frac{\alpha+\sum y_i}{\alpha+\beta+n}`$
- **B)** $`\bar y`$
- **C)** $`\frac{\alpha}{\alpha+\beta}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Esa ignora la priori.
- **C)** ❌ Falta actualizar con los datos.

</details>

#### 🟢 Paso 3. El peso

¿Cuánto vale w?

- **A)** $`\dfrac{n}{\alpha+\beta+n}`$
- **B)** $`\dfrac{\alpha+\beta}{\alpha+\beta+n}`$
- **C)** $`\dfrac{\alpha}{\alpha+\beta+n}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ese es el peso de los datos.
- **B)** ✅ correcta
- **C)** ❌ Falta β.

</details>

</details>

---

[⬅️ Anterior](45-pregunta-20-media-posterior-en-exponencial.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](47-pregunta-22-media-posterior-en-la-normal.md)

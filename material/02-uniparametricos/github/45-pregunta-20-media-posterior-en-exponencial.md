[⬅️ Anterior](44-pregunta-19-media-posterior-en-poisson.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](46-pregunta-21-media-posterior-en-bernoulli.md)

# Pregunta 20: media posterior en exponencial

> **Enunciado**
>
> Muestra de tamaño $`n`$ de $`\mathcal E(\theta)`$ con $`\theta\sim\mathcal G(\alpha,\beta)`$.
>
> **a.** Demostrar que la media posterior está entre la media a priori y el estimador de máxima verosimilitud.
>
> **b.** Demostrar que con la priori de Jeffreys la media posterior es igual al estimador.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal E(\theta)`$ · Exponencial

```math
f(y\mid\theta)=\theta\,e^{-\theta\,y},\qquad y>0
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n\,\theta},\qquad \theta>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🩵 Paso 1. Verosimilitud y estimador de máxima verosimilitud → 🟠 Paso 2. Media a priori → 🟢 Paso 3. Media posterior → 🟢 Paso 4. Separar en dos pesos → 🟢 Paso 5 (b). Con la priori de Jeffreys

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
{\color{teal}L=\theta^ne^{-\theta\sum y_i}}
```

#### 🟠 Paso 2. Media a priori

**Qué queremos:** lo que se esperaba antes de los datos.

① Partimos de la priori

```math
{\color{orange}E[\theta]=\frac\alpha\beta}
```

#### 🟢 Paso 3. Media posterior

**Qué queremos:** la media después de los datos.

① Partimos de la posterior conjugada

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}
```

#### 🟢 Paso 4. Separar en dos pesos

**Qué queremos:** ver el promedio ponderado.

① Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo

```math
\frac{\alpha+n}{\beta+\sum y_i}=\underbrace{\frac{\beta}{\beta+\sum y_i}}_{w}{\color{orange}\frac\alpha\beta}+\underbrace{\frac{\sum y_i}{\beta+\sum y_i}}_{1-w}{\color{teal}\frac{n}{\sum y_i}}
```

#### 🟢 Paso 5 (b). Con la priori de Jeffreys

**Qué queremos:** comparar la media posterior con el estimador.

① Partimos de la priori (16e)

```math
{\color{orange}f(\theta)\propto\theta^{-1}}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Idea:** escribir la media posterior como $`w\,E[\theta]+(1-w)\,\hat\theta`$ con $`0<w<1`$: un promedio ponderado siempre queda entre los dos.

#### 🩵 Paso 1. Verosimilitud y estimador de máxima verosimilitud

**Qué queremos:** $`\hat\theta`$, lo que dicen los datos solos.

① Partimos de la verosimilitud

```math
{\color{teal}L=\theta^ne^{-\theta\sum y_i}}
```

② Se deriva el logaritmo y se iguala a cero. Queda

```math
{\color{teal}\hat\theta=\frac{n}{\sum y_i}}
```

#### 🟠 Paso 2. Media a priori

**Qué queremos:** lo que se esperaba antes de los datos.

① Partimos de la priori

```math
{\color{orange}E[\theta]=\frac\alpha\beta}
```

#### 🟢 Paso 3. Media posterior

**Qué queremos:** la media después de los datos.

① Partimos de la posterior conjugada

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}
```

② Su media

```math
{\color{green}E[\theta\mid\underline{y}]=\frac{\alpha+n}{\beta+\sum y_i}}
```

#### 🟢 Paso 4. Separar en dos pesos

**Qué queremos:** ver el promedio ponderado.

① Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo

```math
\frac{\alpha+n}{\beta+\sum y_i}=\underbrace{\frac{\beta}{\beta+\sum y_i}}_{w}{\color{orange}\frac\alpha\beta}+\underbrace{\frac{\sum y_i}{\beta+\sum y_i}}_{1-w}{\color{teal}\frac{n}{\sum y_i}}
```

② Los pesos son positivos y suman 1, así que la media posterior queda entre ambos

```math
\boxed{{\color{green}E[\theta\mid\underline{y}]}=w\,{\color{orange}E[\theta]}+(1-w)\,{\color{teal}\hat\theta},\quad 0<w<1}\;\;\blacksquare
```

#### 🟢 Paso 5 (b). Con la priori de Jeffreys

**Qué queremos:** comparar la media posterior con el estimador.

① Partimos de la priori (16e)

```math
{\color{orange}f(\theta)\propto\theta^{-1}}
```

② Multiplicamos por la verosimilitud

```math
{\color{green}f(\theta\mid\underline{y})}\propto\theta^{n-1}e^{-\theta\sum y_i}\;\Rightarrow\;{\color{green}\theta\mid\underline{y}\sim\mathcal G(n,\textstyle\sum y_i)}
```

③ Queda

```math
\boxed{{\color{green}E[\theta\mid\underline{y}]=\frac{n}{\sum y_i}}={\color{teal}\hat\theta}}\;\;\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Estimador de máxima verosimilitud

¿Cuál es?

- **A)** $`\frac{\alpha+n}{\beta+\sum y_i}`$
- **B)** $`\frac{n}{\sum y_i}`$
- **C)** $`\frac\alpha\beta`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la media posterior.
- **B)** ✅ correcta
- **C)** ❌ Esa es la media a priori.

</details>

#### 🟢 Paso 2. Media posterior

¿Cuál es?

- **A)** $`\frac{n}{\sum y_i}`$
- **B)** $`\frac\alpha\beta`$
- **C)** $`\frac{\alpha+n}{\beta+\sum y_i}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa ignora la priori.
- **B)** ❌ Falta actualizar con los datos.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 3. Jeffreys

Posterior con la priori de Jeffreys.

- **A)** $`\mathcal G(n+1,\,\sum y_i)`$
- **B)** $`\mathcal G(n,\,\sum y_i)`$
- **C)** $`\mathcal G(n,\,n)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ La priori resta 1 al exponente.
- **B)** ✅ correcta
- **C)** ❌ La tasa es la suma de datos.

</details>

</details>

---

[⬅️ Anterior](44-pregunta-19-media-posterior-en-poisson.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](46-pregunta-21-media-posterior-en-bernoulli.md)

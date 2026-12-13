[⬅️ Anterior](43-pregunta-18-defectos-en-tela-sin-informacion-previ.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](45-pregunta-20-media-posterior-en-exponencial.md)

# Pregunta 19: media posterior en Poisson

> **Enunciado**
>
> Muestra de tamaño $`n`$ de $`\mathcal P(\theta)`$ con $`\theta\sim\mathcal G(\alpha,\beta)`$. Demostrar que la media posterior siempre está entre la media a priori y el estimador de máxima verosimilitud. Sugerencia: $`E[\theta\mid y]=wE[\theta]+(1-w)\hat\theta`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal P(\theta)`$ · Poisson

```math
f(y\mid\theta)=\frac{\theta^{y}\,e^{-\theta}}{y!},\qquad y=0,1,2,\dots
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n\,\theta},\qquad \theta>0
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
{\color{teal}L\propto\theta^{\sum y_i}e^{-n\theta}}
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
{\color{green}\theta\mid\underline{y}\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}
```

#### 🟢 Paso 4. Separar en dos pesos

**Qué queremos:** ver el promedio ponderado.

① Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo

```math
\frac{\alpha+\sum y_i}{\beta+n}=\underbrace{\frac{\beta}{\beta+n}}_{w}{\color{orange}\frac\alpha\beta}+\underbrace{\frac{n}{\beta+n}}_{1-w}{\color{teal}\bar y}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Idea:** escribir la media posterior como $`w\,E[\theta]+(1-w)\,\hat\theta`$ con $`0<w<1`$: un promedio ponderado siempre queda entre los dos.

#### 🩵 Paso 1. Verosimilitud y estimador de máxima verosimilitud

**Qué queremos:** $`\hat\theta`$, lo que dicen los datos solos.

① Partimos de la verosimilitud

```math
{\color{teal}L\propto\theta^{\sum y_i}e^{-n\theta}}
```

② Se deriva el logaritmo y se iguala a cero. Queda

```math
{\color{teal}\hat\theta=\bar y}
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
{\color{green}\theta\mid\underline{y}\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}
```

② Su media

```math
{\color{green}E[\theta\mid\underline{y}]=\frac{\alpha+\sum y_i}{\beta+n}}
```

#### 🟢 Paso 4. Separar en dos pesos

**Qué queremos:** ver el promedio ponderado.

① Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo

```math
\frac{\alpha+\sum y_i}{\beta+n}=\underbrace{\frac{\beta}{\beta+n}}_{w}{\color{orange}\frac\alpha\beta}+\underbrace{\frac{n}{\beta+n}}_{1-w}{\color{teal}\bar y}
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

- **A)** $`\bar y`$
- **B)** $`\frac{\alpha+\sum y_i}{\beta+n}`$
- **C)** $`\frac\alpha\beta`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Esa es la media posterior.
- **C)** ❌ Esa es la media a priori.

</details>

#### 🟢 Paso 2. Media posterior

¿Cuál es?

- **A)** $`\frac\alpha\beta`$
- **B)** $`\bar y`$
- **C)** $`\frac{\alpha+\sum y_i}{\beta+n}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta actualizar con los datos.
- **B)** ❌ Esa ignora la priori.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 3. El peso

¿Cuánto vale w?

- **A)** $`\dfrac{\alpha}{\alpha+n}`$
- **B)** $`\dfrac{n}{\beta+n}`$
- **C)** $`\dfrac{\beta}{\beta+n}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ En Poisson pesa β.
- **B)** ❌ Ese es el peso de los datos.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](43-pregunta-18-defectos-en-tela-sin-informacion-previ.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](45-pregunta-20-media-posterior-en-exponencial.md)

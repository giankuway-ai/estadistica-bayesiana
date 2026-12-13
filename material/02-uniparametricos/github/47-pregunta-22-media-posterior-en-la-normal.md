[⬅️ Anterior](46-pregunta-21-media-posterior-en-bernoulli.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](48-pregunta-23-dato-censurado-y-no-censurado.md)

# Pregunta 22: media posterior en la normal

> **Enunciado**
>
> Muestra de tamaño $`n`$ de $`\mathcal N(\theta,\sigma^2)`$ con varianza conocida. Demostrar que la media posterior está entre la media a priori y el estimador de máxima verosimilitud.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal N(\theta,\,\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\theta)=\frac{1}{\sqrt{2\pi\,\sigma^2}}\exp\left\{-\frac{(y-\theta)^2}{2\,\sigma^2}\right\},\qquad y\in\mathbb R
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal N(\mu_n,\,\tau_n^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(\theta\mid\underline{y})=\frac{1}{\sqrt{2\pi\,\tau_n^2}}\exp\left\{-\frac{(\theta-\mu_n)^2}{2\,\tau_n^2}\right\},\qquad \theta\in\mathbb R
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
{\color{teal}L\propto\exp\{-n(\theta-\bar y)^2/(2\sigma^2)\}}
```

#### 🟠 Paso 2. Media a priori

**Qué queremos:** lo que se esperaba antes de los datos.

① Partimos de la priori

```math
{\color{orange}E[\theta]=\mu_0}
```

#### 🟢 Paso 3. Media posterior

**Qué queremos:** la media después de los datos.

① Partimos de la posterior conjugada

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal N(\mu_n,\tau_n^2)}
```

#### 🟢 Paso 4. Separar en dos pesos

**Qué queremos:** ver el promedio ponderado.

① Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo

```math
\mu_n=\underbrace{\frac{1/\tau_0^2}{1/\tau_0^2+n/\sigma^2}}_{w}{\color{orange}\mu_0}+\underbrace{\frac{n/\sigma^2}{1/\tau_0^2+n/\sigma^2}}_{1-w}{\color{teal}\bar y}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Idea:** escribir la media posterior como $`w\,E[\theta]+(1-w)\,\hat\theta`$ con $`0<w<1`$: un promedio ponderado siempre queda entre los dos.

#### 🩵 Paso 1. Verosimilitud y estimador de máxima verosimilitud

**Qué queremos:** $`\hat\theta`$, lo que dicen los datos solos.

① Partimos de la verosimilitud

```math
{\color{teal}L\propto\exp\{-n(\theta-\bar y)^2/(2\sigma^2)\}}
```

② Se deriva el logaritmo y se iguala a cero. Queda

```math
{\color{teal}\hat\theta=\bar y}
```

#### 🟠 Paso 2. Media a priori

**Qué queremos:** lo que se esperaba antes de los datos.

① Partimos de la priori

```math
{\color{orange}E[\theta]=\mu_0}
```

#### 🟢 Paso 3. Media posterior

**Qué queremos:** la media después de los datos.

① Partimos de la posterior conjugada

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal N(\mu_n,\tau_n^2)}
```

② Su media

```math
{\color{green}E[\theta\mid\underline{y}]=\frac{\mu_0/\tau_0^2+n\bar y/\sigma^2}{1/\tau_0^2+n/\sigma^2}}
```

#### 🟢 Paso 4. Separar en dos pesos

**Qué queremos:** ver el promedio ponderado.

① Separamos la fracción en la parte de la priori y la de los datos, multiplicando y dividiendo

```math
\mu_n=\underbrace{\frac{1/\tau_0^2}{1/\tau_0^2+n/\sigma^2}}_{w}{\color{orange}\mu_0}+\underbrace{\frac{n/\sigma^2}{1/\tau_0^2+n/\sigma^2}}_{1-w}{\color{teal}\bar y}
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

- **A)** $`\frac{\mu_0/\tau_0^2+n\bar y/\sigma^2}{1/\tau_0^2+n/\sigma^2}`$
- **B)** $`\mu_0`$
- **C)** $`\bar y`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la media posterior.
- **B)** ❌ Esa es la media a priori.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 2. Media posterior

¿Cuál es?

- **A)** $`\mu_0`$
- **B)** $`\bar y`$
- **C)** $`\frac{\mu_0/\tau_0^2+n\bar y/\sigma^2}{1/\tau_0^2+n/\sigma^2}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta actualizar con los datos.
- **B)** ❌ Esa ignora la priori.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 3. El peso

¿Qué representa w?

- **A)** La varianza de la priori entre la total
- **B)** La proporción n/(n+1)
- **C)** La precisión de la priori entre la precisión total

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Los pesos son precisiones: 1/varianza.
- **B)** ❌ Depende de τ₀ y σ.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](46-pregunta-21-media-posterior-en-bernoulli.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](48-pregunta-23-dato-censurado-y-no-censurado.md)

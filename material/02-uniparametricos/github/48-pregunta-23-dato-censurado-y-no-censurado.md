[⬅️ Anterior](47-pregunta-22-media-posterior-en-la-normal.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](49-pregunta-24-priori-de-haldane.md)

# Pregunta 23: dato censurado y no censurado

> **Enunciado**
>
> **a.** $`y\mid\theta`$ es exponencial con tasa $`\theta`$ y $`\theta\sim\mathcal G(\alpha,\beta)`$. Se observa que $`y\ge100`$, sin el valor exacto. Hallar la posterior, su media y varianza.
>
> **b.** ¿Y si se observa $`y=100`$?

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal E(\theta)`$ · Exponencial

```math
f(y\mid\theta)=\theta\,e^{-\theta\,y},\qquad y>0
```

**A priori:** $`\theta\sim \mathcal G(\alpha,\,\beta)`$ · Gamma

```math
f(\theta)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\,\theta},\qquad \theta>0
```

$`E=\frac{\alpha}{\beta},\;\;Var=\frac{\alpha}{\beta^2},\;\;Moda=\frac{\alpha-1}{\beta}`$

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2 (a). Verosimilitud censurada → 🟢 Paso 3 (a). Posterior → 🟢 Paso 4 (b). Posterior con el dato exacto

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Si no conoces el valor, la verosimilitud es la probabilidad del suceso.
- Pr(y ≥ 100) es la cola de la exponencial.
- En b la verosimilitud es la densidad: trae un θ más.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0
```

#### 🩵 Paso 2 (a). Verosimilitud censurada

**Qué queremos:** lo que informa saber que y ≥ 100.

① Partimos de la probabilidad del suceso, no de la densidad

```math
{\color{teal}L(\theta)}=\Pr(y\ge100\mid\theta)=\int_{100}^\infty{\color{blue}\theta e^{-\theta y}}\,dy
```

#### 🟢 Paso 3 (a). Posterior

**Qué queremos:** actualizar con y ≥ 100.

① Partimos de Bayes

```math
{\color{green}f(\theta\mid y\ge100)}\propto{\color{teal}e^{-100\theta}}\cdot{\color{orange}\theta^{\alpha-1}e^{-\beta\theta}}
```

#### 🟢 Paso 4 (b). Posterior con el dato exacto

**Qué queremos:** actualizar con y = 100.

① La verosimilitud ahora es la densidad

```math
{\color{teal}L(\theta)=\theta e^{-100\theta}}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: tiempo de espera, $`y>0`$. **Parámetro:** $`\theta>0`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0
```

#### 🩵 Paso 2 (a). Verosimilitud censurada

**Qué queremos:** lo que informa saber que y ≥ 100.

① Partimos de la probabilidad del suceso, no de la densidad

```math
{\color{teal}L(\theta)}=\Pr(y\ge100\mid\theta)=\int_{100}^\infty{\color{blue}\theta e^{-\theta y}}\,dy
```

② Queda

```math
\boxed{{\color{teal}L(\theta)=e^{-100\theta}}}
```

#### 🟢 Paso 3 (a). Posterior

**Qué queremos:** actualizar con y ≥ 100.

① Partimos de Bayes

```math
{\color{green}f(\theta\mid y\ge100)}\propto{\color{teal}e^{-100\theta}}\cdot{\color{orange}\theta^{\alpha-1}e^{-\beta\theta}}
```

② Juntamos. Queda

```math
\boxed{{\color{green}\theta\mid y\ge100\sim\mathcal G(\alpha,\;\beta+100)}}
```

③ Media y varianza de la Gamma

```math
{\color{green}E=\frac{\alpha}{\beta+100},\qquad Var=\frac{\alpha}{(\beta+100)^2}}
```

#### 🟢 Paso 4 (b). Posterior con el dato exacto

**Qué queremos:** actualizar con y = 100.

① La verosimilitud ahora es la densidad

```math
{\color{teal}L(\theta)=\theta e^{-100\theta}}
```

② Multiplicamos por la priori. Queda

```math
\boxed{{\color{green}\theta\mid y=100\sim\mathcal G(\alpha+1,\;\beta+100)}}
```

③ Media y varianza

```math
{\color{green}E=\frac{\alpha+1}{\beta+100},\qquad Var=\frac{\alpha+1}{(\beta+100)^2}}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Verosimilitud censurada

Solo se sabe que y ≥ 100.

- **A)** $`e^{-100\theta}`$
- **B)** $`\theta e^{-100\theta}`$
- **C)** $`1-e^{-100\theta}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Esa es la del dato exacto.
- **C)** ❌ Esa es Pr(y < 100).

</details>

#### 🟢 Paso 2. Posterior a

Con y ≥ 100.

- **A)** $`\mathcal G(\alpha,\,\beta)`$
- **B)** $`\mathcal G(\alpha+1,\,\beta+100)`$
- **C)** $`\mathcal G(\alpha,\,\beta+100)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Sí informa: la tasa cambia.
- **B)** ❌ No se observó un tiempo: la forma no sube.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 3. Posterior b

Con y = 100.

- **A)** $`\mathcal G(\alpha+1,\,\beta+100)`$
- **B)** $`\mathcal G(\alpha+100,\,\beta+1)`$
- **C)** $`\mathcal G(\alpha,\,\beta+100)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Están intercambiados.
- **C)** ❌ Un dato observado suma 1 a la forma.

</details>

</details>

---

[⬅️ Anterior](47-pregunta-22-media-posterior-en-la-normal.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](49-pregunta-24-priori-de-haldane.md)

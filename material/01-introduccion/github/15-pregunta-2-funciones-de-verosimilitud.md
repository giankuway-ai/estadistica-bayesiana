[⬅️ Anterior](14-pregunta-1-hemofilia.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](16-pregunta-3-mezcla-de-dos-normales.md)

# Pregunta 2: funciones de verosimilitud

> **Enunciado**
>
> Hallar la función de verosimilitud, considerando una muestra aleatoria de tamaño $`n`$, obtenida de las siguientes distribuciones:
>
> **a.** Bernoulli$`(\theta)`$. **b.** Poisson$`(\lambda)`$. **c.** Exponencial$`(\lambda)`$.
>
> **d.** Normal$`(\mu,\sigma^2)`$. Expresar la función de verosimilitud en términos de la media y la varianza muestral.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental a:** $`y\mid\theta\sim \mathcal B(\theta)`$ · Bernoulli (es la Binomial con n = 1)

```math
f(y\mid\theta)=\theta^{y}\,(1-\theta)^{1-y},\qquad y\in\{0,1\}
```

**Fundamental b:** $`y\mid\lambda\sim \mathcal P(\lambda)`$ · Poisson

```math
f(y\mid\lambda)=\frac{\lambda^{y}\,e^{-\lambda}}{y!},\qquad y=0,1,2,\dots
```

**Fundamental c:** $`y\mid\lambda\sim \mathcal E(\lambda)`$ · Exponencial

```math
f(y\mid\lambda)=\lambda\,e^{-\lambda\,y},\qquad y>0
```

**Fundamental d:** $`y\mid\mu,\sigma^2\sim \mathcal N(\mu,\,\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\mu,\sigma^2)=\frac{1}{\sqrt{2\pi\,\sigma^2}}\exp\left\{-\frac{(y-\mu)^2}{2\,\sigma^2}\right\},\qquad y\in\mathbb R
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 a. Paso 1. Dist. fundamental Bernoulli → 🩵 a. Paso 2. Verosimilitud → 🔵 b. Paso 1. Dist. fundamental Poisson → 🩵 b. Paso 2. Verosimilitud → 🔵 c. Paso 1. Dist. fundamental exponencial → 🩵 c. Paso 2. Verosimilitud → 🔵 d. Paso 1. Dist. fundamental normal → 🩵 d. Paso 2. Verosimilitud → 🩵 d. Paso 3. En términos de la media y la varianza muestral

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- La muestra es aleatoria: las observaciones son independientes.
- Escribe la función de **una** observación y multiplícala n veces.
- En la normal, suma y resta ȳ dentro del cuadrado.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 a. Paso 1. Dist. fundamental Bernoulli

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y\in\{0,1\}
```

#### 🩵 a. Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

#### 🔵 b. Paso 1. Dist. fundamental Poisson

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\lambda)=\frac{e^{-\lambda}\lambda^{y}}{y!}},\qquad y=0,1,2,\dots
```

#### 🩵 b. Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\lambda`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \lambda)}
```

#### 🔵 c. Paso 1. Dist. fundamental exponencial

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\lambda)=\lambda e^{-\lambda y}},\qquad y>0
```

#### 🩵 c. Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\lambda`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \lambda)}
```

#### 🔵 d. Paso 1. Dist. fundamental normal

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\mu,\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y-\mu)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R
```

#### 🩵 d. Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\mu,\sigma^2`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\mu,\sigma^2\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \mu,\sigma^2)}
```

#### 🩵 d. Paso 3. En términos de la media y la varianza muestral

**Qué queremos:** que aparezcan $`\bar y`$ y $`s^2`$ en lugar de cada $`y_i`$.

① Partimos de la suma de cuadrados

```math
\sum(y_i-\mu)^2
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

En los cuatro casos se hace el mismo recorrido: **fundamental** de una observación → producto de las $`n`$ → juntar → tachar → resultado.

#### 🔵 a. Paso 1. Dist. fundamental Bernoulli

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y\in\{0,1\}
```

#### 🩵 a. Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\theta\mid\underline{y})}={\color{blue}\theta^{y_1}(1-\theta)^{1-y_1}}\cdot{\color{blue}\theta^{y_2}(1-\theta)^{1-y_2}}\cdots{\color{blue}\theta^{y_n}(1-\theta)^{1-y_n}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\theta^{y_1+y_2+\dots+y_n}\,(1-\theta)^{(1-y_1)+(1-y_2)+\dots+(1-y_n)}
```

④ Tachamos: **nada**, todos los términos dependen del parámetro

⑤ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}}
```

#### 🔵 b. Paso 1. Dist. fundamental Poisson

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\lambda)=\frac{e^{-\lambda}\lambda^{y}}{y!}},\qquad y=0,1,2,\dots
```

#### 🩵 b. Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\lambda`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \lambda)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\lambda\mid\underline{y})}={\color{blue}\frac{e^{-\lambda}\lambda^{y_1}}{y_1!}}\cdot{\color{blue}\frac{e^{-\lambda}\lambda^{y_2}}{y_2!}}\cdots{\color{blue}\frac{e^{-\lambda}\lambda^{y_n}}{y_n!}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\frac{e^{-n\lambda}\,\lambda^{\sum y_i}}{\prod y_i!}
```

④ Tachamos lo que **no depende de** $`\lambda`$ (el producto de factoriales), y el = pasa a ∝

```math
{\color{teal}L(\lambda\mid\underline{y})}=\frac{{\color{teal}e^{-n\lambda}\,\lambda^{\sum y_i}}}{\cancel{\prod y_i!}}
```

⑤ Queda

```math
\boxed{{\color{teal}L(\lambda\mid\underline{y})\propto e^{-n\lambda}\lambda^{\sum y_i}}}
```

#### 🔵 c. Paso 1. Dist. fundamental exponencial

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\lambda)=\lambda e^{-\lambda y}},\qquad y>0
```

#### 🩵 c. Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\lambda`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \lambda)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\lambda\mid\underline{y})}={\color{blue}\lambda e^{-\lambda y_1}}\cdot{\color{blue}\lambda e^{-\lambda y_2}}\cdots{\color{blue}\lambda e^{-\lambda y_n}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\lambda^{n}\,e^{-\lambda y_1-\lambda y_2-\dots-\lambda y_n}
```

④ Tachamos: **nada**, todos los términos dependen del parámetro

⑤ Queda

```math
\boxed{{\color{teal}L(\lambda\mid\underline{y})=\lambda^n e^{-\lambda\sum y_i}}}
```

#### 🔵 d. Paso 1. Dist. fundamental normal

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\mu,\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y-\mu)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R
```

#### 🩵 d. Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\mu,\sigma^2`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\mu,\sigma^2\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \mu,\sigma^2)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\mu,\sigma^2\mid\underline{y})}={\color{blue}(2\pi\sigma^2)^{-1/2}e^{-(y_1-\mu)^2/(2\sigma^2)}}\cdot{\color{blue}(2\pi\sigma^2)^{-1/2}e^{-(y_2-\mu)^2/(2\sigma^2)}}\cdots{\color{blue}(2\pi\sigma^2)^{-1/2}e^{-(y_n-\mu)^2/(2\sigma^2)}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\mu,\sigma^2\mid\underline{y})}=(2\pi\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\mu)^2}{2\sigma^2}\right\}
```

④ Tachamos lo que **no depende de** $`\mu,\sigma^2`$ (la constante $`(2\pi)^{-n/2}`$), y el = pasa a ∝

```math
{\color{teal}L}=\cancel{(2\pi)^{-n/2}}\,{\color{teal}(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\mu)^2}{2\sigma^2}\right\}}
```

⑤ Queda

```math
\boxed{{\color{teal}L(\mu,\sigma^2\mid\underline{y})\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\mu)^2}{2\sigma^2}\right\}}}
```

#### 🩵 d. Paso 3. En términos de la media y la varianza muestral

**Qué queremos:** que aparezcan $`\bar y`$ y $`s^2`$ en lugar de cada $`y_i`$.

① Partimos de la suma de cuadrados

```math
\sum(y_i-\mu)^2
```

② Sumamos y restamos $`\bar y`$ dentro del cuadrado

```math
\sum\big[(y_i-\bar y)+(\bar y-\mu)\big]^2
```

③ Desarrollamos el cuadrado

```math
\sum(y_i-\bar y)^2+2(\bar y-\mu)\sum(y_i-\bar y)+n(\bar y-\mu)^2
```

④ Tachamos el término del medio, porque $`\sum(y_i-\bar y)=0`$

```math
\sum(y_i-\bar y)^2+\cancel{2(\bar y-\mu)\sum(y_i-\bar y)}+n(\bar y-\mu)^2
```

⑤ Reemplazamos con $`s^2=\frac{1}{n-1}\sum(y_i-\bar y)^2`$

```math
\sum(y_i-\mu)^2=(n-1)s^2+n(\bar y-\mu)^2
```

⑥ Queda

```math
\boxed{{\color{teal}L(\mu,\sigma^2\mid\underline{y})\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{(n-1)s^2+n(\bar y-\mu)^2}{2\sigma^2}\right\}}}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Bernoulli

Verosimilitud de n observaciones.

- **A)** $`\theta^{y}(1-\theta)^{1-y}`$
- **B)** $`\theta^{\sum y_i}(1-\theta)^{1-\sum y_i}`$
- **C)** $`\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la fundamental de una sola observación.
- **B)** ❌ Los n unos del exponente también se suman.
- **C)** ✅ correcta

</details>

#### 🩵 Paso 2. Poisson

Verosimilitud (sin constantes).

- **A)** $`e^{-n\lambda}\lambda^{\prod y_i}`$
- **B)** $`e^{-n\lambda}\lambda^{\sum y_i}`$
- **C)** $`e^{-\lambda}\lambda^{\sum y_i}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Al multiplicar potencias, los exponentes se suman.
- **B)** ✅ correcta
- **C)** ❌ La exponencial se multiplica n veces.

</details>

#### 🩵 Paso 3. Exponencial

Verosimilitud.

- **A)** $`\lambda^{n}e^{-n\lambda\sum y_i}`$
- **B)** $`\lambda^{n}e^{-\lambda\sum y_i}`$
- **C)** $`\lambda e^{-\lambda\sum y_i}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ La suma ya recoge las n observaciones.
- **B)** ✅ correcta
- **C)** ❌ El λ aparece n veces.

</details>

#### 🩵 Paso 4. Normal

En términos de la media y la varianza muestral.

- **A)** $`(\sigma^2)^{-n/2}\exp\left\{-\dfrac{(n-1)s^2+(\bar y-\mu)^2}{2\sigma^2}\right\}`$
- **B)** $`(\sigma^2)^{-n/2}\exp\left\{-\dfrac{(n-1)s^2+n(\bar y-\mu)^2}{2\sigma^2}\right\}`$
- **C)** $`(\sigma^2)^{-n}\exp\left\{-\dfrac{ns^2+n(\bar y-\mu)^2}{2\sigma^2}\right\}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El término de la media aparece n veces.
- **B)** ✅ correcta
- **C)** ❌ Cada observación aporta σ² elevado a −½, y s² se define con n−1.

</details>

</details>

---

[⬅️ Anterior](14-pregunta-1-hemofilia.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](16-pregunta-3-mezcla-de-dos-normales.md)

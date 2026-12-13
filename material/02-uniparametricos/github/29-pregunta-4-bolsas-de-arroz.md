[⬅️ Anterior](28-pregunta-3-placenta-previa.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](30-pregunta-5-errores-de-solubilidad.md)

# Pregunta 4: bolsas de arroz

> **Enunciado**
>
> Los pesos de bolsas de arroz son normales con desviación 10 g. Muestra: 1017 1019 998 1013 1014 982 1030 1001 1003 991. Priori: media normal con media 1000 y desviación 10.
>
> **a.** Posterior de la media.
>
> **b.** Probabilidad posterior de que el peso promedio sea menor de 1008 g.
>
> **c.** Probabilidad de que el promedio de una nueva muestra de 5 bolsas sea mayor de 1005 g.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal N(\theta,\,\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\theta)=\frac{1}{\sqrt{2\pi\,\sigma^2}}\exp\left\{-\frac{(y-\theta)^2}{2\,\sigma^2}\right\},\qquad y\in\mathbb R
```

**A priori:** $`\theta\sim \mathcal N(\mu_0,\,\tau_0^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(\theta)=\frac{1}{\sqrt{2\pi\,\tau_0^2}}\exp\left\{-\frac{(\theta-\mu_0)^2}{2\,\tau_0^2}\right\},\qquad \theta\in\mathbb R
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal N(\mu_n,\,\tau_n^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(\theta\mid\underline{y})=\frac{1}{\sqrt{2\pi\,\tau_n^2}}\exp\left\{-\frac{(\theta-\mu_n)^2}{2\,\tau_n^2}\right\},\qquad \theta\in\mathbb R
```

**Predictiva (una):** $`\tilde y\mid\underline{y}\sim \mathcal N(\mu_n,\,\tau_n^2+\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(\tilde y\mid\underline{y})=\frac{1}{\sqrt{2\pi\,\tau_n^2+\sigma^2}}\exp\left\{-\frac{(\tilde y-\mu_n)^2}{2\,\tau_n^2+\sigma^2}\right\},\qquad \tilde y\in\mathbb R
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4. Dist. posterior → 🟢 Paso 5. Probabilidad posterior → 🟣 Paso 6. Predictiva posterior → 🟣 Paso 7. Probabilidad predictiva

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Modelo normal con varianza conocida.
- Las precisiones (1/varianza) se suman.
- En c se predice un promedio: la varianza de los datos se divide entre 5.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de la normal con $`\sigma^2=100`$ conocida

```math
{\color{blue}f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{1}{\sqrt{2\pi\cdot 100}}\exp\left\{-\frac{(\theta-(1000))^2}{2\cdot 100}\right\}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal N(\mu_n,\tau_n^2),\quad \tau_n^2=\left(\frac1{\tau_0^2}+\frac{n}{\sigma^2}\right)^{-1},\;\;\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** que el peso promedio sea menor de 1008 g.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta<1008\mid\underline{y})}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** el **promedio** de una nueva muestra de 5 bolsas.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{-\infty}^{\infty}{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\bar{\tilde y}>1005\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: peso de una bolsa (g). **Parámetro:** $`\theta`$, peso medio

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de la normal con $`\sigma^2=100`$ conocida

```math
{\color{blue}f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}\propto\exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}
```

③ Tachamos $`\sum y_i^2`$ (no depende de $`\theta`$) e identificamos $`n=10`$, $`\bar y=1006.8`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{1}{\sqrt{2\pi\cdot 100}}\exp\left\{-\frac{(\theta-(1000))^2}{2\cdot 100}\right\}}
```

② Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\theta)\propto \exp\left\{-\frac{(\theta-(1000))^2}{2\cdot 100}\right\}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal N(\mu_n,\tau_n^2),\quad \tau_n^2=\left(\frac1{\tau_0^2}+\frac{n}{\sigma^2}\right)^{-1},\;\;\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)}
```

② Identificamos las partes: $`{\color{orange}\mu_0=1000,\ \tau_0^2=100}`$, $`{\color{teal}n=10,\ \bar y=1006.8}`$, $`{\color{blue}\sigma^2=100}`$

③ Reemplazamos

```math
\tau_n^2=\left(\frac{1}{{\color{orange}100}}+\frac{{\color{teal}10}}{{\color{blue}100}}\right)^{-1}=9.09090909,\qquad\mu_n=1006.1818182
```

④ Queda, con su función completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{1}{\sqrt{2\pi\cdot9.09090909}}\exp\left\{-\frac{(\theta-(1006.1818182))^2}{2\cdot9.09090909}\right\}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** que el peso promedio sea menor de 1008 g.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta<1008\mid\underline{y})}
```

② En R

```r
pnorm(1008, 1006.1818181818184, sqrt(9.090909090909092))
#> 0.7268
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta<1008\mid\underline{y})}=0.7267532}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** el **promedio** de una nueva muestra de 5 bolsas.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{-\infty}^{\infty}{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

② Fundamental de lo nuevo

```math
{\color{blue}\bar{\tilde y}\mid\theta\sim\mathcal N(\theta,\sigma^2/5)}
```

③ La integral de normal por normal es otra normal

```math
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal N(\mu_n,\;\tau_n^2+\sigma^2/m)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\frac{1}{\sqrt{2\pi\cdot29.0909091}}\exp\left\{-\frac{(\tilde y-(1006.1818182))^2}{2\cdot29.0909091}\right\}}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\bar{\tilde y}>1005\mid\underline{y})}
```

② En R, `pnorm` recibe la **desviación**

```r
1 - pnorm(1005, 1006.1818181818184, sqrt(29.090909090909093))
#> 0.5867
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\bar{\tilde y}>1005\mid\underline{y})}=0.5867197}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

¿Qué distribución tiene una observación?

- **A)** $`\mathcal N(\theta,\sigma^2)`$
- **B)** $`\mathcal N(\theta,\tau_0^2)`$
- **C)** $`\mathcal N(\mu_0,\tau_0^2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ La varianza de los datos es σ².
- **C)** ❌ Esa es la priori de θ.

</details>

#### 🩵 Paso 2. Verosimilitud

Junta toda la muestra.

- **A)** $`\exp\left\{-\dfrac{1}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}`$
- **B)** $`\exp\left\{-\dfrac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}`$
- **C)** $`\exp\left\{-\dfrac{n}{2\sigma^2}(\theta^2-\theta\bar y)\right\}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta la n.
- **B)** ✅ correcta
- **C)** ❌ El doble producto lleva un 2.

</details>

#### 🟠 Paso 3. Dist. a priori

¿Cuál es la priori?

- **A)** $`\mathcal N(1000,\,10)`$
- **B)** $`\mathcal N(1000,\,100)`$
- **C)** $`\mathcal N(1006.8,\,100)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El segundo parámetro es la varianza, no la desviación.
- **B)** ✅ correcta
- **C)** ❌ Esos son los datos.

</details>

#### 🟢 Paso 4. Dist. posterior

Combina priori y datos.

- **A)** $`\mathcal N(1006.18182,\,110)`$
- **B)** $`\mathcal N(1006.18182,\,9.090909)`$
- **C)** $`\mathcal N(1006.8,\,10)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Las precisiones se suman, no las varianzas.
- **B)** ✅ correcta
- **C)** ❌ Eso ignora la priori.

</details>

#### 🟢 Paso 5. Probabilidad posterior

Pr(θ < 1008).

- **A)** 0.7268
- **B)** 0.7881
- **C)** 0.2732

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Esa usa la priori.
- **C)** ❌ Ese es el complemento.

</details>

#### 🟣 Paso 6. Predictiva posterior

¿Cuál es la varianza de la predictiva?

- **A)** $`58.181818`$
- **B)** $`29.090909`$
- **C)** $`109.090909`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Revisa qué varianzas se suman.
- **B)** ✅ correcta
- **C)** ❌ Esa es la de una sola observación; el promedio divide σ² entre m.

</details>

#### 🟣 Paso 7. Probabilidad predictiva

Calcula la probabilidad pedida.

- **A)** 0.4133
- **B)** 0.5436
- **C)** 0.5867

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ese es el complemento.
- **B)** ❌ Revisa la varianza.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](28-pregunta-3-placenta-previa.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](30-pregunta-5-errores-de-solubilidad.md)

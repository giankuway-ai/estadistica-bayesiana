[⬅️ Anterior](29-pregunta-4-bolsas-de-arroz.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](31-pregunta-6-materia-organica-en-el-aire.md)

# Pregunta 5: errores de solubilidad

> **Enunciado**
>
> El error al determinar la solubilidad es normal con desviación 0.025 mol/L. Errores de 12 determinaciones: 0.024, −0.032, −0.038, −0.022, −0.047, 0.025, 0.038, −0.031, 0.026, 0.015, −0.018, −0.014. A priori la distribución del parámetro es simétrica respecto de cero, unimodal y su primer cuartil es −0.02023. Las especificaciones exigen el error en 0 ± 0.01.
>
> **a.** Parámetros de la posterior.
>
> **b.** Probabilidad posterior de que el error medio esté fuera de las especificaciones.
>
> **c.** Probabilidad de que el error de una nueva muestra esté dentro de las especificaciones.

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

- Simétrica y unimodal sugiere una normal centrada en 0.
- El primer cuartil te da la desviación a priori.
- Fuera de especificaciones son dos colas.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de la normal con $`\sigma^2=6.2500\times10^{-4}`$ conocida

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

① Partimos de la información: simétrica respecto de 0 y unimodal → normal con μ₀ = 0. El primer cuartil fija τ₀

```math
\Phi\left(\frac{-0.02023}{\tau_0}\right)=0.25\;\Rightarrow\;\tau_0=\frac{0.02023}{0.6745}=0.03
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal N(\mu_n,\tau_n^2),\quad \tau_n^2=\left(\frac1{\tau_0^2}+\frac{n}{\sigma^2}\right)^{-1},\;\;\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** que el error medio esté **fuera** de 0 ± 0.01.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta<-0.01\mid\underline{y})+\Pr(\theta>0.01\mid\underline{y})}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** el error de **una** nueva determinación.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{-\infty}^{\infty}{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(-0.01<\tilde y<0.01\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: error de una determinación (mol/L). **Parámetro:** $`\theta`$, error medio

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de la normal con $`\sigma^2=6.2500\times10^{-4}`$ conocida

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

③ Tachamos $`\sum y_i^2`$ (no depende de $`\theta`$) e identificamos $`n=12`$, $`\bar y=-0.006167`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la información: simétrica respecto de 0 y unimodal → normal con μ₀ = 0. El primer cuartil fija τ₀

```math
\Phi\left(\frac{-0.02023}{\tau_0}\right)=0.25\;\Rightarrow\;\tau_0=\frac{0.02023}{0.6745}=0.03
```

② Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{1}{\sqrt{2\pi\cdot 9.0000\times10^{-4}}}\exp\left\{-\frac{(\theta-(0))^2}{2\cdot 9.0000\times10^{-4}}\right\}}
```

③ Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\theta)\propto \exp\left\{-\frac{(\theta-(0))^2}{2\cdot 9.0000\times10^{-4}}\right\}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal N(\mu_n,\tau_n^2),\quad \tau_n^2=\left(\frac1{\tau_0^2}+\frac{n}{\sigma^2}\right)^{-1},\;\;\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)}
```

② Identificamos las partes: $`{\color{orange}\mu_0=0,\ \tau_0^2=9.0000\times10^{-4}}`$, $`{\color{teal}n=12,\ \bar y=-0.006167}`$, $`{\color{blue}\sigma^2=6.2500\times10^{-4}}`$

③ Reemplazamos

```math
\tau_n^2=\left(\frac{1}{{\color{orange}9.0000\times10^{-4}}}+\frac{{\color{teal}12}}{{\color{blue}6.2500\times10^{-4}}}\right)^{-1}=4.9234\times10^{-5},\qquad\mu_n=-0.0058293
```

④ Queda, con su función completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{1}{\sqrt{2\pi\cdot4.9234\times10^{-5}}}\exp\left\{-\frac{(\theta-(-0.0058293))^2}{2\cdot4.9234\times10^{-5}}\right\}}
```

> [!warning] La hoja dice **-0.05829174**, pero el cálculo da **-0.005829322**. Parece un error de tipeo: sobra una cifra (es −0.005829174); con ese valor salen las respuestas b y c.

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** que el error medio esté **fuera** de 0 ± 0.01.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta<-0.01\mid\underline{y})+\Pr(\theta>0.01\mid\underline{y})}
```

② Sumamos las dos colas en R

```r
pnorm(-0.01, -0.005829321663019694, sqrt(4.9234135667396076e-05)) + 1 - pnorm(0.01, -0.005829321663019694, sqrt(4.9234135667396076e-05))
#> 0.2882
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta<-0.01\mid\underline{y})+\Pr(\theta>0.01\mid\underline{y})}=0.2881616}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** el error de **una** nueva determinación.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{-\infty}^{\infty}{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

② Fundamental de lo nuevo

```math
{\color{blue}\tilde y\mid\theta\sim\mathcal N(\theta,\sigma^2)}
```

③ La integral de normal por normal es otra normal

```math
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal N(\mu_n,\;\tau_n^2+\sigma^2)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\frac{1}{\sqrt{2\pi\cdot6.7423\times10^{-4}}}\exp\left\{-\frac{(\tilde y-(-0.0058293))^2}{2\cdot6.7423\times10^{-4}}\right\}}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(-0.01<\tilde y<0.01\mid\underline{y})}
```

② En R, `pnorm` recibe la **desviación**

```r
pnorm(0.01, -0.005829321663019694, sqrt(0.0006742341356673962)) - pnorm(-0.01, -0.005829321663019694, sqrt(0.0006742341356673962))
#> 0.2927
```

③ Queda

```math
\boxed{{\color{purple}\Pr(-0.01<\tilde y<0.01\mid\underline{y})}=0.2927461}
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

- **A)** $`\exp\left\{-\dfrac{n}{2\sigma^2}(\theta^2-\theta\bar y)\right\}`$
- **B)** $`\exp\left\{-\dfrac{1}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}`$
- **C)** $`\exp\left\{-\dfrac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El doble producto lleva un 2.
- **B)** ❌ Falta la n.
- **C)** ✅ correcta

</details>

#### 🟠 Paso 3. Dist. a priori

¿Cuál es la priori?

- **A)** $`\mathcal N(0,\,9.0000\times10^{-4})`$
- **B)** $`\mathcal N(0,\,0.03)`$
- **C)** $`\mathcal N(-0.0062,\,6.2500\times10^{-4})`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ El segundo parámetro es la varianza, no la desviación.
- **C)** ❌ Esos son los datos.

</details>

#### 🟢 Paso 4. Dist. posterior

Combina priori y datos.

- **A)** $`\mathcal N(-0.00617,\,5.2083\times10^{-5})`$
- **B)** $`\mathcal N(-0.00583,\,4.9234\times10^{-5})`$
- **C)** $`\mathcal N(-0.00583,\,9.5208\times10^{-4})`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Eso ignora la priori.
- **B)** ✅ correcta
- **C)** ❌ Las precisiones se suman, no las varianzas.

</details>

#### 🟢 Paso 5. Probabilidad posterior

Fuera de 0 ± 0.01.

- **A)** 0.1441
- **B)** 0.7118
- **C)** 0.2882

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Son dos colas.
- **B)** ❌ Esa es la de estar dentro.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 6. Predictiva posterior

¿Cuál es la varianza de la predictiva?

- **A)** $`6.7423\times10^{-4}`$
- **B)** $`0.001348`$
- **C)** $`4.9234\times10^{-5}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Revisa qué varianzas se suman.
- **C)** ❌ Esa es la de θ; a la predictiva se le suma σ².

</details>

#### 🟣 Paso 7. Probabilidad predictiva

Calcula la probabilidad pedida.

- **A)** 0.2927
- **B)** 0.7073
- **C)** 0.1517

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Ese es el complemento.
- **C)** ❌ Revisa la varianza.

</details>

</details>

---

[⬅️ Anterior](29-pregunta-4-bolsas-de-arroz.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](31-pregunta-6-materia-organica-en-el-aire.md)

[⬅️ Anterior](30-pregunta-5-errores-de-solubilidad.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](32-pregunta-7-longitud-de-tornillos.md)

# Pregunta 6: materia orgánica en el aire

> **Enunciado**
>
> Montos de materia orgánica soluble en benceno (12 muestras): 2.212 1.839 3.152 2.608 2.456 2.747 2.913 1.265 2.346 2.333 1.909 2.333. Son normales con media 2 y varianza desconocida, con priori $`\chi^2`$-inv$`(\nu_0=2,\sigma_0^2=4)`$.
>
> **a.** Posterior de la varianza.
>
> **b.** Probabilidad posterior de que la desviación estándar sea menor de 1.2.
>
> **c.** Probabilidad de que en una nueva muestra el monto sea mayor de 2.5.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\sigma^2\sim \mathcal N(\theta,\,\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\,\sigma^2}}\exp\left\{-\frac{(y-\theta)^2}{2\,\sigma^2}\right\},\qquad y\in\mathbb R
```

**A priori:** $`\sigma^2\sim \chi^2\text{-inv}(\nu_0,\,\sigma_0^2)`$ · Chi-cuadrado inversa escalada (grados de libertad, escala)

```math
f(\sigma^2)=\frac{(\nu_0/2)^{\nu_0/2}}{\Gamma(\nu_0/2)}\,(\sigma_0^2)^{\nu_0/2}\,\left(\sigma^2\right)^{-(\nu_0/2+1)}\,e^{-\nu_0\,\sigma_0^2/(2\,\sigma^2)},\qquad \sigma^2>0
```

**Posterior:** $`\sigma^2\mid\underline{y}\sim \chi^2\text{-inv}(\nu_n,\,\sigma_n^2)`$ · Chi-cuadrado inversa escalada (grados de libertad, escala)

```math
f(\sigma^2\mid\underline{y})=\frac{(\nu_n/2)^{\nu_n/2}}{\Gamma(\nu_n/2)}\,(\sigma_n^2)^{\nu_n/2}\,\left(\sigma^2\right)^{-(\nu_n/2+1)}\,e^{-\nu_n\,\sigma_n^2/(2\,\sigma^2)},\qquad \sigma^2>0
```

**Predictiva (una):** $`\tilde y\mid\underline{y}\sim \mathcal T_{\nu_n}(\theta,\,\sigma_n^2)`$ · t de Student (el último parámetro es la escala al cuadrado)

```math
f(\tilde y\mid\underline{y})=\frac{\Gamma\left(\frac{\nu_n+1}{2}\right)}{\Gamma\left(\frac{\nu_n}{2}\right)\sqrt{\nu_n\pi}\;\sigma_n}\left(1+\frac{1}{\nu_n}\left(\frac{\tilde y-\theta}{\sigma_n}\right)^2\right)^{-(\nu_n+1)/2},\qquad \tilde y\in\mathbb R
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4. Dist. posterior → 🟢 Paso 5. Probabilidad posterior → 🟣 Paso 6. Predictiva posterior → 🟣 Paso 7. Probabilidad predictiva

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- La media es conocida: se desconoce la varianza.
- La conjugada es la chi-cuadrado inversa escalada.
- Calcula la suma de cuadrados respecto de la media **conocida**, no de la muestral.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de la normal con media conocida $`\theta=2`$

```math
{\color{blue}f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y-2)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\sigma^2`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\sigma^2\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \sigma^2)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\sigma^2`$ antes de ver los datos.

① Partimos de la función completa

```math
{\color{orange}f(\sigma^2)=\frac{(2/2)^{2/2}}{\Gamma(2/2)}(4)^{2/2}(\sigma^2)^{-(2/2+1)}e^{-\frac{2\cdot4}{2\sigma^2}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\sigma^2\mid\underline{y})}`$: lo que se sabe de $`\sigma^2`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}\left(\nu_n=\nu_0+n,\;\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_n}\right)}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** que la desviación estándar sea menor de 1.2.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\sigma<1.2\mid\underline{y})=\Pr(\sigma^2<1.44\mid\underline{y})}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** el monto de **una** nueva muestra de aire.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\sigma^2)}\,{\color{green}f(\sigma^2\mid\underline{y})}\,d\sigma^2
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>2.5\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: monto de materia orgánica. **Parámetro:** $`\sigma^2>0`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de la normal con media conocida $`\theta=2`$

```math
{\color{blue}f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y-2)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\sigma^2`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\sigma^2\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \sigma^2)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\sigma^2\mid\underline{y})}\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}
```

③ Identificamos $`n=12`$ y $`\sum(y_i-2)^2=4.257147`$

④ Queda

```math
\boxed{{\color{teal}L(\sigma^2\mid\underline{y})\propto (\sigma^2)^{-12/2}\exp\left\{-\frac{4.257147}{2\sigma^2}\right\}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\sigma^2`$ antes de ver los datos.

① Partimos de la función completa

```math
{\color{orange}f(\sigma^2)=\frac{(2/2)^{2/2}}{\Gamma(2/2)}(4)^{2/2}(\sigma^2)^{-(2/2+1)}e^{-\frac{2\cdot4}{2\sigma^2}}}
```

② Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\sigma^2)\propto (\sigma^2)^{-(2/2+1)}\exp\left\{-\frac{2\cdot4}{2\sigma^2}\right\}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\sigma^2\mid\underline{y})}`$: lo que se sabe de $`\sigma^2`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}\left(\nu_n=\nu_0+n,\;\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_n}\right)}
```

② Identificamos las partes: $`{\color{orange}\nu_0=2,\ \sigma_0^2=4}`$, $`{\color{teal}n=12,\ \sum(y_i-\theta)^2=4.257147}`$

③ Reemplazamos

```math
\nu_n={\color{orange}2}+{\color{teal}12}=14,\qquad\sigma_n^2=\frac{{\color{orange}2\cdot4}+{\color{teal}4.257147}}{14}=0.8755105
```

④ Queda, con su función completa

```math
{\color{green}f(\sigma^2\mid\underline{y})=\frac{(14/2)^{14/2}}{\Gamma(14/2)}(0.8755105)^{14/2}(\sigma^2)^{-(14/2+1)}e^{-\frac{14\cdot0.8755105}{2\sigma^2}}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** que la desviación estándar sea menor de 1.2.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\sigma<1.2\mid\underline{y})=\Pr(\sigma^2<1.44\mid\underline{y})}
```

② Como $`\nu_n\sigma_n^2/\sigma^2\sim\chi^2_{\nu_n}`$, al invertir se da vuelta la desigualdad

```r
1 - pchisq(14 * 0.8755105 / 1.44, df = 14)
#> 0.8610
```

③ Queda

```math
\boxed{{\color{green}\Pr(\sigma<1.2\mid\underline{y})=\Pr(\sigma^2<1.44\mid\underline{y})}=0.8609911}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** el monto de **una** nueva muestra de aire.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\sigma^2)}\,{\color{green}f(\sigma^2\mid\underline{y})}\,d\sigma^2
```

② La integral de normal por chi-cuadrado inversa es una t de Student

```math
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal T_{14}(2,\;0.8755105)}
```

③ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})\propto\left[1+\frac{1}{14}\frac{(\tilde y-2)^2}{0.8755105}\right]^{-(14+1)/2}}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>2.5\mid\underline{y})}
```

② Se estandariza y se usa `pt`

```r
1 - pt((2.5 - 2) / sqrt(0.8755105), df = 14)
#> 0.3007
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y>2.5\mid\underline{y})}=0.3007357}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

¿Cuál es la fundamental y qué se desconoce?

- **A)** $`\mathcal N(\theta,\sigma^2)`$, se desconoce $`\theta`$
- **B)** $`\mathcal N(2,\,\sigma^2)`$, se desconoce $`\sigma^2`$
- **C)** $`\mathcal E(1/2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ La media está dada.
- **B)** ✅ correcta
- **C)** ❌ Las medidas son normales.

</details>

#### 🩵 Paso 2. Verosimilitud

Junta toda la muestra.

- **A)** $`(\sigma^2)^{-12/2}e^{-4.25715/(2\sigma^2)}`$
- **B)** $`(\sigma^2)^{-12}e^{-4.25715/(2\sigma^2)}`$
- **C)** $`(\sigma^2)^{-12/2}e^{-4.25715/\sigma^2}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Cada dato aporta σ² a la −½.
- **C)** ❌ Falta el 2 del exponente.

</details>

#### 🟠 Paso 3. Dist. a priori

¿Cuál es la priori?

- **A)** $`\chi^2\text{-inv}(2,\,4)`$
- **B)** $`\mathcal G(2,\,4)`$
- **C)** $`\chi^2\text{-inv}(4,\,2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Para una varianza con media conocida la conjugada es la chi-cuadrado inversa.
- **C)** ❌ Primero van los grados de libertad.

</details>

#### 🟢 Paso 4. Dist. posterior

Actualiza.

- **A)** $`\chi^2\text{-inv}(12,\,0.87551)`$
- **B)** $`\chi^2\text{-inv}(14,\,0.354762)`$
- **C)** $`\chi^2\text{-inv}(14,\,0.87551)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Los grados de libertad son ν₀ + n.
- **B)** ❌ Falta promediar con la priori.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 5. Probabilidad posterior

Calcula la probabilidad pedida.

- **A)** 0.1390
- **B)** 0.8610
- **C)** 0.7464

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Al invertir σ² la desigualdad cambia de sentido.
- **B)** ✅ correcta
- **C)** ❌ La condición es sobre σ: hay que elevarla al cuadrado.

</details>

#### 🟣 Paso 6. Predictiva posterior

¿Qué distribución tiene una observación nueva?

- **A)** $`\chi^2\text{-inv}(14,\,0.87551)`$
- **B)** $`\mathcal T_{14}(2,\,0.87551)`$
- **C)** $`\mathcal N(2,\,0.87551)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la posterior de σ².
- **B)** ✅ correcta
- **C)** ❌ Al integrar la varianza las colas son más pesadas.

</details>

#### 🟣 Paso 7. Probabilidad predictiva

Calcula la probabilidad.

- **A)** 0.2885
- **B)** 0.3007
- **C)** 0.6993

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Se divide entre σₙ, la raíz.
- **B)** ✅ correcta
- **C)** ❌ Ese es el complemento.

</details>

</details>

---

[⬅️ Anterior](30-pregunta-5-errores-de-solubilidad.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](32-pregunta-7-longitud-de-tornillos.md)

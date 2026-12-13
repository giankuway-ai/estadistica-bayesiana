[⬅️ Anterior](34-pregunta-9-malezas-en-trigo.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](36-pregunta-11-duracion-de-baterias.md)

# Pregunta 10: partículas PM2.5

> **Enunciado**
>
> El número de partículas por unidad de volumen es Poisson$`(\theta)`$. En 10 puntos: 2 1 0 3 2 1 2 1 0 3. Priori conjugada con $`\alpha=10`$ y varianza 0.625.
>
> **a.** Posterior de $`\theta`$.
>
> **b.** Probabilidad de menos de 3 partículas en un nuevo punto.
>
> **c.** Probabilidad de que el total en 10 puntos nuevos sea mayor que 15.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal P(\theta)`$ · Poisson

```math
f(y\mid\theta)=\frac{\theta^{y}\,e^{-\theta}}{y!},\qquad y=0,1,2,\dots
```

**A priori:** $`\theta\sim \mathcal G(\alpha,\,\beta)`$ · Gamma

```math
f(\theta)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\,\theta},\qquad \theta>0
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n\,\theta},\qquad \theta>0
```

**Predictiva:** $`\tilde y\mid\underline{y}\sim \mathcal{BN}(\alpha_n,\,\beta_n)`$ · Binomial negativa

```math
f(\tilde y\mid\underline{y})=\binom{\tilde y+\alpha_n-1}{\alpha_n-1}\left(\frac{\beta_n}{\beta_n+1}\right)^{\alpha_n}\left(\frac{1}{\beta_n+1}\right)^{\tilde y},\qquad \tilde y=0,1,2,\dots
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4. Dist. posterior → 🟣 Paso 5. Predictiva posterior → 🟣 Paso 6. Probabilidad predictiva → 🟣 Paso 7. Predictiva posterior → 🟣 Paso 8. Probabilidad predictiva

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Halla β con la varianza de la Gamma.
- Son conteos: fundamental Poisson.
- La priori Gamma es conjugada.
- Para lo nuevo sale una binomial negativa; con una suma de m, la tasa es βₙ/m.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{\theta^{y}e^{-\theta}}{y!}},\qquad y=0,1,2,\dots
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la varianza de la Gamma para hallar β

```math
Var(\theta)=\frac{\alpha}{\beta^2}\;\Rightarrow\;0.625=\frac{10}{\beta^2}\;\Rightarrow\;\beta=4
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}
```

#### 🟣 Paso 5. Predictiva posterior

**Qué queremos:** las partículas en **un** nuevo punto.

① Partimos de la fórmula

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

#### 🟣 Paso 6. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y<3\mid\underline{y})=\Pr(\tilde y\le2\mid\underline{y})}
```

#### 🟣 Paso 7. Predictiva posterior

**Qué queremos:** el **total** en 10 puntos nuevos.

① Partimos de la fórmula

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

#### 🟣 Paso 8. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\textstyle\sum\tilde y_i>15\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: partículas en un punto. **Parámetro:** $`\theta>0`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{\theta^{y}e^{-\theta}}{y!}},\qquad y=0,1,2,\dots
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\frac{\theta^{\sum y_i}e^{-n\theta}}{\prod y_i!}
```

③ Tachamos $`\prod y_i!`$ (no depende de $`\theta`$) e identificamos $`n=10`$, $`\sum y_i=15`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{15}e^{-10\theta}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la varianza de la Gamma para hallar β

```math
Var(\theta)=\frac{\alpha}{\beta^2}\;\Rightarrow\;0.625=\frac{10}{\beta^2}\;\Rightarrow\;\beta=4
```

② Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{4^{10}}{\Gamma(10)}\theta^{10-1}e^{-4\theta}}
```

③ Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{9}e^{-4\theta}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}
```

② Identificamos las partes: $`{\color{orange}\alpha=10,\ \beta=4}`$, $`{\color{teal}n=10,\ \sum y_i=15}`$

③ Reemplazamos

```math
\alpha_n={\color{orange}10}+{\color{teal}15}=25,\qquad\beta_n={\color{orange}4}+{\color{teal}10}=14
```

④ Queda, con su función completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{14^{25}}{\Gamma(25)}\theta^{24}e^{-14\theta}}
```

#### 🟣 Paso 5. Predictiva posterior

**Qué queremos:** las partículas en **un** nuevo punto.

① Partimos de la fórmula

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

② Fundamental de lo nuevo

```math
{\color{blue}\tilde y\mid\theta\sim\mathcal P(\theta)}
```

③ Con posterior Gamma, la integral es una binomial negativa

```math
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal{BN}(25,\,14)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\binom{\tilde y+25-1}{25-1}\left(\frac{14}{14+1}\right)^{25}\left(\frac{1}{14+1}\right)^{\tilde y}}
```

#### 🟣 Paso 6. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y<3\mid\underline{y})=\Pr(\tilde y\le2\mid\underline{y})}
```

② En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)

```r
pnbinom(2, size = 25, prob = 14 / (14 + 1))
#> 0.7326
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y<3\mid\underline{y})=\Pr(\tilde y\le2\mid\underline{y})}=0.7326198}
```

#### 🟣 Paso 7. Predictiva posterior

**Qué queremos:** el **total** en 10 puntos nuevos.

① Partimos de la fórmula

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

② Fundamental de lo nuevo

```math
{\color{blue}\tilde y=\sum_{i=1}^{10}\tilde y_i\mid\theta\sim\mathcal P(10\theta)}
```

③ Con posterior Gamma, la integral es una binomial negativa

```math
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal{BN}(25,\,14/10)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\binom{\tilde y+25-1}{25-1}\left(\frac{14/10}{14/10+1}\right)^{25}\left(\frac{1}{14/10+1}\right)^{\tilde y}}
```

#### 🟣 Paso 8. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\textstyle\sum\tilde y_i>15\mid\underline{y})}
```

② En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)

```r
1 - pnbinom(15, size = 25, prob = (14/10) / (14/10 + 1))
#> 0.6427
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\textstyle\sum\tilde y_i>15\mid\underline{y})}=0.6426958}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

¿Cómo se genera un conteo?

- **A)** $`\dfrac{\theta^{y}e^{-\theta}}{y!}`$
- **B)** $`\theta^{y}(1-\theta)^{1-y}`$
- **C)** $`\theta e^{-\theta y}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Esa es la Bernoulli, para 0 o 1.
- **C)** ❌ Esa es la exponencial, para tiempos continuos.

</details>

#### 🩵 Paso 2. Verosimilitud

Junta toda la muestra.

- **A)** $`\theta^{15}e^{-\theta}`$
- **B)** $`\theta^{10}e^{-15\theta}`$
- **C)** $`\theta^{15}e^{-10\theta}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ La exponencial se multiplica n veces.
- **B)** ❌ Están intercambiados n y Σy.
- **C)** ✅ correcta

</details>

#### 🟠 Paso 3. Dist. a priori

¿Cuál es la priori con sus parámetros?

- **A)** $`\mathcal{BE}(10,\,4)`$
- **B)** $`\mathcal G(10,\,4)`$
- **C)** $`\mathcal G(4,\,10)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ La tasa es positiva y puede ser mayor que 1.
- **B)** ✅ correcta
- **C)** ❌ El primer parámetro es la forma α.

</details>

#### 🟢 Paso 4. Dist. posterior

Actualiza la priori con los datos.

- **A)** $`\mathcal G(20,\,19)`$
- **B)** $`\mathcal G(15,\,10)`$
- **C)** $`\mathcal G(25,\,14)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ En la Poisson, Σy va con la forma y n con la tasa.
- **B)** ❌ Falta sumar la priori.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 5. Predictiva posterior

¿Qué distribución tiene lo nuevo?

- **A)** $`\mathcal G(25,\,14)`$
- **B)** $`\mathcal P(25/14)`$
- **C)** $`\mathcal{BN}(25,\,14)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Lo nuevo es un conteo: la distribución es discreta.
- **B)** ❌ Eso ignora la incertidumbre de θ.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 6. Probabilidad predictiva

Calcula la probabilidad pedida.

- **A)** 0.9352
- **B)** 0.2674
- **C)** 0.7326

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Revisa la tasa de la binomial negativa.
- **B)** ❌ Ese es el complemento.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 7. Predictiva posterior

¿Qué distribución tiene lo nuevo?

- **A)** $`\mathcal{BN}(25,\,14/10)`$
- **B)** $`\mathcal G(25,\,14/10)`$
- **C)** $`\mathcal{BN}(25,\,140)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Lo nuevo es un conteo: la distribución es discreta.
- **C)** ❌ Con suma de m, la tasa es βₙ/m.

</details>

#### 🟣 Paso 8. Probabilidad predictiva

Calcula la probabilidad pedida.

- **A)** 0.3573
- **B)** 0.6427
- **C)** 0.0000

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ese es el complemento.
- **B)** ✅ correcta
- **C)** ❌ Revisa la tasa de la binomial negativa.

</details>

</details>

---

[⬅️ Anterior](34-pregunta-9-malezas-en-trigo.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](36-pregunta-11-duracion-de-baterias.md)

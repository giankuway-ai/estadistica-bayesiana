[⬅️ Anterior](33-pregunta-8-globulos-rojos.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](35-pregunta-10-particulas-pm2-5.md)

# Pregunta 9: malezas en trigo

> **Enunciado**
>
> Las malezas por m² siguen Poisson$`(\lambda)`$. En 8 cuadrantes hay 167 en total. Priori conjugada con $`\alpha=12`$ y media 3.
>
> **a.** Probabilidad posterior de que el promedio de malezas sea mayor a 14.
>
> **b.** Probabilidad de encontrar menos de 16 en un nuevo cuadrante.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\lambda\sim \mathcal P(\lambda)`$ · Poisson

```math
f(y\mid\lambda)=\frac{\lambda^{y}\,e^{-\lambda}}{y!},\qquad y=0,1,2,\dots
```

**A priori:** $`\lambda\sim \mathcal G(\alpha,\,\beta)`$ · Gamma

```math
f(\lambda)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\lambda^{\alpha-1}e^{-\beta\,\lambda},\qquad \lambda>0
```

**Posterior:** $`\lambda\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\lambda\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\lambda^{\alpha_n-1}e^{-\beta_n\,\lambda},\qquad \lambda>0
```

**Predictiva:** $`\tilde y\mid\underline{y}\sim \mathcal{BN}(\alpha_n,\,\beta_n)`$ · Binomial negativa

```math
f(\tilde y\mid\underline{y})=\binom{\tilde y+\alpha_n-1}{\alpha_n-1}\left(\frac{\beta_n}{\beta_n+1}\right)^{\alpha_n}\left(\frac{1}{\beta_n+1}\right)^{\tilde y},\qquad \tilde y=0,1,2,\dots
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4. Dist. posterior → 🟢 Paso 5. Probabilidad posterior → 🟣 Paso 6. Predictiva posterior → 🟣 Paso 7. Probabilidad predictiva

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Halla β con la media de la Gamma.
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
{\color{blue}f(y\mid\lambda)=\frac{\lambda^{y}e^{-\lambda}}{y!}},\qquad y=0,1,2,\dots
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\lambda`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \lambda)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\lambda`$ antes de ver los datos.

① Partimos de la media de la Gamma para hallar β

```math
E[\lambda]=\frac\alpha\beta\;\Rightarrow\;3=\frac{12}{\beta}\;\Rightarrow\;\beta=4
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\lambda\mid\underline{y})}`$: lo que se sabe de $`\lambda`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\lambda\mid\underline{y}\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** la probabilidad pedida sobre $`\lambda`$.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\lambda>14\mid\underline{y})}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** las malezas en **un** nuevo cuadrante.

① Partimos de la fórmula

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\lambda)}\,{\color{green}f(\lambda\mid\underline{y})}\,d\lambda
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y<16\mid\underline{y})=\Pr(\tilde y\le15\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: malezas en un m². **Parámetro:** $`\lambda>0`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\lambda)=\frac{\lambda^{y}e^{-\lambda}}{y!}},\qquad y=0,1,2,\dots
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\lambda`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \lambda)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\frac{\lambda^{\sum y_i}e^{-n\lambda}}{\prod y_i!}
```

③ Tachamos $`\prod y_i!`$ (no depende de $`\lambda`$) e identificamos $`n=8`$, $`\sum y_i=167`$

④ Queda

```math
\boxed{{\color{teal}L(\lambda\mid\underline{y})\propto \lambda^{167}e^{-8\lambda}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\lambda`$ antes de ver los datos.

① Partimos de la media de la Gamma para hallar β

```math
E[\lambda]=\frac\alpha\beta\;\Rightarrow\;3=\frac{12}{\beta}\;\Rightarrow\;\beta=4
```

② Partimos de la función completa

```math
{\color{orange}f(\lambda)=\frac{4^{12}}{\Gamma(12)}\lambda^{12-1}e^{-4\lambda}}
```

③ Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\lambda)\propto \lambda^{11}e^{-4\lambda}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\lambda\mid\underline{y})}`$: lo que se sabe de $`\lambda`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\lambda\mid\underline{y}\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}
```

② Identificamos las partes: $`{\color{orange}\alpha=12,\ \beta=4}`$, $`{\color{teal}n=8,\ \sum y_i=167}`$

③ Reemplazamos

```math
\alpha_n={\color{orange}12}+{\color{teal}167}=179,\qquad\beta_n={\color{orange}4}+{\color{teal}8}=12
```

④ Queda, con su función completa

```math
{\color{green}f(\lambda\mid\underline{y})=\frac{12^{179}}{\Gamma(179)}\lambda^{178}e^{-12\lambda}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** la probabilidad pedida sobre $`\lambda`$.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\lambda>14\mid\underline{y})}
```

② Calculamos el área en R

```r
1 - pgamma(14, 179, 12)
#> 0.7924
```

③ Queda

```math
\boxed{{\color{green}\Pr(\lambda>14\mid\underline{y})}=0.7923503}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** las malezas en **un** nuevo cuadrante.

① Partimos de la fórmula

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\lambda)}\,{\color{green}f(\lambda\mid\underline{y})}\,d\lambda
```

② Fundamental de lo nuevo

```math
{\color{blue}\tilde y\mid\lambda\sim\mathcal P(\lambda)}
```

③ Con posterior Gamma, la integral es una binomial negativa

```math
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal{BN}(179,\,12)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\binom{\tilde y+179-1}{179-1}\left(\frac{12}{12+1}\right)^{179}\left(\frac{1}{12+1}\right)^{\tilde y}}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y<16\mid\underline{y})=\Pr(\tilde y\le15\mid\underline{y})}
```

② En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)

```r
pnbinom(15, size = 179, prob = 12 / (12 + 1))
#> 0.5763
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y<16\mid\underline{y})=\Pr(\tilde y\le15\mid\underline{y})}=0.5763454}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

¿Cómo se genera un conteo?

- **A)** $`\lambda^{y}(1-\lambda)^{1-y}`$
- **B)** $`\dfrac{\lambda^{y}e^{-\lambda}}{y!}`$
- **C)** $`\lambda e^{-\lambda y}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la Bernoulli, para 0 o 1.
- **B)** ✅ correcta
- **C)** ❌ Esa es la exponencial, para tiempos continuos.

</details>

#### 🩵 Paso 2. Verosimilitud

Junta toda la muestra.

- **A)** $`\lambda^{8}e^{-167\lambda}`$
- **B)** $`\lambda^{167}e^{-8\lambda}`$
- **C)** $`\lambda^{167}e^{-\lambda}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Están intercambiados n y Σy.
- **B)** ✅ correcta
- **C)** ❌ La exponencial se multiplica n veces.

</details>

#### 🟠 Paso 3. Dist. a priori

¿Cuál es la priori con sus parámetros?

- **A)** $`\mathcal G(4,\,12)`$
- **B)** $`\mathcal G(12,\,4)`$
- **C)** $`\mathcal{BE}(12,\,4)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El primer parámetro es la forma α.
- **B)** ✅ correcta
- **C)** ❌ La tasa es positiva y puede ser mayor que 1.

</details>

#### 🟢 Paso 4. Dist. posterior

Actualiza la priori con los datos.

- **A)** $`\mathcal G(167,\,8)`$
- **B)** $`\mathcal G(179,\,12)`$
- **C)** $`\mathcal G(20,\,171)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta sumar la priori.
- **B)** ✅ correcta
- **C)** ❌ En la Poisson, Σy va con la forma y n con la tasa.

</details>

#### 🟢 Paso 5. Probabilidad posterior

Calcula la probabilidad pedida.

- **A)** 0.7924
- **B)** 0.2076
- **C)** 1.0000

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Ese es el complemento.
- **C)** ❌ Revisa los parámetros de la posterior.

</details>

#### 🟣 Paso 6. Predictiva posterior

¿Qué distribución tiene lo nuevo?

- **A)** $`\mathcal{BN}(179,\,12)`$
- **B)** $`\mathcal G(179,\,12)`$
- **C)** $`\mathcal P(179/12)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Lo nuevo es un conteo: la distribución es discreta.
- **C)** ❌ Eso ignora la incertidumbre de θ.

</details>

#### 🟣 Paso 7. Probabilidad predictiva

Calcula la probabilidad pedida.

- **A)** 0.5763
- **B)** 0.9947
- **C)** 0.4237

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Revisa la tasa de la binomial negativa.
- **C)** ❌ Ese es el complemento.

</details>

</details>

---

[⬅️ Anterior](33-pregunta-8-globulos-rojos.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](35-pregunta-10-particulas-pm2-5.md)

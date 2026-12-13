[⬅️ Anterior](32-pregunta-7-longitud-de-tornillos.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](34-pregunta-9-malezas-en-trigo.md)

# Pregunta 8: glóbulos rojos

> **Enunciado**
>
> El número de glóbulos rojos por cuadrante es Poisson$`(\theta)`$. En 8 cuadrantes: 3 0 1 2 1 3 2 1. Priori $`\theta\sim\mathcal G(\alpha=12,\beta=5)`$.
>
> **a.** Posterior de $`\theta`$.
>
> **b.** Probabilidad posterior de que la tasa sea mayor a 2.
>
> **c.** Probabilidad de que en un nuevo cuadrante haya menos de 2.
>
> **d.** Probabilidad de que el promedio en 10 cuadrantes nuevos sea mayor de 1.2.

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

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4. Dist. posterior → 🟢 Paso 5. Probabilidad posterior → 🟣 Paso 6. Predictiva posterior → 🟣 Paso 7. Probabilidad predictiva → 🟣 Paso 8. Predictiva posterior → 🟣 Paso 9. Probabilidad predictiva

</details>

<details>
<summary><b>💡 Pistas</b></summary>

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

① Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{5^{12}}{\Gamma(12)}\theta^{12-1}e^{-5\theta}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** la probabilidad pedida sobre $`\theta`$.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta>2\mid\underline{y})}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** los glóbulos en **un** nuevo cuadrante.

① Partimos de la fórmula

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y<2\mid\underline{y})=\Pr(\tilde y\le1\mid\underline{y})}
```

#### 🟣 Paso 8. Predictiva posterior

**Qué queremos:** el **promedio** de 10 cuadrantes nuevos: se trabaja con la suma, y promedio > 1.2 equivale a suma > 12.

① Partimos de la fórmula

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

#### 🟣 Paso 9. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\bar{\tilde y}>1.2\mid\underline{y})=\Pr(\textstyle\sum\tilde y_i>12\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: glóbulos rojos en un cuadrante. **Parámetro:** $`\theta>0`$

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

③ Tachamos $`\prod y_i!`$ (no depende de $`\theta`$) e identificamos $`n=8`$, $`\sum y_i=13`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{13}e^{-8\theta}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{5^{12}}{\Gamma(12)}\theta^{12-1}e^{-5\theta}}
```

② Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{11}e^{-5\theta}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}
```

② Identificamos las partes: $`{\color{orange}\alpha=12,\ \beta=5}`$, $`{\color{teal}n=8,\ \sum y_i=13}`$

③ Reemplazamos

```math
\alpha_n={\color{orange}12}+{\color{teal}13}=25,\qquad\beta_n={\color{orange}5}+{\color{teal}8}=13
```

④ Queda, con su función completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{13^{25}}{\Gamma(25)}\theta^{24}e^{-13\theta}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** la probabilidad pedida sobre $`\theta`$.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta>2\mid\underline{y})}
```

② Calculamos el área en R

```r
1 - pgamma(2, 25, 13)
#> 0.3959
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta>2\mid\underline{y})}=0.3959266}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** los glóbulos en **un** nuevo cuadrante.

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
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal{BN}(25,\,13)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\binom{\tilde y+25-1}{25-1}\left(\frac{13}{13+1}\right)^{25}\left(\frac{1}{13+1}\right)^{\tilde y}}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y<2\mid\underline{y})=\Pr(\tilde y\le1\mid\underline{y})}
```

② En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)

```r
pnbinom(1, size = 25, prob = 13 / (13 + 1))
#> 0.4368
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y<2\mid\underline{y})=\Pr(\tilde y\le1\mid\underline{y})}=0.4368371}
```

#### 🟣 Paso 8. Predictiva posterior

**Qué queremos:** el **promedio** de 10 cuadrantes nuevos: se trabaja con la suma, y promedio > 1.2 equivale a suma > 12.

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
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal{BN}(25,\,13/10)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\binom{\tilde y+25-1}{25-1}\left(\frac{13/10}{13/10+1}\right)^{25}\left(\frac{1}{13/10+1}\right)^{\tilde y}}
```

#### 🟣 Paso 9. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\bar{\tilde y}>1.2\mid\underline{y})=\Pr(\textstyle\sum\tilde y_i>12\mid\underline{y})}
```

② En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)

```r
1 - pnbinom(12, size = 25, prob = (13/10) / (13/10 + 1))
#> 0.8837
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\bar{\tilde y}>1.2\mid\underline{y})=\Pr(\textstyle\sum\tilde y_i>12\mid\underline{y})}=0.8837152}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

¿Cómo se genera un conteo?

- **A)** $`\theta e^{-\theta y}`$
- **B)** $`\theta^{y}(1-\theta)^{1-y}`$
- **C)** $`\dfrac{\theta^{y}e^{-\theta}}{y!}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la exponencial, para tiempos continuos.
- **B)** ❌ Esa es la Bernoulli, para 0 o 1.
- **C)** ✅ correcta

</details>

#### 🩵 Paso 2. Verosimilitud

Junta toda la muestra.

- **A)** $`\theta^{13}e^{-\theta}`$
- **B)** $`\theta^{13}e^{-8\theta}`$
- **C)** $`\theta^{8}e^{-13\theta}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ La exponencial se multiplica n veces.
- **B)** ✅ correcta
- **C)** ❌ Están intercambiados n y Σy.

</details>

#### 🟠 Paso 3. Dist. a priori

¿Cuál es la priori con sus parámetros?

- **A)** $`\mathcal G(5,\,12)`$
- **B)** $`\mathcal{BE}(12,\,5)`$
- **C)** $`\mathcal G(12,\,5)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El primer parámetro es la forma α.
- **B)** ❌ La tasa es positiva y puede ser mayor que 1.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 4. Dist. posterior

Actualiza la priori con los datos.

- **A)** $`\mathcal G(13,\,8)`$
- **B)** $`\mathcal G(20,\,18)`$
- **C)** $`\mathcal G(25,\,13)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta sumar la priori.
- **B)** ❌ En la Poisson, Σy va con la forma y n con la tasa.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 5. Probabilidad posterior

Calcula la probabilidad pedida.

- **A)** 0.3959
- **B)** 0.6041
- **C)** 0.9513

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Ese es el complemento.
- **C)** ❌ Revisa los parámetros de la posterior.

</details>

#### 🟣 Paso 6. Predictiva posterior

¿Qué distribución tiene lo nuevo?

- **A)** $`\mathcal{BN}(25,\,13)`$
- **B)** $`\mathcal P(25/13)`$
- **C)** $`\mathcal G(25,\,13)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Eso ignora la incertidumbre de θ.
- **C)** ❌ Lo nuevo es un conteo: la distribución es discreta.

</details>

#### 🟣 Paso 7. Probabilidad predictiva

Calcula la probabilidad pedida.

- **A)** 0.4368
- **B)** 0.7497
- **C)** 0.5632

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Revisa la tasa de la binomial negativa.
- **C)** ❌ Ese es el complemento.

</details>

#### 🟣 Paso 8. Predictiva posterior

¿Qué distribución tiene lo nuevo?

- **A)** $`\mathcal G(25,\,13/10)`$
- **B)** $`\mathcal{BN}(25,\,130)`$
- **C)** $`\mathcal{BN}(25,\,13/10)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Lo nuevo es un conteo: la distribución es discreta.
- **B)** ❌ Con suma de m, la tasa es βₙ/m.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 9. Probabilidad predictiva

Calcula la probabilidad pedida.

- **A)** 0.0000
- **B)** 0.1163
- **C)** 0.8837

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Revisa la tasa de la binomial negativa.
- **B)** ❌ Ese es el complemento.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](32-pregunta-7-longitud-de-tornillos.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](34-pregunta-9-malezas-en-trigo.md)

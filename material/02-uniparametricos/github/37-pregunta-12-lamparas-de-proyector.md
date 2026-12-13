[⬅️ Anterior](36-pregunta-11-duracion-de-baterias.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](38-pregunta-13-tamano-de-muestra.md)

# Pregunta 12: lámparas de proyector

> **Enunciado**
>
> La duración (años) de lámparas es exponencial. En 5 proyectores: 4.5, 4.2, 3.8, 4.3, 3.9. La priori es conjugada con media 2 y varianza 1.
>
> **a.** Posterior y probabilidad de que la tasa de fallas por año sea mayor de 0.5.
>
> **b.** Probabilidad de que una lámpara nueva dure más de 4 años.
>
> **c.** Probabilidad de que la duración total de 8 lámparas nuevas esté entre 30 y 45 años.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\lambda\sim \mathcal E(\lambda)`$ · Exponencial

```math
f(y\mid\lambda)=\lambda\,e^{-\lambda\,y},\qquad y>0
```

**A priori:** $`\lambda\sim \mathcal G(\alpha,\,\beta)`$ · Gamma

```math
f(\lambda)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\lambda^{\alpha-1}e^{-\beta\,\lambda},\qquad \lambda>0
```

**Posterior:** $`\lambda\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\lambda\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\lambda^{\alpha_n-1}e^{-\beta_n\,\lambda},\qquad \lambda>0
```

**Predictiva de w = ỹ + βₙ:** $`\tilde w\mid\underline{y}\sim \text{Pareto}(\alpha_n,\,\beta_n)`$ · Pareto · *no está en la lista de Gelman*

```math
f(\tilde w\mid\underline{y})=\frac{\alpha_n\,\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}},\qquad \tilde w>\beta_n
```

**Suma de m, con w = αₙỹ/(mβₙ):** $`\tilde w\mid\underline{y}\sim F(2m,\,2\alpha_n)`$ · Fisher · *no está en la lista de Gelman*

```math
f(\tilde w\mid\underline{y})=\frac{\Gamma\left(\frac{2m+2\alpha_n}{2}\right)}{\Gamma\left(\frac{2m}{2}\right)\Gamma\left(\frac{2\alpha_n}{2}\right)}\left(\frac{2m}{2\alpha_n}\right)^{2m/2}\tilde w^{2m/2-1}\left(1+\frac{2m}{2\alpha_n}\tilde w\right)^{-(2m+2\alpha_n)/2},\qquad \tilde w>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4. Dist. posterior → 🟢 Paso 5. Probabilidad posterior → 🟣 Paso 6. Predictiva posterior → 🟣 Paso 7. Probabilidad predictiva → 🟣 Paso 8. Predictiva de la suma → 🟣 Paso 9. Probabilidad predictiva

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Con la media y la varianza salen α y β.
- Son tiempos: fundamental exponencial con tasa.
- La priori Gamma es conjugada: n a la forma, Σy a la tasa.
- Una observación nueva lleva a una Pareto; una suma, a una F.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\lambda)=\lambda e^{-\lambda y}},\qquad y>0
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\lambda`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \lambda)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\lambda`$ antes de ver los datos.

① Partimos de la media y la varianza para hallar α y β

```math
\frac\alpha\beta=2,\;\;\frac{\alpha}{\beta^2}=1\;\Rightarrow\;\beta=\frac{2}{1}=2,\;\;\alpha=4
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\lambda\mid\underline{y})}`$: lo que se sabe de $`\lambda`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\lambda\mid\underline{y}\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** la probabilidad pedida sobre $`\lambda`$.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\lambda>0.5\mid\underline{y})}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** la duración de **una** observación nueva.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\lambda)}\,{\color{green}f(\lambda\mid\underline{y})}\,d\lambda
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** que dure más de 4.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>4\mid\underline{y})=\left(\frac{\beta_n}{4+\beta_n}\right)^{\alpha_n}}
```

#### 🟣 Paso 8. Predictiva de la suma

**Qué queremos:** la duración **total** de 8 observaciones nuevas.

① La suma de exponenciales es Gamma

```math
{\color{blue}\tilde y=\sum_{i=1}^{8}\tilde y_i\mid\lambda\sim\mathcal G(8,\lambda)}
```

#### 🟣 Paso 9. Probabilidad predictiva

**Qué queremos:** que el total esté entre 30 y 45.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(30<\tilde y<45\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: duración de una lámpara (años). **Parámetro:** $`\lambda>0`$, tasa de fallas

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\lambda)=\lambda e^{-\lambda y}},\qquad y>0
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\lambda`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \lambda)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\lambda^{n}e^{-\lambda\sum y_i}
```

③ Identificamos $`n=5`$, $`\sum y_i=20.7`$

④ Queda

```math
\boxed{{\color{teal}L(\lambda\mid\underline{y})\propto \lambda^{5}e^{-20.7\lambda}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\lambda`$ antes de ver los datos.

① Partimos de la media y la varianza para hallar α y β

```math
\frac\alpha\beta=2,\;\;\frac{\alpha}{\beta^2}=1\;\Rightarrow\;\beta=\frac{2}{1}=2,\;\;\alpha=4
```

② Partimos de la función completa

```math
{\color{orange}f(\lambda)=\frac{2^{4}}{\Gamma(4)}\lambda^{4-1}e^{-2\lambda}}
```

③ Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\lambda)\propto \lambda^{3}e^{-2\lambda}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\lambda\mid\underline{y})}`$: lo que se sabe de $`\lambda`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\lambda\mid\underline{y}\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}
```

② Identificamos las partes: $`{\color{orange}\alpha=4,\ \beta=2}`$, $`{\color{teal}n=5,\ \sum y_i=20.7}`$

③ Reemplazamos

```math
\alpha_n={\color{orange}4}+{\color{teal}5}=9,\qquad\beta_n={\color{orange}2}+{\color{teal}20.7}=22.7
```

④ Queda, con su función completa

```math
{\color{green}f(\lambda\mid\underline{y})=\frac{22.7^{9}}{\Gamma(9)}\lambda^{8}e^{-22.7\lambda}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** la probabilidad pedida sobre $`\lambda`$.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\lambda>0.5\mid\underline{y})}
```

② Calculamos el área en R

```r
1 - pgamma(0.5, 9, 22.7)
#> 0.2024
```

③ Queda

```math
\boxed{{\color{green}\Pr(\lambda>0.5\mid\underline{y})}=0.2023829}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** la duración de **una** observación nueva.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\lambda)}\,{\color{green}f(\lambda\mid\underline{y})}\,d\lambda
```

② La integral da (como en la práctica 1)

```math
{\color{purple}f(\tilde y\mid\underline{y})=\frac{9\cdot22.7^{9}}{(\tilde y+22.7)^{10}}},\quad\tilde y>0
```

③ Con $`\tilde w=\tilde y+\beta_n`$ queda una Pareto

```math
{\color{purple}\tilde w\mid\underline{y}\sim\text{Pareto}(9,\,22.7)}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** que dure más de 4.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>4\mid\underline{y})=\left(\frac{\beta_n}{4+\beta_n}\right)^{\alpha_n}}
```

② Es la cola de la Pareto

```r
(22.7 / (4 + 22.7))^9
#> 0.2321
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y>4\mid\underline{y})=\left(\frac{\beta_n}{4+\beta_n}\right)^{\alpha_n}}=0.2320766}
```

#### 🟣 Paso 8. Predictiva de la suma

**Qué queremos:** la duración **total** de 8 observaciones nuevas.

① La suma de exponenciales es Gamma

```math
{\color{blue}\tilde y=\sum_{i=1}^{8}\tilde y_i\mid\lambda\sim\mathcal G(8,\lambda)}
```

② Integrando contra la posterior

```math
{\color{purple}f(\tilde y\mid\underline{y})=\frac{\Gamma(9+8)}{\Gamma(8)\Gamma(9)}\frac{22.7^{9}\,\tilde y^{7}}{(\tilde y+22.7)^{17}}}
```

③ Con el cambio $`\tilde w=\dfrac{\alpha_n\tilde y}{m\beta_n}`$ queda una F

```math
{\color{purple}\tilde w\mid\underline{y}\sim F(16,\,18)}
```

#### 🟣 Paso 9. Probabilidad predictiva

**Qué queremos:** que el total esté entre 30 y 45.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(30<\tilde y<45\mid\underline{y})}
```

② Se transforman los límites y se usa `pf`

```r
w <- 9 * c(30, 45) / (8 * 22.7)
diff(pf(w, df1 = 16, df2 = 18))
#> 0.1559
```

③ Queda

```math
\boxed{{\color{purple}\Pr(30<\tilde y<45\mid\underline{y})}=0.1559056}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

¿Cómo se genera un tiempo de vida?

- **A)** $`\dfrac{1}{\lambda}e^{-y/\lambda}`$
- **B)** $`\dfrac{\lambda^y e^{-\lambda}}{y!}`$
- **C)** $`\lambda e^{-\lambda y}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ahí el parámetro sería la media; aquí es la tasa.
- **B)** ❌ Esa es la Poisson, para conteos.
- **C)** ✅ correcta

</details>

#### 🩵 Paso 2. Verosimilitud

Junta toda la muestra.

- **A)** $`\lambda^{5}e^{-20.7\lambda}`$
- **B)** $`\lambda e^{-20.7\lambda}`$
- **C)** $`\lambda^{20.7}e^{-5\lambda}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ El parámetro aparece n veces.
- **C)** ❌ En la exponencial n va con la potencia.

</details>

#### 🟠 Paso 3. Dist. a priori

¿Cuál es la priori?

- **A)** $`\mathcal G(2,\,4)`$
- **B)** $`\mathcal{GI}(4,\,2)`$
- **C)** $`\mathcal G(4,\,2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Primero la forma.
- **B)** ❌ Con la tasa, la conjugada es Gamma.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 4. Dist. posterior

Actualiza.

- **A)** $`\mathcal G(5,\,20.7)`$
- **B)** $`\mathcal G(24.7,\,7)`$
- **C)** $`\mathcal G(9,\,22.7)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta la priori.
- **B)** ❌ Así sería en Poisson. En exponencial: n a la forma, Σy a la tasa.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 5. Probabilidad posterior

Calcula la probabilidad pedida.

- **A)** 0.2024
- **B)** 0.7976
- **C)** 0.6528

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Ese es el complemento.
- **C)** ❌ Revisa los parámetros de la posterior.

</details>

#### 🟣 Paso 6. Predictiva posterior

Densidad de una observación nueva.

- **A)** $`\dfrac{9}{22.7}e^{-9\tilde y/22.7}`$
- **B)** $`\dfrac{9\cdot22.7^{9}}{(\tilde y+22.7)^{10}}`$
- **C)** $`\dfrac{22.7^{9}}{(\tilde y+22.7)^{9}}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Eso reemplaza λ por su media.
- **B)** ✅ correcta
- **C)** ❌ Esa es la probabilidad de superar ỹ, no la densidad.

</details>

#### 🟣 Paso 7. Probabilidad predictiva

Pr(ỹ > 4).

- **A)** 0.2321
- **B)** 0.2048
- **C)** 0.7679

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ No se reemplaza λ por su media.
- **C)** ❌ Ese es el complemento.

</details>

#### 🟣 Paso 8. Predictiva de la suma

Con w̃ = αₙỹ/(mβₙ), ¿qué distribución sale?

- **A)** $`F(16,\,18)`$
- **B)** $`F(18,\,16)`$
- **C)** $`F(8,\,9)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Primero 2m.
- **C)** ❌ Los grados de libertad van duplicados.

</details>

#### 🟣 Paso 9. Probabilidad predictiva

Calcula la probabilidad.

- **A)** 0.8441
- **B)** 0.1559
- **C)** 0.2007

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ese es el complemento.
- **B)** ✅ correcta
- **C)** ❌ Falta el factor αₙ/(mβₙ).

</details>

</details>

---

[⬅️ Anterior](36-pregunta-11-duracion-de-baterias.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](38-pregunta-13-tamano-de-muestra.md)

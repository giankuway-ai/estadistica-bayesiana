[⬅️ Anterior](35-pregunta-10-particulas-pm2-5.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](37-pregunta-12-lamparas-de-proyector.md)

# Pregunta 11: duración de baterías

> **Enunciado**
>
> La duración de una batería es exponencial$`(\lambda)`$ con priori $`\lambda\sim\mathcal G(8,4)`$. En 10 baterías (miles de horas): 5.3 4.8 5.5 4.7 5.2 5.0 4.6 5.1 4.9 5.4.
>
> **a.** Posterior de $`\lambda`$.
>
> **b.** Probabilidad posterior de que $`\lambda`$ esté entre 0.2 y 0.4.
>
> **c.** Probabilidad de que una nueva batería dure más de 6000 horas.
>
> **d.** Probabilidad de que la duración total de 5 baterías nuevas esté entre 15000 y 35000 horas.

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

- Son tiempos: fundamental exponencial con tasa.
- La priori Gamma es conjugada: n a la forma, Σy a la tasa.
- Una observación nueva lleva a una Pareto; una suma, a una F.
- Ojo con las unidades: los datos están en miles de horas.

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

① Partimos de la función completa

```math
{\color{orange}f(\lambda)=\frac{4^{8}}{\Gamma(8)}\lambda^{8-1}e^{-4\lambda}}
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
{\color{green}\Pr(0.2<\lambda<0.4\mid\underline{y})}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** la duración de **una** observación nueva.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\lambda)}\,{\color{green}f(\lambda\mid\underline{y})}\,d\lambda
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** que dure más de 6.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>6\mid\underline{y})=\left(\frac{\beta_n}{6+\beta_n}\right)^{\alpha_n}}
```

#### 🟣 Paso 8. Predictiva de la suma

**Qué queremos:** la duración **total** de 5 observaciones nuevas.

① La suma de exponenciales es Gamma

```math
{\color{blue}\tilde y=\sum_{i=1}^{5}\tilde y_i\mid\lambda\sim\mathcal G(5,\lambda)}
```

#### 🟣 Paso 9. Probabilidad predictiva

**Qué queremos:** que el total esté entre 15 y 35.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(15<\tilde y<35\mid\underline{y})}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: duración (miles de horas). **Parámetro:** $`\lambda>0`$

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

③ Identificamos $`n=10`$, $`\sum y_i=50.5`$

④ Queda

```math
\boxed{{\color{teal}L(\lambda\mid\underline{y})\propto \lambda^{10}e^{-50.5\lambda}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\lambda`$ antes de ver los datos.

① Partimos de la función completa

```math
{\color{orange}f(\lambda)=\frac{4^{8}}{\Gamma(8)}\lambda^{8-1}e^{-4\lambda}}
```

② Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\lambda)\propto \lambda^{7}e^{-4\lambda}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\lambda\mid\underline{y})}`$: lo que se sabe de $`\lambda`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\lambda\mid\underline{y}\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}
```

② Identificamos las partes: $`{\color{orange}\alpha=8,\ \beta=4}`$, $`{\color{teal}n=10,\ \sum y_i=50.5}`$

③ Reemplazamos

```math
\alpha_n={\color{orange}8}+{\color{teal}10}=18,\qquad\beta_n={\color{orange}4}+{\color{teal}50.5}=54.5
```

④ Queda, con su función completa

```math
{\color{green}f(\lambda\mid\underline{y})=\frac{54.5^{18}}{\Gamma(18)}\lambda^{17}e^{-54.5\lambda}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** la probabilidad pedida sobre $`\lambda`$.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(0.2<\lambda<0.4\mid\underline{y})}
```

② Calculamos el área en R

```r
pgamma(0.4, 18, 54.5) - pgamma(0.2, 18, 54.5)
#> 0.7905
```

③ Queda

```math
\boxed{{\color{green}\Pr(0.2<\lambda<0.4\mid\underline{y})}=0.7904942}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** la duración de **una** observación nueva.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\lambda)}\,{\color{green}f(\lambda\mid\underline{y})}\,d\lambda
```

② La integral da (como en la práctica 1)

```math
{\color{purple}f(\tilde y\mid\underline{y})=\frac{18\cdot54.5^{18}}{(\tilde y+54.5)^{19}}},\quad\tilde y>0
```

③ Con $`\tilde w=\tilde y+\beta_n`$ queda una Pareto

```math
{\color{purple}\tilde w\mid\underline{y}\sim\text{Pareto}(18,\,54.5)}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** que dure más de 6.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y>6\mid\underline{y})=\left(\frac{\beta_n}{6+\beta_n}\right)^{\alpha_n}}
```

② Es la cola de la Pareto

```r
(54.5 / (6 + 54.5))^18
#> 0.1526
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y>6\mid\underline{y})=\left(\frac{\beta_n}{6+\beta_n}\right)^{\alpha_n}}=0.152595}
```

#### 🟣 Paso 8. Predictiva de la suma

**Qué queremos:** la duración **total** de 5 observaciones nuevas.

① La suma de exponenciales es Gamma

```math
{\color{blue}\tilde y=\sum_{i=1}^{5}\tilde y_i\mid\lambda\sim\mathcal G(5,\lambda)}
```

② Integrando contra la posterior

```math
{\color{purple}f(\tilde y\mid\underline{y})=\frac{\Gamma(18+5)}{\Gamma(5)\Gamma(18)}\frac{54.5^{18}\,\tilde y^{4}}{(\tilde y+54.5)^{23}}}
```

③ Con el cambio $`\tilde w=\dfrac{\alpha_n\tilde y}{m\beta_n}`$ queda una F

```math
{\color{purple}\tilde w\mid\underline{y}\sim F(10,\,36)}
```

#### 🟣 Paso 9. Probabilidad predictiva

**Qué queremos:** que el total esté entre 15 y 35.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(15<\tilde y<35\mid\underline{y})}
```

② Se transforman los límites y se usa `pf`

```r
w <- 18 * c(15, 35) / (5 * 54.5)
diff(pf(w, df1 = 10, df2 = 36))
#> 0.4368
```

③ Queda

```math
\boxed{{\color{purple}\Pr(15<\tilde y<35\mid\underline{y})}=0.4367966}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

¿Cómo se genera un tiempo de vida?

- **A)** $`\lambda e^{-\lambda y}`$
- **B)** $`\dfrac{\lambda^y e^{-\lambda}}{y!}`$
- **C)** $`\dfrac{1}{\lambda}e^{-y/\lambda}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Esa es la Poisson, para conteos.
- **C)** ❌ Ahí el parámetro sería la media; aquí es la tasa.

</details>

#### 🩵 Paso 2. Verosimilitud

Junta toda la muestra.

- **A)** $`\lambda^{10}e^{-50.5\lambda}`$
- **B)** $`\lambda e^{-50.5\lambda}`$
- **C)** $`\lambda^{50.5}e^{-10\lambda}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ El parámetro aparece n veces.
- **C)** ❌ En la exponencial n va con la potencia.

</details>

#### 🟠 Paso 3. Dist. a priori

¿Cuál es la priori?

- **A)** $`\mathcal{GI}(8,\,4)`$
- **B)** $`\mathcal G(8,\,4)`$
- **C)** $`\mathcal G(4,\,8)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Con la tasa, la conjugada es Gamma.
- **B)** ✅ correcta
- **C)** ❌ Primero la forma.

</details>

#### 🟢 Paso 4. Dist. posterior

Actualiza.

- **A)** $`\mathcal G(58.5,\,14)`$
- **B)** $`\mathcal G(10,\,50.5)`$
- **C)** $`\mathcal G(18,\,54.5)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Así sería en Poisson. En exponencial: n a la forma, Σy a la tasa.
- **B)** ❌ Falta la priori.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 5. Probabilidad posterior

Calcula la probabilidad pedida.

- **A)** 0.2095
- **B)** 0.7905
- **C)** 0.2124

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ese es el complemento.
- **B)** ✅ correcta
- **C)** ❌ Revisa los parámetros de la posterior.

</details>

#### 🟣 Paso 6. Predictiva posterior

Densidad de una observación nueva.

- **A)** $`\dfrac{18}{54.5}e^{-18\tilde y/54.5}`$
- **B)** $`\dfrac{54.5^{18}}{(\tilde y+54.5)^{18}}`$
- **C)** $`\dfrac{18\cdot54.5^{18}}{(\tilde y+54.5)^{19}}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Eso reemplaza λ por su media.
- **B)** ❌ Esa es la probabilidad de superar ỹ, no la densidad.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 7. Probabilidad predictiva

Pr(ỹ > 6).

- **A)** 0.1526
- **B)** 0.8474
- **C)** 0.1378

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Ese es el complemento.
- **C)** ❌ No se reemplaza λ por su media.

</details>

#### 🟣 Paso 8. Predictiva de la suma

Con w̃ = αₙỹ/(mβₙ), ¿qué distribución sale?

- **A)** $`F(36,\,10)`$
- **B)** $`F(10,\,36)`$
- **C)** $`F(5,\,18)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Primero 2m.
- **B)** ✅ correcta
- **C)** ❌ Los grados de libertad van duplicados.

</details>

#### 🟣 Paso 9. Probabilidad predictiva

Calcula la probabilidad.

- **A)** 0.4368
- **B)** 0.5632
- **C)** 0.2149

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Ese es el complemento.
- **C)** ❌ Falta el factor αₙ/(mβₙ).

</details>

</details>

---

[⬅️ Anterior](35-pregunta-10-particulas-pm2-5.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](37-pregunta-12-lamparas-de-proyector.md)

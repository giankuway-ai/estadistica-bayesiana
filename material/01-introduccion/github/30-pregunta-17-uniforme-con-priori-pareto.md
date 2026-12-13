[⬅️ Anterior](29-pregunta-16-normal-con-media-conocida.md) · [⬆️ Índice](README.md)

# Pregunta 17: uniforme con priori Pareto

> **Enunciado**
>
> Suponga que $`\underline{y}=(y_1,\dots,y_n)`$ es una muestra aleatoria de la distribución uniforme$`(0,\theta)`$ y que $`\theta`$ tiene distribución de Pareto$`(\alpha,\beta)`$, cuya función de densidad es:
>
> ```math
> f(\theta)=\frac{\alpha\beta^\alpha}{\theta^{\alpha+1}}\quad\text{para }\theta>\beta
> ```
>
> **a.** Probar que la distribución posterior es Pareto$`(\alpha_n=\alpha+n,\;\beta_n=\max\{\beta,\omega_n\})`$, donde $`\omega_n=\max\{y_1,\dots,y_n\}`$.
>
> **b.** Probar que la distribución predictiva posterior para $`\tilde y=\tilde y_i`$ es:
>
> ```math
> f(\tilde y\mid\underline{y})=\frac{\alpha_n}{(\alpha_n+1)\beta_n}I_{(0,\beta_n)}(\tilde y)+\frac{\alpha_n\beta_n^{\alpha_n}}{(\alpha_n+1)\tilde y^{\alpha_n+1}}I_{(\beta_n,\infty)}(\tilde y)
> ```
>
> **c.** Probar que la distribución marginal para $`y`$ es:
>
> ```math
> f(y)=\frac{\alpha}{(\alpha+1)\beta}I_{(0,\beta)}(y)+\frac{\alpha\beta^\alpha}{(\alpha+1)y^{\alpha+1}}I_{(\beta,\infty)}(y)
> ```

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal U(0,\,\theta)`$ · Uniforme

```math
f(y\mid\theta)=\frac{1}{\theta-0},\qquad 0\ley\le\theta
```

**A priori:** $`\theta\sim \text{Pareto}(\alpha,\,\beta)`$ · Pareto · *no está en la lista de Gelman*

```math
f(\theta)=\frac{\alpha\,\beta^{\alpha}}{\theta^{\alpha+1}},\qquad \theta>\beta
```

**Posterior:** $`\theta\mid\underline{y}\sim \text{Pareto}(\alpha_n,\,\beta_n)`$ · Pareto · *no está en la lista de Gelman*

```math
f(\theta\mid\underline{y})=\frac{\alpha_n\,\beta_n^{\alpha_n}}{\theta^{\alpha_n+1}},\qquad \theta>\beta_n
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4 (a). Dist. posterior → 🟣 Paso 5 (b). Predictiva: una observación nueva → ⚪ Paso 6 (c). Marginal

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- El soporte depende de θ: escribe los indicadores.
- Todos los datos son menores que θ, así que importa el máximo.
- En la predictiva hay dos casos según ỹ sea menor o mayor que βₙ.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** una observación. El indicador $`I`$ vale 1 si $`0<y<\theta`$ y 0 si no.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac1\theta\,I_{(0,\theta)}(y)}
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de toda la muestra sobre θ.

① Partimos del producto

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}\frac1\theta I_{(0,\theta)}(y_i)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de θ antes de ver los datos.

① Partimos de la Pareto completa

```math
{\color{orange}f(\theta)=\frac{\alpha\beta^\alpha}{\theta^{\alpha+1}}I_{(\beta,\infty)}(\theta)}
```

#### 🟢 Paso 4 (a). Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$, que todavía no conocemos: lo que se sabe de $`\theta`$ después de ver los datos.

① Partimos del teorema de Bayes

```math
{\color{green}f(\theta\mid\underline{y})}=\frac{{\color{teal}L(\theta\mid\underline{y})}\;{\color{orange}f(\theta)}}{f(\underline{y})}
```

#### 🟣 Paso 5 (b). Predictiva: una observación nueva

**Qué queremos:** $`{\color{purple}f(\tilde y\mid\underline{y})}`$, sin θ.

① Partimos de la fórmula

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

#### ⚪ Paso 6 (c). Marginal

**Qué queremos:** $`f(y)`$: la distribución del dato **antes** de tener muestra.

① Partimos de la misma integral, con la priori en lugar de la posterior

```math
f(y)=\int{\color{blue}f(y\mid\theta)}\,{\color{orange}f(\theta)}\,d\theta
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: valor entre cero y un máximo desconocido. $`\underline{y}=(y_1,\dots,y_n)`$. **Parámetro:** $`\theta>0`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** una observación. El indicador $`I`$ vale 1 si $`0<y<\theta`$ y 0 si no.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac1\theta\,I_{(0,\theta)}(y)}
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de toda la muestra sobre θ.

① Partimos del producto

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}\frac1\theta I_{(0,\theta)}(y_i)}
```

② Reemplazamos una vez por observación

```math
{\color{teal}L}={\color{blue}\frac1\theta I(y_1<\theta)}\cdot{\color{blue}\frac1\theta I(y_2<\theta)}\cdots{\color{blue}\frac1\theta I(y_n<\theta)}
```

③ Juntamos: todos los indicadores valen 1 solo si **todas** las observaciones son menores que θ, o sea si el máximo $`\omega_n`$ lo es

```math
{\color{teal}L}=\theta^{-n}\,I(\omega_n<\theta),\qquad\omega_n=\max\{y_1,\dots,y_n\}
```

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})=\theta^{-n}I_{(\omega_n,\infty)}(\theta)}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de θ antes de ver los datos.

① Partimos de la Pareto completa

```math
{\color{orange}f(\theta)=\frac{\alpha\beta^\alpha}{\theta^{\alpha+1}}I_{(\beta,\infty)}(\theta)}
```

② Tachamos la constante: **no depende de** θ

```math
{\color{orange}f(\theta)}=\cancel{\alpha\beta^\alpha}\;{\color{orange}\theta^{-(\alpha+1)}I_{(\beta,\infty)}(\theta)}
```

③ Queda

```math
\boxed{{\color{orange}f(\theta)\propto\theta^{-(\alpha+1)}I_{(\beta,\infty)}(\theta)}}
```

#### 🟢 Paso 4 (a). Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$, que todavía no conocemos: lo que se sabe de $`\theta`$ después de ver los datos.

① Partimos del teorema de Bayes

```math
{\color{green}f(\theta\mid\underline{y})}=\frac{{\color{teal}L(\theta\mid\underline{y})}\;{\color{orange}f(\theta)}}{f(\underline{y})}
```

② Tachamos el denominador: **no depende de** $`\theta`$

```math
{\color{green}f(\theta\mid\underline{y})}=\frac{{\color{teal}L(\theta\mid\underline{y})}\;{\color{orange}f(\theta)}}{\cancel{f(\underline{y})}}
```

```math
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}L(\theta\mid\underline{y})}\cdot{\color{orange}f(\theta)}
```

③ Reemplazamos con lo que salió de los pasos 2 y 3

```math
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}\theta^{-n}I_{(\omega_n,\infty)}(\theta)}\cdot{\color{orange}\theta^{-(\alpha+1)}I_{(\beta,\infty)}(\theta)}
```

④ Juntamos los términos de la misma base (se suman los exponentes)

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{-({\color{orange}\alpha}+{\color{teal}n}+1)}\,{\color{teal}I(\theta>\omega_n)}\,{\color{orange}I(\theta>\beta)}
```

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{-({\color{orange}\alpha}+{\color{teal}n}+1)}\,I(\theta>\max\{{\color{orange}\beta},{\color{teal}\omega_n}\})
```

⑤ Queda: es la forma de una Pareto

```math
\boxed{{\color{green}\theta\mid\underline{y}\sim \text{Pareto}(\alpha_n={\color{orange}\alpha}+{\color{teal}n},\;\beta_n=\max\{{\color{orange}\beta},{\color{teal}\omega_n}\})}}
```

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}}{\theta^{\alpha_n+1}}I_{(\beta_n,\infty)}(\theta)}
```

#### 🟣 Paso 5 (b). Predictiva: una observación nueva

**Qué queremos:** $`{\color{purple}f(\tilde y\mid\underline{y})}`$, sin θ.

① Partimos de la fórmula

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

② Reemplazamos las dos, **con sus indicadores**

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int{\color{blue}\frac1\theta I(\theta>\tilde y)}\cdot{\color{green}\frac{\alpha_n\beta_n^{\alpha_n}}{\theta^{\alpha_n+1}}I(\theta>\beta_n)}\,d\theta
```

③ Juntamos: las potencias, y los dos indicadores dan el límite inferior de la integral

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\alpha_n\beta_n^{\alpha_n}\int_{\max\{\beta_n,\tilde y\}}^\infty\theta^{-(\alpha_n+2)}\,d\theta
```

④ La integral de una potencia

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\alpha_n\beta_n^{\alpha_n}\cdot\frac{\max\{\beta_n,\tilde y\}^{-(\alpha_n+1)}}{\alpha_n+1}
```

⑤ Caso $`\tilde y<\beta_n`$: el máximo es $`\beta_n`$. Tachamos las potencias repetidas

```math
\frac{\alpha_n\,\cancel{\beta_n^{\alpha_n}}}{(\alpha_n+1)\,\cancel{\beta_n^{\alpha_n}}\,\beta_n}=\frac{\alpha_n}{(\alpha_n+1)\beta_n}
```

⑥ Caso $`\tilde y>\beta_n`$: el máximo es $`\tilde y`$, y no se cancela nada

```math
\frac{\alpha_n\beta_n^{\alpha_n}}{(\alpha_n+1)\,\tilde y^{\alpha_n+1}}
```

⑦ Queda juntando los dos casos

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=\frac{\alpha_n}{(\alpha_n+1)\beta_n}I_{(0,\beta_n)}(\tilde y)+\frac{\alpha_n\beta_n^{\alpha_n}}{(\alpha_n+1)\tilde y^{\alpha_n+1}}I_{(\beta_n,\infty)}(\tilde y)}}\qquad\blacksquare
```

#### ⚪ Paso 6 (c). Marginal

**Qué queremos:** $`f(y)`$: la distribución del dato **antes** de tener muestra.

① Partimos de la misma integral, con la priori en lugar de la posterior

```math
f(y)=\int{\color{blue}f(y\mid\theta)}\,{\color{orange}f(\theta)}\,d\theta
```

② Reemplazamos: la priori es una Pareto$`(\alpha,\beta)`$, así que se cambia $`\alpha_n\to\alpha`$ y $`\beta_n\to\beta`$ en el resultado anterior

```math
\boxed{f(y)=\frac{\alpha}{(\alpha+1)\beta}I_{(0,\beta)}(y)+\frac{\alpha\beta^\alpha}{(\alpha+1)y^{\alpha+1}}I_{(\beta,\infty)}(y)}\qquad\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Verosimilitud

Cuida el soporte.

- **A)** $`\theta^{-n}I(\theta>\omega_n)`$
- **B)** $`\theta^{-n}I(\theta>\min y_i)`$
- **C)** $`\theta^{-n}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Todos los datos deben ser menores que θ: manda el máximo.
- **C)** ❌ Falta el indicador: θ debe superar a todos los datos.

</details>

#### 🟢 Paso 2. Dist. posterior

Con priori Pareto(α, β).

- **A)** $`\text{Pareto}(\alpha+n,\;\beta+\omega_n)`$
- **B)** $`\text{Pareto}(\alpha+n,\;\max\{\beta,\omega_n\})`$
- **C)** $`\text{Pareto}(\alpha+n,\;\min\{\beta,\omega_n\})`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Los dos indicadores se cumplen a la vez: es un máximo, no una suma.
- **B)** ✅ correcta
- **C)** ❌ θ debe superar a ambos.

</details>

#### 🟣 Paso 3. Predictiva si ỹ < βₙ

¿Cuánto vale?

- **A)** $`\dfrac{\alpha_n}{(\alpha_n+1)\beta_n}`$
- **B)** $`\dfrac{\alpha_n\beta_n^{\alpha_n}}{(\alpha_n+1)\tilde y^{\alpha_n+1}}`$
- **C)** $`\dfrac{1}{\beta_n}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Esa es la de ỹ > βₙ.
- **C)** ❌ Falta promediar sobre θ.

</details>

#### ⚪ Paso 4. Marginal

¿Cómo se obtiene f(y)?

- **A)** Integrando la fundamental respecto de y
- **B)** Con la misma integral, usando la posterior
- **C)** Con la misma integral, usando la priori en vez de la posterior

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Hay que integrar sobre θ, contra la priori.
- **B)** ❌ Eso es la predictiva posterior.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](29-pregunta-16-normal-con-media-conocida.md) · [⬆️ Índice](README.md)

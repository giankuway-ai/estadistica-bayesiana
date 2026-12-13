[⬅️ Anterior](23-pregunta-10-modelo-de-maxwell.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](25-pregunta-12-modelo-de-rayleigh.md)

# Pregunta 11: modelo Laplace centrado en cero

> **Enunciado**
>
> Suponga que se toma una muestra aleatoria de tamaño $`n`$ desde la distribución:
>
> ```math
> f(y\mid\theta)=\frac1{2\theta}\exp\left\{-\frac{|y|}\theta\right\},\quad y\in\mathbb R
> ```
>
> y que la distribución a priori de $`\theta`$ es gamma inversa$`(\alpha,\beta)`$.
>
> **a.** Hallar la función de verosimilitud.
>
> **b.** Obtener la distribución posterior.
>
> **c.** Hallar la distribución predictiva posterior para $`\tilde y=\tilde y_i`$.
>
> **d.** Sea $`\tilde w=|\tilde y|+\beta_n`$. Probar que $`\tilde w\mid\underline{y}`$ tiene distribución de Pareto$`(\alpha_n,\beta_n)`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \text{Laplace}(0,\,\theta)`$ · Laplace (doble exponencial)

```math
f(y\mid\theta)=\frac{1}{2\,\theta}\exp\left\{-\frac{|y-0|}{\theta}\right\},\qquad y\in\mathbb R
```

**A priori:** $`\theta\sim \mathcal{GI}(\alpha,\,\beta)`$ · Gamma inversa

```math
f(\theta)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\theta^{-(\alpha+1)}e^{-\beta/\theta},\qquad \theta>0
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal{GI}(\alpha_n,\,\beta_n)`$ · Gamma inversa

```math
f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta},\qquad \theta>0
```

**Resultado a probar:** $`\tilde w\mid\underline{y}\sim \text{Pareto}(\alpha_n,\,\beta_n)`$ · Pareto · *no está en la lista de Gelman*

```math
f(\tilde w\mid\underline{y})=\frac{\alpha_n\,\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}},\qquad \tilde w>\beta_n
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2 (a). Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4 (b). Dist. posterior → 🟣 Paso 5 (c). Predictiva: una observación nueva → 🟣 Paso 6 (d). Cambio de variable

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Solo aparece el valor absoluto de cada dato.
- La predictiva se parece a la de la pregunta 8, con un factor ½.
- En el apartado d, dos valores de ỹ dan el mismo w̃.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{1}{2\theta}e^{-|y|/\theta}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2 (a). Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos. Solo importa la parte que tiene $`\theta`$.

① Partimos de la gamma inversa completa

```math
{\color{orange}f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\theta^{-(\alpha+1)}e^{-\beta/\theta}}\qquad \theta>0
```

#### 🟢 Paso 4 (b). Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$, que todavía no conocemos: lo que se sabe de $`\theta`$ después de ver los datos.

① Partimos del teorema de Bayes

```math
{\color{green}f(\theta\mid\underline{y})}=\frac{{\color{teal}L(\theta\mid\underline{y})}\;{\color{orange}f(\theta)}}{f(\underline{y})}
```

#### 🟣 Paso 5 (c). Predictiva: una observación nueva

**Qué queremos:** cómo se comportará algo **nuevo**, sin que aparezca el parámetro.

① Partimos de la fórmula (parámetro continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}f(\tilde y\mid \theta)}\;{\color{green}f(\theta\mid\underline{y})}\;d\theta
```

#### 🟣 Paso 6 (d). Cambio de variable

**Qué queremos:** la distribución de $`\tilde w=|\tilde y|+\beta_n`$.

① Partimos de que **no es uno a uno**: $`\tilde y`$ y $`-\tilde y`$ dan el mismo $`\tilde w`$, así que se suman las dos ramas

```math
f(\tilde w\mid\underline{y})=f_{\tilde y}(\tilde w-\beta_n)\cdot|1|+f_{\tilde y}\big(-(\tilde w-\beta_n)\big)\cdot|-1|
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: desviación alrededor de cero. $`\underline{y}=(y_1,\dots,y_n)`$. **Parámetro:** $`\theta>0`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{1}{2\theta}e^{-|y|/\theta}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2 (a). Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\theta\mid\underline{y})}={\color{blue}\frac{1}{2\theta}e^{-|y_1|/\theta}}\cdot{\color{blue}\frac{1}{2\theta}e^{-|y_2|/\theta}}\cdots{\color{blue}\frac{1}{2\theta}e^{-|y_n|/\theta}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=2^{-n}\,\theta^{-n}e^{-\sum|y_i|/\theta}
```

④ Tachamos lo que **no depende de** $`\theta`$ (la constante $`2^{-n}`$), y el = pasa a ∝

```math
{\color{teal}L(\theta\mid\underline{y})}=\cancel{2^{-n}}\,{\color{teal}\theta^{-n}e^{-\sum|y_i|/\theta}}
```

⑤ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto\theta^{-n}e^{-\sum|y_i|/\theta}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos. Solo importa la parte que tiene $`\theta`$.

① Partimos de la gamma inversa completa

```math
{\color{orange}f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\theta^{-(\alpha+1)}e^{-\beta/\theta}}\qquad \theta>0
```

② Tachamos la constante: **no depende de** $`\theta`$

```math
{\color{orange}f(\theta)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;{\color{orange}\theta^{-(\alpha+1)}e^{-\beta/\theta}}
```

③ Queda (al quitar la constante, el = pasa a ∝)

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{-(\alpha+1)}e^{-\beta/\theta}}}
```

#### 🟢 Paso 4 (b). Dist. posterior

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
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}\theta^{-n}e^{-\sum|y_i|/\theta}}\cdot{\color{orange}\theta^{-(\alpha+1)}e^{-\beta/\theta}}
```

④ Juntamos los términos de la misma base (se suman los exponentes)

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{-({\color{orange}\alpha}+{\color{teal}n}+1)}\exp\left\{-\frac{{\color{orange}\beta}+{\color{teal}\sum|y_i|}}{\theta}\right\}
```

⑤ Queda: se compara con la forma de la gamma inversa, $`\theta^{-(a+1)}e^{-b/\theta}`$, y se lee $`a`$ y $`b`$

```math
\boxed{{\color{green}\theta\mid\underline{y}\sim \mathcal{GI}(\alpha_n={\color{orange}\alpha}+{\color{teal}n},\;\beta_n={\color{orange}\beta}+{\color{teal}\textstyle\sum|y_i|})}}
```

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}
```

#### 🟣 Paso 5 (c). Predictiva: una observación nueva

**Qué queremos:** cómo se comportará algo **nuevo**, sin que aparezca el parámetro.

① Partimos de la fórmula (parámetro continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}f(\tilde y\mid \theta)}\;{\color{green}f(\theta\mid\underline{y})}\;d\theta
```

② Reemplazamos: la fundamental de $`\tilde y`$ y la posterior

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}\frac{1}{2\theta}e^{-|\tilde y|/\theta}}\cdot{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}\,d\theta
```

③ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{blue}\tfrac12}\,{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty{\color{blue}\theta^{-1}e^{-|\tilde y|/\theta}}\,{\color{green}\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}\,d\theta
```

④ Juntamos lo que quedó adentro

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{blue}\tfrac12}\,{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\theta^{-(\alpha_n+2)}\,e^{-({\color{blue}|\tilde y|}+{\color{green}\beta_n})/\theta}\,d\theta
```

⑤ La integral: adentro quedó la forma de una gamma inversa, $`\theta^{-(a+1)}e^{-b/\theta}`$, con $`a=\alpha_n+1`$ y $`b=|\tilde y|+\beta_n`$, y se sabe que

```math
\int_0^\infty \theta^{-(a+1)}e^{-b/\theta}\,d\theta=\frac{\Gamma(a)}{b^a}
```

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac12\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+1)}{(|\tilde y|+\beta_n)^{\alpha_n+1}}
```

⑥ Reemplazamos $`\Gamma(\alpha_n+1)=\alpha_n\,\Gamma(\alpha_n)`$

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{\beta_n^{\alpha_n}}{2\Gamma(\alpha_n)}\cdot\frac{\alpha_n\Gamma(\alpha_n)}{(|\tilde y|+\beta_n)^{\alpha_n+1}}
```

⑦ Tachamos lo que está **arriba y abajo** (se simplifica, el = se mantiene)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{\beta_n^{\alpha_n}}{2\cancel{\Gamma(\alpha_n)}}\cdot\frac{\alpha_n\cancel{\Gamma(\alpha_n)}}{(|\tilde y|+\beta_n)^{\alpha_n+1}}
```

⑧ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}}{2(|\tilde y|+\beta_n)^{\alpha_n+1}}}},\quad\tilde y\in\mathbb R
```

#### 🟣 Paso 6 (d). Cambio de variable

**Qué queremos:** la distribución de $`\tilde w=|\tilde y|+\beta_n`$.

① Partimos de que **no es uno a uno**: $`\tilde y`$ y $`-\tilde y`$ dan el mismo $`\tilde w`$, así que se suman las dos ramas

```math
f(\tilde w\mid\underline{y})=f_{\tilde y}(\tilde w-\beta_n)\cdot|1|+f_{\tilde y}\big(-(\tilde w-\beta_n)\big)\cdot|-1|
```

② Reemplazamos: las dos ramas valen lo mismo

```math
f(\tilde w\mid\underline{y})=2\cdot{\color{purple}\frac{\alpha_n\beta_n^{\alpha_n}}{2\,\tilde w^{\alpha_n+1}}}
```

③ Tachamos el 2 con el 2

```math
f(\tilde w\mid\underline{y})=\cancel2\cdot{\color{purple}\frac{\alpha_n\beta_n^{\alpha_n}}{\cancel2\,\tilde w^{\alpha_n+1}}}
```

④ Queda

```math
\boxed{{\color{purple}f(\tilde w\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}}}},\;\tilde w>\beta_n\;\Rightarrow\;{\color{purple}\tilde w\mid\underline{y}\sim\text{Pareto}(\alpha_n,\beta_n)}\;\;\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Verosimilitud

Sin constantes.

- **A)** $`\theta^{-n}e^{-\sum|y_i|/\theta}`$
- **B)** $`\theta^{-n}e^{-|\sum y_i|/\theta}`$
- **C)** $`\theta^{-1}e^{-\sum|y_i|/\theta}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Se suman los valores absolutos.
- **C)** ❌ Son n factores 1/θ.

</details>

#### 🟢 Paso 2. Dist. posterior

Con priori gamma inversa.

- **A)** $`\mathcal{GI}(\alpha+n,\;\beta+\sum y_i)`$
- **B)** $`\mathcal{GI}(\alpha+n,\;\beta+\sum|y_i|)`$
- **C)** $`\mathcal{GI}(\alpha+2n,\;\beta+\sum|y_i|)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta el valor absoluto.
- **B)** ✅ correcta
- **C)** ❌ El 2 es constante; solo importa la potencia de θ.

</details>

#### 🟣 Paso 3. Predictiva

Para una observación.

- **A)** $`\dfrac{\alpha_n\beta_n^{\alpha_n}}{(|\tilde y|+\beta_n)^{\alpha_n+1}}`$
- **B)** $`\dfrac{\alpha_n\beta_n^{\alpha_n}}{2(\tilde y+\beta_n)^{\alpha_n+1}}`$
- **C)** $`\dfrac{\alpha_n\beta_n^{\alpha_n}}{2(|\tilde y|+\beta_n)^{\alpha_n+1}}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta el ½ de la fundamental.
- **B)** ❌ Con ỹ negativo necesitas el valor absoluto.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 4. Cambio de variable

¿Por qué desaparece el ½?

- **A)** Porque el jacobiano vale 2
- **B)** Porque el ½ no depende de θ
- **C)** Porque ỹ y −ỹ dan el mismo w̃ y se suman las dos ramas

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El jacobiano de cada rama vale 1.
- **B)** ❌ Ya es la predictiva: aquí no se puede descartar ninguna constante.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](23-pregunta-10-modelo-de-maxwell.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](25-pregunta-12-modelo-de-rayleigh.md)

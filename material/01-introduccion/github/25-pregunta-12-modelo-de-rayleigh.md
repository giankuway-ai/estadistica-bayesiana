[⬅️ Anterior](24-pregunta-11-modelo-laplace-centrado-en-cero.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](26-pregunta-13-modelo-de-nakagami.md)

# Pregunta 12: modelo de Rayleigh

> **Enunciado**
>
> Suponga que se toma una muestra aleatoria de tamaño $`n`$ desde la distribución:
>
> ```math
> f(y\mid\sigma)=\frac y\sigma\exp\left\{-\frac{y^2}{2\sigma}\right\},\quad y>0
> ```
>
> y que la distribución a priori de $`\sigma`$ es gamma inversa$`(\alpha,\beta)`$.
>
> **a.** Hallar la función de verosimilitud.
>
> **b.** Obtener la distribución posterior.
>
> **c.** Hallar la distribución predictiva posterior para $`\tilde y=\tilde y_i`$.
>
> **d.** Sea $`\tilde w=\frac{\tilde y^2}2+\beta_n`$. Probar que $`\tilde w\mid\underline{y}`$ tiene distribución de Pareto$`(\alpha_n,\beta_n)`$.
>
> **e.** Sea $`\tilde z=\frac{\alpha_n}{2\beta_n}\tilde y^2`$. Probar que $`\tilde z\mid\underline{y}`$ tiene distribución de Fisher$`(2,2\alpha_n)`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental (es la de Rayleigh):** $`y\mid\sigma\sim \text{Weibull}(2,\,\sqrt{2\sigma})`$ · Weibull (forma, escala)

```math
f(y\mid\sigma)=\frac{2}{\sqrt{2\sigma}^{2}}\,y^{2-1}\exp\left\{-\left(\frac{y}{\sqrt{2\sigma}}\right)^{2}\right\},\qquad y>0
```

**A priori:** $`\sigma\sim \mathcal{GI}(\alpha,\,\beta)`$ · Gamma inversa

```math
f(\sigma)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\sigma^{-(\alpha+1)}e^{-\beta/\sigma},\qquad \sigma>0
```

**Posterior:** $`\sigma\mid\underline{y}\sim \mathcal{GI}(\alpha_n,\,\beta_n)`$ · Gamma inversa

```math
f(\sigma\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\sigma^{-(\alpha_n+1)}e^{-\beta_n/\sigma},\qquad \sigma>0
```

**Resultado a probar:** $`\tilde w\mid\underline{y}\sim \text{Pareto}(\alpha_n,\,\beta_n)`$ · Pareto · *no está en la lista de Gelman*

```math
f(\tilde w\mid\underline{y})=\frac{\alpha_n\,\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}},\qquad \tilde w>\beta_n
```

**Resultado a probar:** $`\tilde z\mid\underline{y}\sim F(2,\,2\alpha_n)`$ · Fisher · *no está en la lista de Gelman*

```math
f(\tilde z\mid\underline{y})=\frac{\Gamma\left(\frac{2+2\alpha_n}{2}\right)}{\Gamma\left(\frac{2}{2}\right)\Gamma\left(\frac{2\alpha_n}{2}\right)}\left(\frac{2}{2\alpha_n}\right)^{2/2}\tilde z^{2/2-1}\left(1+\frac{2}{2\alpha_n}\tilde z\right)^{-(2+2\alpha_n)/2},\qquad \tilde z>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2 (a). Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4 (b). Dist. posterior → 🟣 Paso 5 (c). Predictiva: una observación nueva → 🟣 Paso 6 (d). Cambio de variable → 🟣 Paso 7 (e). Segundo cambio de variable

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- La y suelta de la fundamental no depende de σ.
- Compara con la gamma inversa para leer αₙ y βₙ.
- En el cambio de variable, la ỹ del numerador se cancela.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\sigma)=\frac y\sigma e^{-y^2/(2\sigma)}},\qquad y>0
```

#### 🩵 Paso 2 (a). Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\sigma`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\sigma\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \sigma)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\sigma`$ antes de ver los datos. Solo importa la parte que tiene $`\sigma`$.

① Partimos de la gamma inversa completa

```math
{\color{orange}f(\sigma)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\sigma^{-(\alpha+1)}e^{-\beta/\sigma}}\qquad \sigma>0
```

#### 🟢 Paso 4 (b). Dist. posterior

**Qué queremos:** $`{\color{green}f(\sigma\mid\underline{y})}`$, que todavía no conocemos: lo que se sabe de $`\sigma`$ después de ver los datos.

① Partimos del teorema de Bayes

```math
{\color{green}f(\sigma\mid\underline{y})}=\frac{{\color{teal}L(\sigma\mid\underline{y})}\;{\color{orange}f(\sigma)}}{f(\underline{y})}
```

#### 🟣 Paso 5 (c). Predictiva: una observación nueva

**Qué queremos:** cómo se comportará algo **nuevo**, sin que aparezca el parámetro.

① Partimos de la fórmula (parámetro continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}f(\tilde y\mid \sigma)}\;{\color{green}f(\sigma\mid\underline{y})}\;d\sigma
```

#### 🟣 Paso 6 (d). Cambio de variable

**Qué queremos:** la distribución de $`\tilde w`$, una transformación de $`\tilde y`$.

① Partimos de la fórmula del cambio de variable

```math
f(\tilde w\mid\underline{y})={\color{purple}f_{\tilde y}\big(\tilde y(\tilde w)\mid\underline{y}\big)}\left|\frac{d\tilde y}{d\tilde w}\right|
```

#### 🟣 Paso 7 (e). Segundo cambio de variable

**Qué queremos:** la distribución de $`\tilde z`$, una transformación de $`\tilde y`$.

① Partimos de la fórmula del cambio de variable

```math
f(\tilde z\mid\underline{y})={\color{purple}f_{\tilde y}\big(\tilde y(\tilde z)\mid\underline{y}\big)}\left|\frac{d\tilde y}{d\tilde z}\right|
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: magnitud positiva. $`\underline{y}=(y_1,\dots,y_n)`$. **Parámetro:** $`\sigma>0`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\sigma)=\frac y\sigma e^{-y^2/(2\sigma)}},\qquad y>0
```

#### 🩵 Paso 2 (a). Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\sigma`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\sigma\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \sigma)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\sigma\mid\underline{y})}={\color{blue}\frac{y_1}{\sigma}e^{-y_1^2/(2\sigma)}}\cdot{\color{blue}\frac{y_2}{\sigma}e^{-y_2^2/(2\sigma)}}\cdots{\color{blue}\frac{y_n}{\sigma}e^{-y_n^2/(2\sigma)}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\sigma\mid\underline{y})}=\prod y_i\;\sigma^{-n}\,e^{-\sum y_i^2/(2\sigma)}
```

④ Tachamos lo que **no depende de** $`\sigma`$ (los datos sueltos), y el = pasa a ∝

```math
{\color{teal}L(\sigma\mid\underline{y})}=\cancel{\prod y_i}\;{\color{teal}\sigma^{-n}e^{-\sum y_i^2/(2\sigma)}}
```

⑤ Queda

```math
\boxed{{\color{teal}L(\sigma\mid\underline{y})\propto\sigma^{-n}e^{-\sum y_i^2/(2\sigma)}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\sigma`$ antes de ver los datos. Solo importa la parte que tiene $`\sigma`$.

① Partimos de la gamma inversa completa

```math
{\color{orange}f(\sigma)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\sigma^{-(\alpha+1)}e^{-\beta/\sigma}}\qquad \sigma>0
```

② Tachamos la constante: **no depende de** $`\sigma`$

```math
{\color{orange}f(\sigma)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;{\color{orange}\sigma^{-(\alpha+1)}e^{-\beta/\sigma}}
```

③ Queda (al quitar la constante, el = pasa a ∝)

```math
\boxed{{\color{orange}f(\sigma)\propto \sigma^{-(\alpha+1)}e^{-\beta/\sigma}}}
```

#### 🟢 Paso 4 (b). Dist. posterior

**Qué queremos:** $`{\color{green}f(\sigma\mid\underline{y})}`$, que todavía no conocemos: lo que se sabe de $`\sigma`$ después de ver los datos.

① Partimos del teorema de Bayes

```math
{\color{green}f(\sigma\mid\underline{y})}=\frac{{\color{teal}L(\sigma\mid\underline{y})}\;{\color{orange}f(\sigma)}}{f(\underline{y})}
```

② Tachamos el denominador: **no depende de** $`\sigma`$

```math
{\color{green}f(\sigma\mid\underline{y})}=\frac{{\color{teal}L(\sigma\mid\underline{y})}\;{\color{orange}f(\sigma)}}{\cancel{f(\underline{y})}}
```

```math
{\color{green}f(\sigma\mid\underline{y})}\propto{\color{teal}L(\sigma\mid\underline{y})}\cdot{\color{orange}f(\sigma)}
```

③ Reemplazamos con lo que salió de los pasos 2 y 3

```math
{\color{green}f(\sigma\mid\underline{y})}\propto{\color{teal}\sigma^{-n}e^{-\sum y_i^2/(2\sigma)}}\cdot{\color{orange}\sigma^{-(\alpha+1)}e^{-\beta/\sigma}}
```

④ Juntamos los términos de la misma base (se suman los exponentes)

```math
{\color{green}f(\sigma\mid\underline{y})}\propto \sigma^{-({\color{orange}\alpha}+{\color{teal}n}+1)}\exp\left\{-\frac{{\color{orange}\beta}+{\color{teal}\sum y_i^2/2}}{\sigma}\right\}
```

⑤ Queda: se compara con la forma de la gamma inversa, $`\sigma^{-(a+1)}e^{-b/\sigma}`$, y se lee $`a`$ y $`b`$

```math
\boxed{{\color{green}\sigma\mid\underline{y}\sim \mathcal{GI}(\alpha_n={\color{orange}\alpha}+{\color{teal}n},\;\beta_n={\color{orange}\beta}+{\color{teal}\tfrac12\textstyle\sum y_i^2})}}
```

```math
{\color{green}f(\sigma\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\sigma^{-(\alpha_n+1)}e^{-\beta_n/\sigma}}
```

#### 🟣 Paso 5 (c). Predictiva: una observación nueva

**Qué queremos:** cómo se comportará algo **nuevo**, sin que aparezca el parámetro.

① Partimos de la fórmula (parámetro continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}f(\tilde y\mid \sigma)}\;{\color{green}f(\sigma\mid\underline{y})}\;d\sigma
```

② Reemplazamos: la fundamental de $`\tilde y`$ y la posterior

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}\frac{\tilde y}{\sigma}e^{-\tilde y^2/(2\sigma)}}\cdot{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\sigma^{-(\alpha_n+1)}e^{-\beta_n/\sigma}}\,d\sigma
```

③ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{blue}\tilde y}\,{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty{\color{blue}\sigma^{-1}e^{-\tilde y^2/(2\sigma)}}\,{\color{green}\sigma^{-(\alpha_n+1)}e^{-\beta_n/\sigma}}\,d\sigma
```

④ Juntamos lo que quedó adentro

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{blue}\tilde y}\,{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\sigma^{-(\alpha_n+2)}\,e^{-({\color{blue}\tilde y^2/2}+{\color{green}\beta_n})/\sigma}\,d\sigma
```

⑤ La integral: adentro quedó la forma de una gamma inversa, $`\sigma^{-(a+1)}e^{-b/\sigma}`$, con $`a=\alpha_n+1`$ y $`b=\tilde y^2/2+\beta_n`$, y se sabe que

```math
\int_0^\infty \sigma^{-(a+1)}e^{-b/\sigma}\,d\sigma=\frac{\Gamma(a)}{b^a}
```

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\tilde y\,\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+1)}{(\tilde y^2/2+\beta_n)^{\alpha_n+1}}
```

⑥ Reemplazamos $`\Gamma(\alpha_n+1)=\alpha_n\,\Gamma(\alpha_n)`$

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\tilde y\,\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\alpha_n\Gamma(\alpha_n)}{(\tilde y^2/2+\beta_n)^{\alpha_n+1}}
```

⑦ Tachamos lo que está **arriba y abajo** (se simplifica, el = se mantiene)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\tilde y\,\frac{\beta_n^{\alpha_n}}{\cancel{\Gamma(\alpha_n)}}\cdot\frac{\alpha_n\cancel{\Gamma(\alpha_n)}}{(\tilde y^2/2+\beta_n)^{\alpha_n+1}}
```

⑧ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}\tilde y}{(\tilde y^2/2+\beta_n)^{\alpha_n+1}}}},\quad\tilde y>0
```

#### 🟣 Paso 6 (d). Cambio de variable

**Qué queremos:** la distribución de $`\tilde w`$, una transformación de $`\tilde y`$.

① Partimos de la fórmula del cambio de variable

```math
f(\tilde w\mid\underline{y})={\color{purple}f_{\tilde y}\big(\tilde y(\tilde w)\mid\underline{y}\big)}\left|\frac{d\tilde y}{d\tilde w}\right|
```

② Reemplazamos: primero se despeja $`\tilde y`$ y se deriva

```math
\tilde y=\sqrt{2(\tilde w-\beta_n)},\qquad \frac{d\tilde y}{d\tilde w}=\frac1{\tilde y}
```

```math
f(\tilde w\mid\underline{y})={\color{purple}\frac{\alpha_n\beta_n^{\alpha_n}\,\tilde y}{\tilde w^{\alpha_n+1}}}\cdot\frac{1}{\tilde y}
```

③ Tachamos $`\tilde y`$ con $`\tilde y`$

```math
f(\tilde w\mid\underline{y})={\color{purple}\frac{\alpha_n\beta_n^{\alpha_n}\,\cancel{\tilde y}}{\tilde w^{\alpha_n+1}}}\cdot\frac{1}{\cancel{\tilde y}}
```

④ Queda

```math
\boxed{{\color{purple}f(\tilde w\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}}}},\;\tilde w>\beta_n\;\Rightarrow\;{\color{purple}\tilde w\mid\underline{y}\sim\text{Pareto}(\alpha_n,\beta_n)}\;\;\blacksquare
```

#### 🟣 Paso 7 (e). Segundo cambio de variable

**Qué queremos:** la distribución de $`\tilde z`$, una transformación de $`\tilde y`$.

① Partimos de la fórmula del cambio de variable

```math
f(\tilde z\mid\underline{y})={\color{purple}f_{\tilde y}\big(\tilde y(\tilde z)\mid\underline{y}\big)}\left|\frac{d\tilde y}{d\tilde z}\right|
```

② Reemplazamos: primero se despeja $`\tilde y`$ y se deriva

```math
\frac{\tilde y^2}{2}=\frac{\beta_n\tilde z}{\alpha_n},\qquad \frac{d\tilde y}{d\tilde z}=\frac{\beta_n}{\alpha_n\tilde y}
```

```math
f(\tilde z\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}\,\tilde y}{\beta_n^{\alpha_n+1}(1+\tilde z/\alpha_n)^{\alpha_n+1}}\cdot\frac{\beta_n}{\alpha_n\tilde y}
```

③ Tachamos todo lo que está arriba y abajo

```math
f(\tilde z\mid\underline{y})=\frac{\cancel{\alpha_n}\,\cancel{\beta_n^{\alpha_n}}\,\cancel{\tilde y}}{\cancel{\beta_n^{\alpha_n+1}}(1+\tilde z/\alpha_n)^{\alpha_n+1}}\cdot\frac{\cancel{\beta_n}}{\cancel{\alpha_n}\,\cancel{\tilde y}}
```

④ Juntamos

```math
f(\tilde z\mid\underline{y})=\left(1+\frac{2}{2\alpha_n}\tilde z\right)^{-(\alpha_n+1)}
```

⑤ Queda: es la densidad de Fisher del recordatorio

```math
\boxed{\tilde z\mid\underline{y}\sim F(2,\,2\alpha_n)}\qquad\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Verosimilitud

Sin constantes.

- **A)** $`\sigma^{-2n}e^{-\sum y_i^2/(2\sigma)}`$
- **B)** $`\sigma^{-n}e^{-\sum y_i/(2\sigma)}`$
- **C)** $`\sigma^{-n}e^{-\sum y_i^2/(2\sigma)}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Aquí σ va sin cuadrado: cada dato aporta σ a la −1.
- **B)** ❌ En el exponente van los cuadrados.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 2. Dist. posterior

Con priori gamma inversa.

- **A)** $`\mathcal{G}\left(\alpha+n,\;\beta+\tfrac12\sum y_i^2\right)`$
- **B)** $`\mathcal{GI}\left(\alpha+n,\;\beta+\tfrac12\sum y_i^2\right)`$
- **C)** $`\mathcal{GI}\left(\alpha+n,\;\beta+\sum y_i^2\right)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ σ está en el denominador del exponente.
- **B)** ✅ correcta
- **C)** ❌ Falta el ½.

</details>

#### 🟣 Paso 3. Predictiva

Para una observación.

- **A)** $`\dfrac{\alpha_n\beta_n^{\alpha_n}\,\tilde y}{(\tilde y^2/2+\beta_n)^{\alpha_n+1}}`$
- **B)** $`\dfrac{\alpha_n\beta_n^{\alpha_n}}{(\tilde y^2/2+\beta_n)^{\alpha_n+1}}`$
- **C)** $`\dfrac{\alpha_n\beta_n^{\alpha_n}\,\tilde y}{(\tilde y^2+\beta_n)^{\alpha_n+1}}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Falta la ỹ que salió de la integral.
- **C)** ❌ El exponente de la fundamental es y²/(2σ).

</details>

#### 🟣 Paso 4. Primer cambio de variable

Distribución de w̃ = ỹ²/2 + βₙ.

- **A)** $`\mathcal{GI}(\alpha_n,\beta_n)`$
- **B)** $`\text{Pareto}(\alpha_n,\beta_n)`$
- **C)** $`\text{Pareto}(\alpha_n+1,\beta_n)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ No hay exponencial: es una potencia de w̃.
- **B)** ✅ correcta
- **C)** ❌ El denominador es w̃^(a+1), así que a = αₙ.

</details>

#### 🟣 Paso 5. Segundo cambio de variable

Distribución de z̃.

- **A)** $`F(2,\,2\alpha_n)`$
- **B)** $`F(1,\,\alpha_n)`$
- **C)** $`F(2\alpha_n,\,2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Los grados de libertad van duplicados.
- **C)** ❌ El orden está invertido.

</details>

</details>

---

[⬅️ Anterior](24-pregunta-11-modelo-laplace-centrado-en-cero.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](26-pregunta-13-modelo-de-nakagami.md)

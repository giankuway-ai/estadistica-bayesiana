[⬅️ Anterior](20-pregunta-7-weibull-con-discreto.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](22-pregunta-9-modelo-erlang.md)

# Pregunta 8: exponencial con priori gamma inversa

> **Enunciado**
>
> Suponga que $`f(y\mid\theta)=\frac1\theta\exp\left\{-\frac y\theta\right\}`$, para $`y>0`$, y que la distribución a priori de $`\theta`$ es gamma inversa $`(\alpha,\beta)`$.
>
> **a.** Hallar la función de verosimilitud considerando $`n`$ observaciones obtenidas al azar desde la distribución fundamental.
>
> **b.** Obtener la distribución posterior.
>
> **c.** Hallar la distribución predictiva posterior para $`\tilde y=\tilde y_i`$.
>
> **d.** Sea $`\tilde w=\tilde y+\beta_n`$. Probar que $`\tilde w\mid\underline{y}`$ tiene distribución de Pareto$`(\alpha_n,\beta_n)`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental (aquí la tasa es 1/θ):** $`y\mid\theta\sim \mathcal E(\frac{1}{\theta})`$ · Exponencial

```math
f(y\mid\theta)=\frac{1}{\theta}\,e^{-\frac{1}{\theta}\,y},\qquad y>0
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

- La fundamental es una exponencial escrita con la **media** θ.
- En la posterior, junta potencias de θ con potencias de θ y exponenciales con exponenciales.
- En la predictiva, lo que queda dentro de la integral es otra gamma inversa.
- El cambio de variable es solo un desplazamiento.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac1\theta e^{-y/\theta}},\qquad y>0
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

**Qué queremos:** la distribución de $`\tilde w`$, una transformación de $`\tilde y`$.

① Partimos de la fórmula del cambio de variable

```math
f(\tilde w\mid\underline{y})={\color{purple}f_{\tilde y}\big(\tilde y(\tilde w)\mid\underline{y}\big)}\left|\frac{d\tilde y}{d\tilde w}\right|
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: tiempo hasta un evento, $`y>0`$. $`\underline{y}=(y_1,\dots,y_n)`$. **Parámetro:** $`\theta>0`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac1\theta e^{-y/\theta}},\qquad y>0
```

#### 🩵 Paso 2 (a). Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\theta\mid\underline{y})}={\color{blue}\frac1\theta e^{-y_1/\theta}}\cdot{\color{blue}\frac1\theta e^{-y_2/\theta}}\cdots{\color{blue}\frac1\theta e^{-y_n/\theta}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\underbrace{\frac1\theta\cdot\frac1\theta\cdots\frac1\theta}_{n\text{ veces}}\cdot e^{-y_1/\theta-y_2/\theta-\dots-y_n/\theta}
```

④ Tachamos: **nada**, todos los términos dependen del parámetro

⑤ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})=\theta^{-n}e^{-\sum y_i/\theta}}}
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
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}\theta^{-n}e^{-\sum y_i/\theta}}\cdot{\color{orange}\theta^{-(\alpha+1)}e^{-\beta/\theta}}
```

④ Juntamos los términos de la misma base (se suman los exponentes)

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{-{\color{teal}n}-({\color{orange}\alpha}+1)}\,e^{-{\color{teal}\sum y_i}/\theta-{\color{orange}\beta}/\theta}
```

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{-({\color{orange}\alpha}+{\color{teal}n}+1)}\exp\left\{-\frac{{\color{orange}\beta}+{\color{teal}\sum y_i}}{\theta}\right\}
```

⑤ Queda: se compara con la forma de la gamma inversa, $`\theta^{-(a+1)}e^{-b/\theta}`$, y se lee $`a`$ y $`b`$

```math
\boxed{{\color{green}\theta\mid\underline{y}\sim \mathcal{GI}(\alpha_n={\color{orange}\alpha}+{\color{teal}n},\;\beta_n={\color{orange}\beta}+{\color{teal}\textstyle\sum y_i})}}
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
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}\frac1\theta e^{-\tilde y/\theta}}\cdot{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}\,d\theta
```

③ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty{\color{blue}\theta^{-1}e^{-\tilde y/\theta}}\,{\color{green}\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}\,d\theta
```

④ Juntamos lo que quedó adentro

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\theta^{-(\alpha_n+2)}\,e^{-({\color{blue}\tilde y}+{\color{green}\beta_n})/\theta}\,d\theta
```

⑤ La integral: adentro quedó la forma de una gamma inversa, $`\theta^{-(a+1)}e^{-b/\theta}`$, con $`a=\alpha_n+1`$ y $`b=\tilde y+\beta_n`$, y se sabe que

```math
\int_0^\infty \theta^{-(a+1)}e^{-b/\theta}\,d\theta=\frac{\Gamma(a)}{b^a}
```

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+1)}{(\tilde y+\beta_n)^{\alpha_n+1}}
```

⑥ Reemplazamos $`\Gamma(\alpha_n+1)=\alpha_n\,\Gamma(\alpha_n)`$

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\alpha_n\Gamma(\alpha_n)}{(\tilde y+\beta_n)^{\alpha_n+1}}
```

⑦ Tachamos lo que está **arriba y abajo** (se simplifica, el = se mantiene)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{\beta_n^{\alpha_n}}{\cancel{\Gamma(\alpha_n)}}\cdot\frac{\alpha_n\,\cancel{\Gamma(\alpha_n)}}{(\tilde y+\beta_n)^{\alpha_n+1}}
```

⑧ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=\frac{\alpha_n\,\beta_n^{\alpha_n}}{(\tilde y+\beta_n)^{\alpha_n+1}}}},\quad\tilde y>0
```

#### 🟣 Paso 6 (d). Cambio de variable

**Qué queremos:** la distribución de $`\tilde w`$, una transformación de $`\tilde y`$.

① Partimos de la fórmula del cambio de variable

```math
f(\tilde w\mid\underline{y})={\color{purple}f_{\tilde y}\big(\tilde y(\tilde w)\mid\underline{y}\big)}\left|\frac{d\tilde y}{d\tilde w}\right|
```

② Reemplazamos: primero se despeja $`\tilde y`$ y se deriva

```math
\tilde y=\tilde w-\beta_n,\qquad \frac{d\tilde y}{d\tilde w}=1
```

```math
f(\tilde w\mid\underline{y})={\color{purple}\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde w-\beta_n+\beta_n)^{\alpha_n+1}}}\cdot1
```

③ Tachamos lo que se anula o se simplifica

```math
f(\tilde w\mid\underline{y})={\color{purple}\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde w\,\cancel{-\beta_n}\,\cancel{+\beta_n})^{\alpha_n+1}}}
```

④ Queda. Como $`\tilde y>0`$, entonces $`\tilde w>\beta_n`$

```math
\boxed{{\color{purple}f(\tilde w\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}}}},\;\tilde w>\beta_n\;\Rightarrow\;{\color{purple}\tilde w\mid\underline{y}\sim\text{Pareto}(\alpha_n,\beta_n)}\;\;\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Dist. fundamental

¿Cómo se genera una observación?

- **A)** $`f(y\mid\theta)=\theta e^{-\theta y}`$
- **B)** $`f(y\mid\theta)=\dfrac1\theta e^{-\theta y}`$
- **C)** $`f(y\mid\theta)=\dfrac1\theta e^{-y/\theta}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la exponencial con θ como tasa. Aquí θ es la media.
- **B)** ❌ En el exponente va y dividido entre θ.
- **C)** ✅ correcta

</details>

#### 🩵 Paso 2. Verosimilitud

Junta las n observaciones.

- **A)** $`L(\theta\mid\underline{y})=\theta^{-1}e^{-\sum y_i/\theta}`$
- **B)** $`L(\theta\mid\underline{y})=\theta^{-n}e^{-\sum y_i/\theta}`$
- **C)** $`L(\theta\mid\underline{y})=\theta^{-n}e^{-\prod y_i/\theta}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El 1/θ aparece n veces, no una.
- **B)** ✅ correcta
- **C)** ❌ Al multiplicar exponenciales, los exponentes se suman.

</details>

#### 🟠 Paso 3. Dist. a priori

¿Cuál es el núcleo de la priori?

- **A)** $`f(\theta)\propto\theta^{-(\alpha-1)}e^{-\beta/\theta}`$
- **B)** $`f(\theta)\propto\theta^{-(\alpha+1)}e^{-\beta/\theta}`$
- **C)** $`f(\theta)\propto\theta^{\alpha-1}e^{-\beta\theta}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ En la gamma inversa el exponente es −(α+1).
- **B)** ✅ correcta
- **C)** ❌ Ese es el núcleo de la Gamma, y la priori es gamma inversa.

</details>

#### 🟢 Paso 4. Dist. posterior

Multiplica verosimilitud por priori. ¿Qué queda?

- **A)** $`\theta\mid\underline{y}\sim\mathcal{GI}(\alpha+n+1,\;\beta+\sum y_i)`$
- **B)** $`\theta\mid\underline{y}\sim\mathcal{GI}(\alpha+n,\;\beta+\sum y_i)`$
- **C)** $`\theta\mid\underline{y}\sim\mathcal{G}(\alpha+n,\;\beta+\sum y_i)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El +1 ya forma parte de la forma −(a+1): no va dentro de a.
- **B)** ✅ correcta
- **C)** ❌ El núcleo tiene θ en el denominador del exponente: es gamma inversa.

</details>

#### 🟣 Paso 5. Predictiva

Integra la fundamental de ỹ contra la posterior.

- **A)** $`f(\tilde y\mid\underline{y})=\dfrac{\beta_n^{\alpha_n}}{(\tilde y+\beta_n)^{\alpha_n+1}}`$
- **B)** $`f(\tilde y\mid\underline{y})=\dfrac{\alpha_n\beta_n^{\alpha_n}}{(\tilde y+\beta_n)^{\alpha_n+1}}`$
- **C)** $`f(\tilde y\mid\underline{y})=\dfrac{\alpha_n\beta_n^{\alpha_n}}{(\tilde y+\beta_n)^{\alpha_n}}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta el αₙ que sale de Γ(αₙ+1)/Γ(αₙ).
- **B)** ✅ correcta
- **C)** ❌ La integral tiene a = αₙ+1, así que el exponente es αₙ+1.

</details>

#### 🟣 Paso 6. Cambio de variable

Con w̃ = ỹ + βₙ, ¿qué distribución tiene w̃?

- **A)** $`\text{Pareto}(\alpha_n+1,\beta_n),\;\tilde w>\beta_n`$
- **B)** $`\text{Pareto}(\alpha_n,\beta_n),\;\tilde w>0`$
- **C)** $`\text{Pareto}(\alpha_n,\beta_n),\;\tilde w>\beta_n`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ La Pareto(a,b) tiene w^(a+1) en el denominador: a es αₙ.
- **B)** ❌ Como ỹ > 0, w̃ empieza en βₙ.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](20-pregunta-7-weibull-con-discreto.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](22-pregunta-9-modelo-erlang.md)

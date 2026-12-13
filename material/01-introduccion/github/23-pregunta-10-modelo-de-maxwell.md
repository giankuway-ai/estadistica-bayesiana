[⬅️ Anterior](22-pregunta-9-modelo-erlang.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](24-pregunta-11-modelo-laplace-centrado-en-cero.md)

# Pregunta 10: modelo de Maxwell

> **Enunciado**
>
> Suponga que se toma una muestra aleatoria de tamaño $`n`$ desde la distribución de Maxwell:
>
> ```math
> f(y\mid\theta)=\sqrt{\frac2\pi}\,\theta^{3/2}y^2\exp\left\{-\frac\theta2y^2\right\}
> ```
>
> para $`y>0`$ y que la distribución a priori de $`\theta`$ es gamma$`(\alpha,\beta)`$.
>
> **a.** Hallar la función de verosimilitud.
>
> **b.** Obtener la distribución posterior.
>
> **c.** Hallar la distribución predictiva posterior para $`\tilde y=\tilde y_i`$.
>
> **d.** Sea $`\tilde w=\frac{\alpha_n}{3\beta_n}\tilde y^2`$. Probar que $`\tilde w\mid\underline{y}`$ tiene distribución de Fisher$`(3,2\alpha_n)`$. *Ayuda:* considerar que $`\Gamma\left(\frac32\right)=\frac{\sqrt\pi}2`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**A priori:** $`\theta\sim \mathcal G(\alpha,\,\beta)`$ · Gamma

```math
f(\theta)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\,\theta},\qquad \theta>0
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n\,\theta},\qquad \theta>0
```

**Resultado a probar:** $`\tilde w\mid\underline{y}\sim F(3,\,2\alpha_n)`$ · Fisher · *no está en la lista de Gelman*

```math
f(\tilde w\mid\underline{y})=\frac{\Gamma\left(\frac{3+2\alpha_n}{2}\right)}{\Gamma\left(\frac{3}{2}\right)\Gamma\left(\frac{2\alpha_n}{2}\right)}\left(\frac{3}{2\alpha_n}\right)^{3/2}\tilde w^{3/2-1}\left(1+\frac{3}{2\alpha_n}\tilde w\right)^{-(3+2\alpha_n)/2},\qquad \tilde w>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2 (a). Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4 (b). Dist. posterior → 🟣 Paso 5 (c). Predictiva: una observación nueva → 🟣 Paso 6 (d). Cambio de variable

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- En la verosimilitud importa la potencia de θ: cada observación aporta 3/2.
- La priori es Gamma: compara con esa forma.
- Para la F usa la ayuda: Γ(3/2) = √π/2.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\sqrt{\frac2\pi}\,\theta^{3/2}y^2e^{-\theta y^2/2}},\qquad y>0
```

#### 🩵 Paso 2 (a). Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos. Solo importa la parte que tiene $`\theta`$.

① Partimos de la Gamma completa

```math
{\color{orange}f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\theta}}\qquad \theta>0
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

**Variable:** $`y`$: rapidez de una partícula. $`\underline{y}=(y_1,\dots,y_n)`$. **Parámetro:** $`\theta>0`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\sqrt{\frac2\pi}\,\theta^{3/2}y^2e^{-\theta y^2/2}},\qquad y>0
```

#### 🩵 Paso 2 (a). Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\theta\mid\underline{y})}={\color{blue}\sqrt{\tfrac2\pi}\,\theta^{3/2}y_1^2e^{-\theta y_1^2/2}}\cdot{\color{blue}\sqrt{\tfrac2\pi}\,\theta^{3/2}y_2^2e^{-\theta y_2^2/2}}\cdots{\color{blue}\sqrt{\tfrac2\pi}\,\theta^{3/2}y_n^2e^{-\theta y_n^2/2}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\left(\tfrac2\pi\right)^{n/2}\theta^{3n/2}\prod y_i^2\;e^{-\theta\sum y_i^2/2}
```

④ Tachamos lo que **no depende de** $`\theta`$ (la constante y los datos sueltos), y el = pasa a ∝

```math
{\color{teal}L(\theta\mid\underline{y})}=\cancel{\left(\tfrac2\pi\right)^{n/2}}\,{\color{teal}\theta^{3n/2}}\,\cancel{\prod y_i^2}\;{\color{teal}e^{-\theta\sum y_i^2/2}}
```

⑤ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto\theta^{3n/2}e^{-\theta\sum y_i^2/2}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos. Solo importa la parte que tiene $`\theta`$.

① Partimos de la Gamma completa

```math
{\color{orange}f(\theta)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\theta}}\qquad \theta>0
```

② Tachamos la constante: **no depende de** $`\theta`$

```math
{\color{orange}f(\theta)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;{\color{orange}\theta^{\alpha-1}e^{-\beta\theta}}
```

③ Queda (al quitar la constante, el = pasa a ∝)

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{\alpha-1}e^{-\beta\theta}}}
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
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}\theta^{3n/2}e^{-\theta\sum y_i^2/2}}\cdot{\color{orange}\theta^{\alpha-1}e^{-\beta\theta}}
```

④ Juntamos los términos de la misma base (se suman los exponentes)

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{{\color{teal}3n/2}+{\color{orange}\alpha}-1}\,e^{-{\color{teal}\sum y_i^2/2}\,\theta-{\color{orange}\beta}\theta}
```

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{({\color{orange}\alpha}+{\color{teal}3n/2})-1}\,e^{-({\color{orange}\beta}+{\color{teal}\sum y_i^2/2})\theta}
```

⑤ Queda: se compara con la forma de la Gamma, $`\theta^{a-1}e^{-b\theta}`$, y se lee $`a`$ y $`b`$

```math
\boxed{{\color{green}\theta\mid\underline{y}\sim \mathcal G(\alpha_n={\color{orange}\alpha}+{\color{teal}\tfrac{3n}{2}},\;\beta_n={\color{orange}\beta}+{\color{teal}\tfrac12\textstyle\sum y_i^2})}}
```

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}
```

#### 🟣 Paso 5 (c). Predictiva: una observación nueva

**Qué queremos:** cómo se comportará algo **nuevo**, sin que aparezca el parámetro.

① Partimos de la fórmula (parámetro continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}f(\tilde y\mid \theta)}\;{\color{green}f(\theta\mid\underline{y})}\;d\theta
```

② Reemplazamos: la fundamental de $`\tilde y`$ y la posterior

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}\sqrt{\tfrac2\pi}\,\theta^{3/2}\tilde y^2e^{-\theta\tilde y^2/2}}\cdot{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}\,d\theta
```

③ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{blue}\sqrt{\tfrac2\pi}\,\tilde y^2}\,{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty{\color{blue}\theta^{3/2}e^{-\theta\tilde y^2/2}}\,{\color{green}\theta^{\alpha_n-1}e^{-\beta_n\theta}}\,d\theta
```

④ Juntamos lo que quedó adentro

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{blue}\sqrt{\tfrac2\pi}\,\tilde y^2}\,{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\theta^{(\alpha_n+\frac32)-1}\,e^{-({\color{green}\beta_n}+{\color{blue}\tilde y^2/2})\theta}\,d\theta
```

⑤ La integral: adentro quedó la forma de una Gamma, $`\theta^{a-1}e^{-b\theta}`$, con $`a=\alpha_n+\tfrac32`$ y $`b=\beta_n+\tilde y^2/2`$, y se sabe que

```math
\int_0^\infty \theta^{a-1}e^{-b\theta}\,d\theta=\frac{\Gamma(a)}{b^a}
```

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\sqrt{\tfrac2\pi}\,\tilde y^2\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+\frac32)}{(\beta_n+\tilde y^2/2)^{\alpha_n+3/2}}
```

⑥ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=\sqrt{\tfrac2\pi}\,\tilde y^2\frac{\Gamma(\alpha_n+\frac32)}{\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}}{(\beta_n+\tilde y^2/2)^{\alpha_n+3/2}}}},\quad\tilde y>0
```

#### 🟣 Paso 6 (d). Cambio de variable

**Qué queremos:** la distribución de $`\tilde w`$, una transformación de $`\tilde y`$.

① Partimos de la fórmula del cambio de variable

```math
f(\tilde w\mid\underline{y})={\color{purple}f_{\tilde y}\big(\tilde y(\tilde w)\mid\underline{y}\big)}\left|\frac{d\tilde y}{d\tilde w}\right|
```

② Reemplazamos: primero se despeja $`\tilde y`$ y se deriva

```math
\tilde y=\sqrt{3\beta_n\tilde w/\alpha_n},\qquad \frac{d\tilde y}{d\tilde w}=\frac{3\beta_n}{2\alpha_n\tilde y}
```

```math
f(\tilde w\mid\underline{y})=\sqrt{\tfrac2\pi}\,\frac{\Gamma(\alpha_n+\frac32)}{\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}}{\beta_n^{\alpha_n+3/2}\left(1+\frac{3\tilde w}{2\alpha_n}\right)^{\alpha_n+3/2}}\cdot\tilde y^2\,\frac{3\beta_n}{2\alpha_n\tilde y}
```

③ Tachamos lo que está arriba y abajo

```math
f(\tilde w\mid\underline{y})=\sqrt{\tfrac2\pi}\,\frac{\Gamma(\alpha_n+\frac32)}{\Gamma(\alpha_n)}\cdot\frac{\cancel{\beta_n^{\alpha_n}}}{\cancel{\beta_n^{\alpha_n}}\,\beta_n^{3/2}\left(1+\frac{3\tilde w}{2\alpha_n}\right)^{\alpha_n+3/2}}\cdot\tilde y^{\cancel2}\,\frac{3\beta_n}{2\alpha_n\cancel{\tilde y}}
```

④ Juntamos

```math
f(\tilde w\mid\underline{y})=\frac{1}{\sqrt{2\pi}}\,\frac{\Gamma(\alpha_n+\frac32)}{\Gamma(\alpha_n)}\left(\frac{3}{\alpha_n}\right)^{3/2}\tilde w^{1/2}\left(1+\frac{3\tilde w}{2\alpha_n}\right)^{-(\alpha_n+3/2)}
```

⑤ Juntamos

```math
f(\tilde w\mid\underline{y})=\frac{\Gamma(\alpha_n+\frac32)}{\Gamma(\frac32)\Gamma(\alpha_n)}\left(\frac{3}{2\alpha_n}\right)^{3/2}\tilde w^{1/2}\left(1+\frac{3\tilde w}{2\alpha_n}\right)^{-(\alpha_n+3/2)}\qquad\text{usando }\Gamma(\tfrac32)=\tfrac{\sqrt\pi}{2}
```

⑥ Queda: es la densidad de Fisher del recordatorio

```math
\boxed{\tilde w\mid\underline{y}\sim F(3,\,2\alpha_n)}\qquad\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Verosimilitud

Sin constantes.

- **A)** $`\theta^{3n/2}e^{-\theta(\sum y_i)^2/2}`$
- **B)** $`\theta^{3n/2}e^{-\theta\sum y_i^2/2}`$
- **C)** $`\theta^{3/2}e^{-\theta\sum y_i^2/2}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Se suman los cuadrados, no se eleva la suma.
- **B)** ✅ correcta
- **C)** ❌ Cada observación aporta θ elevado a 3/2.

</details>

#### 🟢 Paso 2. Dist. posterior

Con priori Gamma(α, β).

- **A)** $`\mathcal{GI}\left(\alpha+\tfrac{3n}2,\;\beta+\tfrac12\sum y_i^2\right)`$
- **B)** $`\mathcal G\left(\alpha+\tfrac{3n}2,\;\beta+\sum y_i^2\right)`$
- **C)** $`\mathcal G\left(\alpha+\tfrac{3n}2,\;\beta+\tfrac12\sum y_i^2\right)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ θ multiplica en el exponente: es Gamma.
- **B)** ❌ Falta el ½.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 3. Predictiva

¿Qué exponente queda en el denominador (βₙ + ỹ²/2)?

- **A)** $`\alpha_n+\tfrac32`$
- **B)** $`\alpha_n+1`$
- **C)** $`\alpha_n`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ La fundamental aporta θ elevado a 3/2.
- **C)** ❌ La integral suma lo que aporta la fundamental.

</details>

#### 🟣 Paso 4. Cambio de variable

Distribución de w̃.

- **A)** $`F(2,\,2\alpha_n)`$
- **B)** $`F(3,\,\alpha_n)`$
- **C)** $`F(3,\,2\alpha_n)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El primer grado de libertad viene del 3/2: es 3.
- **B)** ❌ El segundo es 2αₙ.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](22-pregunta-9-modelo-erlang.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](24-pregunta-11-modelo-laplace-centrado-en-cero.md)

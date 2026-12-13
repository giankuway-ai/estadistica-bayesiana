[⬅️ Anterior](28-pregunta-15-binomial-con-tamanos-distintos.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](30-pregunta-17-uniforme-con-priori-pareto.md)

# Pregunta 16: normal con media conocida

> **Enunciado**
>
> Suponga que $`\underline{y}=(y_1,\dots,y_n)`$ es una muestra aleatoria de la distribución normal$`(\theta,\sigma^2)`$, donde $`\theta`$ es un valor conocido, y que $`\sigma^2\sim\mathcal{GI}(\alpha,\beta)`$.
>
> **a.** Probar que la distribución posterior es $`\mathcal{GI}\left(\alpha_n=\frac n2+\alpha,\;\beta_n=\beta+\frac12\sum_{i=1}^n(y_i-\theta)^2\right)`$.
>
> **b.** Probar que la distribución predictiva posterior para $`\tilde y=\tilde y_i`$ es $`\mathcal T_{2\alpha_n}\left(\theta,\frac{\beta_n}{\alpha_n}\right)`$.
>
> **c.** Probar que la distribución predictiva posterior para $`\tilde y=\sum_{i=1}^m\tilde y_i`$ es $`\mathcal T_{2\alpha_n}\left(m\theta,\frac{m\beta_n}{\alpha_n}\right)`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\sigma^2\sim \mathcal N(\theta,\,\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\,\sigma^2}}\exp\left\{-\frac{(y-\theta)^2}{2\,\sigma^2}\right\},\qquad y\in\mathbb R
```

**A priori:** $`\sigma^2\sim \mathcal{GI}(\alpha,\,\beta)`$ · Gamma inversa

```math
f(\sigma^2)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\left(\sigma^2\right)^{-(\alpha+1)}e^{-\beta/\sigma^2},\qquad \sigma^2>0
```

**Posterior:** $`\sigma^2\mid\underline{y}\sim \mathcal{GI}(\alpha_n,\,\beta_n)`$ · Gamma inversa

```math
f(\sigma^2\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\left(\sigma^2\right)^{-(\alpha_n+1)}e^{-\beta_n/\sigma^2},\qquad \sigma^2>0
```

**Resultado a probar:** $`\tilde y\mid\underline{y}\sim \mathcal T_{2\alpha_n}(\theta,\,\beta_n/\alpha_n)`$ · t de Student (el último parámetro es la escala al cuadrado)

```math
f(\tilde y\mid\underline{y})=\frac{\Gamma\left(\frac{2\alpha_n+1}{2}\right)}{\Gamma\left(\frac{2\alpha_n}{2}\right)\sqrt{2\alpha_n\pi}\;\sqrt{\beta_n/\alpha_n}}\left(1+\frac{1}{2\alpha_n}\left(\frac{\tilde y-\theta}{\sqrt{\beta_n/\alpha_n}}\right)^2\right)^{-(2\alpha_n+1)/2},\qquad \tilde y\in\mathbb R
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2. Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4 (a). Dist. posterior → 🟣 Paso 5 (b). Predictiva: una observación nueva → 🟣 Paso 6 (c). Predictiva: la suma de m observaciones

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- El parámetro es σ², no θ: trátalo como una sola variable.
- La priori es gamma inversa; lee αₙ y βₙ en los exponentes.
- Para la t, al final hay que sacar βₙ del paréntesis.
- Para la suma cambia la media y la varianza de la fundamental.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}e^{-(y-\theta)^2/(2\sigma^2)}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\sigma^2`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\sigma^2\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \sigma^2)}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\sigma^2`$ antes de ver los datos. Solo importa la parte que tiene $`\sigma^2`$.

① Partimos de la gamma inversa completa

```math
{\color{orange}f(\sigma^2)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,(\sigma^2)^{-(\alpha+1)}e^{-\beta/\sigma^2}}\qquad \sigma^2>0
```

#### 🟢 Paso 4 (a). Dist. posterior

**Qué queremos:** $`{\color{green}f(\sigma^2\mid\underline{y})}`$, que todavía no conocemos: lo que se sabe de $`\sigma^2`$ después de ver los datos.

① Partimos del teorema de Bayes

```math
{\color{green}f(\sigma^2\mid\underline{y})}=\frac{{\color{teal}L(\sigma^2\mid\underline{y})}\;{\color{orange}f(\sigma^2)}}{f(\underline{y})}
```

#### 🟣 Paso 5 (b). Predictiva: una observación nueva

**Qué queremos:** cómo se comportará algo **nuevo**, sin que aparezca el parámetro.

① Partimos de la fórmula (parámetro continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}f(\tilde y\mid \sigma^2)}\;{\color{green}f(\sigma^2\mid\underline{y})}\;d\sigma^2
```

#### 🟣 Paso 6 (c). Predictiva: la suma de m observaciones

**Qué queremos:** la distribución de $`\tilde y=\sum_{i=1}^m\tilde y_i`$. **Cambia la fundamental**.

① Partimos de la fundamental de la suma: se suman las medias y las varianzas

```math
{\color{blue}\tilde y\mid\sigma^2\sim\mathcal N(m\theta,\;m\sigma^2)}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: medición. $`\underline{y}=(y_1,\dots,y_n)`$. **Parámetro:** $`\sigma^2>0`$, con la media $`\theta`$ conocida

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}e^{-(y-\theta)^2/(2\sigma^2)}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\sigma^2`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\sigma^2\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \sigma^2)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\sigma^2\mid\underline{y})}={\color{blue}(2\pi\sigma^2)^{-1/2}e^{-(y_1-\theta)^2/(2\sigma^2)}}\cdot{\color{blue}(2\pi\sigma^2)^{-1/2}e^{-(y_2-\theta)^2/(2\sigma^2)}}\cdots{\color{blue}(2\pi\sigma^2)^{-1/2}e^{-(y_n-\theta)^2/(2\sigma^2)}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\sigma^2\mid\underline{y})}=(2\pi)^{-n/2}(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}
```

④ Tachamos lo que **no depende de** $`\sigma^2`$ (la constante $`(2\pi)^{-n/2}`$), y el = pasa a ∝

```math
{\color{teal}L(\sigma^2\mid\underline{y})}=\cancel{(2\pi)^{-n/2}}\,{\color{teal}(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}}
```

⑤ Queda

```math
\boxed{{\color{teal}L(\sigma^2\mid\underline{y})\propto(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\sigma^2`$ antes de ver los datos. Solo importa la parte que tiene $`\sigma^2`$.

① Partimos de la gamma inversa completa

```math
{\color{orange}f(\sigma^2)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,(\sigma^2)^{-(\alpha+1)}e^{-\beta/\sigma^2}}\qquad \sigma^2>0
```

② Tachamos la constante: **no depende de** $`\sigma^2`$

```math
{\color{orange}f(\sigma^2)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;{\color{orange}(\sigma^2)^{-(\alpha+1)}e^{-\beta/\sigma^2}}
```

③ Queda (al quitar la constante, el = pasa a ∝)

```math
\boxed{{\color{orange}f(\sigma^2)\propto (\sigma^2)^{-(\alpha+1)}e^{-\beta/\sigma^2}}}
```

#### 🟢 Paso 4 (a). Dist. posterior

**Qué queremos:** $`{\color{green}f(\sigma^2\mid\underline{y})}`$, que todavía no conocemos: lo que se sabe de $`\sigma^2`$ después de ver los datos.

① Partimos del teorema de Bayes

```math
{\color{green}f(\sigma^2\mid\underline{y})}=\frac{{\color{teal}L(\sigma^2\mid\underline{y})}\;{\color{orange}f(\sigma^2)}}{f(\underline{y})}
```

② Tachamos el denominador: **no depende de** $`\sigma^2`$

```math
{\color{green}f(\sigma^2\mid\underline{y})}=\frac{{\color{teal}L(\sigma^2\mid\underline{y})}\;{\color{orange}f(\sigma^2)}}{\cancel{f(\underline{y})}}
```

```math
{\color{green}f(\sigma^2\mid\underline{y})}\propto{\color{teal}L(\sigma^2\mid\underline{y})}\cdot{\color{orange}f(\sigma^2)}
```

③ Reemplazamos con lo que salió de los pasos 2 y 3

```math
{\color{green}f(\sigma^2\mid\underline{y})}\propto{\color{teal}(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}}\cdot{\color{orange}(\sigma^2)^{-(\alpha+1)}e^{-\beta/\sigma^2}}
```

④ Juntamos los términos de la misma base (se suman los exponentes)

```math
{\color{green}f(\sigma^2\mid\underline{y})}\propto (\sigma^2)^{-({\color{orange}\alpha}+{\color{teal}n/2}+1)}\exp\left\{-\frac{{\color{orange}\beta}+{\color{teal}\frac12\sum(y_i-\theta)^2}}{\sigma^2}\right\}
```

⑤ Queda: se compara con la forma de la gamma inversa, $`(\sigma^2)^{-(a+1)}e^{-b/(\sigma^2)}`$, y se lee $`a`$ y $`b`$

```math
\boxed{{\color{green}\sigma^2\mid\underline{y}\sim \mathcal{GI}(\alpha_n={\color{orange}\alpha}+{\color{teal}\tfrac n2},\;\beta_n={\color{orange}\beta}+{\color{teal}\tfrac12\textstyle\sum(y_i-\theta)^2})}}
```

```math
{\color{green}f(\sigma^2\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}(\sigma^2)^{-(\alpha_n+1)}e^{-\beta_n/\sigma^2}}
```

#### 🟣 Paso 5 (b). Predictiva: una observación nueva

**Qué queremos:** cómo se comportará algo **nuevo**, sin que aparezca el parámetro.

① Partimos de la fórmula (parámetro continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}f(\tilde y\mid \sigma^2)}\;{\color{green}f(\sigma^2\mid\underline{y})}\;d\sigma^2
```

② Reemplazamos: la fundamental de $`\tilde y`$ y la posterior

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}\frac{1}{\sqrt{2\pi\sigma^2}}e^{-(\tilde y-\theta)^2/(2\sigma^2)}}\cdot{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}(\sigma^2)^{-(\alpha_n+1)}e^{-\beta_n/\sigma^2}}\,d\sigma^2
```

③ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{blue}\frac{1}{\sqrt{2\pi}}}\,{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty{\color{blue}(\sigma^2)^{-1/2}e^{-(\tilde y-\theta)^2/(2\sigma^2)}}\,{\color{green}(\sigma^2)^{-(\alpha_n+1)}e^{-\beta_n/\sigma^2}}\,d\sigma^2
```

④ Juntamos lo que quedó adentro

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{blue}\frac{1}{\sqrt{2\pi}}}\,{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty(\sigma^2)^{-(\alpha_n+\frac12+1)}\exp\left\{-\frac{{\color{green}\beta_n}+{\color{blue}(\tilde y-\theta)^2/2}}{\sigma^2}\right\}\,d\sigma^2
```

⑤ La integral: adentro quedó la forma de una gamma inversa, $`(\sigma^2)^{-(a+1)}e^{-b/(\sigma^2)}`$, con $`a=\alpha_n+\tfrac12`$ y $`b=\beta_n+(\tilde y-\theta)^2/2`$, y se sabe que

```math
\int_0^\infty (\sigma^2)^{-(a+1)}e^{-b/(\sigma^2)}\,d(\sigma^2)=\frac{\Gamma(a)}{b^a}
```

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{1}{\sqrt{2\pi}}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+\frac12)}{(\beta_n+(\tilde y-\theta)^2/2)^{\alpha_n+1/2}}
```

⑥ Para darle forma de $`t`$, llamamos $`\nu=2\alpha_n`$ y $`s^2=\beta_n/\alpha_n`$ (así $`\beta_n=\nu s^2/2`$) y sacamos $`\beta_n`$ del paréntesis

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{\Gamma(\frac{\nu+1}{2})}{\sqrt{2\pi}\,\Gamma(\frac\nu2)}\cdot\frac{\beta_n^{\nu/2}}{\beta_n^{(\nu+1)/2}}\left(1+\frac{(\tilde y-\theta)^2}{\nu s^2}\right)^{-(\nu+1)/2}
```

⑦ Tachamos la potencia de $`\beta_n`$ repetida

```math
\frac{\cancel{\beta_n^{\nu/2}}}{\cancel{\beta_n^{\nu/2}}\,\beta_n^{1/2}}=\frac{1}{\sqrt{\beta_n}}=\frac{\sqrt2}{\sqrt\nu\,s}
```

⑧ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=\frac{\Gamma(\frac{\nu+1}{2})}{\Gamma(\frac\nu2)\sqrt{\nu\pi}\,s}\left(1+\frac{(\tilde y-\theta)^2}{\nu s^2}\right)^{-(\nu+1)/2}}}
```

```math
\boxed{{\color{purple}\tilde y\mid\underline{y}\sim\mathcal T_{2\alpha_n}\left(\theta,\;\frac{\beta_n}{\alpha_n}\right)}}\qquad\blacksquare
```

#### 🟣 Paso 6 (c). Predictiva: la suma de m observaciones

**Qué queremos:** la distribución de $`\tilde y=\sum_{i=1}^m\tilde y_i`$. **Cambia la fundamental**.

① Partimos de la fundamental de la suma: se suman las medias y las varianzas

```math
{\color{blue}\tilde y\mid\sigma^2\sim\mathcal N(m\theta,\;m\sigma^2)}
```

② Reemplazamos en la misma integral, con media $`m\theta`$ y varianza $`m\sigma^2`$

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}\frac{e^{-(\tilde y-m\theta)^2/(2m\sigma^2)}}{\sqrt{2\pi m\sigma^2}}}\,{\color{green}f(\sigma^2\mid\underline{y})}\,d\sigma^2
```

③ Los mismos pasos 3 a 5 dan la $`t`$ con $`\theta\to m\theta`$ y $`s^2\to ms^2`$

```math
\boxed{{\color{purple}\tilde y\mid\underline{y}\sim\mathcal T_{2\alpha_n}\left(m\theta,\;\frac{m\beta_n}{\alpha_n}\right)}}\qquad\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Verosimilitud

Sin constantes.

- **A)** $`(\sigma^2)^{-n}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}`$
- **B)** $`(\sigma^2)^{-n/2}e^{-(\sum y_i-\theta)^2/(2\sigma^2)}`$
- **C)** $`(\sigma^2)^{-n/2}e^{-\sum(y_i-\theta)^2/(2\sigma^2)}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Cada dato aporta σ² a la −½.
- **B)** ❌ Se suman los cuadrados de cada diferencia.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 2. Dist. posterior

Con priori gamma inversa.

- **A)** $`\mathcal{GI}\left(\alpha+n,\;\beta+\tfrac12\sum(y_i-\theta)^2\right)`$
- **B)** $`\mathcal{GI}\left(\alpha+\tfrac n2,\;\beta+\tfrac12\sum(y_i-\theta)^2\right)`$
- **C)** $`\mathcal{GI}\left(\alpha+\tfrac n2,\;\beta+\sum(y_i-\theta)^2\right)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ El primer parámetro suma n/2.
- **B)** ✅ correcta
- **C)** ❌ Falta el ½.

</details>

#### 🟣 Paso 3. Predictiva de una observación

¿Qué distribución queda?

- **A)** $`\mathcal N\left(\theta,\;\beta_n/\alpha_n\right)`$
- **B)** $`\mathcal T_{\alpha_n}\left(\theta,\;\beta_n\right)`$
- **C)** $`\mathcal T_{2\alpha_n}\left(\theta,\;\beta_n/\alpha_n\right)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Al integrar la varianza las colas se hacen más pesadas.
- **B)** ❌ Los grados de libertad son 2αₙ y la escala βₙ/αₙ.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 4. Predictiva de la suma

Para m observaciones.

- **A)** $`\mathcal T_{2\alpha_n}\left(m\theta,\;m\beta_n/\alpha_n\right)`$
- **B)** $`\mathcal T_{2\alpha_n}\left(m\theta,\;m^2\beta_n/\alpha_n\right)`$
- **C)** $`\mathcal T_{2m\alpha_n}\left(m\theta,\;\beta_n/\alpha_n\right)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Las varianzas de datos independientes se suman: m, no m².
- **C)** ❌ Los grados de libertad dependen de la posterior, que no cambia.

</details>

</details>

---

[⬅️ Anterior](28-pregunta-15-binomial-con-tamanos-distintos.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](30-pregunta-17-uniforme-con-priori-pareto.md)

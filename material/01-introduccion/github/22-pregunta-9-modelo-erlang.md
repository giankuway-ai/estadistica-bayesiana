[⬅️ Anterior](21-pregunta-8-exponencial-con-priori-gamma-inversa.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](23-pregunta-10-modelo-de-maxwell.md)

# Pregunta 9: modelo Erlang

> **Enunciado**
>
> Sea la distribución de Erlang definida por:
>
> ```math
> f(y\mid\theta)=\theta\exp\{-\theta y\}\frac{(\theta y)^{k-1}}{(k-1)!}
> ```
>
> para $`y>0`$ y $`k`$ conocido. Suponga que la distribución a priori de $`\theta`$ es gamma$`(\alpha,\beta)`$.
>
> **a.** Hallar la función de verosimilitud considerando $`n`$ observaciones obtenidas al azar desde la distribución fundamental.
>
> **b.** Obtener la distribución posterior.
>
> **c.** Hallar la distribución predictiva posterior para $`\tilde y=\tilde y_i`$.
>
> **d.** Sea $`\tilde w=\frac{\alpha_n}{k\beta_n}\tilde y`$. Probar que $`\tilde w\mid\underline{y}`$ tiene distribución de Fisher$`(2k,2\alpha_n)`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental (Erlang es una Gamma con forma entera):** $`y\mid\theta\sim \mathcal G(k,\,\theta)`$ · Gamma

```math
f(y\mid\theta)=\frac{\theta^{k}}{\Gamma(k)}\,y^{k-1}e^{-\theta\,y},\qquad y>0
```

**A priori:** $`\theta\sim \mathcal G(\alpha,\,\beta)`$ · Gamma

```math
f(\theta)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\,\theta},\qquad \theta>0
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n\,\theta},\qquad \theta>0
```

**Resultado a probar:** $`\tilde w\mid\underline{y}\sim F(2k,\,2\alpha_n)`$ · Fisher · *no está en la lista de Gelman*

```math
f(\tilde w\mid\underline{y})=\frac{\Gamma\left(\frac{2k+2\alpha_n}{2}\right)}{\Gamma\left(\frac{2k}{2}\right)\Gamma\left(\frac{2\alpha_n}{2}\right)}\left(\frac{2k}{2\alpha_n}\right)^{2k/2}\tilde w^{2k/2-1}\left(1+\frac{2k}{2\alpha_n}\tilde w\right)^{-(2k+2\alpha_n)/2},\qquad \tilde w>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2 (a). Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4 (b). Dist. posterior → 🟣 Paso 5 (c). Predictiva: una observación nueva → 🟣 Paso 6 (d). Cambio de variable

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Como k es conocido, los factoriales y las potencias de y no dependen de θ.
- La posterior es de la misma familia que la priori.
- En la predictiva, busca un núcleo Gamma dentro de la integral.
- En el apartado d, los βₙ deben desaparecer.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{\theta^k y^{k-1}e^{-\theta y}}{(k-1)!}},\qquad y>0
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

**Variable:** $`y`$: tiempo hasta el evento número $`k`$. $`\underline{y}=(y_1,\dots,y_n)`$. **Parámetro:** $`\theta>0`$, con $`k`$ conocido

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{\theta^k y^{k-1}e^{-\theta y}}{(k-1)!}},\qquad y>0
```

#### 🩵 Paso 2 (a). Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\theta\mid\underline{y})}={\color{blue}\frac{\theta^k y_1^{k-1}e^{-\theta y_1}}{(k-1)!}}\cdot{\color{blue}\frac{\theta^k y_2^{k-1}e^{-\theta y_2}}{(k-1)!}}\cdots{\color{blue}\frac{\theta^k y_n^{k-1}e^{-\theta y_n}}{(k-1)!}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\frac{\theta^{nk}\left(\prod y_i\right)^{k-1}e^{-\theta\sum y_i}}{[(k-1)!]^n}
```

④ Tachamos lo que **no depende de** $`\theta`$ (los datos y factoriales), y el = pasa a ∝

```math
{\color{teal}L(\theta\mid\underline{y})}=\frac{{\color{teal}\theta^{nk}}\,\cancel{\left(\prod y_i\right)^{k-1}}\,{\color{teal}e^{-\theta\sum y_i}}}{\cancel{[(k-1)!]^n}}
```

⑤ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto\theta^{nk}e^{-\theta\sum y_i}}}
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
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}\theta^{nk}e^{-\theta\sum y_i}}\cdot{\color{orange}\theta^{\alpha-1}e^{-\beta\theta}}
```

④ Juntamos los términos de la misma base (se suman los exponentes)

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{{\color{teal}nk}+{\color{orange}\alpha}-1}\,e^{-{\color{teal}\sum y_i}\,\theta-{\color{orange}\beta}\theta}
```

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{({\color{orange}\alpha}+{\color{teal}nk})-1}\,e^{-({\color{orange}\beta}+{\color{teal}\sum y_i})\theta}
```

⑤ Queda: se compara con la forma de la Gamma, $`\theta^{a-1}e^{-b\theta}`$, y se lee $`a`$ y $`b`$

```math
\boxed{{\color{green}\theta\mid\underline{y}\sim \mathcal G(\alpha_n={\color{orange}\alpha}+{\color{teal}nk},\;\beta_n={\color{orange}\beta}+{\color{teal}\textstyle\sum y_i})}}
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
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}\frac{\theta^k\tilde y^{k-1}e^{-\theta\tilde y}}{\Gamma(k)}}\cdot{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}\,d\theta
```

③ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{{\color{blue}\tilde y^{k-1}}}{{\color{blue}\Gamma(k)}}\cdot{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty{\color{blue}\theta^{k}e^{-\theta\tilde y}}\,{\color{green}\theta^{\alpha_n-1}e^{-\beta_n\theta}}\,d\theta
```

④ Juntamos lo que quedó adentro

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{{\color{blue}\tilde y^{k-1}}}{{\color{blue}\Gamma(k)}}\cdot{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\theta^{(\alpha_n+k)-1}\,e^{-({\color{blue}\tilde y}+{\color{green}\beta_n})\theta}\,d\theta
```

⑤ La integral: adentro quedó la forma de una Gamma, $`\theta^{a-1}e^{-b\theta}`$, con $`a=\alpha_n+k`$ y $`b=\tilde y+\beta_n`$, y se sabe que

```math
\int_0^\infty \theta^{a-1}e^{-b\theta}\,d\theta=\frac{\Gamma(a)}{b^a}
```

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{\tilde y^{k-1}\beta_n^{\alpha_n}}{\Gamma(k)\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+k)}{(\tilde y+\beta_n)^{\alpha_n+k}}
```

⑥ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=\frac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\tilde y^{k-1}}{(\tilde y+\beta_n)^{\alpha_n+k}}}},\quad\tilde y>0
```

#### 🟣 Paso 6 (d). Cambio de variable

**Qué queremos:** la distribución de $`\tilde w`$, una transformación de $`\tilde y`$.

① Partimos de la fórmula del cambio de variable

```math
f(\tilde w\mid\underline{y})={\color{purple}f_{\tilde y}\big(\tilde y(\tilde w)\mid\underline{y}\big)}\left|\frac{d\tilde y}{d\tilde w}\right|
```

② Reemplazamos: primero se despeja $`\tilde y`$ y se deriva

```math
\tilde y=\frac{k\beta_n}{\alpha_n}\tilde w,\qquad \frac{d\tilde y}{d\tilde w}=\frac{k\beta_n}{\alpha_n}
```

```math
f(\tilde w\mid\underline{y})=\frac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\left(\frac{k\beta_n}{\alpha_n}\tilde w\right)^{k-1}}{\beta_n^{\alpha_n+k}\left(1+\frac{k}{\alpha_n}\tilde w\right)^{\alpha_n+k}}\cdot\frac{k\beta_n}{\alpha_n}
```

③ Tachamos las potencias de $`\beta_n`$ que están arriba y abajo

```math
f(\tilde w\mid\underline{y})=\frac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\cdot\frac{\cancel{\beta_n^{\alpha_n}}\,\cancel{\beta_n^{k-1}}\left(\frac{k}{\alpha_n}\right)^{k-1}\tilde w^{k-1}}{\cancel{\beta_n^{\alpha_n+k}}\left(1+\frac{k}{\alpha_n}\tilde w\right)^{\alpha_n+k}}\cdot\frac{k\,\cancel{\beta_n}}{\alpha_n}
```

④ Juntamos

```math
f(\tilde w\mid\underline{y})=\frac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\left(\frac{2k}{2\alpha_n}\right)^{k}\tilde w^{k-1}\left(1+\frac{2k}{2\alpha_n}\tilde w\right)^{-(\alpha_n+k)}
```

⑤ Queda: es la densidad de Fisher del recordatorio

```math
\boxed{\tilde w\mid\underline{y}\sim F(2k,\,2\alpha_n)}\qquad\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Verosimilitud

Sin constantes.

- **A)** $`\theta^{k}e^{-n\theta\sum y_i}`$
- **B)** $`\theta^{n}e^{-\theta\sum y_i}`$
- **C)** $`\theta^{nk}e^{-\theta\sum y_i}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Son n observaciones, y la suma ya las recoge.
- **B)** ❌ Cada observación aporta θ elevado a k.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 2. Dist. posterior

Con priori Gamma(α, β).

- **A)** $`\mathcal G(\alpha+n,\;\beta+\sum y_i)`$
- **B)** $`\mathcal G(\alpha+nk,\;\beta+n)`$
- **C)** $`\mathcal G(\alpha+nk,\;\beta+\sum y_i)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta la k.
- **B)** ❌ Junto a θ quedó la suma de los datos.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 3. Predictiva

Después de integrar.

- **A)** $`\dfrac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\dfrac{\beta_n^{\alpha_n}\tilde y^{k-1}}{(\tilde y+\beta_n)^{\alpha_n}}`$
- **B)** $`\dfrac{\Gamma(\alpha_n+k)}{\Gamma(k)\Gamma(\alpha_n)}\dfrac{\beta_n^{\alpha_n}\tilde y^{k-1}}{(\tilde y+\beta_n)^{\alpha_n+k}}`$
- **C)** $`\dfrac{\Gamma(\alpha_n+k)}{\Gamma(\alpha_n)}\dfrac{\beta_n^{\alpha_n}}{(\tilde y+\beta_n)^{\alpha_n+k}}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ La integral tiene a = αₙ + k.
- **B)** ✅ correcta
- **C)** ❌ Lo que no tenía θ sale de la integral: no se pierde.

</details>

#### 🟣 Paso 4. Cambio de variable

Distribución de w̃.

- **A)** $`F(2k,\,2\alpha_n)`$
- **B)** $`F(2\alpha_n,\,2k)`$
- **C)** $`F(k,\,\alpha_n)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ El orden es (numerador, denominador): primero 2k.
- **C)** ❌ Los grados de libertad van duplicados.

</details>

</details>

---

[⬅️ Anterior](21-pregunta-8-exponencial-con-priori-gamma-inversa.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](23-pregunta-10-modelo-de-maxwell.md)

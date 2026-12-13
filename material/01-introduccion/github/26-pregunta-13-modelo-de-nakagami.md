[⬅️ Anterior](25-pregunta-12-modelo-de-rayleigh.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](27-pregunta-14-poisson-con-exposicion.md)

# Pregunta 13: modelo de Nakagami

> **Enunciado**
>
> Sea la distribución de Nakagami definida por:
>
> ```math
> f(y\mid\theta)=\frac{2m^m}{\Gamma(m)\theta^m}y^{2m-1}\exp\left\{-\frac{my^2}\theta\right\}
> ```
>
> para $`y>0`$, $`\theta>0`$ y $`m>1/2`$ es conocido. Suponga que la distribución a priori de $`\theta`$ es gamma inversa$`(\alpha,\beta)`$.
>
> **a.** Hallar la función de verosimilitud considerando $`n`$ observaciones obtenidas al azar desde la distribución fundamental.
>
> **b.** Obtener la distribución posterior.
>
> **c.** Hallar la distribución predictiva posterior para $`\tilde y=\tilde y_i`$.
>
> **d.** Sea $`\tilde w=\frac{\alpha_n}{\beta_n}\tilde y^2`$. Probar que $`\tilde w\mid\underline{y}`$ tiene distribución de Fisher$`(2m,2\alpha_n)`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**A priori:** $`\theta\sim \mathcal{GI}(\alpha,\,\beta)`$ · Gamma inversa

```math
f(\theta)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\theta^{-(\alpha+1)}e^{-\beta/\theta},\qquad \theta>0
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal{GI}(\alpha_n,\,\beta_n)`$ · Gamma inversa

```math
f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta},\qquad \theta>0
```

**Resultado a probar:** $`\tilde w\mid\underline{y}\sim F(2m,\,2\alpha_n)`$ · Fisher · *no está en la lista de Gelman*

```math
f(\tilde w\mid\underline{y})=\frac{\Gamma\left(\frac{2m+2\alpha_n}{2}\right)}{\Gamma\left(\frac{2m}{2}\right)\Gamma\left(\frac{2\alpha_n}{2}\right)}\left(\frac{2m}{2\alpha_n}\right)^{2m/2}\tilde w^{2m/2-1}\left(1+\frac{2m}{2\alpha_n}\tilde w\right)^{-(2m+2\alpha_n)/2},\qquad \tilde w>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🩵 Paso 2 (a). Verosimilitud → 🟠 Paso 3. Dist. a priori → 🟢 Paso 4 (b). Dist. posterior → 🟣 Paso 5 (c). Predictiva: una observación nueva → 🟣 Paso 6 (d). Cambio de variable

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Es el mismo camino que la pregunta 8; ahora aparece m.
- Cada observación aporta θ^(−m).
- Para la F, despeja mỹ² en función de w̃.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{2m^m}{\Gamma(m)\theta^m}y^{2m-1}e^{-my^2/\theta}},\qquad y>0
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

**Variable:** $`y`$: amplitud de una señal. $`\underline{y}=(y_1,\dots,y_n)`$. **Parámetro:** $`\theta>0`$, con $`m>\tfrac12`$ conocido

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{2m^m}{\Gamma(m)\theta^m}y^{2m-1}e^{-my^2/\theta}},\qquad y>0
```

#### 🩵 Paso 2 (a). Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\theta\mid\underline{y})}={\color{blue}\frac{2m^m}{\Gamma(m)\theta^m}y_1^{2m-1}e^{-my_1^2/\theta}}\cdot{\color{blue}\frac{2m^m}{\Gamma(m)\theta^m}y_2^{2m-1}e^{-my_2^2/\theta}}\cdots{\color{blue}\frac{2m^m}{\Gamma(m)\theta^m}y_n^{2m-1}e^{-my_n^2/\theta}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\left(\frac{2m^m}{\Gamma(m)}\right)^{n}\prod y_i^{2m-1}\;\theta^{-nm}e^{-m\sum y_i^2/\theta}
```

④ Tachamos lo que **no depende de** $`\theta`$ (las constantes y los datos sueltos), y el = pasa a ∝

```math
{\color{teal}L(\theta\mid\underline{y})}=\cancel{\left(\tfrac{2m^m}{\Gamma(m)}\right)^{n}\prod y_i^{2m-1}}\;{\color{teal}\theta^{-nm}e^{-m\sum y_i^2/\theta}}
```

⑤ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto\theta^{-nm}e^{-m\sum y_i^2/\theta}}}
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
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}\theta^{-nm}e^{-m\sum y_i^2/\theta}}\cdot{\color{orange}\theta^{-(\alpha+1)}e^{-\beta/\theta}}
```

④ Juntamos los términos de la misma base (se suman los exponentes)

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{-({\color{orange}\alpha}+{\color{teal}nm}+1)}\exp\left\{-\frac{{\color{orange}\beta}+{\color{teal}m\sum y_i^2}}{\theta}\right\}
```

⑤ Queda: se compara con la forma de la gamma inversa, $`\theta^{-(a+1)}e^{-b/\theta}`$, y se lee $`a`$ y $`b`$

```math
\boxed{{\color{green}\theta\mid\underline{y}\sim \mathcal{GI}(\alpha_n={\color{orange}\alpha}+{\color{teal}nm},\;\beta_n={\color{orange}\beta}+{\color{teal}m\textstyle\sum y_i^2})}}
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
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}\frac{2m^m}{\Gamma(m)\theta^m}\tilde y^{2m-1}e^{-m\tilde y^2/\theta}}\cdot{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}\,d\theta
```

③ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{blue}\frac{2m^m\tilde y^{2m-1}}{\Gamma(m)}}\,{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty{\color{blue}\theta^{-m}e^{-m\tilde y^2/\theta}}\,{\color{green}\theta^{-(\alpha_n+1)}e^{-\beta_n/\theta}}\,d\theta
```

④ Juntamos lo que quedó adentro

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{blue}\frac{2m^m\tilde y^{2m-1}}{\Gamma(m)}}\,{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\theta^{-(\alpha_n+m+1)}\,e^{-({\color{blue}m\tilde y^2}+{\color{green}\beta_n})/\theta}\,d\theta
```

⑤ La integral: adentro quedó la forma de una gamma inversa, $`\theta^{-(a+1)}e^{-b/\theta}`$, con $`a=\alpha_n+m`$ y $`b=m\tilde y^2+\beta_n`$, y se sabe que

```math
\int_0^\infty \theta^{-(a+1)}e^{-b/\theta}\,d\theta=\frac{\Gamma(a)}{b^a}
```

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{2m^m\tilde y^{2m-1}}{\Gamma(m)}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+m)}{(m\tilde y^2+\beta_n)^{\alpha_n+m}}
```

⑥ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=\frac{2m^m\Gamma(\alpha_n+m)}{\Gamma(m)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\tilde y^{2m-1}}{(m\tilde y^2+\beta_n)^{\alpha_n+m}}}},\quad\tilde y>0
```

#### 🟣 Paso 6 (d). Cambio de variable

**Qué queremos:** la distribución de $`\tilde w`$, una transformación de $`\tilde y`$.

① Partimos de la fórmula del cambio de variable

```math
f(\tilde w\mid\underline{y})={\color{purple}f_{\tilde y}\big(\tilde y(\tilde w)\mid\underline{y}\big)}\left|\frac{d\tilde y}{d\tilde w}\right|
```

② Reemplazamos: primero se despeja $`\tilde y`$ y se deriva

```math
m\tilde y^2=\frac{m\beta_n\tilde w}{\alpha_n},\qquad \frac{d\tilde y}{d\tilde w}=\frac{\beta_n}{2\alpha_n\tilde y}
```

```math
f(\tilde w\mid\underline{y})=\frac{2m^m\Gamma(\alpha_n+m)}{\Gamma(m)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\,\tilde y^{2m-1}}{\beta_n^{\alpha_n+m}\left(1+\frac{m\tilde w}{\alpha_n}\right)^{\alpha_n+m}}\cdot\frac{\beta_n}{2\alpha_n\tilde y}=\frac{2m^m\Gamma(\alpha_n+m)}{\Gamma(m)\Gamma(\alpha_n)}\cdot\frac{\beta_n^{\alpha_n}\,\tilde y^{2m-2}}{\beta_n^{\alpha_n+m}\left(1+\frac{m\tilde w}{\alpha_n}\right)^{\alpha_n+m}}\cdot\frac{\beta_n}{2\alpha_n}
```

③ Tachamos lo que está arriba y abajo

```math
f(\tilde w\mid\underline{y})=\frac{\cancel2 m^m\Gamma(\alpha_n+m)}{\Gamma(m)\Gamma(\alpha_n)}\cdot\frac{\cancel{\beta_n^{\alpha_n}}\,\tilde y^{2m-2}}{\cancel{\beta_n^{\alpha_n}}\,\beta_n^{m}\left(1+\frac{m\tilde w}{\alpha_n}\right)^{\alpha_n+m}}\cdot\frac{\beta_n}{\cancel2\alpha_n}
```

④ Juntamos

```math
f(\tilde w\mid\underline{y})=\frac{\Gamma(\alpha_n+m)}{\Gamma(m)\Gamma(\alpha_n)}\left(\frac{2m}{2\alpha_n}\right)^m\tilde w^{m-1}\left(1+\frac{2m}{2\alpha_n}\tilde w\right)^{-(\alpha_n+m)}\qquad\text{con }\tilde y^2=\tfrac{\beta_n\tilde w}{\alpha_n}
```

⑤ Queda: es la densidad de Fisher del recordatorio

```math
\boxed{\tilde w\mid\underline{y}\sim F(2m,\,2\alpha_n)}\qquad\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🩵 Paso 1. Verosimilitud

Sin constantes.

- **A)** $`\theta^{-m}e^{-m\sum y_i^2/\theta}`$
- **B)** $`\theta^{-nm}e^{-m\sum y_i^2/\theta}`$
- **C)** $`\theta^{-nm}e^{-\sum y_i^2/\theta}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Cada observación aporta θ a la −m.
- **B)** ✅ correcta
- **C)** ❌ La m también está en el exponente.

</details>

#### 🟢 Paso 2. Dist. posterior

Con priori gamma inversa.

- **A)** $`\mathcal{GI}(\alpha+n,\;\beta+m\sum y_i^2)`$
- **B)** $`\mathcal{GI}(\alpha+nm,\;\beta+m\sum y_i^2)`$
- **C)** $`\mathcal{GI}(\alpha+nm,\;\beta+\sum y_i^2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta la m en el primer parámetro.
- **B)** ✅ correcta
- **C)** ❌ Falta la m en el segundo.

</details>

#### 🟣 Paso 3. Predictiva

¿Qué denominador queda?

- **A)** $`(\tilde y^2+\beta_n)^{\alpha_n+m}`$
- **B)** $`(m\tilde y^2+\beta_n)^{\alpha_n+1}`$
- **C)** $`(m\tilde y^2+\beta_n)^{\alpha_n+m}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ La m acompaña a ỹ².
- **B)** ❌ La fundamental aporta θ a la −m, no a la −1.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 4. Cambio de variable

Distribución de w̃.

- **A)** $`F(m,\,\alpha_n)`$
- **B)** $`F(2\alpha_n,\,2m)`$
- **C)** $`F(2m,\,2\alpha_n)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Los grados de libertad van duplicados.
- **B)** ❌ El orden está invertido.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](25-pregunta-12-modelo-de-rayleigh.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](27-pregunta-14-poisson-con-exposicion.md)

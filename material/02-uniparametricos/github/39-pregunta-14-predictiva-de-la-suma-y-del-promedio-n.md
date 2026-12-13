[⬅️ Anterior](38-pregunta-13-tamano-de-muestra.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](40-pregunta-15-predictiva-con-varianza-desconocida.md)

# Pregunta 14: predictiva de la suma y del promedio (normal)

> **Enunciado**
>
> $`y_1,\dots,y_n`$ es una muestra de $`\mathcal N(\theta,\sigma^2)`$, con $`\sigma^2`$ conocido y $`\theta\sim\mathcal N(\mu_0,\tau_0^2)`$.
>
> **a.** Predictiva posterior de la suma de $`m`$ observaciones.
>
> **b.** Predictiva posterior del promedio de $`m`$ observaciones.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal N(\theta,\,\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\theta)=\frac{1}{\sqrt{2\pi\,\sigma^2}}\exp\left\{-\frac{(y-\theta)^2}{2\,\sigma^2}\right\},\qquad y\in\mathbb R
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal N(\mu_n,\,\tau_n^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(\theta\mid\underline{y})=\frac{1}{\sqrt{2\pi\,\tau_n^2}}\exp\left\{-\frac{(\theta-\mu_n)^2}{2\,\tau_n^2}\right\},\qquad \theta\in\mathbb R
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🟢 Paso 1. Dist. posterior → 🔵 Paso 2 (a). Fundamental de la suma → 🟣 Paso 3 (a). Predictiva de la suma → 🟣 Paso 4 (b). Predictiva del promedio

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- La posterior es la de siempre.
- Cambia la fundamental de lo nuevo: suma de normales independientes.
- Usa la media y la varianza totales: E[ỹ] = E[E[ỹ|θ]] y Var = E[Var] + Var[E].

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🟢 Paso 1. Dist. posterior

**Qué queremos:** partir de lo ya conocido.

① Partimos de la familia conjugada normal

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal N(\mu_n,\tau_n^2)}
```

#### 🔵 Paso 2 (a). Fundamental de la suma

**Qué queremos:** cómo se comporta la suma dado θ.

① Partimos de la suma de normales independientes

```math
{\color{blue}\tilde y=\sum_{i=1}^m\tilde y_i\mid\theta\sim\mathcal N(m\theta,\;m\sigma^2)}
```

#### 🟣 Paso 3 (a). Predictiva de la suma

**Qué queremos:** quitar θ.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

#### 🟣 Paso 4 (b). Predictiva del promedio

**Qué queremos:** la misma, dividida entre m.

① Partimos del cambio de variable

```math
\bar{\tilde y}=\tilde y/m
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`\tilde y`$: suma (o promedio) de $`m`$ observaciones nuevas. **Parámetro:** $`\theta`$

#### 🟢 Paso 1. Dist. posterior

**Qué queremos:** partir de lo ya conocido.

① Partimos de la familia conjugada normal

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal N(\mu_n,\tau_n^2)}
```

② Con

```math
\tau_n^2=\left(\frac1{\tau_0^2}+\frac n{\sigma^2}\right)^{-1},\qquad\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)
```

#### 🔵 Paso 2 (a). Fundamental de la suma

**Qué queremos:** cómo se comporta la suma dado θ.

① Partimos de la suma de normales independientes

```math
{\color{blue}\tilde y=\sum_{i=1}^m\tilde y_i\mid\theta\sim\mathcal N(m\theta,\;m\sigma^2)}
```

#### 🟣 Paso 3 (a). Predictiva de la suma

**Qué queremos:** quitar θ.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

② La integral de normal por normal es normal: basta hallar su media y varianza

③ Media

```math
E[\tilde y\mid\underline{y}]=E\big[{\color{blue}m\theta}\mid\underline{y}\big]=m\,{\color{green}\mu_n}
```

④ Varianza

```math
Var(\tilde y\mid\underline{y})=E[{\color{blue}m\sigma^2}]+Var({\color{blue}m\theta}\mid\underline{y})=m\sigma^2+m^2{\color{green}\tau_n^2}
```

⑤ Queda

```math
\boxed{{\color{purple}\tilde y\mid\underline{y}\sim\mathcal N(m\mu_n,\;m^2\tau_n^2+m\sigma^2)}}
```

#### 🟣 Paso 4 (b). Predictiva del promedio

**Qué queremos:** la misma, dividida entre m.

① Partimos del cambio de variable

```math
\bar{\tilde y}=\tilde y/m
```

② La media se divide entre m y la varianza entre m²

```math
E=\frac{m\mu_n}{m},\qquad Var=\frac{m^2\tau_n^2+m\sigma^2}{m^2}
```

③ Queda

```math
\boxed{{\color{purple}\bar{\tilde y}\mid\underline{y}\sim\mathcal N\left(\mu_n,\;\tau_n^2+\frac{\sigma^2}{m}\right)}}\;\;\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Fundamental de la suma

Dado θ, ¿qué distribución tiene la suma?

- **A)** $`\mathcal N(m\theta,\,m^2\sigma^2)`$
- **B)** $`\mathcal N(\theta,\,\sigma^2/m)`$
- **C)** $`\mathcal N(m\theta,\,m\sigma^2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Las varianzas de datos independientes se suman: m, no m².
- **B)** ❌ Esa es la del promedio.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 2. Predictiva de la suma

Quita θ.

- **A)** $`\mathcal N(m\mu_n,\,m\tau_n^2+m\sigma^2)`$
- **B)** $`\mathcal N(m\mu_n,\,m\sigma^2)`$
- **C)** $`\mathcal N(m\mu_n,\,m^2\tau_n^2+m\sigma^2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ θ es el mismo para las m: su varianza va con m².
- **B)** ❌ Falta la incertidumbre de θ.
- **C)** ✅ correcta

</details>

#### 🟣 Paso 3. Predictiva del promedio

Divide entre m.

- **A)** $`\mathcal N(\mu_n,\,(\tau_n^2+\sigma^2)/m)`$
- **B)** $`\mathcal N(\mu_n/m,\,\tau_n^2+\sigma^2/m)`$
- **C)** $`\mathcal N(\mu_n,\,\tau_n^2+\sigma^2/m)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ τₙ² no se divide: es incertidumbre sobre θ.
- **B)** ❌ La media es μₙ.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](38-pregunta-13-tamano-de-muestra.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](40-pregunta-15-predictiva-con-varianza-desconocida.md)

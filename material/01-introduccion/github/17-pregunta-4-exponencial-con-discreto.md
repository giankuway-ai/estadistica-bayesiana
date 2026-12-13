[⬅️ Anterior](16-pregunta-3-mezcla-de-dos-normales.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](18-pregunta-5-logistica-con-discreto.md)

# Pregunta 4: exponencial con θ discreto

> **Enunciado**
>
> Suponga que $`y`$ tiene distribución exponencial con parámetro $`\theta`$. Además, se sabe que $`\theta`$ solo puede tomar los valores 1, 2 y 3 con probabilidades iguales a 0.2, 0.3 y 0.5 respectivamente.
>
> **a.** Hallar la distribución marginal de $`y`$.
>
> **b.** Obtener la distribución posterior para $`\theta`$.
>
> **c.** Calcular $`\Pr(\theta>1\mid y=2)`$. *Respuesta:* 0.3521
>
> **d.** Hallar la distribución predictiva posterior para $`\tilde y=\tilde y_i`$ y luego calcular $`\Pr(\tilde y\le3\mid y=2)`$. *Respuesta:* 0.9670783
>
> **e.** Hallar la distribución predictiva posterior para $`\tilde y=\sum_{i=1}^m\tilde y_i`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal E(\theta)`$ · Exponencial

```math
f(y\mid\theta)=\theta\,e^{-\theta\,y},\qquad y>0
```

**Suma de m exponenciales:** $`\tilde y\mid\theta\sim \mathcal G(m,\,\theta)`$ · Gamma

```math
f(\tilde y\mid\theta)=\frac{\theta^{m}}{\Gamma(m)}\,\tilde y^{m-1}e^{-\theta\,\tilde y},\qquad \tilde y>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🟠 Paso 2. Dist. a priori → ⚪ Paso 3 (a). Marginal → 🟢 Paso 4 (b). Dist. posterior → 🟣 Paso 5 (d). Predictiva: una observación nueva → 🟣 Paso 6 (d). La probabilidad pedida → 🟣 Paso 7 (e). Predictiva: la suma de m observaciones

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- θ es discreto: marginal y predictiva son **sumatorias**.
- La posterior se arma en una tabla: fundamental × priori ÷ suma.
- En el apartado e cambia la fundamental: ¿qué distribución tiene una suma de exponenciales?

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera la observación. Hay una sola, así que es también la verosimilitud.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0
```

#### 🟠 Paso 2. Dist. a priori

**Qué queremos:** lo que se sabe de θ antes del dato.

① Partimos del enunciado

```math
{\color{orange}f(\theta)=0.2,\;0.3,\;0.5}\quad\text{para }\theta=1,2,3
```

#### ⚪ Paso 3 (a). Marginal

**Qué queremos:** $`f(y)`$: la probabilidad del dato sin saber $`\theta`$.

① Partimos de fundamental × priori, sumando sobre los valores del parámetro

```math
f(y)=\sum_{\theta}{\color{blue}f(y\mid \theta)}\,{\color{orange}f(\theta)}
```

#### 🟢 Paso 4 (b). Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid y)}`$: cuánto vale cada valor de $`\theta`$ después del dato.

① Partimos de Bayes: cada sumando de la marginal entre la marginal

```math
{\color{green}f(\theta\mid y)}=\frac{{\color{blue}f(y\mid \theta)}\,{\color{orange}f(\theta)}}{f(y)}
```

#### 🟣 Paso 5 (d). Predictiva: una observación nueva

**Qué queremos:** cómo será una observación **nueva** $`\tilde y`$.

① Partimos de la fórmula (parámetro discreto: sumatoria)

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\theta}{\color{blue}f(\tilde y\mid \theta)}\,{\color{green}f(\theta\mid y)}
```

#### 🟣 Paso 6 (d). La probabilidad pedida

**Qué queremos:** $`\Pr(\tilde y\le3\mid y=2)`$.

① Partimos de integrar la predictiva entre 0 y 3, término por término

```math
\int_0^3\theta e^{-\theta\tilde y}\,d\tilde y=1-e^{-3\theta}
```

#### 🟣 Paso 7 (e). Predictiva: la suma de m observaciones

**Qué queremos:** la distribución de $`\tilde y=\sum_{i=1}^m\tilde y_i`$. **Cambia la fundamental**.

① Partimos de la fundamental de la suma: $`m`$ exponenciales independientes suman una Gamma

```math
{\color{blue}f(\tilde y\mid\theta)=\frac{\theta^m}{\Gamma(m)}\tilde y^{m-1}e^{-\theta\tilde y}},\quad\tilde y>0
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: tiempo hasta un evento. **Parámetro:** $`\theta\in\{1,2,3\}`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera la observación. Hay una sola, así que es también la verosimilitud.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0
```

#### 🟠 Paso 2. Dist. a priori

**Qué queremos:** lo que se sabe de θ antes del dato.

① Partimos del enunciado

```math
{\color{orange}f(\theta)=0.2,\;0.3,\;0.5}\quad\text{para }\theta=1,2,3
```

#### ⚪ Paso 3 (a). Marginal

**Qué queremos:** $`f(y)`$: la probabilidad del dato sin saber $`\theta`$.

① Partimos de fundamental × priori, sumando sobre los valores del parámetro

```math
f(y)=\sum_{\theta}{\color{blue}f(y\mid \theta)}\,{\color{orange}f(\theta)}
```

② Reemplazamos

```math
f(y)={\color{blue}(1e^{-y})}{\color{orange}(0.2)}+{\color{blue}(2e^{-2y})}{\color{orange}(0.3)}+{\color{blue}(3e^{-3y})}{\color{orange}(0.5)}
```

③ Queda

```math
\boxed{f(y)=0.2e^{-y}+0.6e^{-2y}+1.5e^{-3y},\quad y>0}
```

#### 🟢 Paso 4 (b). Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid y)}`$: cuánto vale cada valor de $`\theta`$ después del dato.

① Partimos de Bayes: cada sumando de la marginal entre la marginal

```math
{\color{green}f(\theta\mid y)}=\frac{{\color{blue}f(y\mid \theta)}\,{\color{orange}f(\theta)}}{f(y)}
```

② Reemplazamos $`y=2`$ y ordenamos en una tabla: **× priori** y luego **÷ suma**

| θ | f(y=2∣θ) | × priori | posterior |
|---|---|---|---|
| 1 | 0.13534 | 0.02707 | 0.6479 |
| 2 | 0.03663 | 0.01099 | 0.2631 |
| 3 | 0.00744 | 0.00372 | 0.0890 |
| Suma | | 0.04177 | 1 |

**c.** De la tabla:

```math
\boxed{{\color{green}\Pr(\theta>1\mid y=2)}=0.2631+0.0890=\mathbf{0.3521}}
```

#### 🟣 Paso 5 (d). Predictiva: una observación nueva

**Qué queremos:** cómo será una observación **nueva** $`\tilde y`$.

① Partimos de la fórmula (parámetro discreto: sumatoria)

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\theta}{\color{blue}f(\tilde y\mid \theta)}\,{\color{green}f(\theta\mid y)}
```

② Reemplazamos la fundamental con $`\tilde y`$

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\theta=1}^3{\color{blue}\theta e^{-\theta\tilde y}}\,{\color{green}f(\theta\mid y=2)}
```

③ Reemplazamos la posterior de la tabla, término por término

```math
{\color{purple}f(\tilde y\mid y)}={\color{blue}e^{-\tilde y}}{\color{green}(0.6479)}+{\color{blue}2e^{-2\tilde y}}{\color{green}(0.2631)}+{\color{blue}3e^{-3\tilde y}}{\color{green}(0.0890)}
```

④ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid y=2)=0.6479\,e^{-\tilde y}+0.5262\,e^{-2\tilde y}+0.2670\,e^{-3\tilde y}},\quad\tilde y>0}
```

#### 🟣 Paso 6 (d). La probabilidad pedida

**Qué queremos:** $`\Pr(\tilde y\le3\mid y=2)`$.

① Partimos de integrar la predictiva entre 0 y 3, término por término

```math
\int_0^3\theta e^{-\theta\tilde y}\,d\tilde y=1-e^{-3\theta}
```

② Reemplazamos para θ = 1, 2, 3

```math
\Pr(\tilde y\le3\mid y)={\color{green}0.6479}\,(0.95021)+{\color{green}0.2631}\,(0.99752)+{\color{green}0.0890}\,(0.99988)
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y\le3\mid y=2)=\mathbf{0.9671}}}
```

#### 🟣 Paso 7 (e). Predictiva: la suma de m observaciones

**Qué queremos:** la distribución de $`\tilde y=\sum_{i=1}^m\tilde y_i`$. **Cambia la fundamental**.

① Partimos de la fundamental de la suma: $`m`$ exponenciales independientes suman una Gamma

```math
{\color{blue}f(\tilde y\mid\theta)=\frac{\theta^m}{\Gamma(m)}\tilde y^{m-1}e^{-\theta\tilde y}},\quad\tilde y>0
```

② Reemplazamos en la sumatoria

```math
{\color{purple}f(\tilde y\mid y)}=\sum_{\theta=1}^3{\color{blue}\frac{\theta^m}{\Gamma(m)}\tilde y^{m-1}e^{-\theta\tilde y}}\,{\color{green}f(\theta\mid y)}
```

③ Sacamos de la suma lo que no depende de θ (no se tacha)

```math
{\color{purple}f(\tilde y\mid y)}=\frac{\tilde y^{m-1}}{\Gamma(m)}\sum_{\theta=1}^3\theta^m e^{-\theta\tilde y}\,{\color{green}f(\theta\mid y)}
```

④ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid y=2)=\frac{\tilde y^{m-1}}{\Gamma(m)}\left[0.6479e^{-\tilde y}+0.2631(2^m)e^{-2\tilde y}+0.0890(3^m)e^{-3\tilde y}\right]}}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### ⚪ Paso 1. Marginal

Fundamental × priori, sumando.

- **A)** $`f(y)=0.2e^{-y}+0.6e^{-2y}+1.5e^{-3y}`$
- **B)** $`f(y)=0.2e^{-y}+0.3e^{-2y}+0.5e^{-3y}`$
- **C)** $`f(y)=e^{-y}+2e^{-2y}+3e^{-3y}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Falta el θ que va delante de cada exponencial.
- **C)** ❌ Faltan las probabilidades a priori.

</details>

#### 🟢 Paso 2. Posterior

Pr(θ > 1 | y = 2).

- **A)** $`0.6479`$
- **B)** $`0.3521`$
- **C)** $`0.8`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ese es el complemento: Pr(θ = 1).
- **B)** ✅ correcta
- **C)** ❌ Esa es la probabilidad a priori.

</details>

#### 🟣 Paso 3. Predictiva de una observación

¿Cuál es la fórmula?

- **A)** $`\sum_\theta f(\tilde y\mid\theta)\,f(\theta\mid y)`$
- **B)** $`\sum_{\tilde y} f(\tilde y\mid\theta)\,f(\theta\mid y)`$
- **C)** $`\sum_\theta f(\tilde y\mid\theta)\,f(\theta)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Se suma sobre θ, que es lo que se quiere eliminar.
- **C)** ❌ Usa la posterior, no la priori: ya viste un dato.

</details>

#### 🔵 Paso 4. La suma de m observaciones

¿Qué distribución tiene la suma dado θ?

- **A)** $`\mathcal G(m,\theta)`$
- **B)** $`\mathcal E(m\theta)`$
- **C)** $`\mathcal G(m,m\theta)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ La suma de exponenciales ya no es exponencial.
- **C)** ❌ Esa es la del promedio.

</details>

</details>

---

[⬅️ Anterior](16-pregunta-3-mezcla-de-dos-normales.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](18-pregunta-5-logistica-con-discreto.md)

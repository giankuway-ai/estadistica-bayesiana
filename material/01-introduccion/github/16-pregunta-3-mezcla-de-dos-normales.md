[⬅️ Anterior](15-pregunta-2-funciones-de-verosimilitud.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](17-pregunta-4-exponencial-con-discreto.md)

# Pregunta 3: mezcla de dos normales

> **Enunciado**
>
> Suponga que si $`\theta=1`$, entonces $`y`$ tiene distribución normal con media uno y desviación estándar $`\sigma`$, y si $`\theta=2`$ entonces $`y`$ tiene distribución normal con media 2 y desviación estándar $`\sigma`$. Además, se sabe que $`\Pr(\theta=1)=\Pr(\theta=2)=0.5`$.
>
> **a.** Hallar la distribución marginal para $`y`$ cuando $`\sigma=2`$.
>
> **b.** Calcular $`\Pr(\theta=1\mid y=1)`$ considerando nuevamente que $`\sigma=2`$. *Respuesta:* 0.531
>
> **c.** Describir como la distribución posterior de $`\theta\mid y=1`$ cambia de forma cuando $`\sigma`$ aumenta o disminuye. Usar R o Python para el cálculo de las probabilidades.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal N(\theta,\,\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\theta)=\frac{1}{\sqrt{2\pi\,\sigma^2}}\exp\left\{-\frac{(y-\theta)^2}{2\,\sigma^2}\right\},\qquad y\in\mathbb R
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Dist. fundamental → 🟠 Paso 2. Dist. a priori → ⚪ Paso 3 (a). Marginal → 🟢 Paso 4 (b). Dist. posterior → 🟢 Paso 5 (c). La posterior para cualquier σ

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- θ solo toma dos valores: todo es con sumas, sin integrales.
- La marginal es el denominador de Bayes.
- Para el apartado c, simplifica las constantes y mira qué pasa con el exponente cuando σ crece.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera la observación. Hay una sola, así que es también la verosimilitud.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}}
```

#### 🟠 Paso 2. Dist. a priori

**Qué queremos:** lo que se sabe de θ antes del dato.

① Partimos del enunciado

```math
{\color{orange}f(\theta=1)=0.5},\qquad{\color{orange}f(\theta=2)=0.5}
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

#### 🟢 Paso 5 (c). La posterior para cualquier σ

**Qué queremos:** ver cómo cambia la posterior al mover σ.

① Partimos de la misma fórmula con σ

```math
{\color{green}\Pr(\theta=1\mid y=1)}=\frac{\frac{0.5}{\sqrt{2\pi}\sigma}e^{0}}{\frac{0.5}{\sqrt{2\pi}\sigma}e^{0}+\frac{0.5}{\sqrt{2\pi}\sigma}e^{-1/(2\sigma^2)}}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: observación. **Parámetro:** $`\theta\in\{1,2\}`$

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera la observación. Hay una sola, así que es también la verosimilitud.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}}
```

#### 🟠 Paso 2. Dist. a priori

**Qué queremos:** lo que se sabe de θ antes del dato.

① Partimos del enunciado

```math
{\color{orange}f(\theta=1)=0.5},\qquad{\color{orange}f(\theta=2)=0.5}
```

#### ⚪ Paso 3 (a). Marginal

**Qué queremos:** $`f(y)`$: la probabilidad del dato sin saber $`\theta`$.

① Partimos de fundamental × priori, sumando sobre los valores del parámetro

```math
f(y)=\sum_{\theta}{\color{blue}f(y\mid \theta)}\,{\color{orange}f(\theta)}
```

② Reemplazamos

```math
f(y)={\color{blue}\frac{1}{2\sqrt{2\pi}}e^{-(y-1)^2/8}}\,{\color{orange}(0.5)}+{\color{blue}\frac{1}{2\sqrt{2\pi}}e^{-(y-2)^2/8}}\,{\color{orange}(0.5)}
```

③ Queda

```math
\boxed{f(y)=\frac{0.5}{2\sqrt{2\pi}}\left[e^{-(y-1)^2/8}+e^{-(y-2)^2/8}\right]}
```

#### 🟢 Paso 4 (b). Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid y)}`$: cuánto vale cada valor de $`\theta`$ después del dato.

① Partimos de Bayes: cada sumando de la marginal entre la marginal

```math
{\color{green}f(\theta\mid y)}=\frac{{\color{blue}f(y\mid \theta)}\,{\color{orange}f(\theta)}}{f(y)}
```

② Reemplazamos $`y=1`$ y ordenamos en una tabla: **× priori** y luego **÷ suma**

| θ | f(y=1∣θ) | × priori | posterior |
|---|---|---|---|
| 1 | 0.19947 | 0.09974 | 0.531 |
| 2 | 0.17603 | 0.08802 | 0.469 |
| Suma | | 0.18775 | 1 |

```math
\boxed{{\color{green}\Pr(\theta=1\mid y=1)}=\frac{0.09974}{0.18775}=\mathbf{0.531}}
```

#### 🟢 Paso 5 (c). La posterior para cualquier σ

**Qué queremos:** ver cómo cambia la posterior al mover σ.

① Partimos de la misma fórmula con σ

```math
{\color{green}\Pr(\theta=1\mid y=1)}=\frac{\frac{0.5}{\sqrt{2\pi}\sigma}e^{0}}{\frac{0.5}{\sqrt{2\pi}\sigma}e^{0}+\frac{0.5}{\sqrt{2\pi}\sigma}e^{-1/(2\sigma^2)}}
```

② Tachamos la constante repetida en todos los términos

```math
{\color{green}\Pr(\theta=1\mid y=1)}=\frac{\cancel{\frac{0.5}{\sqrt{2\pi}\sigma}}e^{0}}{\cancel{\frac{0.5}{\sqrt{2\pi}\sigma}}e^{0}+\cancel{\frac{0.5}{\sqrt{2\pi}\sigma}}e^{-1/(2\sigma^2)}}
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta=1\mid y=1)=\frac{1}{1+e^{-1/(2\sigma^2)}}}}
```

| σ | 0.25 | 0.5 | 1 | 2 | 4 | 10 |
|---|---|---|---|---|---|---|
| Pr(θ=1 ∣ y=1) | 0.9997 | 0.881 | 0.622 | 0.531 | 0.508 | 0.501 |

Si $`\sigma`$ es pequeño, el dato casi decide que $`\theta=1`$. Si $`\sigma`$ es grande, el dato no informa y la posterior vuelve a la priori (0.5).

```python
import numpy as np
from scipy.stats import norm
for s in [0.25, 0.5, 1, 2, 4, 10]:
    f = norm.pdf(1, [1, 2], s) * 0.5
    print(s, f[0] / f.sum())
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### ⚪ Paso 1. Marginal

¿Cómo se obtiene f(y)?

- **A)** $`f(y)=\sum_\theta f(y\mid\theta)`$
- **B)** $`f(y)=\sum_\theta f(y\mid\theta)f(\theta)`$
- **C)** $`f(y)=\prod_\theta f(y\mid\theta)f(\theta)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta ponderar cada caso por su priori.
- **B)** ✅ correcta
- **C)** ❌ Los casos de θ son excluyentes: se suman.

</details>

#### 🟢 Paso 2. Posterior en y = 1

Con σ = 2.

- **A)** $`\Pr(\theta=1\mid y=1)=0.469`$
- **B)** $`\Pr(\theta=1\mid y=1)=0.531`$
- **C)** $`\Pr(\theta=1\mid y=1)=0.5`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ese es el valor de θ = 2.
- **B)** ✅ correcta
- **C)** ❌ Esa es la priori; el dato favorece un poco a θ = 1.

</details>

#### 🟢 Paso 3. Efecto de σ

¿Qué pasa cuando σ crece mucho?

- **A)** La posterior tiende a 1
- **B)** La posterior vuelve a la priori (0.5)
- **C)** La posterior tiende a 0

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Eso ocurre cuando σ tiende a cero.
- **B)** ✅ correcta
- **C)** ❌ El dato deja de informar, no contradice a θ = 1.

</details>

</details>

---

[⬅️ Anterior](15-pregunta-2-funciones-de-verosimilitud.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](17-pregunta-4-exponencial-con-discreto.md)

[⬅️ Anterior](40-pregunta-15-predictiva-con-varianza-desconocida.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](42-pregunta-17-jeffreys-para-rayleigh.md)

# Pregunta 16: prioris de Jeffreys

> **Enunciado**
>
> Hallar la priori no informativa de Jeffreys para el parámetro de:
>
> **a.** $`y\mid\theta\sim\mathcal B(\theta)`$
>
> **b.** $`y\mid\theta\sim\mathcal P(\theta)`$
>
> **c.** $`y\mid\mu\sim\mathcal N(\mu,\sigma^2)`$, $`\sigma^2`$ conocido
>
> **d.** $`y\mid\sigma^2\sim\mathcal N(\mu,\sigma^2)`$, $`\mu`$ conocido
>
> **e.** $`y\mid\lambda\sim\mathcal E(\lambda)`$
>
> **f.** $`y\mid\alpha`$ Maxwell: $`f(y\mid\alpha)=\sqrt{\dfrac2\pi}\,\alpha^{3/2}y^2\exp\{-\alpha y^2/2\}`$, $`y>0`$.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**a:** $`y\mid\theta\sim \mathcal B(\theta)`$ · Bernoulli (es la Binomial con n = 1)

```math
f(y\mid\theta)=\theta^{y}\,(1-\theta)^{1-y},\qquad y\in\{0,1\}
```

**b:** $`y\mid\theta\sim \mathcal P(\theta)`$ · Poisson

```math
f(y\mid\theta)=\frac{\theta^{y}\,e^{-\theta}}{y!},\qquad y=0,1,2,\dots
```

**c y d:** $`y\mid\mu\sim \mathcal N(\mu,\,\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\mu)=\frac{1}{\sqrt{2\pi\,\sigma^2}}\exp\left\{-\frac{(y-\mu)^2}{2\,\sigma^2}\right\},\qquad y\in\mathbb R
```

**e:** $`y\mid\lambda\sim \mathcal E(\lambda)`$ · Exponencial

```math
f(y\mid\lambda)=\lambda\,e^{-\lambda\,y},\qquad y>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🟠 Paso (a). Bernoulli → 🟠 Paso (b). Poisson → 🟠 Paso (c). Normal, media → 🟠 Paso (d). Normal, varianza → 🟠 Paso (e). Exponencial → 🟠 Paso (f). Maxwell

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- La receta: log f, derivar dos veces, J = −E, y raíz.
- Al derivar, todo lo que no tiene el parámetro desaparece.
- Al final reemplaza E[y] por su valor en cada modelo.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🟠 Paso (a). Bernoulli

**Qué queremos:** $`{\color{orange}f(\theta)\propto\sqrt{J(\theta)}}`$

① Partimos de la fundamental

```math
{\color{blue}f=\theta^y(1-\theta)^{1-y}}
```

#### 🟠 Paso (b). Poisson

**Qué queremos:** $`{\color{orange}f(\theta)\propto\sqrt{J(\theta)}}`$

① Partimos de la fundamental

```math
{\color{blue}f=\theta^ye^{-\theta}/y!}
```

#### 🟠 Paso (c). Normal, media

**Qué queremos:** $`{\color{orange}f(\mu)\propto\sqrt{J(\mu)}}`$

① Partimos de la fundamental

```math
{\color{blue}f\propto e^{-(y-\mu)^2/(2\sigma^2)}}
```

#### 🟠 Paso (d). Normal, varianza

**Qué queremos:** $`{\color{orange}f(\sigma^2)\propto\sqrt{J(\sigma^2)}}`$

① Partimos de la fundamental

```math
{\color{blue}f\propto(\sigma^2)^{-1/2}e^{-(y-\mu)^2/(2\sigma^2)}}
```

#### 🟠 Paso (e). Exponencial

**Qué queremos:** $`{\color{orange}f(\lambda)\propto\sqrt{J(\lambda)}}`$

① Partimos de la fundamental

```math
{\color{blue}f=\lambda e^{-\lambda y}}
```

#### 🟠 Paso (f). Maxwell

**Qué queremos:** $`{\color{orange}f(\alpha)\propto\sqrt{J(\alpha)}}`$

① Partimos de la fundamental

```math
{\color{blue}f=\sqrt{2/\pi}\,\alpha^{3/2}y^2e^{-\alpha y^2/2}}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Receta:** $`f(y\mid\theta)\to\log f\to\dfrac{d^2}{d\theta^2}\to J(\theta)=-E[\cdot]\to f(\theta)\propto\sqrt{J(\theta)}`$

#### 🟠 Paso (a). Bernoulli

**Qué queremos:** $`{\color{orange}f(\theta)\propto\sqrt{J(\theta)}}`$

① Partimos de la fundamental

```math
{\color{blue}f=\theta^y(1-\theta)^{1-y}}
```

② Logaritmo

```math
\log f=y\log\theta+(1-y)\log(1-\theta)
```

③ Segunda derivada

```math
-\frac{y}{\theta^2}-\frac{1-y}{(1-\theta)^2}
```

④ Información de Fisher: $`J=-E[\text{segunda derivada}]`$

```math
E[y]=\theta\Rightarrow J=\frac{\theta}{\theta^2}+\frac{1-\theta}{(1-\theta)^2}=\frac1{\theta(1-\theta)}
```

⑤ Queda (la raíz de J, sin constantes)

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{-1/2}(1-\theta)^{-1/2}}}
```

#### 🟠 Paso (b). Poisson

**Qué queremos:** $`{\color{orange}f(\theta)\propto\sqrt{J(\theta)}}`$

① Partimos de la fundamental

```math
{\color{blue}f=\theta^ye^{-\theta}/y!}
```

② Logaritmo

```math
\log f=y\log\theta-\theta-\cancel{\log y!}
```

③ Segunda derivada

```math
-\frac{y}{\theta^2}
```

④ Información de Fisher: $`J=-E[\text{segunda derivada}]`$

```math
E[y]=\theta\Rightarrow J=\frac{\theta}{\theta^2}=\frac1\theta
```

⑤ Queda (la raíz de J, sin constantes)

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{-1/2}}}
```

#### 🟠 Paso (c). Normal, media

**Qué queremos:** $`{\color{orange}f(\mu)\propto\sqrt{J(\mu)}}`$

① Partimos de la fundamental

```math
{\color{blue}f\propto e^{-(y-\mu)^2/(2\sigma^2)}}
```

② Logaritmo

```math
\log f=\text{cte}-\frac{(y-\mu)^2}{2\sigma^2}
```

③ Segunda derivada

```math
-\frac1{\sigma^2}
```

④ Información de Fisher: $`J=-E[\text{segunda derivada}]`$

```math
J=\frac1{\sigma^2}\text{ (no depende de }\mu)
```

⑤ Queda (la raíz de J, sin constantes)

```math
\boxed{{\color{orange}f(\mu)\propto 1}}
```

#### 🟠 Paso (d). Normal, varianza

**Qué queremos:** $`{\color{orange}f(\sigma^2)\propto\sqrt{J(\sigma^2)}}`$

① Partimos de la fundamental

```math
{\color{blue}f\propto(\sigma^2)^{-1/2}e^{-(y-\mu)^2/(2\sigma^2)}}
```

② Logaritmo

```math
\log f=-\tfrac12\log\sigma^2-\frac{(y-\mu)^2}{2\sigma^2}
```

③ Segunda derivada

```math
\frac{1}{2(\sigma^2)^2}-\frac{(y-\mu)^2}{(\sigma^2)^3}
```

④ Información de Fisher: $`J=-E[\text{segunda derivada}]`$

```math
E[(y-\mu)^2]=\sigma^2\Rightarrow J=-\frac1{2\sigma^4}+\frac1{\sigma^4}=\frac1{2\sigma^4}
```

⑤ Queda (la raíz de J, sin constantes)

```math
\boxed{{\color{orange}f(\sigma^2)\propto \sigma^{-2}}}
```

#### 🟠 Paso (e). Exponencial

**Qué queremos:** $`{\color{orange}f(\lambda)\propto\sqrt{J(\lambda)}}`$

① Partimos de la fundamental

```math
{\color{blue}f=\lambda e^{-\lambda y}}
```

② Logaritmo

```math
\log f=\log\lambda-\lambda y
```

③ Segunda derivada

```math
-\frac1{\lambda^2}
```

④ Información de Fisher: $`J=-E[\text{segunda derivada}]`$

```math
J=\frac1{\lambda^2}
```

⑤ Queda (la raíz de J, sin constantes)

```math
\boxed{{\color{orange}f(\lambda)\propto \lambda^{-1}}}
```

#### 🟠 Paso (f). Maxwell

**Qué queremos:** $`{\color{orange}f(\alpha)\propto\sqrt{J(\alpha)}}`$

① Partimos de la fundamental

```math
{\color{blue}f=\sqrt{2/\pi}\,\alpha^{3/2}y^2e^{-\alpha y^2/2}}
```

② Logaritmo

```math
\log f=\text{cte}+\tfrac32\log\alpha-\frac{\alpha y^2}{2}
```

③ Segunda derivada

```math
-\frac{3}{2\alpha^2}
```

④ Información de Fisher: $`J=-E[\text{segunda derivada}]`$

```math
J=\frac3{2\alpha^2}
```

⑤ Queda (la raíz de J, sin constantes)

```math
\boxed{{\color{orange}f(\alpha)\propto \alpha^{-1}}}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟠 Paso 1. La receta

¿Cuál es la priori de Jeffreys?

- **A)** $`f(\theta)\propto 1`$
- **B)** $`f(\theta)\propto J(\theta)`$
- **C)** $`f(\theta)\propto\sqrt{J(\theta)}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Esa es la uniforme: no es invariante.
- **B)** ❌ Falta la raíz.
- **C)** ✅ correcta

</details>

#### 🟠 Paso 2. Bernoulli

Resultado de a.

- **A)** $`\theta^{-1/2}(1-\theta)^{-1/2}`$
- **B)** $`\theta^{-1}(1-\theta)^{-1}`$
- **C)** $`1`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Esa es la de Haldane.
- **C)** ❌ La uniforme no es la de Jeffreys.

</details>

#### 🟠 Paso 3. Poisson

Resultado de b.

- **A)** $`\theta^{-1}`$
- **B)** $`1`$
- **C)** $`\theta^{-1/2}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ J = 1/θ y falta la raíz.
- **B)** ❌ J depende de θ.
- **C)** ✅ correcta

</details>

#### 🟠 Paso 4. Normal

Media (c) y varianza (d).

- **A)** $`\mu:\ 1\qquad\sigma^2:\ \sigma^{-2}`$
- **B)** $`\mu:\ \mu^{-1}\qquad\sigma^2:\ \sigma^{-2}`$
- **C)** $`\mu:\ 1\qquad\sigma^2:\ \sigma^{-1}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ J de μ es constante.
- **C)** ❌ En σ² sale 1/σ² (en σ sería 1/σ).

</details>

#### 🟠 Paso 5. Exponencial y Maxwell

Resultados de e y f.

- **A)** $`\lambda^{-1}\qquad\alpha^{-1}`$
- **B)** $`\lambda^{-2}\qquad\alpha^{-3/2}`$
- **C)** $`\lambda^{-1/2}\qquad\alpha^{-1/2}`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Eso es J o la potencia de la densidad: toma la raíz de J.
- **C)** ❌ J va como 1/parámetro².

</details>

</details>

---

[⬅️ Anterior](40-pregunta-15-predictiva-con-varianza-desconocida.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](42-pregunta-17-jeffreys-para-rayleigh.md)

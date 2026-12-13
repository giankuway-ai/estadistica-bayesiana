[⬅️ Anterior](41-pregunta-16-prioris-de-jeffreys.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](43-pregunta-18-defectos-en-tela-sin-informacion-previ.md)

# Pregunta 17: Jeffreys para Rayleigh

> **Enunciado**
>
> Hallar la priori de Jeffreys para $`\theta`$ cuando $`f(y\mid\theta)=\dfrac{1}{\theta^2}\,y\exp\left\{-\dfrac{y^2}{2\theta^2}\right\}`$, $`y>0`$. Sugerencia: si $`w=y^2`$, entonces $`w\mid\theta`$ es exponencial.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Para w = y²:** $`w\mid\theta\sim \mathcal E(\frac{1}{2\theta^2})`$ · Exponencial

```math
f(w\mid\theta)=\frac{1}{2\theta^2}\,e^{-\frac{1}{2\theta^2}\,w},\qquad w>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🔵 Paso 1. Cambio de variable → 🟠 Paso (2). Información y priori

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- Misma receta de siempre.
- Vas a necesitar E[y²].
- w = y² es exponencial con media 2θ².

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🔵 Paso 1. Cambio de variable

**Qué queremos:** hallar E[y²].

① Partimos del cambio

```math
w=y^2,\quad y=\sqrt w,\quad\left|\frac{dy}{dw}\right|=\frac1{2\sqrt w}
```

#### 🟠 Paso (2). Información y priori

**Qué queremos:** $`{\color{orange}f(\theta)\propto\sqrt{J(\theta)}}`$

① Partimos de la fundamental

```math
{\color{blue}f=\theta^{-2}ye^{-y^2/(2\theta^2)}}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y>0`$. **Parámetro:** $`\theta>0`$

#### 🔵 Paso 1. Cambio de variable

**Qué queremos:** hallar E[y²].

① Partimos del cambio

```math
w=y^2,\quad y=\sqrt w,\quad\left|\frac{dy}{dw}\right|=\frac1{2\sqrt w}
```

② Reemplazamos y tachamos

```math
f(w\mid\theta)={\color{blue}\frac{\cancel{\sqrt w}}{\theta^2}e^{-w/(2\theta^2)}}\cdot\frac{1}{2\cancel{\sqrt w}}
```

③ Queda una exponencial

```math
{\color{blue}w\mid\theta\sim\mathcal E\left(\tfrac1{2\theta^2}\right)}\;\Rightarrow\;E[y^2]=2\theta^2
```

#### 🟠 Paso (2). Información y priori

**Qué queremos:** $`{\color{orange}f(\theta)\propto\sqrt{J(\theta)}}`$

① Partimos de la fundamental

```math
{\color{blue}f=\theta^{-2}ye^{-y^2/(2\theta^2)}}
```

② Logaritmo

```math
\log f=-2\log\theta+\log y-\frac{y^2}{2\theta^2}
```

③ Segunda derivada

```math
\frac{2}{\theta^2}-\frac{3y^2}{\theta^4}
```

④ Información de Fisher: $`J=-E[\text{segunda derivada}]`$

```math
J=-\frac2{\theta^2}+\frac{3\cdot2\theta^2}{\theta^4}=\frac{4}{\theta^2}
```

⑤ Queda (la raíz de J, sin constantes)

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{-1}}}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🔵 Paso 1. Esperanza

¿Cuánto vale E[y²]?

- **A)** $`\theta^2`$
- **B)** $`2\theta^2`$
- **C)** $`\theta`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ w es exponencial con media 2θ².
- **B)** ✅ correcta
- **C)** ❌ Es una potencia cuadrática.

</details>

#### 🟠 Paso 2. Priori

Resultado.

- **A)** $`\theta^{-1}`$
- **B)** $`\theta^{-2}`$
- **C)** $`1`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Eso es J: falta la raíz.
- **C)** ❌ J depende de θ.

</details>

</details>

---

[⬅️ Anterior](41-pregunta-16-prioris-de-jeffreys.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](43-pregunta-18-defectos-en-tela-sin-informacion-previ.md)

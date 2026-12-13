[⬅️ Anterior](13-predictiva-del-modelo-exponencial-pareto.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](15-pregunta-2-funciones-de-verosimilitud.md)

# Pregunta 1: hemofilia

> **Enunciado**
>
> La hemofilia es heredada mediante un gen recesivo ligado al cromosoma X, lo cual significa que un hombre que hereda el gen en su cromosoma X es afectado por la enfermedad, mientras que una mujer que hereda este gen en solo uno de sus cromosomas X no es afectada. La enfermedad es generalmente fatal para las mujeres que heredan dos de tales genes, aunque esto es muy raro, ya que la ocurrencia de este gen es baja en poblaciones humanas. Suponga que Dolores tiene un hermano enfermo cuyos padres no tienen la enfermedad.
>
> **a.** Se sabe que el primer hijo de Dolores no se encuentra afectado por la enfermedad. ¿Cuál es la probabilidad que Dolores sea portadora de la enfermedad? *Respuesta:* 0.3333
>
> **b.** ¿Cuál es la probabilidad que Dolores sea portadora si se sabe que su segundo hijo tampoco se encuentra afectado por la enfermedad? *Respuesta:* 0.20

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal B(p_\theta)`$ · Bernoulli (es la Binomial con n = 1)

```math
f(y\mid\theta)=p_\theta^{y}\,(1-p_\theta)^{1-y},\qquad y\in\{0,1\}
```

**A priori:** $`\theta\sim \mathcal B(\tfrac12)`$ · Bernoulli (es la Binomial con n = 1)

```math
f(\theta)=\tfrac12^{\theta}\,(1-\tfrac12)^{1-\theta},\qquad \theta\in\{0,1\}
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🟠 Paso 1. Dist. a priori → 🔵 Paso 2. Dist. fundamental → 🩵 Paso 3. Verosimilitud → 🟢 Paso 4. Dist. posterior (a): un hijo sano → 🟢 Paso 5. Dist. posterior (b): dos hijos sanos

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- ¿Qué sabes de Dolores **antes** de mirar a sus hijos? Fíjate en su hermano.
- Define θ = portadora o no. Cada hijo sano es un dato.
- Si es portadora, un hijo sale sano con probabilidad ½; si no lo es, siempre.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🟠 Paso 1. Dist. a priori

**Qué queremos:** lo que se sabe de Dolores **antes** de mirar a sus hijos.

① Partimos del dato: su hermano está enfermo y sus padres no, así que la madre es portadora y le pasa el gen a Dolores con probabilidad ½

```math
{\color{orange}\Pr(\theta=1)=\tfrac12},\qquad{\color{orange}\Pr(\theta=0)=\tfrac12}
```

#### 🔵 Paso 2. Dist. fundamental

**Qué queremos:** cómo salen los hijos según Dolores sea o no portadora.

① Hijo sano, en cada caso

```math
{\color{blue}\Pr(y_i=0\mid\theta=1)=\tfrac12},\qquad{\color{blue}\Pr(y_i=0\mid\theta=0)=1}
```

#### 🩵 Paso 3. Verosimilitud

**Qué queremos:** la información de los $`n`$ hijos sanos.

① Partimos del producto (hijos independientes dado θ)

```math
{\color{teal}L(\theta)}=\prod_{i=1}^n{\color{blue}\Pr(y_i=0\mid\theta)}
```

#### 🟢 Paso 4. Dist. posterior (a): un hijo sano

**Qué queremos:** $`{\color{green}\Pr(\theta=1\mid y_1=0)}`$.

① Partimos de Bayes: verosimilitud × priori, entre la suma de los dos casos

```math
{\color{green}\Pr(\theta=1\mid y)}=\frac{{\color{teal}L(1)}\,{\color{orange}\Pr(1)}}{{\color{teal}L(1)}\,{\color{orange}\Pr(1)}+{\color{teal}L(0)}\,{\color{orange}\Pr(0)}}
```

#### 🟢 Paso 5. Dist. posterior (b): dos hijos sanos

**Qué queremos:** la misma probabilidad con un dato más.

① Reemplazamos en la misma fórmula, con $`n=2`$ (la priori ya se tachó)

```math
{\color{green}\Pr(\theta=1\mid y)}=\frac{{\color{teal}(\frac12)^2}}{{\color{teal}(\frac12)^2}+{\color{teal}1^2}}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y_i=1`$ si el hijo $`i`$ está enfermo y $`0`$ si está sano. **Parámetro:** $`\theta=1`$ si Dolores es portadora y $`\theta=0`$ si no.

#### 🟠 Paso 1. Dist. a priori

**Qué queremos:** lo que se sabe de Dolores **antes** de mirar a sus hijos.

① Partimos del dato: su hermano está enfermo y sus padres no, así que la madre es portadora y le pasa el gen a Dolores con probabilidad ½

```math
{\color{orange}\Pr(\theta=1)=\tfrac12},\qquad{\color{orange}\Pr(\theta=0)=\tfrac12}
```

#### 🔵 Paso 2. Dist. fundamental

**Qué queremos:** cómo salen los hijos según Dolores sea o no portadora.

① Hijo sano, en cada caso

```math
{\color{blue}\Pr(y_i=0\mid\theta=1)=\tfrac12},\qquad{\color{blue}\Pr(y_i=0\mid\theta=0)=1}
```

#### 🩵 Paso 3. Verosimilitud

**Qué queremos:** la información de los $`n`$ hijos sanos.

① Partimos del producto (hijos independientes dado θ)

```math
{\color{teal}L(\theta)}=\prod_{i=1}^n{\color{blue}\Pr(y_i=0\mid\theta)}
```

② Reemplazamos en cada caso

```math
{\color{teal}L(1)}={\color{blue}\tfrac12}\cdot{\color{blue}\tfrac12}\cdots{\color{blue}\tfrac12},\qquad{\color{teal}L(0)}={\color{blue}1}\cdot{\color{blue}1}\cdots{\color{blue}1}
```

③ Queda

```math
\boxed{{\color{teal}L(1)=\left(\tfrac12\right)^n}},\qquad\boxed{{\color{teal}L(0)=1}}
```

#### 🟢 Paso 4. Dist. posterior (a): un hijo sano

**Qué queremos:** $`{\color{green}\Pr(\theta=1\mid y_1=0)}`$.

① Partimos de Bayes: verosimilitud × priori, entre la suma de los dos casos

```math
{\color{green}\Pr(\theta=1\mid y)}=\frac{{\color{teal}L(1)}\,{\color{orange}\Pr(1)}}{{\color{teal}L(1)}\,{\color{orange}\Pr(1)}+{\color{teal}L(0)}\,{\color{orange}\Pr(0)}}
```

② Reemplazamos con $`n=1`$

```math
{\color{green}\Pr(\theta=1\mid y)}=\frac{{\color{teal}(\frac12)}\,{\color{orange}(\frac12)}}{{\color{teal}(\frac12)}\,{\color{orange}(\frac12)}+{\color{teal}(1)}\,{\color{orange}(\frac12)}}
```

③ Tachamos la priori ½, que está en todos los términos

```math
{\color{green}\Pr(\theta=1\mid y)}=\frac{{\color{teal}(\frac12)}\,{\color{orange}\cancel{(\frac12)}}}{{\color{teal}(\frac12)}\,{\color{orange}\cancel{(\frac12)}}+{\color{teal}(1)}\,{\color{orange}\cancel{(\frac12)}}}
```

④ Queda

```math
\boxed{{\color{green}\Pr(\theta=1\mid y_1=0)}=\frac{1/2}{1/2+1}=\frac13=\mathbf{0.3333}}
```

#### 🟢 Paso 5. Dist. posterior (b): dos hijos sanos

**Qué queremos:** la misma probabilidad con un dato más.

① Reemplazamos en la misma fórmula, con $`n=2`$ (la priori ya se tachó)

```math
{\color{green}\Pr(\theta=1\mid y)}=\frac{{\color{teal}(\frac12)^2}}{{\color{teal}(\frac12)^2}+{\color{teal}1^2}}
```

② Queda

```math
\boxed{{\color{green}\Pr(\theta=1\mid y_1=0,y_2=0)}=\frac{1/4}{1/4+1}=\frac15=\mathbf{0.20}}
```

Cada hijo sano hace menos probable que sea portadora.

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟠 Paso 1. Dist. a priori

Antes de mirar a los hijos, ¿qué probabilidad tiene Dolores de ser portadora?

- **A)** $`\Pr(\theta=1)=\tfrac14`$
- **B)** $`\Pr(\theta=1)=1`$
- **C)** $`\Pr(\theta=1)=\tfrac12`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Su madre es portadora con seguridad; le pasa el gen a Dolores con probabilidad ½.
- **B)** ❌ Dolores pudo recibir el cromosoma sano de su madre.
- **C)** ✅ correcta

</details>

#### 🔵 Paso 2. Dist. fundamental

Probabilidad de que un hijo salga sano.

- **A)** $`\Pr(y=0\mid\theta=1)=\tfrac12,\;\;\Pr(y=0\mid\theta=0)=1`$
- **B)** $`\Pr(y=0\mid\theta=1)=0,\;\;\Pr(y=0\mid\theta=0)=1`$
- **C)** $`\Pr(y=0\mid\theta=1)=\tfrac12,\;\;\Pr(y=0\mid\theta=0)=\tfrac12`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Una portadora puede pasar su cromosoma sano.
- **C)** ❌ Si no es portadora, el hijo no puede enfermar.

</details>

#### 🟢 Paso 3. Posterior con un hijo sano

Aplica Bayes.

- **A)** $`\tfrac14`$
- **B)** $`\tfrac13`$
- **C)** $`\tfrac12`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Falta dividir entre la suma de los dos casos.
- **B)** ✅ correcta
- **C)** ❌ Esa es la priori: el dato tiene que actualizarla.

</details>

#### 🟢 Paso 4. Posterior con dos hijos sanos

Añade el segundo hijo.

- **A)** $`\tfrac15`$
- **B)** $`\tfrac19`$
- **C)** $`\tfrac16`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ No se eleva al cuadrado la posterior anterior; se vuelve a aplicar Bayes.
- **C)** ❌ El denominador es la suma ¼ + 1, con las prioris ya canceladas.

</details>

</details>

---

[⬅️ Anterior](13-predictiva-del-modelo-exponencial-pareto.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](15-pregunta-2-funciones-de-verosimilitud.md)

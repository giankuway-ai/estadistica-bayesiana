[⬅️ Anterior](39-pregunta-14-predictiva-de-la-suma-y-del-promedio-n.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](41-pregunta-16-prioris-de-jeffreys.md)

# Pregunta 15: predictiva con varianza desconocida

> **Enunciado**
>
> $`y_1,\dots,y_n`$ es una muestra de $`\mathcal N(\theta,\sigma^2)`$, con $`\theta`$ conocido y $`\sigma^2\sim\chi^2`$-inv$`(\nu_0,\sigma_0^2)`$.
>
> **a.** Predictiva posterior de una nueva observación.
>
> **b.** Predictiva posterior de la suma de $`m`$ observaciones nuevas.

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\sigma^2\sim \mathcal N(\theta,\,\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\,\sigma^2}}\exp\left\{-\frac{(y-\theta)^2}{2\,\sigma^2}\right\},\qquad y\in\mathbb R
```

**Posterior:** $`\sigma^2\mid\underline{y}\sim \chi^2\text{-inv}(\nu_n,\,\sigma_n^2)`$ · Chi-cuadrado inversa escalada (grados de libertad, escala)

```math
f(\sigma^2\mid\underline{y})=\frac{(\nu_n/2)^{\nu_n/2}}{\Gamma(\nu_n/2)}\,(\sigma_n^2)^{\nu_n/2}\,\left(\sigma^2\right)^{-(\nu_n/2+1)}\,e^{-\nu_n\,\sigma_n^2/(2\,\sigma^2)},\qquad \sigma^2>0
```

**Predictiva (una):** $`\tilde y\mid\underline{y}\sim \mathcal T_{\nu_n}(\theta,\,\sigma_n^2)`$ · t de Student (el último parámetro es la escala al cuadrado)

```math
f(\tilde y\mid\underline{y})=\frac{\Gamma\left(\frac{\nu_n+1}{2}\right)}{\Gamma\left(\frac{\nu_n}{2}\right)\sqrt{\nu_n\pi}\;\sigma_n}\left(1+\frac{1}{\nu_n}\left(\frac{\tilde y-\theta}{\sigma_n}\right)^2\right)^{-(\nu_n+1)/2},\qquad \tilde y\in\mathbb R
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🟢 Paso 1. Dist. posterior → 🟣 Paso 2 (a). Predictiva de una observación → 🟣 Paso 3 (b). Predictiva de la suma

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- La posterior es chi-cuadrado inversa.
- Dentro de la integral queda otra chi-cuadrado inversa.
- Para la suma cambian la media y la varianza de la fundamental.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🟢 Paso 1. Dist. posterior

**Qué queremos:** partir de lo ya conocido.

① Partimos de la familia conjugada

```math
{\color{green}\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}(\nu_n,\sigma_n^2)}
```

#### 🟣 Paso 2 (a). Predictiva de una observación

**Qué queremos:** quitar σ².

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\sigma^2)}\,{\color{green}f(\sigma^2\mid\underline{y})}\,d\sigma^2
```

#### 🟣 Paso 3 (b). Predictiva de la suma

**Qué queremos:** cambiar la fundamental de lo nuevo.

① Partimos de la suma de normales

```math
{\color{blue}\tilde y=\sum_{i=1}^m\tilde y_i\mid\sigma^2\sim\mathcal N(m\theta,\;m\sigma^2)}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`\tilde y`$ continua. **Parámetro:** $`\sigma^2>0`$

#### 🟢 Paso 1. Dist. posterior

**Qué queremos:** partir de lo ya conocido.

① Partimos de la familia conjugada

```math
{\color{green}\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}(\nu_n,\sigma_n^2)}
```

② Solo la parte con σ²

```math
{\color{green}f(\sigma^2\mid\underline{y})\propto(\sigma^2)^{-(\nu_n/2+1)}e^{-\nu_n\sigma_n^2/(2\sigma^2)}}
```

#### 🟣 Paso 2 (a). Predictiva de una observación

**Qué queremos:** quitar σ².

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\sigma^2)}\,{\color{green}f(\sigma^2\mid\underline{y})}\,d\sigma^2
```

② Reemplazamos

```math
\propto\int_0^\infty{\color{blue}(\sigma^2)^{-1/2}e^{-(\tilde y-\theta)^2/(2\sigma^2)}}\,{\color{green}(\sigma^2)^{-(\nu_n/2+1)}e^{-\nu_n\sigma_n^2/(2\sigma^2)}}\,d\sigma^2
```

③ Juntamos las bases iguales

```math
\int_0^\infty(\sigma^2)^{-\left(\frac{\nu_n+1}{2}+1\right)}\exp\left\{-\frac{(\tilde y-\theta)^2+\nu_n\sigma_n^2}{2\sigma^2}\right\}d\sigma^2
```

④ Es el núcleo de una inversa: la integral vale

```math
\Gamma\left(\tfrac{\nu_n+1}{2}\right)\left[\frac{(\tilde y-\theta)^2+\nu_n\sigma_n^2}{2}\right]^{-\frac{\nu_n+1}{2}}
```

⑤ Sacamos $`\nu_n\sigma_n^2`$ del corchete y tachamos lo que no depende de $`\tilde y`$

```math
\left[\cancel{\nu_n\sigma_n^2}\left(1+\frac{1}{\nu_n}\frac{(\tilde y-\theta)^2}{\sigma_n^2}\right)\right]^{-\frac{\nu_n+1}{2}}
```

⑥ Queda

```math
\boxed{{\color{purple}\tilde y\mid\underline{y}\sim\mathcal T_{\nu_n}(\theta,\;\sigma_n^2)}}
```

#### 🟣 Paso 3 (b). Predictiva de la suma

**Qué queremos:** cambiar la fundamental de lo nuevo.

① Partimos de la suma de normales

```math
{\color{blue}\tilde y=\sum_{i=1}^m\tilde y_i\mid\sigma^2\sim\mathcal N(m\theta,\;m\sigma^2)}
```

② Es la misma integral, cambiando $`\theta`$ por $`m\theta`$ y el exponente por $`(\tilde y-m\theta)^2/(2m\sigma^2)`$

```math
\left[1+\frac{1}{\nu_n}\frac{(\tilde y-m\theta)^2}{m\sigma_n^2}\right]^{-\frac{\nu_n+1}{2}}
```

③ Queda

```math
\boxed{{\color{purple}\tilde y\mid\underline{y}\sim\mathcal T_{\nu_n}(m\theta,\;m\sigma_n^2)}}\;\;\blacksquare
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟢 Paso 1. Posterior

Parte de la distribución conocida.

- **A)** $`\chi^2\text{-inv}(\nu_n,\sigma_n^2)`$
- **B)** $`\mathcal G(\nu_n,\sigma_n^2)`$
- **C)** $`\mathcal T_{\nu_n}(\theta,\sigma_n^2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ✅ correcta
- **B)** ❌ Para la varianza es la inversa.
- **C)** ❌ Esa es la predictiva.

</details>

#### 🟣 Paso 2. Predictiva

Una observación nueva.

- **A)** $`\mathcal N(\theta,\sigma_n^2)`$
- **B)** $`\mathcal T_{\nu_n}(\theta,\sigma_n^2)`$
- **C)** $`\mathcal T_{n}(\bar y,\sigma_n^2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Al integrar σ² las colas pesan más.
- **B)** ✅ correcta
- **C)** ❌ θ es conocido y los grados son νₙ.

</details>

#### 🟣 Paso 3. Suma

Suma de m observaciones.

- **A)** $`\mathcal T_{m\nu_n}(m\theta,\,\sigma_n^2)`$
- **B)** $`\mathcal T_{\nu_n}(m\theta,\,m^2\sigma_n^2)`$
- **C)** $`\mathcal T_{\nu_n}(m\theta,\,m\sigma_n^2)`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Los grados de libertad no cambian.
- **B)** ❌ Dado σ² son independientes: m.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](39-pregunta-14-predictiva-de-la-suma-y-del-promedio-n.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](41-pregunta-16-prioris-de-jeffreys.md)

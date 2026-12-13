[⬅️ Anterior](37-pregunta-12-lamparas-de-proyector.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](39-pregunta-14-predictiva-de-la-suma-y-del-promedio-n.md)

# Pregunta 13: tamaño de muestra

> **Enunciado**
>
> El tiempo de vida de un foco es exponencial$`(\theta)`$ y la priori de $`\theta`$ es gamma con coeficiente de variación 0.5. Si se desea que el coeficiente de variación posterior sea 0.1, ¿cuántos focos deben conformar la muestra?

<details>
<summary><b>📌 Recordatorio</b></summary>

**📌 Recordatorio: distribuciones que se usan**

**A priori:** $`\theta\sim \mathcal G(\alpha,\,\beta)`$ · Gamma

```math
f(\theta)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\,\theta},\qquad \theta>0
```

$`E=\frac{\alpha}{\beta},\;\;Var=\frac{\alpha}{\beta^2},\;\;Moda=\frac{\alpha-1}{\beta}`$

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal G(\alpha+n,\,\beta+\sum y_i)`$ · Gamma

```math
f(\theta\mid\underline{y})=\frac{\left(\beta+\sum y_i\right)^{\alpha+n}}{\Gamma(\alpha+n)}\,\theta^{\alpha+n-1}e^{-\beta+\sum y_i\,\theta},\qquad \theta>0
```

</details>

<details>
<summary><b>🗺️ Esquema</b></summary>

🟠 Paso 1. Coeficiente de variación a priori → 🟢 Paso 2. Coeficiente de variación posterior

</details>

<details>
<summary><b>💡 Pistas</b></summary>

- El coeficiente de variación es desviación entre media.
- En la Gamma solo depende de la forma.
- La forma posterior es α + n.

</details>

<details>
<summary><b>✏️ Cómo empieza cada paso</b></summary>

#### 🟠 Paso 1. Coeficiente de variación a priori

**Qué queremos:** hallar α.

① Partimos de la definición

```math
CV=\frac{\sqrt{Var(\theta)}}{E[\theta]}=\frac{\sqrt{\alpha/\beta^2}}{\alpha/\beta}
```

#### 🟢 Paso 2. Coeficiente de variación posterior

**Qué queremos:** hallar n.

① Partimos de la posterior conjugada

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}
```

</details>

<details>
<summary><b>✅ Solución completa</b></summary>

**Variable:** $`y`$: tiempo de vida de un foco. **Incógnita:** $`n`$

#### 🟠 Paso 1. Coeficiente de variación a priori

**Qué queremos:** hallar α.

① Partimos de la definición

```math
CV=\frac{\sqrt{Var(\theta)}}{E[\theta]}=\frac{\sqrt{\alpha/\beta^2}}{\alpha/\beta}
```

② Tachamos β, que se cancela

```math
CV=\frac{\sqrt{\alpha}/\cancel{\beta}}{\alpha/\cancel{\beta}}=\frac{1}{\sqrt\alpha}
```

③ Reemplazamos y queda

```math
{\color{orange}0.5=\frac1{\sqrt\alpha}\;\Rightarrow\;\alpha=4}
```

#### 🟢 Paso 2. Coeficiente de variación posterior

**Qué queremos:** hallar n.

① Partimos de la posterior conjugada

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}
```

② La misma fórmula, con la forma posterior

```math
{\color{green}CV=\frac{1}{\sqrt{\alpha+n}}}
```

③ Reemplazamos

```math
0.1=\frac{1}{\sqrt{4+n}}\;\Rightarrow\;4+n=100
```

④ Queda (no depende de los datos observados)

```math
\boxed{n=96\text{ focos}}
```

</details>

<details>
<summary><b>✍️ Resolverla yo</b></summary>

#### 🟠 Paso 1. CV de una Gamma

¿Cuál es su coeficiente de variación?

- **A)** $`1/\sqrt\beta`$
- **B)** $`\alpha/\beta`$
- **C)** $`1/\sqrt\alpha`$

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ β se cancela.
- **B)** ❌ Esa es la media.
- **C)** ✅ correcta

</details>

#### 🟠 Paso 2. Priori

Con CV = 0.5, ¿cuánto vale α?

- **A)** 2
- **B)** 0.25
- **C)** 4

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Hay que elevar al cuadrado.
- **B)** ❌ α es el inverso del CV al cuadrado.
- **C)** ✅ correcta

</details>

#### 🟢 Paso 3. Tamaño de muestra

Con CV posterior 0.1, ¿cuántos focos?

- **A)** 100
- **B)** 10
- **C)** 96

<details>
<summary><b>Ver respuesta</b></summary>

- **A)** ❌ Ese es α + n.
- **B)** ❌ La forma es α + n y va dentro de la raíz.
- **C)** ✅ correcta

</details>

</details>

---

[⬅️ Anterior](37-pregunta-12-lamparas-de-proyector.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](39-pregunta-14-predictiva-de-la-suma-y-del-promedio-n.md)

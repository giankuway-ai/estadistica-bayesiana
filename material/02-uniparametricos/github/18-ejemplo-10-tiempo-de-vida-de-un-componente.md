[⬅️ Anterior](17-ejemplo-9-incendios-semanales.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](19-la-receta.md)

# Ejemplo 10: tiempo de vida de un componente

![foto 16](../fotos-revisados/10-261210-WA0004.jpg)

> **Enunciado**
>
> El tiempo de vida de un componente es exponencial$`(\theta)`$, con $`\theta\sim\mathcal G(45,5)`$. En 10 componentes (miles de horas): 0.052 0.105 0.234 0.031 0.061 0.243 0.118 0.173 0.042 0.007.
>
> **1.** Posterior. **2.** Probabilidad de que el tiempo medio de vida sea mayor de 100 horas.

**Variable:** $`y`$: tiempo de vida (miles de horas). $`n=10`$, $`\sum y_i=1.066`$

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal E(\theta)`$ · Exponencial

```math
f(y\mid\theta)=\theta\,e^{-\theta\,y},\qquad y>0
```

**A priori:** $`\theta\sim \mathcal G(\alpha,\,\beta)`$ · Gamma

```math
f(\theta)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\,\theta},\qquad \theta>0
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n\,\theta},\qquad \theta>0
```

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta e^{-\theta y}},\qquad y>0
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\theta^{n}e^{-\theta\sum y_i}
```

③ Identificamos $`n=10`$, $`\sum y_i=1.066`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{10}e^{-1.066\theta}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{5^{45}}{\Gamma(45)}\theta^{45-1}e^{-5\theta}}
```

② Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{44}e^{-5\theta}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal G(\alpha+n,\;\beta+\textstyle\sum y_i)}
```

② Identificamos las partes: $`{\color{orange}\alpha=45,\ \beta=5}`$, $`{\color{teal}n=10,\ \sum y_i=1.066}`$

③ Reemplazamos

```math
\alpha_n={\color{orange}45}+{\color{teal}10}=55,\qquad\beta_n={\color{orange}5}+{\color{teal}1.066}=6.066
```

④ Queda, con su función completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{6.066^{55}}{\Gamma(55)}\theta^{54}e^{-6.066\theta}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** que el tiempo medio $`1/\theta`$ supere 0.1 miles de horas.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(1/\theta>0.1\mid\underline{y})=\Pr(\theta<10\mid\underline{y})}
```

② En R

```r
pgamma(10, 55, 6.066)
#> 0.7832
```

③ Queda

```math
\boxed{{\color{green}\Pr(1/\theta>0.1\mid\underline{y})=\Pr(\theta<10\mid\underline{y})}=0.7832084}
```

---

[⬅️ Anterior](17-ejemplo-9-incendios-semanales.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](19-la-receta.md)

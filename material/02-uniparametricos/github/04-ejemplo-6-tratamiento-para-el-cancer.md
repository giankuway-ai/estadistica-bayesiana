[⬅️ Anterior](03-los-tres-escenarios-de-la-predictiva.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](05-ejemplo-6-predictiva-posterior.md)

# Ejemplo 6: tratamiento para el cáncer

> **Enunciado**
>
> $`\theta`$: proporción de pacientes con el nuevo tratamiento que sobreviven más de seis meses, con $`\theta\sim`$ BE(3, 7). De 15 pacientes, 9 sobrevivieron.
>
> **1.** Hallar la posterior. **2.** Probabilidad posterior de que la proporción sea mayor del 60%.

**Variable:** $`y=1`$ si el paciente sobrevive más de 6 meses, $`0`$ si no. $`\underline{y}=(y_1,\dots,y_{15})`$, $`\sum y_i=9`$

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal B(\theta)`$ · Bernoulli (es la Binomial con n = 1)

```math
f(y\mid\theta)=\theta^{y}\,(1-\theta)^{1-y},\qquad y\in\{0,1\}
```

**A priori:** $`\theta\sim \mathcal{BE}(\alpha,\,\beta)`$ · Beta

```math
f(\theta)=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\,\theta^{\alpha-1}(1-\theta)^{\beta-1},\qquad 0\le\theta\le1
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal{BE}(\alpha_n,\,\beta_n)`$ · Beta

```math
f(\theta\mid\underline{y})=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1},\qquad 0\le\theta\le1
```

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y\in\{0,1\}
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}=\theta^{9}(1-\theta)^{6}
```

③ Identificamos los datos: $`n=15`$, $`\sum y_i=9`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{9}(1-\theta)^{6}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{\Gamma(3+7)}{\Gamma(3)\Gamma(7)}\theta^{3-1}(1-\theta)^{7-1}}
```

② Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{2}(1-\theta)^{6}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal{BE}(\alpha+\textstyle\sum y_i,\;\beta+n-\sum y_i)}
```

② Identificamos las partes: $`{\color{orange}\alpha=3,\ \beta=7}`$, $`{\color{teal}n=15,\ \sum y_i=9}`$

③ Reemplazamos

```math
\alpha_n={\color{orange}3}+{\color{teal}9}=12,\qquad\beta_n={\color{orange}7}+{\color{teal}15-9}=13
```

④ Queda, con su función completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\Gamma(25)}{\Gamma(12)\Gamma(13)}\theta^{11}(1-\theta)^{12}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** que la proporción supere 0.6.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta>0.6\mid\underline{y})}
```

② En R

```r
1 - pbeta(0.6, 12, 13)
#> 0.1143
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta>0.6\mid\underline{y})}=0.1142651}
```

---

[⬅️ Anterior](03-los-tres-escenarios-de-la-predictiva.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](05-ejemplo-6-predictiva-posterior.md)

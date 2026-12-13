[⬅️ Anterior](16-ejemplo-8-maquina-empaquetadora.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](18-ejemplo-10-tiempo-de-vida-de-un-componente.md)

# Ejemplo 9: incendios semanales

> **Enunciado**
>
> Los incendios semanales son Poisson$`(\theta)`$, con $`\theta\sim\mathcal G(2,1)`$. En 10 semanas hubo 4.
>
> **1.** Posterior. **2.** Probabilidad de que el promedio semanal sea menor que uno. **3.** Probabilidad de menos de tres incendios la siguiente semana.

**Variable:** $`y`$: incendios por semana. $`n=10`$, $`\sum y_i=4`$

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal P(\theta)`$ · Poisson

```math
f(y\mid\theta)=\frac{\theta^{y}\,e^{-\theta}}{y!},\qquad y=0,1,2,\dots
```

**A priori:** $`\theta\sim \mathcal G(\alpha,\,\beta)`$ · Gamma

```math
f(\theta)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\theta^{\alpha-1}e^{-\beta\,\theta},\qquad \theta>0
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n\,\theta},\qquad \theta>0
```

**Predictiva:** $`\tilde y\mid\underline{y}\sim \mathcal{BN}(\alpha_n,\,\beta_n)`$ · Binomial negativa

```math
f(\tilde y\mid\underline{y})=\binom{\tilde y+\alpha_n-1}{\alpha_n-1}\left(\frac{\beta_n}{\beta_n+1}\right)^{\alpha_n}\left(\frac{1}{\beta_n+1}\right)^{\tilde y},\qquad \tilde y=0,1,2,\dots
```

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\theta)=\frac{\theta^{y}e^{-\theta}}{y!}},\qquad y=0,1,2,\dots
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\frac{\theta^{\sum y_i}e^{-n\theta}}{\prod y_i!}
```

③ Tachamos $`\prod y_i!`$ (no depende de $`\theta`$) e identificamos $`n=10`$, $`\sum y_i=4`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \theta^{4}e^{-10\theta}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{1^{2}}{\Gamma(2)}\theta^{2-1}e^{-1\theta}}
```

② Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{1}e^{-1\theta}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal G(\alpha+\textstyle\sum y_i,\;\beta+n)}
```

② Identificamos las partes: $`{\color{orange}\alpha=2,\ \beta=1}`$, $`{\color{teal}n=10,\ \sum y_i=4}`$

③ Reemplazamos

```math
\alpha_n={\color{orange}2}+{\color{teal}4}=6,\qquad\beta_n={\color{orange}1}+{\color{teal}10}=11
```

④ Queda, con su función completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{11^{6}}{\Gamma(6)}\theta^{5}e^{-11\theta}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** que la tasa sea menor que 1.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta<1\mid\underline{y})}
```

② En R

```r
pgamma(1, 6, 11)
#> 0.9625
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta<1\mid\underline{y})}=0.9624802}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** los incendios de la **próxima** semana.

① Partimos de la fórmula

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^\infty{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

② Fundamental de lo nuevo

```math
{\color{blue}\tilde y\mid\theta\sim\mathcal P(\theta)}
```

③ Con posterior Gamma, la integral es una binomial negativa

```math
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal{BN}(6,\,11)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\binom{\tilde y+6-1}{6-1}\left(\frac{11}{11+1}\right)^{6}\left(\frac{1}{11+1}\right)^{\tilde y}}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y<3\mid\underline{y})}
```

② En R, `pnbinom` recibe `size` = αₙ y `prob` = tasa/(tasa+1)

```r
pnbinom(2, size = 6, prob = 11 / (11 + 1))
#> 0.9765
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y<3\mid\underline{y})}=0.9764601}
```

---

[⬅️ Anterior](16-ejemplo-8-maquina-empaquetadora.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](18-ejemplo-10-tiempo-de-vida-de-un-componente.md)

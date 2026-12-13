[⬅️ Anterior](04-ejemplo-6-tratamiento-para-el-cancer.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](06-variable-dist-fundamental-y-f-v.md)

# Ejemplo 6: predictiva posterior

![foto 3](../fotos-revisados/16-261210-WA0018.jpg)

> **Enunciado**
>
> **3.** ¿Cuál es la probabilidad de que en una nueva muestra de 5 pacientes solo 2 sobrevivan más de seis meses?

**📌 Recordatorio: distribuciones que se usan**

**Predictiva:** $`\tilde y\mid\underline{y}\sim \mathcal{BB}(m,\,\alpha_n,\,\beta_n)`$ · Beta-binomial

```math
f(\tilde y\mid\underline{y})=\frac{\Gamma(m+1)}{\Gamma(\tilde y+1)\Gamma(m-\tilde y+1)}\cdot\frac{\Gamma(\alpha_n+\tilde y)\Gamma(m+\beta_n-\tilde y)}{\Gamma(\alpha_n+\beta_n+m)}\cdot\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)},\qquad \tilde y=0,1,\dots,m
```

#### 🟣 Paso 1. Predictiva posterior

**Qué queremos:** cuántos éxitos habrá en una **nueva** muestra de 5.

① Partimos de la fórmula (θ continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_0^1{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

② La fundamental de lo nuevo es la suma de 5 Bernoulli

```math
{\color{blue}\tilde y=\sum_{i=1}^{5}\tilde y_i\mid\theta\sim\mathcal{BI}(5,\theta)}
```

③ Con posterior Beta, esa integral es una Beta-binomial

```math
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal{BB}(5,\,12,\,13)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\binom{5}{\tilde y}\frac{B(12+\tilde y,\;13+5-\tilde y)}{B(12,\,13)}},\quad\tilde y=0,\dots,5
```

#### 🟣 Paso 2. Probabilidad predictiva

**Qué queremos:** que solo 2 de los 5 sobrevivan más de seis meses.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y=2\mid\underline{y})}
```

② Sumamos en R los valores que cumplen

```r
y <- 0:5
p <- choose(5, y) * beta(12 + y, 13 + 5 - y) / beta(12, 13)
sum(p[y == 2])
#> 0.2989
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y=2\mid\underline{y})}=0.2988506}
```

---

[⬅️ Anterior](04-ejemplo-6-tratamiento-para-el-cancer.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](06-variable-dist-fundamental-y-f-v.md)

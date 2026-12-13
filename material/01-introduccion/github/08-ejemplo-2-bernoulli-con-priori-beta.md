[⬅️ Anterior](07-las-etapas-del-profesor.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](09-ejemplo-3-poisson-con-priori-gamma.md)

# Ejemplo 2: Bernoulli con priori Beta

![foto 4](../fotos-revisados/05-261203-WA0137.jpg)

**Variable**

$`y`$: resultado de un ensayo (1 = éxito, 0 = fracaso).

```math
\underline{y}=(y_1,y_2,\dots,y_n)
```

**Dominio:** $`y\in\{0,1\}`$. **Parámetro:** $`\theta`$, probabilidad de éxito, $`0\le\theta\le1`$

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
{\color{blue}f(y\mid\theta)=\theta^{y}(1-\theta)^{1-y}},\qquad y=0,1
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\theta\mid\underline{y})}={\color{blue}\theta^{y_1}(1-\theta)^{1-y_1}}\cdot{\color{blue}\theta^{y_2}(1-\theta)^{1-y_2}}\cdots{\color{blue}\theta^{y_n}(1-\theta)^{1-y_n}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\theta^{y_1+y_2+\dots+y_n}(1-\theta)^{(1-y_1)+(1-y_2)+\dots+(1-y_n)}
```

④ Tachamos: **nada**, todos los términos dependen del parámetro

⑤ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})=\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos. Solo importa la parte que tiene $`\theta`$.

① Partimos de la Beta completa

```math
{\color{orange}f(\theta)=\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}\,\theta^{\alpha-1}(1-\theta)^{\beta-1}}\qquad 0\le\theta\le1
```

② Tachamos la constante: **no depende de** $`\theta`$

```math
{\color{orange}f(\theta)}=\cancel{\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}}\;{\color{orange}\theta^{\alpha-1}(1-\theta)^{\beta-1}}
```

③ Queda (al quitar la constante, el = pasa a ∝)

```math
\boxed{{\color{orange}f(\theta)\propto \theta^{\alpha-1}(1-\theta)^{\beta-1}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$, que todavía no conocemos: lo que se sabe de $`\theta`$ después de ver los datos.

① Partimos del teorema de Bayes

```math
{\color{green}f(\theta\mid\underline{y})}=\frac{{\color{teal}L(\theta\mid\underline{y})}\;{\color{orange}f(\theta)}}{f(\underline{y})}
```

② Tachamos el denominador: **no depende de** $`\theta`$

```math
{\color{green}f(\theta\mid\underline{y})}=\frac{{\color{teal}L(\theta\mid\underline{y})}\;{\color{orange}f(\theta)}}{\cancel{f(\underline{y})}}
```

```math
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}L(\theta\mid\underline{y})}\cdot{\color{orange}f(\theta)}
```

③ Reemplazamos con lo que salió de los pasos 2 y 3

```math
{\color{green}f(\theta\mid\underline{y})}\propto{\color{teal}\theta^{\sum y_i}(1-\theta)^{n-\sum y_i}}\cdot{\color{orange}\theta^{\alpha-1}(1-\theta)^{\beta-1}}
```

④ Juntamos los términos de la misma base (se suman los exponentes)

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{{\color{teal}\sum y_i}+{\color{orange}\alpha}-1}(1-\theta)^{{\color{teal}n-\sum y_i}+{\color{orange}\beta}-1}
```

```math
{\color{green}f(\theta\mid\underline{y})}\propto \theta^{({\color{orange}\alpha}+{\color{teal}\sum y_i})-1}(1-\theta)^{({\color{orange}\beta}+{\color{teal}n-\sum y_i})-1}
```

⑤ Queda: es el núcleo de una Beta: se leen los parámetros en los exponentes

```math
\boxed{{\color{green}\theta\mid\underline{y}\sim \mathcal{BE}(\alpha_n={\color{orange}\alpha}+{\color{teal}\textstyle\sum y_i},\;\beta_n={\color{orange}\beta}+{\color{teal}n-\textstyle\sum y_i})}}
```

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1}}
```

---

[⬅️ Anterior](07-las-etapas-del-profesor.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](09-ejemplo-3-poisson-con-priori-gamma.md)

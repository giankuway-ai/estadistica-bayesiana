[⬅️ Anterior](08-ejemplo-2-bernoulli-con-priori-beta.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](10-definicion.md)

# Ejemplo 3: Poisson con priori Gamma

![foto 5](../fotos-revisados/08-261203-WA0132.jpg)

**Variable**

$`y`$: número de eventos ocurridos en un intervalo.

```math
\underline{y}=(y_1,y_2,\dots,y_n)
```

**Dominio:** $`y\in\{0,1,2,\dots\}`$. **Parámetro:** $`\lambda`$, número medio de eventos, $`\lambda>0`$

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\lambda\sim \mathcal P(\lambda)`$ · Poisson

```math
f(y\mid\lambda)=\frac{\lambda^{y}\,e^{-\lambda}}{y!},\qquad y=0,1,2,\dots
```

**A priori:** $`\lambda\sim \mathcal G(\alpha,\,\beta)`$ · Gamma

```math
f(\lambda)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}\,\lambda^{\alpha-1}e^{-\beta\,\lambda},\qquad \lambda>0
```

**Posterior:** $`\lambda\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\lambda\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\lambda^{\alpha_n-1}e^{-\beta_n\,\lambda},\qquad \lambda>0
```

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de

```math
{\color{blue}f(y\mid\lambda)=\frac{e^{-\lambda}\lambda^{y}}{y!}},\qquad y=0,1,2,\dots
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\lambda`$.

① Partimos del producto de las fundamentales (las observaciones son independientes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \lambda)}
```

② Reemplazamos la fundamental, una vez por observación

```math
{\color{teal}L(\lambda\mid\underline{y})}={\color{blue}\frac{e^{-\lambda}\lambda^{y_1}}{y_1!}}\cdot{\color{blue}\frac{e^{-\lambda}\lambda^{y_2}}{y_2!}}\cdots{\color{blue}\frac{e^{-\lambda}\lambda^{y_n}}{y_n!}}
```

③ Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\lambda\mid\underline{y})}=\frac{e^{-n\lambda}\lambda^{\sum y_i}}{\prod y_i!}
```

④ Tachamos lo que **no depende de** $`\lambda`$ (el producto de factoriales), y el = pasa a ∝

```math
{\color{teal}L(\lambda\mid\underline{y})}=\frac{{\color{teal}e^{-n\lambda}\lambda^{\sum y_i}}}{\cancel{\prod y_i!}}
```

⑤ Queda

```math
\boxed{{\color{teal}L(\lambda\mid\underline{y})\propto e^{-n\lambda}\lambda^{\sum y_i}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\lambda`$ antes de ver los datos. Solo importa la parte que tiene $`\lambda`$.

① Partimos de la Gamma completa

```math
{\color{orange}f(\lambda)=\frac{\beta^\alpha}{\Gamma(\alpha)}\,\lambda^{\alpha-1}e^{-\beta\lambda}}\qquad \lambda>0
```

② Tachamos la constante: **no depende de** $`\lambda`$

```math
{\color{orange}f(\lambda)}=\cancel{\frac{\beta^\alpha}{\Gamma(\alpha)}}\;{\color{orange}\lambda^{\alpha-1}e^{-\beta\lambda}}
```

③ Queda (al quitar la constante, el = pasa a ∝)

```math
\boxed{{\color{orange}f(\lambda)\propto \lambda^{\alpha-1}e^{-\beta\lambda}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\lambda\mid\underline{y})}`$, que todavía no conocemos: lo que se sabe de $`\lambda`$ después de ver los datos.

① Partimos del teorema de Bayes

```math
{\color{green}f(\lambda\mid\underline{y})}=\frac{{\color{teal}L(\lambda\mid\underline{y})}\;{\color{orange}f(\lambda)}}{f(\underline{y})}
```

② Tachamos el denominador: **no depende de** $`\lambda`$

```math
{\color{green}f(\lambda\mid\underline{y})}=\frac{{\color{teal}L(\lambda\mid\underline{y})}\;{\color{orange}f(\lambda)}}{\cancel{f(\underline{y})}}
```

```math
{\color{green}f(\lambda\mid\underline{y})}\propto{\color{teal}L(\lambda\mid\underline{y})}\cdot{\color{orange}f(\lambda)}
```

③ Reemplazamos con lo que salió de los pasos 2 y 3

```math
{\color{green}f(\lambda\mid\underline{y})}\propto{\color{teal}e^{-n\lambda}\lambda^{\sum y_i}}\cdot{\color{orange}\lambda^{\alpha-1}e^{-\beta\lambda}}
```

④ Juntamos los términos de la misma base (se suman los exponentes)

```math
{\color{green}f(\lambda\mid\underline{y})}\propto \lambda^{{\color{teal}\sum y_i}+{\color{orange}\alpha}-1}\,e^{-{\color{teal}n}\lambda-{\color{orange}\beta}\lambda}
```

```math
{\color{green}f(\lambda\mid\underline{y})}\propto \lambda^{({\color{orange}\alpha}+{\color{teal}\sum y_i})-1}\,e^{-({\color{orange}\beta}+{\color{teal}n})\lambda}
```

⑤ Queda: es el núcleo de una Gamma

```math
\boxed{{\color{green}\lambda\mid\underline{y}\sim \mathcal G(\alpha_n={\color{orange}\alpha}+{\color{teal}\textstyle\sum y_i},\;\beta_n={\color{orange}\beta}+{\color{teal}n})}}
```

```math
{\color{green}f(\lambda\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\lambda^{\alpha_n-1}e^{-\beta_n \lambda}}
```

---

[⬅️ Anterior](08-ejemplo-2-bernoulli-con-priori-beta.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](10-definicion.md)

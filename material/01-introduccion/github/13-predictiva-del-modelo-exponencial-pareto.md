[⬅️ Anterior](12-ejemplo-5-predictiva-del-modelo-poisson-binomial-n.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](14-pregunta-1-hemofilia.md)

# Predictiva del modelo exponencial (Pareto)

![foto 9](../fotos-revisados/09-261210-WA0017.jpg)

**Variable**

$`\tilde y`$: nueva observación del tiempo hasta que ocurre un evento.

```math
\underline{y}=(y_1,y_2,\dots,y_n)
```

**Dominio:** $`\tilde y>0`$. **Parámetro:** $`\theta`$, tasa, $`\theta>0`$

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`\tilde y\mid\theta\sim \mathcal E(\theta)`$ · Exponencial

```math
f(\tilde y\mid\theta)=\theta\,e^{-\theta\,\tilde y},\qquad \tilde y>0
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n\,\theta},\qquad \theta>0
```

**Resultado:** $`\tilde w\mid\underline{y}\sim \text{Pareto}(\alpha_n,\,\beta_n)`$ · Pareto · *no está en la lista de Gelman*

```math
f(\tilde w\mid\underline{y})=\frac{\alpha_n\,\beta_n^{\alpha_n}}{\tilde w^{\alpha_n+1}},\qquad \tilde w>\beta_n
```

#### 🔵 Paso 1. Dist. fundamental de lo nuevo

**Qué queremos:** cómo se genera la observación **nueva**.

① Partimos de

```math
{\color{blue}f(\tilde y\mid\theta)=\theta e^{-\theta\tilde y}},\qquad\tilde y>0
```

#### 🟢 Paso 2. Dist. posterior

**Qué queremos:** la posterior de la tasa.

① Partimos de la Gamma completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}
```

#### 🟣 Paso 3. Dist. predictiva posterior

**Qué queremos:** cómo se comportará algo **nuevo**, sin que aparezca el parámetro.

① Partimos de la fórmula (parámetro continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}f(\tilde y\mid \theta)}\;{\color{green}f(\theta\mid\underline{y})}\;d\theta
```

② Reemplazamos: la fundamental de $`\tilde y`$ y la posterior

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}\theta e^{-\theta\tilde y}}\cdot{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\theta^{\alpha_n-1}e^{-\beta_n \theta}}\,d\theta
```

③ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty{\color{blue}\theta e^{-\theta\tilde y}}\,{\color{green}\theta^{\alpha_n-1}e^{-\beta_n\theta}}\,d\theta
```

④ Juntamos lo que quedó adentro

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\theta^{(\alpha_n+1)-1}\,e^{-({\color{blue}\tilde y}+{\color{green}\beta_n})\theta}\,d\theta
```

⑤ La integral: adentro quedó la forma de una Gamma, $`\theta^{a-1}e^{-b\theta}`$, con $`a=\alpha_n+1`$ y $`b=\tilde y+\beta_n`$, y se sabe que

```math
\int_0^\infty \theta^{a-1}e^{-b\theta}\,d\theta=\frac{\Gamma(a)}{b^a}
```

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\alpha_n+1)}{(\tilde y+\beta_n)^{\alpha_n+1}}
```

⑥ Reemplazamos $`\Gamma(\alpha_n+1)=\alpha_n\,\Gamma(\alpha_n)`$

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\alpha_n\Gamma(\alpha_n)}{(\tilde y+\beta_n)^{\alpha_n+1}}
```

⑦ Tachamos lo que está **arriba y abajo** (se simplifica, el = se mantiene)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{\beta_n^{\alpha_n}}{\cancel{\Gamma(\alpha_n)}}\cdot\frac{\alpha_n\cancel{\Gamma(\alpha_n)}}{(\tilde y+\beta_n)^{\alpha_n+1}}
```

⑧ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde y+\beta_n)^{\alpha_n+1}}}},\quad\tilde y>0
```

#### 🟣 Paso 4. Cambio de variable

**Qué queremos:** la distribución de $`\tilde w`$, una transformación de $`\tilde y`$.

① Partimos de la fórmula del cambio de variable

```math
f(\tilde w\mid\underline{y})={\color{purple}f_{\tilde y}\big(\tilde y(\tilde w)\mid\underline{y}\big)}\left|\frac{d\tilde y}{d\tilde w}\right|
```

② Reemplazamos: primero se despeja $`\tilde y`$ y se deriva

```math
\tilde y=\tilde w-\beta_n,\qquad \frac{d\tilde y}{d\tilde w}=1
```

```math
f(\tilde w\mid\underline{y})={\color{purple}\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde w-\beta_n+\beta_n)^{\alpha_n+1}}}
```

③ Tachamos lo que se anula o se simplifica

```math
f(\tilde w\mid\underline{y})={\color{purple}\frac{\alpha_n\beta_n^{\alpha_n}}{(\tilde w\,\cancel{-\beta_n}\,\cancel{+\beta_n})^{\alpha_n+1}}}
```

④ Queda

```math
\boxed{{\color{purple}\tilde w\mid\underline{y}\sim\text{Pareto}(\alpha_n,\beta_n)}},\qquad\tilde w>\beta_n
```

---

[⬅️ Anterior](12-ejemplo-5-predictiva-del-modelo-poisson-binomial-n.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](14-pregunta-1-hemofilia.md)

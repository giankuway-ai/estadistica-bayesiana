[⬅️ Anterior](10-definicion.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](12-ejemplo-5-predictiva-del-modelo-poisson-binomial-n.md)

# Ejemplo 4: predictiva del modelo Bernoulli

> [!note] Desarrollo añadido en la revisión: no apareció en las fotos transcritas.

**Variable**

$`\tilde y`$: resultado de un nuevo ensayo (1 = éxito, 0 = fracaso).

```math
\underline{y}=(y_1,y_2,\dots,y_n)
```

**Dominio:** $`\tilde y\in\{0,1\}`$

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`\tilde y\mid\theta\sim \mathcal B(\theta)`$ · Bernoulli (es la Binomial con n = 1)

```math
f(\tilde y\mid\theta)=\theta^{\tilde y}\,(1-\theta)^{1-\tilde y},\qquad \tilde y\in\{0,1\}
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal{BE}(\alpha_n,\,\beta_n)`$ · Beta

```math
f(\theta\mid\underline{y})=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1},\qquad 0\le\theta\le1
```

**Predictiva:** $`\tilde y\mid\underline{y}\sim \mathcal B(\frac{\alpha_n}{\alpha_n+\beta_n})`$ · Bernoulli (es la Binomial con n = 1)

```math
f(\tilde y\mid\underline{y})=\left(\frac{\alpha_n}{\alpha_n+\beta_n}\right)^{\tilde y}\,(1-\frac{\alpha_n}{\alpha_n+\beta_n})^{1-\tilde y},\qquad \tilde y\in\{0,1\}
```

#### 🔵 Paso 1. Dist. fundamental de lo nuevo

**Qué queremos:** cómo se genera el ensayo **nuevo**. Escenario: una observación.

① Partimos de

```math
{\color{blue}f(\tilde y\mid\theta)=\theta^{\tilde y}(1-\theta)^{1-\tilde y}},\qquad\tilde y=0,1
```

#### 🟢 Paso 2. Dist. posterior

**Qué queremos:** reutilizar lo que salió en el ejemplo 2.

① Partimos de la posterior completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1}}
```

#### 🟣 Paso 3. Dist. predictiva posterior

**Qué queremos:** cómo se comportará algo **nuevo**, sin que aparezca el parámetro.

① Partimos de la fórmula (parámetro continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^1{\color{blue}f(\tilde y\mid \theta)}\;{\color{green}f(\theta\mid\underline{y})}\;d\theta
```

② Reemplazamos: la fundamental de $`\tilde y`$ y la posterior

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^1{\color{blue}\theta^{\tilde y}(1-\theta)^{1-\tilde y}}\cdot{\color{green}\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\,\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1}}\,d\theta
```

③ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{green}\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}}\int_{0}^1{\color{blue}\theta^{\tilde y}(1-\theta)^{1-\tilde y}}\,{\color{green}\theta^{\alpha_n-1}(1-\theta)^{\beta_n-1}}\,d\theta
```

④ Juntamos lo que quedó adentro

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{green}\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}}\int_{0}^1\theta^{(\alpha_n+\tilde y)-1}(1-\theta)^{(\beta_n+1-\tilde y)-1}\,d\theta
```

⑤ La integral: quedó la forma de una Beta con $`a=\alpha_n+\tilde y`$ y $`b=\beta_n+1-\tilde y`$, y se sabe que

```math
\int_0^1\theta^{a-1}(1-\theta)^{b-1}d\theta=\frac{\Gamma(a)\Gamma(b)}{\Gamma(a+b)}
```

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\cdot\frac{\Gamma(\alpha_n+\tilde y)\,\Gamma(\beta_n+1-\tilde y)}{\Gamma(\alpha_n+\beta_n+1)}
```

⑥ Evaluamos en $`\tilde y=1`$ usando $`\Gamma(a+1)=a\,\Gamma(a)`$

```math
{\color{purple}f(1\mid\underline{y})}=\frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)}\cdot\frac{\alpha_n\Gamma(\alpha_n)\,\Gamma(\beta_n)}{(\alpha_n+\beta_n)\Gamma(\alpha_n+\beta_n)}
```

⑦ Tachamos las gammas que están arriba y abajo

```math
{\color{purple}f(1\mid\underline{y})}=\frac{\cancel{\Gamma(\alpha_n+\beta_n)}}{\cancel{\Gamma(\alpha_n)}\,\cancel{\Gamma(\beta_n)}}\cdot\frac{\alpha_n\cancel{\Gamma(\alpha_n)}\,\cancel{\Gamma(\beta_n)}}{(\alpha_n+\beta_n)\cancel{\Gamma(\alpha_n+\beta_n)}}=\frac{\alpha_n}{\alpha_n+\beta_n}
```

⑧ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=\left(\frac{\alpha_n}{\alpha_n+\beta_n}\right)^{\tilde y}\left(\frac{\beta_n}{\alpha_n+\beta_n}\right)^{1-\tilde y}}},\quad\tilde y=0,1
```

```math
\boxed{{\color{purple}\tilde y\mid\underline{y}\sim\mathcal B\left(\frac{\alpha_n}{\alpha_n+\beta_n}\right)}}
```

---

[⬅️ Anterior](10-definicion.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](12-ejemplo-5-predictiva-del-modelo-poisson-binomial-n.md)

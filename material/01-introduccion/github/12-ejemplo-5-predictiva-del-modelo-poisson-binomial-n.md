[⬅️ Anterior](11-ejemplo-4-predictiva-del-modelo-bernoulli.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](13-predictiva-del-modelo-exponencial-pareto.md)

# Ejemplo 5: predictiva del modelo Poisson (binomial negativa)

![foto 8](../fotos-revisados/11-261203-WA0134.jpg)

**Variable**

$`\tilde y`$: número total de eventos en $`m`$ nuevas observaciones.

```math
\underline{y}=(y_1,y_2,\dots,y_n),\qquad \tilde y=\sum_{i=1}^m\tilde y_i
```

**Dominio:** $`\tilde y\in\{0,1,2,\dots\}`$

Se quiere el total $`\tilde y=\sum_{i=1}^m\tilde y_i`$.

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`\tilde y\mid\lambda\sim \mathcal P(m\lambda)`$ · Poisson

```math
f(\tilde y\mid\lambda)=\frac{m\lambda^{\tilde y}\,e^{-m\lambda}}{\tilde y!},\qquad \tilde y=0,1,2,\dots
```

**Posterior:** $`\lambda\mid\underline{y}\sim \mathcal G(\alpha_n,\,\beta_n)`$ · Gamma

```math
f(\lambda\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\lambda^{\alpha_n-1}e^{-\beta_n\,\lambda},\qquad \lambda>0
```

**Predictiva:** $`\tilde y\mid\underline{y}\sim \mathcal{BN}(\alpha_n,\,\beta_n/m)`$ · Binomial negativa

```math
f(\tilde y\mid\underline{y})=\binom{\tilde y+\alpha_n-1}{\alpha_n-1}\left(\frac{\beta_n/m}{\beta_n/m+1}\right)^{\alpha_n}\left(\frac{1}{\beta_n/m+1}\right)^{\tilde y},\qquad \tilde y=0,1,2,\dots
```

#### 🔵 Paso 1. Dist. fundamental de lo nuevo

**Qué queremos:** el **total** de $`m`$ observaciones nuevas. Escenario: la suma, por eso es $`\mathcal P(m\lambda)`$.

① Partimos de

```math
{\color{blue}f(\tilde y\mid\lambda)=\frac{e^{-m\lambda}(m\lambda)^{\tilde y}}{\tilde y!}},\qquad\tilde y=0,1,2,\dots
```

#### 🟢 Paso 2. Dist. posterior

**Qué queremos:** reutilizar lo que salió en el ejemplo 3.

① Partimos de la posterior completa

```math
{\color{green}f(\lambda\mid\underline{y})=\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\lambda^{\alpha_n-1}e^{-\beta_n \lambda}}
```

#### 🟣 Paso 3. Dist. predictiva posterior

**Qué queremos:** cómo se comportará algo **nuevo**, sin que aparezca el parámetro.

① Partimos de la fórmula (parámetro continuo: integral)

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}f(\tilde y\mid \lambda)}\;{\color{green}f(\lambda\mid\underline{y})}\;d\lambda
```

② Reemplazamos: la fundamental de $`\tilde y`$ y la posterior

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{0}^\infty{\color{blue}\frac{e^{-m\lambda}(m\lambda)^{\tilde y}}{\tilde y!}}\cdot{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\,\lambda^{\alpha_n-1}e^{-\beta_n \lambda}}\,d\lambda
```

③ Tachamos: **nada todavía**. Lo que no tiene el parámetro no se tacha, **sale de la integral**

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{blue}\frac{m^{\tilde y}}{\tilde y!}}\,{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty{\color{blue}e^{-m\lambda}\lambda^{\tilde y}}\,{\color{green}\lambda^{\alpha_n-1}e^{-\beta_n\lambda}}\,d\lambda
```

④ Juntamos lo que quedó adentro

```math
{\color{purple}f(\tilde y\mid\underline{y})}={\color{blue}\frac{m^{\tilde y}}{\tilde y!}}\,{\color{green}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}}\int_{0}^\infty\lambda^{(\tilde y+\alpha_n)-1}\,e^{-({\color{blue}m}+{\color{green}\beta_n})\lambda}\,d\lambda
```

⑤ La integral: adentro quedó la forma de una Gamma, $`\lambda^{a-1}e^{-b\lambda}`$, con $`a=\tilde y+\alpha_n`$ y $`b=m+\beta_n`$, y se sabe que

```math
\int_0^\infty \lambda^{a-1}e^{-b\lambda}\,d\lambda=\frac{\Gamma(a)}{b^a}
```

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\frac{m^{\tilde y}}{\tilde y!}\frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)}\cdot\frac{\Gamma(\tilde y+\alpha_n)}{(m+\beta_n)^{\tilde y+\alpha_n}}
```

⑥ Ordenamos: con $`\alpha_n`$ entero las gammas forman un combinatorio, y se separa la potencia de $`(m+\beta_n)`$

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\underbrace{\frac{\Gamma(\tilde y+\alpha_n)}{\tilde y!\,\Gamma(\alpha_n)}}_{\binom{\tilde y+\alpha_n-1}{\alpha_n-1}}\left(\frac{\beta_n}{m+\beta_n}\right)^{\alpha_n}\left(\frac{m}{m+\beta_n}\right)^{\tilde y}
```

⑦ Dividimos arriba y abajo entre $`m`$

```math
\frac{\beta_n}{m+\beta_n}=\frac{\beta_n/m}{1+\beta_n/m},\qquad\frac{m}{m+\beta_n}=\frac{1}{1+\beta_n/m}
```

⑧ Queda

```math
\boxed{{\color{purple}f(\tilde y\mid\underline{y})=\binom{\tilde y+\alpha_n-1}{\alpha_n-1}\left(\frac{\beta_n/m}{\beta_n/m+1}\right)^{\alpha_n}\left(\frac{1}{\beta_n/m+1}\right)^{\tilde y}}}
```

```math
\boxed{{\color{purple}\tilde y\mid\underline{y}\sim\mathcal{BN}\left(\alpha_n,\;\frac{\beta_n}{m}\right)}}
```

---

[⬅️ Anterior](11-ejemplo-4-predictiva-del-modelo-bernoulli.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](13-predictiva-del-modelo-exponencial-pareto.md)

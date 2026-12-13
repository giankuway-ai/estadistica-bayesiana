[⬅️ Anterior](12-predictiva-posterior-resultado.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](14-f-v-priori-y-posterior.md)

# Ejemplo 7: presión sanguínea

> **Enunciado**
>
> El cambio en la presión sanguínea (mmHg) tras tomar una droga es normal con varianza 25. En 8 pacientes: 3.7, −6.7, 10.5, −6.1, −17.6, 2.3, −7.9, −8.9. Priori $`\theta\sim N(0,100)`$.
>
> **1.** Posterior. **2.** Probabilidad de que el cambio promedio sea menor que cero. **3.** Predictiva de un nuevo paciente y probabilidad de que la droga le baje la presión.

**Variable:** $`y`$: cambio en la presión (negativo = bajó). $`n=8`$, $`\bar y=-3.84`$

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\theta\sim \mathcal N(\theta,\,\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\theta)=\frac{1}{\sqrt{2\pi\,\sigma^2}}\exp\left\{-\frac{(y-\theta)^2}{2\,\sigma^2}\right\},\qquad y\in\mathbb R
```

**A priori:** $`\theta\sim \mathcal N(\mu_0,\,\tau_0^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(\theta)=\frac{1}{\sqrt{2\pi\,\tau_0^2}}\exp\left\{-\frac{(\theta-\mu_0)^2}{2\,\tau_0^2}\right\},\qquad \theta\in\mathbb R
```

**Posterior:** $`\theta\mid\underline{y}\sim \mathcal N(\mu_n,\,\tau_n^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(\theta\mid\underline{y})=\frac{1}{\sqrt{2\pi\,\tau_n^2}}\exp\left\{-\frac{(\theta-\mu_n)^2}{2\,\tau_n^2}\right\},\qquad \theta\in\mathbb R
```

**Predictiva (una):** $`\tilde y\mid\underline{y}\sim \mathcal N(\mu_n,\,\tau_n^2+\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(\tilde y\mid\underline{y})=\frac{1}{\sqrt{2\pi\,\tau_n^2+\sigma^2}}\exp\left\{-\frac{(\tilde y-\mu_n)^2}{2\,\tau_n^2+\sigma^2}\right\},\qquad \tilde y\in\mathbb R
```

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de la normal con $`\sigma^2=25`$ conocida

```math
{\color{blue}f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{(y-\theta)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\theta`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\theta\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \theta)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\theta\mid\underline{y})}\propto\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}\propto\exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}
```

③ Tachamos $`\sum y_i^2`$ (no depende de $`\theta`$) e identificamos $`n=8`$, $`\bar y=-3.8375`$

④ Queda

```math
\boxed{{\color{teal}L(\theta\mid\underline{y})\propto \exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)\right\}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\theta`$ antes de ver los datos.

① Partimos de la función completa

```math
{\color{orange}f(\theta)=\frac{1}{\sqrt{2\pi\cdot 100}}\exp\left\{-\frac{(\theta-(0))^2}{2\cdot 100}\right\}}
```

② Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\theta)\propto \exp\left\{-\frac{(\theta-(0))^2}{2\cdot 100}\right\}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\theta\mid\underline{y})}`$: lo que se sabe de $`\theta`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\theta\mid\underline{y}\sim\mathcal N(\mu_n,\tau_n^2),\quad \tau_n^2=\left(\frac1{\tau_0^2}+\frac{n}{\sigma^2}\right)^{-1},\;\;\mu_n=\tau_n^2\left(\frac{\mu_0}{\tau_0^2}+\frac{n\bar y}{\sigma^2}\right)}
```

② Identificamos las partes: $`{\color{orange}\mu_0=0,\ \tau_0^2=100}`$, $`{\color{teal}n=8,\ \bar y=-3.8375}`$, $`{\color{blue}\sigma^2=25}`$

③ Reemplazamos

```math
\tau_n^2=\left(\frac{1}{{\color{orange}100}}+\frac{{\color{teal}8}}{{\color{blue}25}}\right)^{-1}=3.03030303,\qquad\mu_n=-3.7212121
```

④ Queda, con su función completa

```math
{\color{green}f(\theta\mid\underline{y})=\frac{1}{\sqrt{2\pi\cdot3.03030303}}\exp\left\{-\frac{(\theta-(-3.7212121))^2}{2\cdot3.03030303}\right\}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** que el cambio promedio sea negativo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\theta<0\mid\underline{y})}
```

② En R

```r
pnorm(0, -3.7212121212121216, sqrt(3.0303030303030303))
#> 0.9837
```

③ Queda

```math
\boxed{{\color{green}\Pr(\theta<0\mid\underline{y})}=0.9837284}
```

#### 🟣 Paso 6. Predictiva posterior

**Qué queremos:** el cambio de presión de **un** nuevo paciente.

① Partimos de

```math
{\color{purple}f(\tilde y\mid\underline{y})}=\int_{-\infty}^{\infty}{\color{blue}f(\tilde y\mid\theta)}\,{\color{green}f(\theta\mid\underline{y})}\,d\theta
```

② Fundamental de lo nuevo

```math
{\color{blue}\tilde y\mid\theta\sim\mathcal N(\theta,\sigma^2)}
```

③ La integral de normal por normal es otra normal

```math
{\color{purple}\tilde y\mid\underline{y}\sim\mathcal N(\mu_n,\;\tau_n^2+\sigma^2)}
```

④ Queda

```math
{\color{purple}f(\tilde y\mid\underline{y})=\frac{1}{\sqrt{2\pi\cdot28.030303}}\exp\left\{-\frac{(\tilde y-(-3.7212121))^2}{2\cdot28.030303}\right\}}
```

#### 🟣 Paso 7. Probabilidad predictiva

**Qué queremos:** la probabilidad pedida sobre lo nuevo.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{purple}\Pr(\tilde y<0\mid\underline{y})}
```

② En R, `pnorm` recibe la **desviación**

```r
pnorm(0, -3.7212121212121216, sqrt(28.03030303030303))
#> 0.7589
```

③ Queda

```math
\boxed{{\color{purple}\Pr(\tilde y<0\mid\underline{y})}=0.7589294}
```

---

[⬅️ Anterior](12-predictiva-posterior-resultado.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](14-f-v-priori-y-posterior.md)

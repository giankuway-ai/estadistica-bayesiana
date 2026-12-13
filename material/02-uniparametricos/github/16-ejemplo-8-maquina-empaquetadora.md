[⬅️ Anterior](15-predictiva-posterior-con-varianza-desconocida.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](17-ejemplo-9-incendios-semanales.md)

# Ejemplo 8: máquina empaquetadora

![foto 14](../fotos-revisados/09-261210-WA0016.jpg)

> **Enunciado**
>
> El peso de los paquetes es normal con media 500 g. El proceso está bajo control si la varianza no supera 0.05 g². En 14 paquetes: 499.75 500.42 500.20 500.16 500.26 500.18 500.06 500.10 500.28 499.85 500.27 499.75 499.81 499.95. A priori $`\sigma^2\sim\chi^2`$-inv(4, 0.025).
>
> **1.** Posterior. **2.** Probabilidad de que el proceso esté fuera de control.

**Variable:** $`y`$: peso de un paquete (g). $`n=14`$

**📌 Recordatorio: distribuciones que se usan**

**Fundamental:** $`y\mid\sigma^2\sim \mathcal N(\theta,\,\sigma^2)`$ · Normal (el segundo parámetro es la varianza)

```math
f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\,\sigma^2}}\exp\left\{-\frac{(y-\theta)^2}{2\,\sigma^2}\right\},\qquad y\in\mathbb R
```

**A priori:** $`\sigma^2\sim \chi^2\text{-inv}(\nu_0,\,\sigma_0^2)`$ · Chi-cuadrado inversa escalada (grados de libertad, escala)

```math
f(\sigma^2)=\frac{(\nu_0/2)^{\nu_0/2}}{\Gamma(\nu_0/2)}\,(\sigma_0^2)^{\nu_0/2}\,\left(\sigma^2\right)^{-(\nu_0/2+1)}\,e^{-\nu_0\,\sigma_0^2/(2\,\sigma^2)},\qquad \sigma^2>0
```

**Posterior:** $`\sigma^2\mid\underline{y}\sim \chi^2\text{-inv}(\nu_n,\,\sigma_n^2)`$ · Chi-cuadrado inversa escalada (grados de libertad, escala)

```math
f(\sigma^2\mid\underline{y})=\frac{(\nu_n/2)^{\nu_n/2}}{\Gamma(\nu_n/2)}\,(\sigma_n^2)^{\nu_n/2}\,\left(\sigma^2\right)^{-(\nu_n/2+1)}\,e^{-\nu_n\,\sigma_n^2/(2\,\sigma^2)},\qquad \sigma^2>0
```

#### 🔵 Paso 1. Dist. fundamental

**Qué queremos:** saber cómo se genera **una** observación.

① Partimos de la normal con media conocida $`\theta=500`$

```math
{\color{blue}f(y\mid\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left\{-\frac{(y-500)^2}{2\sigma^2}\right\}},\qquad y\in\mathbb R
```

#### 🩵 Paso 2. Verosimilitud

**Qué queremos:** la información de **toda** la muestra sobre $`\sigma^2`$.

① Partimos del producto de las fundamentales (observaciones independientes)

```math
{\color{teal}L(\sigma^2\mid\underline{y})}=\prod_{i=1}^n{\color{blue}f(y_i\mid \sigma^2)}
```

② Juntamos las bases iguales (se suman los exponentes)

```math
{\color{teal}L(\sigma^2\mid\underline{y})}\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{\sum(y_i-\theta)^2}{2\sigma^2}\right\}
```

③ Identificamos $`n=14`$ y $`\sum(y_i-500)^2=0.693`$

④ Queda

```math
\boxed{{\color{teal}L(\sigma^2\mid\underline{y})\propto (\sigma^2)^{-14/2}\exp\left\{-\frac{0.693}{2\sigma^2}\right\}}}
```

#### 🟠 Paso 3. Dist. a priori

**Qué queremos:** lo que se sabe de $`\sigma^2`$ antes de ver los datos.

① Partimos de la función completa

```math
{\color{orange}f(\sigma^2)=\frac{(4/2)^{4/2}}{\Gamma(4/2)}(0.025)^{4/2}(\sigma^2)^{-(4/2+1)}e^{-\frac{4\cdot0.025}{2\sigma^2}}}
```

② Tachamos la constante: no depende del parámetro. Queda

```math
\boxed{{\color{orange}f(\sigma^2)\propto (\sigma^2)^{-(4/2+1)}\exp\left\{-\frac{4\cdot0.025}{2\sigma^2}\right\}}}
```

#### 🟢 Paso 4. Dist. posterior

**Qué queremos:** $`{\color{green}f(\sigma^2\mid\underline{y})}`$: lo que se sabe de $`\sigma^2`$ después de los datos.

① Partimos de la familia conjugada: priori × verosimilitud da la misma familia de la priori

```math
{\color{green}\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}\left(\nu_n=\nu_0+n,\;\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_n}\right)}
```

② Identificamos las partes: $`{\color{orange}\nu_0=4,\ \sigma_0^2=0.025}`$, $`{\color{teal}n=14,\ \sum(y_i-\theta)^2=0.693}`$

③ Reemplazamos

```math
\nu_n={\color{orange}4}+{\color{teal}14}=18,\qquad\sigma_n^2=\frac{{\color{orange}4\cdot0.025}+{\color{teal}0.693}}{18}=0.0440556
```

④ Queda, con su función completa

```math
{\color{green}f(\sigma^2\mid\underline{y})=\frac{(18/2)^{18/2}}{\Gamma(18/2)}(0.0440556)^{18/2}(\sigma^2)^{-(18/2+1)}e^{-\frac{18\cdot0.0440556}{2\sigma^2}}}
```

#### 🟢 Paso 5. Probabilidad posterior

**Qué queremos:** que la varianza supere 0.05.

① Partimos de la probabilidad como área o suma de la distribución que ya tenemos

```math
{\color{green}\Pr(\sigma^2>0.05\mid\underline{y})}
```

② $`\nu_n\sigma_n^2/\sigma^2\sim\chi^2_{\nu_n}`$: al invertir se da vuelta la desigualdad

```r
pchisq(18 * 0.044055555555554876 / 0.05, df = 18)
#> 0.3977
```

③ Queda

```math
\boxed{{\color{green}\Pr(\sigma^2>0.05\mid\underline{y})}=0.3976826}
```

---

[⬅️ Anterior](15-predictiva-posterior-con-varianza-desconocida.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](17-ejemplo-9-incendios-semanales.md)

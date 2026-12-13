[⬅️ Anterior](13-ejemplo-7-presion-sanguinea.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](15-predictiva-posterior-con-varianza-desconocida.md)

# F.V., priori y posterior

> [!note] Resumen de la diapositiva "Caso 2: modelo normal con media conocida".

**Variable:** $`y`$ continua, $`\underline{y}=(y_1,\dots,y_n)`$. **Dominio:** $`y\in\mathbb{R}`$

🔵 Dist. fundamental $`{\color{blue}y\mid\sigma^2\sim N(\theta,\sigma^2)}`$, con $`{\color{blue}\theta}`$ conocido

🩵 F.V.

```math
{\color{teal}L(\sigma^2\mid\underline{y})\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{1}{2\sigma^2}\sum(y_i-\theta)^2\right\}}
```

🟠 Dist. a priori $`{\color{orange}\sigma^2\sim\chi^2\text{-inv}(\nu_0,\sigma_0^2)}`$

🟢 Dist. posterior

```math
{\color{green}\boxed{\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}\left(\nu_n=\nu_0+n,\;\;\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_n}\right)}}
```

---

[⬅️ Anterior](13-ejemplo-7-presion-sanguinea.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](15-predictiva-posterior-con-varianza-desconocida.md)

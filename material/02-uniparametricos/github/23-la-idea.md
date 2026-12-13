[⬅️ Anterior](22-ejemplo-11-predictiva-posterior.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](24-ejemplo-12-moneda-con-imperfecciones.md)

# La idea

![foto 24](../fotos-revisados/17-261203-WA0171.jpg)

Se usa cuando la información previa tiene más de un "pico".

🟠 Dist. a priori

```math
{\color{orange}f(\theta)=w_1f_1(\theta)+w_2f_2(\theta)+\dots+w_kf_k(\theta),\qquad w_i>0,\;\sum w_i=1}
```

🟢 Dist. posterior cada componente se actualiza por separado y los pesos cambian según qué tan bien explica los datos:

```math
{\color{green}\boxed{f(\theta\mid\underline{y})=\sum_{i=1}^k w_i^*\,f_i(\theta\mid\underline{y})}}
```

**Predictiva posterior:** la misma mezcla, con los pesos $`w_i^*`$.

---

[⬅️ Anterior](22-ejemplo-11-predictiva-posterior.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](24-ejemplo-12-moneda-con-imperfecciones.md)

[⬅️ Anterior](08-dist-a-priori-y-planteo-de-la-posterior.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](10-predictiva-posterior-planteo.md)

# Dist. posterior: completar la normal

![foto 7](../fotos-revisados/04-261203-WA0123.jpg)

Con denominador común $`\sigma^2\tau_0^2`$:

```math
f(\theta\mid\underline{y})\propto\exp\left\{-\frac{n\tau_0^2+\sigma^2}{2\sigma^2\tau_0^2}\left(\theta^2-2\theta\,\frac{n\tau_0^2\bar y+\sigma^2\mu_0}{n\tau_0^2+\sigma^2}\right)\right\}
```

Es el núcleo de una normal:

```math
\boxed{\theta\mid\underline{y}\sim N(\mu_n,\tau_n^2)}
```

```math
\mu_n=\frac{\frac{1}{\tau_0^2}\mu_0+\frac{n}{\sigma^2}\bar y}{\frac{1}{\tau_0^2}+\frac{n}{\sigma^2}},\qquad\tau_n^2=\frac{1}{\frac{1}{\tau_0^2}+\frac{n}{\sigma^2}}
```

---

[⬅️ Anterior](08-dist-a-priori-y-planteo-de-la-posterior.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](10-predictiva-posterior-planteo.md)

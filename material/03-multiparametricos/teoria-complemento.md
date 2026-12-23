# Teoría complementaria

## La secuencia para resolver

### 0. Con varios parámetros

[[f Fundamental]] → [[v F.V.]] × [[a Priori conjunta]] → [[p Posterior conjunta]] → [[p Marginales]] → [[r Predictiva]]

| Paso | Qué se hace aquí |
|---|---|
| [[f 1. Fundamental]] | ver cuántos parámetros son desconocidos |
| [[v 2. Verosimilitud]] | resumir la muestra: $n$, $\bar y$, $s^2$, o los conteos $y_j$ |
| [[a 3. A priori]] | ¿no informativa o conjugada? |
| [[p 4. Posterior]] | conjunta, y de ella las marginales |
| [[r 5. Predictiva]] | integrar **todos** los parámetros |

### 0. Modelos del capítulo

| Modelo | [[a A priori]] | [[p Marginales posteriores]] | Función en R |
|---|---|---|---|
| Normal, no informativa | $\ap{\sigma^{-2}}$ | $\po{\mu\sim t_{n-1}(\bar y,s^2/n),\ \sigma^2\sim\chi^2\text{-inv}(n-1,s^2)}$ | `qst`, `qinvchisq` |
| Normal, conjugada | $\ap{N\chi^2(\mu_0,\sigma^2/k_0,\nu_0,\sigma_0^2)}$ | $\po{\mu\sim t_{\nu_n}(\mu_n,\sigma_n^2/k_n),\ \sigma^2\sim\chi^2\text{-inv}(\nu_n,\sigma_n^2)}$ | `qst`, `qinvchisq` |
| Multinomial | $\ap{D(\alpha_1,\dots,\alpha_k)}$ | $\po{\theta_j\sim\mathcal{BE}(\alpha_j^*,\alpha_0^*-\alpha_j^*)}$ | `pbeta`, `rdirichlet` |

> [!note] Tabla de **resumen para estudiar**. En el examen no se puede dar por sabida: solo valen las diapositivas, el código del profesor y las distribuciones de Gelman; lo demás se deduce.

**Las predictivas** de una observación nueva:

| Modelo | [[r Predictiva]] | ¿Se recuerda? |
|---|---|---|
| Normal, no informativa | $\pr{t_{n-1}\left(\bar y,(1+\tfrac1n)s^2\right)}$ | sí, está en las diapositivas |
| Normal, conjugada | $\pr{t_{\nu_n}\left(\mu_n,(1+\tfrac1{k_n})\sigma_n^2\right)}$ | no: se deduce |

En la multinomial, $\alpha_j^*=\alpha_j+y_j$ y $\alpha_0^*=\sum_j\alpha_j^*$. Su marginal Beta tampoco está en las diapositivas: se deduce.

### 0. Qué piden y con qué se responde

| Si piden | Se usa |
|---|---|
| algo sobre **un** parámetro | su marginal |
| algo que combina varios, como $\theta_1-\theta_3$ | simular de la conjunta |
| algo sobre un dato nuevo | la predictiva |
| «sin información previa», en la normal | $\ap{\sigma^{-2}}$, la no informativa de las diapositivas (Jeffreys con independencia) |
| «hallar la priori de Jeffreys» | la matriz $J$, salvo que diga «considerando independencia» |

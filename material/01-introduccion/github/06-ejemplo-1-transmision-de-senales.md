[⬅️ Anterior](05-estadistica-clasica-y-bayesiana.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](07-las-etapas-del-profesor.md)

# Ejemplo 1: transmisión de señales

![foto 3](../fotos-revisados/04-261203-WA0140.jpg)

Una señal (0 o 1) pasa por dos relevadores. Cada uno la invierte con probabilidad 0.10, de forma independiente. El 60 % de las señales enviadas son 1. **Si se recibe un 1, ¿cuál es la probabilidad de que se haya enviado un 1?**

Sean $`A_j`$: se envía $`j`$; $`B_j`$: se recibe $`j`$; $`I_k`$: el relevador $`k`$ invierte.

Se recibe algo distinto de lo enviado solo si invierte **exactamente uno**:

```math
{\color{blue}\Pr(B_1\mid A_0)}=\Pr(I_1)\Pr(I_2^c)+\Pr(I_1^c)\Pr(I_2)=(0.1)(0.9)+(0.9)(0.1)=0.18
```

```math
{\color{blue}\Pr(B_1\mid A_1)}=1-0.18={\color{blue}0.82}
```

Por Bayes:

```math
{\color{green}\Pr(A_1\mid B_1)}=\frac{{\color{blue}(0.82)}{\color{orange}(0.60)}}{{\color{blue}(0.82)}{\color{orange}(0.60)}+{\color{blue}(0.18)}{\color{orange}(0.40)}}={\color{green}\mathbf{0.8723}}
```

---

[⬅️ Anterior](05-estadistica-clasica-y-bayesiana.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](07-las-etapas-del-profesor.md)

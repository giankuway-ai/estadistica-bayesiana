[⬅️ Anterior](24-ejemplo-12-moneda-con-imperfecciones.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](26-pregunta-1-articulos-defectuosos.md)

# Bacterias resistentes a un antibiótico

![foto 29](../fotos-revisados/31-261203-WA0211.jpg)

**Variable**

```math
y=\begin{cases}1&\text{bacteria resistente al antibiótico}\\0&\text{no resistente}\end{cases},\qquad n=20,\;\;\sum y_i=9
```

**Dominio:** $`y\in\{0,1\}`$. 🔵 Dist. fundamental $`{\color{blue}y\mid\theta\sim\text{Bernoulli}(\theta)}`$

🟠 Dist. a priori $`{\color{orange}f(\theta)=0.7\,\text{Be}_1(5,15)+0.3\,\text{Be}_2(12,4)}`$

🟢 a. Dist. posterior $`{\color{green}f(\theta\mid\underline{y})=0.8515\,\text{Be}_1(14,26)+0.1485\,\text{Be}_2(21,15)}`$, con $`{\color{green}\Pr(\theta<0.3\mid\underline{y})=0.2217}`$

**b.** $`\tilde y=\sum_{i=1}^{10}\tilde y_i`$. 🟣 Dist. predictiva posterior $`{\color{purple}0.8515\,\text{BB}_1(10,14,26)+0.1485\,\text{BB}_2(10,21,15)}`$

```math
{\color{purple}\Pr(\tilde y>5\mid\underline{y})=0.1886}
```

> [!note] La transcripción decía $`\tilde y\ge5`$, que daría 0.344. El 0.1886 corresponde a $`\tilde y>5`$.

---

[⬅️ Anterior](24-ejemplo-12-moneda-con-imperfecciones.md) · [⬆️ Índice](README.md) · [Siguiente ➡️](26-pregunta-1-articulos-defectuosos.md)

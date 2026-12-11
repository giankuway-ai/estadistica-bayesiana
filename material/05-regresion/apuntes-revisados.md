# Regresión bayesiana: apuntes revisados

## El patrón del capítulo

### 1. Etapas de un ejercicio de regresión

> [!note] Resumen añadido en la revisión a partir de las diapositivas, el código R y la práctica 5.

1. **Variables:** definir en palabras $y$ y cada $x_j$, con sus unidades.
2. **Modelo:** $y_i=\beta_0+\beta_1x_{i1}+\dots+\beta_kx_{ik}+\varepsilon_i$, con $\varepsilon_i\sim N(0,\sigma^2)$ independientes.
3. **Mínimos cuadrados:** `lm(..., x = TRUE, y = TRUE)`
4. **Dist. a priori** no informativa y **simulación de la posterior:** `blinreg`
5. **Modelo estimado:** mediana de los valores simulados.
6. **Precio o valor promedio**, $E(y\mid x)$: `blinregexpected`
7. **Predicción de una observación**, $\tilde y$: `blinregpred`
8. **Validación:** predictiva posterior y probabilidad de outlier con `bayesresiduals`.

## Teoría

### 2. Distribución a priori y posterior

> [!note] De las diapositivas.

**Dist. a priori**

$$f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}$$

**Dist. posterior**

$$\boldsymbol\beta\mid\sigma^2,\underline{y}\sim N\left(\hat{\boldsymbol\beta},\;\sigma^2V_\beta\right),\qquad\hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\underline{y},\qquad V_\beta=(X^TX)^{-1}$$

$$\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}\left(n-k-1,\;s^2\right),\qquad s^2=\frac{(\underline{y}-X\hat{\boldsymbol\beta})^T(\underline{y}-X\hat{\boldsymbol\beta})}{n-k-1}$$

**Dist. predictiva posterior**

$$f(\tilde y\mid\underline{y})=\iint f(\tilde y\mid\boldsymbol\beta,\sigma^2)\,f(\boldsymbol\beta,\sigma^2\mid\underline{y})\,d\boldsymbol\beta\,d\sigma^2$$

En la práctica no se integra: se simula.

### 3. Validación del modelo

> [!note] De las diapositivas.

- **Con la predictiva posterior:** para cada observación se simulan valores $\tilde y_i$ y se toman los cuantiles 5 y 95. Si el $y_i$ real cae en un extremo, es un posible outlier.
- **Con los residuales bayesianos:** la probabilidad a priori de ser outlier es $\Pr(|\varepsilon_i|>k\sigma)=2\Phi(-k)$. Se compara con la probabilidad posterior $p_i=\Pr(|\varepsilon_i|>k\sigma\mid\underline{y})$.

## Ejercicios

> Los resultados de esta sección vienen de las fotos. No se recalcularon porque dependen de simulaciones en R.

### 4. Práctica 5, ejercicio 1: peso de un recién nacido

![foto 4](fotos-revisados/01-260615-WA0059.jpg)

**Variables:** $y$ = peso al nacer (gramos); $x_1$ = tiempo de gestación (semanas); $x_2$ = género (0 masculino, 1 femenino).

**a. Mínimos cuadrados:** $\hat y=-1610.3+120.9x_1-163.0x_2$

**b. Modelo bayesiano** (5000 simulaciones, `set.seed(5971)`):

$$\hat y=-1603.10+120.62x_1-165.43x_2$$

**c. Peso promedio:** niño de 36 semanas, 2743.4 g; niña de 40 semanas, 3063.3 g.

**d. Predicción de un bebé** (`set.seed(4987)`): niño de 35 semanas, 2615.2 g; niña de 39 semanas, 2942.8 g.

**e.** La mayor probabilidad de ser outlier es la de la observación 4 ($x_1=35$, $x_2=0$).

### 5. Ejemplo 21: precio de departamentos

![foto 5](fotos-revisados/02-261210-WA0009.jpg)

**Variables:** $y$ = precio de un departamento (miles de dólares); $x_1$ = área construida (m²); $x_2$ = distancia al centro comercial (cientos de metros); $x_3$ = antigüedad (años).

| Combinación | Área | Distancia | Antigüedad | Precio promedio | Precio de un departamento |
|---|---|---|---|---|---|
| A | 200 | 8 | 0 | 140.10 | 139.90 |
| B | 150 | 8 | 0 | 125.94 | 125.25 |
| C | 200 | 10 | 1 | 138.46 | 137.87 |
| D | 150 | 10 | 1 | 124.33 | 123.77 |

La columna del promedio sale de la posterior (pregunta 4) y la última, de la predictiva posterior (pregunta 6).
